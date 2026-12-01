"""Fehlerheft, Abzeichen, Schulnoten und Bildhilfen (0.6.0)."""

import json
from datetime import date, datetime

import pytest

from conftest import solve
from mathewelt import badges, grades, review
from mathewelt.clock import TZ
from mathewelt.mathcore import REGISTRY
from mathewelt.service import MathError


def at(clock, y, m, d, h=15):
    clock.set(datetime(y, m, d, h, 0, tzinfo=TZ))


def _cfg_with(mw, status):
    cfg = mw.latest_config()
    for tid, st in status.items():
        cfg["topics"][tid]["status"] = st
    return cfg


def _review_tasks(mw, sid):
    rows = mw.db.q("SELECT data FROM tasks WHERE session_id=? AND retry_of IS NULL", (sid,))
    return [json.loads(r["data"]) for r in rows if json.loads(r["data"]).get("review_id")]


# ------------------------------------------------------------------ Fehlerheft

def test_wrong_first_try_goes_to_fehlerheft(mw):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    s = review.summary(mw)
    assert s["open"] == 15 and s["due"] == 0
    assert {r["due_day"] for r in review.recent(mw)} == {"2026-11-10"}   # Runde 1: am nächsten Tag


def test_correct_tasks_and_extras_not_in_fehlerheft(mw):
    v = mw.start_today("mia")
    solve(mw, v["id"])
    assert review.summary(mw)["total"] == 0
    ex = mw.release_extra(5, None, "eltern")
    sid = mw.db.one("SELECT id FROM sessions WHERE kind='extra'")["id"]
    solve(mw, sid, wrong_first=True)
    assert review.summary(mw)["total"] == 0


