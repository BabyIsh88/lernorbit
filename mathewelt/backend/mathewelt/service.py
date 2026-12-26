"""Fachlogik der Mathewelt.

Alle Regeln aus den Projektanweisungen sind hier umgesetzt und durch
Tests abgesichert (``tests/``). Die API-Schicht (``app.py``) prüft nur
die Rolle und reicht an diese Klasse weiter.
"""

from __future__ import annotations

import copy
import hashlib
import json
import random
import re
import secrets
import sqlite3
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from fractions import Fraction as F

from .clock import Clock, iso_week, parse_week, week_monday
from .db import Database
from .subjects import MATH
from .mathcore import DEFAULT_ACTIVE, SCHOOL_GRADES, generator_fits_grade, LEVEL_NAMES, REGISTRY, TOPICS, check, generate, topics_for_grade
from .mathcore import rechenweg
from . import badges as abzeichen
from . import ferien
from . import review as fehlerheft
from .planner import allocate

# Eine angefangene Serie darf nach Mitternacht noch so viele Stunden fertig gemacht werden.
CARRY_OVER_HOURS = 1

WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
STARS_PER_REWARD = 5
MAX_ATTEMPTS = 3
PROBE_MINUTES = 20  # Probe-Klassenarbeit: Zeit
PROBE_COUNT = 10    # Probe-Klassenarbeit: Aufgaben (3 leicht, 4 mittel, 3 schwer)
PROBE_GRACE_SECONDS = 30  # Antworten kurz nach Ablauf zählen noch (Netz, letzter Tipp)
PAUSE_SECONDS = 600  # längere Lücken zählen als Pause
ETAPPE_PAUSE_SECONDS = 120  # 0.1.36: kurze Pause zwischen zwei Etappen des Tagestrainings
ETAPPE_MIN_TASKS = 8  # 0.1.36: kürzere Tagestrainings werden nicht in Etappen geteilt

def first_name(name: str) -> str:
    """Erstes Wort des Anzeigenamens, z. B. "Mia Muster" -> "Mia"."""
    parts = (name or "").strip().split()
    return parts[0][:40] if parts else ""


def genitive(name: str) -> str:
    """Deutscher Genitiv eines Vornamens: Mia -> Mias, Max -> Max'."""
    if not name:
        return ""
    return name + ("’" if name[-1].lower() in "sßxz" else "s")


DEFAULT_SETTINGS = {
    "daily_count": 15,
    "friday_count": 20,
    "placement_count": 12,
    "daily_success_min": 12,
    "friday_star_min": 16,
    "holidays_free": True,
    "holiday_entities": [],
    "workday_entity": "",
    "klassenbuch_faecher_auto": True,  # 0.1.47: Fächer aus dem EduPage-Stundenplan selbst einschalten
    "klassenbuch_auto": False,  # 0.1.12: Themen aus dem EduPage-Klassenbuch selbst freischalten
    "klassenbuch_gewichtung": True,  # 0.1.17: was zuletzt im Unterricht war, kommt öfter (außer Mathe)
    "klassenbuch_mathe_taeglich": False,
    "klassenbuch_mathe_auto": True,  # 0.1.33: Mathe-Lehrstoff täglich automatisch aus dem Klassenbuch  # 0.1.23: Mathe-Vorschlag auch unter der Woche, sobald neuer Stoff dazukommt
    "fach_anzahl_auto": True,  # 0.1.25: Aufgabenzahl der freiwilligen Fächer nach Lernstand
    "mathe_anzahl_auto": True,  # 0.1.26: Mathe Mo–Do: Aufgabenzahl nach Lernstand, höchstens etwa 30 Minuten
    "lehrstoff_entity": "",  # z. B. input_text.mathewelt_lehrstoff: Lehrstoff der Woche aus Home Assistant
    "reward_name": "Belohnungstag",
    "eltern_wort": "",  # 0.1.20: z. B. „Mama oder Papa“ statt „deine Eltern“ (leer = deine Eltern)
    "ha_praefix": "",  # 0.1.20: z. B. „mia“ → sensor.mia_lernwelt_heute, Ereignisse mia_mathewelt_* (leer = ohne)
    "dedupe_days": 60,
    "blitz_seconds": 60,
    "blitz_levels": "klein",
    "names": {},
    "child_grade": None,
    "review_previous": False,
    "lehrstoff_anteil": 25,  # 0.1.32: so viel Prozent des Tagestrainings kommen fest aus dem Lehrstoff der Woche (0 = aus)
    "etappen": 3,  # 0.1.36: Mathe-Tagestraining in so viele Etappen teilen (0 = aus)
    "review_per_day": 4,  # Fehlerheft (0.1.31: 4 statt 3): höchstens so viele Wiederholungen pro Tagestraining (0 = aus)
    "ferien_fitness": True,  # 0.1.37: freiwillige Ferien-Fitness an Ferientagen Mo–Fr (ohne Stern, mit Abzeichen)
    "ferien_einstimmen": 2,  # 0.1.51: so viele letzte Ferientage (Mo–Fr) sind wieder normale Lerntage (0 = aus)
    "ferien_minuten": 10,  # 0.1.37: so lange etwa (5, 10 oder 15 Minuten)
}

ERROR_LABELS = {
    "wrong": "Rechenfehler",
    "sign": "Vorzeichen vertauscht",
    "decimal_shift": "Komma an falscher Stelle",
    "not_reduced": "nicht vollständig gekürzt",
    "want_fraction": "falsche Form (Bruch verlangt)",
    "want_mixed": "falsche Form (gemischte Zahl verlangt)",
    "want_decimal": "falsche Form (Dezimalzahl verlangt)",
    "wrong_denominator": "falscher Nenner beim Erweitern",
    "added_denominators": "Nenner addiert",
    "subtracted_denominators": "Nenner subtrahiert",
    "multiplied": "beim Teilen malgenommen",
    "remainder_wrong": "Rest falsch",
    "remainder_too_big": "Rest zu groß",
    "not_rounded": "nicht gerundet",
    "not_simplified": "Term nicht ganz zusammengefasst",
    "not_factored": "nicht als Produkt geschrieben",
    "order": "Reihenfolge vertauscht (x und y)",
    "missing": "nicht alle Lösungen angegeben",
    "swapped_digits": "Zahlendreher",
    "off_by_one": "um 1 daneben",
    "first_only": "nur das erste Glied malgenommen",
    "minus_klammer": "Minus vor der Klammer nicht auf alle Glieder angewendet",
    "two_products": "bei zwei Klammern nur zwei statt vier Produkte",
    "sign_term": "Vorzeichenfehler in einem Glied",
    "power": "Hochzahl falsch (x statt x²)",
    "missing_term": "ein Glied vergessen",
    # 0.1.37: Ziehen und Setzen
    "xy_swapped": "x und y vertauscht",
    "partly": "nur ein Teil der Punkte richtig",
    "wrong_scale": "falsche Skala am Geodreieck",
    "reflex_inner": "Winkel auf der falschen Seite gemessen",
    "frac_flipped": "Zähler und Nenner vertauscht",
    # 0.1.55: Gleichungswaage
    "not_divided": "am Ende nicht geteilt",
    "not_removed": "Zahl beim x nicht zuerst weggenommen",
}

# Was hinter einem Fehler meistens steckt und wie man zu Hause helfen kann (Elternübersicht)
ERROR_TIPS = {
    "wrong": "Kein typisches Muster erkannt, meist ein Rechen- oder Flüchtigkeitsfehler. Schaut euch die Beispiele an.",
    "sign": "Das Ergebnis stimmt bis aufs Vorzeichen. Regel üben: Minus mal Minus ergibt Plus.",
    "sign_term": "Ein einzelnes Vorzeichen kippt, meist beim Malnehmen mit einer negativen Zahl. Jedes Teilprodukt einzeln mit Vorzeichen aufschreiben lassen.",
    "decimal_shift": "Ziffern richtig, Komma an der falschen Stelle. Vorher überschlagen lassen: Wie groß ungefähr?",
    "swapped_digits": "Ziffern vertauscht, oft beim Abschreiben aus dem Heft oder beim Eintippen. Ergebnis laut vorlesen lassen.",
    "off_by_one": "Knapp daneben, häufig ein vergessener Übertrag oder verzählt. Den letzten Schritt gemeinsam nachrechnen.",
    "not_reduced": "Rechnung richtig, nur nicht fertig gekürzt. Am Ende immer fragen: Geht noch Kürzen?",
    "not_rounded": "Richtig gerechnet, aber zu viele Nachkommastellen. Auf die Rundungsangabe in der Aufgabe achten.",
    "not_simplified": "Term richtig, aber noch nicht ganz zusammengefasst.",
    "first_only": "Nur das erste Glied in der Klammer wurde malgenommen. Mit Bögen vom Faktor zu jedem Glied einzeichnen lassen.",
    "minus_klammer": "Das Minus vor der Klammer wurde nur beim ersten Glied beachtet. Merksatz: Minus vor der Klammer dreht alle Vorzeichen um.",
    "two_products": "Bei (a + b)(c + d) nur vorne mal vorne und hinten mal hinten gerechnet. Es sind vier Produkte.",
    "power": "x · x als 2x oder x statt x² gerechnet. Kurz wiederholen: x · x = x².",
    "missing_term": "Ein Glied fehlt im Ergebnis, meist beim Zusammenfassen verloren gegangen.",
    "added_denominators": "Nenner addiert statt gleichnamig gemacht. Bruchstreifen helfen beim Verständnis.",
    "subtracted_denominators": "Nenner subtrahiert statt gleichnamig gemacht. Bruchstreifen helfen beim Verständnis.",
    "remainder_too_big": "Der Rest war größer als der Teiler, also passt die Zahl noch einmal mehr hinein.",
    "xy_swapped": "x und y vertauscht. Merksatz: erst in den Flur (x, waagerecht), dann die Treppe hoch (y).",
    "partly": "Einige Punkte stimmen, andere nicht. Gemeinsam Punkt für Punkt nachzählen.",
    "wrong_scale": "Am Geodreieck an der falschen Skala abgelesen. Vor dem Ablesen fragen: spitz oder stumpf?",
    "reflex_inner": "Beim überstumpfen Winkel nur die andere Seite gemessen. Danach 360° minus diesen Wert rechnen.",
    "frac_flipped": "Zähler und Nenner vertauscht. Mit einer Pizza erklären: Nenner = Stücke insgesamt, Zähler = genommene Stücke.",
    "not_divided": "Richtig umgeformt, aber der letzte Schritt fehlt: aus 3x = 6 wird durch Teilen x = 2.",
    "not_removed": "Zu früh geteilt. Erst auf beiden Seiten die Zahl wegnehmen, die beim x steht, dann teilen.",
}

GRADES = [(19, "sehr gut"), (16, "gut"), (13, "befriedigend"), (10, "ausreichend"), (6, "mangelhaft"), (0, "ungenügend")]


APP_VERSION = "0.1.55"


class MathError(Exception):
    """Fachlicher Fehler mit verständlicher Meldung."""

    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.message = message
        self.status = status


def grade_for(correct: int, total: int = 20) -> str:
    scaled = correct if total == 20 else round(correct * 20 / max(total, 1))
    for threshold, name in GRADES:
        if scaled >= threshold:
            return name
    return "ungenügend"


def _j(x) -> str:
    return json.dumps(x, ensure_ascii=False)


def _blank(written: dict | None) -> dict | None:
    if not written or written.get("v") != 2:
        return None
    from .mathcore.written import blank_grid
    return blank_grid(written)


def _without_result(steps: list[str], written: dict | None, reveal: int | None = None) -> tuple[list[str], dict | None]:
    """Rechenweg bis vor das Ergebnis: alles ab dem Schritt, der das Ergebnis verrät, bleibt verborgen."""
    if written and written.get("v") == 2:
        from .mathcore.written import grid_upto
        keep = max(0, min(len(steps), written.get("reveal", len(steps) - 1)))
        if keep == 0:
            return [], None
        return steps[:keep], grid_upto(written, keep - 1)
    keep = max(0, len(steps) - 1)
    if reveal is not None:
        keep = max(0, min(keep, reveal))
    if not written or not written.get("upto"):
        return steps[:keep], None if written and keep == 0 else written
    # Älteres Raster (vor 0.6.4): Zeilen- statt Ziffernfortschritt
    qn = len(written.get("qcols") or [])
    # Beim Teilen steht das Ergebnis oben Ziffer für Ziffer: bis vor die letzte Ergebnisziffer zurückgehen
    while qn and keep > 0 and (written["upto"][keep - 1][1] or 0) >= qn:
        keep -= 1
    # Beim Malnehmen verraten die Teilschritte des Addierens jede Ergebnisziffer: nur die Anleitung zeigen
    while keep > 0 and steps[keep - 1].startswith("   "):
        keep -= 1
    upto = written["upto"][:keep]
    if not upto:
        return [], None
    rows_vis, q_vis = upto[-1]
    hidden_q = set((written.get("qcols") or [])[q_vis:]) if q_vis is not None else set()
    rows = []
    for ri, r in enumerate(written["rows"]):
        r = dict(r)
        if ri >= rows_vis:
            r["cells"] = [""] * len(r["cells"])
            r.pop("note", None)
        elif ri == 0 and hidden_q:
            r["cells"] = ["" if i in hidden_q else c for i, c in enumerate(r["cells"])]
        rows.append(r)
    return steps[:keep], {**written, "rows": rows, "upto": upto}


ANSWER_MAX = 400  # 0.1.38: Zeichen einer Antwort (Zahlen, Terme, Punkte); längere sind Unsinn


def _safe_check(spec: dict, payload) -> "CheckResult":
    """Antwort prüfen, ohne dass Unsinn (Riesenzahlen, tausend Klammern, falsches Format) die App stolpern lässt.

    Zu lange oder unlesbare Eingaben zählen nicht als Versuch, das Kind bekommt einen freundlichen Hinweis.
    """
    if not isinstance(payload, dict):
        payload = {}
    if len(_j(payload)) > ANSWER_MAX:
        raise MathError("Die Antwort ist zu lang. Schreib nur das Ergebnis hin.", 400)
    try:
        return check(spec, payload)
    except (ValueError, ArithmeticError, RecursionError, TypeError):
        raise MathError("Diese Eingabe kann ich nicht lesen. Schreib das Ergebnis bitte anders.", 400) from None


def _answer_text(ans: dict) -> str:
    """Eine gespeicherte Antwort als kurzer Text (Elternübersicht)."""
    if "text" in ans:
        return str(ans.get("text") or "")
    if "q" in ans:
        return f"{ans.get('q', '')} Rest {ans.get('r', '')}"
    if "tick" in ans:  # 0.1.37: Zahlenstrahl
        x = ans.get("x")
        try:
            x = str(F(str(x))).replace("-", "−") if x is not None else "?"
        except (ValueError, ZeroDivisionError):
            x = "?"
        return f"Punkt bei {x}"
    if isinstance(ans.get("points"), dict):
        return ", ".join(f"{k}({v[0]} | {v[1]})" for k, v in ans["points"].items()
                         if isinstance(v, (list, tuple)) and len(v) == 2)
    if "deg" in ans:
        return f"{ans['deg']}°"
    return str(ans.get("choice", ""))


def _work(data: dict, attempts: list[dict]) -> dict | None:
    """Rechenweg aus dem letzten Versuch, in dem einer dabei war, mit der ersten falschen Zeile."""
    if not data.get("lines"):
        return None
    for a in reversed(attempts):
        lines = a["answer"].get("lines")
        if lines:
            r = rechenweg.check_lines(data["lines"], data["answer"].get("form", "any"), lines, judge_final=True)
            return {"n": a["n"], "lines": lines, **{k: r[k] for k in ("status", "bad", "marks", "message")}}
    return None


def _board_solution(data: dict) -> dict | None:
    """Richtige Lösung für die Zeichnung (nur für fertige Aufgaben): Teilstrich, Punkte, Winkel oder Paketgewicht."""
    if not data.get("board"):
        return None
    a = data["answer"]
    if data["board"]["kind"] == "scale":
        return {"x": int(a["value"])}
    if a["type"] == "numberline":
        return {"tick": int((F(a["value"]) - F(a["min"])) / F(a["step"]))}
    if a["type"] == "points":
        return {"points": a["points"]}
    if a["type"] in ("angle", "number"):
        return {"deg": int(F(a["value"]))}
    return None


