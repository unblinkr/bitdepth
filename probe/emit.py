"""Public machine-readable files, one per model, plus an index and a drift list.

    python -m probe.emit [--date YYYY-MM-DD] [--trend data/trend] [--runs data/runs]
                         [--out data/public/v1]

Writes:
- data/public/v1/or/<author>/<slug>.json  one file per probed model (schema bitdepth.or.v1)
- data/public/v1/routes/<author>/<slug>.json  the route list per model (schema bitdepth.routelist.v1)
- data/public/v1/index.json               the models, their as_of date and file paths
- data/public/v1/drift.json               every endpoint whose movement flag is set

Reads files only (the cross-night trend and the night's endpoints.json). It never
calls the network and never reads the key. The site and the MCP server read these
files; nothing here is a page.

State rule (calibrated 2026-11-10 on the fourteen-night read): an endpoint is `outside`
when either test fires. Gap test: its night-to-night self-agreement exceeds its
agreement with the reference by more than GAP_MAX points (it agrees with itself more
than with the reference). Floor test: its mean on the model's first primary column is
more than FLOOR_MAX points below the median of the endpoints with MIN_NIGHTS or more
nights (it is far from the pack and may also be inconsistent with itself, which the
gap test alone cannot see). Otherwise `within`. Fewer than MIN_NIGHTS nights is
`no_data`. A trend date more than STALE_DAYS older than the emit date is `stale`.

Notice gate (hold_scores): in the published files an endpoint whose provider is still inside its
notice period carries `held`, no scores, and state `held` in place of `within` or `outside`.

Trust gate (probe/trust.py): an endpoint that is delisted, lost ZDR, or whose provider
has an open incident gets state `untrusted`, keeps its past grade under `graded_state`,
carries `trust_reason` and `trust_source_url`, and is never routable. The model file
lists every flagged tag under `untrusted`, graded or not, and the route list puts each
under `excluded` with the reason word for word. Trust reads data/trust/ and
data/incidents.json next to the runs folder, files only, latest state on file.

Numbers against a stated reference. Not a claim about intent.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date as Date
from pathlib import Path
from typing import Any

from probe import trust as trust_mod
from probe.grade import GRADE_RULE
from probe.packet import load_prices, load_trend

SCHEMA = "bitdepth.or.v1"
METHOD_URL = "https://bitdepth.dev/method"
FOOTER = "Numbers against a stated reference. Not a claim about intent."
MIN_NIGHTS = 7
# Models held as first look (unranked, no endpoint named outside) until a date, so
# providers get notice before their rows are graded in public. Mancy, Nov 11 2026.
FIRST_LOOK_UNTIL = {"deepseek/deepseek-v4.1-flash-1017": "2026-11-19"}
# Endpoints the floor test leaves as they are, per model. They still count toward the
# pack median and the gap test still applies. DigitalOcean on V4.1 Flash read 0.1 points
# under the floor on the 2026-11-17 trend while Artificial Analysis's Endpoint Accuracy
# Index v1.1 puts the same host in line with its reference. Mancy, Nov 18 2026.
FLOOR_EXEMPT: dict[str, frozenset[str]] = {
    "deepseek/deepseek-v4.1-flash-1017": frozenset({"digitalocean"}),
}
STALE_DAYS = 3
# Letters follow rubric v1.1, rating definitions on the method page with method v1 probes. Provisional until the
# thresholds are calibrated on a full v1 window and the method page says so.
GRADE_STATUS = "provisional"
# Publication policy: providers receive their letters five business days before they publish.
# GRADES_PUBLIC_FROM is five business days after the first notices go out (planned 2026-12-08 or 09);
# move it if the notices go out later. Until then each endpoint reads "pending" and only an
# unnamed grade-and-price list is public.
# Held (Dec 14): the provider notices have not gone out. Set this to five business days after
# they do. Until then named letters stay "pending".
GRADES_PUBLIC_FROM = "2099-01-01"
# Endpoints whose provider was sent this endpoint's letter, by the publication date that notice
# gave. Listed one by one, so an endpoint that appears after the notice stays "pending" until its
# provider is told. Batch 1: ten notices sent 2026-12-17. Mancy, Dec 26 2026.
NOTICED: dict[str, dict[str, tuple[str, ...]]] = {
    "2026-12-28": {
        "deepseek/deepseek-v4-pro": (
            "deepinfra/fp8", "deepinfra/fp8/flex", "deepinfra/fp8/priority", "siliconflow/fp8"),
        "deepseek/deepseek-v4.1-flash-1017": (
            "baseten", "baseten/fast", "coreweave/fp8", "crusoe/fp8", "crusoe/fp8/fast",
            "deepinfra/fp8", "deepinfra/fp8/flex", "fireworks", "fireworks/flex", "fireworks/spot",
            "fireworks/spot/flex", "fireworks/us", "fireworks/us/spot", "inference-net/fp8",
            "inference-net/us", "modal", "modal/fast", "parasail/fp8", "sail-research/fp4",
            "sail-research/fp4/us", "siliconflow/fp8"),
        "google/gemma-4-31b-it": (
            "coreweave/fp4", "crusoe", "deepinfra/fp8", "deepinfra/fp8/flex",
            "deepinfra/fp8/priority", "deepinfra/turbo", "modal", "parasail/fp8", "siliconflow/fp8"),
        "openai/gpt-oss-120b": (
            "baseten/fp4", "baseten/fp4/us", "coreweave/fp4", "crusoe/bf16", "deepinfra/bf16",
            "parasail/fast", "parasail/fp4", "siliconflow/fp8"),
        "xiaomi/mimo-v2.6-pro": ("deepinfra/fp8",),
        "z-ai/glm-5.3-flash": (
            "baseten/fp8", "coreweave/nvfp4", "crusoe/fp4", "deepinfra/fp4", "fireworks",
            "fireworks/flex", "fireworks/spot", "fireworks/us", "fireworks/us/spot",
            "inference-net/fp4", "inference-net/us", "modal/fp4", "parasail/fast", "parasail/fp8",
            "sail-research/fp4", "sail-research/us", "siliconflow/fp8"),
    },
    # Batch 2: notices sent 2026-12-21 and 22, endpoints read from each sent email. SambaNova was in this
    # batch and is left out: held on Mancy's decision of Dec 28 2026.
    "2026-12-30": {
        "deepseek/deepseek-v4-pro": (
            "alibaba/fp8", "alibaba/fp8/us-east-1", "baidu/fp8", "relace/fp4",
        ),
        "deepseek/deepseek-v4.1-flash-1017": (
            "alibaba", "ambient/fp4", "baidu/fp8", "cohere/fp8", "digitalocean", "doubleword/fp8",
            "inceptron/fp4", "makora/fp8", "morph/fast", "morph/fp8", "near-ai", "nebius/fp4",
            "pareto-inference/fp8", "primalabs", "primeintellect", "reka", "relace/fp4", "river",
            "wafer/mxfp4", "wafer/us",
        ),
        "google/gemma-4-31b-it": (
            "akashml/fp4", "friendli/zdr", "kt", "makora/fp8", "primeintellect/fp8",
        ),
        "openai/gpt-oss-120b": (
            "digitalocean", "near-ai/fp4", "nebius/fp4", "primeintellect/fp4",
        ),
        "xiaomi/mimo-v2.6-pro": (
            "primalabs/fp8",
        ),
        "z-ai/glm-5.3-flash": (
            "baidu/fp8", "cohere/nvfp4", "digitalocean", "doubleword/fp4", "friendli/zdr",
            "inceptron/fp8", "kt", "makora/fp4", "near-ai/fp8", "nebius/fp4", "pareto-inference/nvfp4",
            "reka", "relace/fp4", "river", "wafer/nvfp4", "wafer/us",
        ),
    },
    # Batch 3: notices sent 2026-12-27 and 28, endpoints read from each sent email.
    "2027-01-04": {
        "deepseek/deepseek-v4.1-flash-1017": (
            "cloudflare", "featherless/fp8", "google-vertex/global", "ionstream", "mistral/fp8",
            "pearl-research/fp4", "stepfun/fp8", "streamlake/fp8", "tenstorrent/fp8",
        ),
        "google/gemma-4-31b-it": (
            "chutes/fp4", "nextbit/fp4", "open-inference/bf16",
        ),
        "mistralai/mistral-large-4-0": (
            "mistral/zdr",
        ),
        "openai/gpt-oss-120b": (
            "cerebras/fp16", "google-vertex/global",
        ),
        "xiaomi/mimo-v2.6-pro": (
            "xiaomi/fp8",
        ),
        "z-ai/glm-5.3-flash": (
            "darkbloom/fp4", "mistral/fp8", "modelrun/fp4", "z-ai/fp8",
        ),
    },
}


def public_from(slug: str, tag: str) -> str:
    """The date this endpoint's named letter may publish: its notice's date, else the default hold."""
    dates = [d for d, by_model in NOTICED.items() if tag in by_model.get(slug, ())]
    return min([GRADES_PUBLIC_FROM, *dates])
# Calibrated 2026-11-10: 10 was reachable by noise (V4.1 Flash stepfun/fp8 at 10.2, mid-pack).
# At 15 the four V4 Pro outliers keep a 5-point margin and no mid-pack endpoint reaches it.
GAP_MAX = 15.0
# Twice the median one-hour self-disagreement on gpt-oss-120b (4.2), above the largest
# distance any within endpoint had from its pack median (4.9).
FLOOR_MAX = 8.0
FAMILIES = ("math", "json", "string", "needle", "echo")

# Which columns separate endpoints on each model (decision of 2026-10-31).
PRIMARY_COLUMNS: dict[str, list[str]] = {
    "openai/gpt-oss-120b": ["exact"],
    "deepseek/deepseek-v4-pro": ["string", "self_agree"],
    # 2026-11-10: on V4.1 Flash only exact match separates; string and math are flat model-wide.
    "deepseek/deepseek-v4.1-flash-1017": ["exact"],
}

STATE_RULE = (
    f"outside when self-agreement exceeds agreement with the reference by more than {GAP_MAX:.0f} points, "
    f"or when the endpoint's mean on the model's first primary column is more than {FLOOR_MAX:.0f} points below "
    f"the median of endpoints with {MIN_NIGHTS}+ nights; "
    f"no_data under {MIN_NIGHTS} nights; stale when the data is more than {STALE_DAYS} days old."
)


PUBLIC_STATE_RULE = (
    "the letter decides: within when rated A or B, outside when rated C or D; no_data when there is no letter; "
    "delisted, zdr_lost or incident when a trust check fails; stale when the data is more than "
    f"{STALE_DAYS} days old; held while the provider is in its notice period"
)


def primary_columns(slug: str, families: dict[str, Any]) -> list[str]:
    if slug in PRIMARY_COLUMNS:
        return PRIMARY_COLUMNS[slug]
    math = families.get("math") or {}
    return ["string", "self_agree"] if math and not math.get("stable") else ["exact"]


def state_of(nights: int, exact: float | None, self_agree: float | None, as_of: str, today: str) -> str:
    if (Date.fromisoformat(today) - Date.fromisoformat(as_of)).days > STALE_DAYS:
        return "stale"
    if nights < MIN_NIGHTS or exact is None or self_agree is None:
        return "no_data"
    return "outside" if (self_agree - exact) > GAP_MAX else "within"


def _median(xs: list[float]) -> float:
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def apply_floor(rows: list[dict[str, Any]], column: str, exempt: frozenset[str] = frozenset()) -> None:
    """Floor test: a `within` endpoint more than FLOOR_MAX points below the median of the
    endpoints with MIN_NIGHTS+ nights on the primary column becomes `outside`. Tags in
    `exempt` still count toward the median but keep their state."""
    vals = [r.get(column) for r in rows if (r.get("nights") or 0) >= MIN_NIGHTS and r.get(column) is not None]
    if len(vals) < 3:
        return
    med = _median([float(v) for v in vals])
    for r in rows:
        v = r.get(column)
        if r.get("tag") in exempt:
            continue
        if r.get("state") == "within" and v is not None and float(v) < med - FLOOR_MAX:
            r["state"] = "outside"


def endpoint_row(e: dict[str, Any], prices: dict[str, tuple[float, float]], as_of: str, today: str) -> dict[str, Any]:
    p = prices.get(e["tag"])
    self_agree = e["self"]["agree_pct"]
    nightly = e.get("exact_by_night", {})
    return {
        "tag": e["tag"],
        "provider_slug": e["tag"].split("/")[0],
        "declared_quant": e["declared_quant"],
        "declared_changed": bool(e.get("declared_changed")),
        "nights": e["nights"],
        "exact": e["exact_mean"],
        "exact_sd": e["exact_sd"],
        "string": e["families"].get("string"),
        "self_agree": self_agree,
        "families": {f: e["families"].get(f) for f in FAMILIES},
        "movement": e["movement"],
        "movement_flag": bool(e["movement_flag"]),
        "price_in_per_m": p[0] if p else None,
        "price_out_per_m": p[1] if p else None,
        "state": state_of(e["nights"], e["exact_mean"], self_agree, as_of, today),
        "grade": (e.get("rating") or {}).get("grade", "U"),
        "grade_columns": (e.get("rating") or {}).get("columns"),
        "grade_reason": (e.get("rating") or {}).get("reason", "not rated"),
        "grade_what_would_change": (e.get("rating") or {}).get("what_would_change") or [],
        "grade_window": (e.get("rating") or {}).get("window"),
        "nightly_exact": [{"date": d, "exact": v} for d, v in sorted(nightly.items())],
    }


def apply_trust(slug: str, rows: list[dict[str, Any]], data_dir: Path, runs_dir: Path) -> list[dict[str, Any]]:
    """Mark flagged rows untrusted, in place, and return every flagged tag with its reason
    and source link. Past grades stay under graded_state."""
    fresh = trust_mod.fresh_nights_from_rows(rows, slug, data_dir, runs_dir)
    flags = trust_mod.trust_flags(slug, data_dir=data_dir, runs_dir=runs_dir, probing=False, fresh_nights=fresh)
    for r in rows:
        why = flags.get(r["tag"])
        if why:
            r["graded_state"] = r["state"]
            r["state"] = "untrusted"
            r["graded_grade"] = r.get("grade")
            r["grade"] = "U"
            r["grade_reason"] = f"not rated while flagged: {why}"
            r["grade_what_would_change"] = []
            r["trust_reason"] = why
            r["trust_source_url"] = trust_mod.source_url(why, slug)
    return [{"tag": t, "reason": why, "source_url": trust_mod.source_url(why, slug)} for t, why in sorted(flags.items())]


def model_doc(m: dict[str, Any], prices: dict[str, tuple[float, float]], as_of: str, nights: int, today: str,
              trust_dirs: tuple[Path, Path] | None = None) -> dict[str, Any]:
    fams = m.get("families", {})
    rows = [endpoint_row(e, prices, as_of, today) for e in m["endpoints"]]
    apply_floor(rows, primary_columns(m["slug"], fams)[0], FLOOR_EXEMPT.get(m["slug"], frozenset()))
    hold = FIRST_LOOK_UNTIL.get(m["slug"])
    held = bool(hold and as_of < hold)
    if held:
        for r in rows:
            if r["state"] in ("within", "outside"):
                r["state"] = "no_data"
            r["grade"], r["grade_columns"], r["grade_reason"] = "U", None, "first look: providers notified before rating"
            r["grade_what_would_change"] = []
    untrusted = apply_trust(m["slug"], rows, *trust_dirs) if trust_dirs else []
    # Unnamed letters and prices, sorted by price, for charts that name no endpoint.
    distribution = sorted(({"grade": r["grade"], "price_out_per_m": r["price_out_per_m"]} for r in rows
                           if r.get("grade") in ("A", "B", "C", "D") and r.get("price_out_per_m") is not None),
                          key=lambda x: (x["price_out_per_m"], x["grade"]))
    for r in rows:
        publishes = public_from(m["slug"], r["tag"])
        if today < publishes and r.get("grade") in ("A", "B", "C", "D"):
            r["grade"], r["grade_columns"], r["grade_reason"] = "pending", None, "provider notice period"
            r["grade_what_would_change"] = []
            r["grade_publishes_on"] = publishes
    return {
        "schema": SCHEMA,
        "model": m["slug"],
        "label": m["label"],
        "as_of": as_of,
        "nights": nights,
        "endpoint_count": len(rows),
        "reference_rule": m["rules"][-1] if m.get("rules") else None,
        "method_url": METHOD_URL,
        "primary_columns": primary_columns(m["slug"], fams),
        "state_rule": STATE_RULE,
        "grade_rule": GRADE_RULE,
        "grade_method": "v1.1",
        "grade_status": GRADE_STATUS,
        "grade_distribution": distribution,
        "noise_floor": {f: (fams.get(f) or {}).get("noise_floor") for f in FAMILIES},
        "stable_families": [f for f in FAMILIES if (fams.get(f) or {}).get("stable")],
        "endpoints": rows,
        "first_look_until": hold if held else None,
        "untrusted": untrusted,
        "footer": FOOTER,
    }


ROUTE_SCHEMA = "bitdepth.routelist.v1"
MIN_ROUTE_NIGHTS = 7  # same rule as check_before_route in site/api/mcp.js
ROUTE_RULE = (f"state within and {MIN_ROUTE_NIGHTS}+ nights (the check_before_route rule) "
              "and no trust flag (delisted, lost ZDR, open incident), once the provider's notice period has ended; allowed endpoints ordered by blended price, cheapest first")


def blended(r: dict[str, Any]) -> float | None:
    if r.get("price_in_per_m") is None or r.get("price_out_per_m") is None:
        return None
    return (3 * r["price_in_per_m"] + r["price_out_per_m"]) / 4


def routable(r: dict[str, Any]) -> bool:
    if r.get("state") == "untrusted" or r.get("trust_reason"):
        return False
    return r.get("state") == "within" and (r.get("nights") or 0) >= MIN_ROUTE_NIGHTS


def exclusion_reason(r: dict[str, Any]) -> str:
    if r.get("trust_reason"):
        return r["trust_reason"]
    s = r.get("state")
    if r.get("grade") in ("C", "D"):
        return f"rated {r['grade']}"
    if s == "outside":
        return "outside"
    if s == "stale":
        return "stale"
    if r.get("held"):
        return "in its provider notice period"
    if (r.get("nights") or 0) >= MIN_ROUTE_NIGHTS:
        return "no rating tonight"
    return f"only {r.get('nights') or 0} nights; {MIN_ROUTE_NIGHTS} needed"


def route_doc(doc: dict[str, Any]) -> dict[str, Any]:
    """The route list for one model: endpoints to allow, in the shape OpenRouter's provider block takes."""
    ok = [r for r in doc["endpoints"] if routable(r)]
    # OpenRouter treats a slug as a prefix: "venice" matches every Venice endpoint and
    # "alibaba/fp8" matches "alibaba/fp8/us-east-1". An allowed slug that would also
    # match a left-out endpoint is left out too, so the list can never route to one.
    out_tags = [r["tag"] for r in doc["endpoints"] if not routable(r)]
    shadow = {r["tag"]: [x for x in out_tags if x.startswith(r["tag"] + "/")] for r in ok}
    ok = [r for r in ok if not shadow[r["tag"]]]
    ok.sort(key=lambda r: (blended(r) is None, blended(r) or 0.0, r["tag"]))
    allow = [r["tag"] for r in ok]
    excluded = [{"tag": r["tag"], "why": exclusion_reason(r) if not routable(r) else f"would also match {', '.join(shadow[r['tag']])}"}
                for r in sorted(doc["endpoints"], key=lambda r: r["tag"]) if r["tag"] not in allow]
    # Flagged endpoints with no graded row (never probed, or not probed since the flag) are
    # listed too, so every flagged endpoint shows under excluded with its reason.
    graded = {r["tag"] for r in doc["endpoints"]}
    excluded += [{"tag": u["tag"], "why": u["reason"]} for u in doc.get("untrusted", []) if u["tag"] not in graded]
    excluded.sort(key=lambda x: x["tag"])
    return {
        "schema": ROUTE_SCHEMA,
        "model": doc["model"],
        "label": doc["label"],
        "as_of": doc["as_of"],
        "rule": ROUTE_RULE,
        "allow": allow,
        "allowed": [{"tag": r["tag"], "declared_quant": r["declared_quant"], "nights": r["nights"],
                     "blended_price_per_m": round(blended(r), 4) if blended(r) is not None else None} for r in ok],
        "excluded": excluded,
        "openrouter": {"provider": {"only": allow, "sort": "price", "allow_fallbacks": True}} if allow else None,
        "usage": ("Put openrouter.provider in the request body. Fallbacks stay on and move only among the allowed endpoints. "
                  "An account-wide allowed providers list in OpenRouter settings also applies; if the two do not overlap, requests fail."),
        "method_url": METHOD_URL,
        "footer": FOOTER,
    }


