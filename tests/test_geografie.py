"""Lernorbit 0.1.3: Geografie-Paket, Karten und Bilder zu Aufgaben."""

import json
import re

from mathewelt import katalog, lernwelt

from test_katalog import correct_answer, wrong_answer

BILDER = katalog.PACK_DIR.parent.parent.parent / "frontend" / "bilder"


def geo_ready(mw, topics, count=5):
    for t in topics:
        katalog.set_topic(mw, "geografie", t, True, "Papa")
    lernwelt.update_subject(mw, "geografie", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"geografie": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def test_geografie_paket_ist_gueltig():
    pack = katalog.load_pack(katalog.PACK_DIR / "geografie.json")
    assert katalog.validate_pack(pack) == []
    assert len(pack["tasks"]) >= 150
    ids = {t["id"] for t in pack["topics"]}
    assert {"gradnetz", "erdaufbau", "klimadiagramme", "vegetation", "landwirtschaft", "bevoelkerung", "gesteine"} <= ids
    for topic in ids:                                     # jedes Thema reicht für eine Serie
        assert sum(t["topic"] == topic for t in pack["tasks"]) >= 8, topic
    assert sum(t["format"] == "image" and t["image"].startswith("karte_") for t in pack["tasks"]) >= 40


def test_karten_und_bilder_passen_zu_den_aufgaben():
    pack = katalog.load_pack(katalog.PACK_DIR / "geografie.json")
    for t in pack["tasks"]:
        if not t.get("image"):
            continue
        svg = (BILDER / f"{t['image']}.svg").read_text()
        assert svg.startswith("<svg") and "viewBox" in svg
        if t["format"] == "image":
            # die richtige Stelle ist antippbar, und alle Bereiche im Paket gibt es in der Karte
            assert f'data-region="{t["answer"]}"' in svg, t["id"]
            found = set(re.findall(r'data-region="([a-z_]+)"', svg))
            assert set(t["regions"]) == found, t["id"]


def test_karten_verraten_keine_namen():
    for svg in BILDER.glob("karte_*.svg"):
        text = svg.read_text()
        assert "<title" not in text, svg.name
        assert len(text) < 300_000, svg.name
    # Staatennamen stehen nur im Paket, nicht in der Karte
    assert "Deutschland" not in (BILDER / "karte_europa.svg").read_text()


def test_klimadiagramme_passen_zu_den_fragen():
    # die Fragen nennen Werte, die im Diagrammkopf stehen
    erfurt = (BILDER / "klima_erfurt.svg").read_text()
    assert "Jahresmittel 8,6 °C" in erfurt and "Jahresniederschlag 544 mm" in erfurt
    assert "Jahresniederschlag 24 mm" in (BILDER / "klima_kairo.svg").read_text()


def test_alle_themen_starten_aus(mw):
    katalog.sync(mw)
    assert mw.db.one("SELECT COUNT(*) c FROM subject_topics WHERE subject_id='geografie' AND enabled=1")["c"] == 0
    assert not lernwelt.has_tasks(mw, "geografie")
    katalog.set_topic(mw, "geografie", "gradnetz", True, "Papa")
    assert lernwelt.has_tasks(mw, "geografie")


def test_karte_zeigt_richtige_stelle_erst_nach_der_aufloesung(mw):
    geo_ready(mw, ("regionen",), count=3)
    s = katalog.start(mw, "geografie", "Nele")
    t = s["tasks"][0]
    assert t["format"] == "image" and t["payload"]["image"].startswith("karte_")
    assert "solution_region" not in t and "answer" not in t["payload"]
    r = katalog.answer(mw, t["id"], wrong_answer(mw, t))
    assert not r["task"]["done"] and "solution_region" not in r["task"]
    r = katalog.answer(mw, t["id"], "gibtsauchnicht")
    assert r["task"]["done"] and r["task"]["solution_region"] == correct_answer(mw, t)
    assert r["task"]["solution"]                         # Name des Landes


def test_bild_zu_auswahlaufgabe(mw):
    geo_ready(mw, ("klimadiagramme",), count=11)
    s = katalog.start(mw, "geografie", "Nele")
    with_img = [t for t in s["tasks"] if t["format"] == "mc" and t["payload"].get("image")]
    assert with_img and all(t["payload"]["image"].startswith("klima_") for t in with_img)
    for t in s["tasks"]:
        katalog.answer(mw, t["id"], correct_answer(mw, t))
    assert mw.db.one("SELECT status FROM lw_sessions WHERE subject_id='geografie'")["status"] == "completed"
    assert mw.db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id='geografie'")["c"] == 1


def test_katalog_zeigt_eltern_die_stelle(mw):
    cat = katalog.catalog(mw, "geografie")
    tasks = [x for t in cat["topics"] for x in t["tasks"]]
    imgs = [x for x in tasks if x["format"] == "image"]
    assert imgs and all(x["region"] and x["image"] for x in imgs)
    assert all(x["region"] is None for x in tasks if x["format"] != "image")
    de = next(x for x in imgs if x["q"] == "Tippe auf Deutschland.")
    assert de["region"] == "de" and de["solution"] == "Deutschland"
    json.dumps(cat)
