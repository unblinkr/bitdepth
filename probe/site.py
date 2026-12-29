"""Static leaderboard, per-model pages, charts page, share images and badges for bitdepth.dev.

    python -m probe.site --preview      # placeholder data into site/lab/ (noindex, unlinked)
    python -m probe.site --live         # real data from data/public/v1 into site/

Reads files only (data/public/v1). Every page is plain HTML with the figures in the
markup, so a crawler or an answer engine reads the table without running script.
Charts are inline SVG drawn here. The share buttons (site/assets/share.js) turn a
chart card into a PNG in the browser; the per-model share card is a PNG written
here with Pillow so that X, Reddit and Slack previews carry the headline.

Preview mode replaces every provider name with a letter and every number with a
seeded synthetic value. Nothing in site/lab/ is a measurement.

Ranking: endpoints in state "within" with at least 7 nights, by quality-adjusted
price: blended price ((3 x input + output) / 4, per million tokens) divided by
agreement with the reference on the model's primary column. First-look endpoints
(fewer than 7 nights) carry their night count and no rank. Endpoints in state
"outside" sit below a divider. The headline is composed here from those rows, so
no sentence on a page says more than the numbers under it.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import random
import shutil
import sys
from statistics import median
from datetime import date, timedelta
from html import escape
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path(__file__).resolve().parent / "assets" / "fonts"
MIN_NIGHTS = 7
STALE_DAYS = 3
SITE = "https://bitdepth.dev"

PINE = "#1E3B2F"
PINE_DEEP = "#14291F"
CREAM = "#F4EEE2"
PANEL = "#FBF8F1"
GOLD = "#B8902A"
BURG = "#7A2A35"
MUTED = "#4E5B53"
LINE = "#D9CFB8"
SAGE = "#BFCBC2"

STATE_LABEL = {
    "within": "Matches reference",
    "outside": "Below B",
    "no_data": "First look",
    "stale": "Stale",
    "held": "In notice period",
}

# ---------------------------------------------------------------- data


def load(data_dir: Path) -> dict[str, Any]:
    index = json.loads((data_dir / "index.json").read_text())
    models = []
    for m in index["models"]:
        models.append(json.loads((data_dir / m["path"]).read_text()))
    drift_p = data_dir / "drift.json"
    drift = json.loads(drift_p.read_text()) if drift_p.exists() else {"items": []}
    return {"index": index, "models": models, "drift": drift}


def placeholder(data: dict[str, Any], seed: int = 7) -> dict[str, Any]:
    """Same shape, letters for providers, synthetic numbers. Never a measurement."""
    rnd = random.Random(seed)
    out = copy.deepcopy(data)
    letters = [chr(c) for c in range(ord("A"), ord("Z") + 1)]
    names = letters + [a + b for a in letters for b in letters]
    for m in out["models"]:
        name_of: dict[str, str] = {}
        for e in m["endpoints"]:
            p = e["provider_slug"]
            if p not in name_of:
                name_of[p] = "host-" + names[len(name_of)].lower()
            rest = e["tag"].split("/", 1)[1] if "/" in e["tag"] else ""
            e["provider_slug"] = name_of[p]
            e["tag"] = name_of[p] + ("/" + rest if rest else "")
            base = rnd.uniform(55, 97)
            e["exact"] = round(base, 1)
            e["string"] = round(base - rnd.uniform(5, 20), 1)
            e["self_agree"] = None if e.get("self_agree") is None else round(min(99.0, base + rnd.uniform(-2, 14)), 1)
            e["price_in_per_m"] = round(rnd.uniform(0.08, 1.8), 3)
            e["price_out_per_m"] = round(e["price_in_per_m"] * rnd.uniform(1.8, 4.5), 3)
            if e.get("movement") is not None:
                e["movement"] = round(rnd.uniform(-12, 12), 1)
                e["movement_flag"] = abs(e["movement"]) > 10
            if e["state"] in ("within", "outside"):
                e["state"] = "outside" if rnd.random() < 0.22 else "within"
            if task_col(e).get("task_pct") is not None:
                e["grade_columns"]["T"]["task_pct"] = round(rnd.uniform(55, 97), 1)
            series = e.get("nightly_exact") or []
            for pt in series:
                pt["exact"] = round(max(30.0, min(100.0, base + rnd.uniform(-6, 6))), 1)
        m["untrusted"] = []  # real tags; the preview shows letters only
        m["placeholder"] = True
    for it in out["drift"].get("items", []):
        it["tag"] = "host-" + rnd.choice(letters).lower()
        it["movement"] = round(rnd.uniform(-20, -10), 1)
    out["placeholder"] = True
    return out


def slug_of(m: dict[str, Any]) -> str:
    return m["model"].split("/", 1)[1]


def nice_name(m: dict[str, Any]) -> str:
    s = slug_of(m)
    known = {
        "gpt-oss-120b": "gpt-oss-120b",
        "deepseek-v4-pro": "DeepSeek V4 Pro",
        "deepseek-v4.1-flash-1017": "DeepSeek V4.1 Flash",
        "mistral-large-4-0": "Mistral Large 4",
        "glm-5.3-flash": "GLM 5.3 Flash",
        "gemma-4-31b-it": "Gemma 4 31B",
        "mimo-v2.6-pro": "MiMo V2.6 Pro",
    }
    return known.get(s, s.replace("-", " ").title())


def primary(m: dict[str, Any]) -> str:
    cols = m.get("primary_columns") or ["exact"]
    return cols[0]


def blended(e: dict[str, Any]) -> float | None:
    pi, po = e.get("price_in_per_m"), e.get("price_out_per_m")
    if pi is None or po is None:
        return None
    return (3 * pi + po) / 4


def agreement(m: dict[str, Any], e: dict[str, Any]) -> float | None:
    v = e.get(primary(m))
    return None if v is None else float(v)


def task_col(e: dict[str, Any]) -> dict[str, Any]:
    return (e.get("grade_columns") or {}).get("T") or {}


def right_answers(e: dict[str, Any]) -> float | None:
    """Share of prompts answered correctly against the answer key over the rating window."""
    v = task_col(e).get("task_pct")
    return None if v is None else float(v)


def right_cell(e: dict[str, Any]) -> str:
    """The figure, with the window dates and prompt count on hover."""
    v = right_answers(e)
    if v is None:
        return "n/a"
    win, n = e.get("grade_window"), task_col(e).get("graded_prompts")
    tip = (f"{_md(win[0])} to {_md(win[1])}" if win else "") + (f", {n} graded prompts" if n else "")
    return f'<span title="{escape(tip.lstrip(", "))}">{pct(v)}</span>'


def qa_price(m: dict[str, Any], e: dict[str, Any]) -> float | None:
    b, a = blended(e), agreement(m, e)
    if b is None or not a:
        return None
    return b / (a / 100.0)


def drift_word(e: dict[str, Any]) -> str:
    mv = e.get("movement")
    if mv is None:
        return "n/a"
    if not e.get("movement_flag"):
        return "stable"
    return "improving" if mv > 0 else "worsening"


def model_nights(m: dict[str, Any]) -> int:
    return max((e.get("nights") or 0 for e in m["endpoints"]), default=0)


def is_first_look(m: dict[str, Any]) -> bool:
    return bool(m.get("first_look_until")) or model_nights(m) < MIN_NIGHTS


def rows(m: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    ranked, first, outside, held = [], [], [], []
    for e in m["endpoints"]:
        st = e.get("state")
        if st == "untrusted":
            continue  # shown in its own table, see untrusted_table
        if st == "within" and (e.get("nights") or 0) >= MIN_NIGHTS:
            ranked.append(e)
        elif st == "outside":
            outside.append(e)
        elif st == "held":
            held.append(e)
        else:
            first.append(e)
    big = float("inf")
    ranked.sort(key=lambda e: (qa_price(m, e) or big))
    first.sort(key=lambda e: (qa_price(m, e) or big))
    outside.sort(key=lambda e: (qa_price(m, e) or big))
    held.sort(key=lambda e: e["tag"])
    return {"ranked": ranked, "first": first, "outside": outside, "held": held}


def last_listed(e: dict[str, Any]) -> str | None:
    ds = [p["date"] for p in (e.get("nightly_exact") or []) if p.get("date")]
    return max(ds) if ds else None


def delisted(m: dict[str, Any], e: dict[str, Any]) -> str | None:
    """Date of the last night an endpoint was listed, when it has dropped off OpenRouter's listing."""
    last, as_of = last_listed(e), m.get("as_of")
    if not last or not as_of:
        return None
    gap = (date.fromisoformat(as_of) - date.fromisoformat(last)).days
    return last if gap > STALE_DAYS else None


