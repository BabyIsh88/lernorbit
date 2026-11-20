"""0.1.20: Präfix für Sensoren und Ereignisse in Home Assistant, Anrede der Eltern."""

import pytest

from mathewelt import berichte
from mathewelt.service import MathError


def test_ohne_praefix_bleibt_alles_wie_bisher(mw, ha):
    assert mw.ha_prefix == ""
    mw.publish()
    assert "sensor.mathewelt_heute" in ha.set and "sensor.lernwelt_heute" in ha.set
    mw._event("test", {})
    assert ha.events[-1][0] == "mathewelt_test"


def test_praefix_fuer_sensoren_und_ereignisse(mw, ha):
    s = mw.update_settings({"ha_praefix": " Mia_ "}, "Papa")
    assert s["ha_praefix"] == "mia" and mw.ha_prefix == "mia_"
    ha.set.clear()
    mw.publish()
    for ent in ("sensor.mia_mathewelt_heute", "sensor.mia_mathewelt_sterne", "sensor.mia_mathewelt_woche",
                "sensor.mia_lernwelt_heute", "sensor.mia_lernwelt_deutsch"):
        assert ent in ha.set
    assert not any(e.startswith(("sensor.mathewelt_", "sensor.lernwelt_")) for e in ha.set)
    mw._event("abzeichen", {})
    assert ha.events[-1][0] == "mia_mathewelt_abzeichen"


@pytest.mark.parametrize("bad", ["1mia", "mia-max", "mia max", "ä", "a" * 21])
def test_praefix_wird_geprueft(mw, bad):
    with pytest.raises(MathError):
        mw.update_settings({"ha_praefix": bad}, "Papa")


def test_praefix_leer_schaltet_zurueck(mw):
    mw.update_settings({"ha_praefix": "mia"}, "Papa")
    mw.update_settings({"ha_praefix": ""}, "Papa")
    assert mw.ha_prefix == ""


def test_anrede_der_eltern(mw):
    assert mw.eltern() == "deine Eltern" and mw.eltern("dat") == "deinen Eltern"
    assert berichte.status_text(mw, "pruefung") == "wartet auf deine Eltern"
    s = mw.update_settings({"eltern_wort": "  Mama   oder Papa "}, "Papa")
    assert s["eltern_wort"] == "Mama oder Papa"
    assert mw.eltern("dat") == "Mama oder Papa"
    assert berichte.status_text(mw, "pruefung") == "wartet auf Mama oder Papa"
    mw.update_settings({"eltern_wort": ""}, "Papa")
    assert mw.eltern("gen") == "deiner Eltern"