def drift_doc(models: list[dict[str, Any]], as_of: str, window: int) -> dict[str, Any]:
    items = []
    for doc in models:
        for r in doc["endpoints"]:
            if r["movement_flag"]:
                items.append({
                    "model": doc["model"],
                    "tag": r["tag"],
                    "movement": r["movement"],
                    "compared": f"mean exact of the last {window} nights minus the first {window}",
                })
    return {"schema": SCHEMA, "as_of": as_of, "items": items, "footer": FOOTER}


def build(trend_dir: Path, runs_dir: Path, date: str | None, today: str | None = None,
          trust_dir: Path | None = None) -> dict[str, Any]:
    as_of, t = load_trend(trend_dir, date)
    today = today or as_of
    prices = load_prices(runs_dir, as_of)
    # A model with no prices on the as-of night (a run cut short) takes them from the
    # latest earlier night that has them, so the page never shows "n/a" for a whole model.
    for d in sorted((x for x in t["dates"] if x < as_of), reverse=True):
        missing = [m["label"] for m in t["models"] if not prices.get(m["label"])]
        if not missing:
            break
        older = load_prices(runs_dir, d)
        for lbl in missing:
            if older.get(lbl):
                prices[lbl] = older[lbl]
    nights = len(t["dates"])
    dirs = (trust_dir or runs_dir.parent, runs_dir)
    models = [model_doc(m, prices.get(m["label"], {}), as_of, nights, today, dirs) for m in t["models"]]
    index = {
        "schema": SCHEMA,
        "as_of": as_of,
        "nights": nights,
        "first_night": t["dates"][0],
        "method_url": METHOD_URL,
        "models": [{
            "model": d["model"],
            "label": d["label"],
            "as_of": d["as_of"],
            "endpoint_count": d["endpoint_count"],
            "path": f"or/{d['model']}.json",
            "routes_path": f"routes/{d['model']}.json",
        } for d in models],
        "drift_path": "drift.json",
        "footer": FOOTER,
    }
    return {"models": models, "routes": [route_doc(d) for d in models], "index": index, "drift": drift_doc(models, as_of, t["window"])}


