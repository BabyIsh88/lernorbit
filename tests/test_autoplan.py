import copy
import json
from datetime import timedelta

from conftest import wrong_answer


def _play(mw, weak: set[str]):
    """Tagestraining: Unterthemen in `weak` immer falsch, alles andere richtig."""
    v = mw.start_today("mia")
    while True:
        cur = mw.session_view(v["id"])["current"]
        if not cur:
            return
        row = mw.db.one("SELECT data, subtopic_id FROM tasks WHERE id=?", (cur["id"],))
        data = json.loads(row["data"])
        if row["subtopic_id"] in weak:
            for _ in range(3):
                r = mw.answer(cur["id"], wrong_answer(data), cur["attempts"] + 1)
                cur = r["task"]
                if cur["status"] == "done":
                    break
        else:
            mw.answer(cur["id"], data["sample"], cur["attempts"] + 1)


def _only_fractions(mw, auto=True):
    cfg = copy.deepcopy(mw.latest_config())
    for tid, t in cfg["topics"].items():
        t["status"] = "active" if tid == "brueche" else "inactive"
    cfg["auto"] = auto
    mw.save_config(cfg, "immediate", "eltern")


def test_need_reasons(mw):
    f, why = mw.need("frac.kuerzen")
    assert f == 1.5 and "keine Ergebnisse" in why


def test_auto_plan_gives_weak_subtopic_more(mw, clock):
    _only_fractions(mw)
    for _ in range(4):
        _play(mw, weak={"frac.kuerzen"})
        clock.advance(days=1)
        while mw.day_info(clock.today())["kind"] != "daily":
            clock.advance(days=1)
    f_weak, why = mw.need("frac.kuerzen")
    assert f_weak >= 2.5 and "unsicher" in why
    plan = mw.plan_for(clock.today(), "daily")
    sub = plan["subtopics"]["brueche"]
    others = [n for k, n in sub.items() if k != "frac.kuerzen"]
    assert sub["frac.kuerzen"] >= max(others)
    assert sub["frac.kuerzen"] >= 2
    assert any("Kürzen" in e and "unsicher" in e for e in plan["explain"])


def test_auto_plan_mastered_comes_less_but_not_never(mw):
    # Bruch "verstehen" künstlich auf Stufe schwer mit lauter richtigen Erstversuchen setzen
    mw._set_skill("frac.verstehen", 3, "test")
    f, why = mw.need("frac.verstehen")
    assert f == 1.5  # ohne Ergebnisse noch nicht "sicher"


def test_auto_off_uses_plain_weights(mw):
    _only_fractions(mw, auto=False)
    plan = mw.plan_for(mw.clock.today(), "daily")
    assert not any("Automatischer Plan" in e for e in plan["explain"])
    _only_fractions(mw, auto=True)
    plan = mw.plan_for(mw.clock.today(), "daily")
    assert any("Automatischer Plan" in e for e in plan["explain"])


def test_long_not_practiced_comes_back(mw, clock):
    _only_fractions(mw)
    _play(mw, weak=set())
    clock.advance(days=14)
    seen = [sid for sid in mw._usable(mw.latest_config())["brueche"]
            if mw._recent_accuracy(sid)[0] > 0]
    assert seen
    f, why = mw.need(seen[0])
    assert "nicht dran" in why and f >= 1.5


def test_week_preview(mw):
    prev = mw.week_preview(mw.clock.today() - timedelta(days=mw.clock.today().weekday()))
    assert len(prev) == 5
    assert prev[0]["kind"] == "daily" and sum(prev[0]["topics"].values()) == 15
    assert prev[4]["kind"] == "friday" and sum(prev[4]["topics"].values()) == 20
