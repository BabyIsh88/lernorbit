"""0.1.31: Freitagskontrolle am Wochenende fertig machen, Fehlerheft, Wochenziele, Aufgabenzahl, Term-Text."""
import json
import random
from datetime import date, datetime

from conftest import solve, wrong_answer
from mathewelt.clock import TZ
from mathewelt.mathcore import generate


def _answer_n(mw, sid, n, correct=True):
    for _ in range(n):
        cur = mw.session_view(sid)["current"]
        data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
        mw.answer(cur["id"], data["sample"] if correct else wrong_answer(data), cur["attempts"] + 1)


def test_friday_control_can_be_finished_on_weekend(mw, clock):
    clock.set(datetime(2026, 11, 13, 17, 0, tzinfo=TZ))  # Freitag
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 7)
    clock.set(datetime(2026, 11, 14, 10, 0, tzinfo=TZ))  # Samstag
    st = mw.today_state()
    assert st["kind"] is None
    assert st["carry"]["id"] == sid and st["carry"]["until"] == "sunday"
    assert mw.start_today("mia")["id"] == sid
    clock.set(datetime(2026, 11, 15, 18, 0, tzinfo=TZ))  # Sonntag
    v = solve(mw, sid)
    assert v["status"] == "completed"
    led = mw.db.one("SELECT day, delta FROM star_ledger WHERE session_id=?", (sid,))
    assert led["day"] == "2026-11-13" and led["delta"] == 1
    clock.set(datetime(2026, 11, 16, 9, 0, tzinfo=TZ))  # Montag: normale Woche
    assert mw.today_state()["carry"] is None
    assert mw.start_today("mia")["kind"] == "daily"


def test_unstarted_friday_control_does_not_carry(mw, clock):
    clock.set(datetime(2026, 11, 13, 17, 0, tzinfo=TZ))
    mw.start_today("mia")
    clock.set(datetime(2026, 11, 14, 10, 0, tzinfo=TZ))
    assert mw.today_state()["carry"] is None


def test_friday_control_expires_on_monday(mw, clock):
    clock.set(datetime(2026, 11, 13, 17, 0, tzinfo=TZ))
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 3)
    clock.set(datetime(2026, 11, 16, 2, 0, tzinfo=TZ))
    mw.today_state()
    assert mw.db.one("SELECT status FROM sessions WHERE id=?", (sid,))["status"] == "expired"


def test_daily_series_does_not_carry_over_weekend(mw, clock):
    clock.set(datetime(2026, 11, 12, 17, 0, tzinfo=TZ))  # Donnerstag
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 3)
    clock.set(datetime(2026, 11, 14, 10, 0, tzinfo=TZ))
    assert mw.today_state()["carry"] is None
    assert mw.db.one("SELECT status FROM sessions WHERE id=?", (sid,))["status"] == "expired"


def test_friday_open_notice(mw, clock, ha):
    clock.set(datetime(2026, 11, 13, 19, 5, tzinfo=TZ))  # Freitagabend, noch nicht angefangen
    info = mw.friday_open_notice()
    assert info and info["angefangen"] is False and info["done"] == 0
    assert mw.friday_open_notice() is None  # nur einmal pro Abend
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 5)
    clock.set(datetime(2026, 11, 14, 19, 5, tzinfo=TZ))  # Samstagabend, angefangen
    info = mw.friday_open_notice()
    assert info["angefangen"] is True and info["done"] == 5 and info["bis"] == "Sonntagabend"
    assert [e for e in ha.events if e[0].endswith("mathewelt_kontrolle_offen")]
    solve(mw, sid)
    clock.set(datetime(2026, 11, 15, 19, 5, tzinfo=TZ))  # Sonntag: fertig, keine Meldung
    assert mw.friday_open_notice() is None
    clock.set(datetime(2026, 11, 12, 19, 5, tzinfo=TZ))  # Donnerstag: nie
    assert mw.friday_open_notice() is None


