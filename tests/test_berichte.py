"""Lernorbit 0.1.7: Wochenbericht je Fach, HA-Sensoren für alle Fächer, Ereignis „alles geschafft“."""

from datetime import date

from conftest import solve
from mathewelt import berichte, katalog, lernwelt

from test_katalog import correct_answer, wrong_answer

P = berichte.HA_PREFIX


def bio_ready(mw, count=5):
    katalog.set_topic(mw, "biologie", "bakterien_viren", True, "Papa")
    lernwelt.update_subject(mw, "biologie", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"biologie": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def bio_series(mw, wrong=0):
    """Eine Biologie-Serie; die ersten ``wrong`` Aufgaben werden zweimal falsch beantwortet."""
    s = katalog.start(mw, "biologie", "Mia")
    for i, t in enumerate(s["tasks"]):
        if i < wrong:
            for _ in range(2):
                katalog.answer(mw, t["id"], wrong_answer(mw, t))
        else:
            katalog.answer(mw, t["id"], correct_answer(mw, t))
    return s


def test_sensoren_fuer_alle_faecher(mw, ha):
    mw.publish()
    for fach in ("mathe", "deutsch", "geografie", "chemie", "physik", "biologie"):
        state, attrs = ha.set[f"sensor.{P}_{fach}"]
        assert state == "0" or state == 0
        assert attrs["fach"] == fach and "heute" in attrs and attrs["ziel"] == 5
    assert ha.set[f"sensor.{P}_biologie"][1]["eingeschaltet"] is False
    state, heute = ha.set[f"sensor.{P}_heute"]
    assert heute["geplant"] == 1 and heute["offen"] == ["Mathematik"] and not heute["alles_geschafft"]
    # die alten Mathe-Sensoren bleiben
    assert "sensor.mathewelt_heute" in ha.set and "sensor.mathewelt_sterne" in ha.set


def test_stern_im_fach_landet_im_sensor(mw, ha):
    bio_ready(mw)
    bio_series(mw)
    state, attrs = ha.set[f"sensor.{P}_biologie"]
    assert int(state) == 1 and attrs["heute"] == "geschafft" and attrs["fortschritt"] == 1
    heute = ha.set[f"sensor.{P}_heute"][1]
    assert heute["geplant"] == 2 and heute["offen"] == ["Mathematik"] and heute["sterne"]["biologie"] == 1
    assert not any(e[0].endswith("alles_geschafft") for e in ha.events)


def test_alles_geschafft_einmal_am_tag(mw, ha):
    bio_ready(mw)
    bio_series(mw)
    v = mw.start_today("mia")
    solve(mw, v["id"])
    mw.publish()
    mw.publish()
    ev = [e for e in ha.events if e[0].endswith("alles_geschafft")]
    assert len(ev) == 1 and ev[0][1]["tag"] == "2026-11-09"
    assert ha.set[f"sensor.{P}_heute"][1]["text"] == "Alles geschafft"


def test_wochenbericht_je_fach(mw):
    bio_ready(mw, count=5)
    bio_series(mw)
    mon = date(2026, 11, 9)
    f = berichte.week_subjects(mw, mon, date(2026, 11, 15))
    names = [w["subject"] for w in f["subjects"]]
    assert names[0] == "mathe" and "biologie" in names and "chemie" not in names  # nur eingeschaltete Fächer
    bio = next(w for w in f["subjects"] if w["subject"] == "biologie")
    assert bio["tasks"] == 5 and bio["rate"] == 100 and bio["stars"] == 1 and bio["completed"] == 1
    assert bio["topics"][0]["n"] == 5 and bio["wrong"] == []
    assert "Biologie: 1 Serien, 5 Aufgaben, 100 %" in bio["text"]
    math = f["subjects"][0]
    assert math["tasks"] == 0 and "nicht geübt" in math["text"]
    assert f["total"]["subjects"] == 1 and f["total"]["stars"] == 1


def test_bericht_enthaelt_faecher_und_ereignis(mw, ha):
    bio_ready(mw)
    bio_series(mw)
    r = mw.build_weekly_report("2026-W46")
    assert r["faecher"]["total"]["tasks"] == 5
    ev = [e for e in ha.events if e[0].endswith("wochenbericht")][-1][1]
    assert "Biologie" in ev["faecher"] and ev["gesamt"].startswith("1 Fächer geübt")
    # alte Berichte ohne Fächerteil bekommen ihn beim Lesen
    import json
    data = json.loads(mw.db.one("SELECT data FROM weekly_reports WHERE week='2026-W46'")["data"])
    data.pop("faecher")
    mw.db.x("UPDATE weekly_reports SET data=? WHERE week='2026-W46'", (json.dumps(data),))
    assert mw.weekly_report("2026-W46")["faecher"]["total"]["tasks"] == 5


def test_falsche_aufgaben_im_bericht(mw):
    bio_ready(mw)
    bio_series(mw, wrong=1)
    bio = next(w for w in berichte.week_subjects(mw, date(2026, 11, 9), date(2026, 11, 15))["subjects"]
               if w["subject"] == "biologie")
    assert bio["first_correct"] == 4 and bio["rate"] == 80
    assert len(bio["wrong"]) == 1 and bio["wrong"][0]["q"] and bio["wrong"][0]["topic"] == "Bakterien und Viren"
