"""0.1.34: Festigen nimmt den Unterrichtsstoff des ganzen Schuljahrs mit, je nachdem, wie sicher er sitzt."""
from datetime import datetime

from mathewelt import klassenbuch, katalog
from mathewelt.clock import TZ
from test_abzeichen_faecher import ready
from test_katalog import correct_answer, wrong_answer
from test_klassenbuch_vorschlag import friday, lesson, math_results, sub_cfg  # noqa: F401

OLD = [("Prozentrechnung", "proz.kopf"), ("Brüche kürzen", "frac.kuerzen"), ("Brüche erweitern", "frac.erweitern"),
       ("Einfache Gleichungen", "gl.einfach"), ("Winkelarten erkennen", "winkel.arten"), ("Brüche addieren", "frac.addieren"),
       ("Terme ausmultiplizieren", "term.ausmultiplizieren")]


def _items(mw):
    return {i["target"]: i for i in klassenbuch.build_math_proposal(mw)["items"]}


def test_old_school_year_material_is_festigen_when_weak(mw, friday):  # noqa: F811
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    lesson(mw, "2026-09-08", "Mathematik", "Prozentrechnung")            # vor gut 10 Wochen
    klassenbuch._activate_math(mw, ["proz.kopf"], "Papa")
    math_results(mw, "proz.kopf", "2026-09-15", right=3, wrong=7)        # 30 %, lange nicht geübt
    it = _items(mw)["proz.kopf"]
    assert it["kind"] == "festigen" and it["weight"] == 2.5 and it["rate"] == 30


def test_old_material_that_sits_is_not_festigen(mw, friday):  # noqa: F811
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    lesson(mw, "2026-09-08", "Mathematik", "Prozentrechnung")
    klassenbuch._activate_math(mw, ["proz.kopf"], "Papa")
    math_results(mw, "proz.kopf", "2026-09-15", right=0, wrong=10)       # damals schwach ...
    math_results(mw, "proz.kopf", "2026-11-10", right=15, wrong=0, seq=2)  # ... inzwischen sicher
    assert "proz.kopf" not in _items(mw)                                 # zählen die letzten 15


def test_old_switched_off_material_stays_off(mw, friday):  # noqa: F811
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    lesson(mw, "2026-09-08", "Mathematik", "Prozentrechnung")
    math_results(mw, "proz.kopf", "2026-09-15", right=2, wrong=8)
    assert sub_cfg(mw, "proz.kopf").get("status") != "active"
    assert "proz.kopf" not in _items(mw)                                 # nichts Abgeschaltetes wieder einschalten


def test_festigen_capped_weakest_first(mw, friday):  # noqa: F811
    lesson(mw, "2026-11-18", "Mathematik", "Terme ausklammern")
    for n, (text, sid) in enumerate(OLD):
        lesson(mw, f"2026-09-{10 + n}", "Mathematik", text)
        klassenbuch._activate_math(mw, [sid], "Papa")
        math_results(mw, sid, "2026-09-20", right=n, wrong=10 - n, seq=n + 1)   # 0 %, 10 %, ... 60 %
    fest = [i for i in klassenbuch.build_math_proposal(mw)["items"] if i["kind"] == "festigen"]
    assert len(fest) == klassenbuch.FESTIGEN_MAX
    assert [i["rate"] for i in fest] == sorted(i["rate"] for i in fest)
    assert "term.ausmultiplizieren" not in {i["target"] for i in fest}  # 60 % = am sichersten, fällt raus


def test_catalog_old_weak_topic_gets_more(mw, clock):
    clock.set(datetime(2026, 9, 15, 15, 0, tzinfo=TZ))
    ready(mw, "biologie", ["kennzeichen", "mikroskop"], days=[{"count": 10, "required": True}] * 5)
    lesson(mw, "2026-09-14", "Biologie", "Kennzeichen des Lebens")
    lesson(mw, "2026-09-14", "Biologie", "Das Mikroskop", "2")
    s = katalog.start(mw, "biologie", "Mia")
    for t in s["tasks"]:
        topic = mw.db.one("SELECT b.topic_id FROM lw_tasks x JOIN task_bank b ON b.id=x.bank_id WHERE x.id=?",
                          (t["id"],))["topic_id"]
        if topic == "mikroskop":
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
        else:
            katalog.answer(mw, t["id"], correct_answer(mw, t))
    clock.set(datetime(2026, 11, 20, 15, 0, tzinfo=TZ))                  # gut 9 Wochen später
    w = klassenbuch.class_weights(mw, "biologie")
    assert w["mikroskop"] > w["kennzeichen"] * 2
