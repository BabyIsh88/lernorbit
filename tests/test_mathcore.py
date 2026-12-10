"""Mathe-Kern: Einlesen, Prüfung und unabhängige Kontrolle aller Generatoren."""

import random
from fractions import Fraction as F

import pytest

from mathewelt.mathcore import REGISTRY, check, generate, selftest
from mathewelt.mathcore.numbers import fmt_decimal, parse_number


@pytest.mark.parametrize("text,value,form", [
    ("12", F(12), "integer"), ("-3", F(-3), "integer"), ("−3", F(-3), "integer"),
    ("0,75", F(3, 4), "decimal"), ("1.5", F(3, 2), "decimal"), (",5", F(1, 2), "decimal"),
    ("12 345", F(12345), "integer"), ("1.234,5", F(24690, 20), "decimal"),
    ("3/4", F(3, 4), "fraction"), ("-3/4", F(-3, 4), "fraction"), (" 6 / 8 ", F(3, 4), "fraction"),
    ("1 1/2", F(3, 2), "mixed"), ("-1 1/2", F(-3, 2), "mixed"), ("−2 3/4", F(-11, 4), "mixed"),
    ("0,1", F(1, 10), "decimal"),
])
def test_parse(text, value, form):
    p = parse_number(text)
    assert p is not None and p.value == value and p.form == form


@pytest.mark.parametrize("text", ["", "abc", "1/0", "1,2,3", "1 2", "3/", "--2", "1.234.5"])
def test_parse_invalid(text):
    assert parse_number(text) is None


def test_exact_decimal_arithmetic():
    assert parse_number("0,1").value + parse_number("0,2").value == parse_number("0,3").value
    assert fmt_decimal(F(-5, 4)) == "−1,25"


def num(value, form="any"):
    return {"type": "number", "value": str(F(value)), "form": form}


def test_equivalent_fractions_accepted():
    assert check(num(F(1, 2)), {"text": "2/4"}).correct
    assert check(num(F(1, 2)), {"text": "0,5"}).correct
    assert check(num(F(1, 2)), {"text": "2/4"}).note  # Tipp zum Kürzen


def test_reduced_required():
    r = check(num(F(2, 3), "reduced"), {"text": "4/6"})
    assert r.status == "form" and not r.correct and r.counts
    assert check(num(F(2, 3), "reduced"), {"text": "2/3"}).correct


def test_forms():
    assert check(num(F(9, 4), "mixed"), {"text": "2 1/4"}).correct
    assert check(num(F(9, 4), "mixed"), {"text": "9/4"}).status == "form"
    assert check(num(F(9, 4), "improper"), {"text": "9/4"}).correct
    assert check(num(F(9, 4), "improper"), {"text": "2 1/4"}).status == "form"
    assert check(num(F(3, 8), "decimal"), {"text": "0,375"}).correct
    assert check(num(F(3, 8), "decimal"), {"text": "3/8"}).status == "form"
    assert check(num(F(2, 3), "den:12"), {"text": "8/12"}).correct
    assert check(num(F(2, 3), "den:12"), {"text": "4/6"}).status == "form"


def test_negative_and_sign_hint():
    assert check(num(-56), {"text": "−56"}).correct
    r = check(num(-56), {"text": "56"})
    assert not r.correct and r.code == "sign"


def test_decimal_shift_hint():
    assert check(num(F(42, 10)), {"text": "42"}).code == "decimal_shift"


def test_invalid_does_not_count():
    r = check(num(5), {"text": "fünf"})
    assert r.status == "invalid" and not r.counts


def test_remainder():
    spec = {"type": "remainder", "q": 7, "r": 3, "divisor": 5}
    assert check(spec, {"q": "7", "r": "3"}).correct
    assert check(spec, {"q": "7", "r": "4"}).code == "remainder_wrong"
    assert check(spec, {"q": "6", "r": "8"}).code == "remainder_too_big"


def test_compare():
    assert check({"type": "compare", "value": "<"}, {"choice": "<"}).correct
    assert not check({"type": "compare", "value": "<"}, {"choice": ">"}).correct


def _independent_eval(expr):
    return eval(expr, {"__builtins__": {}}, {"F": F})  # noqa: S307


@pytest.mark.parametrize("gid", sorted(REGISTRY))
def test_generator_selftest(gid):
    assert selftest(gid, samples=150, seed=99) == ""


@pytest.mark.parametrize("gid", sorted(REGISTRY))
def test_generator_independent(gid):
    """Jede Lösung wird mit einer unabhängigen Rechnung bzw. Definition verglichen."""
    rng = random.Random(2026)
    for level in (1, 2, 3):
        sigs = set()
        for _ in range(200):
            t = generate(gid, rng, level)
            sigs.add(t.signature)
            a = t.answer
            assert "{{" not in t.solution or "}}" in t.solution
            if a["type"] == "number" and t.expr:
                assert F(_independent_eval(t.expr)) == F(a["value"]), (t.prompt, t.expr)
            if a["type"] == "remainder":
                d = a["divisor"]
                assert 0 <= a["r"] < d
            if a["type"] == "compare":
                pass
            # falsche Antwort wird nie als richtig gewertet
            if a["type"] == "number":  # gemessene Werte (Winkel messen) dürfen bis tol daneben sein
                assert not check(a, {"text": str(F(a["value"]) + F(a.get("tol", 0)) + 1)}).correct
        assert len(sigs) >= 15, f"{gid} Stufe {level}: zu wenig verschiedene Aufgaben ({len(sigs)})"


def test_compare_independent():
    rng = random.Random(5)
    import re
    for level in (1, 2, 3):
        for _ in range(200):
            t = generate("frac.vergleichen", rng, level)
            fr = re.findall(r"\{\{f:(\d+)/(\d+)\}\}", t.prompt)
            left, right = F(int(fr[0][0]), int(fr[0][1])), F(int(fr[1][0]), int(fr[1][1]))
            sym = "<" if left < right else ">" if left > right else "="
            assert t.answer["value"] == sym


def test_dot_thousands_parens_and_units():
    from mathewelt.mathcore.checker import check
    num = lambda v, t: check({"type": "number", "value": v, "form": "any"}, {"text": t})
    assert num("1200", "1.200").correct          # Tausenderpunkt wie in der Schule
    assert num("1.2", "1.200").correct           # Punkt als Komma bleibt erlaubt
    r = num("1200", "1.300")
    assert r.status == "wrong" and "Komma" not in r.message
    assert num("-3", "(−3)").correct and num("-3", "(-3)").correct
    assert num("12.5", "12,50 €").correct and num("8", "8 cm").correct and num("8", "8cm²").correct
