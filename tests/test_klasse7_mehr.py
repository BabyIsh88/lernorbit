"""Mehr Aufgabentypen für Klasse 7 (gen_klasse7_mehr): Selbsttest, unabhängige Nachrechnung, Texte und
Verhalten bei einer bestehenden Installation (neue Aufgabentypen kommen ausgeschaltet dazu)."""

import json
import random
import re
from fractions import Fraction as F

import pytest

from mathewelt.mathcore import DEFAULT_ACTIVE, REGISTRY, TOPICS, check, generate, run_selftests, topics_for_grade
from mathewelt.mathcore.algebra import parse_term, term_value
from mathewelt.mathcore.registry import selftest

NEW = sorted(g for g, i in REGISTRY.items() if i.func.__module__.endswith("gen_klasse7_mehr"))
LATER = sorted(g for g, i in REGISTRY.items() if i.func.__module__.endswith(("gen_board", "gen_waage")))  # 0.1.37/0.1.55, gab es damals auch noch nicht


def _tasks(gid, n=60, seed=17):
    rng = random.Random(seed)
    for level in (1, 2, 3):
        for _ in range(n):
            yield level, generate(gid, rng, level)


def _num(s):
    return F(s.replace("−", "-").replace(",", ".").replace(" ", "").replace(" ", ""))


def _text(t):
    return " / ".join([t.prompt, t.solution, *t.hints, *t.steps])


# ---------------------------------------------------------------- Umfang und Selbsttest


def test_mindestens_25_neue_aufgabentypen():
    assert len(NEW) >= 25, NEW
    per_topic = {}
    for g in NEW:
        per_topic.setdefault(REGISTRY[g].topic, []).append(g)
    for tid in ("zuordnungen", "rationale", "terme", "koordinaten", "winkel", "daten"):
        assert len(per_topic.get(tid, [])) >= 4, (tid, per_topic.get(tid))


@pytest.mark.parametrize("gid", NEW)
def test_selbsttest_mit_vielen_seeds(gid):
    for seed in (1, 4711, 2026):
        err = selftest(gid, samples=60, seed=seed)
        assert not err, (gid, err)


def test_alle_neuen_typen_unterstuetzt():
    run_selftests(samples=20)
    for gid in NEW:
        assert REGISTRY[gid].supported, (gid, REGISTRY[gid].selftest_error)


def test_neue_themen_winkel_und_daten():
    assert {"winkel", "daten"} <= set(TOPICS)
    assert {"winkel", "daten"} <= set(topics_for_grade(7))
    assert "daten" in topics_for_grade(6) and "winkel" not in topics_for_grade(6)
    assert not {"winkel", "daten"} & set(DEFAULT_ACTIVE)


def test_unterthemen_namen_eindeutig():
    """„Lehrstoff der Woche“ findet Unterthemen über ihren Namen: Er darf nicht doppelt vorkommen."""
    names = {}
    for g, info in REGISTRY.items():
        names.setdefault(info.subtopic.lower(), []).append(g)
    for g in NEW:
        assert len(names[REGISTRY[g].subtopic.lower()]) == 1, (g, names[REGISTRY[g].subtopic.lower()])


# ---------------------------------------------------------------- Antworten


@pytest.mark.parametrize("gid", NEW)
def test_beispielantwort_richtig_und_falsche_antwort_falsch(gid):
    for level, t in _tasks(gid, 40):
        assert check(t.answer, t.sample).correct, (gid, t.prompt, t.sample)
        a = t.answer
        if a["type"] == "number":
            bad = F(a["value"]) + 7
            assert not check(a, {"text": str(bad)}).correct
        elif a["type"] == "set":
            vals = [F(v) + 1 for v in a["values"]]
            assert not check(a, {"text": "; ".join(str(v) for v in vals)}).correct
        elif a["type"] == "expr":
            assert not check(a, {"text": f"({t.sample['text']})+1"}).correct


@pytest.mark.parametrize("gid", NEW)
def test_abwechslung(gid):
    rng = random.Random(3)
    sigs = {generate(gid, rng, 2).signature for _ in range(150)}
    assert len(sigs) >= 12, (gid, len(sigs))


