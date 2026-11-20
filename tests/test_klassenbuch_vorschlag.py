"""Lernwelt 0.1.18: Wochenvorschlag aus dem Klassenbuch (Mathe zum Genehmigen, Lernplan nach Stundenplan)."""

from datetime import datetime

import pytest

from mathewelt import klassenbuch, lernwelt
from mathewelt.clock import TZ
from mathewelt.service import MathError

from test_abzeichen_faecher import ready


def lesson(mw, day, subject, text, period="1"):
    mw.db.x("INSERT INTO kb_lessons(day,period,subject,curriculum,fetched_at) VALUES(?,?,?,?,?)",
            (day, period, subject, text, "x"))


def sub_cfg(mw, sid):
    tid = mw.db.one("SELECT topic_id FROM subtopics WHERE id=?", (sid,))["topic_id"]
    return mw.latest_config()["topics"].get(tid, {}).get("subtopics", {}).get(sid, {})


def target_of(mw, text):
    return klassenbuch._target_id("mathe", klassenbuch.match(mw, "mathe", text))


@pytest.fixture
def friday(clock):
    clock.set(datetime(2026, 11, 20, 16, 0, tzinfo=TZ))   # Freitag


def test_vorschlag_schwerpunkt_und_wiederholung(mw, friday, ha):
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    lesson(mw, "2026-11-02", "Mathematik", "Brüche addieren")
    lesson(mw, "2026-09-01", "Mathematik", "Prozentrechnung")          # zu alt
    prop = klassenbuch.maybe_propose(mw)
    assert prop and prop["week"] == "2026-11-23" and prop["status"] == "offen"
    kinds = {i["target"]: i["kind"] for i in prop["items"]}
    assert kinds[target_of(mw, "Terme ausklammern")] == "schwerpunkt"
    assert kinds[target_of(mw, "Brüche addieren")] == "wiederholung"
    assert target_of(mw, "Prozentrechnung") not in kinds
    assert any(e[0] == "mathewelt_klassenbuch_vorschlag" for e in ha.events)
    assert klassenbuch.maybe_propose(mw) is None                          # nur einmal je Woche


def test_nichts_vor_dem_genehmigen_dann_uebernehmen(mw, friday):
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    tg = target_of(mw, "Terme ausklammern")
    before = sub_cfg(mw, tg).get("status")
    klassenbuch.maybe_propose(mw)
    assert sub_cfg(mw, tg).get("status") == before                        # Vorschlag ändert nichts
    ov = klassenbuch.accept_math(mw, None, "Papa")
    sc = sub_cfg(mw, tg)
    assert sc["status"] == "active" and sc["weight"] == mw.LEHRSTOFF_FOCUS_WEIGHT
    assert ov["math_proposal"]["status"] == "uebernommen"
    with pytest.raises(MathError):
        klassenbuch.accept_math(mw, None, "Papa")


def test_auswahl_und_stufe(mw, friday):
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    lesson(mw, "2026-11-17", "Mathematik", "Brüche addieren")
    prop = klassenbuch.maybe_propose(mw)
    a, b = target_of(mw, "Terme ausklammern"), target_of(mw, "Brüche addieren")
    klassenbuch.accept_math(mw, [{"target": a, "on": True, "level": "mittel"}, {"target": b, "on": False}], "Papa")
    assert sub_cfg(mw, a)["difficulty"] == "2"
    assert mw.db.get_meta("kb_math_proposal")["taken"] == [a]
    assert prop["items"]


def test_ablehnen(mw, friday):
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    klassenbuch.maybe_propose(mw)
    assert klassenbuch.reject_math(mw, "Papa")["math_proposal"]["status"] == "abgelehnt"


def test_vor_freitag_kein_automatischer_vorschlag_aber_knopf(mw, clock):
    clock.set(datetime(2026, 11, 18, 16, 0, tzinfo=TZ))                  # Mittwoch
    lesson(mw, "2026-11-17", "Mathematik", "Terme ausklammern")
    assert klassenbuch.maybe_propose(mw) is None
    assert klassenbuch.new_math_proposal(mw)["math_proposal"]["week"] == "2026-11-16"


def test_knopf_ohne_mathe_stoff(mw):
    with pytest.raises(MathError):
        klassenbuch.new_math_proposal(mw)


def test_lernplan_nach_stundenplan(mw, friday):
    ready(mw, "physik", ["masse_dichte"], days=[{"count": 4, "required": True}] + [{"count": 0, "required": False}] * 4)
    lesson(mw, "2026-11-17", "Physik", "Dichte")          # Dienstag
    lesson(mw, "2026-11-13", "Physik", "Dichte", "2")     # Freitag
    lesson(mw, "2026-11-18", "Chemie", "Laborgeräte")     # Chemie ist aus
    props = {p["subject_id"]: p for p in klassenbuch.plan_proposal(mw)}
    ph = props["physik"]
    assert ph["lesson_days"] == ["Dienstag", "Freitag"] and ph["practice_days"] == ["Montag", "Mittwoch"]
    assert [d["count"] for d in ph["proposed"]] == [4, 0, 4, 0, 0] and ph["changed"]
    assert props["chemie"]["enabled"] is False
    klassenbuch.accept_plan(mw, ["physik"], "Papa")
    assert [d["count"] for d in lernwelt.plan_for(mw, "physik", mw.clock.today())] == [4, 0, 0, 0, 0]   # gilt erst ab Montag
    nxt = datetime(2026, 11, 23).date()
    assert [d["count"] for d in lernwelt.plan_for(mw, "physik", nxt)] == [4, 0, 4, 0, 0]
    with pytest.raises(MathError):
        klassenbuch.accept_plan(mw, ["chemie"], "Papa")


def test_api(mw, friday):
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    ov = klassenbuch.overview(mw)
    assert "math_proposal" in ov and "plan_proposal" in ov
