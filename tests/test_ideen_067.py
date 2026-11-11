"""0.6.7: Ausmultiplizieren in Stufen, Fehlerarten mit Beispielen, Lehrstoff der Woche, Fehlerheft-Spalte."""

import json
import random
import re
import sqlite3

import pytest

from conftest import solve
from mathewelt.db import Database
from mathewelt.mathcore import check, generate
from mathewelt.mathcore.algebra import term_value
from mathewelt.service import MathError


# ------------------------------------------------------------------ Ausmultiplizieren

def _tasks(level, n=80):
    rng = random.Random(11)
    return [generate("term.ausmultiplizieren", rng, level) for _ in range(n)]


def test_ausmultiplizieren_leicht_nur_zahl_mal_klammer():
    for t in _tasks(1):
        assert re.fullmatch(r"Multipliziere aus: [2-9]\([^()]*\)", t.prompt), t.prompt
        assert "x²" not in t.solution


def test_ausmultiplizieren_mittel_minus_oder_x_vor_der_klammer():
    kinds = set()
    for t in _tasks(2):
        m = re.fullmatch(r"Multipliziere aus: (−\d*|\d*x)\([^()]*\)", t.prompt)
        assert m, t.prompt
        kinds.add("minus" if m[1].startswith("−") else "x")
    assert kinds == {"minus", "x"}


def test_ausmultiplizieren_schwer_zwei_klammern_oder_summe():
    prompts = [t.prompt for t in _tasks(3)]
    assert any(re.search(r"\)\(", p) for p in prompts)
    assert any(re.search(r"\) [+−] \d*\(", p) for p in prompts)


@pytest.mark.parametrize("level", [1, 2, 3])
def test_ausmultiplizieren_teilprodukte_stimmen(level):
    """Jede Zeile „a · b = c“ im Rechenweg ist richtig, und die Summe ergibt die Lösung."""
    for t in _tasks(level, 40):
        for s in t.steps:
            m = re.fullmatch(r"(.+) · (.+) = (.+)", s)
            if m:
                a, b, c = (term_value(x.replace("−", "-").replace("²", "^2")) for x in m.groups())
                from mathewelt.mathcore.algebra import p_mul
                assert p_mul(a, b) == c, (t.prompt, s)
        assert check(t.answer, {"text": t.sample["text"]}).correct
        assert t.reveal == 1


def test_ausmultiplizieren_typische_fehler_erkannt():
    t = generate("term.ausmultiplizieren", random.Random(1), 1)
    for mc in t.answer["misconceptions"]:
        r = check(t.answer, {"text": mc["value"]})
        assert not r.correct and r.code == mc["code"] and r.message
    codes = set()
    for lvl in (2, 3):
        for t in _tasks(lvl, 40):
            codes |= {m["code"] for m in t.answer["misconceptions"]}
    assert {"first_only", "minus_klammer", "two_products"} <= codes


@pytest.mark.parametrize("want,got,code", [
    ("6x-12", "-6x+12", "sign"),
    ("6x-12", "6x+12", "sign_term"),
    ("6x^2-12x", "6x-12x^2", "power"),
    ("6x^2-12x", "6x-12", "power"),
    ("2x^2-21x+40", "2x^2+40", "missing_term"),
    ("6x-12", "5x", "wrong"),
])
def test_termfehler_erkannt(want, got, code):
    assert check({"type": "expr", "value": want, "form": "simplified"}, {"text": got}).code == code


@pytest.mark.parametrize("want,got,code", [("45", "54", "swapped_digits"), ("312", "311", "off_by_one"),
                                           ("7", "8", "wrong"), ("120", "1200", "decimal_shift")])
def test_zahlenfehler_erkannt(want, got, code):
    assert check({"type": "number", "value": want}, {"text": got}).code == code


# ------------------------------------------------------------------ Fehlerarten für Eltern

def test_fehlerarten_mit_beispielen(mw):
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    out = mw.error_overview(mw.clock.today(), mw.clock.today())
    assert out and sum(g["n"] for g in out) >= 15
    for g in out:
        assert g["label"] and g["subtopics"] and 1 <= len(g["examples"]) <= 3
        for e in g["examples"]:
            assert e["prompt"] and e["solution"] and "given" in e
    assert out[-1]["code"] == "wrong" or all(g["code"] != "wrong" for g in out)  # ohne Muster ganz unten


# ------------------------------------------------------------------ Lehrstoff der Woche

def _sub(mw, gen):
    return mw.db.one("SELECT id, topic_id FROM subtopics WHERE generator=?", (gen,))


def test_lehrstoff_schaltet_ein_und_setzt_stufe(mw):
    r = mw.apply_lehrstoff("term.ausmultiplizieren:leicht, Zusammenfassen", "eltern")
    cfg = mw.latest_config()
    s = _sub(mw, "term.ausmultiplizieren")
    t = cfg["topics"][s["topic_id"]]
    assert t["status"] == "active"
    assert t["subtopics"][s["id"]] == {"status": "active", "difficulty": "1", "weight": 3.0}
    z = _sub(mw, "term.zusammenfassen")
    assert t["subtopics"][z["id"]]["weight"] == 3.0
    assert [e["level"] for e in r["on"]] == ["1", None] and r["unknown"] == []
    assert mw.lehrstoff()["text"].startswith("term.ausmultiplizieren")


