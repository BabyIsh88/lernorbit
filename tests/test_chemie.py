"""Lernorbit 0.1.5: Chemie-Paket mit Laborbildern, Periodensystem, pH-Skala und Formeln."""

import re

from mathewelt import katalog, lernwelt

from test_katalog import correct_answer

BILDER = katalog.PACK_DIR.parent.parent.parent / "frontend" / "bilder"


def chem_ready(mw, topics, count=5):
    for t in topics:
        katalog.set_topic(mw, "chemie", t, True, "Papa")
    lernwelt.update_subject(mw, "chemie", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"chemie": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def test_chemie_paket_ist_gueltig():
    pack = katalog.load_pack(katalog.PACK_DIR / "chemie.json")
    assert katalog.validate_pack(pack) == []
    assert len(pack["tasks"]) >= 200
    ids = {t["id"] for t in pack["topics"]}
    assert {"labor", "reaktion", "atombau", "pse", "stoffmenge", "sauerstoff", "wasserstoff", "wasser", "metalle",
            "metallgewinnung", "saeuren", "basen", "neutralisation", "salze", "systematik"} <= ids
    for topic in ids:
        assert sum(t["topic"] == topic for t in pack["tasks"]) >= 10, topic
    # Vorwissen aus MNT ist als Wiederholung gekennzeichnet
    mnt = [t for t in pack["topics"] if t.get("note", "").startswith("Wiederholung aus Mensch-Natur-Technik")]
    assert {t["id"] for t in mnt} == {"stoffe", "teilchenmodell", "trennverfahren"}


def test_bilder_passen_und_verraten_nichts():
    pack = katalog.load_pack(katalog.PACK_DIR / "chemie.json")
    for t in pack["tasks"]:
        if not t.get("image"):
            continue
        svg = (BILDER / f"{t['image']}.svg").read_text()
        assert "<title" not in svg
        if t["format"] == "image":
            found = set(re.findall(r'data-region="([a-z_0-9]+)"', svg))
            assert set(t["regions"]) == found, t["id"]
    geraete = (BILDER / "chem_geraete.svg").read_text()
    assert "Becherglas" not in geraete and "Erlenmeyer" not in geraete
    assert "Filtrieren" not in (BILDER / "chem_trennen.svg").read_text()
    assert "Natrium" not in (BILDER / "chem_schalen.svg").read_text()


def test_formeln_mit_normalen_ziffern():
    pack = katalog.load_pack(katalog.PACK_DIR / "chemie.json")
    wasser = next(t for t in pack["tasks"] if t["q"] == "Wie lautet die Formel von Wasser?")
    tm = katalog.text_matches
    assert tm("H2O", wasser["answers"])[0] and tm("H₂O", wasser["answers"])[0]
    assert not tm("HO2", wasser["answers"])[0] and not tm("H2O2", wasser["answers"])[0]
    kalk = next(t for t in pack["tasks"] if t["q"].startswith("Wie lautet die Formel von Calciumhydroxid"))
    assert tm("Ca(OH)2", kalk["answers"])[0] and not tm("CaOH", kalk["answers"])[0]


def test_stoffmenge_rechnet_genau():
    pack = katalog.load_pack(katalog.PACK_DIR / "chemie.json")
    t = next(t for t in pack["tasks"] if t["q"].startswith("Welche Masse haben 0,5 mol Kochsalz"))
    tm = katalog.text_matches
    assert tm("29,25 g", t["answers"])[0] and tm("29.25", t["answers"])[0]
    assert not tm("29,2 g", t["answers"])[0] and not tm("29,25 mol", t["answers"])[0]


def test_serie_mit_bildern(mw):
    chem_ready(mw, ("pse", "labor"), count=10)
    s = katalog.start(mw, "chemie", "Nele")
    assert any(t["format"] == "image" for t in s["tasks"])
    for t in s["tasks"]:
        r = katalog.answer(mw, t["id"], correct_answer(mw, t))
        assert r["result"]["correct"], t["id"]
    assert mw.db.one("SELECT status FROM lw_sessions WHERE subject_id='chemie'")["status"] == "completed"
    assert mw.db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id='chemie'")["c"] == 1


def test_alle_themen_starten_aus(mw):
    katalog.sync(mw)
    assert mw.db.one("SELECT COUNT(*) c FROM subject_topics WHERE subject_id='chemie' AND enabled=1")["c"] == 0
    assert not lernwelt.has_tasks(mw, "chemie")
    katalog.set_topic(mw, "chemie", "saeuren", True, "Papa")
    assert lernwelt.has_tasks(mw, "chemie")
