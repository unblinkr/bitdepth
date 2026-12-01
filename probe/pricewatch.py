"""Weekly AI price watch: what changed in open-model host prices and quality over the last N nights.

Reads files only: data/runs/<date>/endpoints.json for prices and data/public/v1/drift.json for quality moves.
Prints a short markdown section for the newsletter and social posts. Numbers only, never a reason for a change.

    python -m probe.pricewatch            # last 7 nights
    python -m probe.pricewatch --nights 14 --out packets/pricewatch.md
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
THRESHOLD = 0.01  # a change under 1% is noise


def load_nights(runs: Path, nights: int) -> list[dict[str, Any]]:
    """The last `nights` + 1 snapshots, oldest first (one extra so the first night has a baseline)."""
    files = sorted(runs.glob("*/endpoints.json"))
    return [json.loads(f.read_text()) for f in files[-(nights + 1):]]


def per_million(p: float) -> float:
    return p * 1e6


def watch(snapshots: list[dict[str, Any]], drift: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Count output price changes, find the largest moves and cheapest-host changes across the snapshots."""
    prev: dict[tuple[str, str], float] = {}
    cheapest: dict[str, list[str]] = {}
    moves: list[dict[str, Any]] = []
    for i, snap in enumerate(snapshots):
        for label, m in snap["models"].items():
            priced = [(e["price_out"], e["tag"]) for e in m["endpoints"] if e.get("price_out")]
            if priced:
                cheapest.setdefault(label, []).append(min(priced)[1])
            for e in m["endpoints"]:
                p, k = e.get("price_out"), (label, e["tag"])
                if not p:
                    continue
                if i > 0 and k in prev and abs(p - prev[k]) / prev[k] > THRESHOLD:
                    moves.append({"date": snap["date"], "model": label, "tag": e["tag"],
                                  "from": round(per_million(prev[k]), 4), "to": round(per_million(p), 4),
                                  "ratio": p / prev[k]})
                prev[k] = p
    flips = {lab: sum(1 for a, b in zip(seq, seq[1:]) if a != b) for lab, seq in cheapest.items()}
    return {
        "from": snapshots[1]["date"] if len(snapshots) > 1 else snapshots[0]["date"],
        "to": snapshots[-1]["date"],
        "nights": max(len(snapshots) - 1, 0),
        "changes": len(moves),
        "up": sum(1 for m in moves if m["ratio"] > 1),
        "down": sum(1 for m in moves if m["ratio"] < 1),
        "biggest_up": max(moves, key=lambda m: m["ratio"], default=None),
        "biggest_down": min(moves, key=lambda m: m["ratio"], default=None),
        "cheapest_changed": {k: v for k, v in flips.items() if v},
        "drift": drift or [],
    }


def markdown(w: dict[str, Any]) -> str:
    out = [f"## AI price watch, {w['from']} to {w['to']}", ""]
    out.append(f"- Output price changes over 1%: **{w['changes']}** across {w['nights']} nights "
               f"({w['up']} up, {w['down']} down).")
    for key, word in (("biggest_up", "Biggest rise"), ("biggest_down", "Biggest cut")):
        m = w[key]
        if m:
            size = f"{m['ratio']:.1f}x" if m["ratio"] > 1 else f"{(1 - m['ratio']) * 100:.0f}% lower"
            out.append(f"- {word}: {m['model']} on {m['tag']}, ${m['from']:g} to ${m['to']:g} per million output tokens "
                       f"({size}) on {m['date']}.")
    if w["cheapest_changed"]:
        parts = ", ".join(f"{k} ({v} times)" for k, v in sorted(w["cheapest_changed"].items(), key=lambda x: -x[1]))
        out.append(f"- The cheapest host changed for: {parts}.")
    else:
        out.append("- The cheapest host stayed the same for every model.")
    if w["drift"]:
        moved = "; ".join(f"{d['model'].split('/')[-1]} on {d['tag']} {'up' if d['movement'] > 0 else 'down'} "
                          f"{abs(d['movement']):.1f} points" for d in w["drift"])
        out.append(f"- Quality moves beyond our threshold (last 3 nights vs first 3): {moved}.")
    out += ["", "Source: nightly snapshots in github.com/unblinkr/bitdepth (data/runs, data/public/v1/drift.json). "
            "Numbers only. We don't say why a price or score moved."]
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--nights", type=int, default=7)
    ap.add_argument("--runs", default=str(ROOT / "data" / "runs"))
    ap.add_argument("--drift", default=str(ROOT / "data" / "public" / "v1" / "drift.json"))
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    snaps = load_nights(Path(a.runs), a.nights)
    if not snaps:
        print("no nightly snapshots found")
        return 1
    dp = Path(a.drift)
    drift = json.loads(dp.read_text()).get("items", []) if dp.exists() else []
    text = markdown(watch(snaps, drift))
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
