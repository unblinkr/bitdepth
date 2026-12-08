"""Nightly run.

    python -m probe.run --date YYYY-MM-DD [--dry-run] [--source live|dispatch|local] [--selfcheck] [--selfcheck-prompts N]
    python -m probe.run --date YYYY-MM-DD --model LABEL [...]   one model, into data/runs/<date>/parts/<label>/
    python -m probe.run --date YYYY-MM-DD --merge               join the parts into the usual night files
    python -m probe.run --date YYYY-MM-DD --list-models         active labels for the date, as JSON

The nightly workflow runs one job per model, one after another (so concurrency stays at
4), because the whole set no longer fits one job's time limit. Each part gets the share of
the night's cap that its estimate is of the night's estimate, so the parts together never
exceed the cap. The merge writes the same endpoints.json, prompts.jsonl, responses.jsonl,
selfcheck.jsonl and run.json a single-job night writes, so score, trend and emit are unchanged.

Steps: resolve the models, list endpoints, build the prompt set, estimate cost and
apply the cap, send every kept prompt to every endpoint at concurrency 4 (PROBE_CONCURRENCY overrides), write rows as
they return, and write run.json. The cap is enforced twice: on the estimate before
anything is sent, and at run time from billed cost.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from probe import (BUDGET_USD, CONCURRENCY, MAX_TOKENS, METHOD_V1, MODELS, MONTHLY_CAP_USD, PULSE_FIXED,
                   PULSE_FRESH, SEED, is_active, is_deep, method_for, night_cap)
from probe import budget as budget_mod
from probe import openrouter
from probe import trust as trust_mod
from probe.generators import FIXED_PATH, FIXED_V1_PATH, fresh_set, load_jsonl, write_jsonl

MIN_ENDPOINTS = 6
SELFCHECK_PROMPTS = 12
SELFCHECK_WAIT_SECONDS = 3600


def runs_dir(date: str) -> Path:
    return Path("data/runs") / date


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def resolve_models(lister=openrouter.list_endpoints, on: str | None = None) -> dict[str, dict[str, Any]]:
    """Return {label: {slug, endpoints, short}} for every configured model active on the date.

    A model with a "from" date (YYYY-MM-DD, UTC) is skipped on earlier run dates, and one with
    "days" runs only on those weekdays (see probe.is_active).
    """
    out: dict[str, dict[str, Any]] = {}
    for m in MODELS:
        if not is_active(m, on):
            continue
        eps = lister(m["slug"])
        out[m["label"]] = {
            "slug": m["slug"],
            "endpoints": eps,
            "short": len(eps) < MIN_ENDPOINTS,
        }
    return out


def apply_trust(models: dict[str, dict[str, Any]], date: str, zdr_fetcher=None) -> dict[str, Any]:
    """Run the trust gate on resolved models, in place, before anything is sent.

    Flagged endpoints are taken out of each model's endpoints (no request is sent to
    them) and recorded under `untrusted` with state "untrusted" and the reason. The full
    live listing is kept under `listed`, so later nights can tell a delisting. A failed
    ZDR fetch leaves the flags from earlier snapshots in force and is recorded."""
    fetch = zdr_fetcher or trust_mod.fetch_zdr
    zdr_today: list[dict[str, Any]] | None
    zdr_status = "ok"
    try:
        zdr_today = fetch()
        prior = [e for d, e in trust_mod.load_zdr_snapshots() if d < date]
        trust_mod.check_zdr_size(zdr_today, prior[-1] if prior else None)
    except Exception as exc:  # noqa: BLE001 - the gate still applies earlier snapshots and incidents
        zdr_today = None
        zdr_status = f"not fetched: {type(exc).__name__}"
    record: dict[str, Any] = {"zdr": zdr_status, "flagged": {}}
    for label, m in models.items():
        live = m["endpoints"]
        flags = trust_mod.trust_flags(m["slug"], live, date=date, zdr_today=zdr_today, probing=True)
        names = {e["tag"]: e.get("provider_name") for e in live}
        for _, tags in trust_mod.listings(m["slug"]):
            for t, pn in tags.items():
                names.setdefault(t, pn)
        m["listed"] = [{"tag": e["tag"], "provider_name": e.get("provider_name")} for e in live]
        m["untrusted"] = [{"tag": t, "provider_name": names.get(t), "state": "untrusted", "reason": why}
                          for t, why in sorted(flags.items())]
        m["endpoints"] = [e for e in live if e["tag"] not in flags]
        m["short"] = len(m["endpoints"]) < MIN_ENDPOINTS
        record["flagged"][label] = dict(sorted(flags.items()))
    return record


def _norm(s: str | None) -> str:
    return (s or "").strip().lower()


def row_cost(result: dict[str, Any], endpoint: dict[str, Any]) -> tuple[float, str]:
    usage = result.get("usage") or {}
    if isinstance(usage.get("cost"), (int, float)):
        return float(usage["cost"]), "usage"
    pt = usage.get("prompt_tokens") or 0
    ct = usage.get("completion_tokens") or 0
    return pt * endpoint["price_in"] + ct * endpoint["price_out"], "estimated"


def make_row(
    run_id: str, label: str, slug: str, endpoint: dict[str, Any], prompt: dict[str, Any], result: dict[str, Any]
) -> dict[str, Any]:
    cost, cost_source = row_cost(result, endpoint)
    status = result["status"]
    misrouted = False
    returned = result.get("provider")
    if status == "ok" and returned and _norm(returned) != _norm(endpoint["provider_name"]):
        misrouted = True
        status = "misrouted"
    return {
        "run_id": run_id,
        "ts": now_iso(),
        "model": label,
        "slug": slug,
        "prompt_id": prompt["id"],
        "family": prompt["family"],
        "pinned_tag": endpoint["tag"],
        "pinned_provider": endpoint["provider_name"],
        "returned_provider": returned,
        "status": status,
        "misrouted": misrouted,
        "declared_quantization": endpoint["quantization"],
        "seed_supported": "seed" in endpoint["supported_parameters"],
        "request_params": {"temperature": 0, "top_p": 1, "seed": SEED, "max_tokens": MAX_TOKENS,
                           "reasoning_mode": result.get("reasoning_mode")},
        "output": result.get("text") or "",
        "usage": result.get("usage") or {},
        "latency_ms": result.get("latency_ms"),
        "finish_reason": result.get("finish_reason"),
        "error": result.get("error") or "",
        "cost_usd": round(cost, 6),
        "cost_source": cost_source,
    }


class Spend:
    """Thread-safe running total with a hard stop on spend, and an optional wall-clock
    deadline (monotonic seconds). Past the deadline no new request starts, so the run
    scores and commits what it has instead of being killed by the Actions time limit."""

    def __init__(self, cap: float, deadline: float | None = None) -> None:
        self.cap = cap
        self.total = 0.0
        self.stopped = False
        self.deadline = deadline
        self.time_stopped = False
        self._lock = threading.Lock()

    def add(self, usd: float) -> None:
        with self._lock:
            self.total += usd
            if self.total >= self.cap:
                self.stopped = True

    def allow(self) -> bool:
        with self._lock:
            if not self.stopped and self.deadline is not None and time.monotonic() >= self.deadline:
                self.stopped = True
                self.time_stopped = True
            return not self.stopped


def concurrency() -> int:
    """CONCURRENCY unless PROBE_CONCURRENCY sets another value (1 to 8)."""
    raw = os.environ.get("PROBE_CONCURRENCY", "").strip()
    return max(1, min(8, int(raw))) if raw.isdigit() else CONCURRENCY


def deadline_from_env() -> float | None:
    """RUN_DEADLINE_MINUTES from now, as a monotonic deadline, or None."""
    raw = os.environ.get("RUN_DEADLINE_MINUTES", "").strip()
    return time.monotonic() + float(raw) * 60 if raw.replace(".", "", 1).isdigit() else None


def send_all(
    run_id: str,
    models: dict[str, dict[str, Any]],
    prompts: list[dict[str, Any]],
    out_path: Path,
    spend: Spend,
    completer=openrouter.complete,
    extra: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Send every prompt to every endpoint, prompts outer so a budget stop leaves every
    endpoint with the same prompts done. Rows are appended to out_path as they return."""
    jobs: list[tuple[str, str, dict[str, Any], dict[str, Any]]] = []
    for p in prompts:
        for label, m in models.items():
            for e in m["endpoints"]:
                jobs.append((label, m["slug"], e, p))

    rows: list[dict[str, Any]] = []
    write_lock = threading.Lock()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    def work(job: tuple[str, str, dict[str, Any], dict[str, Any]]) -> dict[str, Any]:
        label, slug, e, p = job
        if not spend.allow():
            result = {"status": "skipped_budget", "error": "runtime budget stop", "text": "", "provider": None,
                      "usage": {}, "latency_ms": 0, "finish_reason": None, "reasoning_mode": None}
        else:
            result = completer(slug, e["tag"], [{"role": "user", "content": p["prompt"]}])
        row = make_row(run_id, label, slug, e, p, result)
        if extra:
            row.update(extra)
        if row["status"] != "skipped_budget":
            spend.add(row["cost_usd"])
        with write_lock:
            rows.append(row)
            with out_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n = len(rows)
            if n % 100 == 0 or n == len(jobs):
                print(f"  {n}/{len(jobs)} rows, spend ${spend.total:.4f}", flush=True)
        return row

    with ThreadPoolExecutor(max_workers=concurrency()) as ex:
        futures = [ex.submit(work, j) for j in jobs]
        for fut in as_completed(futures):
            fut.result()
    return rows


