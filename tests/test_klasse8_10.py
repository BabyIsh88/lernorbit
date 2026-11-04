"""Klasse 7–10: Termprüfung, Lösungsmengen, gerundete Ergebnisse und Klassenwahl."""
import random
import re
from fractions import Fraction as F

import pytest

from mathewelt.mathcore import REGISTRY, TOPICS, check, generate, topics_for_grade
from mathewelt.mathcore.algebra import parse_term

# ------------------------------------------------------------------ Terme


@pytest.mark.parametrize("answer", ["5x+6", "6+5x", "5*x+6", "5·x + 6", "y = 5x + 6", "f(x)=6+5x"])
def test_expr_equivalent_forms(answer):
    assert check({"type": "expr", "value": "5x+6", "form": "simplified"}, {"text": answer}).correct


def test_expr_forms():
    spec = {"type": "expr", "value": "x^2+5x+6", "form": "simplified"}
    assert check(spec, {"text": "x²+5x+6"}).correct
    assert check(spec, {"text": "(x+2)(x+3)"}).status == "form"
    assert check(spec, {"text": "x^2+2x+3x+6"}).status == "form"
    assert check(spec, {"text": "x^2+5x+7"}).status == "wrong"
    fac = {"type": "expr", "value": "3*(x+2)", "form": "factored"}
    assert check(fac, {"text": "3(x+2)"}).correct
    assert check(fac, {"text": "(x+2)·3"}).correct
    assert check(fac, {"text": "3x+6"}).status == "form"
    assert check(fac, {"text": "3(x+3)"}).status == "wrong"
    assert check({"type": "expr", "value": "x-2"}, {"text": "2-x"}).code == "sign"
    assert check({"type": "expr", "value": "x"}, {"text": "x++"}).status == "invalid"
    assert check({"type": "expr", "value": "x"}, {"text": "1/(x)"}).status == "invalid"


def test_parse_term_exact():
    assert parse_term("(x+1)^2").poly == parse_term("x^2+2x+1").poly
    assert parse_term("0,5x").poly == parse_term("x/2").poly
    assert parse_term("2x³").poly == parse_term("2*x*x*x").poly


# ------------------------------------------------------------------ Mengen und Runden


def test_set_answers():
    spec = {"type": "set", "values": ["-3", "2"], "ordered": False}
    for ok in ["2; -3", "-3;2", "x1 = 2; x2 = -3", "2 oder −3"]:
        assert check(spec, {"text": ok}).correct, ok
    assert check(spec, {"text": "2"}).code == "missing"
    assert check(spec, {"text": "2; 3"}).status == "wrong"
    assert check(spec, {"text": "2; 3; -3"}).status == "wrong"
    pt = {"type": "set", "values": ["2", "-3"], "ordered": True}
    assert check(pt, {"text": "2; -3"}).correct
    assert check(pt, {"text": "-3; 2"}).code == "order"


def test_rounded_answers():
    spec = {"type": "number", "value": "5.4", "form": "any", "round": 1, "exact": "5.385164807134504"}
    assert check(spec, {"text": "5,4"}).correct
    assert check(spec, {"text": "5,39"}).status == "form"
    assert check(spec, {"text": "5,3"}).status == "wrong"
    whole = {"type": "number", "value": "12", "form": "any", "round": 1, "exact": "12.0"}
    assert check(whole, {"text": "12"}).correct


# ------------------------------------------------------------------ unabhängige Probe der Lösungsmengen

EQ = re.compile(r"(?:Löse|Nullstellen von f\(x\) =)\s*:?\s*(.+?)(?:\s*=\s*(.+?))?\.?$")


@pytest.mark.parametrize("gid", ["qg.rein", "qg.nullprodukt", "qg.pq", "qf.nullstellen"])
def test_solution_sets_solve_equation(gid):
    rng = random.Random(8)
    for level in (1, 2, 3):
        for _ in range(100):
            t = generate(gid, rng, level)
            m = EQ.search(t.prompt)
            lhs = parse_term(m.group(1).replace("−", "-")).poly
            rhs = F(m.group(2).replace("−", "-").replace(",", ".")) if m.group(2) else F(0)
            for v in t.answer["values"]:
                x = F(v)
                val = sum(c * x ** dict(mono).get("x", 0) for mono, c in lhs.items())
                assert val == rhs, (t.prompt, v)


