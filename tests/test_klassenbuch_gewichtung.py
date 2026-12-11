"""Lernorbit 0.1.17: Was zuletzt im Unterricht war, kommt öfter dran (außer Mathe)."""

import random
from datetime import date, datetime

from mathewelt import katalog, klassenbuch
from mathewelt.clock import TZ

from test_abzeichen_faecher import ready


def lesson(mw, day, subject, text, period="1"):
    mw.db.x("INSERT INTO kb_lessons(day,period,subject,curriculum,fetched_at) VALUES(?,?,?,?,?)",
            (day, period, subject, text, "x"))


def test_gewicht_nach_alter():
    today = date(2026, 11, 20)
    assert klassenbuch.class_weight("2026-11-20", today) == 4.0
    assert abs(klassenbuch.class_weight("2026-10-30", today) - 2.5) < 1e-9      # 3 Wochen her
    assert klassenbuch.class_weight("2026-08-20", today) < 1.2
    assert klassenbuch.class_weight(None, today) == 1.0


def test_verteilung_nach_gewicht():
    order = [{"id": f"{t}-{i}", "topic_id": t} for t in ("neu", "alt") for i in range(20)]
    out = katalog._by_class_weight(order, {"neu": 4.0, "alt": 1.0}, 10, random.Random(1))
    n = sum(r["topic_id"] == "neu" for r in out)
    assert n == 8 and len(out) == 10
    # reicht ein Thema nicht, rücken die anderen nach
    few = [{"id": "neu-0", "topic_id": "neu"}] + [{"id": f"alt-{i}", "topic_id": "alt"} for i in range(20)]
    out = katalog._by_class_weight(few, {"neu": 4.0, "alt": 1.0}, 10, random.Random(1))
    assert len(out) == 10 and sum(r["topic_id"] == "neu" for r in out) == 1


def test_serie_bevorzugt_neuen_stoff(mw, clock):
    clock.set(datetime(2026, 11, 20, 15, 0, tzinfo=TZ))
    ready(mw, "biologie", ["kennzeichen", "mikroskop", "weichtiere"], days=[{"count": 10, "required": True}] * 5)
    lesson(mw, "2026-11-19", "Biologie", "Kennzeichen des Lebens")
    lesson(mw, "2026-09-10", "Biologie", "Das Mikroskop")
    w = klassenbuch.class_weights(mw, "biologie")
    assert w["kennzeichen"] > 3.5 and w["mikroskop"] < 1.3 and w["weichtiere"] == 1.0
    s = katalog.start(mw, "biologie", "Mia")
    topics = [mw.db.one("SELECT topic_id FROM task_bank WHERE id=?", (t["bank_id"],))["topic_id"]
              for t in mw.db.q("SELECT bank_id FROM lw_tasks WHERE session_id=?", (s["id"],))]
    assert topics.count("kennzeichen") >= 6 and len(topics) == 10


def test_ausschaltbar_und_nicht_fuer_mathe(mw):
    ready(mw, "biologie", ["kennzeichen", "mikroskop"])
    lesson(mw, mw.clock.today().isoformat(), "Biologie", "Kennzeichen des Lebens")
    assert klassenbuch.class_weights(mw, "biologie")
    assert klassenbuch.class_weights(mw, "mathe") == {}
    mw.update_settings({"klassenbuch_gewichtung": False}, "Papa")
    assert klassenbuch.class_weights(mw, "biologie") == {}


def test_ohne_klassenbuch_wie_bisher(mw):
    ready(mw, "biologie", ["kennzeichen", "mikroskop"])
    assert klassenbuch.class_weights(mw, "biologie") == {}


def test_uebersicht_zeigt_anteil(mw):
    ready(mw, "biologie", ["kennzeichen", "mikroskop"])
    lesson(mw, mw.clock.today().isoformat(), "Biologie", "Kennzeichen des Lebens")
    ov = klassenbuch.overview(mw)
    g = next(g for g in ov["topics"] if g["match"] and g["match"]["target"] == "kennzeichen")
    assert g["status"] == "frei" and g["share"] == 80 and ov["weighting"] is True