def letter_state(r: dict[str, Any]) -> str | None:
    """Published state of an endpoint past its notice date: the letter decides. A or B is within, C or D
    is outside. With no letter there is no verdict. Trust flags, stale data and new endpoints keep theirs."""
    if r.get("state") not in ("within", "outside", "no_data"):
        return r.get("state")
    g = r.get("grade")
    if g in ("A", "B"):
        return "within"
    if g in ("C", "D"):
        return "outside"
    return "no_data" if r["state"] == "outside" else r["state"]


def hold_scores(built: dict[str, Any]) -> dict[str, Any]:
    """The published view: no score, state or letter for an endpoint until its provider's notice date.

    Mancy, Dec 28 2026: the notice emails say results are shared before they publish, so nothing measured
    about a named endpoint goes out early. Price, declared precision, nights and trust flags are the
    router's own public facts and stay. Route lists and drift are rebuilt from the held rows. main() calls
    this on the way to disk; build() keeps every number for the code that reads it directly."""
    as_of = built["index"]["as_of"]
    held: set[tuple[str, str]] = set()
    models = []
    for d in built["models"]:
        eps = []
        for r in d["endpoints"]:
            publishes = public_from(d["model"], r["tag"])
            if as_of >= publishes:
                eps.append({**r, "state": letter_state(r)})
                continue
            held.add((d["model"], r["tag"]))
            r = {k: v for k, v in r.items() if k not in ("graded_state", "graded_grade")}
            r.update(exact=None, exact_sd=None, string=None, self_agree=None, families={f: None for f in FAMILIES},
                     movement=None, movement_flag=False, nightly_exact=[], grade_columns=None,
                     grade_what_would_change=[], held=True)
            if r.get("grade_publishes_on") == GRADES_PUBLIC_FROM:
                del r["grade_publishes_on"]  # no date set yet
            if r["state"] in ("within", "outside"):
                r["state"] = "held"
            eps.append(r)
        # A letter beside an exact price points at one host, so the unnamed list waits for the notice too.
        shown = sorted(({"grade": r["grade"], "price_out_per_m": r["price_out_per_m"]} for r in eps
                        if not r.get("held") and r.get("grade") in ("A", "B", "C", "D") and r.get("price_out_per_m") is not None),
                       key=lambda x: (x["price_out_per_m"], x["grade"]))
        models.append({**d, "endpoints": eps, "grade_distribution": shown})
    items = [i for i in built["drift"]["items"] if (i["model"], i["tag"]) not in held]
    for d in models:
        d["state_rule"] = PUBLIC_STATE_RULE
    return {**built, "models": models, "routes": [route_doc(d) for d in models], "drift": {**built["drift"], "items": items}}


def write(out: Path, built: dict[str, Any]) -> list[Path]:
    written = []
    for d in built["models"]:
        p = out / "or" / f"{d['model']}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d, indent=2) + "\n")
        written.append(p)
    for d in built.get("routes", []):
        p = out / "routes" / f"{d['model']}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d, indent=2) + "\n")
        written.append(p)
    for name in ("index", "drift"):
        p = out / f"{name}.json"
        p.write_text(json.dumps(built[name], indent=2) + "\n")
        written.append(p)
    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", default=None, help="trend date; default latest")
    ap.add_argument("--trend", default="data/trend")
    ap.add_argument("--runs", default="data/runs")
    ap.add_argument("--out", default="data/public/v1")
    a = ap.parse_args(argv)
    for p in write(Path(a.out), hold_scores(build(Path(a.trend), Path(a.runs), a.date))):
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