def lead_order(ms: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Graded models first, the one with the most endpoints outside the reference leading."""
    def k(m: dict[str, Any]) -> tuple:
        return (is_first_look(m), -len(rows(m)["outside"]))
    return sorted(ms, key=k)


def drift_pick(ms: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]] | None:
    """The endpoint with the largest flagged fall that now sits outside the reference."""
    best = None
    for m in ms:
        if is_first_look(m):
            continue
        for e in m["endpoints"]:
            mv = e.get("movement")
            if e.get("state") == "outside" and e.get("movement_flag") and mv is not None and mv < 0 and lettered([e]):
                if best is None or mv < best[1].get("movement"):
                    best = (m, e)
    return best


def chart_drift(m: dict[str, Any], e: dict[str, Any], cid: str, w: int = 760, h: int = 300) -> str:
    """One endpoint's exact match each night against the median of every other endpoint on the model."""
    mine = {p["date"]: p["exact"] for p in (e.get("nightly_exact") or []) if p.get("exact") is not None}
    others: dict[str, list[float]] = {}
    for o in m["endpoints"]:
        if o is e:
            continue
        for p in o.get("nightly_exact") or []:
            if p.get("exact") is not None:
                others.setdefault(p["date"], []).append(p["exact"])
    days = sorted(set(mine) | set(others))
    if len(days) < 2:
        return '<p class="muted">No public results yet. They publish as each provider\'s notice period ends.</p>'
    days = _dates(days[0], days[-1])
    med = {d: median(v) for d, v in others.items() if v}
    vals = list(mine.values()) + list(med.values())
    lo = max(0, int(min(vals) // 10 * 10) - 10)
    pl, pr, pt, pb = 40, 30, 14, 34
    iw, ih = w - pl - pr, h - pt - pb

    def X(i: int) -> float:
        return pl + (iw * i / max(1, len(days) - 1))

    def Y(v: float) -> float:
        return pt + ih * (1 - (v - lo) / (100 - lo))

    g = []
    for t in range(lo, 101, 10 if 100 - lo <= 50 else 20):
        y = Y(t)
        g.append(f'<line x1="{pl}" y1="{y:.1f}" x2="{w - pr}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1"/>'
                 f'<text x="{pl - 6}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="{MUTED}">{t}</text>')
    for i in sorted({0, len(days) // 2, len(days) - 1}):
        g.append(f'<text x="{X(i):.1f}" y="{h - 12}" text-anchor="middle" font-size="11" fill="{MUTED}">{escape(_md(days[i]))}</text>')

    def line(series: dict[str, float], col: str, sw: float, label: str) -> None:
        segs, cur = [], []
        for i, d in enumerate(days):
            if d in series:
                cur.append(f"{X(i):.1f},{Y(series[d]):.1f}")
            elif cur:
                segs.append(cur)
                cur = []
        if cur:
            segs.append(cur)
        for seg in segs:
            if len(seg) == 1:
                x, y = seg[0].split(",")
                g.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{col}"><title>{escape(label)}</title></circle>')
            else:
                g.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{col}" stroke-width="{sw}"><title>{escape(label)}</title></polyline>')
        last = max((i for i, d in enumerate(days) if d in series), default=None)
        if last is not None:
            g.append(f'<text x="{X(last) - 4:.1f}" y="{Y(series[days[last]]) - 7:.1f}" text-anchor="end" font-size="11" fill="{col}">{escape(label)}</text>')

    line(med, PINE, 1.6, f"median of the other {len(m['endpoints']) - 1} endpoints")
    line(mine, BURG, 2.4, e["tag"])
    desc = f"Exact match with the reference each night: {e['tag']} against the median of the other endpoints serving {nice_name(m)}."
    return (f'<svg id="{cid}" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="{cid}-d" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter,system-ui,sans-serif">'
            f'<desc id="{cid}-d">{escape(desc)}</desc>{"".join(g)}</svg>')


def drift_sentence(m: dict[str, Any], e: dict[str, Any]) -> str:
    pts = [p for p in (e.get("nightly_exact") or []) if p.get("exact") is not None]
    first3 = [p["exact"] for p in pts[:3]]
    last3 = [p["exact"] for p in pts[-3:]]
    a, b = sum(first3) / len(first3), sum(last3) / len(last3)
    return (f"On {nice_name(m)}, {e['tag']} matched the reference on {a:.0f}% of prompts over its first three nights "
            f"and {b:.0f}% over its last three. It is now rated {e.get('grade') or 'below B'}.")


def lettered(es: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Endpoints that may be named in a finding: not the ones still inside their provider's notice period."""
    return [e for e in es if e.get("grade") != "pending"]


def outside_sentence(m: dict[str, Any]) -> str:
    r = rows(m)
    pc = primary(m)
    label = {"exact": "exact match", "string": "string match"}.get(pc, pc)
    inside = [agreement(m, e) for e in r["ranked"] if agreement(m, e) is not None]
    tags = ", ".join(e["tag"] for e in lettered(r["outside"]))
    n = len(r["ranked"]) + len(r["outside"]) if r["held"] else len(m["endpoints"])
    s = (f"On {nice_name(m)}, {len(r['outside'])} of {n} endpoints{' with public results' if r['held'] else ''} are rated C or D{': ' + tags if tags else ''}.")
    if inside:
        s += f" Ranked endpoints run {min(inside):.0f} to {max(inside):.0f}% on {label}."
    return s


def money(v: float | None, digits: int = 2) -> str:
    if v is None:
        return "n/a"
    if v < 0.1:
        digits = 3
    return f"${v:.{digits}f}"


def pct(v: float | None) -> str:
    return "n/a" if v is None else f"{v:.1f}%"


def headline(m: dict[str, Any]) -> str:
    """One pasteable sentence, numbers against the reference only."""
    name = nice_name(m)
    r = rows(m)
    n = len(m["endpoints"])
    if not is_first_look(m) and not r["ranked"] and r["held"]:
        return (f"{name}: {n} endpoints measured on OpenRouter, {model_nights(m)} nights. "
                f"Results publish as each provider's notice period ends.")
    if is_first_look(m) or not r["ranked"]:
        k = model_nights(m)
        if m.get("first_look_until"):
            d = m["first_look_until"]
            when = f"{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(d[5:7]) - 1]} {int(d[8:10])}"
            return (f"First look at {name}: {n} endpoints on OpenRouter, {k} night{'s' if k != 1 else ''} measured. "
                    f"Grades publish {when}.")
        return (f"First look at {name}: {n} endpoints on OpenRouter, {k} night{'s' if k != 1 else ''} measured. "
                f"Grades start at {MIN_NIGHTS} nights.")
    best = r["ranked"][0]
    priced = [e for e in r["ranked"] + r["outside"] if blended(e) is not None]
    cheapest = min(priced, key=lambda e: blended(e)) if priced else best
    public = len(r["ranked"]) + len(r["outside"])
    price = f"at {money(best.get('price_out_per_m'))} per million output tokens"
    if r["held"] and public == 1:
        return f"One {name} endpoint has public results so far: {best['tag']}, {price}. It matches the reference."
    among = f"Of the {public} {name} endpoints with public results" if r["held"] else f"On {name}"
    s = f"{among}, the best value rated A or B is {best['tag']}, {price}."
    if cheapest is not best and cheapest.get("state") == "outside" and lettered([cheapest]):
        s += (f" The cheapest listed, {cheapest['tag']} at {money(cheapest.get('price_out_per_m'))}, "
              f"is rated {cheapest.get('grade') or 'C or D'}.")
    elif r["outside"]:
        s += f" {len(r['outside'])} of {public if r['held'] else n} {'is' if len(r['outside']) == 1 else 'are'} rated C or D."
    else:
        s += f" All {len(r['ranked'])} are rated A or B."
    return s


# ---------------------------------------------------------------- charts (inline SVG)


def _dates(first: str, last: str) -> list[str]:
    d0, d1 = date.fromisoformat(first), date.fromisoformat(last)
    out = []
    while d0 <= d1:
        out.append(d0.isoformat())
        d0 += timedelta(days=1)
    return out


def chart_agreement(m: dict[str, Any], cid: str, w: int = 760, h: int = 300) -> str:
    """Exact match with the reference, each night, one line per endpoint. A missing
    night breaks the line and is marked on the axis."""
    series = [(e, {p["date"]: p["exact"] for p in (e.get("nightly_exact") or []) if p.get("exact") is not None}) for e in m["endpoints"]]
    all_d = sorted({d for _, s in series for d in s})
    if not all_d:
        return '<p class="muted">No public results yet. They publish as each provider\'s notice period ends.</p>'
    days = _dates(all_d[0], m.get("as_of", all_d[-1]))
    vals = [v for _, s in series for v in s.values()]
    lo = max(0, int(min(vals) // 10 * 10) - 10)
    pl, pr, pt, pb = 40, 14, 14, 34
    iw, ih = w - pl - pr, h - pt - pb

    def X(i: int) -> float:
        return pl + (iw * i / max(1, len(days) - 1))

    def Y(v: float) -> float:
        return pt + ih * (1 - (v - lo) / (100 - lo))

    g = []
    for t in range(lo, 101, 10 if 100 - lo <= 50 else 20):
        y = Y(t)
        g.append(f'<line x1="{pl}" y1="{y:.1f}" x2="{w - pr}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1"/>'
                 f'<text x="{pl - 6}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="{MUTED}">{t}</text>')
    for i in sorted({0, len(days) // 2, len(days) - 1}):
        g.append(f'<text x="{X(i):.1f}" y="{h - 12}" text-anchor="middle" font-size="11" fill="{MUTED}">'
                 f'{escape(_md(days[i]))}</text>')
    gaps = set()
    order = {"within": 0, "no_data": 1, "outside": 2}
    for e, s in sorted(series, key=lambda x: order.get(x[0].get("state"), 1)):
        st = e.get("state")
        col = BURG if st == "outside" else (GOLD if st == "no_data" else PINE)
        sw = 2 if st == "outside" else 1.4
        op = 0.95 if st == "outside" else 0.5
        dash = ' stroke-dasharray="4 3"' if st == "no_data" else ""
        segs, cur = [], []
        started = False
        for i, d in enumerate(days):
            if d in s:
                cur.append(f"{X(i):.1f},{Y(s[d]):.1f}")
                started = True
            else:
                if started and any(dd > d for dd in s):
                    gaps.add(i)
                if cur:
                    segs.append(cur)
                cur = []
        if cur:
            segs.append(cur)
        for seg in segs:
            if len(seg) == 1:
                x, y = seg[0].split(",")
                g.append(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{col}" opacity="{op}"><title>{escape(e["tag"])}</title></circle>')
            else:
                g.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{col}" stroke-width="{sw}" '
                         f'opacity="{op}"{dash}><title>{escape(e["tag"])}</title></polyline>')
    for i in sorted(gaps):
        g.append(f'<text x="{X(i):.1f}" y="{pt + ih + 13}" text-anchor="middle" font-size="11" fill="{BURG}">&#215;</text>')
    series = [x for x in series if x[1]]
    desc = f"Exact match with the reference each night for {len(series)} endpoints serving {nice_name(m)}."
    return (f'<svg id="{cid}" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="{cid}-d" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter,system-ui,sans-serif">'
            f'<desc id="{cid}-d">{escape(desc)}</desc>{"".join(g)}</svg>')


def chart_scatter(m: dict[str, Any], cid: str, w: int = 760, h: int = 340) -> str:
    """Blended price against agreement with the reference. Cheap and outside sits low left."""
    pts = [(e, blended(e), agreement(m, e)) for e in m["endpoints"]]
    pts = [p for p in pts if p[1] is not None and p[2] is not None]
    if not pts:
        return '<p class="muted">No public results yet. They publish as each provider\'s notice period ends.</p>'
    xs = [p[1] for p in pts]
    ys = [p[2] for p in pts]
    xmax = max(xs) * 1.12
    ylo = max(0, int(min(ys) // 10 * 10) - 5)
    yhi = min(100, int(max(ys) // 10 * 10) + 10)
    pl, pr, pt, pb = 44, 18, 14, 40
    iw, ih = w - pl - pr, h - pt - pb

    def X(v: float) -> float:
        return pl + iw * v / xmax

    def Y(v: float) -> float:
        return pt + ih * (1 - (v - ylo) / max(1, yhi - ylo))

    g = []
    for t in range(ylo, yhi + 1, 10):
        g.append(f'<line x1="{pl}" y1="{Y(t):.1f}" x2="{w - pr}" y2="{Y(t):.1f}" stroke="{LINE}"/>'
                 f'<text x="{pl - 6}" y="{Y(t) + 4:.1f}" text-anchor="end" font-size="11" fill="{MUTED}">{t}%</text>')
    step = _tick(xmax)
    v = 0.0
    while v <= xmax:
        g.append(f'<text x="{X(v):.1f}" y="{h - 20}" text-anchor="middle" font-size="11" fill="{MUTED}">${v:g}</text>')
        v = round(v + step, 4)
    g.append(f'<text x="{pl + iw / 2:.1f}" y="{h - 4}" text-anchor="middle" font-size="11" fill="{MUTED}">'
             f'Blended price per million tokens</text>')
    r = rows(m)
    label_tags = {e["tag"] for e in r["ranked"][:3] + r["outside"]}
    if len(pts) <= 12:
        label_tags = {p[0]["tag"] for p in pts}
    for e, x, y in sorted(pts, key=lambda p: p[0].get("state") == "outside"):
        st = e.get("state")
        col = BURG if st == "outside" else (GOLD if st == "no_data" else PINE)
        g.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="{col}" fill-opacity=".85" stroke="{PANEL}">'
                 f'<title>{escape(e["tag"])}: {money(x)} blended, {pct(y)}</title></circle>')
        if e["tag"] in label_tags:
            g.append(f'<text x="{X(x) + 8:.1f}" y="{Y(y) + 4:.1f}" font-size="10.5" fill="{PINE_DEEP}">'
                     f'{escape(e["tag"].split("/")[0])}</text>')
    desc = f"Blended price against agreement with the reference for {len(pts)} endpoints serving {nice_name(m)}."
    return (f'<svg id="{cid}" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="{cid}-d" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter,system-ui,sans-serif">'
            f'<desc id="{cid}-d">{escape(desc)}</desc>{"".join(g)}</svg>')


def chart_quant(models: list[dict[str, Any]], cid: str, w: int = 760) -> str:
    """Declared quantization against measured state, all models."""
    buckets: dict[str, dict[str, int]] = {}
    for m in models:
        for e in m["endpoints"]:
            q = e.get("declared_quant") or "unknown"
            st = e.get("state") if e.get("state") in ("within", "outside") else "no_data"
            buckets.setdefault(q, {"within": 0, "outside": 0, "no_data": 0})[st] += 1
    order = sorted(buckets, key=lambda q: -sum(buckets[q].values()))
    rh, pl = 30, 96
    h = rh * len(order) + 40
    mx = max(sum(b.values()) for b in buckets.values())
    iw = w - pl - 50
    g = []
    for i, q in enumerate(order):
        y = 10 + i * rh
        x = pl
        g.append(f'<text x="{pl - 10}" y="{y + 15}" text-anchor="end" font-size="12" fill="{PINE_DEEP}">{escape(q)}</text>')
        for st, col in (("within", PINE), ("no_data", GOLD), ("outside", BURG)):
            n = buckets[q][st]
            if not n:
                continue
            bw = iw * n / mx
            g.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="20" fill="{col}"><title>{q}: {n} {STATE_LABEL[st].lower()}</title></rect>')
            if bw > 18:
                g.append(f'<text x="{x + bw / 2:.1f}" y="{y + 14}" text-anchor="middle" font-size="11" fill="{CREAM}">{n}</text>')
            x += bw
        g.append(f'<text x="{x + 6:.1f}" y="{y + 14}" font-size="11" fill="{MUTED}">{sum(buckets[q].values())}</text>')
    return (f'<svg id="{cid}" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="{cid}-d" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter,system-ui,sans-serif">'
            f'<desc id="{cid}-d">Endpoints by declared quantization, split by measured state, all models.</desc>'
            f'{"".join(g)}</svg>')


def _tick(mx: float) -> float:
    for s in (0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10):
        if mx / s <= 7:
            return s
    return 20


def _md(d: str) -> str:
    dt = date.fromisoformat(d)
    return dt.strftime("%b ") + str(dt.day)


# ---------------------------------------------------------------- HTML


def head(title: str, desc: str, url: str, og_img: str | None, preview: bool, depth: str) -> str:
    robots = "noindex,nofollow" if preview else "index,follow,max-snippet:-1,max-image-preview:large"
    card = "summary_large_image" if og_img else "summary"
    img = ""
    if og_img:
        img = (f'<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200">'
               f'<meta property="og:image:height" content="630"><meta name="twitter:image" content="{og_img}">')
    return f"""<!doctype html>
<html lang="en">
<!-- generated by probe.site; edit probe/site.py, not this file -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Bitdepth">
<meta property="og:url" content="{url}"><meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta name="twitter:card" content="{card}"><meta name="twitter:site" content="@bitdepthdev">
<meta name="twitter:title" content="{escape(title)}"><meta name="twitter:description" content="{escape(desc)}">
{img}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{depth}assets/board.css">
<link rel="stylesheet" href="/assets/chrome.css">
</head>
<body>
"""


LOGO = ('<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><rect x="1" y="1" width="26" height="26" rx="3" fill="none" '
        'stroke="#F4EEE2" stroke-width="1.5"></rect><rect x="6" y="16" width="3" height="6" fill="#F4EEE2"></rect>'
        '<rect x="12.5" y="11" width="3" height="11" fill="#F4EEE2"></rect><rect x="19" y="6" width="3" height="16" fill="#D9B45A"></rect></svg>')
NAV_LINKS = [("/leaderboard", "Leaderboard", "board"), ("/method", "Method", "method"),
             ("/blog", "Research", "article"), ("/about", "About", "about")]


def nav(base: str, current: str) -> str:
    """The one site header. Every page carries it: generated pages call it, hand-written pages get it from sync_chrome."""
    links = [(base + "/", "Leaderboard", "board"), (base + "/charts", "Charts", "charts")] if base else NAV_LINKS
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{l}</a>' for h, l, k in links)
    cta = "" if base else '<a class="bd-cta" href="mailto:hello@bitdepth.dev?subject=Bitdepth%20ratings">Contact us</a>'
    return (f'<header class="bd-top"><div class="bd-w"><a class="bd-brand" href="{base}/">{LOGO}Bitdepth</a>'
            f'<nav class="bd-nav" aria-label="Site">{items}{cta}</nav></div></header>\n')


def banner(preview: bool) -> str:
    if not preview:
        return ""
    return ('<div class="pvbar">Preview with placeholder data. Provider names are letters and every number is '
            'synthetic. Real grades replace this after the fourteen-night read.</div>\n')


def share(cid: str, title: str, tweet: str, url: str, png: str | None = None) -> str:
    attrs = f'data-target="{cid}" data-title="{escape(title)}" data-tweet="{escape(tweet)}" data-url="{escape(url)}"'
    if png:
        attrs += f' data-png="{escape(png)}"'
    return (f'<div class="share" {attrs}><button type="button" data-act="link">Copy link</button>'
            f'<button type="button" data-act="copyimg">Copy image</button>'
            f'<button type="button" data-act="png">PNG</button>'
            f'<button type="button" data-act="x">Share on X</button></div>')


def cite(url: str, as_of: str) -> str:
    return f'<p class="cite">Cite: Bitdepth &middot; {escape(url.replace("https://", ""))} &middot; as of {_md(as_of)}, {as_of[:4]}</p>'


def grade_cell(e: dict[str, Any]) -> str:
    """The letter, with what would change it on hover; Pending during the provider notice period."""
    g = e.get("grade")
    if g in (None, "U"):
        return '<span class="muted" title="Too few measured nights for a letter">U</span>'
    if g == "pending":
        return '<span class="muted" title="Rated, held during the provider notice period">Pending</span>'
    tip = " ".join(e.get("grade_what_would_change") or []) or e.get("grade_reason") or ""
    return f'<b title="{escape(tip)}">{escape(g)}</b>'


def table(m: dict[str, Any], limit: int | None = None) -> str:
    r = rows(m)
    pc = primary(m)
    pc_label = {"exact": "Exact match", "string": "String match"}.get(pc, pc)
    head_ = (f'<thead><tr><th class="n">#</th><th>Endpoint</th><th><a href="/method#definitions">Rating</a></th><th class="r">Right answers,<br>last 7 nights</th><th>Declared</th><th class="r">{pc_label},<br>all nights</th>'
             f'<th class="r">Self-agree</th><th class="r">Nights</th><th>Drift</th><th class="r">$ in / out per M</th>'
             f'<th class="r">Quality-adjusted</th><th>State</th></tr></thead>')
    body = []

    def tr(e: dict[str, Any], rank: str) -> str:
        st = e.get("state", "no_data")
        label = STATE_LABEL.get(st, st)
        if st == "no_data" and (e.get("nights") or 0) >= MIN_NIGHTS:
            label = "No rating tonight"
        elif st == "no_data":
            label = f"First look, {e.get('nights') or 0} night{'s' if (e.get('nights') or 0) != 1 else ''}"
        gone = delisted(m, e)
        if gone:
            label += f", not listed since {_md(gone)}"
        changed = ' <span class="chg" title="Declared quantization changed during the period">changed</span>' if e.get("declared_changed") else ""
        return (f'<tr class="s-{st}"><td class="n">{rank}</td><td class="ep">{escape(e["tag"])}</td>'
                f'<td>{grade_cell(e)}</td><td class="r b">{right_cell(e)}</td>'
                f'<td>{escape(e.get("declared_quant") or "unknown")}{changed}</td>'
                f'<td class="r">{pct(agreement(m, e))}</td><td class="r">{pct(e.get("self_agree"))}</td>'
                f'<td class="r">{e.get("nights") or 0}</td><td>{drift_word(e)}</td>'
                f'<td class="r">{money(e.get("price_in_per_m"))} / {money(e.get("price_out_per_m"))}</td>'
                f'<td class="r b">{money(qa_price(m, e))}</td><td><span class="st st-{st}">{escape(label)}</span></td></tr>')

    ranked = r["ranked"] if limit is None else r["ranked"][:limit]
    for i, e in enumerate(ranked, 1):
        body.append(tr(e, str(i)))
    if limit is None:
        if r["first"]:
            body.append(f'<tr class="div"><td colspan="12">Not rated tonight</td></tr>')
            body.extend(tr(e, "") for e in r["first"])
        if r["outside"]:
            body.append('<tr class="div out"><td colspan="12">Rated C or D</td></tr>')
            body.extend(tr(e, "") for e in r["outside"])
        if r["held"]:
            body.append('<tr class="div"><td colspan="12">In notice period: the letter and scores publish once the provider has had five business days</td></tr>')
            body.extend(tr(e, "") for e in r["held"])
    return f'<div class="tw"><table class="board">{head_}<tbody>{"".join(body)}</tbody></table></div>'


def untrusted_table(m: dict[str, Any]) -> str:
    """Endpoints under a trust flag (delisted, lost ZDR, open incident), with the reason and source link."""
    items = m.get("untrusted") or []
    if not items:
        return ""
    body = []
    for u in items:
        src = u.get("source_url")
        link = f'<a href="{escape(src)}" rel="nofollow noopener">source</a>' if src else ""
        body.append(f'<tr class="s-untrusted"><td class="ep">{escape(u["tag"])}</td><td>{escape(u["reason"])}</td><td>{link}</td></tr>')
    return ('<div class="sec" id="untrusted"><div class="k">Trust gate</div><h2>Not probed, not routed.</h2>'
            '<p class="muted">Endpoints delisted by OpenRouter, dropped from its Zero Data Retention list, or whose provider has an open incident. '
            'Past grades are kept; these endpoints are left off every route list until the flag clears.</p>'
            '<div class="tw"><table class="board"><thead><tr><th>Endpoint</th><th>Reason</th><th>Source</th></tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div></div>')


def footer() -> str:
    """The one site footer. Everything that is not in the top menu is reachable from here."""
    return """<footer class="bd-foot"><div class="bd-w"><div class="bd-cols">
<div><b class="bd-fm">Bitdepth</b>Ratings for AI inference endpoints.</div>
<div><b>Ratings</b><a href="/leaderboard">Leaderboard</a><a href="/charts">Charts</a><a href="/method">Method</a><a href="/method#policy">Publication policy</a></div>
<div><b>Resources</b><a href="/blog">Research</a><a href="/questions">Questions</a><a href="/market">Market</a><a href="/api-access">Data and API</a><a href="/bill-savings">Bill savings</a></div>
<div><b>Company</b><a href="/about">About</a><a href="/privacy">Privacy</a><a href="mailto:hello@bitdepth.dev">hello@bitdepth.dev</a></div>
</div><div class="bd-fine"><p>Bitdepth ratings are opinions of measured output quality against a stated reference. They are not investment advice and do not describe the intent of any provider. Listed prices are read from OpenRouter.</p>
<p>&copy; 2026 Autumn Sun LLC, 30 N Gould St, Ste R, Sheridan, WY 82801</p></div></div></footer>
"""


# Hand-written pages, and the menu item each one lights up.
HAND_PAGES = {"method": "method", "about": "about", "privacy": "", "api-access": "", "pricing": "", "market": "", "watch": "",
              "watch/thanks": "", "questions": "article", "questions/fp8-fp4-bf16": "article",
              "questions/same-model-different-answers": "article"}
CHROME_CSS = '<link rel="stylesheet" href="/assets/chrome.css">'


def sync_chrome(site: Path) -> list[Path]:
    """Give every hand-written page the same header, footer and stylesheet as the generated ones."""
    done = []
    for rel, current in HAND_PAGES.items():
        p = site / rel / "index.html"
        if not p.exists():
            continue
        t = p.read_text()
        t = re.sub(r'<header class="(?:top|bd-top)">.*?</header>\s*', "", t, flags=re.S)
        t = re.sub(r'<div class="subnav">.*?</div></div>\s*', "", t, flags=re.S)
        t = re.sub(r'<footer\b.*?</footer>\s*', "@@FOOT@@", t, flags=re.S)
        t = re.sub(r'<div class="finelines">.*?</div>\s*</div>\s*', "", t, flags=re.S)
        t = re.sub(r"<body>\s*", lambda _: "<body>\n" + nav("", current), t, count=1)
        t = t.replace("@@FOOT@@", footer()) if "@@FOOT@@" in t else t.replace("</body>", footer() + "</body>")
        if CHROME_CSS not in t:
            t = t.replace("</head>", CHROME_CSS + "\n</head>", 1)
        if t != p.read_text():
            p.write_text(t)
        done.append(p)
    return done


def method_cards() -> str:
    return f"""<div class="method">
<div class="m"><h3>The reference</h3><p>For each model, the answer most endpoints declaring full precision (bf16 or fp16) give at temperature zero. Where fewer than two declare it, the plurality answer across all endpoints. <a href="/method">Method</a>.</p></div>
<div class="m"><h3>Right answers</h3><p>The share of prompts answered correctly against a fixed answer key over the last 7 measured nights. This is the task accuracy column behind each letter. Exact match is a different measure: how often an endpoint gives the reference answer, averaged over every night since it was first listed. The two can be far apart when an endpoint has changed.</p></div>
<div class="m"><h3>Agreement and self-agreement</h3><p>Agreement is how often an endpoint gives the reference answer. Self-agreement is how often it gives its own answer twice. An endpoint that agrees with itself far more than with the reference is serving something different.</p></div>
<div class="m"><h3>How rank works</h3><p>Endpoints rated A or B are ranked by quality-adjusted price: the blended price, (3 &times; input + output) &divide; 4 per million tokens, divided by agreement. A cheap endpoint rated C or D is never shown as the cheapest.</p></div>
<div class="m"><h3>First look</h3><p>An endpoint needs {MIN_NIGHTS} nights before it is ranked. Until then it shows its night count and its numbers, with no rank.</p></div>
<div class="m"><h3>Drift</h3><p>The mean of the last three nights against the first three. A move of more than 10 points reads as improving or worsening; anything smaller is stable.</p></div>
<div class="m"><h3>How to cite</h3><p>Every chart and table carries a cite line with the date. Copy it with the figure. Wrong model name or missing endpoint? <a href="mailto:hello@bitdepth.dev?subject=Leaderboard%20correction">Tell us</a>.</p></div>
</div>"""


def page_board(data: dict[str, Any], base: str, depth: str, preview: bool, abs_base: str) -> str:
    ms = lead_order(data["models"])
    as_of = data["index"]["as_of"]
    n_ep = sum(len(m["endpoints"]) for m in ms)
    letters = [e.get("grade") for m in ms for e in m["endpoints"]]
    n_public = sum(1 for g in letters if g in ("A", "B", "C", "D"))
    n_rated = n_public + letters.count("pending")
    nights = data["index"].get("nights", max(model_nights(m) for m in ms))
    url = abs_base + ("/" if base else "/leaderboard")
    title = "Leaderboard: AI inference hosts rated A to D | Bitdepth"
    desc = ("Every OpenRouter endpoint for each open-weight model, graded nightly against a published reference "
            "and ranked by quality-adjusted price.")
    h = [head(title, desc, url, abs_base + "/og/board.png", preview, depth), banner(preview), nav(base, "board")]
    h.append(f"""<section class="hero"><div class="wrap hero-wrap">
<div><div class="kick">Updated nightly</div><h1>The leaderboard.</h1>
<p class="sub">Every host of each open-weight model, rated A to D. Same prompts, every night. Pending means the host is still in its notice period. Its letter and scores stay private until then.</p></div>
<div class="asof">Last run <b>{_md(as_of)}, {as_of[:4]}</b><br>{nights} nights measured</div>
</div></section>
<div class="tiles"><div class="wrap tiles-wrap">
<div class="tile"><div class="v">{n_ep}</div><div class="l">endpoints measured</div></div>
<div class="tile"><div class="v">{len(ms)}</div><div class="l">open-weight models</div></div>
<div class="tile"><div class="v">{n_rated}</div><div class="l">rated: {n_public} public and {n_rated - n_public} pending</div></div>
</div></div>
<main class="wrap body">""")
    # cheapest real endpoint per model
    cards = []
    for m in ms:
        r = rows(m)
        top = r["ranked"][:3]
        lis = "".join(f'<li><span>{i}</span><b>{escape(e["tag"])}</b><em>{money(qa_price(m, e))}</em></li>' for i, e in enumerate(top, 1))
        if not lis:
            lis = '<li class="fl">In notice period.</li>' if r["held"] else f'<li class="fl">First look, {model_nights(m)} night{"s" if model_nights(m) != 1 else ""}. Ranked from {MIN_NIGHTS}.</li>'
        cards.append(f'<a class="mc" href="{base}/m/{slug_of(m)}"><div class="mh"><h3>{escape(nice_name(m))}</h3>'
                     f'<span>{len(m["endpoints"])} endpoints</span></div><p class="hl">{escape(headline(m))}</p>'
                     f'<ol>{lis}</ol><div class="more">Full table and charts &rarr;</div></a>')
    # tabs
    tabs = "".join(f'<button type="button" role="tab" data-tab="t-{slug_of(m)}"{" aria-selected=\"true\"" if i == 0 else ""}>{escape(nice_name(m))}</button>' for i, m in enumerate(ms))
    panels = []
    for i, m in enumerate(ms):
        sid = f"t-{slug_of(m)}"
        murl = f"{abs_base}/m/{slug_of(m)}"
        panels.append(f'<div class="panel" id="{sid}" role="tabpanel"{"" if i == 0 else " hidden"}>'
                      f'<div class="ph"><p class="hl">{escape(headline(m))}</p>{share(sid + "-tbl", nice_name(m) + " endpoint leaderboard", headline(m), murl, f"{abs_base}/og/{slug_of(m)}.png")}</div>'
                      f'<div id="{sid}-tbl">{table(m)}</div>{cite(murl, m.get("as_of", as_of))}'
                      f'<p class="src">Reference: {escape(m.get("reference_rule", ""))}. <a href="{base}/m/{slug_of(m)}">Open the {escape(nice_name(m))} page</a>.</p></div>')
    h.append(f'<div class="sec" id="board"><div class="k">The board</div><h2>Pick a model.</h2>'
             f'<div class="tabs" role="tablist">{tabs}</div>{"".join(panels)}</div>')
    h.append('<div class="sec"><div class="k">Best value</div><h2>Per model, the best price for the right answer.</h2>'
             f'<div class="mcards">{"".join(cards)}</div></div>')
    h.append(findings(ms, base, abs_base, as_of))
    h.append(f'<div class="sec"><div class="k">Method</div><h2>How this board is measured.</h2>{method_cards()}</div>')
    h.append(f"""<div class="sec two-up">
<div class="m dark"><h3>Get the data</h3><p>The same figures as JSON, one file per model, rewritten every night.</p><code>{SITE}/data/v1/index.json</code></div>
<div class="m"><h3>Serve one of these models?</h3><p>Endpoints that match the reference can carry the Graded by Bitdepth badge, linked to their row. To add an endpoint, correct a listing or ask about grades and data for your routes, <a href="mailto:hello@bitdepth.dev?subject=Endpoint%20listing">write to us</a>.</p></div>
</div>""")
    h.append("</main>")
    h.append(footer())
    h.append(f'<script src="{depth}assets/share.js" defer></script></body></html>\n')
    return "".join(h)


def findings(ms: list[dict[str, Any]], base: str, abs_base: str, as_of: str) -> str:
    """What the board found: the model with the most endpoints outside the reference, and the biggest drift."""
    out = []
    lead = next((m for m in ms if not is_first_look(m) and lettered(rows(m)["outside"])), None)
    if lead:
        r = rows(lead)
        lis = "".join(
            f'<div style="display:flex;gap:12px;padding:6px 0;border-bottom:1px solid {LINE}"><b style="flex:1">{escape(e["tag"])}</b>'
            + f'<span style="width:64px;text-align:right">{right_cell(e)}</span>'
            + f'<span class="muted" style="width:170px">{"not listed since " + _md(delisted(lead, e)) if delisted(lead, e) else "still listed"}</span></div>'
            for e in lettered(r["outside"]))
        sent = outside_sentence(lead)
        murl = f"{abs_base}/m/{slug_of(lead)}"
        out.append(f'<div class="card" id="f-out"><div class="ch"><h3>{escape(nice_name(lead))}: rated C or D</h3>'
                   f'{share("f-out", nice_name(lead) + ": rated C or D", sent, murl, f"{abs_base}/og/{slug_of(lead)}.png")}</div>'
                   f'<p class="hl">{escape(sent)}</p><div style="margin:12px 0">{lis}</div><p class="muted">Right answers against the answer key, last 7 nights.</p>'
                   f'{cite(murl, lead.get("as_of", as_of))}<div class="more"><a href="{base}/m/{slug_of(lead)}">Full table &rarr;</a></div></div>')
    pick = drift_pick(ms)
    if pick:
        m, e = pick
        sent = drift_sentence(m, e)
        murl = f"{abs_base}/m/{slug_of(m)}"
        out.append(f'<div class="card chart" id="f-drift"><div class="ch"><h3>{escape(e["tag"])}, night by night</h3>'
                   f'{share("f-drift-c", e["tag"] + " against the other endpoints", sent, f"{abs_base}/charts#f-drift")}</div>'
                   f'<p class="hl">{escape(sent)}</p>{chart_drift(m, e, "f-drift-c")}{cite(abs_base + "/charts", m.get("as_of", as_of))}</div>')
    if not out:
        return ""
    return ('<div class="sec" id="findings"><div class="k">What the board found</div><h2>Same model name, different answers.</h2>'
            f'<div class="grid2">{"".join(out)}</div></div>')


def page_model(data: dict[str, Any], m: dict[str, Any], base: str, depth: str, preview: bool, abs_base: str) -> str:
    s = slug_of(m)
    url = f"{abs_base}/m/{s}"
    name = nice_name(m)
    as_of = m.get("as_of", data["index"]["as_of"])
    hl = headline(m)
    title = f"{name} on OpenRouter: which endpoint serves the real model | Bitdepth"
    h = [head(title, hl, url, f"{abs_base}/og/{s}.png", preview, depth), banner(preview), nav(base, "board")]
    r = rows(m)
    h.append(f"""<section class="hero"><div class="wrap hero-wrap">
<div><div class="kick">{escape(m["model"])} &middot; {len(m["endpoints"])} endpoints</div><h1>{escape(name)}</h1>
<p class="sub big">{escape(hl)}</p>
{share("og-" + s, name + " on Bitdepth", hl, url, f"{abs_base}/og/{s}.png").replace('class="share"', 'class="share dark"')}</div>
<div class="asof">Last run <b>{_md(as_of)}, {as_of[:4]}</b><br>{model_nights(m)} nights measured</div>
</div></section>
<div class="tiles"><div class="wrap tiles-wrap">
<div class="tile"><div class="v">{len(r["ranked"])}</div><div class="l">rated A or B</div></div>
<div class="tile"><div class="v">{len(r["first"]) + len(r["held"])}</div><div class="l">not rated, or in a notice period</div></div>
<div class="tile"><div class="v">{len(r["outside"])}</div><div class="l">rated C or D</div></div>
</div></div>
<main class="wrap body">
<div class="sec" id="table"><div class="k">The board</div><h2>Every endpoint, named.</h2>
{share("tbl-" + s, name + " endpoint leaderboard", hl, url + "#table")}
<div id="tbl-{s}">{table(m)}</div>{cite(url, as_of)}
<p class="src">Reference: {escape(m.get("reference_rule", ""))}. State rule: {escape(m.get("state_rule", ""))}</p></div>
{untrusted_table(m)}
<div class="sec" id="price"><div class="k">Price against agreement</div><h2>Cheap and wrong sits low on the left.</h2>
<div class="card chart"><div class="ch"><p class="muted">Each dot is one endpoint. Across: blended price per million tokens. Up: agreement with the reference.</p>
{share("sc-" + s, name + ": price against agreement", hl, url + "#price")}</div>
<div class="legend"><span class="lg pine"></span>Rated A or B<span class="lg gold"></span>First look or in notice period<span class="lg burg"></span>Rated C or D</div>
{chart_scatter(m, "sc-" + s)}{cite(url + "#price", as_of)}</div></div>
<div class="sec" id="nightly"><div class="k">Night by night</div><h2>Does an endpoint change?</h2>
<div class="card chart"><div class="ch"><p class="muted">Exact match with the reference each night, one line per endpoint. &#215; marks a night with no row.</p>
{share("ag-" + s, name + ": agreement night by night", hl, url + "#nightly")}</div>
<div class="legend"><span class="lg pine"></span>Rated A or B<span class="lg gold"></span>First look or in notice period<span class="lg burg"></span>Rated C or D</div>
{chart_agreement(m, "ag-" + s)}{cite(url + "#nightly", as_of)}</div></div>
<div class="sec" id="badge"><div class="k">For providers</div><h2>Graded by Bitdepth.</h2>
<div class="two-up"><div class="m"><p>An endpoint that matches the reference can show this badge on its docs or pricing page. It links back to its row here, and it updates every night.</p>
<img src="{base}/badge/sample.svg" height="48" alt="Graded by Bitdepth badge sample"></div>
<div class="m"><p>Badge code for a matching endpoint, after the first ranked read:</p><code>&lt;a href="{url}"&gt;&lt;img src="{abs_base}/badge/{s}/PROVIDER.svg" alt="Graded by Bitdepth"&gt;&lt;/a&gt;</code></div></div></div>
<div class="sec"><div class="k">Method</div><h2>How this page is measured.</h2>{method_cards()}</div>
</main>""")
    h.append(footer())
    h.append(f'<script src="{depth}assets/share.js" defer></script></body></html>\n')
    return "".join(h)


def page_charts(data: dict[str, Any], base: str, depth: str, preview: bool, abs_base: str) -> str:
    ms = data["models"]
    as_of = data["index"]["as_of"]
    url = abs_base + "/charts"
    title = "Inference endpoints over time, in charts | Bitdepth"
    desc = "Agreement with a published reference, price and declared quantization for every OpenRouter endpoint, nightly."
    h = [head(title, desc, url, abs_base + "/og/board.png", preview, depth), banner(preview), nav(base, "charts")]
    ms = lead_order(ms)
    graded = [m for m in ms if not is_first_look(m)] or ms
    lead = next((m for m in graded if rows(m)["outside"]), graded[0])
    finding = outside_sentence(lead) if rows(lead)["outside"] else headline(lead)
    h.append(f"""<section class="hero"><div class="wrap hero-wrap">
<div><div class="kick">Charts &middot; endpoints over time</div><h1>Inference endpoints, in charts.</h1>
<p class="sub">Every chart is drawn from the nightly probe. Free to view, free to cite, free to share. Each one exports clean for X, a deck or a memo.</p></div>
<div class="thought"><div class="tk">Finding of the night &middot; {_md(as_of)}</div><p id="fon">{escape(finding)}</p>
{share("fon", "Finding of the night", finding, f"{abs_base}/m/{slug_of(lead)}", f"{abs_base}/og/{slug_of(lead)}.png")}</div>
</div></section>
<main class="wrap body">""")
    h.append(findings(ms, base, abs_base, as_of))
    for m in ms:
        s = slug_of(m)
        h.append(f'<div class="sec"><div class="k">{escape(nice_name(m))}</div>'
                 f'<div class="grid2">'
                 f'<div class="card chart" id="c-sc-{s}"><div class="ch"><h3>Price against agreement</h3>'
                 f'{share("csc-" + s, nice_name(m) + ": price against agreement", headline(m), url + "#c-sc-" + s)}</div>'
                 f'{chart_scatter(m, "csc-" + s, 560, 320)}{cite(url, m.get("as_of", as_of))}</div>'
                 f'<div class="card chart" id="c-ag-{s}"><div class="ch"><h3>Agreement night by night</h3>'
                 f'{share("cag-" + s, nice_name(m) + ": agreement night by night", headline(m), url + "#c-ag-" + s)}</div>'
                 f'{chart_agreement(m, "cag-" + s, 560, 300)}{cite(url, m.get("as_of", as_of))}</div>'
                 f'</div></div>')
    drift = data["drift"].get("items", [])
    dl = "".join(f'<li><b>{escape(it["tag"])}</b> on {escape(it["model"].split("/")[-1])}: {it["movement"]:+.1f} points</li>' for it in drift) \
        or "<li>No endpoint moved more than 10 points this period.</li>"
    h.append(f'<div class="sec"><div class="k">All models</div><div class="grid2">'
             f'<div class="card chart" id="c-quant"><div class="ch"><h3>Declared quantization against measured state</h3>'
             f'{share("cq", "Declared quantization against measured state", "What endpoints declare, against how they measure.", url + "#c-quant")}</div>'
             f'<div class="legend"><span class="lg pine"></span>Rated A or B<span class="lg gold"></span>First look or in notice period<span class="lg burg"></span>Rated C or D</div>'
             f'{chart_quant(ms, "cq", 560)}{cite(url, as_of)}</div>'
             f'<div class="card chart" id="c-drift"><div class="ch"><h3>Moved this period</h3></div>'
             f'<p class="muted">Mean exact match of the last three nights against the first three.</p><ul class="drift">{dl}</ul>{cite(url, as_of)}</div>'
             f'</div></div>')
    h.append("""<div class="sec"><div class="k">Glossary</div><h2>Speak the language.</h2><div class="method">
<div class="m"><h3>Endpoint</h3><p>One provider serving one model at one declared precision on OpenRouter.</p></div>
<div class="m"><h3>Declared quantization</h3><p>The precision the provider lists: bf16 or fp16 is full precision; fp8, fp4 and int4 are smaller and cheaper to run.</p></div>
<div class="m"><h3>Reference</h3><p>The answer the full-precision endpoints give. What every endpoint is graded against.</p></div>
<div class="m"><h3>Agreement</h3><p>The share of prompts where an endpoint gives the reference answer.</p></div>
<div class="m"><h3>Quality-adjusted price</h3><p>Blended price divided by agreement. What a correct answer costs.</p></div>
<div class="m"><h3>Drift</h3><p>An endpoint whose answers move over the period, measured against its own first nights.</p></div>
</div></div>
</main>""")
    h.append(footer())
    h.append(f'<script src="{depth}assets/share.js" defer></script></body></html>\n')
    return "".join(h)


# ---------------------------------------------------------------- images


def _font(name: str, size: int):
    from PIL import ImageFont

    return ImageFont.truetype(str(FONTS / name), size)


def _wrap(draw, text: str, font, width: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def og_model(m: dict[str, Any], path: Path, preview: bool) -> None:
    from PIL import Image, ImageDraw

    W, H = 1200, 630
    im = Image.new("RGB", (W, H), PINE)
    d = ImageDraw.Draw(im)
    kick = _font("Inter-SemiBold.otf", 22)
    serif = _font("DejaVuSerif.ttf", 40)
    body = _font("Inter-Regular.otf", 24)
    mono = _font("Inter-SemiBold.otf", 24)
    small = _font("Inter-Regular.otf", 20)
    d.text((64, 52), ("BITDEPTH  ·  " + nice_name(m).upper()), font=kick, fill=GOLD)
    hl = headline(m)
    y = 100
    lines = _wrap(d, hl, serif, W - 128)
    if len(lines) > 4:
        serif = _font("DejaVuSerif.ttf", 32)
        lines = _wrap(d, hl, serif, W - 128)[:5]
    for ln in lines:
        d.text((64, y), ln, font=serif, fill=CREAM)
        y += serif.size + 12
    y = max(y + 18, 350)
    r = rows(m)
    top = r["ranked"][:3] or r["first"][:3]
    d.line((64, y, W - 64, y), fill="#3C5A4C", width=2)
    y += 14
    d.text((64, y), "ENDPOINT", font=small, fill=SAGE)
    d.text((640, y), "DECLARED", font=small, fill=SAGE)
    d.text((W - 64, y), "QUALITY-ADJUSTED $/M", font=small, fill=SAGE, anchor="ra")
    y += 36
    for i, e in enumerate(top, 1):
        d.text((64, y), f"{i if r['ranked'] else '·'}  {e['tag']}", font=mono, fill=CREAM)
        d.text((640, y), e.get("declared_quant") or "unknown", font=body, fill=SAGE)
        d.text((W - 64, y), money(qa_price(m, e)), font=mono, fill=GOLD, anchor="ra")
        y += 42
    as_of = m.get("as_of", "")
    foot = f"bitdepth.dev/m/{slug_of(m)}   ·   as of {_md(as_of)}, {as_of[:4]}   ·   {model_nights(m)} nights"
    if preview:
        foot = "PREVIEW · PLACEHOLDER DATA · NOT A MEASUREMENT"
    d.text((64, H - 52), foot, font=small, fill=SAGE)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, optimize=True)


def og_board(data: dict[str, Any], path: Path, preview: bool) -> None:
    from PIL import Image, ImageDraw

    W, H = 1200, 630
    im = Image.new("RGB", (W, H), PINE)
    d = ImageDraw.Draw(im)
    d.text((64, 60), "BITDEPTH  ·  ENDPOINT LEADERBOARD", font=_font("Inter-SemiBold.otf", 22), fill=GOLD)
    d.text((64, 110), "Who actually serves", font=_font("DejaVuSerif.ttf", 72), fill=CREAM)
    d.text((64, 196), "the model.", font=_font("DejaVuSerif.ttf", 72), fill=CREAM)
    ms = data["models"]
    n_ep = sum(len(m["endpoints"]) for m in ms)
    letters = [e.get("grade") for m in ms for e in m["endpoints"]]
    n_public = sum(1 for g in letters if g in ("A", "B", "C", "D"))
    n_rated = n_public + letters.count("pending")
    stats = [(str(n_ep), "endpoints measured"), (str(len(ms)), "open-weight models"), (str(n_rated), "rated A to D")]
    x = 64
    for v, l in stats:
        d.text((x, 360), v, font=_font("Inter-SemiBold.otf", 64), fill=CREAM)
        d.text((x, 440), l, font=_font("Inter-Regular.otf", 22), fill=SAGE)
        x += 360
    foot = f"bitdepth.dev   ·   graded nightly against a published reference   ·   as of {data['index']['as_of']}"
    if preview:
        foot = "PREVIEW · PLACEHOLDER DATA · NOT A MEASUREMENT"
    d.text((64, H - 56), foot, font=_font("Inter-Regular.otf", 20), fill=SAGE)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, optimize=True)


def badge_svg(model_name: str, as_of: str, url: str) -> str:
    raw = f"{model_name} · matches reference · {as_of}"
    line2 = escape(raw)
    bw = max(200, int(len(raw) * 6.9) + 28)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{bw}" height="48" viewBox="0 0 {bw} 48" role="img" aria-label="Graded by Bitdepth, {line2}">'
        f'<title>Graded by Bitdepth: {line2}</title>'
        f'<rect width="{bw}" height="48" rx="6" fill="{PINE}"/>'
        f'<text x="14" y="20" fill="{CREAM}" font-family="Georgia,serif" font-size="14">Graded by Bitdepth</text>'
        f'<text x="14" y="38" fill="{GOLD}" font-family="ui-monospace,monospace" font-size="11">{line2}</text>'
        "</svg>\n"
    )


# ---------------------------------------------------------------- savings home page and sample report

# The Nov 13, 2026 routine-jobs test (data/routine/2026-11-13-pass2/report.md). Fixed: it is a dated result,
# not a nightly number. "after" is the cheapest model that passed every run, or None when none did.
ROUTINE_TEST = [
    {"job": "Monitoring", "when": "every 15 min", "calls": 2880, "before": 119.52, "after": 1.52, "model": "gpt-oss-120b", "test": "10 of 10"},
    {"job": "Ticket tagging", "when": "50 batches a day", "calls": 1500, "before": 63.14, "after": 0.69, "model": "gpt-oss-120b", "test": "10 of 10"},
    {"job": "Status check", "when": "every 30 min", "calls": 1440, "before": 57.57, "after": 2.65, "model": "DeepSeek V4 Pro", "test": "10 of 10"},
    {"job": "Daily briefing", "when": "once a day", "calls": 300, "before": 12.24, "after": 0.12, "model": "gpt-oss-120b", "test": "10 of 10"},
    {"job": "Inbox digest", "when": "once a day", "calls": 150, "before": 6.06, "after": None, "model": "None passed every run", "test": "9 of 10 and 7 of 10"},
]
ROUTINE_DATE = "Nov 13, 2026"
ROUTINE_BASELINE = "Claude Sonnet 5.5"
HEADLINE = "Cut your AI bill. Keep the quality."

# The article on the same test. Per job: calls a month, the baseline's monthly cost, then monthly cost and passes for
# DeepSeek V4 Pro and gpt-oss-120b on the two cheapest allowed hosts, and the answer. Same source file as ROUTINE_TEST.
ARTICLE_PATH = "blog/five-routine-ai-jobs"
ARTICLE_DATE = "Nov 18, 2026"
ARTICLE_DATE_ISO = "2026-11-18"
ARTICLE_ROWS = [
    ("Status check", 1440, 57.57, 2.65, "10 of 10", 0.58, "9 of 10", "Switch to DeepSeek V4 Pro"),
    ("Monitoring", 2880, 119.52, 7.89, "9 of 10", 1.52, "10 of 10", "Switch to gpt-oss-120b"),
    ("Inbox digest", 150, 6.06, 0.30, "9 of 10", 0.06, "7 of 10", "Keep"),
    ("Daily briefing", 300, 12.24, 0.53, "10 of 10", 0.12, "10 of 10", "Switch to gpt-oss-120b"),
    ("Ticket tagging", 1500, 63.14, 3.52, "10 of 10", 0.69, "10 of 10", "Switch to gpt-oss-120b"),
]

WHERE_OPTIONS = ["OpenRouter", "Anthropic API", "OpenAI API", "Google Gemini API", "Hermes Agent or OpenClaw", "More than one"]
BILL_OPTIONS = ["Under $100", "$100 to $500", "$500 to $5,000", "Over $5,000"]
JOB_OPTIONS = ["Status checks", "Monitoring", "Tagging or sorting", "Pulling out data", "Summaries", "Something else"]


def routine_totals() -> tuple[float, float]:
    before = sum(r["before"] for r in ROUTINE_TEST)
    after = sum(r["after"] if r["after"] is not None else r["before"] for r in ROUTINE_TEST)
    return round(before, 2), round(after, 2)


def _money_card(note: str) -> str:
    """The one picture: the bill today as a long bar, the bill after as a short one, and the difference in large type."""
    before, after = routine_totals()
    moved = sum(1 for r in ROUTINE_TEST if r["after"] is not None)
    return f"""<div class="mcard">
<div class="mk">Five everyday AI jobs, one month</div>
<div class="mbars" role="img" aria-label="Five everyday AI jobs cost {money(before)} a month today and {money(after)} after {_word(moved).lower()} of them switch to cheaper models.">
<div class="mrow"><b>Today</b><div><i class="was" style="width:100%"></i></div><span>{money(before)}</span></div>
<div class="mrow"><b>After</b><div><i class="now" style="width:{after / before * 100:.2f}%"></i></div><span class="b">{money(after)}</span></div>
</div>
<div class="msave"><div class="big"><b>{money(before - after)}</b><span>saved every month</span></div>
<p>{_word(moved)} of the {_word(len(ROUTINE_TEST)).lower()} jobs switched. {_word(len(ROUTINE_TEST) - moved)} stayed put, because the cheaper models got it wrong.</p></div>
<p class="mnote">{note}</p>
</div>"""


def _word(n: int) -> str:
    return ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"][n] if 0 <= n < 10 else str(n)


def _answer(r: dict[str, Any], why: str = "") -> str:
    if r["after"] is None:
        return f'<span class="dot keep"></span>Keep{why}'
    return '<span class="dot"></span>Switch'


def _report_table(full: bool) -> str:
    """The job-by-job table. full adds the columns the sample report page shows."""
    before, after = routine_totals()
    head_ = ("<th scope=\"col\">Job</th>" + ("<th scope=\"col\" class=\"num\">Runs a month</th>" if full else "")
             + "<th scope=\"col\" class=\"num\">Today</th>" + ("<th scope=\"col\">Cheapest model that passed</th>" if full else "")
             + "<th scope=\"col\" class=\"num\">After</th>" + ("<th scope=\"col\">Test</th>" if full else "") + "<th scope=\"col\">Answer</th>")
    body = []
    for r in ROUTINE_TEST:
        keep = r["after"] is None
        body.append(f'<tr{" class=\"keep\"" if keep else ""}><td><b>{escape(r["job"])}</b> <small>{"" if full else "&middot; "}{escape(r["when"])}</small></td>'
                    + (f'<td class="num">{r["calls"]:,}</td>' if full else "")
                    + f'<td class="num was">{money(r["before"])}</td>'
                    + (f'<td>{escape(r["model"])}</td>' if full else "")
                    + f'<td class="num now">{money(r["before"] if keep else r["after"])}</td>'
                    + (f'<td>{escape(r["test"])}</td>' if full else "")
                    + f'<td>{_answer(r, "" if full else ". Cheaper models missed emails.")}</td></tr>')
    span = ' colspan="2"' if full else ""
    body.append(f'<tr class="tot"><td{span}>A month</td><td class="num was">{money(before)}</td>'
                + ("<td></td>" if full else "") + f'<td class="num now">{money(after)}</td><td{span}>You save {money(before - after)}</td></tr>')
    return f'<div class="rep-s"><table><thead><tr>{head_}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def _form() -> str:
    where = "".join(f"<option>{escape(o)}</option>" for o in WHERE_OPTIONS)
    bill = "".join(f"<option>{escape(o)}</option>" for o in BILL_OPTIONS)
    jobs = "".join(f'<label class="ck"><input type="checkbox" name="jobs" value="{escape(o)}">{escape(o)}</label>' for o in JOB_OPTIONS)
    return f"""<form class="rform" id="report-form" novalidate>
<div class="fld"><label for="f-email">Work email</label><input id="f-email" name="email" type="email" autocomplete="email" placeholder="you@company.com" required></div>
<div class="two"><div class="fld"><label for="f-where">Who you pay for AI</label><select id="f-where" name="where">{where}</select></div>
<div class="fld"><label for="f-bill">Monthly AI bill</label><select id="f-bill" name="bill">{bill}</select></div></div>
<fieldset><legend>What repeats</legend><div class="cks">{jobs}</div></fieldset>
<div class="hp" aria-hidden="true"><label for="f-website">Leave this empty</label><input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<button type="submit">Start my free report</button>
<p class="fnote" id="report-status" role="status" aria-live="polite">Next, an email that says exactly what to send. We delete your files once the report is sent.</p>
</form>"""


ICON = {
    "form": '<svg aria-hidden="true" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="2"></rect><path d="M8 8h8M8 12h8M8 16h5"></path></svg>',
    "test": '<svg aria-hidden="true" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h11M4 12h7M4 17h9"></path><path d="M16 14l2.5 2.5L22 12"></path></svg>',
    "bars": '<svg aria-hidden="true" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"></path></svg>',
}


HOME_TEMPLATE = ROOT / "probe" / "templates" / "home.html"
HERO_MODEL = "deepseek/deepseek-v4-pro"
GRADE_FILL = {"A": "#1E3B2F", "B": "#5E8F78", "C": "#B8902A", "D": "#7A2A35"}


def home_hero(data: dict[str, Any]) -> str:
    """The ratings monitor: one model's rated endpoints, listed output price against letter."""
    m = next((x for x in data["models"] if x.get("model") == HERO_MODEL), None)
    pts = [e for e in (m or {}).get("grade_distribution", [])
           if e.get("grade") in GRADE_FILL and e.get("price_out_per_m") is not None]
    if len(pts) < 3:  # the usual model has no letters tonight: show the one with the most
        m = max(data["models"], key=lambda x: len(x.get("grade_distribution", [])), default=None)
        pts = [e for e in (m or {}).get("grade_distribution", [])
               if e.get("grade") in GRADE_FILL and e.get("price_out_per_m") is not None]
    if not m or len(pts) < 3:
        return ""
    name = nice_name(m)
    lo = min(e["price_out_per_m"] for e in pts)
    hi = max(e["price_out_per_m"] for e in pts)
    x0, x1 = lo * 0.85, hi * 1.05

    def px(v: float) -> float:
        return round(60 + (v - x0) / (x1 - x0) * 370, 1)

    rows_y = {"A": 40, "B": 90, "C": 140, "D": 190}
    svg = [f'<svg viewBox="0 0 460 250" width="100%" role="img" aria-label="{name} endpoints: rating against listed output price, '
           f'${lo:.2f} to ${hi:.2f} per million tokens" style="display: block; padding: 10px 6px 0">']
    for g, y in rows_y.items():
        svg.append(f'<line x1="56" y1="{y}" x2="440" y2="{y}" stroke="#D9CFB8"></line>'
                   f'<text x="30" y="{y + 7}" font-size="20" font-weight="600" fill="{GRADE_FILL[g]}" font-family="Source Serif 4, Georgia, serif">{g}</text>')
    last: dict[str, tuple[float, int]] = {}
    for e in sorted(pts, key=lambda e: e["price_out_per_m"]):
        x = px(e["price_out_per_m"])
        px_prev, n = last.get(e["grade"], (-99.0, 0))
        n = n + 1 if x - px_prev < 16 else 0
        last[e["grade"]] = (x, n)
        y = rows_y[e["grade"]] + (0 if n == 0 else (10 if n % 2 else -10))
        svg.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{GRADE_FILL[e["grade"]]}" stroke="#FBF8F1" stroke-width="2"></circle>')
    svg.append('<line x1="56" y1="214" x2="440" y2="214" stroke="#A9A08C"></line>')
    for v in (lo, (lo + hi) / 2, hi):
        svg.append(f'<text x="{px(v)}" y="232" font-size="11" fill="#4E5B53" text-anchor="middle" font-family="Inter, sans-serif">${v:.2f}</text>')
    svg.append('<text x="248" y="248" font-size="11" fill="#4E5B53" text-anchor="middle" font-family="Inter, sans-serif">'
               'Listed output price, $ per million tokens</text></svg>')
    best = [e for e in pts if e["grade"] == "A"]
    cheapest_a = min((e["price_out_per_m"] for e in best), default=None)
    stats = [("Endpoints rated", str(len(pts))), ("Price range", f"${lo:.2f}-{hi:.2f}"),
             ("Lowest A-rated", f"${cheapest_a:.2f}" if cheapest_a is not None else "none")]
    cells = "".join(
        f'<div style="padding: 14px 20px;{" border-right: 1px solid #D9CFB8;" if i < 2 else ""}"><div style="font-size: 12px; color: #4E5B53">{k}</div>'
        f'<div style="font-family: \'JetBrains Mono\', monospace; font-size: 17px; font-weight: 500; white-space: nowrap">{v}</div></div>'
        for i, (k, v) in enumerate(stats))
    return f"""<figure style="margin: 0; background: #FBF8F1; color: #14291F; border-radius: 6px; box-shadow: 0 30px 60px rgba(0,0,0,0.35); overflow: hidden">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 16px 22px; border-bottom: 1px solid #D9CFB8; gap: 12px; flex-wrap: wrap">
<div style="display: flex; flex-direction: column; gap: 2px">
<span style="font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4E5B53">Ratings monitor</span>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-size: 20px; font-weight: 600">{name}</span>
</div>
<span style="font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #2E7D4F; background: #E8F5EC; padding: 5px 10px; border-radius: 20px">Updated nightly</span>
</div>
{"".join(svg)}
<p style="margin: 0; padding: 4px 22px 14px; font-size: 13px; color: #4E5B53">Price does not predict the rating.</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 1px solid #D9CFB8">{cells}</div>
</figure>"""


def page_home(data: dict[str, Any], abs_base: str) -> str:
    """The ratings homepage, from probe/templates/home.html with live counts and the hero chart."""
    ms = data["models"]
    title = "Bitdepth | Ratings for AI inference"
    desc = ("Bitdepth rates every endpoint that serves an open-weight model, so indexes, exchanges and "
            "marketplaces can price tokens by what they deliver.")
    t = HOME_TEMPLATE.read_text()
    for k, v in {"TITLE": title, "DESC": desc, "URL": abs_base + "/", "OG": abs_base + "/og/ratings.png",
                 "N_ENDPOINTS": str(sum(len(m["endpoints"]) for m in ms)), "N_MODELS": str(len(ms)),
                 "HERO": home_hero(data), "NAV": nav("", "home"), "FOOTER": footer()}.items():
        t = t.replace("{{" + k + "}}", v)
    return t


def page_home_savings(data: dict[str, Any], abs_base: str, path: str = "/") -> str:
    """The earlier savings homepage, kept as is. Served at /bill-savings since the ratings homepage went live."""
    ms = data["models"]
    n_ep = sum(len(m["endpoints"]) for m in ms)
    nights = data["index"].get("nights", max(model_nights(m) for m in ms))
    before, after = routine_totals()
    title = f"{HEADLINE} | Bitdepth"
    desc = (f"Bitdepth tests your repeat AI jobs on cheaper models and shows which ones can switch. "
            f"In our test, five jobs went from {money(before)} a month to {money(after)}. The report is free.")
    h = [head(title, desc, abs_base + path, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n<div class="home">\n', nav("", "home")]
    h.append(f"""<section class="lhero"><div class="wrap">
<div class="lhead"><h1>Cut your AI bill.<br>Keep the quality.</h1>
<p class="sub">We test your repeat AI jobs on cheaper models and show you which ones can switch. A job only moves when it meets your quality bar.</p>
<div class="lcta"><a class="btn" href="#report">Get my free report</a><a class="lnk" href="/sample-report">See a sample report</a></div>
<p class="lfor">For SaaS teams, AI agent builders, and crypto and trading teams.</p></div>
{_money_card(f"Bitdepth test on sample jobs, {ROUTINE_DATE}. Your report uses your own.")}
</div></section>
<section class="hsec" id="how"><div class="wrap"><h2>How it works</h2><div class="cards3">
<div class="card3">{ICON["form"]}<h3>Tell us what runs</h3><p>A two-minute form, then a sample of your recent jobs.</p></div>
<div class="card3">{ICON["test"]}<h3>We test each job</h3><p>On cheaper models, graded against the answers you already trust.</p></div>
<div class="card3">{ICON["bars"]}<h3>You get the answer</h3><p>Which jobs can switch, which should stay, and what you save.</p></div>
</div></div></section>
<section class="hsec" id="sample"><div class="wrap"><h2>What you get back</h2>
<p class="lede">One page. Every job, its cost, and a straight answer.</p>
<div class="rep"><div class="rep-h"><b>Savings report</b><span>Sample, from our {ROUTINE_DATE[:6]} test</span></div>{_report_table(False)}</div>
<p class="more"><a href="/sample-report">Open the full sample report</a></p></div></section>
<section class="nightly" id="data"><div class="wrap">
<div class="txt"><h2>A provider choice, not just a model choice.</h2>
<p>The same open model can answer differently depending on who hosts it. We test every host nightly on price and answer quality, so your jobs only go to hosts that hold up.</p>
<a href="/leaderboard">See the nightly data</a></div>
<div class="nums"><div><b>{n_ep}</b><span>hosts tested</span></div><div><b>{len(ms)}</b><span>models</span></div><div><b>{nights}</b><span>nights so far</span></div></div>
</div></section>
<section class="fsec" id="report"><div class="inner"><h2>Get your free report</h2><p class="lede">Two minutes. No card.</p>
{_form()}
<p class="after">The report is free. Keeping the savings running is $19 a month per agent, coming soon.</p></div></section>
""")
    h.append(footer())
    h.append('</div><script src="/assets/home.js" defer></script></body></html>\n')
    return "".join(h)


def page_sample(abs_base: str) -> str:
    """/sample-report: what a recipient gets back, built from the Nov 13 test and labelled as a sample."""
    before, after = routine_totals()
    cut = (1 - after / before) * 100
    title = "A sample savings report | Bitdepth"
    desc = (f"What a Bitdepth savings report looks like: each AI job, what it costs today, the cheapest model that passed, "
            f"and the saving. Built from our own test jobs, {ROUTINE_DATE}.")
    h = [head(title, desc, abs_base + "/sample-report", abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n<div class="home">\n', nav("", "sample")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>A sample savings report</h1>
<p class="sub">This is the page you get back. It uses our own test jobs, not a customer's.</p></div></div></section>
<section class="hsec"><div class="wrap narrow">
<div class="rep doc">
<div class="rep-h"><b>Savings report</b><span>Sample &middot; tested {ROUTINE_DATE} &middot; today's model: {ROUTINE_BASELINE}</span></div>
<div class="dsec"><div class="figs">
<div><span>Today</span><b>{money(before)}</b><small>a month</small></div>
<div><span>After</span><b>{money(after)}</b><small>a month</small></div>
<div><span>You save</span><b class="g">{money(before - after)}</b><small>{cut:.1f}% lower</small></div>
</div></div>
<div class="dsec"><h3>The short answer</h3><p>Switch four jobs. Keep one where it is.</p></div>
{_report_table(True)}
<div class="dsec"><h3>Why the inbox digest stays</h3>
<p>This job decides which emails need action. The two cheaper models passed 9 of 10 and 7 of 10 runs. A job only switches when a model passes every run, so this one stays on {ROUTINE_BASELINE}.</p></div>
<div class="dsec"><h3>One thing to know before you switch</h3>
<p>The cheaper models were slower: 6 to 8 seconds an answer, against about 2.4. That is fine for background jobs. It is not fine for anything a person waits on.</p></div>
<div class="dsec"><h3>How we tested</h3>
<p>Each job ran 10 times on each cheaper model, across two hosts, with the same instructions and inputs. Code graded every answer. No model graded another model. In your report, the answer key is what your current model already said. <a href="/{ARTICLE_PATH}">Read the full test.</a></p></div>
<div class="dsec"><h3>What happens next</h3>
<p>You change one setting per job. If the report finds less than $50 a month to save, it says so and tells you not to bother.</p></div>
<div class="dsec fine"><p>About this sample: five test jobs written by Bitdepth, short and without tool calls. It is a small test. Real jobs can pass at different rates, which is why your report runs on your own.</p></div>
</div>
<div class="lcta" style="margin-top:36px"><a class="btn" href="/bill-savings#report">Get my free report</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def page_article(abs_base: str) -> str:
    """/blog/five-routine-ai-jobs: the Nov 13 routine-jobs test written up as an article. A dated result, not a nightly number."""
    before, after = routine_totals()
    cut = (1 - after / before) * 100
    b_dsk = sum(r[3] for r in ARTICLE_ROWS)
    b_oss = sum(r[5] for r in ARTICLE_ROWS)
    title = "Five routine AI jobs: $258 on a top model, $11 on open models | Bitdepth"
    desc = (f"We ran five routine AI jobs on {ROUTINE_BASELINE} and on two open models. A month cost {money(before)} on the top model "
            f"and {money(after)} on the cheapest setup that got every answer right. One job should not move.")
    url = f"{abs_base}/{ARTICLE_PATH}"
    rows_ = "".join(
        f'<tr{" class=\"keep\"" if v == "Keep" else ""}><td><b>{escape(j)}</b></td><td class="num">{c:,}</td>'
        f'<td class="num{" now" if v == "Keep" else " was"}">${b:,.2f} <small>5 of 5</small></td>'
        f'<td class="num{" now" if "DeepSeek" in v else ""}">${d:,.2f} <small>{escape(dp)}</small></td>'
        f'<td class="num{" now" if "gpt-oss" in v else ""}">${o:,.2f} <small>{escape(op)}</small></td>'
        f'<td>{"<span class=\"dot keep\"></span>Keep" if v == "Keep" else "<span class=\"dot\"></span>Switch"}</td></tr>'
        for j, c, b, d, dp, o, op, v in ARTICLE_ROWS)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article",
                     "headline": "Five routine AI jobs: $258 on a top model, $11 on open models",
                     "datePublished": ARTICLE_DATE_ISO, "author": {"@type": "Organization", "name": "Bitdepth"},
                     "publisher": {"@type": "Organization", "name": "Bitdepth"}, "mainEntityOfPage": url, "description": desc})
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n'
         f'<script type="application/ld+json">{ld}</script>\n<div class="home">\n', nav("", "article")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>Five routine AI jobs: $258 on a top model, $11 on open models</h1>
<p class="sub">Four of the five moved without one wrong answer. The fifth should stay where it is.</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
<p class="art-by">Bitdepth &middot; {ARTICLE_DATE} &middot; test run {ROUTINE_DATE}</p>
<p>We ran five routine AI jobs on a top closed model and on two open models. A month of that work cost {money(before)} on {ROUTINE_BASELINE}. It cost {money(after)} on the cheapest setup that got every answer right. Four of the five jobs moved without one wrong answer. The fifth did not, and it should stay where it is.</p>
<p>That is a {cut:.1f}% cut. The part worth reading is which job failed, and why.</p>

<h2>Why the bill is high</h2>
<p>An AI agent re-reads its whole instruction book every time it does anything. In this test that book was about 14,000 tokens, roughly 20 pages. {ROUTINE_BASELINE} billed about 20,000 input tokens on each call.</p>
<p>At $2 per million input tokens, each call costs about 4 cents before the model answers. A check that runs every 30 minutes is 1,440 calls a month. That is $57.57 a month, mostly to hear "nothing new".</p>
<p>The open models charge far less for the same pages. gpt-oss-120b lists at $0.03 per million input tokens. DeepSeek V4 Pro lists at about $0.66. A call that cost 4 cents on {ROUTINE_BASELINE} cost about a fifth of a cent on DeepSeek V4 Pro and about a twentieth of a cent on gpt-oss-120b.</p>

<h2>The test</h2>
<p>Five made-up jobs, each with an answer that code can check:</p>
<ul>
<li><b>Status check.</b> Every 30 minutes: is anything due? 1,440 calls a month.</li>
<li><b>Monitoring.</b> Every 15 minutes: is any service worth flagging? 2,880 calls a month.</li>
<li><b>Inbox digest.</b> Once a day: which emails need action? 150 calls a month.</li>
<li><b>Daily briefing.</b> Once a day. 300 calls a month.</li>
<li><b>Ticket tagging.</b> 50 batches of 20 tickets a day. 1,500 calls a month.</li>
</ul>
<p>The baseline was {ROUTINE_BASELINE}, five runs per job. The open side was gpt-oss-120b and DeepSeek V4 Pro, ten runs per job each, on the two cheapest hosts our nightly grades allow. Temperature was zero. Code graded every answer against a stated answer. No model graded another model. The whole test billed $1.29.</p>

<h2>What it cost, and what passed</h2>
<p>The rule for moving a job: the cheapest model that got every run right. The winning price for each job is in bold.</p>
</article>
<div class="rep doc art-t"><div class="rep-s"><table><thead><tr><th scope="col">Job</th><th scope="col" class="num">Calls a month</th><th scope="col" class="num">{ROUTINE_BASELINE}</th><th scope="col" class="num">DeepSeek V4 Pro</th><th scope="col" class="num">gpt-oss-120b</th><th scope="col">Answer</th></tr></thead>
<tbody>{rows_}<tr class="tot"><td colspan="2">A month</td><td class="num was">{money(before)}</td><td class="num">{money(b_dsk)}</td><td class="num">{money(b_oss)}</td><td>{money(after)} with the mix</td></tr></tbody></table></div></div>
<article class="art">
<p>The mix costs {money(after)} a month. That saves {money(before - after)} against {ROUTINE_BASELINE} on everything.</p>
<p>Note what the rule does. gpt-oss-120b was cheapest on the status check, but it missed one run in ten. So the status check goes to DeepSeek V4 Pro at $2.65. Cheapest is not the goal. Cheapest that passes is.</p>

<h2>The job that should stay</h2>
<p>The inbox digest failed on both open models. gpt-oss-120b returned no action emails at all on 3 of 10 runs. DeepSeek V4 Pro missed on 1 of 10.</p>
<p>This job is different from the other four. A status check has one right answer. A digest has to judge what matters. And a missed email is the quiet kind of error: nothing breaks, so nobody notices.</p>
<p>The digest costs $6.06 a month on {ROUTINE_BASELINE}. Moving it would save under $6 and risk a missed email. Leave it.</p>

<h2>What broke that was not the model</h2>
<p><b>Settings broke more than models did.</b> Our first pass capped replies at 64 to 400 tokens. gpt-oss-120b returned empty text on most rows, and {ROUTINE_BASELINE} was cut off mid-answer on the monitoring job. That pass measured the cap, not the job. We raised the cap to 1,500 to 2,000 tokens and ran it again. Everything above is from the second pass.</p>
<p><b>Cheap is slower.</b> {ROUTINE_BASELINE} answered in 2.4 seconds on average. gpt-oss-120b took 6.2 and DeepSeek V4 Pro took 8.1. That is fine for a job on a schedule. It is not fine if a person is waiting.</p>
<p><b>The host mattered less than we expected.</b> We also ran hosts that our nightly grades place outside the reference. On these simple jobs one of them passed 25 of 25. The model and the settings decided the result here.</p>

<h2>What this test does not show</h2>
<ul>
<li><b>It is a small sample.</b> Five runs per job on {ROUTINE_BASELINE}, ten on each open model. Treat a pass rate as a first read.</li>
<li><b>The jobs are made up and short.</b> Each is one call with no tools. A real agent chains calls and carries a longer history.</li>
<li><b>The monthly figure is one measured call times a stated schedule.</b> Your schedule will differ.</li>
<li><b>Caching was left at each host's default.</b> Tuned caching would lower the {ROUTINE_BASELINE} figure.</li>
<li><b>One baseline.</b> We have not yet run a cheap closed model as a second baseline. That is next.</li>
</ul>

<h2>What to do with this</h2>
<p>You can do this by hand:</p>
<ol>
<li>List the jobs that run on a schedule or on every incoming item, with nobody asking.</li>
<li>Keep the ones whose answer is short and can be checked: a label, a yes or no, a number, a field.</li>
<li>Replay the last 20 real runs of each on a cheaper model, with a generous output cap.</li>
<li>Move a job only if it matches every time. Leave anything that needs judgment about what matters.</li>
<li>Test again when a price or a model changes.</li>
</ol>
<p>Or we do it for you. Send us a sample of your routine AI jobs and we send back a report: what each job costs now, which ones pass on a cheaper model, and which should stay. It is free. <a href="/sample-report">See a sample report.</a></p>
<p class="art-by">The raw data for this test is public: <a href="https://github.com/unblinkr/bitdepth/tree/main/data/routine/2026-11-13-pass2">data/routine/2026-11-13-pass2</a>. Numbers against a stated answer. Not a claim about why any host answers as it does.</p>
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/bill-savings#report">Get my free report</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


# The agent-log replay of Nov 19, written up. Source: data/agentlogs/2026-11-19/run.json (counts and costs only).
AGENT_ARTICLE_PATH = "blog/trading-agent-cheap-model"
AGENT_ARTICLE_DATE = "Dec 1, 2026"
AGENT_ARTICLE_DATE_ISO = "2026-12-01"
AGENT_ARTICLE_TITLE = "A trading agent ran every few minutes on a top model. A $23 model made the same call 16 times out of 20."
AGENT_JOBS = [("Market and position monitor", "about 8,500", "about $3,700"),
              ("Strategy self-review", "about 970", "about $3,000"),
              ("App auto-builder", "about 1,800", "about $2,700")]
AGENT_REPLAY = [("Claude Opus 4.6 (the original)", "reference", "about $3,700"),
                ("DeepSeek V4.1 Flash", "16 of 20", "about $23"),
                ("gpt-oss-120b", "13 of 20", "about $22"),
                ("DeepSeek V4 Pro", "12 of 20", "about $650")]

# Same model, different host: the nightly grades as of Dec 6, 2026 (40 nights).
# Source: data/public/v1/or/<model>.json as emitted for 2026-12-06 (python -m probe.emit --date 2026-12-06).
HOST_ARTICLE_PATH = "blog/same-model-different-host"
HOST_ARTICLE_DATE = "Dec 6, 2026"
HOST_ARTICLE_DATE_ISO = "2026-12-06"
HOST_ARTICLE_AS_OF = "2026-12-06"
HOST_ARTICLE_TITLE = "Same model, same price, 96.0 vs 83.8. Check the host before you judge the model."
# The two gpt-oss-120b hosts at the same output price: (tag, $ per million output, score, state).
HOST_PAIR = [("near-ai/fp4", 0.15, 96.0, "within"), ("venice/int4", 0.15, 83.8, "outside")]
# (label, model id, hosts with 7+ nights, low price, high price, cheapest route-list host (tag, price, score), priciest host (tag, price, score))
HOST_ROWS = [
    ("GLM 5.3 Flash", "z-ai/glm-5.3-flash", 30, 0.08, 0.75, ("relace/fp4", 0.08, 98.1), ("fireworks/us", 0.75, 95.0)),
    ("gpt-oss-120b", "openai/gpt-oss-120b", 20, 0.15, 0.95, ("near-ai/fp4", 0.15, 96.0), ("sambanova", 0.95, 96.7)),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", 47, 0.20, 2.40, ("sail-research/fp4/us", 0.20, 85.9), ("baseten/fast", 2.40, 88.9)),
    ("Gemma 4 31B", "google/gemma-4-31b-it", 13, 0.10, 1.15, ("modal", 0.10, 81.7), ("sambanova", 1.15, 93.7)),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", 10, 0.50, 3.90, ("baidu/fp8", 0.50, 69.5), ("deepinfra/fp8/priority", 3.90, 79.0)),
]

# Open-model prices move: every nightly price snapshot from Oct 27 to Dec 13, 2026 (47 snapshots, 46 comparisons).
# Source: data/runs/<date>/endpoints.json, counted with probe.pricewatch.watch (an output price change over 1%).
PRICE_ARTICLE_PATH = "blog/open-model-prices-move"
PRICE_ARTICLE_DATE = "Dec 13, 2026"
PRICE_ARTICLE_DATE_ISO = "2026-12-13"
PRICE_ARTICLE_AS_OF = "2026-12-13"
PRICE_ARTICLE_TITLE = "330 price changes in 46 nights. The cheapest open-model host is not a one-time choice."
# (snapshots, comparisons, changes over 1%, up, down, nights with at least one change)
PRICE_TOTALS = (47, 46, 330, 156, 174, 45)
# Largest single rise: (model label, host tag, date, $ per million before, after, ratio shown)
PRICE_JUMP = ("DeepSeek V4 Pro", "baidu/fp8", "Nov 10", 0.44, 3.38, "7.7x")
# (label, key in endpoints.json, snapshots with the model, changes over 1%, times the cheapest host changed)
PRICE_MODEL_ROWS = [
    ("DeepSeek V4 Pro", "deepseek-v4-pro", 47, 82, 15),
    ("DeepSeek V4.1 Flash", "deepseek-v4.1-flash-1017", 39, 165, 9),
    ("gpt-oss-120b", "gpt-oss-120b", 46, 27, 6),
    ("MiMo V2.6 Pro", "mimo-v2.6-pro", 16, 2, 1),
    ("GLM 5.3 Flash", "glm-5.3-flash", 16, 41, 0),
    ("Gemma 4 31B", "gemma-4-31b-it", 16, 13, 0),
    ("Mistral Large 4", "mistral-large-4-0", 20, 0, 0),
]
# Hosts that rose 4x or more in one night and came back within 1.5x of the old price inside 7 days: (model, tag, rise dates)
PRICE_ROUND_TRIPS = [("DeepSeek V4 Pro", "baidu/fp8", ("2026-11-02", "2026-11-10")),
                     ("DeepSeek V4 Pro", "streamlake/fp8", ("2026-11-02", "2026-11-10"))]

# Host drift: hosts whose score moved 10 points or more, last 3 nights vs first 3, as of Dec 20, 2026 (54 nights).
# Source: data/public/v1/drift.json and data/trend/2026-12-20.json (python -m probe.emit --date 2026-12-20).
DRIFT_ARTICLE_PATH = "blog/host-drift"
DRIFT_ARTICLE_DATE = "Dec 20, 2026"
DRIFT_ARTICLE_DATE_ISO = "2026-12-20"
DRIFT_ARTICLE_AS_OF = "2026-12-20"
DRIFT_ARTICLE_TITLE = "19 open-model hosts moved 10 points or more. 9 went down."
# (nights in the trend, hosts with 4 or more nights and a movement, hosts flagged, down, up)
DRIFT_TOTALS = (54, 220, 19, 9, 10)
# Hosts that went down: (model label, model id, tag, first 3 mean, last 3 mean, change,
#   median host of the same model on the host's last 3 nights (mean of the 3 medians), on the route list)
DRIFT_DOWN = [
    ("gpt-oss-120b", "openai/gpt-oss-120b", "siliconflow/fp8", 93.7, 54.8, -39.0, 94.1, False),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", "alibaba/fp8/us-east-1", 79.3, 46.5, -32.8, 80.0, True),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", "baidu/fp8", 73.1, 45.8, -27.3, 80.0, True),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", "siliconflow/fp8", 71.3, 46.5, -24.8, 80.0, True),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "modelrun/fp4", 84.9, 68.4, -16.5, 88.2, False),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "fireworks/us/spot", 95.6, 82.0, -13.6, 88.2, True),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "siliconflow/fp8", 84.2, 71.3, -12.9, 88.2, True),
    ("Gemma 4 31B", "google/gemma-4-31b-it", "inferact-vllm/openrouter", 72.9, 60.3, -12.5, 87.1, False),
    ("Gemma 4 31B", "google/gemma-4-31b-it", "sambanova", 98.9, 87.1, -11.8, 87.1, True),
]
# Hosts that went up: (model label, model id, tag, first 3 mean, last 3 mean, change)
DRIFT_UP = [
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", "digitalocean", 57.4, 83.6, 26.2),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "digitalocean", 75.8, 88.7, 13.0),
    ("Gemma 4 31B", "google/gemma-4-31b-it", "primeintellect/fp8", 80.4, 93.3, 12.9),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", "deepinfra/fp8", 73.6, 85.8, 12.2),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "reka", 73.3, 84.8, 11.5),
    ("GLM 5.3 Flash", "z-ai/glm-5.3-flash", "reka", 88.0, 99.4, 11.5),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "river", 81.6, 92.6, 11.0),
    ("GLM 5.3 Flash", "z-ai/glm-5.3-flash", "wafer/nvfp4", 85.9, 96.7, 10.8),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", "azure/us", 57.0, 67.7, 10.7),
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", "fireworks/spot", 85.7, 96.0, 10.3),
]
# The clearest case: gpt-oss-120b on siliconflow/fp8, first five and last five nightly scores.
DRIFT_CASE_FIRST5 = (93.1, 93.1, 95.0, 95.8, 95.7)
DRIFT_CASE_LAST5 = (46.7, 53.3, 46.7, 60.0, 57.6)

# Why hosts are off: every endpoint left off a route list, by the reason on file, as of Dec 27, 2026 (61 nights).
# Source: data/public/v1/routes/<author>/<slug>.json (python -m probe.emit --date 2026-12-27).
OFF_ARTICLE_PATH = "blog/why-hosts-are-off"
OFF_ARTICLE_DATE = "Dec 28, 2026"
OFF_ARTICLE_DATE_ISO = "2026-12-28"
OFF_ARTICLE_AS_OF = "2026-12-27"
OFF_ARTICLE_AS_OF_LABEL = "Dec 27, 2026"
OFF_ARTICLE_TITLE = "136 of 259 open-model hosts are off our route lists. 8 for their scores."
# (nights, endpoints on a route list, endpoints off)
OFF_TOTALS = (61, 123, 136)
# (reason key, row label, endpoints). Keys match off_reason_key().
OFF_REASONS = [
    ("delisted", "No longer listed on OpenRouter for that model", 46),
    ("zdr", "Lost zero data retention (ZDR)", 46),
    ("incident", "Open incident notice for the provider", 19),
    ("nights", "Fewer than 7 graded nights, or no graded answers yet", 11),
    ("outside", "Score outside our reference", 8),
    ("shadow", "Its tag would also match an endpoint we leave out", 6),
]
# (model label, model id, on, off), the order of the route-list files' size
OFF_MODELS = [
    ("DeepSeek V4.1 Flash", "deepseek/deepseek-v4.1-flash-1017", 44, 48),
    ("GLM 5.3 Flash", "z-ai/glm-5.3-flash", 38, 34),
    ("gpt-oss-120b", "openai/gpt-oss-120b", 16, 16),
    ("Gemma 4 31B", "google/gemma-4-31b-it", 15, 19),
    ("DeepSeek V4 Pro", "deepseek/deepseek-v4-pro", 6, 14),
    ("MiMo V2.6 Pro", "xiaomi/mimo-v2.6-pro", 3, 4),
    ("Mistral Large 4", "mistralai/mistral-large-4-0", 1, 1),
]
# Of the 9 hosts that fell in the Dec 20 drift post, how many are on a route list on OFF_ARTICLE_AS_OF.
OFF_DRIFT_STILL_ON = 5


def off_reason_key(why: str) -> str:
    """The OFF_REASONS key for one route list's excluded "why" text."""
    if why.startswith("delisted"):
        return "delisted"
    if why.startswith("lost ZDR"):
        return "zdr"
    if why.startswith("open incident"):
        return "incident"
    if why.startswith("would also match"):
        return "shadow"
    if why == "outside":
        return "outside"
    return "nights"


# Weekly newsletter: the Substack publication (renamed from Paddock.Finance to Bitdepth.dev). Shown on every blog page.
SUBSTACK_URL = "https://substack.com/@bitdepthdev"
NEWSLETTER_BOX = (
    '<div class="nl"><h3>One email a week: AI price watch</h3>'
    '<p>What changed in open-model prices and host quality this week, from our nightly checks, plus one real job we tested on a cheaper model. Free.</p>'
    f'<a class="btn" href="{SUBSTACK_URL}" rel="noopener">Subscribe on Substack</a></div>\n'
)

# Every post on the blog, newest first: (path, date, title, one line).
BLOG_POSTS = [
    (OFF_ARTICLE_PATH, OFF_ARTICLE_DATE, OFF_ARTICLE_TITLE,
     "Our route lists leave out 136 of 259 hosts of seven open models. 92 are out for listing or data retention. 8 for their scores."),
    (DRIFT_ARTICLE_PATH, DRIFT_ARTICLE_DATE, DRIFT_ARTICLE_TITLE,
     "We compare every host's last three nights with its first three. 19 of 220 moved 10 points or more. 6 of the 9 that fell are still on our route lists."),
    (PRICE_ARTICLE_PATH, PRICE_ARTICLE_DATE, PRICE_ARTICLE_TITLE,
     "330 output price changes over 1% across seven open models in 46 nights. The cheapest DeepSeek V4 Pro host changed 15 times."),
    (HOST_ARTICLE_PATH, HOST_ARTICLE_DATE, HOST_ARTICLE_TITLE,
     "Two hosts sell gpt-oss-120b at the same price. One matched our reference 96.0% of the time, the other 83.8%."),
    (AGENT_ARTICLE_PATH, AGENT_ARTICLE_DATE, AGENT_ARTICLE_TITLE,
     "We replayed a public OpenClaw agent's busiest scheduled job on cheaper models. Close, but not a pass."),
    (ARTICLE_PATH, ARTICLE_DATE, "Five routine AI jobs: $258 on a top model, $11 on open models",
     "Four of the five moved without one wrong answer. The fifth should stay where it is."),
]


def _table(head_: list[str], rows_: list[tuple]) -> str:
    th = "".join(f'<th scope="col"{" class=\"num\"" if i else ""}>{escape(c)}</th>' for i, c in enumerate(head_))
    tb = "".join("<tr>" + "".join(f'<td{" class=\"num\"" if i else ""}>{"<b>" + escape(c) + "</b>" if not i else escape(c)}</td>'
                                  for i, c in enumerate(r)) + "</tr>" for r in rows_)
    return f'<div class="rep doc art-t"><div class="rep-s"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div></div>'


def page_agent_article(abs_base: str) -> str:
    """/blog/trading-agent-cheap-model: the Nov 19 replay of one public OpenClaw user's scheduled jobs. A dated result."""
    title = "A trading agent, a top model, and a $23 alternative | Bitdepth"
    desc = ("We replayed 20 runs of a public OpenClaw trading agent's market monitor on cheaper models. "
            "DeepSeek V4.1 Flash made the same call 16 times out of 20 at about $23 a month instead of $3,700. Not a pass yet.")
    url = f"{abs_base}/{AGENT_ARTICLE_PATH}"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": AGENT_ARTICLE_TITLE,
                     "datePublished": AGENT_ARTICLE_DATE_ISO, "author": {"@type": "Organization", "name": "Bitdepth"},
                     "publisher": {"@type": "Organization", "name": "Bitdepth"}, "mainEntityOfPage": url, "description": desc})
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n'
         f'<script type="application/ld+json">{ld}</script>\n<div class="home">\n', nav("", "article")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>{escape(AGENT_ARTICLE_TITLE)}</h1>
<p class="sub">Close enough to deserve a real test. Not close enough to move.</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
<p class="art-by">Bitdepth &middot; {AGENT_ARTICLE_DATE} &middot; test run Nov 19, 2026</p>
<p>Some people publish their AI agent logs. We took one public set from an OpenClaw user and asked a simple question. How much of this work needs the expensive model?</p>
<p>The busiest scheduled job was a market monitor. It ran on Claude Opus 4.6, about 130 times in 36 hours. We replayed 20 of those runs on a model that costs under 1% as much. It made the same decision 16 times.</p>
<p>That is not a pass. It is close enough to deserve a real test. Here is what we did, and where it falls short.</p>

<h2>What the logs showed</h2>
<p>The logs come from <a href="https://pypi.org/project/dataclaw/">DataClaw</a>, an open tool that exports agent sessions and removes secrets before anyone shares them. This user had 199 OpenClaw sessions. Eleven jobs ran on a schedule, all on Opus 4.6. These were the three largest.</p>
</article>
{_table(["Scheduled job", "Runs a month", "Cost a month at list price"], AGENT_JOBS)}
<article class="art">
<p>That is about $9,400 a month. Two cautions on that number. The run counts are 36 hours of activity projected to a month. And the prices are OpenRouter list prices. This user may pay less through a subscription, and we can't see their bill.</p>
<p>The monitor is the interesting job. Each run reads about 84,000 tokens of context, checks prices and positions, then does one of two things. It stays quiet, or it writes an alert. It stayed quiet in 49 of 134 runs.</p>
<p>Scheduled work was 16% of this user's token spend. The rest was a person talking to the agent. So even for a heavy automation user, most of the bill was interactive.</p>

<h2>The test</h2>
<p>We took 20 monitor runs, ten quiet and ten alerts. Each cheaper model got the same job instructions and the same tool results the original model saw. Then we compared one thing: did it make the same call, quiet or alert? Code did the comparing. No model graded another model.</p>
</article>
{_table(["Model", "Same call as the original", "Cost a month on this job"], AGENT_REPLAY)}
<article class="art">
<p>Our pass bar is 90%. Nothing passed.</p>
<p>Flash missed four. Three were alerts where the original stayed quiet. One was silence where the original alerted, and that is the expensive kind of miss. DeepSeek V4 Pro returned an empty message on five quiet runs, which we counted as misses.</p>
<p>The whole test cost $0.35.</p>

<h2>What this does not show</h2>
<ul>
<li><b>Twenty runs is a small sample.</b> Four misses could be three or six on another draw.</li>
<li><b>The cheap models never saw the agent's own instructions.</b> The public export leaves out the system prompt, and that prompt holds the rules for when to alert. The cheaper models were guessing those rules. We expect a higher score with the full prompt. We have not measured it.</li>
<li><b>"Same call as Opus" is not "the right call."</b> Opus is the reference here, not the truth.</li>
<li><b>We compared the decision, not the wording.</b> A correct alert with a worse explanation still counts as a match.</li>
<li><b>We threw out a result that looked better.</b> A second job scored 90% on two models. Its sample had only two quiet runs in 20, so a model that always alerts would score 90% too. The script now needs at least five runs of each decision before it grades a job.</li>
</ul>

<h2>Two other things the public logs showed</h2>
<p><b>Some people have already done this by hand.</b> A second public set, from a Hermes Agent user, held 278 sessions. Most were an automated review pipeline, and all of it ran on cheap open models: Kimi, GLM, MiniMax and DeepSeek. The whole set came to about $13 at list price, estimated from the visible text.</p>
<p><b>Coding logs had no scheduled work.</b> Two coding-only sets showed none at all. Interactive coding is a different problem, and nothing here says a cheap model can stand in for a top one there.</p>

<h2>Run it on your own logs</h2>
<p>The script is public at <a href="https://github.com/unblinkr/bitdepth">github.com/unblinkr/bitdepth</a>, in <code>probe/agentlogs.py</code>. The first step is free, needs no API key and sends nothing anywhere.</p>
<ol>
<li>Export your sessions to a local file. Nothing is uploaded.<br><code>pip install -U dataclaw</code><br><code>dataclaw export --source openclaw --no-push --output my_sessions.jsonl</code></li>
<li>Group them into jobs and see which scheduled jobs cost the most.<br><code>git clone https://github.com/unblinkr/bitdepth &amp;&amp; cd bitdepth</code><br><code>pip install -r requirements.txt</code><br><code>python -m probe.agentlogs my_sessions.jsonl</code></li>
</ol>
<p>If a scheduled job shows up near the top of that list, we will run the replay on it and write up the result, free, for the first ten people who ask. With your full logs the test includes your system prompt, which is the part this one lacked. Write to <a href="mailto:hello@bitdepth.dev">hello@bitdepth.dev</a>.</p>
<p>If your agent already runs on cheap models, we'd like to hear that too. Tell us which jobs you moved and which ones you had to move back.</p>
<p class="art-by">Counts and costs for this test are public: <a href="https://github.com/unblinkr/bitdepth/tree/main/data/agentlogs/2026-11-19">data/agentlogs/2026-11-19</a>. Log text stays private. Numbers against a stated reference, not a claim about why any model answers as it does.</p>
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/bill-savings#report">Get my free report</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def page_host_article(abs_base: str) -> str:
    """/blog/same-model-different-host: cheapest and priciest host per model, as of one night. A dated result."""
    title = "Same model, same price, 96.0 vs 83.8 | Bitdepth"
    desc = ("Two OpenRouter hosts sell gpt-oss-120b at $0.15 per million output tokens. One matched our reference "
            "96.0% of the time, the other 83.8%. Cheapest and priciest host for five open models, as of Dec 6, 2026.")
    url = f"{abs_base}/{HOST_ARTICLE_PATH}"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": HOST_ARTICLE_TITLE,
                     "datePublished": HOST_ARTICLE_DATE_ISO, "author": {"@type": "Organization", "name": "Bitdepth"},
                     "publisher": {"@type": "Organization", "name": "Bitdepth"}, "mainEntityOfPage": url, "description": desc})
    (a_tag, a_price, a_score, _), (b_tag, _, b_score, _) = HOST_PAIR
    table = _table(["Model", "Hosts", "Price range", "Cheapest on route list", "Priciest host"],
                   [(lbl, str(n), f"{lo:.2f} to {hi:.2f}", f"${c[1]:.2f}, {c[2]:.1f}", f"${p[1]:.2f}, {p[2]:.1f}")
                    for lbl, _, n, lo, hi, c, p in HOST_ROWS])
    by = {r[0]: r for r in HOST_ROWS}
    glm, gem, dsp = by["GLM 5.3 Flash"], by["Gemma 4 31B"], by["DeepSeek V4 Pro"]
    glm_x = glm[6][1] / glm[5][1]
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n'
         f'<script type="application/ld+json">{ld}</script>\n<div class="home">\n', nav("", "article")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>{escape(HOST_ARTICLE_TITLE)}</h1>
<p class="sub">Before you decide an open model is worse, check which host answered.</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
<p class="art-by">Bitdepth &middot; {HOST_ARTICLE_DATE} &middot; nightly grades as of {HOST_ARTICLE_DATE}</p>
<p>Two hosts sell gpt-oss-120b on OpenRouter at the same price, ${a_price:.2f} per million output tokens. One matched our reference answers {a_score:.1f}% of the time. The other matched {b_score:.1f}%.</p>
<p>There is a long thread on r/LocalLLaMA asking whether even the best open models are behind Haiku. Most replies argue about models. Almost none ask which host served the answer.</p>
<p>We grade every OpenRouter host of seven open models every night. Same prompts, graded by code, no model grading another model. After 40 nights, the host matters more than most people think.</p>

<h2>Same price, different answers</h2>
<p>Our reference for each model is the most common answer among hosts that declare full precision (bf16 or fp16). A score is the share of a host's answers that match it, averaged over every night we have.</p>
<p>The two ${a_price:.2f} gpt-oss-120b hosts are {escape(a_tag)} at {a_score:.1f} and {escape(b_tag)} at {b_score:.1f}. If you sort by price and take the top row, you might get either one. The second sits outside our reference, so our route list leaves it out.</p>

<h2>Paying more buys little, most of the time</h2>
<p>For five of the seven models, here is the cheapest host on our route list next to the most expensive host we grade.</p>
</article>
{table}
<article class="art">
<p>Each price cell is dollars per million output tokens, then the score. Hosts are those with 7 or more nights of grades. Prices are OpenRouter list prices on {HOST_ARTICLE_DATE}. Mistral Large and MiMo V2.6 Pro have too few hosts for the comparison.</p>
<p>On three of the five, the cheapest host on the route list scores within about 3 points of the priciest. On GLM 5.3 Flash you can pay about {glm_x:.0f}x more for a score {glm[5][2] - glm[6][2]:.1f} points lower. On two models the gap is real. On Gemma 4 31B the cheapest host on the route list scores {gem[6][2] - gem[5][2]:.1f} points below the priciest. On DeepSeek V4 Pro, {dsp[6][2] - dsp[5][2]:.1f} points.</p>
<p>There is no rule of thumb. You have to look.</p>

<h2>What this does not show</h2>
<ul>
<li><b>Our prompts are short and checkable.</b> Math, JSON, string tasks, finding a code in a long text, repeating a passage. They say nothing about long context, tool calling or speed.</li>
<li><b>A match is a match with our reference, not the truth.</b> The reference is the full-precision hosts' most common answer.</li>
<li><b>This is one night's view of a moving set.</b> Prices and scores change. The DeepSeek V4 Pro host at ${dsp[5][1]:.2f} listed at $3.38 on Dec 3.</li>
<li><b>We don't know why a host scores as it does, and we don't guess.</b> We report numbers against a stated reference.</li>
<li><b>A host that scores well here can still be wrong for your job.</b> That is what a job-level test is for.</li>
</ul>

<h2>What to do</h2>
<p>Before you judge a model, pin the host. The <a href="/leaderboard">leaderboard</a> ranks every host we grade. Each model also has a route list, rebuilt every night: the hosts inside the reference, cheapest first. For gpt-oss-120b it is <a href="/data/v1/routes/openai/gpt-oss-120b.json">/data/v1/routes/openai/gpt-oss-120b.json</a>. Put those hosts in OpenRouter's provider order and you stop getting whichever host comes up.</p>
<p>If you want us to test your actual jobs on cheaper models, the first report is free. <a href="/sample-report">See a sample report.</a></p>
<p class="art-by">Source: <a href="https://github.com/unblinkr/bitdepth/tree/main/data/public/v1/or">data/public/v1/or</a>, as of {HOST_ARTICLE_DATE} (40 nights from Oct 27, 2026). Numbers against a stated reference. Not a claim about why any host answers as it does.</p>
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/leaderboard">See the leaderboard</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def page_price_article(abs_base: str) -> str:
    """/blog/open-model-prices-move: how often open-model host prices moved, Oct 27 to Dec 13, 2026. A dated result."""
    snaps, comps, n, up, down, nights_changed = PRICE_TOTALS
    jm, jt, jd, j0, j1, jx = PRICE_JUMP
    title = f"{n} price changes in {comps} nights | Bitdepth"
    desc = (f"Across seven open models on OpenRouter, host output prices changed by more than 1% {n} times in {comps} nights. "
            f"The cheapest DeepSeek V4 Pro host changed {PRICE_MODEL_ROWS[0][4]} times. As of {PRICE_ARTICLE_DATE}.")
    url = f"{abs_base}/{PRICE_ARTICLE_PATH}"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": PRICE_ARTICLE_TITLE,
                     "datePublished": PRICE_ARTICLE_DATE_ISO, "author": {"@type": "Organization", "name": "Bitdepth"},
                     "publisher": {"@type": "Organization", "name": "Bitdepth"}, "mainEntityOfPage": url, "description": desc})
    totals = _table(["What we counted", "Result"], [
        ("Output price changes over 1%", str(n)),
        ("Nights with at least one change", f"{nights_changed} of {comps}"),
        ("Changes that went up", str(up)),
        ("Changes that went down", str(down)),
        ("Largest single rise", f"{jm} on {jt}: ${j0:.2f} to ${j1:.2f} per million output tokens on {jd} ({jx})"),
    ])
    per_model = _table(["Model", "Nights recorded", "Price changes over 1%", "Times the cheapest host changed"],
                       [(lbl, str(k), str(c), str(f)) for lbl, _, k, c, f in PRICE_MODEL_ROWS])
    never = [r[0] for r in PRICE_MODEL_ROWS if r[4] == 0]
    by = {r[0]: r for r in PRICE_MODEL_ROWS}
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n'
         f'<script type="application/ld+json">{ld}</script>\n<div class="home">\n', nav("", "article")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>{escape(PRICE_ARTICLE_TITLE)}</h1>
<p class="sub">The host that was cheapest when you set up your route may not be cheapest now.</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
<p class="art-by">Bitdepth &middot; {PRICE_ARTICLE_DATE} &middot; price snapshots as of {PRICE_ARTICLE_DATE}</p>
<p>In {comps} nights, OpenRouter hosts of seven open models changed their output price by more than 1% {n} times. {up} went up. {down} went down. Only one night had no change at all.</p>
<p>People are arguing about price this month. One r/ClaudeAI thread says a new model costs more per task than the one it replaced. Another says each new release is less subsidized than the last. Both are about the big labs. On open-model hosts, prices move faster and in both directions.</p>
<p>Every night we record the list price of every OpenRouter host for the seven open models we grade. Here is what {snaps} snapshots, Oct 27 to {PRICE_ARTICLE_DATE}, show. Each snapshot is compared with the one before it.</p>
</article>
{totals}
<article class="art">
<h2>Prices jump, both ways</h2>
<p>Prices don't drift down smoothly. Two DeepSeek V4 Pro hosts, {escape(PRICE_ROUND_TRIPS[0][1])} and {escape(PRICE_ROUND_TRIPS[1][1])}, each rose 4x or more in one night and came back down within a week. Each did it twice in November. The {jx} rise on {jd} was one of those nights.</p>

<h2>The cheapest host keeps changing</h2>
<p>If you chose a host in October because it was cheapest, there is a good chance it isn't now.</p>
</article>
{per_model}
<article class="art">
<p>On DeepSeek V4 Pro the cheapest host changed {by["DeepSeek V4 Pro"][4]} times. On DeepSeek V4.1 Flash, {by["DeepSeek V4.1 Flash"][4]}. On gpt-oss-120b, {by["gpt-oss-120b"][4]}. On {", ".join(never[:-1])} and {never[-1]}, never in the nights we recorded.</p>
<p>A price change is a good moment to recheck a host. We don't know why a price changes and we don't guess. But you should know whether the answer quality you got last month still holds.</p>

<h2>What this does not show</h2>
<ul>
<li><b>List output prices on OpenRouter only.</b> Input prices, caching discounts and direct contracts are not in this count.</li>
<li><b>A 1% threshold catches small changes too.</b> Not every change here moves a bill.</li>
<li><b>Not every model ran every night.</b> DeepSeek V4.1 Flash joined on Nov 4, Mistral Large 4 on Nov 5, and GLM 5.3 Flash, Gemma 4 31B and MiMo V2.6 Pro on Nov 10. Mistral Large 4, GLM 5.3 Flash, Gemma 4 31B and MiMo V2.6 Pro ran two nights a week from Nov 12 to Dec 8. Each recorded night is compared with the one before it.</li>
<li><b>Quality is a separate check.</b> This post counts prices. Our scores are on the <a href="/leaderboard">leaderboard</a>.</li>
</ul>

<h2>What to do</h2>
<p>Treat host choice like a subscription you review, not a setting you forget. Our route lists rebuild every night: the hosts inside our reference, cheapest first. For DeepSeek V4 Pro it is <a href="/data/v1/routes/deepseek/deepseek-v4-pro.json">/data/v1/routes/deepseek/deepseek-v4-pro.json</a>. If you want the week's moves without checking yourself, the newsletter below sends them every week.</p>
<p>If you want us to test your actual jobs on cheaper models, the first report is free. <a href="/sample-report">See a sample report.</a></p>
<p class="art-by">Source: <a href="https://github.com/unblinkr/bitdepth/tree/main/data/runs">data/runs/&lt;date&gt;/endpoints.json</a> for every night from Oct 27 to {PRICE_ARTICLE_DATE}, counted with <code>probe/pricewatch.py</code>. Numbers only. Not a claim about why any price moved.</p>
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/leaderboard">See the leaderboard</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def page_drift_article(abs_base: str) -> str:
    """/blog/host-drift: hosts whose score moved 10 points or more, last 3 nights vs first 3, as of Dec 20, 2026. A dated result."""
    nights, hosts, flagged, n_down, n_up = DRIFT_TOTALS
    title = f"{flagged} hosts moved 10 points or more | Bitdepth"
    desc = (f"We compare each OpenRouter host's last three nights with its first three. {flagged} of {hosts} hosts of seven open models "
            f"moved 10 points or more: {n_down} down, {n_up} up. As of {DRIFT_ARTICLE_DATE}.")
    url = f"{abs_base}/{DRIFT_ARTICLE_PATH}"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": DRIFT_ARTICLE_TITLE,
                     "datePublished": DRIFT_ARTICLE_DATE_ISO, "author": {"@type": "Organization", "name": "Bitdepth"},
                     "publisher": {"@type": "Organization", "name": "Bitdepth"}, "mainEntityOfPage": url, "description": desc})
    down = _table(["Model", "Host", "First 3 nights", "Last 3 nights", "Change", "Median host, same nights", "On route list"],
                  [(lbl, tag, f"{a:.1f}", f"{b:.1f}", f"{c:+.1f}", f"{m:.1f}", "yes" if on else "no")
                   for lbl, _, tag, a, b, c, m, on in DRIFT_DOWN])
    up = _table(["Model", "Host", "First 3 nights", "Last 3 nights", "Change"],
                [(lbl, tag, f"{a:.1f}", f"{b:.1f}", f"{c:+.1f}") for lbl, _, tag, a, b, c in DRIFT_UP])
    case = DRIFT_DOWN[0]
    dsp = [r for r in DRIFT_DOWN if r[0] == "DeepSeek V4 Pro"]
    still_on = sum(1 for r in DRIFT_DOWN if r[7])
    f5, l5 = DRIFT_CASE_FIRST5, DRIFT_CASE_LAST5
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n'
         f'<script type="application/ld+json">{ld}</script>\n<div class="home">\n', nav("", "article")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>{escape(DRIFT_ARTICLE_TITLE)}</h1>
<p class="sub">The model stayed the same. The host's score didn't.</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
<p class="art-by">Bitdepth &middot; {DRIFT_ARTICLE_DATE} &middot; nightly grades as of {DRIFT_ARTICLE_DATE}</p>
<p>We compare each host's average score over its last three nights with its first three. Of {hosts} OpenRouter hosts of seven open models, {flagged} moved 10 points or more. {n_down} went down. {n_up} went up.</p>
<p>A thread on r/LocalLLaMA asks why the same model seems worse on a different setup. That question has a measurable answer if you check every night.</p>
<p>We send the same prompts to every OpenRouter host of these models each night and grade the answers by code, no model grading another model. A score is the share of a host's answers that match our reference: the most common answer among hosts that declare full precision. These are {nights} nights, Oct 27 to {DRIFT_ARTICLE_DATE}.</p>

<h2>The hosts that went down</h2>
<p>The last column but one is the median score of every host of the same model on the same three nights. It shows whether the whole field moved or one host did.</p>
</article>
{down}
<article class="art">
<p><b>The clearest case.</b> One gpt-oss-120b host, {escape(case[2])}, scored {min(f5):.1f} to {max(f5):.1f} in its first five nights. Its last five scored {min(l5):.1f} to {max(l5):.1f}. On its last three nights the median gpt-oss-120b host scored {case[6]:.1f}. Our route list for gpt-oss-120b leaves this host out.</p>
<p><b>Three DeepSeek V4 Pro hosts fell together.</b> {escape(dsp[0][2])}, {escape(dsp[1][2])} and {escape(dsp[2][2])} each fell {abs(dsp[2][5]):.0f} to {abs(dsp[0][5]):.0f} points, to about 46. The median DeepSeek V4 Pro host scored {dsp[0][6]:.1f} on the same nights.</p>

<h2>What failed: our own route lists</h2>
<p>{still_on} of the {n_down} hosts that went down are still on our route lists, including all three DeepSeek V4 Pro hosts. A route list goes by a host's average over all its nights, and a fall in the last week or two has not pulled those averages outside our reference yet. Until that changes, check the drift list next to the route list: <a href="/data/v1/drift.json">/data/v1/drift.json</a>.</p>

<h2>It cuts both ways</h2>
<p>{n_up} hosts got better by 10 points or more. A host you ruled out in November may be worth another look.</p>
</article>
{up}
<article class="art">
<p>The DeepSeek V4 Pro host on digitalocean has not been on OpenRouter's list since Nov 23, so its last three nights are Nov 21 to 23.</p>

<h2>What this does not show</h2>
<ul>
<li><b>Our prompt set changed on Dec 9.</b> From that night we grade a new fixed set, and most nights grade 15 prompts, so one answer moves a night's score by about 7 points. For a host graded before Dec 9, the first three nights and the last three use different prompts. That is why the down table shows the median host on the same nights.</li>
<li><b>Some hosts are new.</b> Two hosts in the down table, fireworks/us/spot and inferact-vllm/openrouter, were first graded on Dec 9 or later, so their whole history is on the new set.</li>
<li><b>Our prompts are short and checkable.</b> Math, JSON, string tasks, finding a code in a long text. A drop here may or may not show up in your job.</li>
<li><b>We don't know why a score moves, and we don't guess.</b> We report numbers against a stated reference.</li>
</ul>

<h2>What to do</h2>
<p>Don't test a host once and forget it. If you route open models yourself, recheck at least monthly and after any price or listing change. Our grades run every night, and every host that moved 10 points or more is in <a href="/data/v1/drift.json">drift.json</a>. The <a href="/leaderboard">leaderboard</a> shows each host's nightly scores.</p>
<p>If you want us to test your actual jobs on cheaper models, the first report is free. <a href="/sample-report">See a sample report.</a></p>
<p class="art-by">Source: <a href="https://github.com/unblinkr/bitdepth/tree/main/data/public/v1">data/public/v1/drift.json and data/public/v1/routes</a>, and <a href="https://github.com/unblinkr/bitdepth/tree/main/data/trend">data/trend/2026-12-20.json</a>, as of {DRIFT_ARTICLE_DATE} ({nights} nights from Oct 27, 2026). Numbers against a stated reference. Not a claim about why any host answers as it does.</p>
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/leaderboard">See the leaderboard</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def page_off_article(abs_base: str) -> str:
    """/blog/why-hosts-are-off: every endpoint left off a route list, by the reason on file, as of Dec 27, 2026. A dated result."""
    nights, n_on, n_off = OFF_TOTALS
    total = n_on + n_off
    r = {k: n for k, _, n in OFF_REASONS}
    title = f"{n_off} of {total} hosts are off our route lists | Bitdepth"
    desc = (f"Our route lists for seven open models on OpenRouter leave out {n_off} of {total} hosts. "
            f"{r['outside']} are out for their scores. As of {OFF_ARTICLE_AS_OF_LABEL}.")
    url = f"{abs_base}/{OFF_ARTICLE_PATH}"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": OFF_ARTICLE_TITLE,
                     "datePublished": OFF_ARTICLE_DATE_ISO, "author": {"@type": "Organization", "name": "Bitdepth"},
                     "publisher": {"@type": "Organization", "name": "Bitdepth"}, "mainEntityOfPage": url, "description": desc})
    reasons = _table(["Why a host is off the route list", "Hosts"], [(lbl, str(n)) for _, lbl, n in OFF_REASONS])
    models = _table(["Model", "On the route list", "Off"], [(lbl, str(a), str(b)) for lbl, _, a, b in OFF_MODELS])
    listing = r["delisted"] + r["zdr"]
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n'
         f'<script type="application/ld+json">{ld}</script>\n<div class="home">\n', nav("", "article")]
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>{escape(OFF_ARTICLE_TITLE)}</h1>
<p class="sub">A host that answers well can still be the wrong host to send a request to.</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
<p class="art-by">Bitdepth &middot; {OFF_ARTICLE_DATE} &middot; route lists as of {OFF_ARTICLE_AS_OF_LABEL}</p>
<p>Our route lists name the OpenRouter hosts we would send a request to, cheapest first. As of {OFF_ARTICLE_AS_OF_LABEL} they hold {n_on} hosts across seven open models and leave out {n_off}. Only {r['outside']} of the {n_off} are out because their scores sit outside our reference.</p>
<p>Every night we send the same prompts to every OpenRouter host of these models and grade the answers by code, no model grading another model. A host makes the route list when its score is within our reference over at least 7 graded nights and nothing else on file rules it out. These are {nights} nights, Oct 27 to {OFF_ARTICLE_AS_OF_LABEL}.</p>

