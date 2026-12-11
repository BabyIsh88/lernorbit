"""Lernorbit 0.1.4: Physik-Paket, Rechenaufgaben mit Zahlen und Einheiten."""

import re

from mathewelt import katalog, lernwelt

from test_katalog import correct_answer

BILDER = katalog.PACK_DIR.parent.parent.parent / "frontend" / "bilder"


def phy_ready(mw, topics, count=5):
    for t in topics:
        katalog.set_topic(mw, "physik", t, True, "Papa")
    lernwelt.update_subject(mw, "physik", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"physik": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def test_physik_paket_ist_gueltig():
    pack = katalog.load_pack(katalog.PACK_DIR / "physik.json")
    assert katalog.validate_pack(pack) == []
    assert len(pack["tasks"]) >= 270
    ids = {t["id"] for t in pack["topics"]}
    assert {"bewegung", "licht", "erde_mond", "sonnensystem", "stromkreis", "waerme", "magnetismus"} <= ids
    for topic in ids:
        assert sum(t["topic"] == topic for t in pack["tasks"]) >= 18, topic
    rechnen = [t for t in pack["tasks"] if t["format"] == "short" and t.get("strict")]
    assert len(rechnen) >= 40


def test_bilder_passen_und_verraten_nichts():
    pack = katalog.load_pack(katalog.PACK_DIR / "physik.json")
    for t in pack["tasks"]:
        if not t.get("image"):
            continue
        svg = (BILDER / f"{t['image']}.svg").read_text()
        assert "<title" not in svg
        if t["format"] == "image":
            found = set(re.findall(r'data-region="([a-z_0-9]+)"', svg))
            assert set(t["regions"]) == found, t["id"]
    # Schaltzeichen-Bild hat keine Beschriftung außer den Messgeräte-Buchstaben
    zeichen = (BILDER / "phy_schaltzeichen.svg").read_text()
    assert "Lampe" not in zeichen and "Batterie" not in zeichen


def test_zahlen_werden_genau_geprueft():
    tm = katalog.text_matches
    assert tm("2,7 g/cm³", ["2,7 g/cm³"]) == (True, False)
    assert tm("2.7", ["2,7 g/cm³"])[0]                          # Punkt statt Komma, ohne Einheit
    assert tm("2,7 g/cm3", ["2,7 g/cm³"])[0]                    # ³ als 3 getippt
    assert tm("2,70", ["2,7 g/cm³"])[0]
    assert not tm("2,8 g/cm³", ["2,7 g/cm³"])[0]                # keine Tippfehler-Toleranz bei Zahlen
    assert not tm("27 g/cm³", ["2,7 g/cm³"])[0]
    assert not tm("2,7 kg", ["2,7 g/cm³"])[0]                   # falsche Einheit
    assert not tm("13 m/s", ["12 m/s"])[0]
    assert tm("Zellkernn", ["Zellkern"]) == (True, True)        # Wörter weiter tolerant


def test_rechenaufgaben_in_der_serie(mw):
    phy_ready(mw, ("bewegung",), count=10)
    s = katalog.start(mw, "physik", "Nele")
    calc = [t for t in s["tasks"] if t["format"] == "short"]
    assert calc
    t = calc[0]
    r = katalog.answer(mw, t["id"], "99999")
    assert r["result"]["correct"] is False and r["task"]["hint"]
    r = katalog.answer(mw, t["id"], correct_answer(mw, t).split()[0])     # nur die Zahl
    assert r["result"]["correct"] and r["task"]["final_correct"] == 1
    for x in s["tasks"]:
        if x["id"] != t["id"]:
            katalog.answer(mw, x["id"], correct_answer(mw, x))
    assert mw.db.one("SELECT status FROM lw_sessions WHERE subject_id='physik'")["status"] == "completed"
    assert mw.db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id='physik'")["c"] == 1


def test_alle_themen_starten_aus(mw):
    katalog.sync(mw)
    assert mw.db.one("SELECT COUNT(*) c FROM subject_topics WHERE subject_id='physik' AND enabled=1")["c"] == 0
    assert not lernwelt.has_tasks(mw, "physik")
