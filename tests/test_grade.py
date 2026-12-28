from probe.grade import measured, rate_model, within_floor

FAMS = {"math": {"stable": True, "p75_disagree_pct": 0.5}, "json": {"stable": False, "p75_disagree_pct": 20.0},
        "string": {"stable": False, "p75_disagree_pct": 10.0}, "needle": {"stable": True, "p75_disagree_pct": 0.0},
        "echo": {"stable": True, "p75_disagree_pct": 0.0}}
DATES = [f"2026-12-{d:02d}" for d in range(1, 8)]


def fig(match=100.0, task=95.0, errors=0, rows=100, ok=100, truncated=0, misrouted=0, n=20):
    return {"match": {"math": match, "json": 80.0, "string": 80.0, "needle": 100.0, "echo": 100.0},
            "match_n": {"math": n, "json": n, "string": n, "needle": n, "echo": n},
            "task": task, "rows": rows, "errors": errors, "misrouted": misrouted, "truncated": truncated, "ok": ok}


def run(per_tag, declared=None, dates=DATES, no_ref=0.0):
    per_night = {d: {t: f(d) for t, f in per_tag.items()} for d in dates}
    decl = {d: {t: (declared or {}).get(t, "fp8") for t in per_tag} for d in dates}
    return rate_model(dates, per_night, decl, FAMS, {d: no_ref for d in dates})


def test_all_a():
    r = run({"x": lambda d: fig()})
    assert r["x"]["grade"] == "A" and r["x"]["reason"] == "all columns A"


def test_one_prompt_is_within_noise():
    assert within_floor(95.0, 20, 0.0)  # one of 20 prompts departs
    assert not within_floor(90.0, 20, 0.0)  # two of 20


def test_match_outside_nights_set_c_and_d():
    r = run({"x": lambda d: fig(match=80.0 if d <= "2026-12-02" else 100.0),
             "y": lambda d: fig(match=80.0 if d <= "2026-12-04" else 100.0)})
    assert r["x"]["grade"] == "C" and r["x"]["columns"]["M"]["nights_outside"] == 2
    assert r["y"]["grade"] == "D"


def test_task_gap_and_declared_and_errors():
    r = run({"best": lambda d: fig(task=95.0), "gap": lambda d: fig(task=91.0),
             "anon": lambda d: fig(), "err": lambda d: fig(errors=12)},
            declared={"anon": "unknown"})
    assert r["gap"]["grade"] == "B"
    assert r["anon"]["grade"] == "B"
    assert r["err"]["grade"] == "D"


def test_short_window_or_absent_is_u():
    assert run({"x": lambda d: fig()}, dates=DATES[:5])["x"]["grade"] == "U"
    r = run({"x": lambda d: fig(ok=0) if d <= "2026-12-03" else fig()})
    assert r["x"]["grade"] == "U"
    assert run({"x": lambda d: fig()}, no_ref=0.3)["x"]["grade"] == "U"


def test_failed_night_is_not_measured():
    ok = [{"status": "ok"}] * 3 + [{"status": "error"}]
    bad = [{"status": "ok"}] + [{"status": "error"}] * 5
    assert measured(ok) and not measured(bad) and not measured([])


def test_emit_holds_named_letters_until_public_date():
    from probe import emit
    m = {"slug": "x/y", "label": "y", "families": {}, "rules": ["r"], "endpoints": [{
        "tag": "p/fp8", "declared_quant": "fp8", "nights": 9, "exact_mean": 90.0, "exact_sd": 1.0,
        "families": {"string": 80.0}, "self": {"agree_pct": 95.0}, "movement": 0.0, "movement_flag": False,
        "exact_by_night": {}, "rating": {"grade": "B", "columns": {}, "reason": "r", "window": ["a", "b"]}}]}
    prices = {"p/fp8": (1.0, 2.0)}
    held = emit.model_doc(m, prices, "2026-12-10", 9, "2026-12-10")
    assert held["endpoints"][0]["grade"] == "pending"
    assert held["grade_distribution"] == [{"grade": "B", "price_out_per_m": 2.0}]
    live = emit.model_doc(m, prices, emit.GRADES_PUBLIC_FROM, 9, emit.GRADES_PUBLIC_FROM)
    assert live["endpoints"][0]["grade"] == "B"


def test_noticed_endpoints_publish_on_their_own_date():
    from probe import emit
    row = {"declared_quant": "fp8", "nights": 9, "exact_mean": 90.0, "exact_sd": 1.0,
           "families": {"string": 80.0}, "self": {"agree_pct": 95.0}, "movement": 0.0, "movement_flag": False,
           "exact_by_night": {}, "rating": {"grade": "B", "columns": {}, "reason": "r", "window": ["a", "b"]}}
    # noticed; same provider but not in its notice; provider never noticed for Dec 28
    tags = ["fireworks/spot", "fireworks/spot/flex", "inceptron/fp8"]
    m = {"slug": "z-ai/glm-5.3-flash", "label": "g", "families": {}, "rules": ["r"],
         "endpoints": [{**row, "tag": t} for t in tags]}
    def grades(day):
        return [e["grade"] for e in emit.model_doc(m, {}, day, 9, day)["endpoints"]]
    assert grades("2026-12-27") == ["pending"] * 3
    assert grades("2026-12-28") == ["B", "pending", "pending"]
    assert sum(len(t) for t in emit.NOTICED["2026-12-28"].values()) == 60


