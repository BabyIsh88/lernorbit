"""Schriftliches Rechnen: Raster und Rechenweg passen zur Aufgabe."""
import random

import pytest

from mathewelt.mathcore import generate
from mathewelt.mathcore.written import grid_text, grid_upto, written_div, written_mult


@pytest.mark.parametrize("seed", range(40))
def test_written_mult_grid(seed):
    rng = random.Random(seed)
    a, b = rng.randint(10, 9999), rng.randint(2, 999)
    g, steps = written_mult(a, b)
    rows = grid_text(g)
    assert rows[0].strip() == f"{a}·{b}"
    assert rows[-1].strip() == str(a * b) and g["rows"][-1]["kind"] == "result"
    partials = [r for r in g["rows"] if r.get("note", "").startswith(f"{a} · ")]
    assert [int("".join(r["cells"]).strip()) for r in partials] == [a * int(c) for c in str(b)]
    # jede Teilzeile endet unter ihrer Ziffer von b
    for i, r in enumerate(partials):
        assert r["cells"][len(str(a)) + 1 + i] != "" and all(c == "" for c in r["cells"][len(str(a)) + 2 + i:])
    assert steps[-1] == f"Ergebnis: {a} · {b} = {a * b}"


@pytest.mark.parametrize("seed", range(40))
def test_written_div_grid(seed):
    rng = random.Random(seed)
    d = rng.randint(2, 48)
    n = d * rng.randint(10, 2000) + rng.randint(0, d - 1)
    q, r = divmod(n, d)
    g, steps = written_div(n, d)
    assert grid_text(g)[0].strip() == f"{n}:{d}={q}"
    assert g["rows"][-1]["kind"] == "result" and "".join(g["rows"][-1]["cells"]).strip() == str(r)
    subs = [int("".join(x["cells"]).replace("−", "").strip()) for x in g["rows"] if x.get("note", "").count("·")]
    digits = [s // d for s in subs]
    assert int("".join(map(str, digits))) == q


def test_generators_carry_grid():
    rng = random.Random(5)
    for gid in ("mult.schriftlich", "div.schriftlich"):
        for level in (1, 2, 3):
            t = generate(gid, rng, level)
            assert t.written and t.written["rows"], gid


def test_grid_only_after_first_attempt(mw):
    mw.db.set_meta("placement_required", False)
    import json
    v = mw.start_today("kind")
    for t in v["tasks"]:
        assert t["written"] is None
    row = next((r for r in mw.db.q("SELECT * FROM tasks WHERE session_id=?", (v["id"],))
                if json.loads(r["data"]).get("written")), None)
    if row:
        assert mw.session_view(v["id"], reveal=True)["tasks"][row["pos"]]["written"]


@pytest.mark.parametrize("seed", range(30))
def test_reveal_plan_digit_by_digit(seed):
    """Jede Ziffer erscheint in genau einem Schritt, das Raster wächst Schritt für Schritt."""
    rng = random.Random(seed)
    for g, steps in (written_mult(rng.randint(10, 9999), rng.randint(2, 999)),
                     written_div(rng.randint(100, 99999), rng.randint(2, 48))):
        assert g["v"] == 2 and len(g["focus"]) == len(steps)
        assert 0 < g["reveal"] < len(steps)
        seen = 0
        for k in range(len(steps)):
            vis = sum(1 for r in grid_upto(g, k)["rows"] for c in r["cells"] if c)
            assert vis >= seen
            seen = vis
        for r in g["rows"]:
            for c, a in zip(r["cells"], r["at"]):
                assert (c == "") == (a is None) and (a is None or 0 <= a < len(steps))
        assert grid_upto(g, len(steps) - 1)["rows"] == g["rows"]
        for k, f in enumerate(g["focus"]):
            for ri, ci in f:
                assert 0 <= ri < len(g["rows"]) and 0 <= ci < g["cols"]


def test_written_mult_full_sequence():
    """Jede Ziffer der Teilzeilen ist ein eigener Schritt mit Merkzahl."""
    g, steps = written_mult(347, 26)
    assert "   Einer: 2 · 7 = 14. Schreibe 4, merke 1." in steps
    assert "   Zehner: 2 · 4 = 8. Dazu die gemerkte 1: 8 + 1 = 9. Schreibe 9." in steps
    assert any(x.startswith("   Hunderter: 6 · 3 = 18. Dazu die gemerkte 2: 18 + 2 = 20.") for x in steps)
    assert any(x.startswith("   Zehner: 4 + 8 = 12. Schreibe 2") for x in steps)
    assert grid_text(g) == ["347·26", "  694", "  2082", "  11", "  9022"]


def test_written_div_four_steps_each_round():
    g, steps = written_div(7854, 6)
    for word in ("Teilen:", "   Malnehmen:", "   Abziehen:", "   Herunterholen:"):
        assert sum(x.startswith(word) for x in steps) == (4 if word != "   Herunterholen:" else 3)
    assert grid_text(g)[0].strip() == "7854:6=1309"


@pytest.mark.parametrize("n,d", [(20160, 48), (987, 7), (1234, 5), (7854, 6)])
def test_grid_without_result_hides_quotient(n, d):
    from mathewelt.service import _without_result
    g, steps = written_div(n, d)
    st, w = _without_result(steps, g)
    assert 0 < len(st) < len(steps)
    q = str(n // d)
    top = "".join(c or " " for c in w["rows"][0]["cells"])
    assert not top.rstrip().endswith(q)  # Ergebnis steht nicht vollständig oben
    assert top.rstrip().endswith(q[:-1]) if len(q) > 1 else True  # alle Ziffern davor schon
    assert not any(f"= {q}" in x for x in st)


def test_grid_without_result_mult():
    from mathewelt.service import _without_result
    g, steps = written_mult(347, 26)
    st, w = _without_result(steps, g)
    assert str(347 * 26) not in grid_text(w)
    assert st[-1].startswith("Jetzt addierst du") and not any(str(347 * 26) in x for x in st)
    assert "  2082" in grid_text(w)  # Teilzeilen bleiben sichtbar


def test_old_grid_format_still_hidden():
    """Aufgaben aus älteren Versionen (Raster mit upto) werden weiter richtig verdeckt."""
    from mathewelt.service import _without_result
    old = {"cols": 3, "rows": [{"cells": ["1", "2", "3"]}, {"cells": ["", "4", "5"], "kind": "result"}],
           "upto": [[1, None], [1, None], [2, None]]}
    st, w = _without_result(["a", "   b", "Ergebnis"], old)
    assert st == ["a"] and w["rows"][1]["cells"] == ["", "", ""]


@pytest.mark.parametrize("gid", ["frac.addieren", "frac.subtrahieren", "frac.multiplizieren", "frac.dividieren",
                                 "frac.gemischt", "frac.kuerzen", "frac.erweitern"])
def test_fraction_ways_hide_result(gid):
    """Vollständiger Bruch-Rechenweg: vor dem letzten Versuch steht das Ergebnis nirgends."""
    from fractions import Fraction

    from mathewelt.mathcore.numbers import fm, mixed_markup
    from mathewelt.service import _without_result
    rng = random.Random(11)
    for level in (1, 2, 3):
        for _ in range(15):
            t = generate(gid, rng, level)
            assert len(t.steps) >= 3 and t.reveal is not None and 0 < t.reveal < len(t.steps)
            v = Fraction(t.answer["value"])
            shown, _ = _without_result(t.steps, None, t.reveal)
            text = " ".join(shown)
            for form in {fm(v), mixed_markup(v)}:
                if v.denominator != 1 and form not in t.prompt and f"{abs(v.numerator)}/{v.denominator}" not in t.prompt:
                    assert form not in text, (gid, t.prompt, form)
            assert t.steps[-1].startswith(("Ergebnis", "Probe", "Kurz"))


def test_mixed_numbers_full_way():
    from mathewelt.mathcore.fracsteps import Way
    w = Way()
    w.mixed_to_improper(2, 3, 4)
    assert "2 Ganze sind 2 · 4 = 8 Viertel" in " ".join(w.steps)
    w = Way()
    w.improper_to_mixed(29, 4)
    assert "29 : 4 = 7 Rest 1, denn 7 · 4 = 28 und 29 − 28 = 1" in " ".join(w.steps)