<h2>Why hosts are off</h2>
<p>Each excluded host carries one reason in its route list file. Here they are, counted.</p>
</article>
{reasons}
<article class="art">
<p><b>{listing} of the {n_off} are out for listing or data retention.</b> {r['delisted']} hosts are no longer listed on OpenRouter for that model. {r['zdr']} no longer show zero data retention. A further {r['incident']} belong to providers with an open incident notice on OpenRouter's announcements page.</p>
<p><b>{r['nights']} are too new to judge.</b> They have fewer than 7 graded nights, or no graded answers yet.</p>
<p><b>{r['shadow']} are out for a technical reason.</b> OpenRouter reads a host tag as a prefix, so a tag like alibaba/fp8 would also send traffic to alibaba/fp8/us-east-1. When the longer tag is left out, we leave out the shorter one too, so the list can never route to a host we excluded.</p>

<h2>Per model</h2>
</article>
{models}
<article class="art">
<p>DeepSeek V4 Pro has the largest share off: {OFF_MODELS[4][3]} of its {OFF_MODELS[4][2] + OFF_MODELS[4][3]} hosts. Mistral Large 4 has one host on its list.</p>

<h2>What failed: the score gate is slow</h2>
<p>The score gate goes by a host's average over all its nights. Our Dec 20 post found 9 hosts whose last three nights fell 10 points or more below their first three. As of {OFF_ARTICLE_AS_OF_LABEL}, {OFF_DRIFT_STILL_ON} of those 9 are still on our route lists. A recent fall shows in <a href="/data/v1/drift.json">drift.json</a> before it moves a host off the list. Check both.</p>

