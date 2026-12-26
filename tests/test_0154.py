"""0.1.54: Rechenweg Zeile für Zeile, „Aufgabe stimmt nicht“ und Arbeitsblatt."""
import json
import random
import time

import pytest

from conftest import wrong_answer
from mathewelt import arbeitsblatt, katalog, meldungen
from mathewelt.mathcore import REGISTRY, check, generate, rechenweg
from mathewelt.mathcore.algebra import parse_term
from mathewelt.service import MathError

EQ = {"kind": "equation", "start": "3x + 9 = 18"}
TERM = {"kind": "term", "start": "2(x + 4) − 3(4x + 6)"}
LINE_GENS = ("term.zusammenfassen", "term.ausmultiplizieren", "term.binomisch", "term.ausklammern", "term.gleichartig",
             "term.minusklammer", "gl.einfach", "gl.beidseitig", "gl.klammern", "gl.waage")


def run(spec, lines, final=True, form="simplified"):
    return rechenweg.check_lines(spec, form, rechenweg.clean_lines(lines), final)


# ---------------------------------------------------------------- Rechenweg: Prüflogik

def test_equation_good_way():
    r = run(EQ, ["3x = 9 | : 3", "x = 3"])
    assert r["status"] == "complete" and r["marks"] == ["ok", "ok"] and r["final"] == "3"
    assert run(EQ, ["9 = 3x", "3 = x"])["status"] == "complete"
    assert run(EQ, ["x + 3 = 6"])["status"] == "ok"


@pytest.mark.parametrize("lines,bad,part", [
    (["3x = 27"], 0, "Links hast du − 9 gerechnet, rechts aber + 9"),
    (["3x = 9", "x = 4"], 1, "durch 3 geteilt"),
    (["3x = 18"], 0, "Rechts hat sich nichts geändert"),
    (["18 = 18"], 0, "x verschwunden"),
])
def test_equation_first_bad_line_with_reason(lines, bad, part):
    r = run(EQ, lines + ["x = 99"])
    assert r["status"] == "wrong" and r["bad"] == bad and part in r["message"]
    assert r["marks"][bad] == "bad" and r["marks"][-1] == "after"


@pytest.mark.parametrize("line", ["3x + 9", "3x = 9 = 9", "3y = 9", "x^2 = 9", "3x = ((", "=", "9/x = 3"])
def test_equation_unreadable(line):
    r = run(EQ, [line])
    assert r["status"] == "unreadable" and r["bad"] == 0


def test_term_ways():
    assert run(TERM, ["2x + 8 − 12x − 18", "−10x − 10"])["status"] == "complete"
    assert run(TERM, ["= 2x+8-(12x+18) = -10x-10"])["status"] == "complete"
    r = run(TERM, ["2x + 8 − 12x + 18", "−10x + 26"])
    assert r["bad"] == 0 and "Zahl ohne Buchstaben" in r["message"]
    assert "Vorzeichen" in run({"kind": "term", "start": "4x − (−x + 7)"}, ["5x + 7"])["message"]


def test_final_result_stays_open_before_first_try():
    """Sonst ließe sich das Ergebnis ohne Versuch ausprobieren."""
    for value in ("x = 3", "x = 4", "4 = x"):
        r = run(EQ, ["3x = 9", value], final=False)
        assert r["status"] == "final_open" and r["marks"] == ["ok", "open"]
    a, b = run(TERM, ["−10x − 10"], final=False), run(TERM, ["7x + 1"], final=False)
    assert a["status"] == b["status"] == "final_open" and a["message"] == b["message"]
    # ein falscher Zwischenschritt in derselben Zeile wird trotzdem gemeldet
    assert run(TERM, ["2x + 4 − 12x − 18 = −10x − 14"], final=False)["status"] == "wrong"


def test_nasty_input_is_fast():
    t = time.monotonic()
    for line in ["(((x+1)^9)^9)^9", "((((x+1)^4)^4)^4)^4", "(a+b+c+d+e+f)^4", "(" * 80, "9" * 80, "x" * 80, "^" * 80, "-" * 80]:
        for spec in (EQ, TERM):
            run(spec, [line, line + "=" + line])
    assert time.monotonic() - t < 5
    assert rechenweg.clean_lines("abc") == [] and rechenweg.clean_lines([1, None, " ", "x"]) == ["x"]
    assert len(rechenweg.clean_lines(["x"] * 500)) == rechenweg.MAX_LINES


