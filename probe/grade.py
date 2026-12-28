"""Rubric letters: one rating per model, endpoint and window, as the method page describes.

Four columns, lowest wins, reason printed:
- M, match: agreement with the night's reference on the model's stable families, per night.
  A night is within noise when every stable family's match is at or above 100 minus that
  family's 75th percentile of night-to-night self-disagreement. A/B: within every night of
  the window; C: outside on 1 to 3 nights; D: outside on 4 or more.
- T, task accuracy against the answer keys, pooled over the window, as points below the best
  endpoint of the model. The gap is read against its own noise: the allowance is two standard
  errors of the difference between the two accuracies (at least 2 points). A: within the
  allowance (not measurably below the best); B: within the allowance plus 3; C: plus 8;
  D: further. Method v1.1, from 2026-12-15.
- D, declared precision. A: present and unchanged; B: absent and unchanged; C: changed.
- R, reliability. Rate limits (http 429) are counted apart and are not errors. A: errors under 1%, truncation under 2%, misrouted 0; B: errors under 3%;
  C: 3% to under 10%; D: 10% or more.
U (unrated) when the endpoint has fewer than WINDOW measured nights in the window, was
absent on 3 or more of them, or the model had no reference on more than 20% of prompts.

A night on which fewer than half of the model's requests came back ok (a run that failed
for everyone, such as an exhausted account) is not measured and counts for no one. On a
measured night a family's allowance is the larger of its noise floor and one prompt, since
one prompt is the smallest difference a night can show. Reads only what the trend loaded.

Numbers against a stated reference. Not a claim about intent.
"""

from __future__ import annotations

from collections import Counter
from typing import Any

from probe.generators import FAMILIES, grade
from probe.score import norm

WINDOW = 7
ORDER = "ABCDU"
GRADE_RULE = (
    "Four columns over the last 7 measured nights, lowest wins: M match on stable families within the "
    "noise floor every night (C if outside on 1 to 3, D on 4 or more); T task accuracy not measurably "
    "below the best endpoint for A (within two standard errors of the difference, at least 2 points), "
    "within that allowance plus 3 for B, plus 8 for C; D declared precision present and unchanged for A, "
    "absent for B, changed for C; R errors under 1% for A, 3% for B, 10% for C. U when the window is short."
)


def _pct(num: int, den: int) -> float | None:
    return round(100.0 * num / den, 1) if den else None