<h2>What this does not show</h2>
<ul>
<li><b>These are reasons on file, not a judgment of any provider.</b> They come from OpenRouter's listings and our trust and incident files. We don't say why a host lost a listing or a setting.</li>
<li><b>One reason per host.</b> A host can fail more than one check. We count the first reason on file, and a listing or data retention flag comes before the score.</li>
<li><b>It changes nightly.</b> A host off the list today can be back next week. Last week the same files held 120 hosts on and 126 off.</li>
<li><b>Our prompts are short and checkable.</b> A host within our reference can still be wrong for your job.</li>
</ul>

<h2>What to do</h2>
<p>Check more than the score before you route: listing, data retention and incidents. Each route list's excluded section gives the reason word for word, and the allowed section comes as a provider block you can paste into an OpenRouter request. Start at the <a href="/leaderboard">leaderboard</a>.</p>
<p>If you want us to test your actual jobs on cheaper models, the first report is free. <a href="/sample-report">See a sample report.</a></p>
<p class="art-by">Source: <a href="https://github.com/unblinkr/bitdepth/tree/main/data/public/v1/routes">data/public/v1/routes</a> and <a href="https://github.com/unblinkr/bitdepth/tree/main/data/public/v1">data/public/v1/drift.json</a>, as of {OFF_ARTICLE_AS_OF_LABEL} ({nights} nights from Oct 27, 2026). Numbers against a stated reference. Not a claim about why any host answers as it does.</p>
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/leaderboard">See the leaderboard</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def page_blog(abs_base: str) -> str:
    """/blog: every post, newest first."""
    title = "Research | Bitdepth"
    desc = "What the nightly tests show about AI hosts, prices and cheaper models."
    url = f"{abs_base}/blog"
    h = [head(title, desc, url, abs_base + "/og/home.png", False, "/"),
         '<link rel="stylesheet" href="/assets/home.css">\n<div class="home">\n', nav("", "article")]
    items = "".join(f'<h2><a href="/{p}">{escape(t)}</a></h2><p class="art-by">{escape(d)}</p><p>{escape(line)}</p>'
                    for p, d, t, line in BLOG_POSTS)
    h.append(f"""<section class="lhero shero"><div class="wrap"><div class="lhead">
<h1>Research</h1>
<p class="sub">{escape(desc)}</p></div></div></section>
<section class="hsec"><div class="wrap narrow"><article class="art">
{items}
</article>
{NEWSLETTER_BOX}
<div class="lcta" style="margin-top:36px"><a class="btn" href="/leaderboard">See the leaderboard</a></div>
</div></section>
""")
    h.append(footer())
    h.append("</div></body></html>\n")
    return "".join(h)


