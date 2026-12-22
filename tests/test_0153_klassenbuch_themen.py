"""0.1.53: Themen aus Klassenbuch-Lücken, bessere Zuordnung, Tests und Organisatorisches ausgeblendet."""
import json
import random
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

import pytest

from mathewelt import katalog, katgen, klassenbuch, lernwelt
from mathewelt.clock import TZ

BILDER = Path(__file__).parents[1] / "mathewelt" / "frontend" / "bilder"
NEW = {"sozialkunde": ["fallanalyse", "regeln", "entscheiden"],
       "englisch": ["pictures", "restaurant", "fitness", "correcting"],
       "biologie": ["einzeller"], "musik": ["notennamen"], "mbi": ["verzeichnisse"], "ethik": ["entscheidungen"]}
SK, EN, ES, MU = "Sozialkunde", "Englisch", "Spanisch", "Musik"
MBI, ET, CH, BI = "Medienbildung und Informatik", "Ethik", "Chemie", "Biologie"

ENTRIES = [
    (SK, "Fallanalyse", "fallanalyse"), (SK, "Funktionen von Regeln", "regeln"),
    (SK, "Die Dorfversammlung", "entscheiden"), (SK, "Das Inselspiel Wie würdest du das machen?", "entscheiden"),
    (SK, "Inselspiel Teil 2", "entscheiden"), (SK, "Klassenrat", "entscheiden"),
    (EN, "Describing pictures", "pictures"), (EN, "Beenden: Picture Description", "pictures"),
    (EN, "Dialogue At the Restaurant", "restaurant"), (EN, "At the Restaurant- dialogue", "restaurant"),
    (EN, "Working on my dialogue", "restaurant"), (EN, "Reading Fitness and Sports", "fitness"),
    (EN, "Reading Fitness& Sports", "fitness"), (EN, "Correcting mistakes", "correcting"),
    (BI, "(Vertretung) Muster: Einzeller", "einzeller"),
    (MU, "Notennamen", "notennamen"), (MU, "Notennamen Erweiterung", "notennamen"),
    (MU, "Klassensingen und Übung Notenlehre", "notenlehre"),
    (MBI, "Verzeichnisstrukturen Teil II", "verzeichnisse"), (MBI, "Übung Verzeichnisstrukturen, Kurztest", "verzeichnisse"),
    (ET, "Ebenen von Entscheidung", "entscheidungen"), (ET, "Kants innerer Gerichtshof", "gewissen"),
    (ES, "Los números", "grundlagen"), (ES, "Mis amigos y yo", "familia"),
    (CH, "Filtrieren", "trennverfahren"), (CH, "Destillation", "trennverfahren"), (CH, "Stofftrennverfahren", "trennverfahren"),
]


@pytest.fixture
def kb(mw, tmp_path, monkeypatch, clock):
    opts = tmp_path / "options.json"
    opts.write_text(json.dumps({"edupage_username": "mia", "edupage_password": "x", "edupage_subdomain": "schule"}))
    monkeypatch.setattr(klassenbuch, "OPTIONS_FILE", opts)
    clock.set(datetime(2026, 11, 12, 16, 0, tzinfo=TZ))
    mw.update_settings({"child_grade": 7}, "papa")

    def load(*rows):
        monkeypatch.setattr(klassenbuch, "FETCHER", lambda o, d: [
            {"day": "2026-11-10", "period": str(i), "subject": s, "curriculum": c} for i, (s, c) in enumerate(rows)])
        klassenbuch.fetch(mw)
        return klassenbuch.topics(mw)
    mw.kb_load = load
    return mw


@pytest.mark.parametrize("subject,text,topic", ENTRIES)
def test_eintrag_findet_sein_thema(kb, subject, text, topic):
    mt = klassenbuch.match(kb, klassenbuch.map_subject(subject), text)
    assert mt and mt["topic"] == topic


def test_wiederholung_zaehlt_fuer_beide_grundlagenthemen(kb):
    g = kb.kb_load((ES, "Repaso"), (EN, "Revision. Grammar Class 5/6"))
    assert {x["match"]["target"] for x in g} == {"grundlagen", "presente", "present", "comparison"}


def test_verzeichnisse_im_falschen_fach_und_mit_tippfehler(kb):
    g = kb.kb_load((MU, "Verzeichnissstrukturen Vertiefung und Stundenaufgabe"))
    assert [(x["subject_id"], x["match"]["target"]) for x in g] == [("mbi", "verzeichnisse")]


@pytest.mark.parametrize("subject,text", [
    (SK, "Kurzkontrolle Was ist Politik"), (EN, "LK Listening"), (ES, "LZK 2"), (BI, "Kurztest"), (ET, "Test")])
def test_tests_fehlen_nicht_als_thema(kb, subject, text):
    g = kb.kb_load((subject, text))
    assert [x["status"] for x in g] == ["test"]


@pytest.mark.parametrize("subject,text", [
    (EN, "Einführung AP Englisch"), (ES, "Einführung AP 1 und Materialien"), (EN, "Exercise Grid"),
    (MBI, "Diagnose Wissenstand MBI"), (MU, "Unterstützung Aufbau Schulball"), (EN, "Halloween"), (ET, "Weihnachten"),
    (ET, "Vergleichen der Aufgaben/Besprechung Wahlaufgaben")])
