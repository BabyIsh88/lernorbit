"""Aufgaben-Check (0.6.5): Texte, Rechenwege und Prüflogik passen zur Aufgabe.

Viele Aufgaben pro Generator erzeugen und auf typische Fehler prüfen, die
der Selbsttest nicht sieht: vertauschte Zahlen im Rechenweg, falsche
Einzahl/Mehrzahl, Geldbeträge ohne Cent, Zwischenergebnisse, die beim
Abschreiben falsch gerundet werden, und richtige Schreibweisen, die die
Prüfung nicht annimmt.
"""

import random
import re
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction as F

import pytest

from mathewelt.mathcore import REGISTRY, check, generate
from mathewelt.mathcore.build import round_half_up


def _tasks(gid, n=40, seed=7):
    rng = random.Random(seed)
    for level in (1, 2, 3):
        for _ in range(n):
            yield generate(gid, rng, level)


def _text(t):
    return " / ".join([t.prompt, t.solution, *t.hints, *t.steps])


def test_einmaleins_rechenweg_in_reihenfolge_der_aufgabe():
    for t in _tasks("mult.einmaleins", 80):
        m = re.match(r"Berechne (\d+) · (\d+)$", t.prompt)
        if not m or "Zerlege" not in t.steps[0]:
            continue
        a, b = int(m[1]), int(m[2])
        split, p1, p2 = map(int, re.match(r"Zerlege (\d+) = (\d+) \+ (\d+)", t.steps[0]).groups())
        assert split in (a, b) and p1 + p2 == split
        other = b if split == a else a
        want = [f"{p1} · {other}", f"{p2} · {other}"] if split == a else [f"{other} · {p1}", f"{other} · {p2}"]
        assert t.steps[1].startswith(want[0]) and t.steps[2].startswith(want[1]), (t.prompt, t.steps)
        assert t.steps[-1].endswith(f"= {a * b}")


@pytest.mark.parametrize("pattern", [
    r"(?<![\d,])1 (Flaschen|Packungen|Kinder|Teile)\b",  # „1 Flaschen kostet“, „die übrigen 1 Kinder“
    r"\d,\d €",  # Geld ohne Cent: 3,6 €
    r"[−+·] \(\d[\d,]*\)",  # positive Zahl in Klammern: 6 − (2)
])
def test_keine_text_fehler(pattern):
    for gid in REGISTRY:
        for t in _tasks(gid, 15):
            assert not re.search(pattern, _text(t)), (gid, _text(t))


def test_beispiel_verraet_nicht_die_loesung():
    for t in _tasks("frac.verstehen", 60):
        m = re.search(r"z\. B\. (\d+)/(\d+)", t.prompt)
        if m:
            assert F(int(m[1]), int(m[2])) != F(t.answer["value"]), t.prompt


def test_loesung_als_bruch_wenn_rechenweg_bruch_zeigt():
    for gid in ("frac.verstehen", "gl.einfach", "sto.baum", "pot.berechnen"):
        for t in _tasks(gid, 30):
            v = F(t.answer["value"])
            if v.denominator != 1 and any("{{f:" in s for s in t.steps) and "round" not in t.answer:
                assert "{{f:" in t.solution, (gid, t.prompt, t.solution)