def og_home(path: Path) -> None:
    """Share card for the home page and the sample report: the headline and the two bars."""
    from PIL import Image, ImageDraw

    before, after = routine_totals()
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    ink, muted, was, now = "#14291F", "#4E5B53", "#A9A08C", "#178A63"
    d.text((64, 56), "BITDEPTH", font=_font("Inter-SemiBold.otf", 22), fill=muted)
    d.text((64, 104), "Cut your AI bill.", font=_font("DejaVuSerif.ttf", 72), fill=ink)
    d.text((64, 190), "Keep the quality.", font=_font("DejaVuSerif.ttf", 72), fill=ink)
    x0, x1 = 190, 960
    for y, label, val, col, frac in [(356, "Today", before, was, 1.0), (412, "After", after, now, after / before)]:
        d.text((64, y - 2), label, font=_font("Inter-SemiBold.otf", 26), fill=ink)
        d.rounded_rectangle((x0, y, x0 + max(10, (x1 - x0) * frac), y + 30), radius=4, fill=col)
        d.text((x1 + 24, y - 2), money(val), font=_font("Inter-SemiBold.otf", 26), fill=ink)
    d.text((64, 500), f"{money(before - after)} saved every month on five everyday AI jobs.", font=_font("Inter-SemiBold.otf", 30), fill=ink)
    d.text((64, H - 56), f"bitdepth.dev   ·   Bitdepth test on sample jobs, {ROUTINE_DATE}", font=_font("Inter-Regular.otf", 20), fill=muted)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, optimize=True)


