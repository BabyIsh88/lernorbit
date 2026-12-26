"""0.1.55: Gleichungswaage (gl.waage)."""
import json
import random

import pytest

from mathewelt import arbeitsblatt, klassenbuch
from mathewelt.mathcore import REGISTRY, check, generate, rechenweg

GID = "gl.waage"


def tasks(n=300):
    rng = random.Random(55)
    for level in (1, 2, 3):
        for _ in range(n):
            yield level, generate(GID, rng, level)


def test_every_task_fits_on_the_scale_and_balances():
    assert REGISTRY[GID].supported, REGISTRY[GID].selftest_error
    for level, t in tasks():
        left, right = t.board["left"], t.board["right"]
        x = int(t.answer["value"])
        assert left["x"] * x + left["n"] == right["x"] * x + right["n"], t.prompt
        assert left["x"] != right["x"] and x >= 2
        for s in (left, right):
            assert 0 <= s["x"] <= 8 and 0 <= s["n"] <= 30 and s["x"] + s["n"] > 0
        assert (min(left["x"], right["x"]) > 0) == (level > 1)
        # am Ende reicht einmal teilen, und dafür gibt es einen Knopf (: 2 bis : 5)
        assert 2 <= abs(left["x"] - right["x"]) <= 5
        assert t.prompt.endswith(t.lines["start"])


def test_steps_keep_the_solution_and_hide_the_result():
    for _, t in tasks(100):
        eqs = [s.rsplit(": ", 1)[1] for s in t.steps[:-1]]
        r = rechenweg.check_lines(t.lines, "any", eqs, judge_final=True)
        assert r["status"] == "complete", (t.prompt, eqs, r)
        assert t.steps[t.reveal].startswith("Beide Seiten durch")
        assert t.steps[-1].startswith("Probe")


def test_typical_mistakes():
    seen = set()
    for _, t in tasks(100):
        for m in t.answer["misconceptions"]:
            r = check(t.answer, {"text": m["value"]})
            assert r.status == "wrong" and r.message, (t.prompt, m)
            seen.add(r.code)
    assert seen == {"not_divided", "not_removed"}


@pytest.fixture
def scale_task(mw):
    cfg = mw.latest_config()
    assert cfg["topics"]["gleichungen"]["subtopics"][GID]["status"] != "active"   # neu = ausgeschaltet
    for t in cfg["topics"].values():
        t["status"] = "inactive"
        for s in t["subtopics"].values():
            s["status"] = "inactive"
    cfg["topics"]["gleichungen"]["status"] = "active"
    cfg["topics"]["gleichungen"]["subtopics"][GID]["status"] = "active"
    mw.save_config(cfg, "immediate", "eltern")
    return mw.start_today("kind")["current"]


def test_in_the_app(mw, scale_task):
    cur = scale_task
    assert cur["board"]["kind"] == "scale" and cur["input"] == "number" and cur["board_solution"] is None
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
    x = data["answer"]["value"]
    wrong = mw.answer(cur["id"], {"text": "999"}, 1)["task"]
    assert wrong["status"] == "open" and wrong["board_solution"] is None
    lines = [s.rsplit(": ", 1)[1] for s in data["steps"][:-1]]
    done = mw.answer(cur["id"], {"text": x, "lines": lines}, 2)["task"]
    assert done["status"] == "done" and done["final_correct"] and not done["first_correct"]
    assert done["board_solution"] == {"x": int(x)}
    assert done["work"]["lines"] == lines and done["work"]["bad"] is None   # die Schritte an der Waage für die Eltern


def test_not_on_worksheets():
    assert not arbeitsblatt._uses_board("gl.einfach") and arbeitsblatt._uses_board(GID)


def test_classbook_keeps_general_equations_general(mw):
    assert klassenbuch.match(mw, "mathe", "Waagemodell")["sub"] == GID
    assert klassenbuch.match(mw, "mathe", "Gleichungen mit Klammern lösen")["sub"] == "gl.klammern"
    for text in ("Gleichungen lösen", "Lineare Gleichungen", "Äquivalenzumformung"):
        m = klassenbuch.match(mw, "mathe", text)
        assert m["topic"] == "gleichungen" and m["sub"] != GID, text
