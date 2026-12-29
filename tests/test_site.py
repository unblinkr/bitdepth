import json
from pathlib import Path

from probe import site

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "public" / "v1"


def _model(endpoints, primary="string"):
    return {"model": "a/test-model", "as_of": "2026-11-04", "primary_columns": [primary], "endpoints": endpoints}


def _ep(tag, state, agree, pin, pout, nights=9):
    return {"tag": tag, "provider_slug": tag.split("/")[0], "state": state, "string": agree, "exact": agree,
            "self_agree": agree, "nights": nights, "price_in_per_m": pin, "price_out_per_m": pout,
            "declared_quant": "fp8", "movement": 0.0, "movement_flag": False}


def test_rank_is_quality_adjusted_and_outside_is_never_ranked():
    m = _model([
        _ep("cheap/fp4", "outside", 40.0, 0.1, 0.2),
        _ep("good/fp8", "within", 80.0, 0.5, 1.0),
        _ep("pricier/bf16", "within", 90.0, 1.0, 2.0),
        _ep("new/fp8", "no_data", 85.0, 0.2, 0.4, nights=2),
    ])
    r = site.rows(m)
    assert [e["tag"] for e in r["ranked"]] == ["good/fp8", "pricier/bf16"]
    assert [e["tag"] for e in r["outside"]] == ["cheap/fp4"]
    assert [e["tag"] for e in r["first"]] == ["new/fp8"]
    h = site.headline(m)
    assert "good/fp8" in h and "cheap/fp4" in h and "is rated C or D" in h


def test_first_look_model_headline_has_no_rank():
    m = _model([_ep("x/fp8", "no_data", 70.0, 0.1, 0.2, nights=1)])
    assert site.headline(m).startswith("First look at")


def test_placeholder_names_no_real_provider():
    data = site.load(DATA)
    real = {e["provider_slug"] for m in data["models"] for e in m["endpoints"]}
    ph = site.placeholder(data)
    names = {e["provider_slug"] for m in ph["models"] for e in m["endpoints"]}
    assert names.isdisjoint(real)
    assert all(n.startswith("host-") for n in names)


def test_preview_build_is_noindex_and_carries_no_real_name(tmp_path):
    data = site.load(DATA)
    real = {e["provider_slug"] for m in data["models"] for e in m["endpoints"]}
    site.build(site.placeholder(data), tmp_path, "/lab", True, site.SITE + "/lab", home=True)
    html = "".join(p.read_text() for p in tmp_path.rglob("*.html"))
    assert 'content="noindex,nofollow"' in html
    assert "placeholder data" in html
    for name in real:
        assert f'class="ep">{name}/' not in html and f'class="ep">{name}<' not in html
    assert "—" not in html
    assert (tmp_path / "og" / "board.png").exists()


def test_findings_lead_and_delisted_marker():
    from probe import site
    def ep(tag, state, nights, last, mv=None, flag=False, string=60.0):
        series = [{"date": f"2026-11-{d:02d}", "exact": 90.0} for d in range(1, last + 1)]
        return {"tag": tag, "state": state, "nights": nights, "string": string, "exact": 90.0,
                "movement": mv, "movement_flag": flag, "nightly_exact": series,
                "price_in_per_m": 1.0, "price_out_per_m": 2.0}
    a = {"model": "x/a", "label": "A", "as_of": "2026-11-10", "primary_columns": ["string"],
         "endpoints": [ep("p1", "within", 10, 10), ep("p2", "within", 10, 10), ep("gone", "outside", 8, 3, string=20.0), ep("low", "outside", 10, 10, string=25.0)]}
    b = {"model": "x/b", "label": "B", "as_of": "2026-11-10", "primary_columns": ["exact"],
         "endpoints": [ep("q1", "within", 10, 10), ep("drop", "outside", 10, 10, mv=-12.0, flag=True)]}
    ms = site.lead_order([b, a])
    assert ms[0] is a
    assert site.delisted(a, a["endpoints"][2]) == "2026-11-03"
    assert site.delisted(a, a["endpoints"][0]) is None
    m, e = site.drift_pick(ms)
    assert e["tag"] == "drop"
    html = site.findings(ms, "", "https://bitdepth.dev", "2026-11-10")
    assert "gone" in html and "not listed since" in html and "drop" in html
    assert "—" not in html