@pytest.mark.parametrize("gid", NEW)
def test_rechenweg_verraet_ergebnis_nicht_zu_frueh(gid):
    """Vor dem letzten Versuch zeigt die App den Rechenweg nur bis vor ``reveal`` (sonst bis vor den letzten
    Schritt). Dort darf die Lösung noch nicht als Endergebnis stehen."""
    for level, t in _tasks(gid, 30):
        keep = len(t.steps) - 1 if t.reveal is None else min(len(t.steps) - 1, t.reveal)
        sol = t.solution.removesuffix(t.unit).strip() if t.unit else t.solution
        sol = re.sub(r"^[A-Z]'?", "", sol)  # M(1 | 2) -> (1 | 2)
        if len(sol) <= 1:
            continue
        for s in t.steps[:keep]:
            assert not re.match(r"(Ergebnis|Lösung|Kontostand|Passend|Also|Einzahlung|Werte|[A-Z]'?\()", s), (gid, s)
            assert "Antwort" not in s, (gid, s)
            if t.answer["type"] == "set":
                assert sol not in s, (gid, t.prompt, s)


def test_auswahlaufgaben_nennen_alle_nummern():
    for gid in ("zuord.erkennen", "term.text", "winkel.arten", "zuord.preisvergleich"):
        for level, t in _tasks(gid, 40):
            if t.unit:
                continue
            n = int(t.answer["value"])
            assert f"({n})" in t.prompt or "Gib 1 oder 2" in t.prompt, t.prompt


# ---------------------------------------------------------------- unabhängig nachrechnen


def _numbers(text):
    return [_num(x) for x in re.findall(r"−?\d+(?:,\d+)?", text)]


def test_zuordnung_erkennen_aus_der_tabelle():
    for level, t in _tasks("zuord.erkennen", 80):
        m = re.search(r"x: ([^→]+) → y: ([^.]+)\.", t.prompt)
        if not m:
            continue
        xs, ys = _numbers(m[1]), _numbers(m[2])
        if len({y / x for x, y in zip(xs, ys)}) == 1:
            want = 1
        elif len({x * y for x, y in zip(xs, ys)}) == 1:
            want = 2
        else:
            want = 3
        assert F(t.answer["value"]) == want, t.prompt


def test_wertetabelle_mit_luecken():
    for level, t in _tasks("zuord.luecken", 60):
        pairs = re.findall(r"x = (\d+) → y = ([\d,?]+)", t.prompt)
        x0, y0 = next((_num(x), _num(y)) for x, y in pairs if y != "?")
        anti = "antiproportional" in t.prompt
        want = [x0 * y0 / _num(x) if anti else y0 / x0 * _num(x) for x, y in pairs if y == "?"]
        assert [F(v) for v in t.answer["values"]] == want, t.prompt


def test_klammern_und_vorzeichen_nachgerechnet():
    for level, t in _tasks("rat.klammern", 60):
        expr = t.prompt.split(": ", 1)[1].replace("−", "-").replace(",", ".")
        assert F(t.answer["value"]) == eval(re.sub(r"(\d+(?:\.\d+)?)", r"F('\1')", expr)), t.prompt  # noqa: S307


def test_fehlende_zahl_passt_in_die_gleichung():
    for level, t in _tasks("rat.fehlend", 60):
        left, right = t.prompt.split("? ", 1)[1].split(" = ")
        x = F(t.answer["value"])
        expr = left.replace("☐", f"({x})").replace("−", "-").replace("·", "*").replace(":", "/").replace(",", ".")
        val = eval(re.sub(r"(?<![\d/])(\d+(?:\.\d+)?)", r"F('\1')", expr))  # noqa: S307
        assert val == _num(right), t.prompt


def test_terme_aus_dem_text_nachgerechnet():
    for gid in ("term.gleichartig", "term.minusklammer", "term.produkt"):
        for level, t in _tasks(gid, 40):
            term = t.prompt.split(": ", 1)[1]
            assert parse_term(term).poly == term_value(t.answer["value"]), (gid, t.prompt)


def test_termwert_mit_zwei_variablen():
    for level, t in _tasks("term.wert2", 60):
        m = re.match(r"Berechne den Wert des Terms (.+) für a = (\S+) und b = (\S+)\.", t.prompt)
        p = parse_term(m[1]).poly
        a, b = _num(m[2]), _num(m[3])
        val = sum(c * a ** dict(mono).get("a", 0) * b ** dict(mono).get("b", 0) for mono, c in p.items())
        assert val == F(t.answer["value"]), t.prompt


def test_wertetabelle_fuer_terme():
    for level, t in _tasks("term.wertetabelle", 40):
        m = re.match(r"Berechne den Wert des Terms (.+) für x = (\S+), x = (\S+) und x = (\S+)\. ", t.prompt)
        p = parse_term(m[1]).poly
        xs = [_num(m[i]) for i in (2, 3, 4)]
        want = [sum(c * x ** dict(mono).get("x", 0) for mono, c in p.items()) for x in xs]
        assert [F(v) for v in t.answer["values"]] == want, t.prompt