def run_selfcheck(
    run_id: str,
    models: dict[str, dict[str, Any]],
    fixed: list[dict[str, Any]],
    n_prompts: int,
    sc_path: Path,
    spend: Spend,
    wait_seconds: int,
    completer=openrouter.complete,
) -> dict[str, Any]:
    """Send the first n_prompts fixed prompts to every endpoint twice, wait_seconds apart.
    Pass A and pass B rows go to sc_path with a `pass` marker. Returns the run.json block."""
    sc_prompts = fixed[:n_prompts]
    print(f"self-check pass A: {len(sc_prompts)} prompts")
    rows_a = send_all(run_id, models, sc_prompts, sc_path, spend, completer=completer, extra={"pass": "A"})
    print(f"waiting {wait_seconds} seconds before pass B")
    time.sleep(wait_seconds)
    print("self-check pass B")
    rows_b = send_all(run_id, models, sc_prompts, sc_path, spend, completer=completer, extra={"pass": "B"})
    return {
        "prompts": len(sc_prompts),
        "prompt_ids": [p["id"] for p in sc_prompts],
        "wait_seconds": wait_seconds,
        "pass_a": summarise(rows_a),
        "pass_b": summarise(rows_b),
    }


def summarise(rows: list[dict[str, Any]]) -> dict[str, Any]:
    by_status: dict[str, int] = {}
    for r in rows:
        by_status[r["status"]] = by_status.get(r["status"], 0) + 1
    truncated = sum(1 for r in rows if r["status"] == "ok" and r.get("finish_reason") == "length")
    return {
        "rows": len(rows),
        "by_status": by_status,
        "errors": by_status.get("error", 0),
        "misrouted": by_status.get("misrouted", 0),
        "skipped_budget": by_status.get("skipped_budget", 0),
        "truncated": truncated,
        "billed_cost_usd": round(sum(r["cost_usd"] for r in rows), 4),
        "estimated_cost_rows": sum(1 for r in rows if r["cost_source"] == "estimated" and r["status"] in ("ok", "misrouted")),
    }


