"""Verständlichkeit der Mathe-Aufgaben: Regeln, die für jeden Aufgabentext gelten.

Viele Aufgaben je Generator und Stufe erzeugen und prüfen, was eine Schülerin beim Lesen
stolpern ließe oder eine richtige Antwort als falsch werten würde: unvollständige Sätze,
fehlende Stellenzahl beim Runden, fehlende Einheit, englische Schreibweisen, falsche
Genitive und Ergebnisse, die man ohne den Hinweis „als Bruch“ gar nicht genau eingeben kann.
"""

import random
import re
from fractions import Fraction as F

import pytest

from mathewelt.mathcore import REGISTRY, generate
from mathewelt.mathcore.numbers import PEOPLE, is_finite_decimal

MARKUP = re.compile(r"\{\{[fm^]:[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*\}\}")


def _tasks(gid, n=25, seed=11):
    rng = random.Random(seed)
    for level in (1, 2, 3):
        for _ in range(n):
            yield level, generate(gid, rng, level)


def _all(n=25):
    for gid in REGISTRY:
        for level, t in _tasks(gid, n):
            yield gid, level, t


def _texts(t):
    return [t.prompt, t.solution, *t.hints, *t.steps]


def _plain(text):
    """Text ohne Bruch-, Hochzahl- und gemischte-Zahl-Markup."""
    prev = None
    while prev != text:
        prev, text = text, MARKUP.sub("#", text)
    return text


ALL = list(_all())


def test_aufgabe_ist_ein_vollstaendiger_satz_oder_eine_rechnung():
    """Eine Aufgabe endet mit . ? ! oder ist „Anweisung: Rechnung“ bzw. „Berechne Rechnung“.

    Was nach dem letzten Satzzeichen oder Doppelpunkt steht, darf dann nur noch Rechnung sein
    (kein angehängter Text wie „Berechne 53 : 5 mit Rest“ oder „Trenne sie mit ;“).
    """
    for gid, level, t in ALL:
        p = _plain(t.prompt).strip()
        if p[-1] in ".?!":
            continue
        tail = re.split(r"[.?!]\s|:\s", p)[-1]
        tail = re.sub(r"^Berechne\s", "", tail)
        tail = re.sub(r"\b(log|lg|ln|sin|cos|tan)", "", tail)  # Funktionsnamen gehören zur Rechnung
        assert not re.search(r"[a-zäöüß]{3,}", tail), (gid, level, t.prompt)


def test_keine_doppelten_leerzeichen_und_sauberer_rand():
    for gid, level, t in ALL:
        for s in _texts(t):
            body = s[3:] if s.startswith("   ") else s  # Teilschritte sind mit drei Leerzeichen eingerückt
            assert body == body.strip(), (gid, repr(s))
            assert "  " not in body, (gid, repr(s))
        assert t.hints and all(h.strip() for h in t.hints), gid
        assert t.steps and all(s.strip() for s in t.steps), gid


def test_rundungsaufgaben_nennen_die_stellenzahl():
    words = {0: ("ganze",), 1: ("eine Nachkommastelle", "Zehntel"), 2: ("zwei Nachkommastellen", "Cent"),
             3: ("drei Nachkommastellen",), 4: ("vier Nachkommastellen",)}
    for gid, level, t in ALL:
        if "round" not in t.answer:
            continue
        places = int(t.answer["round"])
        assert "Runde auf" in t.prompt, (gid, t.prompt)
        assert any(w in t.prompt for w in words[places]), (gid, places, t.prompt)


SACH = re.compile(r"Wie (viel|viele|lang|lange|hoch|breit|weit)\b(?! Prozent)(?! Möglichkeiten)(?! sind)|"
                  r"Berechne (den Flächeninhalt|den Umfang|das Volumen|die Oberfläche|die Fläche)|"
                  r"Wie groß ist (die|ihr|seine|sie)\b")


def test_sachaufgaben_haben_eine_einheit():
    """Fragt die Aufgabe nach einer Größe (Geld, Länge, Zeit, Anzahl), steht die Einheit neben dem Feld."""
    for gid, level, t in ALL:
        if t.answer["type"] != "number" or not SACH.search(t.prompt):
            continue
        if "Wahrscheinlichkeit" in t.prompt or "Erwartungswert" in t.prompt:
            continue
        assert t.unit, (gid, t.prompt)
        assert t.solution.endswith(t.unit), (gid, t.solution, t.unit)


def test_deutsche_schreibweise():
    """Komma statt Punkt, Malpunkt statt Stern, Minuszeichen statt Bindestrich, keine Programmreste."""
    for gid, level, t in ALL:
        for s in _texts(t):
            plain = _plain(s)
            assert not re.search(r"\d\.\d", plain), (gid, s)  # 3.5 statt 3,5
            assert "*" not in plain, (gid, s)
            assert not re.search(r"(^|[\s(=])-\s?\d", plain), (gid, s)  # „-3“ mit Bindestrich
            assert not re.search(r"\b(None|True|False|nan|inf)\b", plain), (gid, s)
            assert "{" not in plain and "}" not in plain, (gid, s)
            assert not re.search(r"\b(the|and|with|step|hint|answer|solution|result)\b", plain, re.I), (gid, s)