def test_review_tasks_come_back_and_get_done(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    v2 = mw.start_today("mia")
    assert v2["id"] == v["id"]                          # heute nichts Neues
    at(clock, 2026, 11, 10)
    v3 = mw.start_today("mia")
    rt = _review_tasks(mw, v3["id"])
    assert len(rt) == 4                                # Standard: bis zu 4 pro Tag (0.1.31)
    assert len({t["review_from"] for t in rt}) == 4
    assert any(t["review"] for t in v3["tasks"])
    assert v3["total"] == 15                            # ersetzt, nicht zusätzlich
    solve(mw, v3["id"])
    assert review.summary(mw)["done"] == 0              # erst nach drei Runden ausgebügelt


def test_review_spaced_1_3_7_days(mw, clock):
    """Richtig wiederholt: nach 3 und dann 7 Tagen noch einmal, danach ausgebügelt."""
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    keep = mw.db.one("SELECT MIN(id) i FROM review_items")["i"]
    mw.db.x("DELETE FROM review_items WHERE id<>?", (keep,))
    # 13.11. ist ein Freitag (Lernzielkontrolle ohne Fehlerheft): die Aufgabe kommt am Montag
    days = [((2026, 11, 10), 1, "2026-11-13"), ((2026, 11, 16), 2, "2026-11-23"), ((2026, 11, 23), 3, None)]
    for d, stage, due in days:
        at(clock, *d)
        s = mw.start_today("mia")
        assert [t["review_id"] for t in _review_tasks(mw, s["id"])] == [keep]
        solve(mw, s["id"])
        item = mw.db.one("SELECT * FROM review_items WHERE id=?", (keep,))
        assert item["stage"] == stage
        if due:
            assert item["status"] == "open" and item["due_day"] == due
            at(clock, 2026, d[1], d[2] + 1)
            s = mw.start_today("mia")
            assert _review_tasks(mw, s["id"]) == []    # dazwischen nicht
    assert item["status"] == "done"


def test_review_wrong_resets_round(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    keep = mw.db.one("SELECT MIN(id) i FROM review_items")["i"]
    mw.db.x("DELETE FROM review_items WHERE id<>?", (keep,))
    at(clock, 2026, 11, 10)
    solve(mw, mw.start_today("mia")["id"])
    at(clock, 2026, 11, 16)
    solve(mw, mw.start_today("mia")["id"], wrong_first=True)
    item = mw.db.one("SELECT * FROM review_items WHERE id=?", (keep,))
    assert (item["stage"], item["tries"], item["due_day"], item["status"]) == (0, 1, "2026-11-17", "open")


def test_review_wrong_again_reschedules_then_drops(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    keep = mw.db.one("SELECT MIN(id) i FROM review_items")["i"]
    days = [((2026, 11, 10), "2026-11-11"), ((2026, 11, 11), "2026-11-12"), ((2026, 11, 12), None)]
    for d, due in days:
        mw.db.x("DELETE FROM review_items WHERE id<>?", (keep,))   # nur einen Eintrag verfolgen
        at(clock, *d)
        s = mw.start_today("mia")
        assert [t["review_id"] for t in _review_tasks(mw, s["id"])] == [keep]
        solve(mw, s["id"], wrong_first=True)
        item = mw.db.one("SELECT * FROM review_items WHERE id=?", (keep,))
        if due:
            assert item["status"] == "open" and item["due_day"] == due
    assert item["status"] == "dropped" and item["tries"] == review.REVIEW_MAX_TRIES


def test_review_respects_disabled_topic(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    mw.save_config(_cfg_with(mw, {"division": "inactive"}), "immediate", "eltern")
    at(clock, 2026, 11, 12)
    s = mw.start_today("mia")
    rt = _review_tasks(mw, s["id"])
    rows = mw.db.q("SELECT topic_id FROM tasks WHERE session_id=?", (s["id"],))
    assert "division" not in {r["topic_id"] for r in rows}
    assert all(mw.db.one("SELECT topic_id FROM review_items WHERE id=?", (t["review_id"],))["topic_id"] != "division" for t in rt)


def test_review_off(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    mw.update_settings({"review_per_day": 0}, "eltern")
    at(clock, 2026, 11, 12)
    s = mw.start_today("mia")
    assert _review_tasks(mw, s["id"]) == []


@pytest.mark.parametrize("bad", [-1, 6, "x", None])
def test_review_setting_validated(mw, bad):
    with pytest.raises(MathError):
        mw.update_settings({"review_per_day": bad}, "eltern")


# ------------------------------------------------------------------ Abzeichen

def test_badges_awarded_once(mw, ha):
    v = mw.start_today("mia")
    solve(mw, v["id"])
    got = {b["code"] for b in badges.unseen(mw)}
    assert {"erster_stern", "fehlerfrei"} <= got
    assert badges.award_new(mw) == []                  # idempotent
    assert any(e[0].endswith("abzeichen") for e in ha.events)
    badges.mark_seen(mw)
    assert badges.unseen(mw) == []
    cat = badges.catalog(mw)
    assert cat[0]["earned"] and not cat[-1]["earned"]


def test_session_result_lists_new_badges(mw):
    v = mw.start_today("mia")
    solve(mw, v["id"])
    r = mw.session_view(v["id"])["result"]
    assert "erster_stern" in {b["code"] for b in r["badges_new"]}


def test_streak_ignores_weekend(mw, clock):
    for d in (12, 13):                                 # Do, Fr
        at(clock, 2026, 11, d)
        solve(mw, mw.start_today("mia")["id"])
    at(clock, 2026, 11, 16)                            # Mo (Wochenende dazwischen)
    solve(mw, mw.start_today("mia")["id"])
    assert "serie_3" in badges.earned_codes(mw)


def test_badge_icons_known():
    """Jedes Symbol, das ein Abzeichen nennt, ist im Frontend gezeichnet (visual.js, ICONS)."""
    import re
    from pathlib import Path
    js = (Path(__file__).resolve().parents[1] / "mathewelt" / "frontend" / "visual.js").read_text()
    block = js[js.index("const ICONS = {"):js.index("};", js.index("const ICONS = {"))]
    icons = set(re.findall(r"^  (\w+): \"", block, re.M))
    assert {"star", "medal", "clock", "target"} <= icons
    assert {b[2] for b in badges.BADGES.values()} <= icons
    assert set(badges.TOPIC_ICONS.values()) <= icons


# ------------------------------------------------------------------ Schulnoten

def test_grade_validation(mw):
    ok = {"day": "2026-11-06", "title": "Test", "grade": "2-"}
    for bad in ({**ok, "grade": "7"}, {**ok, "grade": "2--"}, {**ok, "title": " "}, {**ok, "day": "2026-12-01"},
                {**ok, "day": "gestern"}):
        with pytest.raises(MathError):
            grades.add(mw, bad, "eltern")
    r = grades.add(mw, {**ok, "grade": "2–", "topics": ["brueche", "gibtsnicht"]}, "eltern")
    g = r["grades"][0]
    assert g["grade"] == "2-" and g["topics"] == ["brueche"]


def test_grade_compare_and_delete(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"])                                  # alles beim 1. Versuch richtig
    at(clock, 2026, 11, 11)
    r = grades.add(mw, {"day": "2026-11-11", "title": "Brüche", "grade": "4", "topics": ["brueche"]}, "eltern")
    a = r["grades"][0]["app"]
    assert a["tasks"] == 5 and a["rate"] == 100 and a["stufe"] == "sehr gut"
    assert a["verdict"] == "Schule schlechter als in der App"
    r = grades.add(mw, {"day": "2026-11-11", "title": "Leer", "grade": "1", "topics": ["prozent"]}, "eltern")
    leer = [g for g in r["grades"] if g["title"] == "Leer"][0]["app"]
    assert leer["tasks"] == 0 and leer["verdict"] is None
    r = grades.delete(mw, r["grades"][0]["id"], "eltern")
    assert len(r["grades"]) == 1
    acts = [a["action"] for a in mw.db.q("SELECT action FROM audit")]
    assert "school_grade" in acts and "school_grade_delete" in acts


# ------------------------------------------------------------------ Bildhilfen

def test_visual_hidden_until_help(mw):
    import random
    gen = REGISTRY["frac.verstehen"]
    for seed in range(30):
        t = gen.func(random.Random(seed), 1)
        if t.visual:
            break
    assert t.visual and t.visual["kind"] in ("pie", "bars")
    v = mw.start_today("mia")
    cur = v["current"]
    assert cur["visual"] is None or cur["hint_level"] > 0


@pytest.mark.parametrize("gid,level", [("frac.verstehen", 1), ("frac.kuerzen", 1), ("frac.erweitern", 1),
                                       ("frac.vergleichen", 1), ("mult.einmaleins", 1), ("rat.addsub", 1)])
def test_visuals_are_consistent(gid, level):
    import random
    seen = 0
    for seed in range(60):
        if gid not in REGISTRY:
            pytest.skip(gid)
        t = REGISTRY[gid].func(random.Random(seed), level)
        v = t.visual
        if not v:
            continue
        seen += 1
        if v["kind"] == "bars":
            for b in v["bars"]:
                assert 1 <= b["d"] <= 30 and 0 <= b["n"] <= b["d"]
        elif v["kind"] == "pie":
            assert 0 <= v["n"] <= v["d"] <= 24
        elif v["kind"] == "dots":
            assert 1 <= v["rows"] <= 12 and 1 <= v["cols"] <= 12
        elif v["kind"] == "numberline":
            assert v["min"] < v["max"] and all(v["min"] <= p["x"] <= v["max"] for p in v["points"])
    assert seen


# ------------------------------------------------------------------ Neu anfangen

def _balance(mw):
    return mw.db.one("SELECT COALESCE(SUM(delta),0) s FROM star_ledger")["s"]


def test_reset_keeps_stars_and_starts_placement(mw, clock):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    solve(mw, mw.retry(v["id"])["id"]) if hasattr(mw, "retry") and mw.session_view(v["id"]).get("can_retry") else None
    at(clock, 2026, 11, 10)
    solve(mw, mw.start_today("mia")["id"])
    stars = _balance(mw)
    assert stars >= 1 and review.summary(mw)["total"] > 0
    grades.add(mw, {"day": "2026-11-10", "title": "Test", "grade": "2"}, "eltern")
    r = mw.reset_progress("eltern", keep_stars=True)
    assert r["deleted"]["sessions"] == 2
    for t in ("sessions", "tasks", "attempts", "skills", "review_items"):
        assert mw.db.one(f"SELECT COUNT(*) c FROM {t}")["c"] == 0
    assert _balance(mw) == stars and badges.earned_codes(mw) is not None
    assert len(grades.listing(mw)["grades"]) == 1
    v2 = mw.start_today("mia")
    assert v2["kind"] == "placement"
    assert "reset_progress" in [a["action"] for a in mw.db.q("SELECT action FROM audit")]


def test_reset_without_stars(mw):
    solve(mw, mw.start_today("mia")["id"])
    assert _balance(mw) == 1 and badges.unseen(mw)
    mw.reset_progress("eltern", keep_stars=False)
    assert _balance(mw) == 0
    assert mw.db.one("SELECT COUNT(*) c FROM badges")["c"] == 0
    assert badges.award_new(mw) == []                 # nichts kommt von allein zurück


# ------------------------------------------------------------------ Einstufung: alles überspringen

def test_placement_skip_has_no_limit(mw):
    mw.db.set_meta("placement_required", True)
    v = mw.start_today("mia")
    assert v["kind"] == "placement"
    for _ in range(5):
        v = mw.not_taught(v["current"]["id"])
    assert len(mw.paused_subtopics()) == 5 and v["total"] == 12


def test_daily_skip_still_limited(mw):
    v = mw.start_today("mia")
    for _ in range(3):
        v = mw.not_taught(v["current"]["id"])
    with pytest.raises(MathError):
        mw.not_taught(v["current"]["id"])


def test_placement_skip_everything_finishes(mw):
    mw.db.set_meta("placement_required", True)
    v = mw.start_today("mia")
    for _ in range(200):
        if not v["current"]:
            break
        v = mw.not_taught(v["current"]["id"])
    assert v["status"] == "completed" and v["total"] == 0
    assert mw.db.get_meta("placement_required") is False
    poss = [r["pos"] for r in mw.db.q("SELECT pos FROM tasks WHERE session_id=? ORDER BY pos", (v["id"],))]
    assert poss == list(range(len(poss)))


def test_placement_partly_skipped_counts_rest(mw):
    mw.db.set_meta("placement_required", True)
    v = mw.start_today("mia")
    v = mw.not_taught(v["current"]["id"])
    solve(mw, v["id"])
    v = mw.session_view(v["id"])
    assert v["status"] == "completed" and v["total"] == 12


def test_backfill_without_events(mw, ha):
    solve(mw, mw.start_today("mia")["id"])
    mw.db.x("DELETE FROM badges")
    ha.events.clear()
    assert badges.award_new(mw, notify=False)
    assert not [e for e in ha.events if e[0].endswith("abzeichen")]
