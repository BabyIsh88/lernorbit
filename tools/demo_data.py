"""Erzeugt eine Vorschau-Datenbank mit einer Beispielwoche (nur für die lokale Vorschau).

Aufruf: python tools/demo_data.py <ordner>
Legt <ordner>/mathewelt.sqlite an: Einstufung erledigt, Mo-Do der Woche ab 2.11.2026
bearbeitet (eine Serie mit Fehlern, eine ohne Stern), Freitag offen.
"""
import json
import random
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "mathewelt" / "backend"))

from mathewelt.clock import TZ, FixedClock  # noqa: E402
from mathewelt.db import Database  # noqa: E402
from mathewelt.mathcore import run_selftests  # noqa: E402
from mathewelt.service import Mathewelt  # noqa: E402


def wrong(task):
    a = task["answer"]
    if a["type"] == "number":
        from fractions import Fraction
        return {"text": str(Fraction(a["value"]) + 7)}
    if a["type"] == "remainder":
        return {"q": str(a["q"] + 1), "r": "0"}
    if a["type"] != "compare":  # Terme, Zahlenstrahl, Punkte, Winkel
        return {"text": "999", "tick": 0, "points": {}, "deg": 1}
    return {"choice": {"<": ">", ">": "=", "=": "<"}[a["value"]]}


def work(mw, sid, p_right):
    while True:
        cur = mw.session_view(sid)["current"]
        if not cur:
            return
        data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
        tries = 0
        while cur["status"] != "done":
            tries += 1
            ok = random.random() < (p_right if tries == 1 else 0.7)
            r = mw.answer(cur["id"], data["sample"] if ok else wrong(data), cur["attempts"] + 1)
            cur = r["task"]


def main(folder: str):
    random.seed(7)
    run_selftests(samples=5)
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    db_file = out / "mathewelt.sqlite"
    if db_file.exists():
        db_file.unlink()
    clock = FixedClock(datetime(2026, 11, 2, 15, 0, tzinfo=TZ))
    mw = Mathewelt(Database(db_file), clock, None)
    v = mw.start_today("demo")          # Einstufungstest
    work(mw, v["id"], 0.75)
    for day, p in [(2, 0.85), (3, 0.9), (4, 0.6), (5, 0.92)]:
        clock.set(datetime(2026, 11, day, 16, 0, tzinfo=TZ))
        v = mw.start_today("demo")
        work(mw, v["id"], p)
    print("Vorschau-Datenbank:", db_file)
    print(json.dumps(mw.stars_summary(), ensure_ascii=False, default=str)[:300])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "demo-data")