def test_geld_mit_zwei_nachkommastellen():
    for gid, level, t in ALL:
        for s in _texts(t):
            assert not re.search(r"\d,(\d|\d{3,}) €", s), (gid, s)


def test_genitiv_bei_namen_auf_s():
    """„Jonas’ Mutter“, nicht „Jonass Mutter“."""
    bad = [n + "s " for n, _ in PEOPLE if n[-1] in "sßxz"]
    for gid, level, t in ALL:
        text = " ".join(_texts(t))
        assert not any(b in text for b in bad), (gid, t.prompt)


def test_bruchergebnis_wird_angekuendigt():
    """Ist das Ergebnis keine endliche Dezimalzahl (z. B. 1/3), muss die Aufgabe einen Bruch
    erwarten lassen. Sonst tippt man 0,33 und bekommt „falsch“."""
    for gid, level, t in ALL:
        a = t.answer
        if a["type"] != "number" or "round" in a or is_finite_decimal(F(a["value"])):
            continue
        p = t.prompt
        assert ("{{f:" in p or "{{m:" in p or "Bruch" in p or "Wahrscheinlichkeit" in p
                or "/" in p), (gid, p, a["value"])


def test_hinweise_verraten_nicht_die_loesung():
    """Ein Hinweis endet nicht mit „= Ergebnis“ (das wäre schon die Lösung)."""
    for gid, level, t in ALL:
        if t.answer["type"] != "number":
            continue
        sol = t.solution.removesuffix(t.unit).strip() if t.unit else t.solution
        if len(sol) == 1:  # einstellige Zahlen wie „löse f''(x) = 0“ oder „1 + 0 = 1“ sind kein Verraten
            continue
        for h in t.hints:
            assert not h.rstrip(".").endswith(f"= {sol}"), (gid, h, sol)


# ---------------------------------------------------------------- Regressionen aus der Durchsicht


def test_genitiv_regression_altersaufgabe():
    rng = random.Random(0)
    seen = set()
    for _ in range(400):
        t = generate("gl.sach", rng, 3)
        if "Mutter" in t.prompt:
            seen.add(t.prompt.split(" Mutter")[0])
            assert t.unit == "Jahre"
    assert "Jonas’" in seen or "Elias’" in seen, seen


def test_zinsen_nennen_den_zinssatz_pro_jahr():
    """„für 9 Monate zu 4 % Zinsen“ war mehrdeutig: 4 % für die 9 Monate oder pro Jahr?"""
    for level, t in _tasks("proz.zinsen", 30):
        assert "pro Jahr" in t.prompt, t.prompt


def test_kgv_hinweis_und_rechenweg_nutzen_dieselbe_zahl():
    for level, t in _tasks("teil.kgv", 40):
        big = re.search(r"Vielfachen von (\d+)", t.hints[0])[1]
        assert t.hints[1].startswith(f"Vielfache von {big}:"), (t.hints, t.steps)
        assert t.steps[0].startswith(f"Vielfache von {big}:"), (t.hints, t.steps)


def test_rationale_zahlen_stufe_2_ohne_brueche():
    """Stufe 2 rechnet mit Dezimalzahlen. Früher konnte statt ±1,0 ein Bruch wie 7/3 auftauchen."""
    for level, t in _tasks("rat.muldiv", 300):
        if level == 2:
            assert "{{f:" not in t.prompt, t.prompt


def test_dezimal_teilen_stufe_1_hat_ein_komma_im_ergebnis():
    for level, t in _tasks("div.dezimal", 60):
        if level == 1:
            assert not F(t.answer["value"]).denominator == 1, t.prompt


def test_naeherungswerte_ohne_gleitkomma_rauschen():
    """sin(30°) = 0,5 und √225 = 15, nicht 0,50000000 oder 15,000."""
    from mathewelt.mathcore.numbers import approx_text
    import math
    assert approx_text(math.sin(math.radians(30)), 4) == "0,5"
    assert approx_text(math.sqrt(225), 3) == "15"
    assert approx_text(math.sqrt(260), 3) == "16,125" or approx_text(math.sqrt(260), 3).startswith("16,12")
    for gid in ("trig.seite", "pyth.kathete", "pyth.hypotenuse"):
        for level, t in _tasks(gid, 40):
            assert not re.search(r",\d*0{5,}(?!\d)", " ".join(t.steps)), (gid, t.steps)


@pytest.mark.parametrize("gid", ["zuord.prop"])
def test_dreisatz_preise_realistisch(gid):
    from mathewelt.mathcore.gen_klasse67 import PRICE_RANGE
    for level, t in _tasks(gid, 80):
        good = t.signature.split(":")[1]
        price = F(t.signature.split(":")[2])
        lo, hi = PRICE_RANGE[good]
        assert F(str(lo)) <= price <= F(str(hi)), (t.prompt, price)
