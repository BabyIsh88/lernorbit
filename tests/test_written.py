"""Schriftliches Rechnen: Raster und Rechenweg passen zur Aufgabe."""
import random

import pytest

from mathewelt.mathcore import generate
from mathewelt.mathcore.written import grid_text, written_div, written_mult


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
    assert steps[-1] == f"Ergebnis: {a * b}"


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


@pytest.mark.parametrize("seed", range(20))
def test_reveal_plan_grows(seed):
    rng = random.Random(seed)
    for g, steps in (written_mult(rng.randint(10, 9999), rng.randint(2, 999)),
                     written_div(rng.randint(100, 99999), rng.randint(2, 48))):
        up = g["upto"]
        assert len(up) == len(steps)
        assert all(a[0] <= b[0] for a, b in zip(up, up[1:]))
        assert up[-1][0] == len(g["rows"])
        if "qcols" in g:
            assert up[0][1] == 0 and up[-1][1] == len(g["qcols"])


@pytest.mark.parametrize("n,d", [(20160, 48), (987, 7), (1234, 5)])
def test_grid_without_result_hides_quotient(n, d):
    from mathewelt.service import _without_result
    g, steps = written_div(n, d)
    st, w = _without_result(steps, g)
    assert 0 < len(st) < len(steps) and len(st) == len(w["upto"])
    q = str(n // d)
    top = "".join(c or " " for c in w["rows"][0]["cells"])
    assert not top.rstrip().endswith(q)  # Ergebnis steht nicht vollständig oben
    assert all(not any(r["cells"]) for r in w["rows"][w["upto"][-1][0]:])


def test_grid_without_result_mult():
    from mathewelt.service import _without_result
    g, steps = written_mult(347, 26)
    st, w = _without_result(steps, g)
    assert str(347 * 26) not in grid_text(w)
    assert st[-1].startswith("Jetzt addierst du") and not any(str(347 * 26) in x for x in st)