@pytest.mark.parametrize("gid", LINE_GENS)
def test_generators_offer_lines(gid):
    """Start steht in der Aufgabe, die richtige Lösung gilt als letzte Zeile, eine falsche nicht."""
    rng = random.Random(5)
    for level in (1, 2, 3):
        for _ in range(60):
            t = generate(gid, rng, level)
            assert t.lines and t.lines["start"] in t.prompt
            form = t.answer.get("form", "any")
            start = rechenweg._plain(t.lines["start"])
            good = f"x = {t.sample['text']}" if t.lines["kind"] == "equation" else t.sample["text"]
            r = run(t.lines, [start, good], form=form)
            assert r["status"] == "complete", (t.prompt, good, r)
            assert check(t.answer, {"text": r["final"]}).correct
            assert run(t.lines, [good], final=False, form=form)["status"] == "final_open"
            wrong = f"x = {t.sample['text']}1" if t.lines["kind"] == "equation" else good + "+1"
            assert run(t.lines, [start, wrong], form=form)["bad"] == 1


def test_only_these_generators_have_lines():
    have = {g for g in REGISTRY if generate(g, random.Random(1), 2).lines}
    assert have == set(LINE_GENS)


# ---------------------------------------------------------------- Rechenweg: Ablauf

def put_task(mw, gid="gl.einfach", level=1):
    """Startet das Tagestraining und tauscht die erste Aufgabe gegen eine vom gewünschten Typ."""
    v = mw.start_today("Mia")
    t = generate(gid, random.Random(3), level)
    mw.db.x("UPDATE tasks SET data=?, generator=?, subtopic_id=? WHERE id=?",
            (json.dumps(t.as_dict()), gid, gid, v["current"]["id"]))
    return v["id"], v["current"]["id"], t


def test_lines_do_not_count_as_attempt(mw):
    sid, tid, t = put_task(mw)
    pub = mw.session_view(sid)["current"]
    assert pub["lines"]["start"] == t.lines["start"] and pub["lines"]["vars"] == ["x"] and pub["work"] is None
    r = mw.check_lines(tid, ["x = 999"])
    assert r["status"] == "final_open"
    assert mw.session_view(sid)["current"]["attempts"] == 0


def test_lines_are_saved_and_marked_after_wrong_answer(mw):
    sid, tid, t = put_task(mw)
    start = rechenweg._plain(t.lines["start"])
    r = mw.answer(tid, {"text": "999", "lines": [start, "x = 999", ""]}, 1)
    w = r["task"]["work"]
    assert w["n"] == 1 and w["lines"] == [start, "x = 999"] and w["bad"] == 1
    assert mw.check_lines(tid, ["x = 999"])["status"] == "wrong"   # nach dem ersten Versuch wird auch das Ergebnis geprüft
    # der Rechenweg allein macht eine Antwort nicht richtig und nicht falsch
    r = mw.answer(tid, {**t.sample, "lines": ["Unsinn"]}, 2)
    assert r["result"]["correct"] and r["task"]["work"]["status"] == "unreadable"
    assert mw.session_view(sid, reveal=True)["tasks"][0]["work"]["lines"] == ["Unsinn"]
    with pytest.raises(MathError):
        mw.check_lines(tid, ["x = 1"])


def test_long_way_is_not_too_long(mw):
    _, tid, t = put_task(mw)
    r = mw.answer(tid, {**t.sample, "lines": [rechenweg._plain(t.lines["start"]) + " | - 1000000000000000000000000"] * 12}, 1)
    assert r["result"]["correct"]


def test_other_tasks_ignore_lines(mw):
    v = mw.start_today("Mia")
    tid = v["current"]["id"]
    t = generate("mult.gross" if "mult.gross" in REGISTRY else next(iter(REGISTRY)), random.Random(1), 1)
    mw.db.x("UPDATE tasks SET data=? WHERE id=?", (json.dumps(t.as_dict()), tid))
    assert mw.session_view(v["id"])["current"]["lines"] is None
    with pytest.raises(MathError):
        mw.check_lines(tid, ["1"])
    mw.answer(tid, {**t.sample, "lines": ["1"]}, 1)
    assert "lines" not in json.loads(mw.db.one("SELECT answer FROM attempts WHERE task_id=?", (tid,))["answer"])


def test_probe_gives_no_feedback(mw):
    s = mw.start_probe(mw.probe_topics()[0]["id"], "Mia")
    v = mw.session_view(s["session_id"])
    tid = v["current"]["id"]
    t = generate("gl.einfach", random.Random(3), 1)
    mw.db.x("UPDATE tasks SET data=? WHERE id=?", (json.dumps(t.as_dict()), tid))
    with pytest.raises(MathError):
        mw.check_lines(tid, ["x = 1"])
    mw.answer(tid, {"text": "999", "lines": ["x = 999"]}, 1)
    assert all(x["work"] is None for x in mw.session_view(s["session_id"])["tasks"])


# ---------------------------------------------------------------- Aufgabe stimmt nicht

