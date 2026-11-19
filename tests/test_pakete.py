"""Alle Aufgabenpakete: jede Aufgabe ist gültig und wird mit jeder erlaubten Lösung als richtig bewertet."""

import random

import pytest

from mathewelt import katalog

PACKS = sorted(katalog.PACK_DIR.glob("*.json"))


@pytest.mark.parametrize("path", PACKS, ids=[p.stem for p in PACKS])
def test_jede_loesung_wird_erkannt(path):
    pack = katalog.load_pack(path)
    assert katalog.validate_pack(pack) == []
    rng = random.Random(7)
    for t in pack["tasks"]:
        fmt = t["format"]
        if fmt == "free":
            continue
        p = katalog.make_payload(fmt, t, rng)
        if fmt == "short":
            for a in t["answers"]:
                r = katalog.check(fmt, t, p, a)
                assert r["correct"] and not r.get("typo"), (t["id"], a)
            continue
        if fmt == "cloze":
            for i, gap in enumerate(t["gaps"]):
                for a in gap:
                    given = [g[0] for g in t["gaps"]]
                    given[i] = a
                    assert katalog.check(fmt, t, p, given)["correct"], (t["id"], a)
            continue
        good = {
            "mc": lambda: p["order"].index(t["answer"]),
            "multi": lambda: [p["order"].index(i) for i in t["answer"]],
            "tf": lambda: t["answer"],
            "image": lambda: t["answer"],
            "match": lambda: {str(i): p["rights"].index(r) for i, (_, r) in enumerate(t["pairs"])},
            "order": lambda: [p["items"].index(x) for x in t["items"]],
        }[fmt]()
        assert katalog.check(fmt, t, p, good)["correct"], t["id"]


@pytest.mark.parametrize("path", PACKS, ids=[p.stem for p in PACKS])
def test_mindestens_24_aufgaben_je_thema(path):
    pack = katalog.load_pack(path)
    for topic in pack["topics"]:
        n = sum(t["topic"] == topic["id"] for t in pack["tasks"])
        assert n >= 24, (topic["id"], n)