def select_prompts(date: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    """The night's fixed and fresh prompts and its shape ("deep" or "pulse").
    v0: the whole v0 fixed set plus 24 fresh. v1: deep on Sunday (whole v1 fixed set plus 12 fresh),
    pulse otherwise (the first PULSE_FIXED fixed and the first PULSE_FRESH fresh)."""
    if method_for(date) != METHOD_V1:
        return load_jsonl(FIXED_PATH), fresh_set(date), "deep"
    fixed = load_jsonl(FIXED_V1_PATH)
    fresh = fresh_set(date)
    if is_deep(date):
        return fixed, fresh, "deep"
    return fixed[:PULSE_FIXED], fresh[:PULSE_FRESH], "pulse"


def month_billed(date: str, base: Path | None = None) -> float:
    """Billed USD of every earlier v1 run record in the same calendar month (UTC run dates).
    v0 nights do not count, so the month v1 starts in begins with the full monthly cap."""
    base = base or Path("data/runs")
    month = date[:7]
    total = 0.0
    if not base.exists():
        return 0.0
    for d in sorted(base.iterdir()):
        if not d.is_dir() or not d.name.startswith(month) or d.name >= date or method_for(d.name) != METHOD_V1:
            continue
        rj = d / "run.json"
        if rj.exists():
            try:
                total += float(json.loads(rj.read_text(encoding="utf-8")).get("total_billed_usd") or 0.0)
            except (ValueError, json.JSONDecodeError):
                continue
    return round(total, 4)


def effective_cap(date: str, base: Path | None = None) -> float:
    """The night's cap: the method's nightly cap, lowered on v1 nights so the month stays under
    MONTHLY_CAP_USD. Never negative."""
    cap = night_cap(date)
    if method_for(date) == METHOD_V1:
        cap = min(cap, MONTHLY_CAP_USD - month_billed(date, base))
    return round(max(cap, 0.0), 4)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--source", choices=["live", "dispatch", "local"], default="local")
    ap.add_argument("--selfcheck", action="store_true")
    ap.add_argument("--selfcheck-wait", type=int, default=SELFCHECK_WAIT_SECONDS)
    ap.add_argument("--selfcheck-prompts", type=int, default=SELFCHECK_PROMPTS,
                    help="how many fixed prompts the two self-check passes send, from the top of the fixed set")
    ap.add_argument("--model", help="run one model label only, into data/runs/<date>/parts/<label>/")
    ap.add_argument("--merge", action="store_true", help="join data/runs/<date>/parts/* into the night files")
    ap.add_argument("--list-models", action="store_true", help="print the active model labels for the date as JSON")
    args = ap.parse_args(argv)

    if args.list_models:
        print(json.dumps([m["label"] for m in MODELS if is_active(m, args.date)]))
        return 0

    rd = runs_dir(args.date)
    run_json = rd / "run.json"
    if run_json.exists() and not args.dry_run:
        print(f"run exists for {args.date}, skipping")
        return 0
    if args.merge:
        return merge_parts(args.date)

    out_dir = rd / "parts" / args.model if args.model else rd
    if args.model and (out_dir / "run.json").exists() and not args.dry_run:
        print(f"part {args.model} exists for {args.date}, skipping")
        return 0

    started = now_iso()
    models = resolve_models(on=args.date)
    trust_record = apply_trust(models, args.date)
    for label, flags in trust_record["flagged"].items():
        if flags:
            print(f"  trust gate, {label}: {len(flags)} endpoints not probed")
            for t, why in flags.items():
                print(f"    {t}: {why}")
    print("resolved models:")
    for label, m in models.items():
        quants: dict[str, int] = {}
        for e in m["endpoints"]:
            quants[e["quantization"]] = quants.get(e["quantization"], 0) + 1
        short = " (fewer than six endpoints)" if m["short"] else ""
        print(f"  {label}: {m['slug']} with {len(m['endpoints'])} endpoints{short}; declared quantization {quants}")

    fixed_path = FIXED_V1_PATH if method_for(args.date) == METHOD_V1 else FIXED_PATH
    if not fixed_path.exists():
        print(f"{fixed_path} is missing; run python -m probe.generators --write-fixed{'-v1' if fixed_path == FIXED_V1_PATH else ''} first")
        return 2
    fixed, fresh, shape = select_prompts(args.date)
    prompts = fixed + fresh
    night = effective_cap(args.date)
    print(f"method {method_for(args.date)}, {shape} night, cap ${night:.2f}")
    endpoints_by_model = {label: m["endpoints"] for label, m in models.items()}
    kept, dropped, est, aborted = budget_mod.apply_cap(endpoints_by_model, prompts, cap=night)
    cap = night
    if args.model:
        if args.model not in models:
            print(f"model {args.model} is not active on {args.date}")
            return 2
        # The part's share of the night's cap: its estimate over the night's estimate.
        share = (est["per_model"].get(args.model, 0.0) / est["usd"]) if est["usd"] else 1.0 / len(models)
        cap = round(night * share, 4)
        models = {args.model: models[args.model]}
        print(f"part {args.model}: cap ${cap:.4f} of the night's ${night:.2f}")

    print(f"prompts: {len(fixed)} fixed + {len(fresh)} fresh = {len(prompts)}; kept {len(kept)}, dropped {len(dropped)}")
    print(f"estimate: ${est['usd']:.4f} (cap ${night:.2f}) per model {est['per_model']}; "
          f"{est['input_tokens_per_endpoint']} input and {est['output_tokens_per_endpoint']} output tokens per endpoint")
    if dropped:
        fams: dict[str, int] = {}
        for p in dropped:
            fams[p["family"]] = fams.get(p["family"], 0) + 1
        print(f"dropped for budget: {fams}")

    if args.dry_run:
        print("endpoint estimate table (USD):")
        for e in sorted(est["per_endpoint"], key=lambda x: -x["usd"]):
            print(f"  {e['model']:<16} {e['tag']:<32} {e['usd']:.4f}")
        if aborted:
            print("ABORT: estimate exceeds the cap after dropping needle and fresh prompts")
        return 0

    rd = out_dir
    run_json = rd / "run.json"
    rd.mkdir(parents=True, exist_ok=True)
    with (rd / "endpoints.json").open("w", encoding="utf-8") as f:
        json.dump({"date": args.date, "fetched": started, "models": models}, f, indent=1, ensure_ascii=False)

    run_id = f"{args.date}-{args.source}"
    record: dict[str, Any] = {
        "run_id": run_id,
        "date": args.date,
        "source": args.source,
        "method": method_for(args.date),
        "shape": shape,
        "started": started,
        "models": {label: {"slug": m["slug"], "endpoints": len(m["endpoints"]), "short": m["short"]} for label, m in models.items()},
        "prompts": {"fixed": len(fixed), "fresh": len(fresh), "kept": len(kept), "dropped": len(dropped)},
        "dropped_prompt_ids": [p["id"] for p in dropped],
        "estimate": {"usd": est["usd"], "per_model": est["per_model"]},
        "cap_usd": cap,
        "aborted_on_estimate": aborted,
        "trust": trust_record,
    }
    if args.model:
        record["part"] = args.model
    if aborted:
        record["finished"] = now_iso()
        record["summary"] = {"rows": 0, "billed_cost_usd": 0.0}
        with run_json.open("w", encoding="utf-8") as f:
            json.dump(record, f, indent=1)
        print("ABORT: estimate exceeds the cap after dropping needle and fresh prompts; nothing sent")
        return 0

    write_jsonl(rd / "prompts.jsonl", kept)
    spend = Spend(cap, deadline=deadline_from_env())
    print(f"sending {len(kept)} prompts to {sum(len(m['endpoints']) for m in models.values())} endpoints at concurrency {concurrency()}"
          + (f", stopping new requests after {os.environ['RUN_DEADLINE_MINUTES']} minutes" if spend.deadline else ""))
    rows = send_all(run_id, models, kept, rd / "responses.jsonl", spend)
    record["summary"] = summarise(rows)
    record["runtime_budget_stop"] = spend.stopped

    if args.selfcheck and not spend.stopped:
        record["selfcheck"] = run_selfcheck(
            run_id, models, fixed, args.selfcheck_prompts, rd / "selfcheck.jsonl", spend, args.selfcheck_wait
        )
        record["runtime_budget_stop"] = spend.stopped

    record["time_stop"] = spend.time_stopped
    record["concurrency"] = concurrency()
    record["finished"] = now_iso()
    record["total_billed_usd"] = round(spend.total, 4)
    with run_json.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=1)
    print(f"done: {record['summary']['rows']} rows, billed ${spend.total:.4f}, run.json written")
    return 0