def test_report_math(mw, ha):
    v = mw.start_today("Mia")
    tid = v["current"]["id"]
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (tid,))["data"])
    mw.answer(tid, wrong_answer(data), 1)
    out = meldungen.report(mw, "mathe", tid, "richtig", "  Ich  komme auf was anderes ")
    assert out == {"ok": True}   # dem Kind wird keine Lösung verraten
    ev = [d for n, d in ha.events if n.endswith("aufgabe_gemeldet")]
    assert len(ev) == 1 and ev[0]["fach"] == "mathe" and "solution" not in ev[0]
    meldungen.report(mw, "mathe", tid, "unklar", "")
    lst = meldungen.listing(mw)["open"]
    assert len(lst) == 1 and lst[0]["reason"] == "unklar" and lst[0]["prompt"] == data["prompt"]
    assert lst[0]["given"] and lst[0]["solution"] == data["solution"] and not lst[0]["can_lock"]
    assert len([1 for n, _ in ha.events if n.endswith("aufgabe_gemeldet")]) == 1
    before = mw.db.one("SELECT * FROM tasks WHERE id=?", (tid,))
    with pytest.raises(MathError):
        meldungen.resolve(mw, lst[0]["id"], True, True, "Tom")
    d = meldungen.resolve(mw, lst[0]["id"], False, False, "Tom")
    assert not d["open"] and d["done"][0]["status"] == "ok" and meldungen.open_count(mw) == 0
    assert tuple(before) == tuple(mw.db.one("SELECT * FROM tasks WHERE id=?", (tid,)))
    for call in (lambda: meldungen.report(mw, "mathe", tid, "richtig", ""), lambda: meldungen.resolve(mw, lst[0]["id"], True, False, "Tom")):
        with pytest.raises(MathError):
            call()


def test_report_rejects_nonsense(mw):
    v = mw.start_today("Mia")
    for args in (("mathe", v["current"]["id"], "quatsch", ""), ("mathe", 99999, "anders", ""), ("fach", 99999, "anders", "")):
        with pytest.raises(MathError):
            meldungen.report(mw, *args)


def test_report_limit_per_day(mw, monkeypatch):
    monkeypatch.setattr(meldungen, "MAX_PER_DAY", 2)
    ids = [t["id"] for t in mw.session_view(mw.start_today("Mia")["id"])["tasks"]]
    for i in ids[:2]:
        meldungen.report(mw, "mathe", i, "anders", "")
    meldungen.report(mw, "mathe", ids[0], "anders", "Ergänzung geht noch")
    with pytest.raises(MathError):
        meldungen.report(mw, "mathe", ids[2], "anders", "")


def start_fach(mw, subject="biologie"):
    katalog.sync(mw)
    top = mw.db.one("SELECT id FROM subject_topics WHERE subject_id=? ORDER BY sort", (subject,))["id"]
    mw.db.x("UPDATE subjects SET enabled=1 WHERE id=?", (subject,))
    mw.db.x("UPDATE subject_topics SET enabled=1 WHERE subject_id=? AND id=?", (subject, top))
    from mathewelt import lernwelt
    lernwelt.set_plan(mw, {subject: [{"count": 5}] * 5}, "sofort", "Tom")
    return top, katalog.start(mw, subject, "Mia")


def test_report_fach_and_lock(mw):
    top, s = start_fach(mw)
    tid = s["tasks"][0]["id"]
    meldungen.report(mw, "fach", tid, "bild", "Bild fehlt")
    r = meldungen.listing(mw)["open"][0]
    assert r["subject_id"] == "biologie" and r["can_lock"] and not r["locked"]
    d = meldungen.resolve(mw, r["id"], True, True, "Tom")
    assert d["done"][0]["locked"] and d["done"][0]["status"] == "bad"
    assert mw.db.one("SELECT locked FROM task_bank WHERE id=?", (r["source"],))["locked"] == 1


def test_given_text_per_format():
    f = meldungen._given_text
    assert f("mc", {"options": ["a", "b"]}, 1) == "b"
    assert f("multi", {"options": ["a", "b", "c"]}, [0, 2]) == "a, c"
    assert f("tf", {}, False) == "falsch" and f("short", {}, None) == ""
    assert f("match", {"lefts": ["L"], "rights": ["R", "S"]}, {"0": 1}) == "L → S"
    assert f("order", {"items": ["x", "y"]}, [1, 0]) == "y → x" and f("mc", {}, "kaputt") == "kaputt"


# ---------------------------------------------------------------- Arbeitsblatt

