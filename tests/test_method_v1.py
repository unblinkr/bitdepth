import json

from probe import MODELS, V1_FROM, is_active, is_deep, method_for, night_cap
from probe.generators import FIXED_V1_PATH, fixed_v1_set, fresh_set, load_jsonl
from probe.run import effective_cap, month_billed, select_prompts


def test_method_switches_on_v1_from():
    assert method_for("2026-12-08") == "v0"
    assert method_for(V1_FROM) == "v1"
    assert night_cap("2026-12-08") == 7.75
    assert night_cap(V1_FROM) == 2.00


def test_every_model_runs_every_v1_night():
    for d in ("2026-12-09", "2026-12-10", "2026-12-13"):
        assert len([m for m in MODELS if is_active(m, d)]) == len(MODELS)


def test_sunday_is_deep_other_nights_pulse():
    assert is_deep("2026-12-13")  # Sunday
    assert not is_deep("2026-12-09")  # Wednesday
    assert is_deep("2026-12-01")  # v0 nights were all deep


def test_v1_fixed_file_matches_generator():
    assert load_jsonl(FIXED_V1_PATH) == fixed_v1_set()


def test_v1_needle_is_short_and_ids_are_new():
    rows = fixed_v1_set()
    needles = [r for r in rows if r["family"] == "needle"]
    assert all(len(r["prompt"].split()) < 800 for r in needles)
    assert all(r["id"].startswith("fixed1-") for r in rows)
    assert all(p["id"].startswith("fresh1-") for p in fresh_set("2026-12-09"))


def test_pulse_and_deep_sizes():
    f, fr, shape = select_prompts("2026-12-09")
    assert (len(f), len(fr), shape) == (10, 5, "pulse")
    assert {p["family"] for p in f} == {"math", "json", "string", "needle", "echo"}
    f, fr, shape = select_prompts("2026-12-13")
    assert (len(f), len(fr), shape) == (48, 12, "deep")


def test_pulse_fixed_ids_repeat_night_to_night():
    a, _, _ = select_prompts("2026-12-09")
    b, _, _ = select_prompts("2026-12-10")
    assert [p["id"] for p in a] == [p["id"] for p in b]


def _write_run(base, date, billed):
    d = base / date
    d.mkdir(parents=True)
    (d / "run.json").write_text(json.dumps({"total_billed_usd": billed}))


def test_monthly_cap_counts_only_v1_nights_in_month(tmp_path):
    _write_run(tmp_path, "2026-12-05", 3.0)  # v0, ignored
    _write_run(tmp_path, "2026-12-10", 4.0)
    _write_run(tmp_path, "2026-12-11", 5.5)
    _write_run(tmp_path, "2026-11-30", 9.0)  # other month
    assert month_billed("2026-12-12", tmp_path) == 9.5
    assert effective_cap("2026-12-12", tmp_path) == 2.0
    _write_run(tmp_path, "2026-12-12", 1.5)
    assert effective_cap("2026-12-13", tmp_path) == 1.0
    _write_run(tmp_path, "2026-12-13", 1.0)
    assert effective_cap("2026-12-14", tmp_path) == 0.0