def test_live_build_puts_ratings_home_and_board_at_leaderboard(tmp_path):
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    home = (tmp_path / "index.html").read_text()
    board = (tmp_path / "leaderboard" / "index.html").read_text()
    assert "The rating standard for AI inference." in home
    assert "{{" not in home
    assert "The leaderboard." in board
    assert board.index('id="board"') < board.index("What the board found")
    assert '<link rel="canonical" href="https://bitdepth.dev/leaderboard">' in board
    assert 'href="/leaderboard"' in home and 'href="/method"' in home
    assert '<link rel="canonical" href="https://bitdepth.dev/">' in home
    # one header and one footer, the same on every generated page, and no link to a form that is not there
    for page in tmp_path.rglob("index.html"):
        text = page.read_text()
        assert text.count('<header class="bd-top">') == 1 and site.footer() in text, page
        assert 'href="/leaderboard"' in text and 'class="subnav"' not in text, page
        assert 'href="/#report"' not in text and 'href="/#how"' not in text, page
    assert "\u2014" not in home
    assert (tmp_path / "og" / "home.png").exists() and (tmp_path / "og" / "ratings.png").exists()
    # the earlier savings homepage stays reachable from the footer
    assert 'href="/bill-savings"' in home
    savings = (tmp_path / "bill-savings" / "index.html").read_text()
    assert "Cut your AI bill.<br>Keep the quality." in savings
    assert '<link rel="canonical" href="https://bitdepth.dev/bill-savings">' in savings
    assert "$258.53" in savings and "$11.04" in savings and "$247.49" in savings
    # the savings report still renders for the sample report page
    assert site.routine_totals() == (258.53, 11.04)


def test_sample_report_matches_the_test_and_says_it_is_a_sample(tmp_path):
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / "sample-report" / "index.html").read_text()
    assert "our own test jobs, not a customer" in page
    for r in site.ROUTINE_TEST:
        assert r["job"] in page and f"{r['calls']:,}" in page
    assert "$258.53" in page and "$11.04" in page and "$247.49" in page and "95.7% lower" in page
    assert sum(r["calls"] for r in site.ROUTINE_TEST) == 6270
    assert "\u2014" not in page


def test_article_matches_the_test(tmp_path):
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / site.ARTICLE_PATH / "index.html").read_text()
    assert '<link rel="canonical" href="https://bitdepth.dev/blog/five-routine-ai-jobs">' in page
    assert "$258.53" in page and "$11.04" in page and "$247.49" in page and "95.7% cut" in page
    assert "$14.89" in page and "$2.97" in page
    for job, calls, *_ in site.ARTICLE_ROWS:
        assert job in page and f"{calls:,}" in page
    by_job = {r["job"]: r for r in site.ROUTINE_TEST}
    for job, calls, before, dsk, _, oss, _, verdict in site.ARTICLE_ROWS:
        r = by_job[job]
        assert (r["calls"], r["before"]) == (calls, before)
        assert (r["after"] is None) == (verdict == "Keep")
        if r["after"] is not None:
            assert r["after"] == (dsk if "DeepSeek" in verdict else oss)
    assert 'class="subnav"' not in page
    assert "\u2014" not in page
    sample = (tmp_path / "sample-report" / "index.html").read_text()
    assert 'href="/blog/five-routine-ai-jobs"' in sample


def test_form_options_match_the_endpoint():
    js = (ROOT / "site" / "api" / "report-request.js").read_text()
    for o in site.WHERE_OPTIONS + site.BILL_OPTIONS + site.JOB_OPTIONS:
        assert f'"{o}"' in js, o


def test_agent_article_and_blog_index(tmp_path):
    import json as _json
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / site.AGENT_ARTICLE_PATH / "index.html").read_text()
    assert '<link rel="canonical" href="https://bitdepth.dev/blog/trading-agent-cheap-model">' in page
    run = _json.loads((site.ROOT / "data" / "agentlogs" / "2026-11-19" / "run.json").read_text())
    flash = [r for r in run["results"] if r["model"] == "deepseek-v4.1-flash-1017" and r["job"].startswith("cron:0274")][0]
    assert (flash["sent"], flash["passed"]) == (20, 16) and "16 of 20" in page
    assert round(flash["option_per_month_usd"]) == 23 and "about $23" in page
    assert "$0.35" in page and round(run["total_billed_usd"], 2) == 0.35
    assert "—" not in page
    blog = (tmp_path / "blog" / "index.html").read_text()
    for path, *_ in site.BLOG_POSTS:
        assert f'href="/{path}"' in blog


