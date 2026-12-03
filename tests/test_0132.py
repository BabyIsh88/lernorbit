"""0.1.32: Lehrstoff der Woche mit festem Anteil, Fehlerheft lässt fast Ausgebügeltes nicht verfallen, Freitagsmeldung."""
from datetime import date, datetime

import pytest

from conftest import solve  # noqa: F401
from mathewelt.clock import TZ
from mathewelt.service import MathError
from test_0131 import _answer_n, _due_review


def _focus_count(plan, sid):
    return sum(n for subs in plan["subtopics"].values() for s, n in subs.items() if s == sid)


def test_lehrstoff_gets_fixed_share_with_many_topics(mw, clock):
    mw.update_settings({"child_grade": 7}, "papa")
    mw.apply_lehrstoff("Ausmultiplizieren", "papa")
    cfg = mw.latest_config()
    assert len(mw._usable(cfg)) >= 8   # viele Themen aktiv: vorher kam der Schwerpunkt kaum dran
    plan = mw.plan_for(date(2026, 11, 10), "daily", cfg)
    total = sum(n for subs in plan["subtopics"].values() for n in subs.values())
    assert total == plan["total"] == sum(plan["topics"].values())
    assert _focus_count(plan, "term.ausmultiplizieren") >= round(plan["total"] * 0.25)   # plus evtl. aus dem normalen Mix
    assert any("Lehrstoff der Woche" in line for line in plan["explain"])


def test_lehrstoff_share_is_split_and_can_be_switched_off(mw, clock):
    mw.update_settings({"child_grade": 7}, "papa")
    mw.apply_lehrstoff("Ausmultiplizieren, Ausklammern", "papa")
    cfg = mw.latest_config()
    plan = mw.plan_for(date(2026, 11, 10), "daily", cfg)
    a = _focus_count(plan, "term.ausmultiplizieren")
    b = _focus_count(plan, "term.ausklammern")
    assert a >= 1 and b >= 1 and abs(a - b) <= 1
    mw.update_settings({"lehrstoff_anteil": 0}, "papa")
    plan = mw.plan_for(date(2026, 11, 10), "daily", cfg)
    assert not any("Lehrstoff der Woche:" in line for line in plan["explain"])
    assert sum(n for subs in plan["subtopics"].values() for n in subs.values()) == plan["total"]


def test_lehrstoff_share_never_more_than_half(mw, clock):
    mw.update_settings({"child_grade": 7, "lehrstoff_anteil": 50}, "papa")
    mw.apply_lehrstoff("Ausmultiplizieren", "papa")
    plan = mw.plan_for(date(2026, 11, 10), "daily", mw.latest_config())
    assert _focus_count(plan, "term.ausmultiplizieren") <= plan["total"] // 2 + 1


def test_lehrstoff_share_not_in_friday_control(mw, clock):
    mw.update_settings({"child_grade": 7}, "papa")
    mw.apply_lehrstoff("Ausmultiplizieren", "papa")
    plan = mw.plan_for(date(2026, 11, 13), "friday", mw.latest_config())
    assert not any("Lehrstoff der Woche:" in line for line in plan["explain"])


def test_lehrstoff_share_setting_is_checked(mw):
    with pytest.raises(MathError):
        mw.update_settings({"lehrstoff_anteil": 80}, "papa")
    with pytest.raises(MathError):
        mw.update_settings({"lehrstoff_anteil": "viel"}, "papa")
    mw.update_settings({"lehrstoff_anteil": "35"}, "papa")
    assert mw.settings["lehrstoff_anteil"] == 35


def test_daily_session_really_contains_focus_tasks(mw, clock):
    mw.update_settings({"child_grade": 7, "mathe_anzahl_auto": False}, "papa")
    mw.apply_lehrstoff("Ausmultiplizieren", "papa")
    mw.db.set_meta("placement_required", False)   # Klassenwechsel verlangt sonst erst eine Einstufung
    v = mw.start_today("mia")
    assert v["kind"] == "daily"
    sid = v["id"]
    n = mw.db.one("SELECT COUNT(*) c FROM tasks WHERE session_id=? AND subtopic_id='term.ausmultiplizieren'", (sid,))["c"]
    assert n >= 3


def test_progressing_reviews_come_first(mw, clock):
    from mathewelt import review
    _due_review(mw, "mult.einmaleins", day="2026-11-01")
    _due_review(mw, "div.ohne_rest", day="2026-11-08")
    mw.db.x("UPDATE review_items SET stage=2 WHERE subtopic_id='div.ohne_rest'")
    items = [("multiplikation", "mult.einmaleins"), ("division", "div.ohne_rest")]
    usable = {"multiplikation": ["mult.einmaleins"], "division": ["div.ohne_rest"]}
    out = review.pick(mw, date(2026, 11, 9), items, usable, 1)
    assert [v["subtopic_id"] for v in out.values()] == ["div.ohne_rest"]


def test_retire_keeps_reviews_that_already_worked(mw, clock):
    from mathewelt import review
    _due_review(mw, "mult.einmaleins", created="2026-10-01T17:00:00+02:00")   # nie geklappt -> zurück
    _due_review(mw, "div.ohne_rest", created="2026-10-01T17:00:00+02:00")     # schon geklappt -> bleibt
    _due_review(mw, "mult.einmaleins", created="2026-09-01T17:00:00+02:00")   # sehr alt -> zurück
    mw.db.x("UPDATE review_items SET stage=1 WHERE subtopic_id='div.ohne_rest'")
    mw.db.x("UPDATE review_items SET stage=2 WHERE created_at LIKE '2026-09%'")
    assert review.retire_old(mw, date(2026, 11, 9)) == 2
    st = {r["subtopic_id"] + r["created_at"][:7]: r["status"] for r in mw.db.q("SELECT * FROM review_items")}
    assert st == {"mult.einmaleins2026-10": "dropped", "div.ohne_rest2026-10": "open", "mult.einmaleins2026-09": "dropped"}


def test_friday_notice_opened_but_not_answered(mw, clock, ha):
    clock.set(datetime(2026, 11, 13, 17, 0, tzinfo=TZ))  # Freitag: nur geöffnet, nichts beantwortet
    mw.start_today("mia")
    clock.set(datetime(2026, 11, 13, 19, 5, tzinfo=TZ))
    info = mw.friday_open_notice()
    assert info["angefangen"] is False and info["bis"] == "heute Abend"


def test_friday_notice_started_says_sunday(mw, clock, ha):
    clock.set(datetime(2026, 11, 13, 17, 0, tzinfo=TZ))
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 1)
    clock.set(datetime(2026, 11, 13, 19, 5, tzinfo=TZ))
    info = mw.friday_open_notice()
    assert info["angefangen"] is True and info["bis"] == "Sonntagabend"
