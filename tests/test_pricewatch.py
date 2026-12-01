from probe import pricewatch


def snap(date, prices):
    return {"date": date, "models": {"m": {"endpoints": [
        {"tag": t, "price_out": p / 1e6} for t, p in prices.items()]}}}


def test_counts_moves_and_cheapest_flips():
    snaps = [snap("d0", {"a": 1.0, "b": 2.0}),
             snap("d1", {"a": 1.0, "b": 0.5}),     # b cut 4x, becomes cheapest
             snap("d2", {"a": 1.005, "b": 1.5})]   # a moves 0.5% (noise), b rises 3x, a cheapest again
    w = pricewatch.watch(snaps)
    assert w["changes"] == 2 and w["up"] == 1 and w["down"] == 1
    assert w["biggest_up"]["tag"] == "b" and round(w["biggest_up"]["ratio"], 1) == 3.0
    assert w["biggest_down"]["to"] == 0.5
    assert w["cheapest_changed"] == {"m": 2}
    assert w["nights"] == 2 and w["from"] == "d1" and w["to"] == "d2"


def test_markdown_has_no_em_dash_and_states_no_reason():
    w = pricewatch.watch([snap("d0", {"a": 1.0}), snap("d1", {"a": 2.0})],
                         [{"model": "x/y", "tag": "h", "movement": -12.0}])
    text = pricewatch.markdown(w)
    assert "—" not in text and "y on h down 12.0 points" in text
    assert "We don't say why" in text


def test_runs_on_real_data():
    snaps = pricewatch.load_nights(pricewatch.ROOT / "data" / "runs", 7)
    assert len(snaps) == 8
    assert pricewatch.markdown(pricewatch.watch(snaps)).startswith("## AI price watch")