def test_newsletter_box_on_blog_pages(tmp_path):
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    for rel in (site.ARTICLE_PATH, site.AGENT_ARTICLE_PATH, "blog"):
        page = (tmp_path / rel / "index.html").read_text()
        assert f'href="{site.SUBSTACK_URL}"' in page and "AI price watch" in page
    assert site.SUBSTACK_URL not in (tmp_path / "sample-report" / "index.html").read_text()


def test_host_article_matches_the_nightly_files(tmp_path):
    """Every number in the Dec 6 host post is rebuilt from the trend and run files for that date."""
    from probe import emit
    built = emit.build(ROOT / "data" / "trend", ROOT / "data" / "runs", site.HOST_ARTICLE_AS_OF)
    assert built["index"]["as_of"] == site.HOST_ARTICLE_AS_OF and built["index"]["nights"] == 40
    docs = {d["model"]: d for d in built["models"]}
    routes = {r["model"]: r for r in built["routes"]}
    oss = {e["tag"]: e for e in docs["openai/gpt-oss-120b"]["endpoints"]}
    for tag, price, score, state in site.HOST_PAIR:
        e = oss[tag]
        # a host flagged after Dec 6 shows "untrusted" on rebuild; its graded state stays under graded_state
        assert (round(e["price_out_per_m"], 2), e["exact"], e.get("graded_state", e["state"])) == (price, score, state)
    for _, model, n, lo, hi, cheap, pricey in site.HOST_ROWS:
        eps = [e for e in docs[model]["endpoints"]
               if e["nights"] >= 7 and e.get("price_out_per_m") is not None and e.get("exact") is not None]
        assert len(eps) == n
        prices = [e["price_out_per_m"] for e in eps]
        assert (round(min(prices), 2), round(max(prices), 2)) == (lo, hi)
        # a host flagged after Dec 6 (for example "lost ZDR 2026-12-19") was on the Dec 6 route list
        later = {x["tag"] for x in routes[model]["excluded"]
                 if (x["why"].split(" ")[-1] if x["why"][-10:-6] == "2026" else "") > site.HOST_ARTICLE_AS_OF}
        allowed = [e for e in eps if e["tag"] in routes[model]["allow"]
                   or (e["tag"] in later and e.get("graded_state") == "within")]
        c = min(allowed, key=lambda e: (e["price_out_per_m"], -e["exact"]))
        p = max(eps, key=lambda e: (e["price_out_per_m"], e["exact"]))
        assert (c["tag"], round(c["price_out_per_m"], 2), c["exact"]) == cheap
        assert (p["tag"], round(p["price_out_per_m"], 2), p["exact"]) == pricey
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / site.HOST_ARTICLE_PATH / "index.html").read_text()
    assert '<link rel="canonical" href="https://bitdepth.dev/blog/same-model-different-host">' in page
    assert "96.0%" in page and "83.8%" in page and "about 9x" in page and "12.0 points" in page
    assert "$3.38 on Dec 3" in page
    assert "—" not in page and site.SUBSTACK_URL in page
    blog = (tmp_path / "blog" / "index.html").read_text()
    assert blog.index(site.HOST_ARTICLE_PATH) < blog.index(site.AGENT_ARTICLE_PATH)


def test_host_article_dec3_price():
    snap = json.loads((ROOT / "data" / "runs" / "2026-12-03" / "endpoints.json").read_text())
    e = [e for e in snap["models"]["deepseek-v4-pro"]["endpoints"] if e["tag"] == "baidu/fp8"][0]
    assert round(e["price_out"] * 1e6, 2) == 3.38