def test_t_allowance_reads_the_gap_against_noise():
    from probe.grade import t_allowance, _letter_t
    # 150 graded prompts each at about 90%: two standard errors of the difference is near 7 points
    allow = t_allowance(92.0, 150, 89.0, 150)
    assert 6.0 < allow < 7.5
    assert _letter_t(3.0, allow) == "A"
    assert _letter_t(allow + 2.0, allow) == "B"
    assert _letter_t(allow + 6.0, allow) == "C"
    assert _letter_t(allow + 9.0, allow) == "D"
    # never below 2 points, even with large samples
    assert t_allowance(99.0, 100000, 99.0, 100000) == 2.0


def test_what_would_change_names_the_binding_columns_only():
    from probe.grade import what_would_change
    rating = {"grade": "B", "columns": {
        "M": {"letter": "A", "nights_outside": 0, "nights": 7},
        "T": {"letter": "A", "task_pct": 90.0, "points_below_best": 1.0, "allowance": 6.5, "graded_prompts": 150},
        "D": {"letter": "B", "declared": None, "changed": False},
        "R": {"letter": "A", "error_pct": 0.0, "truncation_pct": 0.0, "misrouted": 0}}}
    lines = what_would_change(rating)
    assert len(lines) == 1 and lines[0].startswith("Declared precision: not declared")
    assert what_would_change({"grade": "A", "columns": rating["columns"]}) == []
    assert "—" not in " ".join(lines)


def test_an_unrateable_endpoint_does_not_set_the_bar():
    # y is present on 4 of 7 nights, so it is U; its high score must not lower x
    r = run({"x": lambda d: fig(task=90.0),
             "y": lambda d: fig(task=99.0) if d <= "2026-12-04" else fig(ok=0, task=None)})
    assert r["y"]["grade"] == "U"
    assert r["x"]["grade"] == "A" and r["x"]["columns"]["T"]["points_below_best"] == 0.0


def test_rate_limits_are_not_errors():
    from probe.grade import night_figures
    rows = [{"pinned_tag": "x", "status": s, "error": e, "prompt_id": "p", "output": "1"}
            for s, e in [("ok", None)] * 8 + [("error", "http 429: limited")] * 3 + [("error", "http 502: bad")]]
    f = night_figures("x", rows, {}, {})
    assert (f["rows"], f["errors"], f["rate_limited"], f["ok"]) == (9, 1, 3, 8)


def ratings_with_declared(per_date_label):
    # one endpoint "x", all other columns A, with a per-date declared precision label
    per_night = {d: {"x": fig()} for d in DATES}
    decl = {d: {"x": per_date_label(d)} for d in DATES}
    return rate_model(DATES, per_night, decl, FAMS, {d: 0.0 for d in DATES})["x"]


def test_undeclared_then_declared_is_b_not_c():
    # a host that starts declaring a precision partway is not penalised as if it changed
    r = ratings_with_declared(lambda d: "unknown" if d <= "2026-12-03" else "fp8")
    assert r["columns"]["D"]["letter"] == "B"
    assert r["columns"]["D"]["changed"] is False
    assert r["columns"]["D"]["declared_nights"] == 4
    assert r["grade"] == "B"
    assert "declared precision on 4 of 7 nights" in r["reason"]


def test_declared_value_change_is_c():
    # a real change between two declared precisions still reads C
    r = ratings_with_declared(lambda d: "fp8" if d <= "2026-12-03" else "fp4")
    assert r["columns"]["D"]["letter"] == "C"
    assert r["columns"]["D"]["changed"] is True
    assert r["grade"] == "C"


def test_declared_whole_window_is_a():
    r = ratings_with_declared(lambda d: "fp8")
    assert r["columns"]["D"]["letter"] == "A" and r["grade"] == "A"


def test_what_would_change_partial_declaration_reads_as_held_not_absent():
    from probe.grade import what_would_change
    rating = {"grade": "B", "columns": {
        "M": {"letter": "A", "nights_outside": 0, "nights": 7},
        "T": {"letter": "A", "task_pct": 90.0, "points_below_best": 1.0, "allowance": 6.5, "graded_prompts": 150},
        "D": {"letter": "B", "declared": "fp8", "changed": False, "declared_nights": 4, "window_nights": 7},
        "R": {"letter": "A", "error_pct": 0.0, "truncation_pct": 0.0, "misrouted": 0}}}
    lines = what_would_change(rating)
    assert len(lines) == 1 and lines[0].startswith("Declared precision: declared on 4 of 7 nights")
    assert "—" not in " ".join(lines)
