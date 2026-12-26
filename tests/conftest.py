import sys
from datetime import datetime
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mathewelt" / "backend"))

from mathewelt.clock import TZ, FixedClock  # noqa: E402
from mathewelt.db import Database  # noqa: E402
from mathewelt.mathcore import run_selftests  # noqa: E402
from mathewelt.service import Mathewelt  # noqa: E402

run_selftests(samples=10)


class FakeHA:
    def __init__(self):
        self.states = {}
        self.events = []
        self.set = {}

    def get_state(self, entity):
        return self.states.get(entity)

    def set_state(self, entity, state, attributes):
        self.set[entity] = (state, attributes)

    def fire_event(self, name, data):
        self.events.append((name, data))


@pytest.fixture
def clock():
    # Montag, 9. November 2026, 15 Uhr
    return FixedClock(datetime(2026, 11, 9, 15, 0, tzinfo=TZ))


@pytest.fixture
def ha():
    return FakeHA()


@pytest.fixture
def schultag(monkeypatch):
    """Tests über die API: fester Montag, sonst schlagen sie am Wochenende und in den Ferien fehl (lernfrei)."""
    from mathewelt import app as appmod
    monkeypatch.setattr(appmod, "Clock", lambda: FixedClock(datetime(2026, 11, 9, 15, 0, tzinfo=TZ)))


@pytest.fixture
def mw(tmp_path, clock, ha):
    db = Database(tmp_path / "test.sqlite")
    m = Mathewelt(db, clock, ha)
    m.db.set_meta("placement_required", False)
    # Ältere Tests prüfen feste Aufgabenzahlen aus dem Lernplan; die automatische Zahl (0.1.25) testet test_auto_anzahl.py
    # 0.1.33: Mathe-Lehrstoff automatisch aus dem Klassenbuch testet test_0133.py; ältere Tests prüfen den Wochenvorschlag
    m.db.set_meta("settings", {"fach_anzahl_auto": False, "mathe_anzahl_auto": False, "klassenbuch_mathe_auto": False})
    return m


def solve(mw, session_id, correct=True, wrong_first=False):
    """Bearbeitet alle offenen Aufgaben einer Serie."""
    import json
    while True:
        v = mw.session_view(session_id)
        cur = v["current"]
        if not cur:
            return v
        row = mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))
        sample = json.loads(row["data"])["sample"]
        if not correct or wrong_first:
            bad = wrong_answer(json.loads(row["data"]))
            for _ in range(3 if not correct else 1):
                r = mw.answer(cur["id"], bad, cur["attempts"] + 1)
                cur = r["task"]
                if cur["status"] == "done":
                    break
            if not correct:
                continue
        mw.answer(cur["id"], sample, cur["attempts"] + 1)


def wrong_answer(task):
    from fractions import Fraction
    a = task["answer"]
    if a["type"] == "number":
        from fractions import Fraction
        return {"text": str(Fraction(a["value"]) + 1001).replace("/", "/")}
    if a["type"] == "remainder":
        return {"q": str(a["q"] + 1), "r": "0"}
    if a["type"] == "set":
        return {"text": "; ".join(str(9990 + i) for i in range(max(1, len(a["values"]))))}
    if a["type"] == "expr":
        return {"text": "999"}
    if a["type"] == "numberline":  # 0.1.37: anderer Teilstrich
        want = int((Fraction(a["value"]) - Fraction(a["min"])) / Fraction(a["step"]))
        return {"tick": 0 if want else int(a["ticks"])}
    if a["type"] == "points":
        return {"points": {k: [v[0] + 7, v[1] + 9] for k, v in a["points"].items()}}
    if a["type"] == "angle":
        return {"deg": 90 if abs(int(Fraction(a["value"])) - 90) > 10 else 30}
    return {"choice": {"<": ">", ">": "=", "=": "<"}[a["value"]]}