def og_ratings(path: Path) -> None:
    """Share card for the ratings homepage: pine ground, the headline, the A to D scale."""
    from PIL import Image, ImageDraw

    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#1E3B2F")
    d = ImageDraw.Draw(im)
    for x in range(0, W, 22):
        for y in range(0, H, 22):
            d.point((x, y), fill="#2A4A3C")
    d.text((64, 60), "BITDEPTH", font=_font("Inter-SemiBold.otf", 24), fill="#D9B45A")
    d.text((64, 130), "The rating standard", font=_font("DejaVuSerif.ttf", 76), fill="#F4EEE2")
    d.text((64, 222), "for AI inference.", font=_font("DejaVuSerif.ttf", 76), fill="#F4EEE2")
    for i, (g, col) in enumerate([("A", "#F4EEE2"), ("B", "#8FBFA6"), ("C", "#D9B45A"), ("D", "#E0949E")]):
        x = 64 + i * 150
        d.rectangle((x, 380, x + 120, 500), outline=col, width=3)
        d.text((x + 38, 400), g, font=_font("DejaVuSerif.ttf", 72), fill=col)
    d.text((64, H - 64), "Every endpoint serving an open-weight model, rated nightly.   bitdepth.dev",
           font=_font("Inter-Regular.otf", 24), fill="#BFCBC2")
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, optimize=True)