def test_ohne_aufgaben(kb, subject, text):
    assert [x["status"] for x in kb.kb_load((subject, text))] == ["orga"]


def test_echte_luecke_bleibt_sichtbar(kb):
    assert [x["status"] for x in kb.kb_load((BI, "Xylophonkunde"))] == ["unbekannt"]


def test_keine_themen_ueber_der_klasse(kb):
    assert klassenbuch.match(kb, "sozialkunde", "Was ist Politik") is None
    kb.update_settings({"child_grade": 11}, "papa")
    assert klassenbuch.match(kb, "sozialkunde", "Medien und Politik")["topic"] == "medien"


def test_sozialkunde_in_klasse_7_nur_mit_stundenplan(kb):
    vis = lambda: {s["id"] for s in kb.subjects() if s["in_grade"]}   # noqa: E731
    assert "sozialkunde" not in vis()
    kb.kb_load((SK, "Fallanalyse"))
    assert "sozialkunde" in vis() and "wirtschaft_recht" not in vis()
    s = {x["id"]: x for x in kb.subjects()}["sozialkunde"]
    assert s["enabled"]   # Fächer aus dem Stundenplan gehen von selbst an (Standard)
    lernwelt.set_plan(kb, {"sozialkunde": [{"count": 5, "required": False}] * 5}, "sofort", "papa")
    assert len(katalog.start(kb, "sozialkunde", "mia")["tasks"]) == 5


def _new_tasks():
    for sid, topics in NEW.items():
        pack = katalog.load_pack(katalog.PACK_DIR / f"{sid}.json")
        for t in pack["tasks"]:
            if t["topic"] in topics:
                yield t


def test_neue_themen_vollstaendig():
    n = Counter(t["topic"] for t in _new_tasks())
    assert set(n) == {t for v in NEW.values() for t in v} and min(n.values()) >= 48, n
    seen = Counter((t["q"], t.get("text"), t.get("image"), json.dumps(t.get("options") or t.get("items") or t.get("pairs"))) for t in _new_tasks())
    assert max(seen.values()) == 1
    for t in _new_tasks():
        assert t["format"] == "free" or (t.get("hint") and t["explain"]), t["id"]
        assert "Nele" not in json.dumps(t, ensure_ascii=False)


def _solve(fmt, d, pl):
    return {"mc": lambda: pl["order"].index(d["answer"]), "multi": lambda: [pl["order"].index(i) for i in d["answer"]],
            "tf": lambda: d["answer"], "short": lambda: d["answers"][0], "cloze": lambda: [g[0] for g in d["gaps"]],
            "match": lambda: {str(i): pl["rights"].index(r) for i, (_, r) in enumerate(d["pairs"])},
            "order": lambda: [pl["items"].index(x) for x in d["items"]], "image": lambda: d["answer"]}[fmt]()


def test_jede_loesung_wird_als_richtig_erkannt():
    for t in _new_tasks():
        if t["format"] == "free":
            continue
        pl = katalog.make_payload(t["format"], t, random.Random(3))
        assert katalog.check(t["format"], t, pl, _solve(t["format"], t, pl), not t.get("strict"))["correct"], t["id"]
        for a in t.get("answers", []):
            assert katalog.check("short", t, pl, a, not t.get("strict"))["correct"], (t["id"], a)


def test_hinweis_verraet_kurze_antworten_nicht():
    for t in _new_tasks():
        if t["format"] == "short" and len(t["answers"][0]) > 3:
            assert not re.search(rf"\b{re.escape(t['answers'][0])}\b", t["hint"], re.I), t["id"]


def test_bilder_vorhanden():
    for t in _new_tasks():
        if t.get("image"):
            svg = (BILDER / f"{t['image']}.svg").read_text()
            assert "<title" not in svg
            for r in t.get("regions", {}):
                assert f'data-region="{r}"' in svg, (t["id"], r)
    for gid in ("mus.note_violin", "mus.note_bass", "mus.note_vorzeichen"):
        for i in range(200):
            assert (BILDER / f"{katgen.generate(gid, random.Random(i))['image']}.svg").exists()


def test_notennamen_stimmen():
    assert [katgen._tone("v", s) for s in (-2, 0, 2, 4, 6, 8)] == list("CEGHDF")
    assert [katgen._tone("b", s) for s in (0, 2, 4, 6, 8, 10)] == list("GHDFAC")
    for t in _new_tasks():
        m = re.fullmatch(r"noten_([vb])(\d\d)([kb]?)", t.get("image") or "")
        if m and t["format"] == "short" and not m[3]:
            assert t["answers"] == [katgen._tone(m[1], int(m[2]) - 4)], t["id"]


def test_tippfehler_grammatik_zaehlt():
    t = next(x for x in _new_tasks() if x["id"] == "eng-correcting-10")
    assert not katalog.check("short", t, {}, "My brother is taller then me", not t.get("strict"))["correct"]
