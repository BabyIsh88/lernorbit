"""0.1.20: Aufgabentypen Klasse 7 (rationale Zahlen vergleichen/ordnen/mal und geteilt, Koordinatensystem, Terme aufstellen)."""
import random

from mathewelt.mathcore import REGISTRY, check, generate, run_selftests

NEW = ("rat.vergleichen", "rat.ordnen", "rat.muldiv", "koord.quadrant", "koord.spiegeln", "koord.abstand",
       "term.aufstellen")


def test_new_generators_selftest():
    run_selftests(samples=80)
    for gid in NEW:
        assert REGISTRY[gid].supported, (gid, REGISTRY[gid].selftest_error)


def test_examples_make_sense():
    rng = random.Random(3)
    for level in (1, 2, 3):
        t = generate("rat.ordnen", rng, level)
        rev = "; ".join(reversed(t.sample["text"].split("; ")))
        r = check(t.answer, {"text": rev})
        assert r.code == "order" and "kleinsten" in r.message
        t = generate("koord.spiegeln", rng, level)
        assert check(t.answer, t.sample).correct
        t = generate("term.aufstellen", rng, level)
        assert "{" not in t.prompt and "fachs" not in t.prompt


def test_aufstellen_text():
    rng = random.Random(1)
    seen = {generate("term.aufstellen", rng, 3).prompt for _ in range(200)}
    assert any("Dreifache" in p or "Vierfache" in p for p in seen)
    assert any("Rechteck" in p for p in seen)


def test_koordinaten_ist_thema_fuer_klasse_7():
    from mathewelt.mathcore import TOPICS, topics_for_grade
    assert "koordinaten" in TOPICS and "koordinaten" in topics_for_grade(7)
