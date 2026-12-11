"""Lernorbit 0.1.18: Wochenvorschlag aus dem Klassenbuch (Mathe zum Genehmigen, Lernplan nach Stundenplan)."""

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


# ---- 0.1.19: Festigen – Unterrichtsstoff mit vielen Fehlern öfter, bis er sitzt

def math_results(mw, sid, day, right, wrong, seq=1):
    tid = mw.db.one("SELECT topic_id FROM subtopics WHERE id=?", (sid,))["topic_id"]
    cur = mw.db.x("INSERT INTO sessions(day,kind,seq,status,config,created_at) VALUES(?,'extra',?,'completed','{}','x')",
                  (day, seq))
    for i in range(right + wrong):
        mw.db.x("INSERT INTO tasks(session_id,pos,topic_id,subtopic_id,generator,level,data,signature,status,first_correct) "
                "VALUES(?,?,?,?,'g',1,'{}',?,'done',?)", (cur.lastrowid, i, tid, sid, f"s{seq}-{i}", int(i < right)))


def test_festigen_gewicht():
    assert klassenbuch.festigen_weight(4, 0) is None          # zu wenig Aufgaben
    assert klassenbuch.festigen_weight(10, 4) == 2.5
    assert klassenbuch.festigen_weight(10, 6) == 2.0
    assert klassenbuch.festigen_weight(10, 7) == 1.5
    assert klassenbuch.festigen_weight(10, 8) is None         # sitzt


def test_festigen_im_vorschlag_und_wieder_weniger(mw, friday, clock):
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    lesson(mw, "2026-10-20", "Mathematik", "Brüche addieren")             # vor 4 Wochen dran
    b = target_of(mw, "Brüche addieren")
    math_results(mw, b, "2026-11-10", right=3, wrong=7)                  # 30 % richtig
    prop = klassenbuch.maybe_propose(mw)
    it = next(i for i in prop["items"] if i["target"] == b)
    assert it["kind"] == "festigen" and it["weight"] == 2.5 and it["rate"] == 30
    old = sub_cfg(mw, b).get("weight", 1)
    klassenbuch.accept_math(mw, None, "Papa")
    assert sub_cfg(mw, b)["weight"] == 2.5
    # eine Woche später sitzt es: Gewicht wieder wie vorher
    clock.set(datetime(2026, 11, 27, 16, 0, tzinfo=TZ))
    lesson(mw, "2026-11-25", "Mathematik", "Terme ausklammern")
    math_results(mw, b, "2026-11-24", right=30, wrong=0, seq=2)
    prop = klassenbuch.maybe_propose(mw)
    assert all(i["kind"] != "festigen" for i in prop["items"])
    klassenbuch.accept_math(mw, None, "Papa")
    assert sub_cfg(mw, b)["weight"] == old


def test_katalog_schwaches_thema_oefter(mw, clock):
    from mathewelt import katalog
    from test_katalog import correct_answer, wrong_answer
    clock.set(datetime(2026, 11, 20, 15, 0, tzinfo=TZ))
    ready(mw, "biologie", ["kennzeichen", "mikroskop"], days=[{"count": 10, "required": True}] * 5)
    lesson(mw, "2026-11-19", "Biologie", "Kennzeichen des Lebens")
    lesson(mw, "2026-11-19", "Biologie", "Das Mikroskop", "2")
    w0 = klassenbuch.class_weights(mw, "biologie")
    assert abs(w0["kennzeichen"] - w0["mikroskop"]) < 1e-9
    s = katalog.start(mw, "biologie", "Mia")
    for t in s["tasks"]:
        topic = mw.db.one("SELECT b.topic_id FROM lw_tasks x JOIN task_bank b ON b.id=x.bank_id WHERE x.id=?", (t["id"],))["topic_id"]
        if topic == "mikroskop":
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
        else:
            katalog.answer(mw, t["id"], correct_answer(mw, t))
    w = klassenbuch.class_weights(mw, "biologie")
    assert w["mikroskop"] > w["kennzeichen"] * 2


