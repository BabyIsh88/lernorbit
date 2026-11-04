"""Blitzrunde Einmaleins: freiwillig, auf Zeit, ohne Sterne.

Die Zeit läuft auf dem Server (``ends_at``). Antworten nach Ablauf werden nicht
mehr gezählt. Blitzrunden liegen in eigenen Tabellen und fließen bewusst nicht
in Sterne, Schwierigkeitsanpassung, Wiederholungssperre oder Themenstatistik ein.
"""

from __future__ import annotations

import json
from datetime import date, datetime, timedelta

from .mathcore import check, generate

GENERATOR = "mult.einmaleins"
ITEMS = 120          # mehr, als in 60 Sekunden zu schaffen sind
GRACE_SECONDS = 2    # Netzwerk-Verzögerung beim letzten Tipp
SECONDS_CHOICES = (30, 60, 90, 120)


class BlitzError(Exception):
    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.message = message
        self.status = status


def _parse(ts: str) -> datetime:
    return datetime.fromisoformat(ts)


class Blitz:
    def __init__(self, mw):
        self.mw = mw
        self.db = mw.db

    # ------------------------------------------------------------ Hilfen

    def _seconds(self) -> int:
        s = int(self.mw.settings.get("blitz_seconds", 60))
        return s if s in SECONDS_CHOICES else 60

    def _levels(self) -> tuple[int, ...]:
        mode = self.mw.settings.get("blitz_levels", "klein")
        return {"klein": (1, 1, 1, 2), "gross": (1, 2, 3)}.get(mode, (1, 1, 1, 2))

    def best(self) -> dict | None:
        row = self.db.one("SELECT * FROM blitz_rounds WHERE status='done' AND seconds=? "
                          "ORDER BY correct DESC, wrong ASC, id ASC LIMIT 1", (self._seconds(),))
        return self._summary(row) if row else None

    def _summary(self, r) -> dict:
        return {"id": r["id"], "day": r["day"], "seconds": r["seconds"], "status": r["status"],
                "correct": r["correct"], "wrong": r["wrong"], "record": bool(r["record"]),
                "started_at": r["started_at"]}

    def _expire(self, r) -> None:
        """Abgelaufene offene Runde abschließen."""
        if r["status"] == "open" and self.mw.clock.now() > _parse(r["ends_at"]) + timedelta(seconds=GRACE_SECONDS):
            self._finish(r["id"])

    def _finish(self, rid: int) -> None:
        with self.db.tx():
            r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
            if r["status"] == "done":
                return
            prev = self.db.one("SELECT MAX(correct) m FROM blitz_rounds WHERE status='done' AND seconds=?",
                               (r["seconds"],))["m"]
            record = r["correct"] > 0 and (prev is None or r["correct"] > prev)
            self.db.x("UPDATE blitz_rounds SET status='done', finished_at=?, record=? WHERE id=?",
                      (self.mw.clock.iso(), int(record), rid))

    # ------------------------------------------------------------ Ablauf

    def start(self) -> dict:
        now = self.mw.clock.now()
        with self.db.tx():
            for r in self.db.q("SELECT * FROM blitz_rounds WHERE status='open'"):
                self._expire(r)
            open_row = self.db.one("SELECT * FROM blitz_rounds WHERE status='open' ORDER BY id DESC LIMIT 1")
            if open_row:
                return self.view(open_row["id"])
            seconds = self._seconds()
            cur = self.db.x("INSERT INTO blitz_rounds(day,started_at,ends_at,seconds) VALUES(?,?,?,?)",
                            (now.date().isoformat(), now.isoformat(timespec="milliseconds"),
                             (now + timedelta(seconds=seconds)).isoformat(timespec="milliseconds"), seconds))
            rid = cur.lastrowid
            rng = self.mw._rng("blitz", rid, now.isoformat())
            levels = self._levels()
            seen: set[str] = set()
            pos = 0
            for _ in range(ITEMS * 4):
                if pos >= ITEMS:
                    break
                task = generate(GENERATOR, rng, rng.choice(levels))
                if task.signature in seen and len(seen) < 60:
                    continue
                seen.add(task.signature)
                self.db.x("INSERT INTO blitz_items(round_id,pos,data) VALUES(?,?,?)",
                          (rid, pos, json.dumps(task.as_dict(), ensure_ascii=False)))
                pos += 1
        return self.view(rid)

    def view(self, rid: int) -> dict:
        r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
        if not r:
            raise BlitzError("Blitzrunde nicht gefunden", 404)
        self._expire(r)
        r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
        now = self.mw.clock.now()
        left = max(0.0, (_parse(r["ends_at"]) - now).total_seconds())
        cur = None
        if r["status"] == "open":
            it = self.db.one("SELECT * FROM blitz_items WHERE round_id=? AND status IS NULL ORDER BY pos LIMIT 1",
                             (rid,))
            if it:
                d = json.loads(it["data"])
                cur = {"id": it["id"], "pos": it["pos"], "prompt": d["prompt"], "input": d["input"]}
            else:
                self._finish(rid)
                r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
        out = self._summary(r)
        out.update({"left": round(left, 1) if r["status"] == "open" else 0, "current": cur, "best": self.best()})
        if r["status"] == "done":
            wrong = self.db.q("SELECT data, given FROM blitz_items WHERE round_id=? AND status='wrong' ORDER BY pos",
                              (rid,))
            out["mistakes"] = [{"prompt": json.loads(w["data"])["prompt"], "given": w["given"],
                                "solution": json.loads(w["data"])["solution"]} for w in wrong]
        return out

    def answer(self, item_id: int, text: str) -> dict:
        it = self.db.one("SELECT * FROM blitz_items WHERE id=?", (item_id,))
        if not it:
            raise BlitzError("Aufgabe nicht gefunden", 404)
        rid = it["round_id"]
        r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
        self._expire(r)
        r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
        if r["status"] != "open" or it["status"] is not None:
            # Zeit um oder doppelt abgeschickt: nichts zählen
            return {"result": None, "round": self.view(rid)}
        d = json.loads(it["data"])
        res = check(d["answer"], {"text": text})
        if res.status == "invalid":
            return {"result": {"status": "invalid", "message": res.message}, "round": self.view(rid)}
        ok = res.status == "correct"
        with self.db.tx():
            cur = self.db.x("UPDATE blitz_items SET given=?, status=?, answered_at=? WHERE id=? AND status IS NULL",
                            (text, "correct" if ok else "wrong", self.mw.clock.iso(), item_id))
            if cur.rowcount:
                self.db.x(f"UPDATE blitz_rounds SET {'correct' if ok else 'wrong'}={'correct' if ok else 'wrong'}+1 "
                          "WHERE id=?", (rid,))  # noqa: S608 - feste Spaltennamen
        return {"result": {"status": "correct" if ok else "wrong", "solution": None if ok else d["solution"]},
                "round": self.view(rid)}

    def finish(self, rid: int) -> dict:
        r = self.db.one("SELECT * FROM blitz_rounds WHERE id=?", (rid,))
        if not r:
            raise BlitzError("Blitzrunde nicht gefunden", 404)
        self._finish(rid)  # auch vorzeitig: zählt, wie es ist
        from . import badges
        out = self.view(rid)
        out["badges_new"] = badges.award_new(self.mw)
        return out

    # ------------------------------------------------------------ Auswertung

    def history(self, limit: int = 30) -> dict:
        for r in self.db.q("SELECT * FROM blitz_rounds WHERE status='open'"):
            self._expire(r)
        rows = self.db.q("SELECT * FROM blitz_rounds WHERE status='done' ORDER BY id DESC LIMIT ?", (limit,))
        weeks: dict[str, dict] = {}
        for r in self.db.q("SELECT day, correct FROM blitz_rounds WHERE status='done' AND seconds=? ORDER BY day",
                           (self._seconds(),)):
            d = date.fromisoformat(r["day"])
            mon = (d - timedelta(days=d.weekday())).isoformat()
            w = weeks.setdefault(mon, {"first_day": mon, "n": 0, "best": 0, "sum": 0})
            w["n"] += 1
            w["best"] = max(w["best"], r["correct"])
            w["sum"] += r["correct"]
        week_list = [{"first_day": w["first_day"], "n": w["n"], "best": w["best"], "avg": round(w["sum"] / w["n"], 1)}
                     for w in sorted(weeks.values(), key=lambda x: x["first_day"], reverse=True)[:8]]
        return {"rounds": [self._summary(r) for r in rows], "best": self.best(), "seconds": self._seconds(),
                "levels": self.mw.settings.get("blitz_levels", "klein"),
                "weeks": week_list}