# ---------------------------------------------------------------- build


def build(data: dict[str, Any], out: Path, base: str, preview: bool, abs_base: str, home: bool) -> list[Path]:
    """Write every page and image under out. base is the URL path prefix ('' or '/lab')."""
    written: list[Path] = []

    def w(rel: str, text: str) -> None:
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        written.append(p)

    depth_root = "../" if base else ""
    board_html = page_board(data, base, "/", preview, abs_base)
    if base:
        w("index.html", board_html)
    else:
        w("leaderboard/index.html", board_html)
        if home:
            w("index.html", page_home(data, abs_base))
            w("bill-savings/index.html", page_home_savings(data, abs_base, "/bill-savings"))
            w("sample-report/index.html", page_sample(abs_base))
            w(f"{ARTICLE_PATH}/index.html", page_article(abs_base))
            w(f"{AGENT_ARTICLE_PATH}/index.html", page_agent_article(abs_base))
            w(f"{HOST_ARTICLE_PATH}/index.html", page_host_article(abs_base))
            w(f"{PRICE_ARTICLE_PATH}/index.html", page_price_article(abs_base))
            w(f"{DRIFT_ARTICLE_PATH}/index.html", page_drift_article(abs_base))
            w(f"{OFF_ARTICLE_PATH}/index.html", page_off_article(abs_base))
            w("blog/index.html", page_blog(abs_base))
            og_home(out / "og" / "home.png")
            written.append(out / "og" / "home.png")
            og_ratings(out / "og" / "ratings.png")
            written.append(out / "og" / "ratings.png")
    w("charts/index.html", page_charts(data, base, "/", preview, abs_base))
    if not preview and (out / "badge").exists():
        shutil.rmtree(out / "badge")  # a badge says "matches the reference", so only tonight's list has one
    for m in data["models"]:
        s = slug_of(m)
        w(f"m/{s}/index.html", page_model(data, m, base, "/", preview, abs_base))
        og_model(m, out / "og" / f"{s}.png", preview)
        written.append(out / "og" / f"{s}.png")
        if not preview:
            for e in rows(m)["ranked"]:
                w(f"badge/{s}/{e['provider_slug']}.svg", badge_svg(nice_name(m), m.get("as_of", ""), f"{abs_base}/m/{s}"))
    og_board(data, out / "og" / "board.png", preview)
    written.append(out / "og" / "board.png")
    w("badge/sample.svg", badge_svg("DeepSeek V4 Pro", "sample", abs_base))
    if not preview:
        dst = out / "data" / "v1"
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(ROOT / "data" / "public" / "v1", dst)
    del depth_root
    return written