def test_expr_samples_and_wrong_answers():
    rng = random.Random(11)
    for gid, info in REGISTRY.items():
        for level in (1, 2, 3):
            t = generate(gid, rng, level)
            assert check(t.answer, t.sample).correct, (gid, t.sample)
            if t.answer["type"] == "expr":
                extra = "x" if t.answer.get("form") == "upto_const" else "1"  # Konstante zählt dort nicht
                assert not check(t.answer, {"text": f"({t.sample['text']})+{extra}"}).correct


def test_every_topic_has_generators():
    topics = {info.topic for info in REGISTRY.values()}
    assert set(TOPICS) == topics
    for g in range(5, 13):
        assert topics_for_grade(g), g


# ------------------------------------------------------------------ Klassenwahl im Elternbereich


def test_fresh_install_only_default_topics(mw):
    cat = {t["id"]: t["status"] for t in mw.topic_catalog()}
    assert [k for k, v in cat.items() if v == "active"] == ["multiplikation", "division", "brueche"]


def test_choose_grade_switches_topics(mw):
    mw.update_settings({"child_grade": 9}, "eltern")
    cat = {t["id"]: t for t in mw.topic_catalog()}
    active = {k for k, t in cat.items() if t["status"] == "active"}
    assert active == set(topics_for_grade(9))
    assert "pythagoras" in active and "brueche" not in active
    assert all(s["status"] == "active" for s in cat["pythagoras"]["subtopics"] if s["supported"])
    assert mw.db.get_meta("placement_required") is True
    assert cat["pythagoras"]["grades"] == "9" and cat["gleichungen"]["grades"] == "7–9"
    # Aufgaben kommen jetzt aus Klasse-9-Themen
    mw.db.set_meta("placement_required", False)
    v = mw.start_today("kind")
    tops = {r["topic_id"] for r in mw.db.q("SELECT topic_id FROM tasks WHERE session_id=?", (v["id"],))}
    assert tops <= set(topics_for_grade(9))


def test_grade_validation(mw):
    from mathewelt.service import MathError
    with pytest.raises(MathError):
        mw.update_settings({"child_grade": 13}, "eltern")
    with pytest.raises(MathError):
        mw.update_settings({"child_grade": "abc"}, "eltern")


def test_own_topic_untouched_by_grade(mw):
    tid = mw.create_topic("Wiederholung", "", 7, "eltern")["id"]
    sid = mw.create_subtopic(tid, "Kürzen", "frac.kuerzen", "", "eltern")["id"]
    cfg = mw.latest_config()
    cfg["topics"][tid]["status"] = "active"
    cfg["topics"][tid]["subtopics"][sid]["status"] = "active"
    mw.save_config(cfg, "immediate", "eltern")
    mw.update_settings({"child_grade": 10}, "eltern")
    cat = {t["id"]: t for t in mw.topic_catalog()}
    assert cat[tid]["status"] == "active"


# ------------------------------------------------------------------ Klasse 11–12


def test_antiderivative_any_constant():
    spec = {"type": "expr", "value": "x^3+2x", "form": "upto_const"}
    for ok in ["x^3+2x", "x³ + 2x + 5", "x^3+2x+C", "2x + x^3 - 7"]:
        assert check(spec, {"text": ok}).correct, ok
    assert not check(spec, {"text": "3x^2+2"}).correct


def test_derivatives_are_exact():
    from mathewelt.mathcore.algebra import p_diff, p_eval, p_integrate
    p = parse_term("(1/3)x^3 - 2x^2 + 5").poly
    assert p_diff(p) == parse_term("x^2-4x").poly
    assert p_diff(p_integrate(p)) == p
    assert p_eval(p, 3) == F(9 - 18 + 5)


@pytest.mark.parametrize("gid", ["abl.extrem"])
def test_extrema_have_zero_slope(gid):
    from mathewelt.mathcore.algebra import p_diff, p_eval
    rng = random.Random(3)
    for level in (1, 2, 3):
        for _ in range(100):
            t = generate(gid, rng, level)
            f = parse_term(t.prompt.split("f(x) = ")[1].rstrip(".").replace("−", "-")).poly
            d1, d2 = p_diff(f), p_diff(p_diff(f))
            for v in t.answer["values"]:
                assert p_eval(d1, F(v)) == 0 and p_eval(d2, F(v)) != 0, t.prompt


