"""0.1.44: neue Fächer (Gymnasium Thüringen), Anzeige nach Klassenstufe, Klassenbuch-Zuordnung."""
import json

import pytest

from mathewelt import katalog, klassenbuch, lernwelt
from mathewelt.subjects import GRADES, SUBJECTS, in_grade, topic_in_grade

NEW = ("englisch", "spanisch", "geschichte", "ethik", "musik", "mbi",
       "franzoesisch", "latein", "russisch", "italienisch", "sozialkunde", "wirtschaft_recht", "informatik", "mnt")


@pytest.mark.parametrize("sid", NEW)
def test_paket_gueltig_mit_48_je_thema(sid):
    pack = katalog.load_pack(katalog.PACK_DIR / f"{sid}.json")
    assert pack["subject"] == sid
    for t in pack["topics"]:
        assert sum(x["topic"] == t["id"] for x in pack["tasks"]) >= 48, t["id"]
    assert "Nele" not in json.dumps(pack, ensure_ascii=False)


@pytest.mark.parametrize("sid", NEW)
def test_klassenbuch_kennt_fach_und_themen(sid):
    assert sid in GRADES and sid in klassenbuch.KEYWORDS
    pack = katalog.load_pack(katalog.PACK_DIR / f"{sid}.json")
    assert set(klassenbuch.KEYWORDS[sid]) <= {t["id"] for t in pack["topics"]}


def test_fachnamen_aus_edupage():
    assert klassenbuch.map_subject("Englisch") == "englisch"
    assert klassenbuch.map_subject("Spanisch") == "spanisch"
    assert klassenbuch.map_subject("Geschichte") == "geschichte"
    assert klassenbuch.map_subject("Ethik") == "ethik"
    assert klassenbuch.map_subject("Musik") == "musik"
    assert klassenbuch.map_subject("Medienbildung und Informatik") == "mbi"
    assert klassenbuch.map_subject("Mathematik") == "mathe"
    assert klassenbuch.map_subject("Informatik") == "informatik"
    assert klassenbuch.map_subject("Französisch") == "franzoesisch"
    assert klassenbuch.map_subject("Latein") == "latein"
    assert klassenbuch.map_subject("Russisch") == "russisch"
    assert klassenbuch.map_subject("Italienisch") == "italienisch"
    assert klassenbuch.map_subject("Sozialkunde") == "sozialkunde"
    assert klassenbuch.map_subject("Wirtschaft und Recht") == "wirtschaft_recht"
    assert klassenbuch.map_subject("Mensch-Natur-Technik") == "mnt"


def test_klassenstufen():
    assert in_grade("musik", 10) and not in_grade("musik", 11)
    assert not in_grade("chemie", 6) and in_grade("chemie", 7)
    assert in_grade("chemie", None)                       # ohne Klasse: alles
    assert topic_in_grade("7/8", 7) and not topic_in_grade("9/10", 8) and topic_in_grade("5/6", 8)


def test_neue_faecher_starten_aus(mw):
    assert all(not s["enabled"] for s in mw.subjects() if s["id"] in NEW)


def test_faecher_nach_klasse_ausgeblendet(mw):
    mw.update_settings({"child_grade": 11}, "papa")
    ids = {i["subject"] for i in lernwelt.today_plan(mw)["items"]}
    assert "musik" not in ids and "mbi" not in ids and "englisch" in ids
    assert "Musik" in lernwelt.parent_view(mw)["hidden_by_grade"]
    assert "sozialkunde" in ids and "mnt" not in ids


def test_klasse_7_zeigt_keine_oberstufenfaecher(mw):
    mw.update_settings({"child_grade": 7}, "papa")
    ids = {i["subject"] for i in lernwelt.today_plan(mw)["items"]}
    assert {"englisch", "spanisch", "latein", "musik", "mbi"} <= ids
    assert not ids & {"sozialkunde", "wirtschaft_recht", "informatik", "mnt"}