MARKER = "generated by probe.site"


def sitemap(site: Path, data: dict[str, Any]) -> None:
    """Add the leaderboard, charts, compare and per-model URLs to sitemap.xml once each."""
    p = site / "sitemap.xml"
    text = p.read_text() if p.exists() else (
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n</urlset>\n')
    as_of = data["index"]["as_of"]
    urls = [f"{SITE}/sample-report", f"{SITE}/blog", f"{SITE}/{ARTICLE_PATH}", f"{SITE}/{AGENT_ARTICLE_PATH}", f"{SITE}/{HOST_ARTICLE_PATH}", f"{SITE}/{PRICE_ARTICLE_PATH}", f"{SITE}/{DRIFT_ARTICLE_PATH}", f"{SITE}/{OFF_ARTICLE_PATH}", f"{SITE}/leaderboard", f"{SITE}/charts"] + [f"{SITE}/m/{slug_of(m)}" for m in data["models"]]
    add = "".join(f"  <url><loc>{u}</loc><lastmod>{as_of}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>\n"
                  for u in urls if f"<loc>{u}</loc>" not in text)
    text = text.replace(f"<loc>{SITE}/</loc><lastmod>", f"<loc>{SITE}/</loc><lastmod>{as_of}</lastmod><x>", 1)
    if "<x>" in text:
        text = re.sub(r"<x>[0-9-]+</lastmod>", "", text)
    text = text.replace("</urlset>", add + "</urlset>")
    p.write_text(text)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--preview", action="store_true", help="placeholder data into site/lab/")
    g.add_argument("--live", action="store_true", help="real data into site/ (savings page at /, leaderboard at /leaderboard)")
    ap.add_argument("--data", default=str(ROOT / "data" / "public" / "v1"))
    ap.add_argument("--site", default=str(ROOT / "site"))
    a = ap.parse_args(argv)
    data = load(Path(a.data))
    site = Path(a.site)
    if a.preview:
        out = site / "lab"
        written = build(placeholder(data), out, "/lab", True, SITE + "/lab", home=True)
    else:
        home = site / "index.html"
        if home.exists() and MARKER not in home.read_text():
            dst = site / "compare" / "index.html"
            dst.parent.mkdir(parents=True, exist_ok=True)
            text = home.read_text().replace('<link rel="canonical" href="https://bitdepth.dev/">',
                                            '<link rel="canonical" href="https://bitdepth.dev/compare">')
            dst.write_text(text)
            home.unlink()
            print("moved the hand-written home page to site/compare/index.html")
        written = build(data, site, "", False, SITE, home=True)
        sitemap(site, data)
        written += sync_chrome(site)
    print(f"wrote {len(written)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