def test_grades_11_and_12(mw):
    for g, must in ((11, {"ableitungen", "exp_log", "vektoren", "stochastik"}), (12, {"ableitungen", "integrale"})):
        mw.update_settings({"child_grade": g}, "eltern")
        active = {t["id"] for t in mw.topic_catalog() if t["status"] == "active"}
        assert must <= active and active == set(topics_for_grade(g))


# ------------------------------------------------------------------ Klasse 7 mit Wiederholung, "Hatten wir noch nicht"


def test_new_generators_supported():
    from mathewelt.mathcore import run_selftests
    run_selftests(samples=60)
    for gid in ("teil.teiler", "teil.ggt", "teil.kgv", "fl.rechteck", "fl.dreieck", "fl.quader",
                "zuord.prop", "zuord.anti", "zuord.tabelle", "rat.addsub", "rat.gemischt"):
        assert REGISTRY[gid].supported, (gid, REGISTRY[gid].selftest_error)


def test_grade7_with_review(mw):
    mw.update_settings({"child_grade": 7, "review_previous": True}, "eltern")
    cfg = mw.latest_config()
    active = {t for t, c in cfg["topics"].items() if c["status"] == "active"}
    assert active == set(topics_for_grade(7)) | set(topics_for_grade(6))
    assert {"zuordnungen", "rationale", "terme", "gleichungen", "teilbarkeit", "flaechen"} <= active
    assert cfg["topics"]["teilbarkeit"]["weight"] == 0.5 and cfg["topics"]["zuordnungen"]["weight"] == 1
    subs = {s["generator"]: s["id"] for s in mw.db.q("SELECT id, generator FROM subtopics")}
    assert cfg["topics"]["terme"]["subtopics"][subs["term.binomisch"]]["status"] == "inactive"
    assert cfg["topics"]["terme"]["subtopics"][subs["term.zusammenfassen"]]["status"] == "active"
    mw.update_settings({"review_previous": False}, "eltern")
    cfg = mw.latest_config()
    assert cfg["topics"]["teilbarkeit"]["status"] == "inactive"
    assert cfg["topics"]["brueche"]["status"] == "active"  # gehört auch zu Klasse 7


def test_not_taught_replaces_task_and_pauses_subtopic(mw):
    mw.update_settings({"child_grade": 7}, "eltern")
    mw.db.set_meta("placement_required", False)
    v = mw.start_today("kind")
    cur = v["current"]
    old_sub, old_prompt = cur["subtopic_id"], cur["prompt"]
    import json
    from conftest import wrong_answer
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
    r = mw.answer(cur["id"], wrong_answer(data), 1)  # erst falsch versucht (gültige, falsche Eingabe)
    assert r["task"]["attempts"] == 1
    v2 = mw.not_taught(cur["id"])
    new = v2["current"]
    assert new["id"] == cur["id"] and new["subtopic_id"] != old_sub and new["attempts"] == 0 and new["history"] == []
    assert v2["total"] == v["total"]
    assert old_sub in mw.paused_subtopics()
    items = mw.not_taught_list()
    assert items[0]["subtopic_id"] == old_sub and items[0]["examples"] == [old_prompt]
    assert v2["not_taught"][0]["attempts"] == 1
    # pausiertes Unterthema kommt in neuen Serien nicht mehr vor
    usable = mw._usable(mw.latest_config())
    assert all(old_sub not in subs for subs in usable.values())
    mw.reactivate_subtopic(old_sub, "eltern")
    assert old_sub not in mw.paused_subtopics()


def test_not_taught_limit(mw):
    from mathewelt.service import MathError
    mw.update_settings({"child_grade": 7}, "eltern")
    mw.db.set_meta("placement_required", False)
    v = mw.start_today("kind")
    for _ in range(3):
        v = mw.not_taught(v["current"]["id"])
    with pytest.raises(MathError):
        mw.not_taught(v["current"]["id"])