def _due_review(mw, subtopic, day="2026-11-09", created="2026-11-08T17:00:00+01:00"):
    sub = mw.db.one("SELECT * FROM subtopics WHERE id=?", (subtopic,))
    if not mw.db.one("SELECT 1 FROM tasks"):
        mw.start_today("mia")
    src = mw.db.one("SELECT id FROM tasks WHERE id NOT IN (SELECT source_task_id FROM review_items) ORDER BY id")["id"]
    mw.db.x("INSERT INTO review_items(source_task_id,topic_id,subtopic_id,generator,level,prompt,due_day,created_at) "
            "VALUES(?,?,?,?,?,?,?,?)", (src, sub["topic_id"], subtopic, sub["generator"], 2, "alt", day, created))


def test_review_comes_back_even_if_topic_not_in_plan(mw, clock):
    from mathewelt import review
    items = [("brueche", "frac.kuerzen")] * 10 + [("division", "div.ohne_rest")] * 2
    usable = {"brueche": ["frac.kuerzen"], "division": ["div.ohne_rest"], "multiplikation": ["mult.einmaleins"]}
    _due_review(mw, "mult.einmaleins")
    out = review.pick(mw, date(2026, 11, 9), items, usable, 4)
    assert len(out) == 1
    pos = next(iter(out))
    assert items[pos][1] == "frac.kuerzen"   # vom am stärksten vertretenen Unterthema


def test_old_reviews_go_back_to_normal_practice(mw, clock):
    from mathewelt import review
    _due_review(mw, "mult.einmaleins", created="2026-10-01T17:00:00+02:00")
    _due_review(mw, "mult.einmaleins", created="2026-11-01T17:00:00+01:00")
    assert review.retire_old(mw, date(2026, 11, 9)) == 1
    st = [r["status"] for r in mw.db.q("SELECT status FROM review_items ORDER BY id")]
    assert st == ["dropped", "open"]


def test_review_per_day_migration(tmp_path, clock, ha):
    from mathewelt.db import Database
    from mathewelt.service import Mathewelt
    db = Database(tmp_path / "m.sqlite")
    db.set_meta("settings", {"review_per_day": 3, "daily_count": 15})
    assert Mathewelt(db, clock, ha).settings["review_per_day"] == 4
    db2 = Database(tmp_path / "n.sqlite")
    db2.set_meta("settings", {"review_per_day": 2})
    assert Mathewelt(db2, clock, ha).settings["review_per_day"] == 2


def test_subject_goals_are_bonus(mw, clock):
    from mathewelt import goals
    from test_abzeichen_faecher import ready
    ready(mw, "biologie", ["mikroskop"])
    g = goals.week_goals(mw)
    fach = [x for x in g["goals"] if x["code"].startswith("fach:")]
    assert fach and all(x["bonus"] for x in fach)
    assert g["total"] == len(g["goals"]) - len(fach) and g["bonus_total"] == len(fach)


def test_count_uses_slower_recent_pace(mw):
    from datetime import timedelta
    from test_mathe_auto import auto, history
    auto(mw)
    today = mw.clock.today()
    for d in (20, 18, 16, 13):
        history(mw, today - timedelta(days=d), 18, 2, seconds=60)
    base = mw.math_daily_count()
    for d in (3, 2, 1):
        history(mw, today - timedelta(days=d), 18, 2, seconds=130)
    slow = mw.math_daily_count()
    assert "zuletzt langsamer" in slow["reason"] and slow["seconds"] >= 125
    assert slow["count"] < base["count"]
    assert slow["count"] * slow["seconds"] <= 45 * 60


def test_count_is_careful_with_new_focus(mw):
    from datetime import timedelta
    from test_mathe_auto import auto, history
    auto(mw)
    today = mw.clock.today()
    for d in (6, 5, 4, 3):
        history(mw, today - timedelta(days=d), 15, 5, seconds=90)
    before = mw.math_daily_count()
    mw.db.set_meta("lehrstoff", {"focus": {"term.ausmultiplizieren": 1}})
    after = mw.math_daily_count()
    assert "neues Thema" in after["reason"] and after["count"] < before["count"]
    for d in (6, 5):
        history(mw, today - timedelta(days=d), 6, 0, seconds=90, sub="term.ausmultiplizieren")
    assert "neues Thema" not in mw.math_daily_count()["reason"]


def test_term_text_never_multiplies_by_one():
    rng = random.Random(1)
    for level in (1, 2, 3):
        for _ in range(400):
            t = generate("term.text", rng, level)
            assert "· 1?" not in t.prompt and " 1 " not in t.prompt.split("?")[0]