def test_sheet_math_all_topics(mw):
    opts = arbeitsblatt.options(mw)["subjects"]
    assert opts[0]["id"] == "mathe" and len(opts) > 5
    for t in opts[0]["topics"]:
        for level in (1, 2, 3):
            d = arbeitsblatt.build(mw, "mathe", t["id"], None, level, 12, random.Random(level))
            assert 1 <= len(d["tasks"]) <= 12 and len({x["prompt"] for x in d["tasks"]}) == len(d["tasks"])
            assert all(x["solution"] and x["input"] in ("number", "remainder", "compare", "expr", "set") for x in d["tasks"])


def test_sheet_subtopic_and_no_trace(mw):
    count = lambda: [mw.db.one(f"SELECT COUNT(*) c FROM {t}")["c"] for t in ("sessions", "tasks", "star_ledger", "review_items")]  # noqa: E731
    before = count()
    d = arbeitsblatt.build(mw, "mathe", "gleichungen", "gl.klammern", 2, 30)
    assert len(d["tasks"]) == 30 and {x["topic"] for x in d["tasks"]} == {"Gleichungen mit Klammern"}
    assert count() == before


def test_sheet_every_catalog_topic(mw):
    """Jedes Thema lässt sich drucken, die Lösung passt zur gemischten Reihenfolge auf dem Blatt."""
    seen = set()
    for s in arbeitsblatt.options(mw)["subjects"][1:]:
        for t in s["topics"]:
            for x in arbeitsblatt.build(mw, s["id"], t["id"], None, None, 30, random.Random(2))["tasks"]:
                seen.add(x["format"])
                assert x["solution"], x
                assert "order" not in x
                if x["format"] == "mc":
                    i = "abcdefghij".index(x["solution"][0])
                    assert x["solution"][3:] == x["options"][i]
    assert {"mc", "multi", "tf", "short", "cloze", "match", "order"} <= seen


def test_sheet_letters():
    data = {"q": "?", "pairs": [["1", "eins"], ["2", "zwei"]]}
    assert arbeitsblatt._solution("match", data, {"rights": ["zwei", "eins"]}) == "1 → b, 2 → a"
    data = {"q": "?", "items": ["A", "B", "C"]}
    assert arbeitsblatt._solution("order", data, {"items": ["C", "A", "B"]}).endswith("3, 1, 2")
    data = {"q": "?", "options": ["w", "x", "y"], "answer": [0, 2]}
    assert arbeitsblatt._solution("multi", data, {"options": ["y", "x", "w"]}) == "a) y, c) w"


@pytest.mark.parametrize("kw", [{"count": 0}, {"count": 31}, {"count": "x"}, {"level": 9}, {"topic": "gibtsnicht"}, {"subject": "gibtsnicht"}])
def test_sheet_rejects(mw, kw):
    a = {"subject": "mathe", "topic": "gleichungen", "subtopic": None, "level": 2, "count": 5, **kw}
    with pytest.raises(MathError):
        arbeitsblatt.build(mw, a["subject"], a["topic"], a["subtopic"], a["level"], a["count"])


# ---------------------------------------------------------------- Rechte

def test_child_cannot_open_parent_pages(schultag, tmp_path, monkeypatch):
    from fastapi.testclient import TestClient
    from mathewelt import app as appmod, auth
    pid, cid = "a1" * 16, "c3" * 16
    (tmp_path / "options.json").write_text(json.dumps({"parent_users": [pid], "child_user": cid}))
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    child, parent = {"X-Remote-User-Id": cid}, {"X-Remote-User-Id": pid}
    with TestClient(appmod.app) as c:
        for method, path in (("get", "arbeitsblatt"), ("post", "arbeitsblatt"), ("get", "meldungen"), ("post", "meldungen/1")):
            kw = {"json": {}} if method == "post" else {}
            assert getattr(c, method)(f"/api/parent/{path}", headers=child, **kw).status_code == 403
        body = {"subject": "mathe", "topic": "gleichungen", "level": 1, "count": 3}
        assert len(c.post("/api/parent/arbeitsblatt", headers=parent, json=body).json()["tasks"]) == 3
        assert c.get("/api/parent/meldungen", headers=parent).json() == {"open": [], "done": []}
        sid = c.post("/api/child/start", headers=child).json()["id"]
        tid = c.get(f"/api/child/session/{sid}", headers=child).json()["current"]["id"]
        assert c.post(f"/api/child/melden/mathe/{tid}", headers=child, json={"reason": "anders"}).json() == {"ok": True}
        assert c.post(f"/api/child/melden/quatsch/{tid}", headers=child, json={"reason": "anders"}).status_code == 404
        assert c.get("/api/parent/overview", headers=parent).json()["meldungen"] == 1


def test_parse_guard_keeps_normal_powers():
    assert parse_term("(2x+7)^2") and run({"kind": "term", "start": "(2x + 7)²"}, ["4x²+14x+14x+49", "4x²+28x+49"])["status"] == "complete"