def test_term_zu_text_passt():
    for level, t in _tasks("term.text", 40):
        term = re.search(r"zum Term (.+?)\? \(1\)", t.prompt)[1]
        opt = re.search(rf"\({int(t.answer['value'])}\) ([^(]+?)(?: \(\d\)|\. Gib)", t.prompt)[1]
        p = parse_term(term).poly
        assert p and opt, (t.prompt, opt)
        # Wörter des Textes passen zur Rechenart des Terms
        if " : " in term:
            assert "geteilt" in opt, (term, opt)
        elif "· (" in term:
            assert "der Summe" in opt or "der Differenz" in opt, (term, opt)
        elif " · " in term:
            assert "Produkt" in opt, (term, opt)


def test_koordinaten_nachgerechnet():
    pt = re.compile(r"([A-Z])'?\((−?\d+) \| (−?\d+)\)")
    for level, t in _tasks("koord.mittelpunkt", 40):
        p = {n: (_num(x), _num(y)) for n, x, y in pt.findall(t.prompt)}
        want = [(p["A"][0] + p["B"][0]) / 2, (p["A"][1] + p["B"][1]) / 2]
        assert [F(v) for v in t.answer["values"]] == want, t.prompt
    for level, t in _tasks("koord.eckpunkt", 40):
        p = {n: (_num(x), _num(y)) for n, x, y in pt.findall(t.prompt)}
        want = [p["A"][0] + p["C"][0] - p["B"][0], p["A"][1] + p["C"][1] - p["B"][1]]
        assert [F(v) for v in t.answer["values"]] == want, t.prompt
    for level, t in _tasks("koord.flaeche", 40):
        p = list(pt.findall(t.prompt))
        xs, ys = [_num(x) for _, x, _ in p], [_num(y) for _, _, y in p]
        area = (max(xs) - min(xs)) * (max(ys) - min(ys)) / (2 if "Dreieck" in t.prompt else 1)
        assert F(t.answer["value"]) == area, t.prompt
    for level, t in _tasks("koord.verschieben", 40):
        moves = dict((d, int(n)) for n, d in re.findall(r"(\d+) Einheit(?:en)? nach (\w+)", t.prompt))
        dx = moves.get("rechts", 0) - moves.get("links", 0)
        dy = moves.get("oben", 0) - moves.get("unten", 0)
        (_, x, y), = pt.findall(t.prompt)
        sign = -1 if "Wo lag P vorher" in t.prompt else 1
        assert [F(v) for v in t.answer["values"]] == [_num(x) + sign * dx, _num(y) + sign * dy], t.prompt


def test_winkel_nachgerechnet():
    for level, t in _tasks("winkel.dreieck", 60):
        m = re.match(r"In einem Dreieck ist α = (\S+)° und β = (\S+)°", t.prompt)
        if m:
            assert F(t.answer["value"]) == 180 - _num(m[1]) - _num(m[2]), t.prompt
    for level, t in _tasks("winkel.viereck", 60):
        m = re.match(r"In einem Viereck ABCD ist α = (\S+)°, β = (\S+)° und γ = (\S+)°", t.prompt)
        if m:
            assert F(t.answer["value"]) == 360 - sum(_num(m[i]) for i in (1, 2, 3)), t.prompt
    for level, t in _tasks("winkel.neben", 60):
        m = re.search(r"α = (\S+)°\. Wie groß ist sein (Neben|Scheitel)winkel", t.prompt)
        if m:
            a = _num(m[1])
            assert F(t.answer["value"]) == (180 - a if m[2] == "Neben" else a), t.prompt
    for level, t in _tasks("winkel.arten", 60):
        a = _num(re.search(r"α = (\S+)°", t.prompt)[1])
        want = 1 if a < 90 else 2 if a == 90 else 3 if a < 180 else 4 if a == 180 else 5
        assert F(t.answer["value"]) == want, t.prompt