# ---- 0.1.23: Mathe-Vorschlag auch unter der Woche bei neuem Stoff

@pytest.fixture
def tuesday(clock):
    clock.set(datetime(2026, 11, 24, 16, 0, tzinfo=TZ))   # Dienstag


def test_unter_der_woche_aus_kein_automatischer_vorschlag(mw, tuesday):
    lesson(mw, "2026-11-24", "Mathematik", "Terme ausklammern")
    assert klassenbuch.maybe_propose(mw) is None


def test_unter_der_woche_neuer_stoff_gibt_vorschlag_fuer_laufende_woche(mw, tuesday, ha):
    mw.update_settings({"klassenbuch_mathe_taeglich": True}, "Papa")
    lesson(mw, "2026-11-24", "Mathematik", "Terme ausklammern")
    tg = target_of(mw, "Terme ausklammern")
    before = sub_cfg(mw, tg).get("status")
    prop = klassenbuch.maybe_propose(mw, midweek=klassenbuch.daily_on(mw))
    assert prop["week"] == "2026-11-23" and prop["midweek"] and prop["status"] == "offen"
    assert next(i for i in prop["items"] if i["target"] == tg)["neu"] is True
    ev = [e for e in ha.events if e[0] == "mathewelt_klassenbuch_vorschlag"]
    assert ev and ev[-1][1]["unter_der_woche"] is True
    assert sub_cfg(mw, tg).get("status") == before                       # nichts ohne Genehmigung
    assert klassenbuch.maybe_propose(mw, midweek=True) is None            # derselbe Stoff nicht noch einmal
    klassenbuch.accept_math(mw, None, "Papa")
    assert sub_cfg(mw, tg)["status"] == "active" and sub_cfg(mw, tg)["weight"] == mw.LEHRSTOFF_FOCUS_WEIGHT
    assert klassenbuch.maybe_propose(mw, midweek=True) is None            # übernommen: nichts Neues


def test_unter_der_woche_nur_neuer_stoff_nach_ablehnen(mw, tuesday):
    lesson(mw, "2026-11-23", "Mathematik", "Terme ausklammern")
    assert klassenbuch.maybe_propose(mw, midweek=True)
    klassenbuch.reject_math(mw, "Papa")
    assert klassenbuch.maybe_propose(mw, midweek=True) is None            # abgelehnt bleibt abgelehnt
    lesson(mw, "2026-11-24", "Mathematik", "Brüche addieren")
    prop = klassenbuch.maybe_propose(mw, midweek=True)                    # neuer Stoff: neuer Vorschlag
    neu = [i["target"] for i in prop["items"] if i.get("neu")]
    assert neu == [target_of(mw, "Brüche addieren")]


def test_abruf_von_hand_schlaegt_auch_ohne_einstellung_vor(mw, tuesday, monkeypatch):
    monkeypatch.setattr(klassenbuch, "configured", lambda: True)
    monkeypatch.setattr(klassenbuch, "FETCHER", lambda opts, days: [
        {"day": "2026-11-24", "period": "2", "subject": "Mathematik", "curriculum": "Terme ausklammern"}])
    mw.db.set_meta("klassenbuch", {"last_ok": "2026-11-23T16:00:00"})
    klassenbuch.fetch(mw)                                                 # Automatik, Einstellung aus
    assert klassenbuch.math_proposal(mw) is None
    ov = klassenbuch.fetch(mw, "Papa")                                    # von Hand
    assert ov["math_proposal"]["midweek"] and ov["math_daily"] is False


def test_freitag_unveraendert_naechste_woche(mw, friday):
    mw.update_settings({"klassenbuch_mathe_taeglich": True}, "Papa")
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    prop = klassenbuch.maybe_propose(mw, midweek=True)
    assert prop["week"] == "2026-11-23" and not prop.get("midweek")