def test_price_article_matches_the_nightly_files(tmp_path):
    """Every number in the Dec 13 price post is recounted from data/runs/<date>/endpoints.json up to its as-of date."""
    from datetime import date, timedelta
    from probe import pricewatch
    files = sorted(f for f in (ROOT / "data" / "runs").glob("*/endpoints.json")
                   if f.parent.name <= site.PRICE_ARTICLE_AS_OF)
    snaps = [json.loads(f.read_text()) for f in files]
    w = pricewatch.watch(snaps)
    snaps_n, comps, n, up, down, nights_changed = site.PRICE_TOTALS
    assert (len(snaps), w["nights"], w["changes"], w["up"], w["down"]) == (snaps_n, comps, n, up, down)
    assert snaps[0]["date"] == "2026-10-27" and snaps[-1]["date"] == site.PRICE_ARTICLE_AS_OF
    # per-model counts, nights with a change, and the round trips, from one pass over the files
    prev, changed_nights, per_model, hist = {}, set(), {}, {}
    for i, s in enumerate(snaps):
        for lab, m in s["models"].items():
            for e in m["endpoints"]:
                p, k = e.get("price_out"), (lab, e["tag"])
                if not p:
                    continue
                hist.setdefault(k, []).append((s["date"], p))
                if i > 0 and k in prev and abs(p - prev[k]) / prev[k] > pricewatch.THRESHOLD:
                    changed_nights.add(s["date"])
                    per_model[lab] = per_model.get(lab, 0) + 1
                prev[k] = p
    assert len(changed_nights) == nights_changed
    for lbl, key, k, c, f in site.PRICE_MODEL_ROWS:
        assert sum(1 for s in snaps if key in s["models"]) == k, lbl
        assert per_model.get(key, 0) == c, lbl
        assert w["cheapest_changed"].get(key, 0) == f, lbl
    jm, jt, jd, j0, j1, jx = site.PRICE_JUMP
    b = w["biggest_up"]
    assert (b["model"], b["tag"], b["date"]) == ("deepseek-v4-pro", jt, "2026-11-10")
    assert (round(b["from"], 2), round(b["to"], 2), f"{b['ratio']:.1f}x") == (j0, j1, jx)
    for _, tag, rises in site.PRICE_ROUND_TRIPS:
        h = hist[("deepseek-v4-pro", tag)]
        for d in rises:
            i = [x[0] for x in h].index(d)
            base, d0 = h[i - 1][1], date.fromisoformat(d)
            assert h[i][1] >= 4 * base
            assert any(x[1] <= 1.5 * base for x in h[i + 1:] if date.fromisoformat(x[0]) - d0 <= timedelta(days=7))
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / site.PRICE_ARTICLE_PATH / "index.html").read_text()
    assert '<link rel="canonical" href="https://bitdepth.dev/blog/open-model-prices-move">' in page
    assert "330 times" in page and "156 went up" in page and "174 went down" in page and "45 of 46" in page
    assert "$0.44 to $3.38" in page and "changed 15 times" in page
    assert "—" not in page and site.SUBSTACK_URL in page
    blog = (tmp_path / "blog" / "index.html").read_text()
    assert blog.index(site.PRICE_ARTICLE_PATH) < blog.index(site.HOST_ARTICLE_PATH)


def test_drift_article_matches_the_nightly_files(tmp_path):
    """Every number in the Dec 20 drift post is rebuilt from the trend and run files for that date."""
    import statistics
    from probe import emit
    built = emit.build(ROOT / "data" / "trend", ROOT / "data" / "runs", site.DRIFT_ARTICLE_AS_OF)
    nights, hosts, flagged, n_down, n_up = site.DRIFT_TOTALS
    assert built["index"]["as_of"] == site.DRIFT_ARTICLE_AS_OF and built["index"]["nights"] == nights
    eps = [(d["model"], e) for d in built["models"] for e in d["endpoints"]]
    assert sum(1 for _, e in eps if e["nights"] >= 4 and e["movement"] is not None) == hosts
    drift = {(i["model"], i["tag"]): i["movement"] for i in built["drift"]["items"]}
    assert len(drift) == flagged
    assert sum(1 for v in drift.values() if v < 0) == n_down == len(site.DRIFT_DOWN)
    assert sum(1 for v in drift.values() if v > 0) == n_up == len(site.DRIFT_UP)
    routes = {r["model"]: set(r["allow"]) for r in built["routes"]}
    trend = json.loads((ROOT / "data" / "trend" / f"{site.DRIFT_ARTICLE_AS_OF}.json").read_text())
    hist = {}
    for m in trend["models"]:
        for e in m["endpoints"]:
            hist[(m["label"], e["tag"])] = [(d, v) for d, v in e["exact_by_night"].items() if v is not None]
    labels = {d["model"]: d["label"] for d in built["models"]}
    later = {(d["model"], u["tag"]): u["reason"].split()[-1] for d in built["models"] for u in d["untrusted"]
             if u["reason"].startswith(("delisted ", "lost ZDR "))}

    def means(model, tag):
        s = [v for _, v in hist[(labels[model], tag)]]
        return round(statistics.fmean(s[:3]), 1), round(statistics.fmean(s[-3:]), 1)

    for _, model, tag, a, b, c, med, on in site.DRIFT_DOWN:
        assert drift[(model, tag)] == c and means(model, tag) == (a, b), tag
        # Trust flags read the latest state on file, so a host delisted after the article's date has
        # left the route list since; the article's claim is about its own date.
        flagged_on = later.get((model, tag))
        if not (on and flagged_on and flagged_on > site.DRIFT_ARTICLE_AS_OF):
            assert (tag in routes[model]) == on, tag
        lab = labels[model]
        last3 = [d for d, _ in hist[(lab, tag)][-3:]]
        meds = [statistics.median([v for (l, _), h in hist.items() if l == lab for d2, v in h if d2 == d]) for d in last3]
        assert round(statistics.fmean(meds), 1) == med, tag
    for _, model, tag, a, b, c in site.DRIFT_UP:
        assert drift[(model, tag)] == c and means(model, tag) == (a, b), tag
    case = [v for _, v in hist[("gpt-oss-120b", "siliconflow/fp8")]]
    assert tuple(case[:5]) == site.DRIFT_CASE_FIRST5 and tuple(case[-5:]) == site.DRIFT_CASE_LAST5
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / site.DRIFT_ARTICLE_PATH / "index.html").read_text()
    assert '<link rel="canonical" href="https://bitdepth.dev/blog/host-drift">' in page
    assert "19 moved 10 points or more" in page and "6 of the 9 hosts" in page and "93.1 to 95.8" in page and "46.7 to 60.0" in page
    assert "—" not in page and site.SUBSTACK_URL in page
    blog = (tmp_path / "blog" / "index.html").read_text()
    assert blog.index(site.DRIFT_ARTICLE_PATH) < blog.index(site.PRICE_ARTICLE_PATH)