def merge_parts(date: str) -> int:
    """Join data/runs/<date>/parts/<label>/ into the files a single-job night writes."""
    rd = runs_dir(date)
    parts_dir = rd / "parts"
    labels = [m["label"] for m in MODELS if is_active(m, date)]
    parts = [(lbl, parts_dir / lbl) for lbl in labels if (parts_dir / lbl / "run.json").exists()]
    if not parts:
        print(f"no parts for {date}")
        return 2
    missing = [lbl for lbl in labels if lbl not in {p[0] for p in parts}]
    recs = [(lbl, json.loads((d / "run.json").read_text(encoding="utf-8"))) for lbl, d in parts]

    models: dict[str, Any] = {}
    fetched = []
    for lbl, d in parts:
        if (d / "endpoints.json").exists():
            doc = json.loads((d / "endpoints.json").read_text(encoding="utf-8"))
            models.update(doc.get("models", {}))
            fetched.append(doc.get("fetched", ""))
    with (rd / "endpoints.json").open("w", encoding="utf-8") as f:
        json.dump({"date": date, "fetched": min(x for x in fetched if x) if any(fetched) else None, "models": models},
                  f, indent=1, ensure_ascii=False)

    prompts: list[dict[str, Any]] = []
    seen: set[str] = set()
    rows: list[dict[str, Any]] = []
    sc_rows: list[dict[str, Any]] = []
    for _, d in parts:
        if (d / "prompts.jsonl").exists():
            for p in load_jsonl(d / "prompts.jsonl"):
                if p["id"] not in seen:
                    seen.add(p["id"])
                    prompts.append(p)
        if (d / "responses.jsonl").exists():
            rows.extend(load_jsonl(d / "responses.jsonl"))
        if (d / "selfcheck.jsonl").exists():
            sc_rows.extend(load_jsonl(d / "selfcheck.jsonl"))
    if prompts:
        write_jsonl(rd / "prompts.jsonl", prompts)
    if rows:
        write_jsonl(rd / "responses.jsonl", rows)
    if sc_rows:
        write_jsonl(rd / "selfcheck.jsonl", sc_rows)

    first = recs[0][1]
    dropped_ids: list[str] = []
    for _, r in recs:
        for i in r.get("dropped_prompt_ids", []):
            if i not in dropped_ids:
                dropped_ids.append(i)
    per_model: dict[str, float] = {}
    for lbl, r in recs:
        per_model[lbl] = r.get("estimate", {}).get("per_model", {}).get(lbl, 0.0)
    billed = round(sum(r.get("total_billed_usd", r.get("summary", {}).get("billed_cost_usd", 0.0)) for _, r in recs), 4)
    record: dict[str, Any] = {
        "run_id": first.get("run_id", f"{date}-local"),
        "date": date,
        "source": first.get("source", "local"),
        "started": min(r.get("started", "") for _, r in recs),
        "models": {lbl: r["models"][lbl] for lbl, r in recs if lbl in r.get("models", {})},
        "prompts": first.get("prompts", {}),
        "dropped_prompt_ids": dropped_ids,
        "estimate": {"usd": round(sum(per_model.values()), 4), "per_model": per_model},
        "cap_usd": night_cap(date),
        "method": first.get("method", method_for(date)),
        "shape": first.get("shape", "deep"),
        "aborted_on_estimate": any(r.get("aborted_on_estimate") for _, r in recs),
        "summary": summarise(rows),
        "runtime_budget_stop": any(r.get("runtime_budget_stop") for _, r in recs),
        "time_stop": any(r.get("time_stop") for _, r in recs),
        "concurrency": max((r.get("concurrency") or 0) for _, r in recs),
        "finished": max(r.get("finished", "") for _, r in recs),
        "total_billed_usd": billed,
        "parts": {lbl: {"cap_usd": r.get("cap_usd"), "billed_usd": r.get("total_billed_usd"),
                        "rows": r.get("summary", {}).get("rows"), "time_stop": r.get("time_stop"),
                        "runtime_budget_stop": r.get("runtime_budget_stop"),
                        "started": r.get("started"), "finished": r.get("finished")} for lbl, r in recs},
        "missing_parts": missing,
        "trust": {"zdr": sorted({str((r.get("trust") or {}).get("zdr")) for _, r in recs if r.get("trust")}),
                  "flagged": {lbl: f for _, r in recs for lbl, f in ((r.get("trust") or {}).get("flagged") or {}).items()}},
    }
    sc = [r["selfcheck"] for _, r in recs if r.get("selfcheck")]
    if sc:
        record["selfcheck"] = {
            "prompts": sc[0].get("prompts"),
            "prompt_ids": sc[0].get("prompt_ids"),
            "wait_seconds": sc[0].get("wait_seconds"),
            "pass_a": summarise([x for x in sc_rows if x.get("pass") == "A"]),
            "pass_b": summarise([x for x in sc_rows if x.get("pass") == "B"]),
        }
    with (rd / "run.json").open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=1)
    print(f"merged {len(parts)} parts for {date}: {len(rows)} rows, billed ${billed:.4f}"
          + (f"; missing parts {missing}" if missing else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