def _round(x, places):
    return F(Decimal(str(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


def test_zwischenergebnisse_lassen_richtig_runden():
    """Rundet ein Kind den letzten Näherungswert aus dem Rechenweg, kommt die Lösung heraus."""
    number = re.compile(r"[≈=] (−?\d+(?:[\u202f ]\d{3})*(?:,\d+)?)(?![\d,]|\s*[=:·])")
    for gid, info in REGISTRY.items():
        for t in _tasks(gid, 20):
            if "round" not in t.answer:
                continue
            found = number.findall(" ".join(t.steps))
            if not found:
                continue
            shown = found[-1].replace("\u202f", "").replace(" ", "").replace(",", ".").replace("−", "-")
            assert _round(shown, t.answer["round"]) == F(t.answer["value"]), (gid, t.prompt, t.steps)


def test_exakt_kaufmaennisch_gerundet():
    assert round_half_up(F(330625, 100), 1) == F(33063, 10)  # 3306,25 -> 3306,3 (float gäbe 3306,2)
    assert round_half_up(F(36015, 100000), 4) == F(3602, 10000)
    assert round_half_up(-F(5, 2), 0) == -3


@pytest.mark.parametrize("value,ordered,text", [
    (["2", "-3"], True, "P'(2 | −3)"),
    (["2", "-3"], True, "(2|-3)"),
    (["-3", "6"], True, "S(−3 | 6)"),
    (["1", "2", "3"], True, "M = (1; 2; 3)"),
    (["-7", "-2", "4"], True, "−7 < −2 < 4"),
    (["-2", "3"], False, "x1 = −2; x2 = 3"),
])
def test_punkte_und_reihen_wie_in_der_loesung(value, ordered, text):
    spec = {"type": "set", "values": value, "ordered": ordered}
    assert check(spec, {"text": text}).correct


@pytest.mark.parametrize("value,form,text", [
    ("x^7", "any", "x⁷"), ("5x^7", "any", "5x⁷"), ("x^12", "any", "x¹²"), ("x^7", "any", "x^(7)"),
    ("2x+20", "any", "u = 2x + 20"), ("-4x+2", "any", "y = −4x + 2"), ("3x^3", "upto_const", "F(x) = 3x³ + C"),
])
def test_terme_mit_hochzahlen_und_namen(value, form, text):
    assert check({"type": "expr", "value": value, "form": form}, {"text": text}).correct


def test_geld_mit_cent_in_der_loesung():
    for gid in ("zuord.prop", "proz.rabatt", "div.sach", "mult.sach"):
        for t in _tasks(gid, 30):
            if t.unit == "€":
                v = F(t.answer["value"])
                if v.denominator != 1 and "round" not in t.answer:
                    assert re.search(r",\d\d €$", t.solution), (gid, t.solution)


def test_coefficient_eins_nicht_hingeschrieben():
    for t in _tasks("qf.wert", 60):
        assert not re.search(r"(?<![\d,])1 · ", t.steps[0]), t.steps


def test_rest_aufgaben_zahlen_nicht_vertauscht():
    """Aufgabe, Lösung, Rechenweg und Kästchenraster nennen bei Rest-Aufgaben dieselben Zahlen."""
    for gid in ("div.mit_rest", "div.sach"):
        for t in _tasks(gid, 60):
            if t.answer["type"] != "remainder":
                continue
            nums = [int(x.replace(" ", "")) for x in re.findall(r"\d+(?: \d{3})*", t.prompt)]
            a, b = nums[0], nums[1]
            q, r = t.answer["q"], t.answer["r"]
            assert (q, r) == divmod(a, b) and t.answer["divisor"] == b, t.prompt
            assert t.solution == f"{q} Rest {r}"
            for s in t.steps:
                for m in re.finditer(r"Probe: (\d+) · (\d+) \+ (\d+) = (\d+)", s.replace(" ", "")):
                    assert tuple(map(int, m.groups())) == (q, b, r, a), (t.prompt, s)
            if t.written and t.written.get("v") == 2:
                head = "".join(t.written["rows"][0]["cells"])
                assert head == f"{a}:{b}={q}", (t.prompt, head)
                assert "".join(t.written["rows"][-1]["cells"]).strip() == str(r)


def test_sachaufgaben_in_ganzen_saetzen():
    """Sachaufgaben beginnen nicht mit „Stoff: …“, sondern sagen es im Satz: „6 m Stoff kosten 18 €.“"""
    from mathewelt.mathcore.registry import by_topic
    for gens in by_topic().values():
        for g in gens:
            for t in _tasks(g.gid if hasattr(g, "gid") else g.id, 20):
                assert not re.match(r"[A-ZÄÖÜ][a-zäöüß]+: \d[^.]* (kostet|kosten)", t.prompt), t.prompt
    for t in _tasks("zuord.prop", 60):
        assert re.fullmatch(r"\d+ [^:]+ kosten [\d,]+ €\. Wie viel kosten \d+ [^:]+\?", t.prompt), t.prompt
        assert "1 Stück" not in " ".join(t.steps + t.hints)


def test_sachaufgaben_abwechslungsreich():
    """0.1.6: Doppelt so viele Vorlagen, damit sich Sachaufgaben nicht ständig wiederholen."""
    want = {"zuord.anti": 8, "zuord.prop": 14, "div.sach": 7, "mult.sach": 8, "frac.sach": 7}
    for gid, n in want.items():
        kinds = set()
        for t in _tasks(gid, 150):
            sig = t.signature.split(":")
            kinds.add(sig[1])
        assert len(kinds) >= n, (gid, sorted(kinds))


def test_kleine_zahlenraeume_vergroessert():
    """Auf Stufe 1 gibt es genug verschiedene Aufgaben für 60 Tage ohne Wiederholung."""
    for gid in ("teil.teiler", "teil.kgv", "frac.kuerzen", "frac.erweitern", "frac.dezimal", "frac.verstehen"):
        rng = random.Random(1)
        sigs = {generate(gid, rng, 1).signature for _ in range(800)}
        assert len(sigs) >= 35, (gid, len(sigs))