def test_off_article_matches_the_route_lists(tmp_path):
    """Every number in the Dec 28 why-hosts-are-off post is rebuilt from the route lists for Dec 27, 2026."""
    import collections
    import re
    from probe import emit
    built = emit.build(ROOT / "data" / "trend", ROOT / "data" / "runs", site.OFF_ARTICLE_AS_OF)
    nights, n_on, n_off = site.OFF_TOTALS
    assert built["index"]["as_of"] == site.OFF_ARTICLE_AS_OF and built["index"]["nights"] == nights
    assert len(built["routes"]) == len(site.OFF_MODELS) == 7
    # Trust flags read the latest state on file, so a host flagged after the article's date may have
    # moved category since. Those hosts are left out of the exact count and allowed as slack.
    def late(why):
        # A host delisted before the date and listed again after it carries both dates; the last one counts.
        dates = re.findall(r"\d{4}-\d{2}-\d{2}", why)
        return bool(dates) and max(dates) > site.OFF_ARTICLE_AS_OF and not why.startswith("would also match")
    by_model = {r["model"]: r for r in built["routes"]}
    reasons, slack, on, off = collections.Counter(), 0, 0, 0
    for lbl, model, a, b in site.OFF_MODELS:
        r = by_model[model]
        lt = sum(1 for x in r["excluded"] if late(x["why"]))
        slack += lt
        assert len(r["allowed"]) <= a <= len(r["allowed"]) + lt and len(r["excluded"]) - lt <= b <= len(r["excluded"]), model
        on += len(r["allowed"])
        off += len(r["excluded"])
        reasons.update(site.off_reason_key(x["why"]) for x in r["excluded"] if not late(x["why"]))
    assert n_on + n_off == on + off
    assert sum(n for _, _, n in site.OFF_REASONS) == n_off == sum(b for *_, b in site.OFF_MODELS)
    assert n_on == sum(a for _, _, a, _ in site.OFF_MODELS)
    share = {lbl: b / (a + b) for lbl, _, a, b in site.OFF_MODELS}
    assert max(share, key=share.get) == site.OFF_MODELS[4][0] == "DeepSeek V4 Pro"
    assert site.OFF_MODELS[6][0] == "Mistral Large 4" and site.OFF_MODELS[6][2] == 1
    for key, _, n in site.OFF_REASONS:
        assert reasons[key] <= n <= reasons[key] + slack, key
    if slack == 0:
        assert dict(reasons) == {k: n for k, _, n in site.OFF_REASONS}
    # The published files on the article's date agree exactly.
    pub = [json.loads(f.read_text()) for f in sorted((DATA / "routes").glob("*/*.json"))]
    if all(p["as_of"] == site.OFF_ARTICLE_AS_OF for p in pub):
        c = collections.Counter(site.off_reason_key(x["why"]) for p in pub for x in p["excluded"])
        assert dict(c) == {k: n for k, _, n in site.OFF_REASONS}
        assert sum(len(p["allowed"]) for p in pub) == n_on
    # The 9 hosts that fell in the Dec 20 drift post: how many are on a route list now.
    still = sum(1 for _, model, tag, *_ in site.DRIFT_DOWN if tag in by_model[model]["allow"])
    assert len(site.DRIFT_DOWN) == 9
    if slack == 0:
        assert still == site.OFF_DRIFT_STILL_ON
    data = site.load(DATA)
    site.build(data, tmp_path, "", False, site.SITE, home=True)
    page = (tmp_path / site.OFF_ARTICLE_PATH / "index.html").read_text()
    for _, lbl, n in site.OFF_REASONS:
        assert f"<td><b>{lbl}</b></td><td class=\"num\">{n}</td>" in page, lbl
    assert site.OFF_ARTICLE_TITLE in page and f"{site.OFF_DRIFT_STILL_ON} of those 9" in page
    assert "substack.com/@bitdepthdev" in page and "\u2014" not in page
    blog = (tmp_path / "blog" / "index.html").read_text()
    assert blog.index(site.OFF_ARTICLE_PATH) < blog.index(site.DRIFT_ARTICLE_PATH)