def test_daten_nachgerechnet():
    def werte(t):
        return [_num(x) for x in re.search(r": ([−\d,; ]+)\.", t.prompt)[1].split("; ")]
    for level, t in _tasks("daten.mittelwert", 60):
        v = werte(t)
        assert F(t.answer["value"]) == sum(v) / len(v), t.prompt
    for level, t in _tasks("daten.median", 60):
        v = sorted(werte(t))
        n = len(v)
        assert F(t.answer["value"]) == (v[(n - 1) // 2] + v[n // 2]) / 2, t.prompt
    for level, t in _tasks("daten.spannweite", 60):
        if "Spannweite der Temperaturen betrug" in t.prompt:
            continue
        v = werte(t)
        assert F(t.answer["value"]) == max(v) - min(v), t.prompt
    for level, t in _tasks("daten.fehlwert", 60):
        nums = [int(x) for x in re.findall(r"\d+", t.prompt.split("waren es")[1].split("Wie")[0])]
        head = re.search(r"(\d+) (?:Spielen|Tests|Tagen) im Durchschnitt (\S+)", t.prompt)
        n, m = int(head[1]), _num(head[2])
        assert F(t.answer["value"]) == m * n - sum(nums), t.prompt


def test_rueckwaerts_vorwaerts_probe():
    ops = {"multipliziere": lambda a, b: a * b, "dividiere": lambda a, b: a / b,
           "addiere": lambda a, b: a + b, "subtrahiere": lambda a, b: a - b}
    for level, t in _tasks("gl.rueckwaerts", 60):
        story = t.prompt.split("Ich erhalte")[0]
        x = F(t.answer["value"])
        for verb, val in re.findall(r"(multipliziere|dividiere|addiere|subtrahiere)\D*?(−?\d+)", story):
            x = ops[verb](x, _num(val))
        assert x == _num(re.search(r"Ich erhalte (−?[\d,]+)\.", t.prompt)[1]), t.prompt


# ---------------------------------------------------------------- Texte


@pytest.mark.parametrize("pattern", [
    r"(?<![\d,])1 (Einheiten|Stunden|Tage|Minuten|Personen|Seiten|Tore|Punkte|Kinder|Teile)\b",
    r"\bin (Tage|Punkte|Tore) an\b", r"in (Punkte|Tore)\.",
    r"\d,\d €", r"[−+·] \(\d[\d,]*\)",
    r"\s{2,}", r"\bNone\b", r"(?<!\{)\{(?!\{[fm^]:)",
])
def test_keine_textfehler(pattern):
    for gid in NEW:
        for level, t in _tasks(gid, 25):
            assert not re.search(pattern, _text(t)), (gid, pattern, _text(t))


@pytest.mark.parametrize("gid", NEW)
def test_mindestens_zwei_hinweise_und_rechenweg(gid):
    for level, t in _tasks(gid, 25):
        assert len(t.hints) >= 2 and len(t.steps) >= 2, (gid, t.prompt)
        assert t.prompt[0].isupper() or t.prompt[0].isdigit() or t.prompt[0] in "−(", t.prompt


def test_geld_immer_mit_cent():
    for gid in ("rat.konto", "zuord.preisvergleich", "zuord.zweischritt", "zuord.alltag", "proz.kopf"):
        for level, t in _tasks(gid, 40):
            for m in re.findall(r"(−?\d+(?:,\d+)?) €", _text(t)):
                assert "," not in m or re.fullmatch(r"−?\d+,\d\d", m), (gid, m, t.prompt)


def test_temperatur_mit_einheit_eingeben():
    spec = {"type": "number", "value": "-3", "form": "any"}
    for text in ("−3", "-3 °C", "−3°C", "(−3)"):
        assert check(spec, {"text": text}).correct, text


# ---------------------------------------------------------------- bestehende Installation


def _simulate_old_version(mw):
    """Stand vor dem Update: neue Aufgabentypen und Themen gab es noch nicht."""
    new_topics = ("winkel", "daten")
    for gid in NEW + LATER:
        mw.db.x("DELETE FROM subtopics WHERE id=?", (gid,))
    for tid in new_topics:
        mw.db.x("DELETE FROM topics WHERE id=?", (tid,))
    rows = mw.db.q("SELECT id, data FROM config_versions")
    for r in rows:
        d = json.loads(r["data"])
        for tid in new_topics:
            d["topics"].pop(tid, None)
        for t in d["topics"].values():
            for gid in NEW + LATER:
                t.get("subtopics", {}).pop(gid, None)
        mw.db.x("UPDATE config_versions SET data=? WHERE id=?", (json.dumps(d), r["id"]))


def test_update_bestehende_installation(mw, clock, ha):
    from mathewelt.service import Mathewelt
    mw.update_settings({"child_grade": 7}, "eltern")
    cfg = mw.latest_config()
    cfg["topics"]["rationale"]["subtopics"]["rat.ordnen"]["status"] = "inactive"  # von Hand ausgeschaltet
    mw.save_config(cfg, "immediate", "eltern")
    _simulate_old_version(mw)
    mw.db.x("INSERT INTO skills(subtopic_id,level,since,source) VALUES('rat.addsub',2,'2026-11-01','test')")
    before_skills = [dict(r) for r in mw.db.q("SELECT * FROM skills")]
    before_stars = mw.stars_summary()

    m2 = Mathewelt(mw.db, clock, ha)  # Neustart nach dem Update
    cfg = m2.latest_config()
    for gid in NEW:
        tid = REGISTRY[gid].topic
        assert cfg["topics"][tid]["subtopics"][gid]["status"] == "inactive", gid
    assert cfg["topics"]["winkel"]["status"] == "inactive" and cfg["topics"]["daten"]["status"] == "inactive"
    assert cfg["topics"]["rationale"]["status"] == "active"
    assert cfg["topics"]["rationale"]["subtopics"]["rat.ordnen"]["status"] == "inactive"
    assert cfg["topics"]["rationale"]["subtopics"]["rat.addsub"]["status"] == "active"
    assert [dict(r) for r in m2.db.q("SELECT * FROM skills")] == before_skills
    assert m2.stars_summary() == before_stars
    # Tagesaufgaben enthalten keine neuen Aufgabentypen
    v = m2.start_today("kind")
    gens = {r["generator"] for r in m2.db.q("SELECT generator FROM tasks WHERE session_id=?", (v["id"],))}
    assert gens and not gens & set(NEW), gens
    # Ein zweiter Neustart ändert nichts mehr
    n = m2.db.one("SELECT COUNT(*) n FROM config_versions")["n"]
    Mathewelt(m2.db, clock, ha)
    assert m2.db.one("SELECT COUNT(*) n FROM config_versions")["n"] == n


def test_neue_typen_lassen_sich_per_lehrstoff_einschalten(mw):
    mw.update_settings({"child_grade": 7}, "eltern")
    _simulate_old_version(mw)
    from mathewelt.service import Mathewelt
    m2 = Mathewelt(mw.db, mw.clock, mw.ha)
    res = m2.apply_lehrstoff("Kontostand, Winkelsumme im Dreieck", "eltern")
    assert {o["id"] for o in res["on"]} == {"rat.konto", "winkel.dreieck"}
    cfg = m2.latest_config()
    assert cfg["topics"]["winkel"]["status"] == "active"
    assert cfg["topics"]["winkel"]["subtopics"]["winkel.dreieck"]["status"] == "active"
    assert cfg["topics"]["winkel"]["subtopics"]["winkel.neben"]["status"] == "inactive"
    assert cfg["topics"]["daten"]["status"] == "inactive"


def test_klasse_7_neu_gewaehlt_schaltet_alles_ein(mw):
    """Wählen die Eltern Klasse 7 (neu), sind auch die neuen Themen und Aufgabentypen aktiv."""
    mw.update_settings({"child_grade": 7}, "eltern")
    cfg = mw.latest_config()
    for gid in NEW:
        assert cfg["topics"][REGISTRY[gid].topic]["subtopics"][gid]["status"] == "active", gid


def test_update_zieht_geplante_aenderung_nicht_vor(mw, clock, ha):
    """Haben die Eltern eine Änderung ab nächster Woche geplant, gilt sie auch nach dem Update erst dann.
    Die geplante Version bekommt die neuen Aufgabentypen ebenfalls (ausgeschaltet) dazu."""
    from datetime import timedelta

    from mathewelt.service import Mathewelt
    mw.update_settings({"child_grade": 7}, "eltern")
    cfg = mw.latest_config()
    cfg["topics"]["prozent"]["status"] = "inactive"
    mw.save_config(cfg, "next_week", "eltern")
    _simulate_old_version(mw)
    m2 = Mathewelt(mw.db, clock, ha)
    today = clock.today()
    assert m2.config_for(today)["topics"]["prozent"]["status"] == "active"
    planned = m2.config_for(today + timedelta(days=7))
    assert planned["topics"]["prozent"]["status"] == "inactive"
    assert planned["topics"]["winkel"]["status"] == "inactive"
    assert all(planned["topics"][REGISTRY[g].topic]["subtopics"][g]["status"] == "inactive" for g in NEW)
    n = m2.db.one("SELECT COUNT(*) n FROM config_versions")["n"]
    Mathewelt(m2.db, clock, ha)
    assert m2.db.one("SELECT COUNT(*) n FROM config_versions")["n"] == n
