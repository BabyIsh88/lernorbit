"""Anzeige der Aufgaben: keine sinnlosen Rechenschritte, keine Rohzeichen wie ^ oder 3/4."""
import random
import re

import pytest

from mathewelt.mathcore.registry import REGISTRY, generate

BAD = [
    (r"\b1 Nullen\b", "Grammatik „1 Nullen“"),
    (r"Erweitern mit 1:", "Erweitern mit 1"),
    (r"Kürzen mit 1:", "Kürzen mit 1"),
    (r"Teile dann durch 1\.", "Teilen durch 1"),
    (r"^: 1:", "Teilen durch 1"),
    (r"^x = \S+ : \(?1\)? = ", "Teilen durch 1"),
]


def _texts(t):
    return [t.prompt, t.solution, *t.hints, *[s for s in t.steps if isinstance(s, str)]]


@pytest.mark.parametrize("gid", sorted(REGISTRY))
def test_no_pointless_steps_and_no_raw_carets(gid):
    for level in (1, 2, 3):
        for seed in range(60):
            t = generate(gid, random.Random(seed * 31 + level), level)
            for txt in _texts(t):
                for pat, why in BAD:
                    assert not re.search(pat, txt), f"{gid} Stufe {level}: {why}: {txt}"
                rest = re.sub(r"\{\{\^:[^}]*\}\}", "", txt)
                if "Schreibe die Hochzahl mit ^" not in rest:
                    assert "^" not in rest, f"{gid}: Hochzahl als ^ statt hochgestellt: {txt}"
                # Winkel ohne Leerzeichen (60°), Temperaturen mit (−3 °C)
                assert not re.search(r"\d,\d+\s°(?!C)|\d\s°(?!C)", txt), f"{gid}: Leerzeichen vor °: {txt}"


def test_trivial_tasks_avoided():
    for seed in range(400):
        rng = random.Random(seed)
        for gid in ("rat.gemischt", "div.dezimal", "mult.sach"):
            for level in (1, 2, 3):
                p = generate(gid, rng, level).prompt
                assert not re.search(r"· 1\.$|· \(?1\)?\.?$", p), p
                assert not re.search(r"^Berechne ([\d,]+) : \1$", p), p
                assert "kostet 1 €" not in p, p