def test_hand_written_pages_carry_the_same_header_and_footer(tmp_path):
    import shutil
    for rel in site.HAND_PAGES:
        (tmp_path / rel).mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / "site" / rel / "index.html", tmp_path / rel / "index.html")
    site.sync_chrome(tmp_path)
    once = {rel: (tmp_path / rel / "index.html").read_text() for rel in site.HAND_PAGES}
    site.sync_chrome(tmp_path)
    for rel, current in site.HAND_PAGES.items():
        text = (tmp_path / rel / "index.html").read_text()
        assert text == once[rel], rel  # running it every night changes nothing
        assert site.nav("", current) in text and text.count("<header") == 1, rel
        assert site.footer() in text and text.count("<footer") == 1, rel
        assert text.count(site.CHROME_CSS) == 1 and 'href="/#' not in text, rel


def test_findings_never_name_a_host_in_its_notice_period():
    a = _ep("held/fp8", "outside", 40.0, 0.1, 0.2)
    a["grade"] = "pending"
    b = _ep("told/fp8", "outside", 45.0, 0.2, 0.4)
    b["grade"] = "D"
    m = _model([a, b, _ep("ok/fp8", "within", 90.0, 1.0, 2.0)])
    assert "told/fp8" in site.outside_sentence(m) and "held/fp8" not in site.outside_sentence(m)
    assert "held/fp8" not in site.headline(m)
    assert "held/fp8" not in site.findings([m], "", site.SITE, "2026-11-04")


def test_board_shows_right_answers_for_the_window_beside_the_long_run_match():
    e = _ep("moved/fp8", "outside", 73.6, 0.15, 0.6, nights=62)
    e.update(grade="D", grade_window=["2026-12-22", "2026-12-28"],
             grade_columns={"T": {"letter": "D", "task_pct": 59.3, "graded_prompts": 150}})
    held = _ep("quiet/fp8", "held", None, 0.1, 0.2)
    held.update(grade="pending", grade_columns=None)
    html = site.table(_model([e, held], primary="exact"))
    assert "Right answers,<br>last 7 nights" in html and "Exact match,<br>all nights" in html
    assert '<span title="Dec 22 to Dec 28, 150 graded prompts">59.3%</span>' in html
    assert "73.6%" in html
    row = html.split('class="ep">quiet/fp8')[1].split("</tr>")[0]
    assert "%" not in row
    assert html.split("<tbody>")[0].count("<th") - 1 == row.count("<td") + 2  # <thead> itself matches; two cells sit before the split


def test_placeholder_replaces_the_right_answers_figure():
    data = site.load(DATA)
    real = [site.right_answers(e) for m in data["models"] for e in m["endpoints"]]
    ph = [site.right_answers(e) for m in site.placeholder(data)["models"] for e in m["endpoints"]]
    pairs = [(a, b) for a, b in zip(real, ph) if a is not None]
    assert pairs and sum(a == b for a, b in pairs) < len(pairs) / 5