def test_lehrstoff_vorwoche_bekommt_altes_gewicht(mw):
    mw.apply_lehrstoff("term.ausmultiplizieren", "eltern")
    mw.apply_lehrstoff("term.zusammenfassen, -term.binomisch", "eltern")
    cfg = mw.latest_config()
    a, z, b = (_sub(mw, g) for g in ("term.ausmultiplizieren", "term.zusammenfassen", "term.binomisch"))
    subs = cfg["topics"][a["topic_id"]]["subtopics"]
    assert subs[a["id"]]["status"] == "active" and subs[a["id"]]["weight"] == 1
    assert subs[z["id"]]["weight"] == 3.0
    assert subs[b["id"]]["status"] == "inactive"


def test_lehrstoff_unbekannt(mw):
    r = mw.apply_lehrstoff("term.ausmultiplizieren, Quatsch, term.einsetzen:superschwer", "eltern")
    assert r["unknown"] == ["Quatsch", "term.einsetzen:superschwer"]
    with pytest.raises(MathError):
        mw.apply_lehrstoff("Quatsch", "eltern")


def test_lehrstoff_kommt_oefter_dran(mw):
    mw.apply_lehrstoff("term.ausmultiplizieren", "eltern")
    v = mw.start_today("mia")
    rows = mw.db.q("SELECT generator FROM tasks WHERE session_id=?", (v["id"],))
    assert sum(r["generator"] == "term.ausmultiplizieren" for r in rows) >= 2


def test_lehrstoff_aus_home_assistant(mw, ha):
    mw.update_settings({"lehrstoff_entity": "input_text.mathewelt_lehrstoff"}, "eltern")
    assert mw.sync_lehrstoff() is False                       # Helfer gibt es (noch) nicht
    ha.states["input_text.mathewelt_lehrstoff"] = {"state": "term.ausmultiplizieren:leicht"}
    assert mw.sync_lehrstoff() is True
    assert mw.lehrstoff()["by"] == "Home Assistant"
    assert mw.sync_lehrstoff() is False                       # unverändert: nichts tun
    ha.states["input_text.mathewelt_lehrstoff"] = {"state": "Unsinn"}
    assert mw.sync_lehrstoff() is False
    assert mw.lehrstoff()["error_text"] == "Unsinn"
    assert mw.lehrstoff()["text"] == "term.ausmultiplizieren:leicht"


# ------------------------------------------------------------------ Datenbank

def test_alte_datenbank_bekommt_stage_spalte(tmp_path):
    p = tmp_path / "alt.sqlite"
    con = sqlite3.connect(p)
    con.execute("CREATE TABLE review_items (id INTEGER PRIMARY KEY AUTOINCREMENT, source_task_id INTEGER NOT NULL UNIQUE, "
                "topic_id TEXT NOT NULL, subtopic_id TEXT NOT NULL, generator TEXT NOT NULL, level INTEGER NOT NULL, "
                "prompt TEXT NOT NULL, due_day TEXT NOT NULL, tries INTEGER NOT NULL DEFAULT 0, "
                "status TEXT NOT NULL DEFAULT 'open', created_at TEXT NOT NULL, done_at TEXT)")
    con.execute("INSERT INTO review_items(source_task_id,topic_id,subtopic_id,generator,level,prompt,due_day,created_at) "
                "VALUES(1,'t','s','g',1,'p','2026-11-10','x')")
    con.commit()
    con.close()
    db = Database(p)
    assert db.one("SELECT stage FROM review_items")["stage"] == 0
    Database(p)  # zweiter Start: nichts doppelt


# ------------------------------------------------------------------ Rechenkästchen selbst ausfüllen

def _grid_session(mw):
    cfg = mw.latest_config()
    for tid, t in cfg["topics"].items():
        t["status"] = "active" if tid == "division" else "inactive"
        for sid, sc in t["subtopics"].items():
            gen = mw.db.one("SELECT generator FROM subtopics WHERE id=?", (sid,))["generator"]
            sc["status"] = "active" if gen == "div.schriftlich" else "inactive"
    mw.save_config(cfg, "immediate", "eltern")
    return mw.start_today("mia")


def test_rechenkaestchen_leer_ohne_loesung(mw):
    v = _grid_session(mw)
    t = v["current"] if "current" in v else mw.session_view(v["id"])["current"]
    g = t["grid_blank"]
    assert g and g["dir"] == "ltr"
    head = "".join(g["rows"][0]["cells"])
    assert head.endswith("=") and all(not "".join(r["cells"]) for r in g["rows"][1:])


def test_rechenkaestchen_pruefen(mw):
    v = _grid_session(mw)
    t = mw.session_view(v["id"])["current"]
    w = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (t["id"],))["data"])["written"]
    full = [[r, c, v] for r, row in enumerate(w["rows"]) for c, (v, a) in enumerate(zip(row["cells"], row["at"]))
            if a and v.isdigit()]
    assert mw.check_grid(t["id"], [])["status"] == "ok_so_far"
    assert mw.check_grid(t["id"], full)["status"] == "complete"
    r, c, d = full[1]
    bad = [x if x[:2] != [r, c] else [r, c, str((int(d) + 1) % 10)] for x in full]
    res = mw.check_grid(t["id"], bad)
    assert res["status"] == "wrong" and res["cells"] == [[r, c]]
    assert mw.session_view(v["id"])["current"]["attempts"] == 0      # zählt nicht als Versuch
    with pytest.raises(MathError):
        mw.check_grid(t["id"], [[1, 1, "12"]])