def night_figures(
    tag: str, rows: list[dict[str, Any]], reference: dict[str, str], prompts: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    """One endpoint on one night: match by family, task accuracy, error, truncation, misroute."""
    mine = [r for r in rows if r["pinned_tag"] == tag and r["status"] != "skipped_budget"]
    # A 429 is a capacity limit on the shared OpenRouter pool, not a failed answer. It is counted
    # apart and leaves the reliability column; an endpoint limited all night still reads as absent.
    limited = [r for r in mine if r["status"] == "error" and str(r.get("error") or "").startswith("http 429")]
    ok = [r for r in mine if r["status"] == "ok"]
    m_hit: Counter = Counter()
    m_n: Counter = Counter()
    t_hit = 0
    t_n = 0
    for r in ok:
        p = prompts.get(r["prompt_id"])
        if not p:
            continue
        fam = p["family"]
        ref = reference.get(r["prompt_id"])
        if ref is not None:
            m_n[fam] += 1
            if norm(r["output"]) == ref:
                m_hit[fam] += 1
        t_n += 1
        if grade(fam, r["output"], p["answer"], p.get("schema")):
            t_hit += 1
    return {
        "match": {f: _pct(m_hit[f], m_n[f]) for f in FAMILIES},
        "match_n": {f: m_n[f] for f in FAMILIES},
        "task": _pct(t_hit, t_n),
        "task_hit": t_hit,
        "task_n": t_n,
        "rows": len(mine) - len(limited),
        "rate_limited": len(limited),
        "errors": sum(1 for r in mine if r["status"] == "error") - len(limited),
        "misrouted": sum(1 for r in mine if r["status"] == "misrouted"),
        "truncated": sum(1 for r in ok if r.get("finish_reason") == "length"),
        "ok": len(ok),
    }


def measured(rows: list[dict[str, Any]]) -> bool:
    """True when at least half of a model's requests that night came back ok."""
    sent = [r for r in rows if r["status"] != "skipped_budget"]
    return bool(sent) and sum(1 for r in sent if r["status"] == "ok") * 2 >= len(sent)


def within_floor(match: float | None, n: int, floor: float) -> bool:
    """A family's match on one night is within noise at or above 100 minus the floor, or
    when at most one of its n prompts departs from the reference."""
    if match is None or n == 0:
        return True
    one_prompt = 100.0 / n
    return match >= 100.0 - max(floor, one_prompt) - 1e-9


T_MIN_ALLOWANCE = 2.0
T_STEPS = (3.0, 8.0)


def t_allowance(p_best: float, n_best: int, p: float, n: int) -> float:
    """Two standard errors of the difference between two accuracies, in points, at least 2."""
    if not n_best or not n:
        return T_MIN_ALLOWANCE
    a, b = p_best / 100.0, p / 100.0
    se = (a * (1 - a) / n_best + b * (1 - b) / n) ** 0.5
    return max(T_MIN_ALLOWANCE, round(200.0 * se, 1))


def _letter_t(gap: float | None, allowance: float = T_MIN_ALLOWANCE) -> str:
    if gap is None:
        return "U"
    if gap <= allowance:
        return "A"
    if gap <= allowance + T_STEPS[0]:
        return "B"
    if gap <= allowance + T_STEPS[1]:
        return "C"
    return "D"


def _letter_r(err: float, trunc: float, misrouted: int) -> str:
    if err < 1 and trunc < 2 and misrouted == 0:
        return "A"
    if err < 3:
        return "B"
    if err < 10:
        return "C"
    return "D"


def what_would_change(rating: dict[str, Any]) -> list[str]:
    """The conditions that hold the letter where it is, one line per column at the final letter.

    Facts about the measurement, in the manner of an agency's upgrade factors. Not advice on
    how to run an endpoint."""
    cols = rating.get("columns")
    final = rating.get("grade")
    if not cols or final in (None, "U", "A"):
        return []
    lines = []
    m, t, d, r = cols["M"], cols["T"], cols["D"], cols["R"]
    if m["letter"] == final:
        lines.append(f"Match: outside the noise floor on {m['nights_outside']} of {m['nights']} nights. "
                     "This column rates A when every night in the window is within the floor.")
    if t["letter"] == final and t.get("points_below_best") is not None:
        need = t.get("allowance", T_MIN_ALLOWANCE)
        lines.append(f"Task accuracy: {t['task_pct']}% on {t.get('graded_prompts') or 'the'} graded prompts, "
                     f"{t['points_below_best']} points below the best endpoint. "
                     f"This column rates A within {need} points.")
    if d["letter"] == final:
        if d["changed"]:
            lines.append("Declared precision: changed during the window. This column rates A after a full "
                         "window with one declared precision.")
        elif d.get("declared_nights"):
            lines.append(f"Declared precision: declared on {d['declared_nights']} of "
                         f"{d.get('window_nights')} nights in the window. This column rates A after a full "
                         "window with one declared precision.")
        else:
            lines.append("Declared precision: not declared on OpenRouter. This column rates A when a "
                         "precision is declared and stays the same for the window.")
    if r["letter"] == final:
        lines.append(f"Reliability: errors {r['error_pct']}%, truncation {r['truncation_pct']}%, misrouted "
                     f"{r['misrouted']}. This column rates A with errors under 1%, truncation under 2% "
                     "and nothing misrouted.")
    return lines


def rate_model(
    window_dates: list[str],
    per_night: dict[str, dict[str, dict[str, Any]]],
    declared: dict[str, dict[str, str | None]],
    families: dict[str, dict[str, Any]],
    no_ref_share: dict[str, float],
) -> dict[str, dict[str, Any]]:
    """Ratings for every endpoint of one model.

    window_dates: the measured nights in the window, oldest first.
    per_night: date -> tag -> night_figures.
    declared: date -> tag -> declared quantization.
    families: the trend's family_noise output (stable flag and p75_disagree_pct).
    no_ref_share: date -> share of prompts with no reference (0 to 1).
    """
    stable = [f for f in FAMILIES if (families.get(f) or {}).get("stable")]
    floor = {f: (families.get(f) or {}).get("p75_disagree_pct") or 0.0 for f in stable}
    tags = sorted({t for d in window_dates for t in per_night.get(d, {})})
    no_ref_high = any(v > 0.2 for v in no_ref_share.values())

    task_mean: dict[str, float | None] = {}
    task_n: dict[str, int] = {}
    for t in tags:
        nights = [per_night[d][t] for d in window_dates if t in per_night.get(d, {})]
        hit = sum(x.get("task_hit", 0) for x in nights)
        n = sum(x.get("task_n", 0) for x in nights)
        if n:
            task_mean[t], task_n[t] = round(100.0 * hit / n, 1), n
        else:  # figures from before method v1.1 carry only the nightly percentage
            vals = [x["task"] for x in nights if x["task"] is not None]
            task_mean[t], task_n[t] = (round(sum(vals) / len(vals), 1) if vals else None), 0
    # Only an endpoint present on enough nights to be rated itself can set the bar for the rest.
    # On 2026-12-27 an endpoint absent on 3 or more nights set it at 93.3 on few prompts.
    def rateable(t: str) -> bool:
        return sum(1 for d in window_dates if t in per_night.get(d, {}) and per_night[d][t]["ok"] > 0) > len(window_dates) - 3
    best_tag = max((t for t in tags if task_mean[t] is not None and rateable(t)),
                   key=lambda t: task_mean[t], default=None)
    best = task_mean[best_tag] if best_tag else None

    out: dict[str, dict[str, Any]] = {}
    for t in tags:
        present = [d for d in window_dates if t in per_night.get(d, {}) and per_night[d][t]["ok"] > 0]
        absent = len(window_dates) - len(present)
        if len(window_dates) < WINDOW or absent >= 3 or no_ref_high:
            why = ("fewer than 7 measured nights" if len(window_dates) < WINDOW
                   else "absent on 3 or more nights" if absent >= 3
                   else "no reference on more than 20% of prompts")
            out[t] = {"grade": "U", "columns": None, "reason": why, "window": [window_dates[0], window_dates[-1]] if window_dates else None}
            continue
        outside = 0
        for d in present:
            f = per_night[d][t]["match"]
            n = per_night[d][t]["match_n"]
            if any(not within_floor(f.get(fam), n.get(fam, 0), floor[fam]) for fam in stable):
                outside += 1
        m = "A" if outside == 0 else ("C" if outside <= 3 else "D")
        gap = round(best - task_mean[t], 1) if best is not None and task_mean[t] is not None else None
        allow = (t_allowance(best, task_n[best_tag], task_mean[t], task_n[t])
                 if gap is not None else T_MIN_ALLOWANCE)
        tl = _letter_t(gap, allow)
        labels = [declared.get(d, {}).get(t) for d in present]
        decl_known = [x for x in labels if x and x != "unknown"]
        changed = len(set(decl_known)) > 1
        declared_all = bool(labels) and all(x and x != "unknown" for x in labels)
        dl = "C" if changed else ("A" if declared_all else "B")
        rows = sum(per_night[d][t]["rows"] for d in present)
        okn = sum(per_night[d][t]["ok"] for d in present)
        err = 100.0 * sum(per_night[d][t]["errors"] for d in present) / rows if rows else 0.0
        trunc = 100.0 * sum(per_night[d][t]["truncated"] for d in present) / okn if okn else 0.0
        mis = sum(per_night[d][t]["misrouted"] for d in present)
        rl = _letter_r(err, trunc, mis)
        letters = {"M": m, "T": tl, "D": dl, "R": rl}
        final = max(letters.values(), key=ORDER.index)
        reasons = []
        if m != "A":
            reasons.append(f"match outside the floor on {outside} of {len(present)} nights")
        if tl not in ("A", "U"):
            reasons.append(f"task accuracy {gap} points below the best endpoint (noise allowance {allow})")
        if dl == "B":
            reasons.append(f"declared precision on {len(decl_known)} of {len(present)} nights"
                           if decl_known else "declared precision absent")
        if dl == "C":
            reasons.append("declared precision changed in the window")
        if rl != "A":
            reasons.append(f"errors {err:.1f}%, truncation {trunc:.1f}%, misrouted {mis}")
        out[t] = {
            "grade": final,
            "columns": {
                "M": {"letter": m, "nights_outside": outside, "nights": len(present)},
                "T": {"letter": tl, "task_pct": task_mean[t], "points_below_best": gap,
                      "allowance": allow, "graded_prompts": task_n[t]},
                "D": {"letter": dl, "declared": labels[-1] if labels else None, "changed": changed,
                      "declared_nights": len(decl_known), "window_nights": len(present)},
                "R": {"letter": rl, "error_pct": round(err, 2), "truncation_pct": round(trunc, 2), "misrouted": mis},
            },
            "reason": "; ".join(reasons) if reasons else "all columns A",
            "window": [window_dates[0], window_dates[-1]],
        }
        out[t]["what_would_change"] = what_would_change(out[t])
    return out