class Mathewelt:
    def __init__(self, db: Database, clock: Clock | None = None, ha=None):
        self.db = db
        self.clock = clock or Clock()
        self.ha = ha
        self._seed()

    # ================================================================ Grundlagen

    def _seed(self) -> None:
        with self.db.tx():
            if self.db.get_meta("salt") is None:
                self.db.set_meta("salt", secrets.token_hex(8))
            if self.db.get_meta("settings") is None:
                self.db.set_meta("settings", DEFAULT_SETTINGS)
            if self.db.get_meta("placement_required") is None:
                self.db.set_meta("placement_required", True)
            if self.db.get_meta("mig_0131_fehlerheft") is None:
                # 0.1.31: Fehlerheft 4 statt 3 Aufgaben pro Tag, wo noch der alte Standard steht
                st = self.db.get_meta("settings", {})
                if st.get("review_per_day", 3) == 3:
                    self.db.set_meta("settings", {**st, "review_per_day": 4})
                self.db.set_meta("mig_0131_fehlerheft", True)
            now = self.clock.iso()
            for sort, (tid, (name, desc, lo, _hi)) in enumerate(TOPICS.items()):
                self.db.x("INSERT OR IGNORE INTO topics(id,name,description,grade,builtin,sort,created_at) "
                          "VALUES(?,?,?,?,1,?,?)", (tid, name, desc, lo, sort, now))
                self.db.x("UPDATE topics SET grade=?, sort=? WHERE id=? AND builtin=1", (lo, sort, tid))
            for sort, info in enumerate(REGISTRY.values()):
                self.db.x("INSERT OR IGNORE INTO subtopics(id,topic_id,name,description,generator,builtin,sort,created_at) "
                          "VALUES(?,?,?,?,?,1,?,?)",
                          (info.id, info.topic, info.subtopic, info.description, info.id, sort, now))
            if not self.db.one("SELECT 1 FROM config_versions"):
                data = {"topics": {}}
                for tid in TOPICS:
                    subs = self.db.q("SELECT id FROM subtopics WHERE topic_id=?", (tid,))
                    st = "active" if tid in DEFAULT_ACTIVE else "inactive"
                    data["topics"][tid] = {"status": st, "weight": 1, "count": None, "difficulty": "auto",
                                           "subtopics": {s["id"]: {"status": st, "difficulty": "auto"} for s in subs}}
                data["friday"] = {"mode": "practiced", "weights": {}}
                self.db.x("INSERT INTO config_versions(effective_from,created_at,created_by,note,data) VALUES(?,?,?,?,?)",
                          ("2000-01-01", now, "system", "Startkonfiguration: je ein Drittel", _j(data)))
            # Neue eingebaute Generatoren nach einem Update: als inaktiv ergänzen, nie automatisch aktivieren
            # (in die heute gültige Konfiguration; von den Eltern geplante spätere Versionen werden nur ergänzt,
            # nicht vorgezogen)
            subs = self.db.q("SELECT id, topic_id FROM subtopics")

            def add_missing(cfg: dict) -> bool:
                changed = False
                for s in subs:
                    t = cfg["topics"].setdefault(s["topic_id"], {"status": "inactive", "weight": 1, "count": None,
                                                                 "difficulty": "auto", "subtopics": {}})
                    if s["id"] not in t.setdefault("subtopics", {}):
                        t["subtopics"][s["id"]] = {"status": "inactive", "difficulty": "auto"}
                        changed = True
                return changed

            today = self.clock.today().isoformat()
            for row in self.db.q("SELECT id, data FROM config_versions WHERE effective_from>?", (today,)):
                planned = json.loads(row["data"])
                if add_missing(planned):
                    self.db.x("UPDATE config_versions SET data=? WHERE id=?", (_j(planned), row["id"]))
            current = self.config_for(self.clock.today())
            if add_missing(current):
                self._insert_config(current, today, "system", "Neue Aufgabentypen als inaktiv ergänzt")

    # ------------------------------------------------------------ Namen

    # Namen: Home Assistant meldet den Anzeigenamen des angemeldeten Kontos.
    # Eltern können in den Einstellungen pro Konto einen eigenen Namen eintragen.

    def remember_user(self, uid: str, ha_name: str, role: str) -> None:
        if not uid or role not in ("parent", "child"):
            return
        seen = self.db.get_meta("seen_users", {})
        entry = {"ha_name": (ha_name or "")[:60], "role": role, "last_seen": self.clock.today().isoformat()}
        if seen.get(uid) != entry:
            seen[uid] = entry
            self.db.set_meta("seen_users", seen)

    def name_for(self, uid: str, ha_name: str = "") -> str:
        custom = (self.settings.get("names") or {}).get(uid, "")
        if custom:
            return custom
        if not ha_name:
            ha_name = self.db.get_meta("seen_users", {}).get(uid, {}).get("ha_name", "")
        return first_name(ha_name)

    @property
    def child_name(self) -> str:
        """Name des Kindes: eigener Eintrag der Eltern, sonst Vorname aus Home Assistant."""
        seen = self.db.get_meta("seen_users", {})
        kids = sorted(((v.get("last_seen", ""), uid) for uid, v in seen.items() if v.get("role") == "child"),
                      reverse=True)
        return self.name_for(kids[0][1]) if kids else ""

    def people(self) -> list[dict]:
        seen = self.db.get_meta("seen_users", {})
        names = self.settings.get("names") or {}
        out = [{"id": uid, "role": v.get("role"), "ha_name": v.get("ha_name", ""), "name": names.get(uid, ""),
                "shown": self.name_for(uid)} for uid, v in seen.items()]
        return sorted(out, key=lambda p: (p["role"] != "child", p["ha_name"].casefold()))

    @property
    def settings(self) -> dict:
        s = dict(DEFAULT_SETTINGS)
        s.update(self.db.get_meta("settings", {}))
        return s

    def update_settings(self, changes: dict, user: str) -> dict:
        allowed = {"holidays_free", "holiday_entities", "workday_entity", "lehrstoff_entity", "blitz_seconds", "blitz_levels", "names",
                   "reward_name", "child_grade", "review_previous", "review_per_day", "klassenbuch_auto", "klassenbuch_faecher_auto", "klassenbuch_gewichtung", "klassenbuch_mathe_taeglich", "klassenbuch_mathe_auto", "fach_anzahl_auto", "mathe_anzahl_auto",
                   "eltern_wort", "ha_praefix", "lehrstoff_anteil", "etappen", "ferien_fitness", "ferien_minuten", "ferien_einstimmen"}
        bad = set(changes) - allowed
        if bad:
            raise MathError(f"Diese Einstellungen können nicht geändert werden: {', '.join(sorted(bad))}")
        if "blitz_seconds" in changes and changes["blitz_seconds"] not in (30, 60, 90, 120):
            raise MathError("Die Blitzrunde dauert 30, 60, 90 oder 120 Sekunden.")
        if "ferien_fitness" in changes:
            changes = {**changes, "ferien_fitness": bool(changes["ferien_fitness"])}
        if "ferien_minuten" in changes and changes["ferien_minuten"] not in (5, 10, 15):
            raise MathError("Ferien-Fitness dauert 5, 10 oder 15 Minuten.")
        if "ferien_einstimmen" in changes and changes["ferien_einstimmen"] not in (0, 1, 2, 3, 4, 5):
            raise MathError("Einstimmen auf die Schule: 0 bis 5 Tage.")
        if "blitz_levels" in changes and changes["blitz_levels"] not in ("klein", "gross"):
            raise MathError("Blitzrunde: kleines oder großes Einmaleins wählen.")
        grade_changed = False
        if "child_grade" in changes:
            try:
                g = int(changes["child_grade"])
            except (TypeError, ValueError):
                raise MathError("Bitte eine Klasse auswählen.") from None
            if g not in SCHOOL_GRADES:
                raise MathError(f"Klasse {SCHOOL_GRADES[0]} bis {SCHOOL_GRADES[-1]} ist möglich.")
            grade_changed = g != self.settings.get("child_grade")
            changes = {**changes, "child_grade": g}
        if "review_previous" in changes:
            rv = bool(changes["review_previous"])
            grade_changed = grade_changed or (rv != bool(self.settings.get("review_previous"))
                                              and (changes.get("child_grade") or self.settings.get("child_grade")))
            changes = {**changes, "review_previous": rv}
        if "review_per_day" in changes:
            try:
                rpd = int(changes["review_per_day"])
            except (TypeError, ValueError):
                raise MathError("Fehlerheft: bitte eine Zahl von 0 bis 5.") from None
            if not 0 <= rpd <= 5:
                raise MathError("Fehlerheft: 0 bis 5 Aufgaben pro Tag.")
            changes = {**changes, "review_per_day": rpd}
        if "lehrstoff_anteil" in changes:
            try:
                la = int(changes["lehrstoff_anteil"])
            except (TypeError, ValueError):
                raise MathError("Lehrstoff-Anteil: bitte eine Zahl von 0 bis 50.") from None
            if not 0 <= la <= 50:
                raise MathError("Lehrstoff-Anteil: 0 bis 50 Prozent.")
            changes = {**changes, "lehrstoff_anteil": la}
        if "etappen" in changes:
            try:
                et = int(changes["etappen"])
            except (TypeError, ValueError):
                raise MathError("Etappen: aus, 2, 3 oder 4.") from None
            if et not in (0, 2, 3, 4):
                raise MathError("Etappen: aus, 2, 3 oder 4.")
            changes = {**changes, "etappen": et}
        if "reward_name" in changes:
            rn = str(changes["reward_name"] or "").strip()[:40]
            changes = {**changes, "reward_name": rn or DEFAULT_SETTINGS["reward_name"]}
        if "names" in changes:
            changes = {**changes, "names": self._clean_names(changes["names"])}
        if "eltern_wort" in changes:
            changes = {**changes, "eltern_wort": " ".join(str(changes["eltern_wort"] or "").split())[:40]}
        if "ha_praefix" in changes:
            hp = str(changes["ha_praefix"] or "").strip().lower().strip("_")
            if hp and not re.fullmatch(r"[a-z][a-z0-9_]{0,19}", hp):
                raise MathError("Präfix: nur Kleinbuchstaben, Ziffern und _, am Anfang ein Buchstabe, höchstens 20 Zeichen.")
            changes = {**changes, "ha_praefix": hp}
        s = self.settings
        s.update(changes)
        self.db.set_meta("settings", s)
        self.audit(user, "settings", changes)
        if grade_changed:
            self.apply_grade(s["child_grade"], user, bool(s.get("review_previous")))
        return s

    def apply_grade(self, grade: int, user: str, review_previous: bool = False) -> dict:
        """Klasse des Kindes: Themen dieser Klasse aktiv, alle anderen eingebauten Themen aus.

        Mit ``review_previous`` kommen die Themen der Vorklasse als Wiederholung dazu
        (halbes Gewicht). Aufgabentypen, die erst ab einer höheren Klasse drankommen,
        bleiben aus. Eigene Themen der Eltern bleiben, wie sie sind. Gilt sofort für noch
        nicht begonnene Aufgaben; ein neuer Einstufungstest wird angesetzt (ohne Stern).
        """
        main = set(topics_for_grade(grade))
        review = set(topics_for_grade(grade - 1)) - main if review_previous and grade > SCHOOL_GRADES[0] else set()
        wanted = main | review
        cfg = copy.deepcopy(self.latest_config())
        supported = {s["id"] for s in self.db.q("SELECT id, generator FROM subtopics WHERE archived=0")
                     if s["generator"] in REGISTRY and REGISTRY[s["generator"]].supported}
        for tid in TOPICS:
            tc = cfg["topics"].setdefault(tid, {"status": "inactive", "weight": 1, "count": None,
                                                "difficulty": "auto", "subtopics": {}})
            on = tid in wanted
            tc["status"] = "active" if on else "inactive"
            if on:
                tc["weight"] = 0.5 if tid in review else (tc.get("weight") if tc.get("weight") not in (None, 0.5) else 1)
                for s in self.db.q("SELECT id, generator FROM subtopics WHERE topic_id=? AND builtin=1", (tid,)):
                    sc = tc["subtopics"].setdefault(s["id"], {"status": "inactive", "difficulty": "auto"})
                    fits = generator_fits_grade(s["generator"], grade)
                    sc["status"] = "active" if s["id"] in supported and fits else "inactive"
        note = f"Klasse {grade}" + (f" mit Wiederholung Klasse {grade - 1}" if review else "")
        res = self.save_config(cfg, "immediate", user, note)
        self.db.set_meta("placement_required", True)
        return {**res, "topics": sorted(wanted), "review": sorted(review)}

    def _clean_names(self, names) -> dict:
        if not isinstance(names, dict):
            raise MathError("Namen bitte als Zuordnung Konto → Name angeben.")
        seen = self.db.get_meta("seen_users", {})
        out = {}
        for uid, name in names.items():
            if uid not in seen:
                raise MathError("Unbekanntes Konto. Es muss Lernorbit einmal geöffnet haben.")
            name = " ".join(str(name or "").split())
            if len(name) > 30:
                raise MathError("Ein Name darf höchstens 30 Zeichen haben.")
            if any(c in name for c in "<>{}\\"):
                raise MathError("Der Name enthält ungültige Zeichen.")
            if name:
                out[uid] = name
        return out

    def audit(self, user: str, action: str, details) -> None:
        self.db.x("INSERT INTO audit(at,user,action,details) VALUES(?,?,?,?)",
                  (self.clock.iso(), user, action, _j(details)))

    def _rng(self, *parts) -> random.Random:
        salt = self.db.get_meta("salt")
        h = hashlib.sha256((salt + ":" + ":".join(map(str, parts))).encode()).hexdigest()
        return random.Random(int(h[:16], 16))

    # ================================================================ Konfiguration

    def _insert_config(self, data: dict, effective_from: str, user: str, note: str) -> None:
        self.db.x("INSERT INTO config_versions(effective_from,created_at,created_by,note,data) VALUES(?,?,?,?,?)",
                  (effective_from, self.clock.iso(), user, note, _j(data)))

    def latest_config(self) -> dict:
        row = self.db.one("SELECT data FROM config_versions ORDER BY effective_from DESC, id DESC LIMIT 1")
        return json.loads(row["data"])

    def config_for(self, day: date) -> dict:
        row = self.db.one("SELECT data FROM config_versions WHERE effective_from<=? "
                          "ORDER BY effective_from DESC, id DESC LIMIT 1", (day.isoformat(),))
        return json.loads(row["data"])

    def next_learning_day(self, after: date) -> date:
        d = after + timedelta(days=1)
        for _ in range(60):
            if self.day_info(d)["kind"]:
                return d
            d += timedelta(days=1)
        return after + timedelta(days=1)

    def effective_date(self, mode: str) -> date:
        today = self.clock.today()
        if mode == "immediate":
            return today
        if mode == "next_day":
            return self.next_learning_day(today)
        if mode == "next_week":
            return week_monday(today) + timedelta(days=7)
        raise MathError("Unbekannter Übernahmezeitpunkt")

    def validate_config(self, data: dict) -> dict:
        data = copy.deepcopy(data)
        topics = {r["id"]: r for r in self.db.q("SELECT * FROM topics")}
        subs = {r["id"]: r for r in self.db.q("SELECT * FROM subtopics")}
        out = {"topics": {}, "friday": {"mode": "practiced", "weights": {}}}
        for tid, t in data.get("topics", {}).items():
            if tid not in topics:
                raise MathError(f"Unbekanntes Thema: {tid}")
            status = t.get("status", "inactive")
            if status not in ("active", "inactive"):
                raise MathError("Status muss aktiv oder inaktiv sein")
            diff = str(t.get("difficulty", "auto"))
            if diff not in ("auto", "1", "2", "3"):
                raise MathError("Schwierigkeit muss automatisch, leicht, mittel oder schwer sein")
            weight = float(t.get("weight") or 0)
            if weight < 0:
                raise MathError("Gewichte dürfen nicht negativ sein")
            count = t.get("count")
            count = None if count in (None, "") else int(count)
            if count is not None and not 0 <= count <= 20:
                raise MathError("Feste Aufgabenzahl muss zwischen 0 und 20 liegen")
            st = {}
            for sid, s in t.get("subtopics", {}).items():
                if sid not in subs or subs[sid]["topic_id"] != tid:
                    raise MathError(f"Unbekanntes Unterthema: {sid}")
                sst = s.get("status", "inactive")
                if sst not in ("active", "inactive"):
                    raise MathError("Status muss aktiv oder inaktiv sein")
                sd = str(s.get("difficulty", "auto"))
                if sd not in ("auto", "1", "2", "3"):
                    raise MathError("Ungültige Schwierigkeit")
                try:
                    sw = float(s.get("weight", 1))
                except (TypeError, ValueError):
                    raise MathError("Gewicht eines Unterthemas muss eine Zahl sein") from None
                if not 0 < sw <= 10:
                    raise MathError("Gewicht eines Unterthemas muss zwischen 0,5 und 10 liegen")
                st[sid] = {"status": sst, "difficulty": sd, "weight": sw}
            out["topics"][tid] = {"status": status, "weight": weight, "count": count, "difficulty": diff,
                                  "subtopics": st}
        fr = data.get("friday", {})
        mode = fr.get("mode", "practiced")
        if mode not in ("practiced", "custom"):
            raise MathError("Freitagsmodus muss 'geübte Themen' oder 'eigene Gewichtung' sein")
        out["friday"] = {"mode": mode, "weights": {k: float(v) for k, v in fr.get("weights", {}).items()
                                                   if k in topics}}
        out["auto"] = bool(data.get("auto", True))
        return out

    def save_config(self, data: dict, mode: str, user: str, note: str = "") -> dict:
        data = self.validate_config(data)
        eff = self.effective_date(mode)
        with self.db.tx():
            # Neuere Planungen werden ersetzt: die neue Konfiguration baut auf dem neuesten Stand auf.
            self.db.x("DELETE FROM config_versions WHERE effective_from>?", (eff.isoformat(),))
            self._insert_config(data, eff.isoformat(), user, note)
            self.audit(user, "config", {"mode": mode, "effective_from": eff.isoformat(), "note": note})
            regenerated = 0
            if mode == "immediate":
                regenerated = self._regenerate_unstarted_today()
        return {"effective_from": eff.isoformat(), "regenerated": regenerated}

    def config_versions(self) -> list[dict]:
        rows = self.db.q("SELECT id,effective_from,created_at,created_by,note FROM config_versions "
                         "ORDER BY effective_from DESC, id DESC LIMIT 30")
        return [dict(r) for r in rows]

    # ---------------------------------------------------------------- Themen

    def topic_catalog(self) -> list[dict]:
        cfg = self.latest_config()
        out = []
        for t in self.db.q("SELECT * FROM topics ORDER BY archived, sort, name"):
            tc = cfg["topics"].get(t["id"], {"status": "inactive", "weight": 0, "count": None,
                                             "difficulty": "auto", "subtopics": {}})
            subs = []
            for s in self.db.q("SELECT * FROM subtopics WHERE topic_id=? ORDER BY archived, sort, name", (t["id"],)):
                info = REGISTRY.get(s["generator"]) if s["generator"] else None
                sc = tc["subtopics"].get(s["id"], {"status": "inactive", "difficulty": "auto"})
                subs.append({"weight": sc.get("weight", 1),
                    "id": s["id"], "name": s["name"], "description": s["description"], "generator": s["generator"],
                    "supported": bool(info and info.supported), "archived": bool(s["archived"]),
                    "builtin": bool(s["builtin"]), "status": sc["status"], "difficulty": sc["difficulty"],
                    "level": self.skill_level(s["id"]),
                })
            out.append({
                "id": t["id"], "name": t["name"], "description": t["description"], "grade": t["grade"],
                "grades": (f"{TOPICS[t['id']][2]}–{TOPICS[t['id']][3]}" if t["id"] in TOPICS and TOPICS[t["id"]][2] != TOPICS[t["id"]][3]
                           else str(t["grade"])),
                "builtin": bool(t["builtin"]), "archived": bool(t["archived"]),
                "status": tc["status"], "weight": tc["weight"], "count": tc["count"], "difficulty": tc["difficulty"],
                "supported": any(s["supported"] and not s["archived"] for s in subs),
                "subtopics": subs,
            })
        return out

    def generators(self) -> list[dict]:
        return [{"id": g.id, "topic": g.topic, "title": g.title, "description": g.description,
                 "supported": g.supported} for g in REGISTRY.values()]

    def _slug(self, name: str, table: str) -> str:
        base = "".join(ch.lower() if ch.isalnum() else "_" for ch in name).strip("_")[:24] or "thema"
        base = "eigen_" + base
        slug, n = base, 2
        while self.db.one(f"SELECT 1 FROM {table} WHERE id=?", (slug,)):  # noqa: S608 - Tabellenname fest
            slug, n = f"{base}_{n}", n + 1
        return slug

    def create_topic(self, name: str, description: str, grade: int, user: str) -> dict:
        name = (name or "").strip()
        if not name:
            raise MathError("Bitte gib einen Namen an.")
        tid = self._slug(name, "topics")
        with self.db.tx():
            self.db.x("INSERT INTO topics(id,name,description,grade,builtin,sort,created_at) VALUES(?,?,?,?,0,500,?)",
                      (tid, name, description or "", int(grade or 7), self.clock.iso()))
            cfg = self.latest_config()
            cfg["topics"][tid] = {"status": "inactive", "weight": 1, "count": None, "difficulty": "auto",
                                  "subtopics": {}}
            self._replace_latest(cfg, user, f"Neues Thema {name}")
            self.audit(user, "topic_create", {"id": tid, "name": name})
        return {"id": tid}

    def update_topic(self, tid: str, changes: dict, user: str) -> None:
        row = self.db.one("SELECT * FROM topics WHERE id=?", (tid,))
        if not row:
            raise MathError("Thema nicht gefunden", 404)
        fields = {k: changes[k] for k in ("name", "description", "grade", "archived") if k in changes}
        if "archived" in fields:
            fields["archived"] = 1 if fields["archived"] else 0
        with self.db.tx():
            for k, v in fields.items():
                self.db.x(f"UPDATE topics SET {k}=? WHERE id=?", (v, tid))  # noqa: S608 - Spalten fest
            if fields.get("archived"):
                cfg = self.latest_config()
                if tid in cfg["topics"]:
                    cfg["topics"][tid]["status"] = "inactive"
                    self._replace_latest(cfg, user, "Thema archiviert")
            self.audit(user, "topic_update", {"id": tid, **fields})

    def create_subtopic(self, tid: str, name: str, generator: str | None, description: str, user: str) -> dict:
        if not self.db.one("SELECT 1 FROM topics WHERE id=?", (tid,)):
            raise MathError("Thema nicht gefunden", 404)
        if generator and generator not in REGISTRY:
            raise MathError("Unbekannter Aufgabentyp")
        name = (name or "").strip()
        if not name:
            raise MathError("Bitte gib einen Namen an.")
        sid = self._slug(name, "subtopics")
        with self.db.tx():
            self.db.x("INSERT INTO subtopics(id,topic_id,name,description,generator,builtin,sort,created_at) "
                      "VALUES(?,?,?,?,?,0,500,?)", (sid, tid, name, description or "", generator or None,
                                                     self.clock.iso()))
            cfg = self.latest_config()
            cfg["topics"].setdefault(tid, {"status": "inactive", "weight": 1, "count": None, "difficulty": "auto",
                                           "subtopics": {}})
            cfg["topics"][tid]["subtopics"][sid] = {"status": "inactive", "difficulty": "auto"}
            self._replace_latest(cfg, user, f"Neues Unterthema {name}")
            self.audit(user, "subtopic_create", {"id": sid, "topic": tid, "generator": generator})
        return {"id": sid}

    def update_subtopic(self, sid: str, changes: dict, user: str) -> None:
        row = self.db.one("SELECT * FROM subtopics WHERE id=?", (sid,))
        if not row:
            raise MathError("Unterthema nicht gefunden", 404)
        fields = {k: changes[k] for k in ("name", "description", "archived", "generator") if k in changes}
        if "generator" in fields:
            if row["builtin"]:
                raise MathError("Bei eingebauten Unterthemen ist der Aufgabentyp fest.")
            if fields["generator"] and fields["generator"] not in REGISTRY:
                raise MathError("Unbekannter Aufgabentyp")
        if "archived" in fields:
            fields["archived"] = 1 if fields["archived"] else 0
        with self.db.tx():
            for k, v in fields.items():
                self.db.x(f"UPDATE subtopics SET {k}=? WHERE id=?", (v, sid))  # noqa: S608
            if fields.get("archived"):
                cfg = self.latest_config()
                t = cfg["topics"].get(row["topic_id"])
                if t and sid in t["subtopics"]:
                    t["subtopics"][sid]["status"] = "inactive"
                    self._replace_latest(cfg, user, "Unterthema archiviert")
            self.audit(user, "subtopic_update", {"id": sid, **fields})

    def _replace_latest(self, cfg: dict, user: str, note: str) -> None:
        """Stammdatenänderung in die neueste Version übernehmen (gilt ab heute)."""
        today = self.clock.today().isoformat()
        latest = self.db.one("SELECT id, effective_from FROM config_versions ORDER BY effective_from DESC, id DESC LIMIT 1")
        if latest["effective_from"] > today:
            self.db.x("UPDATE config_versions SET data=? WHERE id=?", (_j(cfg), latest["id"]))
        else:
            self._insert_config(cfg, today, user, note)

    # ---------------------------------------------------------------- Tages- und Wochenpläne

    def set_day_plan(self, day: date, plan: dict | None, user: str, note: str = "") -> None:
        if plan is None:
            self.db.x("DELETE FROM day_plans WHERE day=?", (day.isoformat(),))
            self.audit(user, "day_plan_delete", {"day": day.isoformat()})
            return
        weights = {k: float(v) for k, v in (plan.get("weights") or {}).items() if float(v) > 0}
        counts = {k: int(v) for k, v in (plan.get("counts") or {}).items() if v not in (None, "") and int(v) > 0}
        total = plan.get("total")   # 0.1.52: Umfang nur für diesen Tag
        if total in (None, "", 0):
            total = None
        else:
            try:
                total = int(total)
            except (TypeError, ValueError):
                raise MathError("Die Aufgabenzahl muss eine ganze Zahl sein.")
            if not self.MATH_DAILY_MIN <= total <= self.MATH_DAILY_MAX:
                raise MathError(f"Aufgabenzahl zwischen {self.MATH_DAILY_MIN} und {self.MATH_DAILY_MAX}.")
        known = {r["id"] for r in self.db.q("SELECT id FROM topics")}
        if not (set(weights) | set(counts)) <= known:
            raise MathError("Unbekanntes Thema im Plan")
        if not weights and not counts and not total:
            raise MathError("Der Plan braucht mindestens ein Thema oder einen Umfang.")
        data = {"weights": weights, "counts": counts, **({"total": total} if total else {})}
        self.db.x("INSERT INTO day_plans(day,data,note,updated_at,updated_by) VALUES(?,?,?,?,?) "
                  "ON CONFLICT(day) DO UPDATE SET data=excluded.data, note=excluded.note, "
                  "updated_at=excluded.updated_at, updated_by=excluded.updated_by",
                  (day.isoformat(), _j(data), note, self.clock.iso(), user))
        self.audit(user, "day_plan", {"day": day.isoformat(), **data})

    def day_plans(self, start: date, end: date) -> dict:
        rows = self.db.q("SELECT * FROM day_plans WHERE day BETWEEN ? AND ?", (start.isoformat(), end.isoformat()))
        return {r["day"]: {**json.loads(r["data"]), "note": r["note"]} for r in rows}

    def set_free_day(self, day: date, free: bool, reason: str, user: str, source: str = "manual") -> None:
        if free:
            self.db.x("INSERT INTO free_days(day,reason,source) VALUES(?,?,?) ON CONFLICT(day) DO UPDATE SET "
                      "reason=excluded.reason, source=excluded.source", (day.isoformat(), reason, source))
        else:
            self.db.x("DELETE FROM free_days WHERE day=? AND source=?", (day.isoformat(), source))
        if user != "system":
            self.audit(user, "free_day", {"day": day.isoformat(), "free": free, "reason": reason})

    def free_days(self, start: date, end: date) -> list[dict]:
        return [dict(r) for r in self.db.q("SELECT * FROM free_days WHERE day BETWEEN ? AND ? ORDER BY day",
                                           (start.isoformat(), end.isoformat()))]

    def day_info(self, day: date) -> dict:
        wd = day.weekday()
        if wd >= 5:
            return {"kind": None, "reason": "weekend", "label": "Wochenende"}
        fd = self.db.one("SELECT * FROM free_days WHERE day=?", (day.isoformat(),))
        if fd and (fd["source"] == "manual" or self.settings["holidays_free"]):
            return {"kind": None, "reason": "free", "label": fd["reason"] or "lernfreier Tag"}
        return {"kind": "friday" if wd == 4 else "daily", "reason": "", "label": WEEKDAYS[wd]}

    # ================================================================ Lernstand

    def skill_level(self, sid: str) -> int:
        row = self.db.one("SELECT level FROM skills WHERE subtopic_id=?", (sid,))
        return row["level"] if row else 2

    def _set_skill(self, sid: str, level: int, source: str) -> None:
        self.db.x("INSERT INTO skills(subtopic_id,level,since,source) VALUES(?,?,?,?) "
                  "ON CONFLICT(subtopic_id) DO UPDATE SET level=excluded.level, since=excluded.since, "
                  "source=excluded.source", (sid, max(1, min(3, level)), self.clock.iso(), source))

    def _level_for(self, cfg: dict, tid: str, sid: str) -> int:
        t = cfg["topics"].get(tid, {})
        sd = t.get("subtopics", {}).get(sid, {}).get("difficulty", "auto")
        if sd != "auto":
            return int(sd)
        td = t.get("difficulty", "auto")
        if td != "auto":
            return int(td)
        return self.skill_level(sid)

    def _recent_accuracy(self, sid: str, limit: int = 20) -> tuple[int, float]:
        rows = self.db.q("SELECT t.first_correct FROM tasks t JOIN sessions s ON s.id=t.session_id "
                         "WHERE t.subtopic_id=? AND t.first_correct IS NOT NULL AND t.retry_of IS NULL "
                         "ORDER BY t.id DESC LIMIT ?", (sid, limit))
        if not rows:
            return 0, 1.0
        return len(rows), sum(r["first_correct"] for r in rows) / len(rows)

    # ---------------------------------------------------------------- 0.1.26: Mathe-Tageslänge nach Lernstand
    MATH_MINUTES = 30            # Mindestzeit für das Tagestraining
    MATH_TOLERANCE = 15          # 0.1.27: bis zu 15 Minuten mehr, also höchstens 45 Minuten
    MATH_DAILY_MIN, MATH_DAILY_MAX = 8, 40   # Grenzen der Aufgabenzahl; die Zeit (30–45 Min.) entscheidet
    MATH_ENOUGH_STABLE, MATH_ENOUGH_GOOD = 15, 20   # 0.1.28: so viele reichen, wenn es sitzt (dann auch unter 30 Min.)
    MATH_DEFAULT_SECONDS = 100   # geschätzte Zeit je Aufgabe, solange es zu wenig Messwerte gibt
    MATH_GAP_CAP = 300           # längere Pausen zählen höchstens 5 Minuten

    def math_sessions_minutes(self, day: date, limit: int = 5) -> list[dict]:
        """Echte Bearbeitungszeit der letzten Tagestrainings vor dem Tag (Pausen höchstens 5 Minuten)."""
        out = []
        for s in self.db.q("SELECT id, day, created_at FROM sessions WHERE kind='daily' AND day<? AND status!='open' "
                           "ORDER BY day DESC, id DESC LIMIT ?", (day.isoformat(), limit)):
            prev, total, n = s["created_at"], 0.0, 0
            for r in self.db.q("SELECT MAX(a.created_at) last FROM attempts a JOIN tasks t ON t.id=a.task_id "
                               "WHERE t.session_id=? AND t.retry_of IS NULL GROUP BY t.id ORDER BY last", (s["id"],)):
                try:
                    g = (datetime.fromisoformat(r["last"]) - datetime.fromisoformat(prev)).total_seconds()
                except (TypeError, ValueError):
                    g = 0
                if g > 0:
                    total += min(g, self.MATH_GAP_CAP)
                    n += 1
                prev = r["last"]
            if n:
                out.append({"day": s["day"], "tasks": n, "minutes": round(total / 60)})
        return out

    def math_seconds_per_task(self, day: date) -> tuple[float, int]:
        """Durchschnittliche Bearbeitungszeit je Aufgabe aus den Tagestrainings der letzten 4 Wochen (vor dem Tag).

        Gemessen wird der Abstand zwischen den Antworten einer Serie; Pausen werden gekappt. Der Durchschnitt
        (nicht der Median) passt zur echten Gesamtdauer, weil auch lange Aufgaben mitzählen.
        Ergebnis: (Sekunden, Zahl der Messwerte).
        """
        since = (day - timedelta(days=28)).isoformat()
        rows = self.db.q("SELECT s.id sid, s.created_at started, t.id tid, MAX(a.created_at) last FROM attempts a "
                         "JOIN tasks t ON t.id=a.task_id JOIN sessions s ON s.id=t.session_id "
                         "WHERE s.kind='daily' AND s.day>=? AND s.day<? AND t.retry_of IS NULL "
                         "GROUP BY t.id ORDER BY s.id, last", (since, day.isoformat()))
        gaps: list[float] = []
        prev_sid, prev = None, None
        for r in rows:
            start = r["started"] if r["sid"] != prev_sid else prev
            try:
                g = (datetime.fromisoformat(r["last"]) - datetime.fromisoformat(start)).total_seconds()
            except (TypeError, ValueError):
                g = None
            if g is not None and g > 0:
                gaps.append(min(g, self.MATH_GAP_CAP))
            prev_sid, prev = r["sid"], r["last"]
        if len(gaps) < 10:
            return float(self.MATH_DEFAULT_SECONDS), len(gaps)
        return max(30.0, sum(gaps) / len(gaps)), len(gaps)

    MATH_NEW_TOPIC_FACTOR = 1.2   # 0.1.31: neuer Schwerpunkt -> 20 % mehr Zeit je Aufgabe
    MATH_RECENT_SESSIONS = 3      # 0.1.31: so viele letzte Tagestrainings zählen für das aktuelle Tempo

    def _recent_seconds_per_task(self, day: date) -> float | None:
        """Tempo der letzten Tagestrainings (aktive Zeit je bearbeiteter Aufgabe), None ohne genug Daten."""
        rows = self.db.q("SELECT * FROM sessions WHERE kind='daily' AND day<? AND day>=? ORDER BY day DESC, id DESC",
                         (day.isoformat(), (day - timedelta(days=14)).isoformat()))
        secs, n = 0.0, 0
        used = 0
        for row in rows:
            per_task, _ = self._durations(row)
            own = [d["seconds"] for d in per_task.values() if not d["pause"] and d["seconds"] > 0]
            if len(own) < 5:
                continue
            secs += sum(own)
            n += len(own)
            used += 1
            if used >= self.MATH_RECENT_SESSIONS:
                break
        return max(30.0, secs / n) if n >= 10 else None

    def _focus_is_new(self, day: date) -> bool:
        """Ist der Lehrstoff-Schwerpunkt neu (in den letzten 4 Wochen weniger als 10 Aufgaben)?"""
        focus = list((self.lehrstoff().get("focus") or {}).keys())
        if not focus:
            return False
        marks = ",".join("?" * len(focus))
        n = self.db.one(f"SELECT COUNT(*) c FROM tasks t JOIN sessions s ON s.id=t.session_id WHERE s.day>=? AND s.day<? "
                        f"AND t.status='done' AND t.retry_of IS NULL AND t.subtopic_id IN ({marks})",
                        ((day - timedelta(days=28)).isoformat(), day.isoformat(), *focus))["c"]
        return n < 10

    def math_daily_count(self, day: date | None = None) -> dict:
        """Wie viele Mathe-Aufgaben Mo–Do? Mindestens 30, höchstens 45 Minuten.

        Der Lernstand der letzten 4 Wochen legt die Übungszeit fest (sicher und stabil 30 Minuten … viele Fehler
        45 Minuten), die gemessene Zeit je Aufgabe macht daraus die Aufgabenzahl. Schnelle Tage werden so auf
        30 Minuten aufgefüllt, langsame auf 45 Minuten begrenzt.
        """
        day = day or self.clock.today()
        own = (self.day_plans(day, day).get(day.isoformat()) or {}).get("total")
        if own:   # 0.1.52: Umfang im Kalender für diesen Tag festgelegt
            sec, _ = self.math_seconds_per_task(day)
            return {"count": int(own), "auto": False, "reason": "von den Eltern für diesen Tag festgelegt", "rate": None,
                    "seconds": round(sec), "minutes": max(1, round(own * sec / 60))}
        if not self.settings.get("mathe_anzahl_auto", True):
            n = int(self.settings["daily_count"])
            return {"count": n, "auto": False, "reason": "feste Zahl", "rate": None, "seconds": None, "minutes": None}
        since = (day - timedelta(days=28)).isoformat()
        split = (day - timedelta(days=14)).isoformat()
        rows = self.db.q("SELECT s.day, t.first_correct FROM tasks t JOIN sessions s ON s.id=t.session_id "
                         "WHERE s.kind IN ('daily','friday','extra') AND s.day>=? AND s.day<? "
                         "AND t.first_correct IS NOT NULL AND t.retry_of IS NULL", (since, day.isoformat()))
        n = len(rows)
        ok = sum(r["first_correct"] for r in rows)
        new = [r for r in rows if r["day"] >= split]
        old = [r for r in rows if r["day"] < split]
        r1 = sum(r["first_correct"] for r in new) / len(new) if len(new) >= 10 else None
        r2 = sum(r["first_correct"] for r in old) / len(old) if len(old) >= 10 else None
        rate = ok / n if n else None
        lo, hi = self.MATH_MINUTES, self.MATH_MINUTES + self.MATH_TOLERANCE
        enough = None   # 0.1.28: wer richtig gut ist, braucht nicht mehr Aufgaben, nur weil er schnell ist
        if n < 20:
            target, why = 35, "noch wenig Ergebnisse"
        elif r1 is not None and r2 is not None and r1 >= .85 and r2 >= .85:
            target, why, enough = 30, "sitzt sicher und stabil", self.MATH_ENOUGH_STABLE
        elif rate >= .85:
            target, why, enough = 33, "klappt gut", self.MATH_ENOUGH_GOOD
        elif rate >= .7:
            target, why = 36, "klappt meistens"
        elif rate >= .55:
            target, why = 40, "noch unsicher"
        else:
            target, why = 45, "viele Fehler, mehr Übung"
        if r1 is not None and r2 is not None and r1 < r2 - .15:
            target, why = target + 5, why + ", zuletzt schwächer"
        target = max(lo, min(hi, target))
        sec, measured = self.math_seconds_per_task(day)
        # 0.1.31: vorsichtiger planen. Waren die letzten Tage langsamer als der 4-Wochen-Schnitt, gilt ihr Tempo;
        # bei einem neuen Schwerpunkt (noch kaum geübt) etwas mehr Zeit je Aufgabe einplanen.
        recent_sec = self._recent_seconds_per_task(day)
        if recent_sec and recent_sec > sec * 1.05:
            sec = recent_sec
            why += ", zuletzt langsamer"
        if self._focus_is_new(day):
            sec *= self.MATH_NEW_TOPIC_FACTOR
            why += ", neues Thema"
        need_min = -(-lo * 60 // sec)          # aufrunden: mindestens 30 Minuten
        need_max = int(hi * 60 // sec)         # abrunden: höchstens 45 Minuten
        count = round(target * 60 / sec)
        count = max(need_min, min(need_max, count))
        if enough and count > enough:
            count = enough
            why += ", löst schnell: kürzer als 30 Minuten"
        count = int(max(self.MATH_DAILY_MIN, min(self.MATH_DAILY_MAX, count)))
        return {"count": count, "auto": True, "reason": why, "rate": round(100 * rate) if rate is not None else None,
                "seconds": round(sec), "measured": measured, "minutes": max(1, round(count * sec / 60)),
                "target": target, "min_minutes": lo, "limit": hi, "recent": self.math_sessions_minutes(day)}

    def need(self, sid: str, day: date | None = None) -> tuple[float, str]:
        """Wie dringend sollte ein Unterthema geübt werden? (Faktor, Begründung)

        Grundlage: Erstversuche der letzten Aufgaben (Einstufung eingeschlossen), aktuelle Stufe
        und wie lange das Unterthema nicht dran war.
        """
        day = day or self.clock.today()
        n, acc = self._recent_accuracy(sid, 15)
        level = self.skill_level(sid)
        last = self.db.one("SELECT MAX(s.day) d FROM tasks t JOIN sessions s ON s.id=t.session_id "
                           "WHERE t.subtopic_id=? AND t.attempts>0", (sid,))["d"]
        pct = round(acc * 100)
        if n == 0:
            factor, why = 1.5, "noch keine Ergebnisse"
        elif n >= 3 and acc < 0.6:
            factor, why = 2.5, f"unsicher ({pct} % richtig)"
        elif acc < 0.8:
            factor, why = 1.6, f"noch üben ({pct} % richtig)"
        elif n >= 5 and acc >= 0.9 and level == 3:
            factor, why = 0.5, f"sitzt sicher ({pct} % auf Stufe schwer)"
        else:
            factor, why = 1.0, f"läuft gut ({pct} % richtig)"
        if last and n and (day - date.fromisoformat(last)).days >= 7:
            factor = min(3.0, factor * 1.5)
            why += f", seit {(day - date.fromisoformat(last)).days} Tagen nicht dran"
        return factor, why

    def _adapt(self, session_id: int) -> list[dict]:
        """Passt die Stufe pro Unterthema an (nur im Automatikmodus wirksam)."""
        changes = []
        subs = {r["subtopic_id"] for r in self.db.q("SELECT subtopic_id FROM tasks WHERE session_id=?", (session_id,))}
        for sid in subs:
            row = self.db.one("SELECT level, since FROM skills WHERE subtopic_id=?", (sid,))
            level = row["level"] if row else 2
            since = row["since"] if row else "0000"
            res = self.db.q("SELECT t.first_correct FROM tasks t JOIN attempts a ON a.task_id=t.id AND a.n=1 "
                            "WHERE t.subtopic_id=? AND t.level=? AND t.first_correct IS NOT NULL "
                            "AND t.retry_of IS NULL AND a.created_at>? ORDER BY t.id DESC LIMIT 12",
                            (sid, level, since))
            n = len(res)
            if not n:
                continue
            acc = sum(r["first_correct"] for r in res) / n
            new = level
            if n >= 5 and acc >= 0.85 and level < 3:
                new = level + 1
            elif n >= 4 and acc <= 0.4 and level > 1:
                new = level - 1
            if new != level:
                self._set_skill(sid, new, "adaptiv")
                changes.append({"subtopic": sid, "from": level, "to": new})
        return changes

    # ================================================================ Zusammenstellung

    def _usable(self, cfg: dict) -> dict[str, list[str]]:
        """Aktive Themen mit ihren aktiven, unterstützten Unterthemen."""
        topics = {r["id"]: r for r in self.db.q("SELECT * FROM topics")}
        subs = {r["id"]: r for r in self.db.q("SELECT * FROM subtopics")}
        paused = self.paused_subtopics()
        out = {}
        for tid, t in cfg["topics"].items():
            if t.get("status") != "active" or tid not in topics or topics[tid]["archived"]:
                continue
            ok = []
            for sid, s in t.get("subtopics", {}).items():
                row = subs.get(sid)
                if (s.get("status") == "active" and row and not row["archived"] and row["generator"] and sid not in paused
                        and row["generator"] in REGISTRY and REGISTRY[row["generator"]].supported):
                    ok.append(sid)
            if ok:
                out[tid] = sorted(ok)
        return out

    def plan_for(self, day: date, kind: str, cfg: dict | None = None, total: int | None = None) -> dict:
        """Welche Themen mit wie vielen Aufgaben? (ohne Aufgaben zu erzeugen)"""
        cfg = cfg or self.config_for(day)
        s = self.settings
        usable = self._usable(cfg)
        if not usable:
            raise MathError("Es ist kein Thema mit unterstütztem Aufgabentyp aktiv.", 409)
        explain = []
        if total is None:
            total = {"daily": self.math_daily_count(day)["count"] if kind == "daily" else s["daily_count"],
                     "friday": s["friday_count"], "placement": s["placement_count"]}.get(kind, 0)
        auto = kind in ("daily", "extra") and cfg.get("auto", True)
        needs: dict[str, dict[str, tuple[float, str]]] = {}
        reserve: dict[str, dict[str, int]] = {}
        sub_weights: dict[str, dict[str, float]] = {
            tid: {sid: float(cfg["topics"][tid]["subtopics"][sid].get("weight", 1) or 1) for sid in sids}
            for tid, sids in usable.items()}

        if kind == "friday":
            mon = week_monday(day)
            practiced = self.db.q(
                "SELECT t.topic_id, t.subtopic_id, COUNT(*) n FROM tasks t JOIN sessions s ON s.id=t.session_id "
                "WHERE s.kind IN ('daily','extra') AND s.day>=? AND s.day<? AND t.attempts>0 "
                "GROUP BY t.topic_id, t.subtopic_id", (mon.isoformat(), day.isoformat()))
            fr = cfg.get("friday", {"mode": "practiced"})
            if fr.get("mode") == "custom" and any(v > 0 for v in fr.get("weights", {}).values()):
                weights = {k: v for k, v in fr["weights"].items() if k in usable and v > 0}
                explain.append("Freitagskontrolle mit deiner eigenen Gewichtung.")
            else:
                weights = defaultdict(float)
                psubs: dict[str, dict[str, float]] = defaultdict(dict)
                for r in practiced:
                    if r["topic_id"] in usable and r["subtopic_id"] in usable[r["topic_id"]]:
                        weights[r["topic_id"]] += r["n"]
                        psubs[r["topic_id"]][r["subtopic_id"]] = float(r["n"])
                weights = dict(weights)
                if weights:
                    sub_weights.update(psubs)
                    explain.append("Freitagskontrolle aus den in dieser Woche geübten Themen, "
                                   "gewichtet nach Anzahl der geübten Aufgaben.")
            if not weights:
                weights = {tid: cfg["topics"][tid].get("weight", 1) or 1 for tid in usable}
                explain.append("Diese Woche wurde noch nichts geübt, daher gilt die normale Gewichtung.")
            counts, ex = allocate(total, weights)
            explain += ex
        elif kind == "placement":
            counts, ex = allocate(total, {tid: 1 for tid in usable})
            explain.append("Einstufungstest: gleichmäßig über alle aktiven Themen.")
            explain += ex
        else:
            plan = self.day_plans(day, day).get(day.isoformat())
            if plan and plan.get("total"):
                explain.append(f"Umfang für diesen Tag: {plan['total']} Aufgaben.")
            if plan and not plan.get("weights") and not plan.get("counts"):
                plan = None   # nur der Umfang ist festgelegt, die Themen bleiben automatisch
            if plan:
                weights = {k: v for k, v in plan.get("weights", {}).items() if k in usable}
                fixed = {k: v for k, v in plan.get("counts", {}).items() if k in usable}
                explain.append(f"Tagesplan für {WEEKDAYS[day.weekday()]} {day.strftime('%d.%m.')}.")
                if not weights and not fixed:
                    explain.append("Die Themen aus dem Tagesplan sind nicht aktiv, daher gilt die normale Verteilung.")
                    plan = None
            if not plan:
                weights = {tid: cfg["topics"][tid].get("weight") or 0 for tid in usable}
                fixed = {tid: cfg["topics"][tid].get("count") for tid in usable
                         if cfg["topics"][tid].get("count") is not None}
                if not any(float(v) > 0 for k, v in weights.items() if k not in fixed) and not fixed:
                    weights = {tid: 1 for tid in usable}
                if auto:
                    # Automatik: Themen mit mehr Übungsbedarf bekommen mehr Aufgaben
                    for tid in usable:
                        needs[tid] = {sid: self.need(sid, day) for sid in usable[tid]}
                        mean = sum(f for f, _ in needs[tid].values()) / len(needs[tid])
                        weights[tid] = float(weights[tid]) * mean
                    explain.append(f"Automatischer Plan nach {genitive(self.child_name) or 'den'} Ergebnissen: unsichere Unterthemen öfter, "
                                   "sichere seltener, lange nicht geübte kommen wieder.")
                # 0.1.32: Lehrstoff der Woche bekommt einen festen Anteil des Tagestrainings
                reserve = self._lehrstoff_reserve(total, usable) if kind == "daily" else {}
                if reserve:
                    n_res = sum(n for subs in reserve.values() for n in subs.values())
                    sn = self._sub_names()
                    explain.append(f"Lehrstoff der Woche: {n_res} von {total} Aufgaben aus "
                                   + ", ".join(sn.get(sid, sid) for subs in reserve.values() for sid in subs) + ".")
            counts, ex = allocate(total - sum(n for subs in reserve.values() for n in subs.values()), weights, fixed)
            explain += ex

        # Innerhalb eines Themas: schwache Unterthemen doppelt gewichten
        detail = {}
        for tid, n in counts.items():
            if not n:
                continue
            sw = dict(sub_weights.get(tid) or {sid: 1.0 for sid in usable[tid]})
            if kind in ("daily", "extra"):
                if auto:
                    tn = needs.get(tid) or {sid: self.need(sid, day) for sid in sw}
                    for sid in sw:
                        sw[sid] *= tn[sid][0]
                    focus = sorted((v[0], sid, v[1]) for sid, v in tn.items() if v[0] >= 1.6)[::-1][:2]
                    calm = [sid for sid, v in tn.items() if v[0] < 1]
                    names = self._sub_names()
                    if focus:
                        explain.append(f"{self._topic_name(tid)}: mehr " + ", ".join(
                            f"{names.get(sid, sid)} – {why}" for _, sid, why in focus))
                    if calm:
                        explain.append(f"{self._topic_name(tid)}: seltener " + ", ".join(names.get(x, x) for x in calm)
                                       + " (sitzt sicher, kommt zum Wiederholen trotzdem dran)")
                else:
                    for sid in sw:
                        cnt, acc = self._recent_accuracy(sid)
                        if cnt >= 3 and acc < 0.6:
                            sw[sid] *= 2
            if kind == "placement":
                sw = {sid: 1.0 for sid in usable[tid]}
            # Bei weniger Aufgaben als Unterthemen: gewichtete Zufallsauswahl ohne Zurücklegen
            # (höheres Gewicht = öfter dabei, aber nicht jedes Mal dieselben)
            if n < len(sw) and kind != "friday":
                rng = self._rng("pick", day, kind, tid)
                ranked = sorted(sw, key=lambda k: -(rng.random() ** (1.0 / sw[k])))
                detail[tid] = {k: (1 if k in ranked[:n] else 0) for k in sw}
            else:
                detail[tid] = {k: v for k, v in allocate(n, sw)[0].items()}
        for tid, subs in reserve.items():   # 0.1.32: feste Lehrstoff-Aufgaben dazurechnen
            counts[tid] = counts.get(tid, 0) + sum(subs.values())
            d = detail.setdefault(tid, {sid: 0 for sid in usable[tid]})
            for sid, n in subs.items():
                d[sid] = d.get(sid, 0) + n
        tnames = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM topics")}
        pretty = []
        for line in explain:
            for tid, name in tnames.items():
                line = line.replace(f"{tid}:", f"{name}:").replace(f"{tid} ", f"{name} ")
            pretty.append(line)
        return {"total": total, "topics": {k: v for k, v in counts.items() if v}, "subtopics": detail,
                "explain": pretty}

    LEHRSTOFF_SHARE = 25   # 0.1.32: Standard-Anteil des Lehrstoffs am Tagestraining in Prozent

    def _lehrstoff_reserve(self, total: int, usable: dict[str, list[str]]) -> dict[str, dict[str, int]]:
        """0.1.32: Wie viele Aufgaben des Tagestrainings kommen fest aus dem Lehrstoff der Woche? -> {Thema: {Unterthema: n}}

        Vorher bekam der Schwerpunkt nur innerhalb seines Themas ein höheres Gewicht. Bei vielen aktiven Themen kam er
        dadurch kaum dran (etwa eine Aufgabe pro Woche). Jetzt geht ein fester Anteil (Einstellung ``lehrstoff_anteil``,
        Standard 25 %, mindestens 2, höchstens die Hälfte) gleichmäßig an die Schwerpunkt-Unterthemen.
        """
        share = self.settings.get("lehrstoff_anteil", self.LEHRSTOFF_SHARE)
        try:
            share = int(share or 0)
        except (TypeError, ValueError):
            share = self.LEHRSTOFF_SHARE
        where = {sid: tid for tid, sids in usable.items() for sid in sids}
        focus = [sid for sid in (self.lehrstoff().get("focus") or {}) if sid in where]
        if share <= 0 or not focus or total < 4:
            return {}
        n = min(max(2, round(total * share / 100)), total // 2)
        out: dict[str, dict[str, int]] = {}
        for sid, k in allocate(n, {sid: 1 for sid in focus})[0].items():
            if k:
                out.setdefault(where[sid], {})[sid] = k
        return out

    def _sub_names(self) -> dict[str, str]:
        return {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM subtopics")}

    def _topic_name(self, tid: str) -> str:
        r = self.db.one("SELECT name FROM topics WHERE id=?", (tid,))
        return r["name"] if r else tid

    def week_preview(self, monday: date) -> list[dict]:
        """Vorschau Mo–Fr: welche Themen kämen nach heutigem Stand dran, und warum."""
        out = []
        cfg_cache = {}
        for i in range(5):
            d = monday + timedelta(days=i)
            info = self.day_info(d)
            entry = {"day": d.isoformat(), "kind": info["kind"], "free_label": info.get("free_label")}
            if info["kind"] in ("daily", "friday"):
                cfg = cfg_cache.setdefault(d, self.config_for(d))
                try:
                    p = self.plan_for(d, info["kind"], cfg)
                    entry.update({"total": p["total"], "topics": p["topics"], "subtopics": {k: {s: n for s, n in v.items() if n}
                                                                         for k, v in p["subtopics"].items()},
                                  "explain": p["explain"]})
                except MathError as exc:
                    entry["error"] = exc.message
            out.append(entry)
        return out

    def subtopic_needs(self) -> list[dict]:
        out = []
        cfg = self.latest_config()
        usable = self._usable(cfg)
        names = self._sub_names()
        for tid, sids in usable.items():
            for sid in sids:
                f, why = self.need(sid)
                out.append({"topic_id": tid, "topic": self._topic_name(tid), "subtopic_id": sid,
                            "subtopic": names.get(sid, sid), "factor": f, "why": why,
                            "level": self.skill_level(sid)})
        return sorted(out, key=lambda x: -x["factor"])

    def _recent_signatures(self, day: date) -> set[str]:
        start = (day - timedelta(days=self.settings["dedupe_days"])).isoformat()
        return {r["signature"] for r in self.db.q(
            "SELECT t.signature FROM tasks t JOIN sessions s ON s.id=t.session_id WHERE s.day>=?", (start,))}

    def _make_tasks(self, session_id: int, day: date, kind: str, plan: dict, cfg: dict, seq: int) -> None:
        rng = self._rng("tasks", day, kind, seq, session_id)
        used = self._recent_signatures(day)
        gens = {r["id"]: r["generator"] for r in self.db.q("SELECT id, generator FROM subtopics")}
        items = []
        for tid, subs in plan["subtopics"].items():
            for sid, n in subs.items():
                for _ in range(n):
                    items.append((tid, sid))
        rng.shuffle(items)
        if kind in ("daily", "friday"):
            items = self._order_items(items, kind, day)
        reviews = {}
        if kind == "daily":
            reviews = fehlerheft.pick(self, day, items, self._usable(cfg), int(self.settings.get("review_per_day", 4)))
        elif plan.get("mode") == "ferien":  # 0.1.37: Ferien-Fitness holt fällige Fehlerheft-Aufgaben nach (höchstens die Hälfte)
            reviews = fehlerheft.pick(self, day, items, self._usable(cfg),
                                      min(int(self.settings.get("review_per_day", 4)), len(items) // 2))
        for pos, (tid, sid) in enumerate(items):
            rv = reviews.get(pos)
            if rv:  # Fehlerheft: neue Aufgabe vom selben Typ, mit anderen Zahlen
                tid, sid = rv["topic_id"], rv["subtopic_id"]
                level = min(rv["level"], self._level_for(cfg, tid, sid))
                src = self.db.one("SELECT signature FROM tasks WHERE id=?", (rv["source_task_id"],))
                task = self._fresh_task(rv["generator"], rng, level, used | ({src["signature"]} if src else set()))
                used.add(task.signature)
                data = task.as_dict()
                data["review_id"] = rv["id"]
                data["review_from"] = rv["prompt"]
                self.db.x("INSERT INTO tasks(session_id,pos,topic_id,subtopic_id,generator,level,data,signature) "
                          "VALUES(?,?,?,?,?,?,?,?)",
                          (session_id, pos, tid, sid, rv["generator"], level, _j(data), task.signature))
                continue
            level = 2 if kind == "placement" else plan["levels"][pos] if plan.get("levels") else \
                self._level_for(cfg, tid, sid)
            task = self._fresh_task(gens[sid], rng, level, used)
            used.add(task.signature)
            self.db.x("INSERT INTO tasks(session_id,pos,topic_id,subtopic_id,generator,level,data,signature) "
                      "VALUES(?,?,?,?,?,?,?,?)",
                      (session_id, pos, tid, sid, gens[sid], level, _j(task.as_dict()), task.signature))

    def _order_items(self, items: list[tuple[str, str]], kind: str, day: date) -> list[tuple[str, str]]:
        """Reihenfolge nach Thema und Stärke (0.1.26).

        Tagestraining: zwei sichere Aufgaben zum Warmwerden, dann die Unterthemen mit dem meisten Übungsbedarf
        (gleiche Unterthemen hintereinander), zum Schluss eine sichere Aufgabe für ein gutes Gefühl.
        Lernzielkontrolle: nach Themen geordnet wie eine Klassenarbeit, je Thema das Sicherste zuerst.
        """
        if len(items) < 4:
            return items
        need = {sid: self.need(sid, day)[0] for _, sid in items}
        first = {}
        for i, (tid, sid) in enumerate(items):  # Zufallsreihenfolge als Gleichstand-Brecher
            first.setdefault(sid, i)
            first.setdefault(tid, i)
        if kind == "friday":
            return sorted(items, key=lambda x: (first[x[0]], need[x[1]], first[x[1]]))
        asc = sorted(items, key=lambda x: (need[x[1]], first[x[1]]))
        warm = asc[:2]
        finish = asc[2:3] if len(items) >= 8 else []
        rest = asc[2 + len(finish):]
        rest.sort(key=lambda x: (-need[x[1]], first[x[1]]))
        return warm + rest + finish

    @staticmethod
    def _fresh_task(gid: str, rng: random.Random, level: int, used: set[str]):
        task = None
        for _ in range(30):
            task = generate(gid, rng, level)
            if task.signature not in used:
                return task
        return task  # sehr kleine Aufgabenräume: Wiederholung nach 30 Versuchen zulassen

    def _regenerate_unstarted_today(self) -> int:
        """Bei Übernahme 'sofort': unbearbeitete Aufgaben im heutigen Tagestraining neu zusammenstellen.

        Begonnene Aufgaben, Freitagskontrollen und Einstufungstests bleiben unberührt.
        """
        today = self.clock.today()
        sess = self.db.one("SELECT * FROM sessions WHERE day=? AND kind='daily' AND status='open' AND seq=0",
                           (today.isoformat(),))
        if not sess:
            return 0
        open_tasks = self.db.q("SELECT * FROM tasks WHERE session_id=? AND attempts=0 AND hint_level=0 "
                               "AND retry_of IS NULL ORDER BY pos", (sess["id"],))
        if not open_tasks:
            return 0
        cfg = self.config_for(today)
        try:
            plan = self.plan_for(today, "daily", cfg)
        except MathError:
            return 0
        done = Counter(r["subtopic_id"] for r in self.db.q(
            "SELECT subtopic_id FROM tasks WHERE session_id=? AND (attempts>0 OR hint_level>0) AND retry_of IS NULL",
            (sess["id"],)))
        want = []
        for tid, subs in plan["subtopics"].items():
            for sid, n in subs.items():
                k = max(0, n - done.get(sid, 0))
                done[sid] = max(0, done.get(sid, 0) - n)
                want += [(tid, sid)] * k
        rng = self._rng("regen", today, sess["id"], self.clock.iso())
        rng.shuffle(want)
        want = (want + [(r["topic_id"], r["subtopic_id"]) for r in open_tasks])[:len(open_tasks)]
        used = self._recent_signatures(today)
        gens = {r["id"]: r["generator"] for r in self.db.q("SELECT id, generator FROM subtopics")}
        for row, (tid, sid) in zip(open_tasks, want):
            level = self._level_for(cfg, tid, sid)
            task = self._fresh_task(gens[sid], rng, level, used)
            used.add(task.signature)
            self.db.x("UPDATE tasks SET topic_id=?, subtopic_id=?, generator=?, level=?, data=?, signature=? "
                      "WHERE id=?", (tid, sid, gens[sid], level, _j(task.as_dict()), task.signature, row["id"]))
        cfgsnap = json.loads(sess["config"])
        cfgsnap["regenerated_at"] = self.clock.iso()
        cfgsnap["plan"] = plan
        self.db.x("UPDATE sessions SET config=? WHERE id=?", (_j(cfgsnap), sess["id"]))
        return len(open_tasks)

    # ================================================================ Serien

    def _carry_day(self) -> str:
        """Vortag, dessen angefangene Serie kurz nach Mitternacht noch fertig werden darf ('' sonst)."""
        now = self.clock.now()
        if now.hour < CARRY_OVER_HOURS:
            return (now.date() - timedelta(days=1)).isoformat()
        return ""

    def _friday_carry_day(self) -> str:
        """0.1.31: Am Wochenende darf die angefangene Lernzielkontrolle vom Freitag noch fertig werden."""
        today = self.clock.today()
        if today.weekday() in (5, 6):
            return (today - timedelta(days=today.weekday() - 4)).isoformat()
        return ""

    def _carry_ok(self, s) -> bool:
        """Darf eine offene Serie eines früheren Tages heute noch bearbeitet werden?"""
        if s["status"] != "open":
            return False
        if s["day"] == self._carry_day():
            return True
        return s["kind"] == "friday" and s["day"] == self._friday_carry_day()

    def _carry_session(self):
        started = "AND EXISTS (SELECT 1 FROM tasks t JOIN attempts a ON a.task_id=t.id WHERE t.session_id=s.id) "
        cd = self._carry_day()
        if cd:
            row = self.db.one(
                "SELECT * FROM sessions s WHERE day=? AND status='open' AND kind IN ('daily','friday','extra') "
                + started + "ORDER BY id LIMIT 1", (cd,))
            if row:
                return row
        fd = self._friday_carry_day()
        if fd:
            return self.db.one("SELECT * FROM sessions s WHERE day=? AND status='open' AND kind='friday' "
                               + started + "ORDER BY id LIMIT 1", (fd,))
        return None

    def expire_old_sessions(self) -> int:
        today = self.clock.today().isoformat()
        keep = self._carry_session()
        cur = self.db.x("UPDATE sessions SET status='expired' WHERE status='open' AND day<? AND kind!='placement' "
                        "AND id!=?", (today, keep["id"] if keep else -1))
        fehlerheft.retire_old(self, self.clock.today())
        return cur.rowcount

    def today_state(self) -> dict:
        """Was steht heute an? Erzeugt nichts."""
        self.expire_old_sessions()
        today = self.clock.today()
        info = self.day_info(today)
        placement = self.db.get_meta("placement_required", False)
        sessions = [self._session_summary(r) for r in self.db.q(
            "SELECT * FROM sessions WHERE day=? ORDER BY id", (today.isoformat(),))]
        open_placement = self.db.one("SELECT * FROM sessions WHERE kind='placement' AND status='open' ORDER BY id DESC")
        extras = [self._session_summary(r) for r in self.db.q(
            "SELECT * FROM sessions WHERE kind='extra' AND status='open' ORDER BY id")]
        return {
            "date": today.isoformat(), "weekday": WEEKDAYS[today.weekday()], "kind": info["kind"],
            "free_reason": info["reason"], "free_label": info["label"],
            "placement_required": bool(placement) and info["kind"] is not None,
            "placement_open": self._session_summary(open_placement) if open_placement else None,
            "sessions": sessions, "extras": extras,
            "daily_plan": self.math_daily_count(today) if info["kind"] == "daily" else None,
            "carry": ({**self._session_summary(carry), "until": "sunday" if carry["day"] == self._friday_carry_day()
                       and carry["day"] != self._carry_day() else "1am"} if (carry := self._carry_session()) else None),
        }

    def start_today(self, user: str) -> dict:
        """Startet bzw. setzt die heutige Pflichtserie fort. Idempotent."""
        self.expire_old_sessions()
        today = self.clock.today()
        info = self.day_info(today)
        with self.db.tx():
            op = self.db.one("SELECT * FROM sessions WHERE kind='placement' AND status='open' ORDER BY id DESC")
            if op:
                return self.session_view(op["id"])
            carry = self._carry_session()
            if carry:  # kurz nach Mitternacht: erst die angefangene Serie von gestern fertig machen
                return self.session_view(carry["id"])
            if info["kind"] is None:
                raise MathError("Heute ist lernfrei.", 409)
            if self.db.get_meta("placement_required", False):
                # Eine neue Einstufung am selben Tag braucht eine eigene Nummer,
                # sonst würde die schon abgeschlossene wieder geöffnet.
                seq = (self.db.one("SELECT MAX(seq) m FROM sessions WHERE day=? AND kind='placement'",
                                   (today.isoformat(),))["m"])
                sid = self._create_session(today, "placement", 0 if seq is None else seq + 1)
                return self.session_view(sid)
            kind = info["kind"]
            row = self.db.one("SELECT * FROM sessions WHERE day=? AND kind=? AND seq=0", (today.isoformat(), kind))
            if row:
                return self.session_view(row["id"])
            sid = self._create_session(today, kind, 0)
            self.audit(user, "session_start", {"id": sid, "kind": kind})
        self.publish()
        return self.session_view(sid)

    def _create_session(self, day: date, kind: str, seq: int, plan: dict | None = None) -> int:
        cfg = self.config_for(day)
        plan = plan or self.plan_for(day, kind, cfg)
        snap = {"plan": plan, "settings": {k: self.settings[k] for k in
                                           ("daily_count", "friday_count", "placement_count",
                                            "daily_success_min", "friday_star_min")}}
        try:
            cur = self.db.x("INSERT INTO sessions(day,kind,seq,status,config,created_at) VALUES(?,?,?,'open',?,?)",
                            (day.isoformat(), kind, seq, _j(snap), self.clock.iso()))
        except Exception as exc:  # UNIQUE: gleichzeitig zweimal geöffnet
            row = self.db.one("SELECT id FROM sessions WHERE day=? AND kind=? AND seq=?", (day.isoformat(), kind, seq))
            if row:
                return row["id"]
            raise exc
        sid = cur.lastrowid
        self._make_tasks(sid, day, kind, plan, cfg, seq)
        if kind == "placement":
            self.db.set_meta("placement_required", False)
        return sid

    def release_extra(self, count: int, weights: dict[str, float] | None, user: str) -> dict:
        """Eltern geben eine zusätzliche, freiwillige Übung frei (ohne Stern)."""
        count = int(count)
        if not 1 <= count <= 30:
            raise MathError("Zusatzübungen: 1 bis 30 Aufgaben")
        today = self.clock.today()
        cfg = self.config_for(today)
        usable = self._usable(cfg)
        w = {k: float(v) for k, v in (weights or {}).items() if k in usable and float(v) > 0} or \
            {tid: cfg["topics"][tid].get("weight") or 1 for tid in usable}
        if not w:
            raise MathError("Kein aktives Thema verfügbar", 409)
        counts, explain = allocate(count, w)
        subs = {tid: allocate(n, {sid: 1 for sid in usable[tid]})[0] for tid, n in counts.items() if n}
        plan = {"total": count, "topics": {k: v for k, v in counts.items() if v}, "subtopics": subs,
                "explain": ["Zusätzliche freiwillige Übung, freigegeben von den Eltern."] + explain}
        with self.db.tx():
            seq = (self.db.one("SELECT MAX(seq) m FROM sessions WHERE day=? AND kind='extra'",
                               (today.isoformat(),))["m"] or 0) + 1
            sid = self._create_session(today, "extra", seq, plan)
            self.audit(user, "extra_release", {"session": sid, "count": count})
        return {"session_id": sid}

    def start_extra(self, session_id: int) -> dict:
        row = self.db.one("SELECT * FROM sessions WHERE id=? AND kind='extra'", (session_id,))
        if not row:
            raise MathError("Diese Zusatzübung gibt es nicht.", 404)
        return self.session_view(session_id)

    # ---------------------------------------------------------------- 0.1.37: Ferien-Fitness

    FERIEN_MIN, FERIEN_MAX = 4, 12   # Grenzen der Aufgabenzahl

    def is_ferien_day(self, day: date) -> bool:
        """Ferientag Mo–Fr: lernfrei wegen Schulferien (Ferien-Sensor oder eigener lernfreier Tag mit „Ferien“ im Grund)."""
        info = self.day_info(day)
        return day.weekday() < 5 and info["reason"] == "free" and "ferien" in (info["label"] or "").lower()

    def ferien_count(self, day: date) -> tuple[int, int]:
        """(Aufgaben, Minuten): so viele Aufgaben, wie in die eingestellte Zeit passen (gemessene Zeit je Aufgabe)."""
        minutes = int(self.settings.get("ferien_minuten") or 10)
        sec, _ = self.math_seconds_per_task(day)
        n = max(self.FERIEN_MIN, min(self.FERIEN_MAX, round(minutes * 60 / max(30.0, sec))))
        return n, minutes

    def _ferien_session(self, day: date):
        for r in self.db.q("SELECT * FROM sessions WHERE day=? AND kind='extra' ORDER BY id", (day.isoformat(),)):
            if self._plan_of(r).get("mode") == "ferien":
                return r
        return None

    def ferien_state(self) -> dict | None:
        """Für die Startseite des Kindes: gibt es heute Ferien-Fitness, und wie weit ist sie?"""
        today = self.clock.today()
        row = self._ferien_session(today)
        if not row and not (self.settings.get("ferien_fitness", True) and self.is_ferien_day(today)):
            return None
        if not row and not self._usable(self.config_for(today)):
            return None
        n, minutes = self.ferien_count(today)
        return {"count": n, "minutes": minutes, "session": self._session_summary(row) if row else None,
                "days": self.ferien_days()}

    def ferien_days(self) -> int:
        """An wie vielen Tagen die Ferien-Fitness geschafft wurde (für Abzeichen)."""
        return len({r["day"] for r in self.db.q("SELECT day, config FROM sessions WHERE kind='extra' AND status='completed'")
                    if self._plan_of(r).get("mode") == "ferien"})

    def start_ferien(self, user: str) -> dict:
        """Ferien-Fitness starten oder fortsetzen. Freiwillig, ohne Stern, einmal am Tag."""
        today = self.clock.today()
        with self.db.tx():
            row = self._ferien_session(today)
            if row:
                return {"session_id": row["id"]}
            if not self.settings.get("ferien_fitness", True):
                raise MathError("Ferien-Fitness ist ausgeschaltet.", 409)
            if not self.is_ferien_day(today):
                raise MathError("Ferien-Fitness gibt es nur an Ferientagen von Montag bis Freitag.", 409)
            n, minutes = self.ferien_count(today)
            plan = self.plan_for(today, "extra", total=n)
            plan.update({"mode": "ferien", "minutes": minutes,
                         "explain": [f"Ferien-Fitness: {n} Aufgaben, etwa {minutes} Minuten, freiwillig und ohne Stern. "
                                     "Unsichere und lange nicht geübte Themen kommen öfter, dazu fällige Aufgaben aus dem "
                                     "Fehlerheft."] + plan.get("explain", [])})
            seq = (self.db.one("SELECT MAX(seq) m FROM sessions WHERE day=? AND kind='extra'",
                               (today.isoformat(),))["m"] or 0) + 1
            sid = self._create_session(today, "extra", seq, plan)
            self.audit(user, "ferien_start", {"session": sid, "count": n})
        self.publish()
        return {"session_id": sid}

    # ---------------------------------------------------------------- Probe-Klassenarbeit

    @staticmethod
    def _plan_of(session_row) -> dict:
        return (json.loads(session_row["config"]) if session_row["config"] else {}).get("plan") or {}

    def _is_probe(self, session_row) -> bool:
        return self._plan_of(session_row).get("mode") == "probe"

    def probe_topics(self) -> list[dict]:
        usable = self._usable(self.config_for(self.clock.today()))
        return [{"id": tid, "name": self._topic_name(tid), "subtopics": len(sids)} for tid, sids in
                sorted(usable.items(), key=lambda kv: self._topic_name(kv[0]))]

    def start_probe(self, topic_id: str, user: str) -> dict:
        """Probe-Klassenarbeit: 10 gemischte Aufgaben zu einem Thema, 20 Minuten, ein Versuch pro Aufgabe.

        Ohne Hilfe und ohne Rückmeldung während der Arbeit, am Ende eine Note als Einschätzung.
        Zählt nicht für Sterne, Stufen oder das Fehlerheft.
        """
        today = self.clock.today()
        usable = self._usable(self.config_for(today))
        if topic_id not in usable:
            raise MathError("Dieses Thema ist gerade nicht aktiv.", 409)
        open_probe = [r for r in self.db.q("SELECT * FROM sessions WHERE kind='extra' AND status='open' AND day=?",
                                           (today.isoformat(),)) if self._is_probe(r)]
        if open_probe:
            return {"session_id": open_probe[0]["id"]}
        subs = allocate(PROBE_COUNT, {sid: 1 for sid in usable[topic_id]})[0]
        n1, n3 = round(PROBE_COUNT * 0.3), round(PROBE_COUNT * 0.3)
        levels = [1] * n1 + [2] * (PROBE_COUNT - n1 - n3) + [3] * n3
        ends = self.clock.now() + timedelta(minutes=PROBE_MINUTES)
        plan = {"total": PROBE_COUNT, "topics": {topic_id: PROBE_COUNT}, "subtopics": {topic_id: {k: v for k, v in subs.items() if v}},
                "mode": "probe", "levels": levels, "minutes": PROBE_MINUTES, "ends_at": ends.isoformat(),
                "topic": topic_id, "topic_name": self._topic_name(topic_id),
                "explain": [f"Probe-Klassenarbeit {self._topic_name(topic_id)}: {PROBE_COUNT} Aufgaben, "
                            f"{PROBE_MINUTES} Minuten, von leicht nach schwer."]}
        with self.db.tx():
            seq = (self.db.one("SELECT MAX(seq) m FROM sessions WHERE day=? AND kind='extra'",
                               (today.isoformat(),))["m"] or 0) + 1
            sid = self._create_session(today, "extra", seq, plan)
            self.audit(user, "probe_start", {"session": sid, "topic": topic_id})
        return {"session_id": sid}

    def _probe_timeout(self, session_row) -> bool:
        """Zeit abgelaufen: offene Aufgaben zählen als falsch, die Arbeit wird abgegeben."""
        if session_row["status"] != "open" or not self._is_probe(session_row):
            return False
        ends = datetime.fromisoformat(self._plan_of(session_row)["ends_at"])
        if self.clock.now() < ends + timedelta(seconds=PROBE_GRACE_SECONDS):
            return False
        with self.db.tx():
            self.db.x("UPDATE tasks SET status='done', first_correct=0, final_correct=0 "
                      "WHERE session_id=? AND status='open'", (session_row["id"],))
            fresh = self.db.one("SELECT status FROM sessions WHERE id=?", (session_row["id"],))
            if fresh["status"] == "open":
                self._finish_session(session_row["id"], timeout=True)
        return True

    def _probe_result(self, session_id: int, timeout: bool) -> dict:
        rows = self.db.q("SELECT t.*, s.name sname FROM tasks t JOIN subtopics s ON s.id=t.subtopic_id "
                         "WHERE t.session_id=? AND t.retry_of IS NULL ORDER BY t.pos", (session_id,))
        by: dict[str, dict] = {}
        for r in rows:
            b = by.setdefault(r["subtopic_id"], {"subtopic": r["sname"], "n": 0, "correct": 0})
            b["n"] += 1
            b["correct"] += r["final_correct"] or 0
        correct = sum(r["final_correct"] or 0 for r in rows)
        answered = sum(1 for r in rows if r["attempts"])
        s = self.db.one("SELECT created_at FROM sessions WHERE id=?", (session_id,))
        used = int((self.clock.now() - datetime.fromisoformat(s["created_at"])).total_seconds())
        return {"grade": grade_for(correct, len(rows)), "correct": correct, "answered": answered,
                "timeout": timeout, "seconds": min(used, PROBE_MINUTES * 60),
                "by_subtopic": sorted(by.values(), key=lambda b: b["correct"] / b["n"])}

    def require_placement(self, user: str) -> None:
        self.db.set_meta("placement_required", True)
        self.audit(user, "placement_required", {})

    # Lernverlauf: was beim Neuanfang gelöscht wird. Themen, Einstellungen, Namen, Wochenpläne,
    # lernfreie Tage, „Hatten wir noch nicht“, Schulnoten und das Protokoll bleiben.
    RESET_TABLES = ("attempts", "blitz_items", "blitz_rounds", "review_items", "tasks", "sessions",
                    "skills", "weekly_reports")
    RESET_STAR_TABLES = ("star_ledger", "rewards", "badges")
    # Tabellen ohne eigene Fachspalte hängen an einer Tabelle mit Fachspalte
    RESET_WHERE = {"attempts": "task_id IN (SELECT id FROM tasks WHERE subject_id=?)",
                   "blitz_items": "round_id IN (SELECT id FROM blitz_rounds WHERE subject_id=?)"}

    def reset_progress(self, user: str, keep_stars: bool = True) -> dict:
        """Neu anfangen: Lernverlauf löschen, Stufen zurück, Einstufungstest beim nächsten Öffnen."""
        tables = self.RESET_TABLES + (() if keep_stars else self.RESET_STAR_TABLES)
        counts = {}
        with self.db.lock:
            for t in tables:
                # Neu anfangen betrifft nur Mathematik; Daten und Sterne anderer Fächer bleiben
                where = self.RESET_WHERE.get(t, "subject_id=?")
                counts[t] = self.db.one(f"SELECT COUNT(*) c FROM {t} WHERE {where}", (MATH,))["c"]
                self.db.x(f"DELETE FROM {t} WHERE {where}", (MATH,))
        self.db.set_meta("placement_required", True)
        self.audit(user, "reset_progress", {"keep_stars": keep_stars, "sessions": counts.get("sessions", 0),
                                             "tasks": counts.get("tasks", 0)})
        try:
            self.publish()
        except Exception:  # noqa: BLE001  Home Assistant ist optional
            pass
        return {"ok": True, "deleted": counts, "keep_stars": keep_stars}

    # ---------------------------------------------------------------- Ansichten

    def _session_summary(self, row) -> dict:
        stats = self.db.one(
            "SELECT COUNT(*) n, SUM(status='done') done, SUM(COALESCE(first_correct,0)) fc, "
            "SUM(COALESCE(final_correct,0)) fin FROM tasks WHERE session_id=? AND retry_of IS NULL", (row["id"],))
        plan = (json.loads(row["config"]) if row["config"] else {}).get("plan") or {}
        extra = {"mode": plan["mode"], "ends_at": plan.get("ends_at"), "probe_topic": plan.get("topic_name"),
                 "seconds_left": max(0, int((datetime.fromisoformat(plan["ends_at"]) - self.clock.now()).total_seconds()))
                 if plan.get("ends_at") else None} if plan.get("mode") else {}
        return {**extra, "id": row["id"], "day": row["day"], "kind": row["kind"], "status": row["status"],
                "total": stats["n"], "done": stats["done"] or 0, "first_correct": stats["fc"] or 0,
                "final_correct": self._effective_correct(row["id"]),
                "result": json.loads(row["result"]) if row["result"] else None,
                "retry_used": bool(row["retry_used"])}

    def _effective_correct(self, session_id: int) -> int:
        """Richtig nach Nachbearbeitung: Original oder dessen Wiederholung richtig."""
        rows = self.db.q("SELECT id, final_correct, retry_of FROM tasks WHERE session_id=?", (session_id,))
        ok = {r["id"]: bool(r["final_correct"]) for r in rows if r["retry_of"] is None}
        for r in rows:
            if r["retry_of"] is not None and r["final_correct"]:
                ok[r["retry_of"]] = True
        return sum(ok.values())

    def _task_public(self, row, reveal: bool = False) -> dict:
        data = json.loads(row["data"])
        done = row["status"] == "done"
        attempts = [dict(a) for a in self.db.q("SELECT n, answer, status, code, created_at FROM attempts WHERE task_id=? ORDER BY n",
                                               (row["id"],))]
        for a in attempts:
            a["answer"] = json.loads(a["answer"])
        hints = data["hints"][:row["hint_level"]]
        show_steps = bool(row["steps_shown"]) or done or reveal
        out = {
            "id": row["id"], "pos": row["pos"], "topic_id": row["topic_id"], "subtopic_id": row["subtopic_id"],
            "level": row["level"], "level_name": LEVEL_NAMES.get(row["level"], ""),
            "prompt": data["prompt"], "input": data["input"], "unit": data.get("unit", ""),
            "status": row["status"], "attempts": row["attempts"], "max_attempts": MAX_ATTEMPTS,
            "first_correct": row["first_correct"], "final_correct": row["final_correct"],
            "hints": hints, "hints_total": len(data["hints"]),
            "steps": data["steps"] if show_steps and row["attempts"] > 0 or reveal else [],
            "written": data.get("written") if show_steps and row["attempts"] > 0 or reveal else None,
            "solution": data["solution"] if done or reveal else None,
            "history": attempts, "retry_of": row["retry_of"],
            "review": bool(data.get("review_id")),
            # Bild als Hilfe: zusammen mit dem ersten Hinweis (nie vor dem ersten Versuch oder der Bitte um Hilfe)
            "visual": data.get("visual") if (row["hint_level"] > 0 or done or reveal) else None,
            "can_get_steps": row["attempts"] >= 1 and not row["steps_shown"] and not done,
            # Leeres Rechenkästchen zum Selbstrechnen (nur beim neuen Raster, solange die Aufgabe offen ist)
            "grid_blank": _blank(data.get("written")) if not done and not reveal else None,
            "result_hidden": False,
            # 0.1.37: Zeichnung zum Ziehen und Setzen; die richtige Stelle erst, wenn die Aufgabe fertig ist
            "board": data.get("board"),
            "board_solution": _board_solution(data) if done or reveal else None,
            # 0.1.54: Rechenweg Zeile für Zeile: Startzeile und die zuletzt abgegebenen Zeilen mit Ergebnis der Prüfung
            "lines": {"kind": data["lines"]["kind"], "start": data["lines"]["start"],
                      "vars": rechenweg.variables(data["lines"])} if data.get("lines") else None,
            "work": _work(data, attempts),
        }
        if not done and not reveal and out["steps"]:
            # Noch ein Versuch offen: Rechenweg ohne den letzten Schritt (dort steht das Ergebnis)
            out["steps"], out["written"] = _without_result(out["steps"], out["written"], data.get("reveal"))
            out["result_hidden"] = True
        return out

    def _durations(self, session_row) -> tuple[dict, dict]:
        """Bearbeitungszeit aus den Zeitpunkten der Antworten, rückwirkend berechenbar.

        Jede Antwort zählt die Zeit seit der vorigen Antwort der Serie (bei der ersten
        seit dem Start der Serie). Lücken über PAUSE_SECONDS gelten als Pause und
        zählen nicht mit.
        """
        rows = self.db.q("SELECT a.task_id, a.created_at FROM attempts a JOIN tasks t ON t.id=a.task_id "
                         "WHERE t.session_id=? ORDER BY a.created_at, a.id", (session_row["id"],))
        per_task: dict[int, dict] = {}
        prev = datetime.fromisoformat(session_row["created_at"])
        active = 0
        pauses = 0
        breaks = self._etappe_breaks(session_row)
        for r in rows:
            ts = datetime.fromisoformat(r["created_at"])
            gap = max(0, int((ts - prev).total_seconds()) - self._break_overlap(breaks, prev, ts))
            d = per_task.setdefault(r["task_id"], {"seconds": 0, "pause": False})
            if gap > PAUSE_SECONDS:
                d["pause"] = True
                pauses += 1
            else:
                d["seconds"] += gap
                active += gap
            prev = ts
        end = session_row["completed_at"] or (rows[-1]["created_at"] if rows else None)
        total = (max(0, int((datetime.fromisoformat(end) - datetime.fromisoformat(session_row["created_at"]))
                            .total_seconds())) if end else None)
        return per_task, {"active_seconds": active if rows else None, "elapsed_seconds": total,
                          "pauses": pauses, "started_at": session_row["created_at"],
                          "completed_at": session_row["completed_at"]}

    def session_view(self, session_id: int, reveal: bool = False) -> dict:
        row = self.db.one("SELECT * FROM sessions WHERE id=?", (session_id,))
        if not row:
            raise MathError("Serie nicht gefunden", 404)
        if self._probe_timeout(row):
            row = self.db.one("SELECT * FROM sessions WHERE id=?", (session_id,))
        tasks = self.db.q("SELECT * FROM tasks WHERE session_id=? ORDER BY pos", (session_id,))
        summary = self._session_summary(row)
        current = next((t for t in tasks if t["status"] == "open"), None)
        cfg = json.loads(row["config"])
        names = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM topics")}
        snames = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM subtopics")}
        per_task, timing = self._durations(row)
        out = {
            **summary,
            "timing": timing,
            "plan": cfg.get("plan"),
            "current": self._task_public(current, reveal) if current else None,
            "tasks": [{**self._task_public(t, reveal or row["status"] != "open"),
                       "topic_name": names.get(t["topic_id"], t["topic_id"]),
                       "subtopic_name": snames.get(t["subtopic_id"], t["subtopic_id"]),
                       "time": per_task.get(t["id"])} for t in tasks],
            "topic_names": names,
            "not_taught": self.not_taught_for_session(session_id),
            "can_retry": (row["status"] == "completed" and not row["retry_used"] and row["kind"] in ("daily", "friday")
                          and (row["day"] == self.clock.today().isoformat()
                               or (row["kind"] == "friday" and row["day"] == self._friday_carry_day()))
                          and summary["final_correct"] < summary["total"]),
        }
        clock = self._daily_clock(row, tasks, timing)
        if clock:
            out["clock"] = clock
        et = self._etappen(row, tasks)
        if et:
            out["etappen"] = et
        if self._is_probe(row) and row["status"] == "open" and not reveal:
            # Wie in einer echten Arbeit: während der Arbeit keine Rückmeldung, ob etwas richtig war
            for t in out["tasks"]:
                for k in ("first_correct", "final_correct", "solution", "history"):
                    t[k] = None if k != "history" else []
                t["steps"], t["written"], t["work"] = [], None, None
            if out["current"]:
                out["current"]["max_attempts"] = 1
                out["current"]["hints_total"] = 0
        return out

    # ---------------------------------------------------------------- 0.1.29: Zeit im Tagestraining

    def _daily_clock(self, row, tasks, timing: dict) -> dict | None:
        """Übungszeit des laufenden Tagestrainings: wie lange schon, wie lange noch, darf Schluss sein?

        Gezählt wird die aktive Zeit (lange Pausen zählen nicht) plus die Zeit seit der letzten Antwort,
        solange sie keine Pause ist. Ab der Höchstzeit (45 Minuten) darf das Kind die Serie beenden,
        sobald die aktuelle Aufgabe noch nicht angefangen ist und mindestens MATH_DAILY_MIN Aufgaben fertig sind.
        """
        if row["kind"] != "daily" or row["status"] != "open" or row["retry_used"] or self._is_probe(row):
            return None
        last = self.db.one("SELECT MAX(a.created_at) m FROM attempts a JOIN tasks t ON t.id=a.task_id "
                           "WHERE t.session_id=?", (row["id"],))["m"] or row["created_at"]
        try:
            now = self.clock.now()
            gap = (now - datetime.fromisoformat(last)).total_seconds()
            gap -= self._break_overlap(self._etappe_breaks(row), datetime.fromisoformat(last), now)
        except (TypeError, ValueError):
            gap = 0
        active = (timing.get("active_seconds") or 0) + (gap if 0 < gap <= PAUSE_SECONDS else 0)
        originals = [t for t in tasks if t["retry_of"] is None]
        done = [t for t in originals if t["status"] == "done"]
        left = len(originals) - len(done)
        per_task, _ = self._durations(row)
        own = [d["seconds"] for tid, d in per_task.items() if not d["pause"] and d["seconds"] > 0]
        sec = sum(own) / len(own) if len(own) >= 3 else self.math_seconds_per_task(date.fromisoformat(row["day"]))[0]
        limit = self.MATH_MINUTES + self.MATH_TOLERANCE
        current = next((t for t in tasks if t["status"] == "open"), None)
        return {"active_seconds": int(active), "limit_minutes": limit,
                "left_minutes": max(1, round(left * sec / 60)) if left else 0,
                "over": active >= limit * 60,
                "can_end": bool(active >= limit * 60 and len(done) >= self.MATH_DAILY_MIN and current is not None
                                and current["attempts"] == 0 and current["retry_of"] is None)}

    # ---------------------------------------------------------------- 0.1.36: Etappen im Tagestraining

    def _etappe_marks(self, row, tasks) -> list[int]:
        """Nach so vielen fertigen Aufgaben endet eine Etappe (ohne die letzte, die endet mit der Serie)."""
        if row["kind"] != "daily" or self._is_probe(row):
            return []
        n = int(self.settings.get("etappen", 3) or 0)
        total = sum(1 for t in tasks if t["retry_of"] is None)
        if n < 2 or total < ETAPPE_MIN_TASKS:
            return []
        return sorted({round(total * k / n) for k in range(1, n)} - {0, total})

    def _etappen(self, row, tasks) -> dict | None:
        """Etappen des laufenden Tagestrainings: Grenzen für den Fortschrittsbalken und ob gerade eine geschafft ist.

        Eine Etappe gilt als geschafft, sobald so viele Aufgaben fertig sind und die nächste noch nicht angefangen
        ist. Dann zeigt die Kinderseite „Etappe geschafft“ mit „Weiter“ oder einer kurzen Pause. Was schon gezeigt
        wurde, steht in der Serie (``config.etappen``) und kommt nach dem Neuladen nicht wieder.
        """
        marks = self._etappe_marks(row, tasks)
        if not marks:
            return None
        originals = [t for t in tasks if t["retry_of"] is None]
        done = sum(1 for t in originals if t["status"] == "done")
        current = next((t for t in originals if t["status"] == "open"), None)
        reached = [k for k, b in enumerate(marks, 1) if done >= b]
        seen = (json.loads(row["config"] or "{}").get("etappen") or {})
        out = {"marks": marks, "of": len(marks) + 1, "now": len(reached) + 1, "pending": None}
        if (row["status"] == "open" and not row["retry_used"] and reached and current is not None
                and current["attempts"] == 0):
            k = reached[-1]
            info = seen.get(str(k)) or {}
            if not info.get("weiter"):
                p = info.get("pause_from")
                left = None
                if p:
                    left = max(0, ETAPPE_PAUSE_SECONDS - int((self.clock.now() - datetime.fromisoformat(p)).total_seconds()))
                out["pending"] = {"n": k, "of": len(marks) + 1, "done": done, "total": len(originals),
                                  "pause_seconds": ETAPPE_PAUSE_SECONDS, "pause_left": left}
        return out

    def _etappe_breaks(self, row) -> list[tuple[datetime, datetime]]:
        """Pausen zwischen Etappen, die nicht als Übungszeit zählen (höchstens PAUSE_SECONDS lang)."""
        try:
            cfg = json.loads(row["config"] or "{}")
        except (KeyError, IndexError, TypeError, ValueError):
            return []
        out = []
        for info in (cfg.get("etappen") or {}).values():
            if not info.get("pause_from"):
                continue
            a = datetime.fromisoformat(info["pause_from"])
            b = datetime.fromisoformat(info["pause_to"]) if info.get("pause_to") else a + timedelta(seconds=ETAPPE_PAUSE_SECONDS)
            out.append((a, min(b, a + timedelta(seconds=PAUSE_SECONDS))))
        return out

    @staticmethod
    def _break_overlap(breaks, a: datetime, b: datetime) -> int:
        return sum(max(0, int((min(b, y) - max(a, x)).total_seconds())) for x, y in breaks)

    def etappe(self, session_id: int, n: int, pause: bool = False) -> dict:
        """Etappe geschafft: „Weiter“ (weiterrechnen) oder „Pause“ (zählt nicht als Übungszeit)."""
        with self.db.tx():
            row = self.db.one("SELECT * FROM sessions WHERE id=?", (session_id,))
            if not row:
                raise MathError("Serie nicht gefunden", 404)
            tasks = self.db.q("SELECT * FROM tasks WHERE session_id=? ORDER BY pos", (session_id,))
            et = self._etappen(row, tasks)
            if not et or not et["pending"] or et["pending"]["n"] != int(n):
                return self.session_view(session_id)   # schon erledigt oder doppelt angetippt: nichts tun
            cfg = json.loads(row["config"] or "{}")
            info = (cfg.setdefault("etappen", {})).setdefault(str(int(n)), {})
            now = self.clock.iso()
            if pause:
                info.setdefault("pause_from", now)
            else:
                if info.get("pause_from") and not info.get("pause_to"):
                    info["pause_to"] = now
                info["weiter"] = now
            self.db.x("UPDATE sessions SET config=? WHERE id=?", (_j(cfg), session_id))
        return self.session_view(session_id)

    def finish_early(self, session_id: int) -> dict:
        """Tagestraining nach der Höchstzeit beenden: Unangefangene Aufgaben fallen weg.

        Der Stern richtet sich dann nach den bearbeiteten Aufgaben (gleicher Anteil wie sonst, 80 %).
        """
        with self.db.tx():
            row = self.db.one("SELECT * FROM sessions WHERE id=?", (session_id,))
            if not row:
                raise MathError("Serie nicht gefunden", 404)
            if row["day"] not in (self.clock.today().isoformat(), self._carry_day()):
                raise MathError("Diese Serie gehört zu einem anderen Tag.", 409)
            tasks = self.db.q("SELECT * FROM tasks WHERE session_id=? ORDER BY pos", (session_id,))
            _, timing = self._durations(row)
            clock = self._daily_clock(row, tasks, timing)
            if not clock or not clock["can_end"]:
                raise MathError("Die Übungszeit ist noch nicht um. Mach noch ein bisschen weiter!", 409)
            dropped = [t["id"] for t in tasks if t["status"] == "open" and t["attempts"] == 0 and t["retry_of"] is None]
            for tid in dropped:
                self.db.x("DELETE FROM attempts WHERE task_id=?", (tid,))
                self.db.x("DELETE FROM tasks WHERE id=?", (tid,))
            finished = self._finish_session(session_id)
            finished["ended_early"] = {"dropped": len(dropped), "minutes": round(clock["active_seconds"] / 60)}
            self.db.x("UPDATE sessions SET result=? WHERE id=?", (_j(finished), session_id))
        self.publish()
        self._notify_finished(session_id, finished)
        return self.session_view(session_id)

    # ---------------------------------------------------------------- Antworten

    def _load_task_for_child(self, task_id: int):
        t = self.db.one("SELECT * FROM tasks WHERE id=?", (task_id,))
        if not t:
            raise MathError("Aufgabe nicht gefunden", 404)
        s = self.db.one("SELECT * FROM sessions WHERE id=?", (t["session_id"],))
        if s["status"] == "expired":
            raise MathError("Diese Serie ist abgelaufen.", 409)
        if s["status"] == "completed" and t["retry_of"] is None:
            raise MathError("Diese Serie ist schon abgeschlossen.", 409)
        weekend_friday = s["kind"] == "friday" and s["day"] == self._friday_carry_day() and (
            s["status"] == "open" or t["retry_of"] is not None)
        if s["kind"] != "placement" and s["day"] != self.clock.today().isoformat() and not (
                self._carry_ok(s) or weekend_friday):
            raise MathError("Diese Serie gehört zu einem anderen Tag.", 409)
        first_open = self.db.one("SELECT id FROM tasks WHERE session_id=? AND status='open' ORDER BY pos LIMIT 1",
                                 (s["id"],))
        if t["status"] == "open" and first_open and first_open["id"] != t["id"]:
            raise MathError("Bitte bearbeite die Aufgaben der Reihe nach.", 409)
        return t, s

    def answer(self, task_id: int, payload: dict, attempt_no: int | None = None) -> dict:
        trow = self.db.one("SELECT session_id FROM tasks WHERE id=?", (task_id,))
        srow = self.db.one("SELECT * FROM sessions WHERE id=?", (trow["session_id"],)) if trow else None
        if srow and self._probe_timeout(srow):
            raise MathError("Die Zeit ist um. Deine Probearbeit wurde abgegeben.", 409)
        with self.db.tx():
            t, s = self._load_task_for_child(task_id)
            probe = self._is_probe(s)
            if t["status"] == "done":
                return {"result": None, "duplicate": True, "task": self._task_public(t),
                        "session": self._session_summary(s)}
            if attempt_no is not None and int(attempt_no) != t["attempts"] + 1:
                # doppelt abgeschickt (z. B. Doppeltipp oder Neuladen): nichts doppelt speichern
                return {"result": None, "duplicate": True, "task": self._task_public(t),
                        "session": self._session_summary(s)}
            data = json.loads(t["data"])
            payload = dict(payload) if isinstance(payload, dict) else {}
            lines = rechenweg.clean_lines(payload.pop("lines", None)) if data.get("lines") else []
            payload.pop("lines", None)
            res = _safe_check(data["answer"], payload)
            if lines:   # 0.1.54: der Rechenweg wird mit der Antwort gespeichert, zählt aber nicht für richtig oder falsch
                payload["lines"] = lines
            if not res.counts:
                return {"result": res.as_dict(), "task": self._task_public(t), "session": self._session_summary(s)}
            n = t["attempts"] + 1
            self.db.x("INSERT INTO attempts(task_id,n,answer,status,code,created_at) VALUES(?,?,?,?,?,?)",
                      (t["id"], n, _j(payload), res.status, res.code, self.clock.iso()))
            first = t["first_correct"] if n > 1 else int(res.correct)
            done = res.correct or n >= (1 if probe else MAX_ATTEMPTS)
            hint_level = t["hint_level"]
            steps_shown = t["steps_shown"]
            if not res.correct and not done:
                if n == 1:
                    hint_level = max(hint_level, 1)  # nach dem ersten Fehler: Hinweis
                else:
                    steps_shown = 1  # nach dem zweiten Fehler: Schritt-für-Schritt
            self.db.x("UPDATE tasks SET attempts=?, first_correct=?, final_correct=?, status=?, hint_level=?, "
                      "steps_shown=? WHERE id=?",
                      (n, first, int(res.correct) if done else None, "done" if done else "open",
                       hint_level, steps_shown, t["id"]))
            finished = None
            if done:
                fehlerheft.enqueue(self, self.db.one("SELECT * FROM tasks WHERE id=?", (t["id"],)), s)
                left = self.db.one("SELECT COUNT(*) c FROM tasks WHERE session_id=? AND status='open'", (s["id"],))["c"]
                if left == 0:
                    finished = self._finish_session(s["id"])
            t2 = self.db.one("SELECT * FROM tasks WHERE id=?", (t["id"],))
            s2 = self.db.one("SELECT * FROM sessions WHERE id=?", (s["id"],))
            out = {"result": res.as_dict(), "task": self._task_public(t2), "session": self._session_summary(s2),
                   "finished": finished}
        if finished:
            self.publish()
            self._notify_finished(s["id"], finished)
        return out

    # ---------------------------------------------------------------- "Hatten wir noch nicht"

    NOT_TAUGHT_MAX = 3  # pro Serie

    def paused_subtopics(self) -> set[str]:
        return {r["subtopic_id"] for r in self.db.q("SELECT DISTINCT subtopic_id FROM not_taught WHERE status='open'")}

    def not_taught(self, task_id: int) -> dict:
        """Kind meldet: Das hatten wir noch nicht im Unterricht.

        Die Aufgabe zählt nicht und wird durch eine Aufgabe aus einem anderen Unterthema
        ersetzt. Das Unterthema pausiert, bis die Eltern es wieder freigeben.
        """
        with self.db.tx():
            t, s = self._load_task_for_child(task_id)
            if self._is_probe(s):
                raise MathError("In der Probearbeit geht das nicht. Lass die Aufgabe einfach leer.", 409)
            if t["status"] != "open":
                raise MathError("Diese Aufgabe ist schon fertig.", 409)
            if t["retry_of"] is not None:
                raise MathError("Bei der Nachbearbeitung geht das nicht.", 409)
            used_n = self.db.one("SELECT COUNT(*) c FROM not_taught WHERE session_id=?", (s["id"],))["c"]
            placement = s["kind"] == "placement"
            # Beim Einstufungstest darf das Kind alles überspringen, was es noch nicht hatte.
            if not placement and used_n >= self.NOT_TAUGHT_MAX:
                raise MathError(f"Das geht höchstens {self.NOT_TAUGHT_MAX}-mal pro Serie. "
                                "Versuch es einfach, der Hinweis hilft dir.", 409)
            data = json.loads(t["data"])
            self.db.x("INSERT INTO not_taught(subtopic_id,topic_id,generator,prompt,session_id,task_pos,attempts,created_at) "
                      "VALUES(?,?,?,?,?,?,?,?)", (t["subtopic_id"], t["topic_id"], t["generator"], data["prompt"],
                                                  s["id"], t["pos"], t["attempts"], self.clock.iso()))
            cfg = json.loads(s["config"])
            day = date.fromisoformat(s["day"])
            usable = self._usable(self.config_for(day))
            usable = {tid: [x for x in subs if x != t["subtopic_id"]] for tid, subs in usable.items()}
            usable = {tid: subs for tid, subs in usable.items() if subs}
            if not usable and placement:
                # Nichts mehr übrig: Aufgabe fällt weg, die Einstufung wird entsprechend kürzer.
                self.db.x("DELETE FROM attempts WHERE task_id=?", (t["id"],))
                self.db.x("DELETE FROM tasks WHERE id=?", (t["id"],))
                for r in self.db.q("SELECT id, pos FROM tasks WHERE session_id=? AND pos>? ORDER BY pos", (s["id"], t["pos"])):
                    self.db.x("UPDATE tasks SET pos=? WHERE id=?", (r["pos"] - 1, r["id"]))
                left = self.db.one("SELECT COUNT(*) c FROM tasks WHERE session_id=? AND status='open'", (s["id"],))["c"]
                if left == 0:
                    self._finish_session(s["id"])
                sub = self.db.one("SELECT name FROM subtopics WHERE id=?", (t["subtopic_id"],))
                usable = None
            elif not usable:
                raise MathError(f"Es gibt gerade kein anderes Thema. Sag {self.eltern('dat')} Bescheid.", 409)
            if usable is not None:
                rng = self._rng("not_taught", s["id"], t["pos"], used_n)
                plan_topics = (cfg.get("plan") or {}).get("topics") or {}
                weights = [(tid, (plan_topics.get(tid) or 0) + 1) for tid in sorted(usable)]
                tid = rng.choices([w[0] for w in weights], [w[1] for w in weights])[0]
                sid = rng.choice(usable[tid])
                gen = self.db.one("SELECT generator FROM subtopics WHERE id=?", (sid,))["generator"]
                level = 2 if s["kind"] == "placement" else self._level_for(self.config_for(day), tid, sid)
                task = self._fresh_task(gen, rng, level, self._recent_signatures(day))
                self.db.x("DELETE FROM attempts WHERE task_id=?", (t["id"],))
                self.db.x("UPDATE tasks SET topic_id=?, subtopic_id=?, generator=?, level=?, data=?, signature=?, attempts=0, "
                          "first_correct=NULL, final_correct=NULL, hint_level=0, steps_shown=0, hint_before_first=0 WHERE id=?",
                          (tid, sid, gen, level, _j(task.as_dict()), task.signature, t["id"]))
                sub = self.db.one("SELECT name FROM subtopics WHERE id=?", (t["subtopic_id"],))
        self._event("nicht_im_unterricht", {"unterthema": sub["name"] if sub else t["subtopic_id"],
                                             "aufgabe": data["prompt"]})
        if usable is None:
            self.publish()
        return self.session_view(s["id"])

    def not_taught_list(self) -> list[dict]:
        names = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM topics")}
        snames = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM subtopics")}
        out: dict[str, dict] = {}
        for r in self.db.q("SELECT * FROM not_taught WHERE status='open' ORDER BY id"):
            e = out.setdefault(r["subtopic_id"], {"subtopic_id": r["subtopic_id"], "topic": names.get(r["topic_id"], r["topic_id"]),
                                                  "subtopic": snames.get(r["subtopic_id"], r["subtopic_id"]),
                                                  "count": 0, "first": r["created_at"], "examples": []})
            e["count"] += 1
            e["last"] = r["created_at"]
            if len(e["examples"]) < 3:
                e["examples"].append(r["prompt"])
        return list(out.values())

    def not_taught_for_session(self, session_id: int) -> list[dict]:
        snames = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM subtopics")}
        return [{"pos": r["task_pos"], "prompt": r["prompt"], "attempts": r["attempts"], "at": r["created_at"],
                 "subtopic": snames.get(r["subtopic_id"], r["subtopic_id"]), "status": r["status"]}
                for r in self.db.q("SELECT * FROM not_taught WHERE session_id=? ORDER BY id", (session_id,))]

    def reactivate_subtopic(self, subtopic_id: str, user: str) -> dict:
        cur = self.db.x("UPDATE not_taught SET status='reactivated', resolved_at=?, resolved_by=? "
                        "WHERE subtopic_id=? AND status='open'", (self.clock.iso(), user, subtopic_id))
        if not cur.rowcount:
            raise MathError("Dieses Unterthema ist nicht pausiert.", 404)
        self.audit(user, "not_taught_reactivate", {"subtopic": subtopic_id})
        return {"ok": True, "open": self.not_taught_list()}

    def help(self, task_id: int) -> dict:
        """'Hilfe'-Knopf: erst Hinweise, Lösungsweg frühestens nach dem ersten eigenen Versuch."""
        with self.db.tx():
            t, s = self._load_task_for_child(task_id)
            data = json.loads(t["data"])
            if self._is_probe(s):
                raise MathError("In der Probearbeit gibt es keine Hilfe, wie in einer echten Klassenarbeit.", 409)
            if t["status"] == "done":
                return {"task": self._task_public(t)}
            if t["hint_level"] < len(data["hints"]):
                self.db.x("UPDATE tasks SET hint_level=hint_level+1, hint_before_first=CASE WHEN attempts=0 "
                          "THEN 1 ELSE hint_before_first END WHERE id=?", (t["id"],))
                kind = "hint"
            elif t["attempts"] >= 1:
                self.db.x("UPDATE tasks SET steps_shown=1 WHERE id=?", (t["id"],))
                kind = "steps"
            else:
                kind = "no_more"  # vor dem ersten eigenen Versuch gibt es keinen Lösungsweg
            t2 = self.db.one("SELECT * FROM tasks WHERE id=?", (t["id"],))
        return {"kind": kind, "task": self._task_public(t2)}

    def check_grid(self, task_id: int, cells) -> dict:
        """Selbst gerechnetes Rechenkästchen prüfen (zählt nicht als Versuch)."""
        from .mathcore.written import check_grid
        t, s = self._load_task_for_child(task_id)
        if self._is_probe(s):
            raise MathError("In der Probearbeit prüft niemand nach, wie in einer echten Klassenarbeit.", 409)
        data = json.loads(t["data"])
        w = data.get("written")
        if t["status"] == "done" or not w or w.get("v") != 2:
            raise MathError("Für diese Aufgabe gibt es kein Rechenkästchen.", 409)
        filled = {}
        for item in cells or []:
            try:
                r, c, v = int(item[0]), int(item[1]), str(item[2]).strip()
            except (TypeError, ValueError, IndexError):
                raise MathError("Ungültige Eingabe im Rechenkästchen") from None
            if v and (len(v) != 1 or not v.isdigit()):
                raise MathError("In jedes Kästchen gehört genau eine Ziffer.")
            filled[(r, c)] = v
        return check_grid(w, data["steps"], filled)

    def check_lines(self, task_id: int, lines) -> dict:
        """0.1.54: Rechenweg Zeile für Zeile prüfen (zählt nicht als Versuch).

        Vor dem ersten Versuch bleibt offen, ob das fertige Ergebnis stimmt: Das zeigt nur „Antwort prüfen“.
        """
        t, s = self._load_task_for_child(task_id)
        if self._is_probe(s):
            raise MathError("In der Probearbeit prüft niemand nach, wie in einer echten Klassenarbeit.", 409)
        data = json.loads(t["data"])
        if t["status"] == "done" or not data.get("lines"):
            raise MathError("Für diese Aufgabe gibt es keine Rechenweg-Prüfung.", 409)
        return rechenweg.check_lines(data["lines"], data["answer"].get("form", "any"), rechenweg.clean_lines(lines),
                                     judge_final=t["attempts"] > 0)

    def _finish_session(self, session_id: int, timeout: bool = False) -> dict:
        s = self.db.one("SELECT * FROM sessions WHERE id=?", (session_id,))
        probe = self._is_probe(s)
        cfg = json.loads(s["config"])
        st = cfg["settings"]
        summary = self._session_summary(s)
        total = summary["total"]
        fc = summary["first_correct"]
        fin = self._effective_correct(session_id)
        prev = json.loads(s["result"]) if s["result"] else {}
        result = {"total": total, "first_correct": prev.get("first_correct", fc), "final_correct": fin,
                  "completed_at": self.clock.iso()}
        if prev.get("ended_early"):
            result["ended_early"] = prev["ended_early"]   # 0.1.29: bleibt auch nach der Nachbearbeitung sichtbar
        star = False
        day = date.fromisoformat(s["day"])
        if s["kind"] == "daily":
            need = st["daily_success_min"] if total == st["daily_count"] else -(-st["daily_success_min"] * total // st["daily_count"])
            result["needed"] = need
            result["success"] = fin >= need
            star = result["success"]
        elif s["kind"] == "friday":
            result["grade"] = prev.get("grade", grade_for(fc, total))
            need = st["friday_star_min"] if total == st["friday_count"] else -(-st["friday_star_min"] * total // st["friday_count"])
            result["needed"] = need
            result["success"] = fin >= need
            star = result["success"]
        elif s["kind"] == "placement":
            result["levels"] = self._apply_placement(session_id)
            result["placement"] = self._placement_summary(session_id, result["levels"])
        if probe:
            result["probe"] = self._probe_result(session_id, timeout)
            result["grade"] = result["probe"]["grade"]
        elif s["kind"] in ("daily", "friday", "extra"):
            result["adapted"] = self._adapt(session_id)
        if star and day.weekday() < 5:
            result["star_new"] = self._add_star(f"day:{s['day']}", 1, s["kind"], s["day"], "system",
                                                "Lerntag geschafft" if s["kind"] == "daily" else "Freitagskontrolle bestanden",
                                                subject=MATH, session_id=session_id)
        self.db.x("UPDATE sessions SET status='completed', completed_at=?, result=? WHERE id=?",
                  (self.clock.iso(), _j(result), session_id))
        new_badges = abzeichen.award_new(self)
        if new_badges:
            result["badges_new"] = new_badges
            self.db.x("UPDATE sessions SET result=? WHERE id=?", (_j(result), session_id))
        if s["kind"] == "friday":
            self.build_weekly_report(iso_week(day))
            self.db.set_meta("report_event_week", iso_week(day))   # 0.1.29: abends keine zweite Meldung
        return result

    def retry_session(self, session_id: int) -> dict:
        """Angeleitete Nachbearbeitung: neue, ähnliche Aufgaben zu den falsch gelösten (einmal pro Serie)."""
        with self.db.tx():
            s = self.db.one("SELECT * FROM sessions WHERE id=?", (session_id,))
            if not s or s["kind"] not in ("daily", "friday"):
                raise MathError("Nachbearbeitung ist hier nicht möglich.", 409)
            if s["status"] != "completed" or s["retry_used"]:
                raise MathError("Die Nachbearbeitung wurde schon genutzt.", 409)
            if s["day"] != self.clock.today().isoformat() and not (
                    s["kind"] == "friday" and s["day"] == self._friday_carry_day()):
                raise MathError("Die Nachbearbeitung geht nur am selben Tag.", 409)
            wrong = self.db.q("SELECT * FROM tasks WHERE session_id=? AND retry_of IS NULL AND final_correct=0 "
                              "ORDER BY pos", (session_id,))
            if not wrong:
                raise MathError("Alle Aufgaben sind richtig, da gibt es nichts nachzuarbeiten.", 409)
            rng = self._rng("retry", session_id)
            used = self._recent_signatures(date.fromisoformat(s["day"]))
            pos = self.db.one("SELECT MAX(pos) m FROM tasks WHERE session_id=?", (session_id,))["m"] + 1
            for w in wrong:
                level = max(1, w["level"] - 1)
                task = self._fresh_task(w["generator"], rng, level, used)
                used.add(task.signature)
                self.db.x("INSERT INTO tasks(session_id,pos,topic_id,subtopic_id,generator,level,data,signature,retry_of) "
                          "VALUES(?,?,?,?,?,?,?,?,?)", (session_id, pos, w["topic_id"], w["subtopic_id"], w["generator"],
                                                        level, _j(task.as_dict()), task.signature, w["id"]))
                pos += 1
            self.db.x("UPDATE sessions SET status='open', retry_used=1 WHERE id=?", (session_id,))
        return self.session_view(session_id)

    def _apply_placement(self, session_id: int) -> dict:
        rows = self.db.q("SELECT topic_id, subtopic_id, first_correct FROM tasks WHERE session_id=?", (session_id,))
        by_topic = defaultdict(list)
        for r in rows:
            by_topic[r["topic_id"]].append(r["first_correct"] or 0)
        levels = {}
        for tid, vals in by_topic.items():
            acc = sum(vals) / len(vals)
            lvl = 3 if acc >= 0.9 else 2 if acc >= 0.5 else 1
            levels[tid] = lvl
            for s in self.db.q("SELECT id FROM subtopics WHERE topic_id=?", (tid,)):
                self._set_skill(s["id"], lvl, "einstufung")
        return levels

    def _placement_summary(self, session_id: int, levels: dict) -> list[dict]:
        """Für den Elternbereich: pro Thema richtig im Erstversuch und die daraus gesetzte Stufe."""
        names = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM topics")}
        rows = self.db.q("SELECT topic_id, COUNT(*) n, SUM(COALESCE(first_correct,0)) fc FROM tasks "
                         "WHERE session_id=? AND retry_of IS NULL GROUP BY topic_id", (session_id,))
        return [{"topic_id": r["topic_id"], "topic": names.get(r["topic_id"], r["topic_id"]), "correct": r["fc"],
                 "total": r["n"], "level": levels.get(r["topic_id"]), "level_name": LEVEL_NAMES.get(levels.get(r["topic_id"]), "")}
                for r in rows]

    # ================================================================ Sterne und Belohnungen

    def _subject(self, subject: str) -> sqlite3.Row:
        row = self.db.one("SELECT * FROM subjects WHERE id=?", (subject,))
        if not row:
            raise MathError("Unbekanntes Fach", 404)
        return row

    def _add_star(self, key: str, delta: int, reason: str, day: str | None, user: str, note: str,
                  subject: str = MATH, session_id: int | None = None, reward_id: int | None = None) -> bool:
        """Bucht eine Sternbewegung im Konto eines Fachs.

        Der Schlüssel ist je Fach eindeutig (z. B. ``day:2026-11-18``): Ein zweiter Versuch, für denselben
        Tag im selben Fach einen Stern zu buchen, ändert nichts. Andere Fächer bleiben unberührt.
        """
        cur = self.db.x("INSERT OR IGNORE INTO star_ledger(subject_id,key,delta,reason,note,day,session_id,reward_id,"
                        "created_at,created_by) VALUES(?,?,?,?,?,?,?,?,?,?)",
                        (subject, key, delta, reason, note, day, session_id, reward_id, self.clock.iso(), user))
        if cur.rowcount:
            self._sync_rewards(subject)
            return True
        return False

    def star_balance(self, subject: str = MATH) -> int:
        return self.db.one("SELECT COALESCE(SUM(delta),0) b FROM star_ledger WHERE subject_id=?", (subject,))["b"]

    def _open_rewards(self, subject: str) -> list:
        return self.db.q("SELECT * FROM rewards WHERE subject_id=? AND status IN ('earned','approved') ORDER BY seq",
                         (subject,))

    def _sync_rewards(self, subject: str = MATH) -> None:
        balance = self.star_balance(subject)
        open_rows = self._open_rewards(subject)
        while balance - STARS_PER_REWARD * len(open_rows) >= STARS_PER_REWARD:
            seq = (self.db.one("SELECT MAX(seq) m FROM rewards WHERE subject_id=?", (subject,))["m"] or 0) + 1
            self.db.x("INSERT INTO rewards(subject_id,seq,status,earned_at) VALUES(?,?,'earned',?)",
                      (subject, seq, self.clock.iso()))
            open_rows = self._open_rewards(subject)
            self._event("belohnung_verdient", {"seq": seq, "fach": subject,
                                               "fach_name": self._subject(subject)["name"]})
        # Nach einer Korrektur nach unten: zuletzt verdiente, noch nicht genehmigte Belohnung zurücknehmen
        while open_rows and balance < STARS_PER_REWARD * len(open_rows):
            cand = [r for r in open_rows if r["status"] == "earned"]
            if not cand:
                break
            self.db.x("UPDATE rewards SET status='cancelled', note='durch Sternkorrektur zurückgenommen' WHERE id=?",
                      (cand[-1]["id"],))
            open_rows = self._open_rewards(subject)

    def stars_summary(self, subject: str = MATH) -> dict:
        sub = self._subject(subject)
        balance = self.star_balance(subject)
        rewards = [dict(r) for r in self.db.q("SELECT * FROM rewards WHERE subject_id=? ORDER BY seq DESC", (subject,))]
        open_r = [r for r in rewards if r["status"] in ("earned", "approved")]
        today = self.clock.today().isoformat()
        for r in open_r:   # 0.1.36: Wunschtag des Kindes (vergangene Wünsche gelten nicht mehr)
            if (r.get("wish_day") or "") < today:
                r["wish_day"] = None
            if r["status"] == "earned":
                r["wish_options"] = self.wish_options()
        progress = min(STARS_PER_REWARD - 1, max(0, balance - STARS_PER_REWARD * len(open_r)))
        return {
            "subject": subject, "subject_name": sub["name"], "color": sub["color"], "icon": sub["icon"],
            "enabled": bool(sub["enabled"]),
            "balance": balance, "progress": progress, "goal": STARS_PER_REWARD,
            "missing": STARS_PER_REWARD - progress,
            "text": f"{progress} von {STARS_PER_REWARD}; noch {STARS_PER_REWARD - progress} bis zur Belohnung",
            "open_rewards": open_r, "redeemed": [r for r in rewards if r["status"] == "redeemed"],
            "earned_total": len([r for r in rewards if r["status"] != "cancelled"]),
        }

    def subjects(self, include_disabled: bool = True) -> list[dict]:
        from . import klassenbuch
        w = "" if include_disabled else " WHERE enabled=1"
        plan = klassenbuch.timetable_subjects(self)
        # in_grade: passt zur eingestellten Klasse (0.1.44) oder steht im Stundenplan (0.1.53); ein eingeschaltetes Fach gilt immer als passend
        return [{**dict(r), "rules": json.loads(r["rules"] or "{}"),
                 "in_grade": bool(r["enabled"]) or klassenbuch.fits_grade(self, r["id"], plan)}
                for r in self.db.q(f"SELECT * FROM subjects{w} ORDER BY sort, name")]

    def stars_all(self) -> list[dict]:
        """Sternenkonten aller Fächer, getrennt (für „Meine Sterne“ und die Lernverwaltung)."""
        out = []
        for s in self.subjects():
            if s["archived"]:
                continue
            sm = self.stars_summary(s["id"])
            # Fächer anderer Klassenstufen nur, wenn dort schon Sterne oder Belohnungen sind (0.1.44)
            if s["in_grade"] or sm["balance"] or sm["earned_total"]:
                out.append(sm)
        return out

    def ledger(self, limit: int = 200, subject: str | None = None) -> list[dict]:
        if subject:
            return [dict(r) for r in self.db.q("SELECT * FROM star_ledger WHERE subject_id=? ORDER BY id DESC LIMIT ?",
                                               (subject, limit))]
        return [dict(r) for r in self.db.q("SELECT * FROM star_ledger ORDER BY id DESC LIMIT ?", (limit,))]

    def correct_stars(self, delta: int, reason: str, user: str, subject: str = MATH) -> dict:
        self._subject(subject)
        delta = int(delta)
        reason = (reason or "").strip()
        if not delta or abs(delta) > 20:
            raise MathError("Korrektur zwischen −20 und +20, nicht 0.")
        if len(reason) < 3:
            raise MathError("Bitte gib einen Grund für die Korrektur an.")
        if self.star_balance(subject) + delta < 0:
            raise MathError("Der Sternestand darf nicht negativ werden.")
        with self.db.tx():
            self._add_star(f"corr:{secrets.token_hex(6)}", delta, "correction", None, user, reason, subject=subject)
            self.audit(user, "star_correction", {"delta": delta, "reason": reason, "subject": subject})
        self.publish()
        return self.stars_summary(subject)

    def wish_options(self, n: int = 4) -> list[str]:
        """Die nächsten Samstage und Sonntage ab morgen, aus denen sich das Kind einen Wunschtag aussucht."""
        d, out = self.clock.today() + timedelta(days=1), []
        while len(out) < n:
            if d.weekday() >= 5:
                out.append(d.isoformat())
            d += timedelta(days=1)
        return out

    def wish_reward(self, reward_id: int, day: date, user: str = "Kind") -> dict:
        """0.1.36: Das Kind wünscht sich einen Samstag oder Sonntag. Festlegen und einlösen bleibt bei den Eltern."""
        if day.isoformat() not in self.wish_options():
            raise MathError("Such dir einen der nächsten Samstage oder Sonntage aus.")
        with self.db.tx():
            r = self.db.one("SELECT * FROM rewards WHERE id=?", (reward_id,))
            if not r:
                raise MathError("Belohnung nicht gefunden", 404)
            if r["status"] != "earned":
                raise MathError("Für diese Belohnung steht der Tag schon fest.", 409)
            changed = r["wish_day"] != day.isoformat()
            if changed:
                self.db.x("UPDATE rewards SET wish_day=? WHERE id=?", (day.isoformat(), reward_id))
                self.audit(user, "reward_wish", {"id": reward_id, "day": day.isoformat(), "subject": r["subject_id"]})
        if changed:
            self._event("belohnung_wunsch", {"id": reward_id, "day": day.isoformat(), "fach": r["subject_id"],
                                             "fach_name": self._subject(r["subject_id"])["name"]})
            self.publish()
        return self.stars_summary(r["subject_id"])

    def approve_reward(self, reward_id: int, reward_day: date, user: str) -> dict:
        if reward_day.weekday() < 5:
            raise MathError("Der Belohnungstag muss ein Samstag oder Sonntag sein.")
        if reward_day < self.clock.today():
            raise MathError("Der Belohnungstag darf nicht in der Vergangenheit liegen.")
        with self.db.tx():
            r = self.db.one("SELECT * FROM rewards WHERE id=?", (reward_id,))
            if not r:
                raise MathError("Belohnung nicht gefunden", 404)
            if r["status"] not in ("earned", "approved"):
                raise MathError("Diese Belohnung kann nicht mehr geändert werden.", 409)
            self.db.x("UPDATE rewards SET status='approved', approved_at=?, approved_by=?, reward_day=? WHERE id=?",
                      (self.clock.iso(), user, reward_day.isoformat(), reward_id))
            self.audit(user, "reward_approve", {"id": reward_id, "day": reward_day.isoformat(),
                                                "subject": r["subject_id"]})
        self._event("belohnung_genehmigt", {"id": reward_id, "day": reward_day.isoformat(), "fach": r["subject_id"]})
        self.publish()
        return dict(self.db.one("SELECT * FROM rewards WHERE id=?", (reward_id,)))

    def redeem_reward(self, reward_id: int, user: str) -> dict:
        with self.db.tx():
            r = self.db.one("SELECT * FROM rewards WHERE id=?", (reward_id,))
            if not r:
                raise MathError("Belohnung nicht gefunden", 404)
            if r["status"] == "redeemed":
                raise MathError("Diese Belohnung wurde bereits eingelöst.", 409)
            if r["status"] != "approved":
                raise MathError("Bitte genehmige die Belohnung zuerst und wähle einen Tag.", 409)
            subject = r["subject_id"]
            if self.star_balance(subject) < STARS_PER_REWARD:
                raise MathError("Es sind nicht genug Sterne vorhanden.", 409)
            if not self._add_star(f"reward:{reward_id}", -STARS_PER_REWARD, "redeem", r["reward_day"], user,
                                  f"{self.settings['reward_name']} {r['reward_day']} eingelöst",
                                  subject=subject, reward_id=reward_id):
                raise MathError("Diese Belohnung wurde bereits eingelöst.", 409)
            self.db.x("UPDATE rewards SET status='redeemed', redeemed_at=?, redeemed_by=? WHERE id=?",
                      (self.clock.iso(), user, reward_id))
            self.audit(user, "reward_redeem", {"id": reward_id, "subject": subject})
        self.publish()
        return dict(self.db.one("SELECT * FROM rewards WHERE id=?", (reward_id,)))

    # ================================================================ Auswertungen

    def day_results(self, start: date, end: date) -> list[dict]:
        rows = self.db.q("SELECT * FROM sessions WHERE day BETWEEN ? AND ? ORDER BY day, id",
                         (start.isoformat(), end.isoformat()))
        out = []
        for r in rows:
            plan = (json.loads(r["config"]) if r["config"] else {}).get("plan") or {}
            out.append({**self._session_summary(r),
                        "plan": {"topics": plan.get("topics", {}), "subtopics": plan.get("subtopics", {})}})
        return out

    def topic_stats(self, start: date, end: date) -> list[dict]:
        rows = self.db.q(
            "SELECT t.topic_id, t.subtopic_id, COUNT(*) n, SUM(COALESCE(t.first_correct,0)) fc, "
            "SUM(COALESCE(t.final_correct,0)) fin FROM tasks t JOIN sessions s ON s.id=t.session_id "
            "WHERE s.day BETWEEN ? AND ? AND t.attempts>0 AND t.retry_of IS NULL AND s.kind!='placement' "
            "GROUP BY t.topic_id, t.subtopic_id", (start.isoformat(), end.isoformat()))
        names = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM topics")}
        snames = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM subtopics")}
        topics: dict[str, dict] = {}
        for r in rows:
            t = topics.setdefault(r["topic_id"], {"id": r["topic_id"], "name": names.get(r["topic_id"], r["topic_id"]),
                                                  "n": 0, "first_correct": 0, "final_correct": 0, "subtopics": []})
            t["n"] += r["n"]
            t["first_correct"] += r["fc"]
            t["final_correct"] += r["fin"]
            t["subtopics"].append({"id": r["subtopic_id"], "name": snames.get(r["subtopic_id"], r["subtopic_id"]),
                                   "n": r["n"], "first_correct": r["fc"], "final_correct": r["fin"],
                                   "rate": round(r["fc"] / r["n"] * 100), "level": self.skill_level(r["subtopic_id"])})
        for t in topics.values():
            t["rate"] = round(t["first_correct"] / t["n"] * 100) if t["n"] else 0
            t["subtopics"].sort(key=lambda s: s["rate"])
        return sorted(topics.values(), key=lambda t: t["name"])

    def error_stats(self, start: date, end: date) -> list[dict]:
        rows = self.db.q(
            # 0.1.29: jede Aufgabe zählt je Fehlerart nur einmal (drei falsche Versuche sind ein Fehler), ohne Einstufung
            "SELECT a.code, t.subtopic_id, COUNT(DISTINCT a.task_id) n FROM attempts a JOIN tasks t ON t.id=a.task_id "
            "JOIN sessions s ON s.id=t.session_id WHERE s.day BETWEEN ? AND ? AND a.status IN ('wrong','form') "
            "AND s.kind!='placement' AND t.retry_of IS NULL GROUP BY a.code, t.subtopic_id ORDER BY n DESC", (start.isoformat(), end.isoformat()))
        snames = {r["id"]: f'{r["name"]} ({r["tname"]})' for r in self.db.q(
            "SELECT s.id, s.name, t.name tname FROM subtopics s JOIN topics t ON t.id=s.topic_id")}
        return [{"code": r["code"], "label": ERROR_LABELS.get(r["code"], r["code"]),
                 "subtopic": snames.get(r["subtopic_id"], r["subtopic_id"]), "n": r["n"]} for r in rows]

    def error_overview(self, start: date, end: date, examples: int = 3) -> list[dict]:
        """Fehlerarten mit Erklärung, betroffenen Unterthemen und Beispielen (Aufgabe, Antwort, Lösung)."""
        rows = self.db.q(
            "SELECT a.code, a.answer, a.created_at, t.id task_id, t.subtopic_id, t.data FROM attempts a "
            "JOIN tasks t ON t.id=a.task_id JOIN sessions s ON s.id=t.session_id "
            "WHERE s.day BETWEEN ? AND ? AND a.status IN ('wrong','form') ORDER BY a.id DESC",
            (start.isoformat(), end.isoformat()))
        snames = {r["id"]: f'{r["name"]} ({r["tname"]})' for r in self.db.q(
            "SELECT s.id, s.name, t.name tname FROM subtopics s JOIN topics t ON t.id=s.topic_id")}
        groups: dict[str, dict] = {}
        seen: set[tuple[str, int]] = set()
        for r in rows:
            g = groups.setdefault(r["code"], {"code": r["code"], "label": ERROR_LABELS.get(r["code"], r["code"]),
                                              "tip": ERROR_TIPS.get(r["code"], ""), "n": 0, "subtopics": {},
                                              "examples": []})
            g["n"] += 1
            name = snames.get(r["subtopic_id"], r["subtopic_id"])
            g["subtopics"][name] = g["subtopics"].get(name, 0) + 1
            if len(g["examples"]) < examples and (r["code"], r["task_id"]) not in seen:  # pro Aufgabe ein Beispiel
                seen.add((r["code"], r["task_id"]))
                data = json.loads(r["data"])
                ans = json.loads(r["answer"] or "{}")
                given = _answer_text(ans)
                g["examples"].append({"prompt": data["prompt"], "given": str(given or "").replace("-", "−"),
                                      "solution": data["solution"], "day": r["created_at"][:10]})
        out = []
        for g in sorted(groups.values(), key=lambda g: (g["code"] == "wrong", -g["n"])):
            g["subtopics"] = [{"name": k, "n": v} for k, v in sorted(g["subtopics"].items(), key=lambda kv: -kv[1])]
            out.append(g)
        return out

    def progress(self, weeks: int = 8) -> dict:
        today = self.clock.today()
        start = week_monday(today) - timedelta(days=7 * (weeks - 1))
        days = []
        d = start
        sessions = {(r["day"], r["kind"]): r for r in self.db.q(
            "SELECT * FROM sessions WHERE day>=? AND kind IN ('daily','friday')", (start.isoformat(),))}
        stars = {r["day"] for r in self.db.q("SELECT day FROM star_ledger WHERE subject_id='mathe' AND reason IN ('daily','friday')")}
        while d <= today:
            info = self.day_info(d)
            s = sessions.get((d.isoformat(), info["kind"])) if info["kind"] else None
            res = json.loads(s["result"]) if s and s["result"] else None
            days.append({"day": d.isoformat(), "weekday": d.weekday(), "kind": info["kind"],
                         "free": info["kind"] is None, "status": s["status"] if s else None,
                         "star": d.isoformat() in stars, "first_correct": res.get("first_correct") if res else None,
                         "final_correct": res.get("final_correct") if res else None,
                         "total": res.get("total") if res else None})
            d += timedelta(days=1)
        weekly = []
        for i in range(weeks):
            ws = start + timedelta(days=7 * i)
            st = self.topic_stats(ws, ws + timedelta(days=6))
            n = sum(t["n"] for t in st)
            fc = sum(t["first_correct"] for t in st)
            weekly.append({"week": iso_week(ws), "monday": ws.isoformat(), "n": n,
                           "rate": round(fc / n * 100) if n else None})
        return {"days": days, "weekly": weekly,
                "topics": self.topic_stats(start, today),
                "completed_days": sum(1 for x in days if x["star"])}

    def build_weekly_report(self, week: str, notify: bool = True) -> dict:
        """Wochenbericht berechnen und speichern.

        0.1.29: Alle Zahlen kommen nur aus dieser einen Woche (Montag bis Sonntag). Der Bericht der laufenden Woche
        wird bei jedem Öffnen und jeden Abend neu berechnet; die Meldung an Home Assistant gibt es nur mit notify.
        """
        from . import berichte
        mon = parse_week(week)
        fri, sun = mon + timedelta(days=4), mon + timedelta(days=6)
        stats = self.topic_stats(mon, sun)
        prev = {t["id"]: t for t in self.topic_stats(mon - timedelta(days=7), mon - timedelta(days=1))}
        errors = self.error_stats(mon, sun)[:6]
        days = self.day_results(mon, sun)
        friday = next((d for d in days if d["kind"] == "friday"), None)
        strengths, needs = [], []
        for t in stats:
            p = prev.get(t["id"])
            t["prev_rate"] = p["rate"] if p else None
            t["trend"] = None if not p else t["rate"] - p["rate"]
            for s in t["subtopics"]:
                if s["n"] >= 3 and s["rate"] >= 85:
                    strengths.append(f"{t['name']}: {s['name']} ({s['rate']} %)")
                elif s["n"] >= 2 and s["rate"] < 60:
                    needs.append(f"{t['name']}: {s['name']} ({s['rate']} %)")
        cfg = self.config_for(fri)
        usable = self._usable(cfg)
        cur_w = {tid: float(cfg["topics"][tid].get("weight") or 0) for tid in usable}
        s_w = sum(cur_w.values()) or 1
        suggestion = {}
        rates = {t["id"]: t["rate"] for t in stats}
        for tid, w in cur_w.items():
            base = w / s_w * 100
            r = rates.get(tid)
            factor = 1.0 if r is None else 1 + (80 - r) / 100
            suggestion[tid] = max(5.0, base * factor)
        s2 = sum(suggestion.values()) or 1
        suggestion = {k: round(v / s2 * 100 / 5) * 5 for k, v in suggestion.items()}
        diff = 100 - sum(suggestion.values())
        if suggestion and diff:
            k = max(suggestion, key=lambda x: suggestion[x])
            suggestion[k] += diff
        names = {r["id"]: r["name"] for r in self.db.q("SELECT id, name FROM topics")}
        text = []
        if needs:
            text.append("Mehr Übung bei: " + ", ".join(needs[:3]) + ".")
        if strengths:
            text.append("Sicher bei: " + ", ".join(strengths[:3]) + ".")
        text.append("Vorschlag für die nächste Woche: " +
                    ", ".join(f"{names.get(k, k)} {v} %" for k, v in suggestion.items()) + ".")
        data = {
            "week": week, "from": mon.isoformat(), "to": sun.isoformat(),
            "days": days, "topics": stats, "errors": errors, "friday": friday,
            "stars_week": sum(r["delta"] for r in self.db.q(
                "SELECT delta FROM star_ledger WHERE subject_id='mathe' AND day BETWEEN ? AND ? AND delta>0",
                (mon.isoformat(), sun.isoformat()))),
            "strengths": strengths, "needs": needs, "suggestion": suggestion,
            "suggestion_names": {k: names.get(k, k) for k in suggestion}, "summary": text,
            "faecher": berichte.week_subjects(self, mon, sun),
            "running": self.clock.today() <= sun, "updated_at": self.clock.iso(),
        }
        self.db.x("INSERT INTO weekly_reports(week,created_at,data) VALUES(?,?,?) ON CONFLICT(week) DO UPDATE SET "
                  "created_at=excluded.created_at, data=excluded.data", (week, self.clock.iso(), _j(data)))
        if not notify:
            return data
        self._event("wochenbericht", {"week": week, "summary": " ".join(text),
                                      "grade": (friday or {}).get("result", {}) and friday["result"].get("grade"),
                                      "faecher": " ".join(w["text"] for w in data["faecher"]["subjects"]),
                                      "gesamt": data["faecher"]["total"]["text"]})
        return data

    def weekly_reports(self) -> list[dict]:
        rows = [{"week": r["week"], "created_at": r["created_at"]}
                for r in self.db.q("SELECT week, created_at FROM weekly_reports ORDER BY week DESC")]
        cur = iso_week(self.clock.today())
        if not any(r["week"] == cur for r in rows):   # 0.1.29: die laufende Woche steht immer oben
            rows.insert(0, {"week": cur, "created_at": None})
        return rows

    def weekly_report(self, week: str) -> dict | None:
        from . import berichte
        if week == iso_week(self.clock.today()):
            # 0.1.29: laufende Woche immer frisch berechnen (Stand jetzt), ohne Meldung an Home Assistant
            return self.build_weekly_report(week, notify=False)
        r = self.db.one("SELECT data FROM weekly_reports WHERE week=?", (week,))
        if not r:
            return None
        data = json.loads(r["data"])
        if "faecher" not in data:  # Berichte vor 0.1.7: Fächerteil nachträglich berechnen
            mon = parse_week(week)
            data["faecher"] = berichte.week_subjects(self, mon, mon + timedelta(days=6))
        return data

    # ================================================================ Home Assistant

    @property
    def ha_prefix(self) -> str:
        """Vorsilbe für Sensoren und Ereignisse in Home Assistant, z. B. "mia_" (leer = keine)."""
        p = self.settings.get("ha_praefix") or ""
        return f"{p}_" if p else ""

    def eltern(self, fall: str = "nom") -> str:
        """„deine Eltern“ in der passenden Form oder das eingestellte Wort (z. B. „Mama oder Papa“)."""
        w = self.settings.get("eltern_wort") or ""
        if w:
            return w
        return {"nom": "deine Eltern", "akk": "deine Eltern", "dat": "deinen Eltern", "gen": "deiner Eltern"}[fall]

    def _event(self, name: str, data: dict) -> None:
        if self.ha:
            self.ha.fire_event(f"{self.ha_prefix}mathewelt_{name}", data)

    def friday_open_notice(self) -> dict | None:
        """0.1.31: Abends (Freitag bis Sonntag) melden, wenn die Lernzielkontrolle der Woche noch offen ist.

        Einmal pro Abend. Freitag auch, wenn sie noch gar nicht angefangen ist; Samstag und Sonntag nur, wenn sie
        angefangen ist (nur dann kann sie noch fertig werden).
        """
        today = self.clock.today()
        if today.weekday() not in (4, 5, 6) or self.db.get_meta("friday_open_notice") == today.isoformat():
            return None
        fri = (today - timedelta(days=today.weekday() - 4)).isoformat()
        row = self.db.one("SELECT * FROM sessions WHERE day=? AND kind='friday' AND status='open' ORDER BY id LIMIT 1",
                          (fri,))
        if today.weekday() == 4 and not row and self.day_info(today)["kind"] == "friday" and not self.db.one(
                "SELECT 1 FROM sessions WHERE day=? AND kind='friday'", (fri,)):
            info = {"day": fri, "done": 0, "total": int(self.settings["friday_count"]), "angefangen": False}
        elif row:
            sm = self._session_summary(row)
            # 0.1.32: „angefangen“ heißt: mindestens eine Antwort. Nur dann darf die Kontrolle bis Sonntag weiterlaufen.
            begun = bool(sm["done"]) or bool(self.db.one(
                "SELECT 1 FROM tasks t JOIN attempts a ON a.task_id=t.id WHERE t.session_id=?", (row["id"],)))
            if today.weekday() != 4 and not begun:
                return None
            info = {"day": fri, "done": sm["done"], "total": sm["total"], "angefangen": begun}
        else:
            return None
        info["bis"] = "Sonntagabend" if info["angefangen"] else "heute Abend"
        self.db.set_meta("friday_open_notice", today.isoformat())
        self._event("kontrolle_offen", info)
        return info

    def _notify_finished(self, session_id: int, result: dict) -> None:
        s = self.db.one("SELECT kind, day, config FROM sessions WHERE id=?", (session_id,))
        mode = self._plan_of(s).get("mode")
        self._event("serie_abgeschlossen", {"kind": s["kind"], "day": s["day"], "art": mode or s["kind"], **{
            k: result.get(k) for k in ("total", "first_correct", "final_correct", "success", "grade", "star_new")}})

    def ha_state(self) -> dict:
        """Werte für die HA-Sensoren und die Dashboard-Kachel."""
        today = self.today_state()
        stars = self.stars_summary()
        main = next((x for x in today["sessions"] if x["kind"] in ("daily", "friday")), None)
        if today["kind"] is None:
            state = "lernfrei"
        elif today["placement_required"] or today["placement_open"]:
            state = "einstufung"
        elif not main:
            state = "offen"
        elif main["status"] == "open":
            state = "in_arbeit"
        elif main["result"] and main["result"].get("success"):
            state = "geschafft"
        else:
            state = "nicht_geschafft"
        return {
            "heute": {"state": state, "attributes": {
                "friendly_name": "Mathewelt heute", "icon": "mdi:calculator-variant",
                "art": {"daily": "Tagestraining", "friday": "Lernzielkontrolle"}.get(today["kind"], "lernfrei"),
                "erledigt": main["done"] if main else 0,
                "aufgaben": main["total"] if main else (self.settings["friday_count"] if today["kind"] == "friday"
                                                        else (today.get("daily_plan") or {}).get("count", self.settings["daily_count"])
                                                        if today["kind"] else 0),
                "richtig": main["final_correct"] if main else 0, "grund": today["free_label"],
                "ferien_fitness": self._ferien_ha(),
                "app_version": APP_VERSION}},
            "sterne": {"state": stars["balance"], "attributes": {
                "friendly_name": "Mathewelt Sterne", "icon": "mdi:star", "unit_of_measurement": "Sterne",
                "fortschritt": stars["progress"], "ziel": stars["goal"], "text": stars["text"],
                "offene_belohnungen": len(stars["open_rewards"]),
                "genehmigt": [r["reward_day"] for r in stars["open_rewards"] if r["status"] == "approved"]}},
            "woche": self._ha_week(),
        }

    def _ferien_ha(self) -> str | None:
        """0.1.37: Ferien-Fitness heute: None (gibt es nicht), offen, in_arbeit oder geschafft."""
        f = self.ferien_state()
        if not f:
            return None
        sess = f["session"]
        return "offen" if not sess else "geschafft" if sess["status"] == "completed" else "in_arbeit"

    def _ha_week(self) -> dict:
        """Tagesübersicht für das Dashboard: Wochenziele, Abzeichen, Fehlerheft, Lehrstoff, letzte Probearbeit."""
        from . import goals as wochenziele
        from . import review
        g = wochenziele.week_goals(self)
        got = self.db.q("SELECT code FROM badges ORDER BY earned_at DESC, code")
        last_probe = next((r for r in self.db.q(
            "SELECT day, result FROM sessions WHERE kind='extra' AND status='completed' AND result LIKE '%\"probe\"%' "
            "ORDER BY id DESC LIMIT 1")), None)
        probe = json.loads(last_probe["result"])["probe"] if last_probe else None
        plan = self._plan_of(self.db.one("SELECT config FROM sessions WHERE kind='extra' AND result LIKE '%\"probe\"%' "
                                         "ORDER BY id DESC LIMIT 1")) if last_probe else {}
        fh = review.summary(self)
        return {"state": g["done"], "attributes": {
            "friendly_name": "Mathewelt Woche", "icon": "mdi:flag-checkered", "unit_of_measurement": "Ziele",
            "ziele_gesamt": g["total"], "alle_geschafft": g["all_done"],
            "ziele": [f"{'✓' if x['done'] else '○'} {'Bonus: ' if x.get('bonus') else ''}{x['title']} ({x['value']}/{x['target']})"
                      for x in g["goals"]],
            "bonus_ziele": g.get("bonus_total", 0), "bonus_geschafft": g.get("bonus_done", 0),
            "text": f"{g['done']} von {g['total']} Wochenzielen",
            "abzeichen": len(got),
            "neuestes_abzeichen": abzeichen.describe(self, got[0]["code"])["name"] if got else None,
            "fehlerheft_offen": fh["open"], "fehlerheft_faellig": fh["due"],
            "lehrstoff": ", ".join(e["name"] for e in self.lehrstoff().get("on", [])),
            "probearbeit": (f"{plan.get('topic_name', '')}: {probe['grade']} ({probe['correct']} von "
                            f"{sum(b['n'] for b in probe['by_subtopic'])})") if probe else None,
            "probearbeit_tag": last_probe["day"] if last_probe else None}}

    def publish(self) -> None:
        if not self.ha:
            return
        try:
            st = self.ha_state()
        except MathError:
            return
        p = self.ha_prefix
        self.ha.set_state(f"sensor.{p}mathewelt_heute", st["heute"]["state"], st["heute"]["attributes"])
        self.ha.set_state(f"sensor.{p}mathewelt_sterne", st["sterne"]["state"], st["sterne"]["attributes"])
        self.ha.set_state(f"sensor.{p}mathewelt_woche", st["woche"]["state"], st["woche"]["attributes"])
        from . import berichte
        berichte.publish(self)

    # ================================================================ Lehrstoff der Woche

    LEHRSTOFF_FOCUS_WEIGHT = 3.0
    _LEVEL_WORDS = {"1": "1", "2": "2", "3": "3", "leicht": "1", "mittel": "2", "schwer": "3", "auto": "auto"}

    def parse_lehrstoff(self, text: str) -> dict:
        """„term.ausmultiplizieren:leicht, terme, -term.binomisch“ -> Unterthemen.

        Ein Eintrag ist eine Unterthema-ID, ein Aufgabentyp, ein Thema (ID oder Name) oder der Name
        eines Unterthemas. ``:leicht``/``:mittel``/``:schwer`` (oder 1–3) legt die Stufe fest,
        ein Minus davor schaltet das Unterthema aus.
        """
        subs = [dict(r) for r in self.db.q("SELECT * FROM subtopics WHERE archived=0")]
        topics = {r["id"]: dict(r) for r in self.db.q("SELECT * FROM topics WHERE archived=0")}
        supported = {g for g, info in REGISTRY.items() if info.supported}
        by_key: dict[str, list[str]] = {}
        for sb in subs:
            for key in (sb["id"], sb["generator"] or "", sb["name"]):
                if key:
                    by_key.setdefault(key.lower(), []).append(sb["id"])
        topic_keys = {k.lower(): tid for tid, t in topics.items() for k in (tid, t["name"])}
        cfg = self.latest_config()
        on: dict[str, str | None] = {}
        off: list[str] = []
        unknown: list[str] = []
        for raw in re.split(r"[,;\n]+", text or ""):
            item = raw.strip()
            if not item:
                continue
            neg = item.startswith(("-", "−"))
            item = item.lstrip("-−").strip()
            level = None
            if ":" in item:
                item, lv = (x.strip() for x in item.rsplit(":", 1))
                level = self._LEVEL_WORDS.get(lv.lower())
                if level is None:
                    unknown.append(raw.strip())
                    continue
            key = item.lower()
            if key in topic_keys:
                tid = topic_keys[key]
                tsubs = [sb["id"] for sb in subs if sb["topic_id"] == tid and sb["generator"] in supported]
                act = [sid for sid in tsubs
                       if cfg["topics"].get(tid, {}).get("subtopics", {}).get(sid, {}).get("status") == "active"]
                found = act or tsubs
            else:
                found = [sid for sid in dict.fromkeys(by_key.get(key, []))]
            if len(found) != 1 and key not in topic_keys or not found:
                unknown.append(raw.strip())  # unbekannt oder mehrdeutig (gleicher Name in zwei Themen)
                continue
            for sid in found:
                if neg:
                    off.append(sid)
                    on.pop(sid, None)
                else:
                    on[sid] = level
        return {"on": on, "off": off, "unknown": unknown}

    def lehrstoff(self) -> dict:
        return self.db.get_meta("lehrstoff", {}) or {}

    def apply_lehrstoff(self, text: str, user: str) -> dict:
        """Lehrstoff der Woche übernehmen: einschalten, Stufe setzen und für den Tagesmix bevorzugen.

        Die genannten Unterthemen bekommen das Gewicht ``LEHRSTOFF_FOCUS_WEIGHT``. Was beim letzten
        Mal Schwerpunkt war, bekommt sein altes Gewicht zurück und bleibt eingeschaltet.
        """
        p = self.parse_lehrstoff(text)
        if not p["on"] and not p["off"]:
            raise MathError("Kein bekanntes Thema gefunden" + (f": {', '.join(p['unknown'])}" if p["unknown"] else "."))
        subs = {r["id"]: dict(r) for r in self.db.q("SELECT * FROM subtopics")}
        cfg = self.latest_config()
        before = self.lehrstoff().get("focus", {})

        def sub_cfg(sid):
            tid = subs[sid]["topic_id"]
            t = cfg["topics"].setdefault(tid, {"status": "inactive", "weight": 1, "count": None,
                                               "difficulty": "auto", "subtopics": {}})
            return t, t.setdefault("subtopics", {}).setdefault(sid, {"status": "inactive", "difficulty": "auto",
                                                                      "weight": 1})

        for sid, w in before.items():
            if sid in subs and sid not in p["on"]:
                sub_cfg(sid)[1]["weight"] = w
        focus = {}
        for sid, level in p["on"].items():
            t, sc = sub_cfg(sid)
            focus[sid] = before.get(sid, sc.get("weight", 1) if sc.get("weight", 1) != self.LEHRSTOFF_FOCUS_WEIGHT else 1)
            t["status"] = "active"
            if not t.get("weight"):
                t["weight"] = 1
            sc.update(status="active", weight=self.LEHRSTOFF_FOCUS_WEIGHT)
            if level:
                sc["difficulty"] = level
        for sid in p["off"]:
            sub_cfg(sid)[1]["status"] = "inactive"
            focus.pop(sid, None)
        names = [subs[s]["name"] for s in p["on"]]
        note = "Lehrstoff der Woche: " + ", ".join(names) if names else "Lehrstoff der Woche"
        res = self.save_config(cfg, "immediate", user, note)
        info = {"text": text.strip(), "at": self.clock.iso(), "by": user, "focus": focus,
                "on": [{"id": s, "name": subs[s]["name"], "topic": self._topic_name(subs[s]["topic_id"]),
                        "level": lv} for s, lv in p["on"].items()],
                "off": [{"id": s, "name": subs[s]["name"]} for s in p["off"]], "unknown": p["unknown"]}
        self.db.set_meta("lehrstoff", info)
        self.audit(user, "lehrstoff", {"text": text.strip(), "unknown": p["unknown"]})
        return {**info, **res}

    def sync_lehrstoff(self) -> bool:
        """Lehrstoff aus einem Home-Assistant-Textfeld übernehmen, sobald sich der Text ändert."""
        ent = (self.settings.get("lehrstoff_entity") or "").strip()
        if not self.ha or not ent:
            return False
        from . import klassenbuch
        if klassenbuch.math_auto_on(self):
            return False   # 0.1.33: Lehrstoff kommt aus dem Klassenbuch, das Textfeld zählt dann nicht
        st = self.ha.get_state(ent)
        text = (st or {}).get("state", "")
        last = self.lehrstoff()
        # 0.1.33: nur übernehmen, wenn sich der TEXT IM FELD geändert hat. Vorher wurde jeder andere Lehrstoff (von Hand
        # oder aus dem Wochenvorschlag) nach 5 Minuten wieder mit dem alten Feldtext überschrieben.
        seen = self.db.get_meta("lehrstoff_ha_text")
        if seen is None:
            seen = last.get("text")
        if not text or text in ("unknown", "unavailable") or text.strip() in (seen, last.get("error_text")):
            return False
        self.db.set_meta("lehrstoff_ha_text", text.strip())
        try:
            self.apply_lehrstoff(text, "Home Assistant")
        except MathError as exc:
            self.db.set_meta("lehrstoff", {**self.lehrstoff(), "error": str(exc), "error_text": text.strip()})
            return False
        return True

    _HOLIDAY_RE = re.compile(r"^binary_sensor\.(?=.*(?:schulferien|school_holiday))(?!.*(?:morgen|tomorrow)).*$")

    def auto_holiday_entities(self) -> list[str]:
        """0.1.49: Ist kein Ferien-Sensor eingetragen, den Schulferien-Sensor aus HA selbst finden (einmal am Tag).

        Gesucht wird ein binary_sensor mit „schulferien“ oder „school_holiday“ im Namen, nicht der für morgen
        (z. B. binary_sensor.thuringen_schulferien_heute). Ein von Hand eingetragener Sensor hat immer Vorrang.
        """
        today = self.clock.today().isoformat()
        cached = self.db.get_meta("holiday_auto") or {}
        if cached.get("day") == today:
            return cached.get("entities") or []
        lister = getattr(self.ha, "entity_ids", None)
        ids = lister("binary_sensor") if lister else None
        if ids is None:
            return cached.get("entities") or []
        found = [e for e in ids if self._HOLIDAY_RE.match(e)][:3]
        self.db.set_meta("holiday_auto", {"day": today, "entities": found})
        return found

    def einstimm_tage(self, state: dict | None) -> list[date]:
        """0.1.51: letzte Ferientage, an denen wieder gelernt wird (aus den Daten des Ferien-Sensors)."""
        span = ferien.zeitraum(state)
        if not span:
            return []
        frei = {date.fromisoformat(r["day"]) for r in self.free_days(*span) if r["source"] == "manual"}
        return ferien.einstimm_tage(*span, int(self.settings.get("ferien_einstimmen") or 0), frei)

    def sync_holidays(self) -> None:
        """Ferien/Feiertag für heute aus HA übernehmen (C1: lernfrei)."""
        if not self.ha:
            return
        today = self.clock.today()
        s = self.settings
        reasons = []
        complete = True  # nur entfernen, wenn alle Sensoren gelesen werden konnten
        for ent in s.get("holiday_entities") or self.auto_holiday_entities():
            st = self.ha.get_state(ent)
            if st is None or st.get("state") in ("unknown", "unavailable"):
                complete = False
            elif st.get("state") == "on" and today not in self.einstimm_tage(st):
                reasons.append("Schulferien")
        wd_ent = s.get("workday_entity")
        if wd_ent and today.weekday() < 5:
            st = self.ha.get_state(wd_ent)
            if st is None or st.get("state") in ("unknown", "unavailable"):
                complete = False
            elif st.get("state") == "off":
                reasons.append("Feiertag")
        if not reasons and not complete:
            return
        if self.db.one("SELECT 1 FROM free_days WHERE day=? AND source='manual'", (today.isoformat(),)):
            return  # 0.1.51: ein selbst eingetragener freier Tag bleibt, wie er ist
        if reasons:
            self.set_free_day(today, True, " und ".join(dict.fromkeys(reasons)), "system", "ha")
        else:
            self.set_free_day(today, False, "", "system", "ha")
