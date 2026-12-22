"""Abzeichen: kleine Auszeichnungen ohne Sterne.

Jedes Abzeichen gibt es genau einmal (Tabelle ``badges``, Schlüssel ``code``). Ob es
verdient ist, wird immer aus den gespeicherten Ergebnissen berechnet. Deshalb kann
``award_new`` beliebig oft laufen (nach jeder Serie, nach der Blitzrunde, beim Start)
und vergibt nie doppelt. Abzeichen ändern nichts an Sternen oder Belohnungen.

Die Grafik zeichnet die Oberfläche anhand von ``icon`` und ``color``.
"""

from __future__ import annotations

import json
from datetime import date, timedelta

# code: (Name, so bekommt man es, Symbol, Farbe)
BADGES: dict[str, tuple[str, str, str, str]] = {
    "erster_stern": ("Erster Stern", "Deinen ersten Stern verdient", "star", "gold"),
    "sterne_10": ("Sternensammler", "10 Sterne gesammelt", "stars", "gold"),
    "sterne_25": ("Sternenhimmel", "25 Sterne gesammelt", "moon", "violet"),
    "serie_3": ("Dranbleiber", "3 erfolgreiche Lerntage hintereinander", "flame", "orange"),
    "serie_5": ("Feuer und Flamme", "5 erfolgreiche Lerntage hintereinander", "flame", "red"),
    "serie_10": ("Unaufhaltsam", "10 erfolgreiche Lerntage hintereinander", "rocket", "red"),
    "woche_voll": ("Volle Woche", "Eine ganze Woche (Mo–Fr) jeden Tag einen Stern", "calendar", "green"),
    "fehlerfrei": ("Fehlerfrei", "Ein Tagestraining komplett beim ersten Versuch richtig", "check", "green"),
    "kontrolle_sehr_gut": ("Kontroll-Ass", "Lernzielkontrolle mit „sehr gut“", "trophy", "gold"),
    "fehlerheft_1": ("Fehler-Detektiv", "Die erste Aufgabe aus dem Fehlerheft ausgebügelt", "magnifier", "blue"),
    "fehlerheft_10": ("Fehler-Profi", "10 Aufgaben aus dem Fehlerheft ausgebügelt", "book", "blue"),
    "aufgaben_100": ("Fleißig", "100 Aufgaben gelöst", "pencil", "teal"),
    "aufgaben_500": ("Super fleißig", "500 Aufgaben gelöst", "mountain", "teal"),
    "blitz_15": ("Blitzschnell", "15 richtige in einer Blitzrunde", "bolt", "orange"),
    "belohnung": ("Belohnung!", "Die ersten 5 Sterne für eine Belohnung", "gift", "pink"),
    # 0.6.8
    "sterne_50": ("Sternenmeer", "50 Sterne gesammelt", "stars", "violet"),
    "sterne_100": ("Galaxie", "100 Sterne gesammelt", "planet", "violet"),
    "serie_20": ("Legende", "20 erfolgreiche Lerntage hintereinander", "crown", "gold"),
    "fehlerfrei_5": ("Perfektionist", "5 Tagestrainings komplett beim ersten Versuch richtig", "check", "teal"),
    "fehlerheft_25": ("Fehler-Meister", "25 Aufgaben aus dem Fehlerheft ausgebügelt", "book", "violet"),
    "aufgaben_1000": ("Mathe-Marathon", "1000 Aufgaben gelöst", "mountain", "gold"),
    "blitz_25": ("Rechenrakete", "25 richtige in einer Blitzrunde", "rocket", "orange"),
    "blitz_runden_10": ("Blitz-Fan", "10 Blitzrunden gespielt", "bolt", "blue"),
    "probe_1": ("Generalprobe", "Die erste Probe-Klassenarbeit geschrieben", "clock", "blue"),
    "probe_gut": ("Gut vorbereitet", "Eine Probe-Klassenarbeit mit „gut“ oder besser", "clock", "green"),
    "probe_sehr_gut": ("Klassenarbeits-Ass", "Eine Probe-Klassenarbeit mit „sehr gut“", "trophy", "violet"),
    "wochenziel_1": ("Ziel erreicht", "Alle Wochenziele einer Woche geschafft", "target", "green"),
    "wochenziel_4": ("Zielstrebig", "In 4 Wochen alle Wochenziele geschafft", "target", "gold"),
    "comeback": ("Nicht aufgegeben", "Mit der Nachbearbeitung doch noch einen Stern geholt", "heart", "pink"),
    "allrounder": ("Allrounder", "In 5 verschiedenen Themen je 20 Aufgaben gelöst", "compass", "teal"),
    "gipfel": ("Gipfelstürmer", "In einem Unterthema die Stufe „schwer“ erreicht", "mountain", "blue"),
    # Lernorbit 0.1.10: fächerübergreifend
    "faecher_3": ("Vielseitig", "An einem Tag in 3 Fächern einen Stern verdient", "compass", "violet"),
    "faecher_alle": ("Alleskönner", "In jedem eingeschalteten Fach mindestens einen Stern", "crown", "violet"),
    "alles_geschafft": ("Alles erledigt", "An einem Tag alle geplanten Fächer geschafft", "check", "green"),
    "alles_geschafft_5": ("Volles Programm", "An 5 Tagen alle geplanten Fächer geschafft", "trophy", "green"),
    # Lernorbit 0.1.11
    "faecher_5": ("Universalgenie", "An einem Tag in 5 Fächern einen Stern verdient", "brain", "violet"),
    "alles_geschafft_20": ("Pflichtbewusst", "An 20 Tagen alle geplanten Fächer geschafft", "crown", "green"),
    "gesamt_50": ("Sternschnuppen", "50 Sterne in allen Fächern zusammen", "stars", "pink"),
    "gesamt_150": ("Milchstraße", "150 Sterne in allen Fächern zusammen", "planet", "pink"),
    "gesamt_300": ("Universum", "300 Sterne in allen Fächern zusammen", "rocket", "violet"),
    "lerntage_10": ("Treue Seele", "An 10 verschiedenen Tagen gelernt", "calendar", "teal"),
    "lerntage_30": ("Gewohnheitstier", "An 30 verschiedenen Tagen gelernt", "calendar", "blue"),
    "lerntage_100": ("Hundert Tage", "An 100 verschiedenen Tagen gelernt", "calendar", "gold"),
    "wochenende": ("Wochenend-Held", "Am Wochenende freiwillig geübt", "sun", "orange"),
    "serie_30": ("Monatsheld", "30 erfolgreiche Lerntage hintereinander", "infinity", "gold"),
    "fehlerfrei_alle_10": ("Makellos", "10 Serien in allen Fächern komplett beim ersten Versuch richtig", "check", "violet"),
    "fehlerheft_50": ("Fehler-Bezwinger", "50 Aufgaben aus dem Fehlerheft ausgebügelt", "magnifier", "violet"),
    "katalog_100": ("Wissensdurst", "100 Aufgaben in den anderen Fächern (ohne Mathe) gelöst", "book", "teal"),
    "katalog_500": ("Bücherwurm", "500 Aufgaben in den anderen Fächern (ohne Mathe) gelöst", "book", "gold"),
    "aufgaben_2000": ("Wissensriese", "2000 Aufgaben in allen Fächern gelöst", "mountain", "violet"),
    "blitz_runden_25": ("Blitz-Meister", "25 Blitzrunden gespielt", "bolt", "gold"),
    "wochenziel_10": ("Zielprofi", "In 10 Wochen alle Wochenziele geschafft", "target", "violet"),
    "probe_3": ("Prüfungsprofi", "3 Probe-Klassenarbeiten geschrieben", "clock", "violet"),
    # 0.1.15
    "gesamt_500": ("Sternenkrone", "500 Sterne in allen Fächern zusammen", "crown", "gold"),
    "serie_50": ("Unbesiegbar", "50 erfolgreiche Lerntage hintereinander", "flame", "red"),
    "woche_voll_4": ("Vier volle Wochen", "In 4 Wochen (Mo–Fr) jeden Tag einen Stern", "calendar", "orange"),
    "lerntage_200": ("Lern-Legende", "An 200 verschiedenen Tagen gelernt", "calendar", "teal"),
    "ein_jahr": ("Ein Jahr dabei", "Vor über einem Jahr zum ersten Mal gelernt und noch immer dabei", "heart", "pink"),
    "wochenende_5": ("Wochenend-Profi", "An 5 Wochenendtagen freiwillig geübt", "sun", "orange"),
    "aufgaben_5000": ("Wissensgigant", "5000 Aufgaben in allen Fächern gelöst", "mountain", "blue"),
    "katalog_1000": ("Lexikon", "1000 Aufgaben in den anderen Fächern (ohne Mathe) gelöst", "book", "teal"),
    "fehlerheft_100": ("Fehler-Champion", "100 Aufgaben aus dem Fehlerheft ausgebügelt", "trophy", "green"),
    "fehlerfrei_alle_25": ("Glasklar", "25 Serien in allen Fächern komplett beim ersten Versuch richtig", "check", "green"),
    "kontrolle_sehr_gut_5": ("Kontroll-Profi", "5 Lernzielkontrollen mit „sehr gut“", "trophy", "gold"),
    "blitz_runden_50": ("Blitz-Legende", "50 Blitzrunden gespielt", "bolt", "orange"),
    "wochenziel_20": ("Ziel-Legende", "In 20 Wochen alle Wochenziele geschafft", "target", "red"),
    "probe_5": ("Prüfungs-Routine", "5 Probe-Klassenarbeiten geschrieben", "clock", "blue"),
    "probe_sehr_gut_3": ("Dreifach-Ass", "3 Probe-Klassenarbeiten mit „sehr gut“", "medal", "gold"),
    # 0.1.37: Ferien-Fitness (freiwillig an Ferientagen)
    "ferien_1": ("Ferien-Fit", "Die erste Ferien-Fitness geschafft", "sun", "pink"),
    "ferien_5": ("Ferien-Profi", "An 5 Ferientagen die Ferien-Fitness geschafft", "sun", "gold"),
    "ferien_10": ("Ferien-Held", "An 10 Ferientagen die Ferien-Fitness geschafft", "mountain", "teal"),
    "faecher_6": ("Volltreffer", "An einem Tag in allen 6 Fächern einen Stern verdient", "planet", "violet"),
    "alles_geschafft_50": ("Vorbild", "An 50 Tagen alle geplanten Fächer geschafft", "heart", "red"),
    "themen_profi_5": ("Themen-Sammler", "5 Profi-Abzeichen für einzelne Themen", "medal", "teal"),
    "themen_profi_15": ("Themen-Champion", "15 Profi-Abzeichen für einzelne Themen", "crown", "teal"),
    "abzeichen_25": ("Abzeichen-Sammler", "25 andere Abzeichen verdient", "stars", "pink"),
    "abzeichen_50": ("Abzeichen-Schatz", "50 andere Abzeichen verdient", "gift", "pink"),
}
# Abzeichen je Katalogfach: Kennung fach:<fach>:<art>
SUBJECT_BADGES = {
    "1": ("{name}-Start", "Den ersten Stern in {name} verdient", "{icon}"),
    "10": ("{name}-Fan", "10 Sterne in {name} gesammelt", "stars"),
    "fehlerfrei": ("{name} fehlerfrei", "Eine Serie in {name} komplett beim ersten Versuch richtig", "check"),
    "25": ("{name}-Experte", "25 Sterne in {name} gesammelt", "medal"),
    "50": ("{name}-Meister", "50 Sterne in {name} gesammelt", "crown"),
    "entdecker": ("{name}-Entdecker", "In 3 Themen von {name} je 5 Aufgaben richtig gelöst", "compass"),
    "fehlerheft": ("{name}-Fehlerjäger", "5 Aufgaben aus dem Fehlerheft in {name} ausgebügelt", "magnifier"),
    "100": ("{name}-Legende", "100 Sterne in {name} gesammelt", "trophy"),
    "forscher": ("{name}-Forscher", "In 6 Themen von {name} je 5 Aufgaben richtig gelöst", "brain"),
    "ass": ("{name}-Ass", "In 3 Themen von {name} das Profi-Abzeichen verdient", "rocket"),
}
ENTDECKER_THEMEN, ENTDECKER_AUFGABEN, FACH_FEHLERHEFT = 3, 5, 5
FORSCHER_THEMEN, ASS_THEMEN = 6, 3
SUBJECT_STYLE = {"deutsch": ("book", "red"), "geografie": ("globe", "green"), "chemie": ("flask", "violet"),
                 "physik": ("atom", "orange"), "biologie": ("leaf", "teal"), "englisch": ("letter", "blue"),
                 "spanisch": ("letter", "red"), "geschichte": ("crown", "orange"), "ethik": ("scale", "violet"),
                 "musik": ("heart", "red"), "mbi": ("grid", "blue"), "franzoesisch": ("letter", "blue"),
                 "latein": ("crown", "gold"), "russisch": ("letter", "red"), "italienisch": ("letter", "green"),
                 "sozialkunde": ("scale", "teal"), "wirtschaft_recht": ("target", "orange"),
                 "informatik": ("grid", "violet"), "mnt": ("flask", "green")}
PROFI_RUN = 10  # so viele Aufgaben eines Themas hintereinander beim ersten Versuch richtig
TOPIC_ICONS = {"brueche": "pie", "multiplikation": "times", "division": "divide", "rationale": "plusminus",
               "zuordnungen": "scale", "terme": "letter", "gleichungen": "scale", "koordinaten": "grid",
               "prozent": "percent", "flaechen": "square", "teilbarkeit": "divide"}


def _stats(mw) -> dict:
    db = mw.db
    stars = db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id='mathe' AND reason IN ('daily','friday') AND delta>0")["c"]
    solved = db.one("SELECT COUNT(*) c FROM tasks t JOIN sessions s ON s.id=t.session_id "
                    "WHERE t.status='done' AND t.final_correct=1 AND s.kind!='placement'")["c"]
    fixed = db.one("SELECT COUNT(*) c FROM review_items WHERE status='done'")["c"] + \
        db.one("SELECT COUNT(*) c FROM lw_review WHERE status='done'")["c"]
    solved_math = solved
    solved += db.one("SELECT COUNT(*) c FROM lw_tasks t JOIN lw_sessions s ON s.id=t.session_id "
                     "WHERE t.done=1 AND (t.review='ok' OR (t.review IS NULL AND t.final_correct=1))")["c"]
    rewards = db.one("SELECT COUNT(*) c FROM rewards WHERE subject_id='mathe' AND status!='cancelled'")["c"]
    blitz = db.one("SELECT MAX(correct) m FROM blitz_rounds WHERE status='done'")["m"] or 0
    flawless = db.one(
        "SELECT COUNT(*) c FROM sessions s WHERE s.kind='daily' AND s.status='completed' AND NOT EXISTS ("
        "SELECT 1 FROM tasks t WHERE t.session_id=s.id AND t.retry_of IS NULL AND COALESCE(t.first_correct,0)=0)")["c"]
    very_good = any((json.loads(r["result"]) if r["result"] else {}).get("grade") == "sehr gut"
                    for r in db.q("SELECT result FROM sessions WHERE kind='friday' AND status='completed'"))
    rounds = db.one("SELECT COUNT(*) c FROM blitz_rounds WHERE status='done'")["c"]
    probes = [(json.loads(r["result"]) or {}).get("probe") for r in db.q(
        "SELECT result FROM sessions WHERE kind='extra' AND status='completed' AND result LIKE '%\"probe\"%'")]
    probes = [p for p in probes if p]
    comeback = any((json.loads(r["result"]) if r["result"] else {}).get("success") for r in db.q(
        "SELECT result FROM sessions WHERE kind IN ('daily','friday') AND retry_used=1 AND status='completed'")
        if (json.loads(r["result"]) if r["result"] else {}).get("first_correct", 0)
        < (json.loads(r["result"]) if r["result"] else {}).get("needed", 0))
    topics20 = db.one("SELECT COUNT(*) c FROM (SELECT t.topic_id FROM tasks t JOIN sessions s ON s.id=t.session_id "
                      "WHERE t.final_correct=1 AND s.kind!='placement' GROUP BY t.topic_id HAVING COUNT(*)>=20)")["c"]
    top = db.one("SELECT COUNT(*) c FROM skills WHERE level=3 AND source='adaptiv'")["c"]
    from .goals import weeks_all_done
    stars_all = db.one("SELECT COUNT(*) c FROM star_ledger WHERE reason IN ('daily','friday') AND delta>0")["c"]
    days = [r["day"] for r in db.q(
        "SELECT day FROM sessions WHERE status='completed' AND kind!='placement' UNION "
        "SELECT day FROM lw_sessions WHERE status='completed' UNION "
        "SELECT day FROM blitz_rounds WHERE status='done'")]
    weekend_days = sum(1 for d in days if d and date.fromisoformat(d).weekday() >= 5)
    weekend = weekend_days >= 1
    very_good_n = sum(1 for r in db.q("SELECT result FROM sessions WHERE kind='friday' AND status='completed'")
                      if (json.loads(r["result"]) if r["result"] else {}).get("grade") == "sehr gut")
    first_day = min((d for d in days if d), default=None)
    one_year = bool(first_day) and date.fromisoformat(first_day) <= mw.clock.today() - timedelta(days=365)
    return {"weekend_days": weekend_days, "very_good_n": very_good_n, "one_year": one_year,
            "probe_very_good": sum(1 for p in probes if p.get("grade") == "sehr gut"),
            "stars_all": stars_all, "learn_days": len(days), "weekend": weekend, "solved_cat": solved - solved_math,
            "stars": stars, "solved": solved, "solved_math": solved_math, "fixed": fixed, "rewards": rewards, "blitz": blitz,
            "flawless": flawless, "very_good": very_good, "rounds": rounds,
            "probes": len(probes), "probe_grades": {p.get("grade") for p in probes},
            "comeback": comeback, "topics20": topics20, "top_level": top,
            "goal_weeks": weeks_all_done(mw), "ferien_days": mw.ferien_days(), **_streaks(mw)}


def _streaks(mw) -> dict:
    """Längste Folge erfolgreicher Lerntage; Wochenende, Ferien, Feiertage unterbrechen nicht."""
    star_days = {r["day"] for r in mw.db.q("SELECT day FROM star_ledger WHERE subject_id='mathe' AND reason IN ('daily','friday') AND delta>0")}
    first = mw.db.one("SELECT MIN(day) d FROM sessions WHERE kind IN ('daily','friday')")["d"]
    best = cur = 0
    full_week = False
    if first:
        today = mw.clock.today()
        d = date.fromisoformat(first)
        week_stars: dict[date, int] = {}
        while d <= today:
            if d.isoformat() in star_days:
                cur += 1
                best = max(best, cur)
                monday = d - timedelta(days=d.weekday())
                week_stars[monday] = week_stars.get(monday, 0) + 1
            elif mw.day_info(d)["kind"] is not None and d < today:
                cur = 0  # Lerntag ohne Stern (heute zählt erst, wenn er vorbei ist)
            d += timedelta(days=1)
        full_week = any(n >= 5 for n in week_stars.values())
        full_weeks = sum(1 for n in week_stars.values() if n >= 5)
    else:
        full_weeks = 0
    return {"best_streak": best, "streak": cur, "full_week": full_week, "full_weeks": full_weeks}


def _profi_topics(mw) -> set[str]:
    rows = mw.db.q("SELECT t.topic_id, t.first_correct FROM tasks t JOIN sessions s ON s.id=t.session_id "
                   "WHERE s.kind IN ('daily','friday','extra') AND t.retry_of IS NULL AND t.status='done' "
                   "ORDER BY s.day, s.id, t.pos")
    run: dict[str, int] = {}
    out = set()
    for r in rows:
        run[r["topic_id"]] = run.get(r["topic_id"], 0) + 1 if r["first_correct"] else 0
        if run[r["topic_id"]] >= PROFI_RUN:
            out.add(r["topic_id"])
    return out


def earned_codes(mw) -> set[str]:
    st = _stats(mw)
    rules = {
        "erster_stern": st["stars"] >= 1, "sterne_10": st["stars"] >= 10, "sterne_25": st["stars"] >= 25,
        "serie_3": st["best_streak"] >= 3, "serie_5": st["best_streak"] >= 5, "serie_10": st["best_streak"] >= 10,
        "woche_voll": st["full_week"], "fehlerfrei": st["flawless"] >= 1, "kontrolle_sehr_gut": st["very_good"],
        "fehlerheft_1": st["fixed"] >= 1, "fehlerheft_10": st["fixed"] >= 10,
        "aufgaben_100": st["solved"] >= 100, "aufgaben_500": st["solved"] >= 500,
        "blitz_15": st["blitz"] >= 15, "belohnung": st["rewards"] >= 1,
        "sterne_50": st["stars"] >= 50, "sterne_100": st["stars"] >= 100, "serie_20": st["best_streak"] >= 20,
        "fehlerfrei_5": st["flawless"] >= 5, "fehlerheft_25": st["fixed"] >= 25, "aufgaben_1000": st["solved_math"] >= 1000,
        "blitz_25": st["blitz"] >= 25, "blitz_runden_10": st["rounds"] >= 10,
        "probe_1": st["probes"] >= 1, "probe_gut": bool(st["probe_grades"] & {"gut", "sehr gut"}),
        "probe_sehr_gut": "sehr gut" in st["probe_grades"],
        "wochenziel_1": st["goal_weeks"] >= 1, "wochenziel_4": st["goal_weeks"] >= 4,
        "comeback": st["comeback"], "allrounder": st["topics20"] >= 5, "gipfel": st["top_level"] >= 1,
        "gesamt_50": st["stars_all"] >= 50, "gesamt_150": st["stars_all"] >= 150, "gesamt_300": st["stars_all"] >= 300,
        "lerntage_10": st["learn_days"] >= 10, "lerntage_30": st["learn_days"] >= 30, "lerntage_100": st["learn_days"] >= 100,
        "wochenende": st["weekend"], "serie_30": st["best_streak"] >= 30,
        "fehlerheft_50": st["fixed"] >= 50, "katalog_100": st["solved_cat"] >= 100, "katalog_500": st["solved_cat"] >= 500,
        "aufgaben_2000": st["solved"] >= 2000, "blitz_runden_25": st["rounds"] >= 25,
        "wochenziel_10": st["goal_weeks"] >= 10, "probe_3": st["probes"] >= 3,
        "gesamt_500": st["stars_all"] >= 500, "serie_50": st["best_streak"] >= 50, "woche_voll_4": st["full_weeks"] >= 4,
        "lerntage_200": st["learn_days"] >= 200, "ein_jahr": st["one_year"], "wochenende_5": st["weekend_days"] >= 5,
        "aufgaben_5000": st["solved"] >= 5000, "katalog_1000": st["solved_cat"] >= 1000,
        "fehlerheft_100": st["fixed"] >= 100, "kontrolle_sehr_gut_5": st["very_good_n"] >= 5,
        "blitz_runden_50": st["rounds"] >= 50, "wochenziel_20": st["goal_weeks"] >= 20,
        "probe_5": st["probes"] >= 5, "probe_sehr_gut_3": st["probe_very_good"] >= 3,
        "ferien_1": st["ferien_days"] >= 1, "ferien_5": st["ferien_days"] >= 5, "ferien_10": st["ferien_days"] >= 10,
    }
    codes = {c for c, ok in rules.items() if ok}
    codes |= {f"profi:{t}" for t in _profi_topics(mw)}
    codes |= _subject_codes(mw)
    profis = [c for c in codes if c.startswith("profi:")]
    if len(profis) >= 5:
        codes.add("themen_profi_5")
    if len(profis) >= 15:
        codes.add("themen_profi_15")
    others = len([c for c in codes if not c.startswith("abzeichen_")])
    if others >= 25:
        codes.add("abzeichen_25")
    if others >= 50:
        codes.add("abzeichen_50")
    return codes


def _ok_first(r) -> bool:
    return r["review"] == "ok" if r["review"] in ("ok", "wrong") else bool(r["first_correct"])


def _subject_codes(mw) -> set[str]:
    """Abzeichen der Katalogfächer und die fächerübergreifenden Abzeichen."""
    db = mw.db
    out: set[str] = set()
    for r in db.q("SELECT subject_id, COUNT(*) c FROM star_ledger WHERE subject_id!='mathe' AND reason='daily' AND delta>0 "
                  "GROUP BY subject_id"):
        if r["c"] >= 1:
            out.add(f"fach:{r['subject_id']}:1")
        for n in ("10", "25", "50", "100"):
            if r["c"] >= int(n):
                out.add(f"fach:{r['subject_id']}:{n}")
    for r in db.q("SELECT subject_id FROM lw_review WHERE status='done' GROUP BY subject_id HAVING COUNT(*)>=?",
                  (FACH_FEHLERHEFT,)):
        out.add(f"fach:{r['subject_id']}:fehlerheft")
    rows = db.q("SELECT s.id sid, s.subject_id, s.status, b.topic_id, t.first_correct, t.review, t.final_correct FROM lw_tasks t "
                "JOIN lw_sessions s ON s.id=t.session_id JOIN task_bank b ON b.id=t.bank_id "
                "WHERE t.done=1 ORDER BY s.day, s.id, t.idx")
    flawless: dict[int, bool] = {}
    run: dict[tuple, int] = {}
    solved: dict[tuple, int] = {}
    for r in rows:
        ok = _ok_first(r)
        if r["review"] == "ok" or (r["review"] is None and r["final_correct"]):
            k = (r["subject_id"], r["topic_id"])
            solved[k] = solved.get(k, 0) + 1
        if r["status"] == "completed":
            flawless[r["sid"]] = flawless.get(r["sid"], True) and ok
        key = (r["subject_id"], r["topic_id"])
        run[key] = run.get(key, 0) + 1 if ok else 0
        if run[key] >= PROFI_RUN:
            out.add(f"profi:{key[0]}:{key[1]}")
    subj = {r["id"]: r["subject_id"] for r in db.q("SELECT id, subject_id FROM lw_sessions")}
    out |= {f"fach:{subj[sid]}:fehlerfrei" for sid, ok in flawless.items() if ok}
    topics_per: dict[str, int] = {}
    for (sid, _), n in solved.items():
        if n >= ENTDECKER_AUFGABEN:
            topics_per[sid] = topics_per.get(sid, 0) + 1
    out |= {f"fach:{sid}:entdecker" for sid, n in topics_per.items() if n >= ENTDECKER_THEMEN}
    out |= {f"fach:{sid}:forscher" for sid, n in topics_per.items() if n >= FORSCHER_THEMEN}
    profi_per: dict[str, int] = {}
    for c in out:
        if c.startswith("profi:") and c.count(":") == 2:
            profi_per[c.split(":")[1]] = profi_per.get(c.split(":")[1], 0) + 1
    out |= {f"fach:{sid}:ass" for sid, n in profi_per.items() if n >= ASS_THEMEN}
    math_flawless = db.one(
        "SELECT COUNT(*) c FROM sessions s WHERE s.kind='daily' AND s.status='completed' AND NOT EXISTS ("
        "SELECT 1 FROM tasks t WHERE t.session_id=s.id AND t.retry_of IS NULL AND COALESCE(t.first_correct,0)=0)")["c"]
    flawless_all = math_flawless + sum(1 for ok in flawless.values() if ok)
    if flawless_all >= 10:
        out.add("fehlerfrei_alle_10")
    if flawless_all >= 25:
        out.add("fehlerfrei_alle_25")
    # fächerübergreifend: Sterne je Tag und Fach
    per_day: dict[str, set] = {}
    for r in db.q("SELECT DISTINCT day, subject_id FROM star_ledger WHERE reason IN ('daily','friday') AND delta>0"):
        per_day.setdefault(r["day"], set()).add(r["subject_id"])
    if any(len(v) >= 3 for v in per_day.values()):
        out.add("faecher_3")
    if any(len(v) >= 5 for v in per_day.values()):
        out.add("faecher_5")
    if any(len(v) >= 6 for v in per_day.values()):
        out.add("faecher_6")
    enabled = {r["id"] for r in db.q("SELECT id FROM subjects WHERE enabled=1 AND archived=0")}
    with_star = set().union(*per_day.values()) if per_day else set()
    if len(enabled) >= 2 and enabled <= with_star:
        out.add("faecher_alle")
    full = _all_done_days(mw)
    if full >= 1:
        out.add("alles_geschafft")
    if full >= 5:
        out.add("alles_geschafft_5")
    if full >= 20:
        out.add("alles_geschafft_20")
    if full >= 50:
        out.add("alles_geschafft_50")
    return out


def _all_done_days(mw) -> int:
    """An wie vielen Tagen waren alle geplanten Fächer (mindestens zwei) erledigt? Zählt Tage mit einer
    abgeschlossenen Katalogserie, an denen jedes Fach mit Plan eine abgeschlossene Serie hat."""
    from .lernwelt import plan_for
    days = [r["day"] for r in mw.db.q("SELECT DISTINCT day FROM lw_sessions WHERE status='completed'")]
    subjects = [r["id"] for r in mw.db.q("SELECT id FROM subjects WHERE enabled=1 AND archived=0")]
    n = 0
    for d in days:
        day = date.fromisoformat(d)
        if day.weekday() > 4:
            continue
        planned = [s for s in subjects if plan_for(mw, s, day)[day.weekday()]["count"]]
        if len(planned) < 2:
            continue
        done = {r["subject_id"] for r in mw.db.q("SELECT subject_id FROM lw_sessions WHERE day=? AND status='completed'", (d,))}
        if mw.db.one("SELECT 1 FROM sessions WHERE day=? AND kind IN ('daily','friday') AND status='completed'", (d,)):
            done.add("mathe")
        if all(s in done for s in planned):
            n += 1
    return n


def award_new(mw, notify: bool = True) -> list[dict]:
    """Neu verdiente Abzeichen eintragen und zurückgeben (idempotent).

    ``notify=False`` beim Start: rückwirkend vergebene Abzeichen lösen kein HA-Ereignis aus,
    sonst käme nach einem Update eine Flut von Benachrichtigungen.
    """
    have = {r["code"] for r in mw.db.q("SELECT code FROM badges")}
    new = sorted(earned_codes(mw) - have)
    out = []
    for code in new:
        cur = mw.db.x("INSERT OR IGNORE INTO badges(code, earned_at, day) VALUES(?,?,?)",
                      (code, mw.clock.iso(), mw.clock.today().isoformat()))
        if cur.rowcount:
            out.append(describe(mw, code))
    for b in out if notify else []:
        mw._event("abzeichen", {"code": b["code"], "name": b["name"]})
    return out


def describe(mw, code: str, row=None) -> dict:
    if code.startswith("fach:"):
        _, sid, kind = code.split(":", 2)
        sub = mw.db.one("SELECT name FROM subjects WHERE id=?", (sid,))
        name = sub["name"] if sub else sid
        icon, color = SUBJECT_STYLE.get(sid, ("medal", "violet"))
        t = SUBJECT_BADGES.get(kind, (code, "", "medal"))
        info = (t[0].format(name=name), t[1].format(name=name), t[2].format(icon=icon), color)
    elif code.startswith("profi:") and code.count(":") == 2:
        _, sid, tid = code.split(":")
        t = mw.db.one("SELECT name FROM subject_topics WHERE subject_id=? AND id=?", (sid, tid))
        name = t["name"] if t else tid
        icon, color = SUBJECT_STYLE.get(sid, ("medal", "violet"))
        info = (f"Profi: {name}", f"{PROFI_RUN} Aufgaben aus {name} hintereinander beim ersten Versuch richtig", icon, color)
    elif code.startswith("profi:"):
        tid = code[6:]
        t = mw.db.one("SELECT name FROM topics WHERE id=?", (tid,))
        name = t["name"] if t else tid
        info = (f"Profi: {name}", f"{PROFI_RUN} Aufgaben aus {name} hintereinander beim ersten Versuch richtig",
                TOPIC_ICONS.get(tid, "medal"), "violet")
    else:
        info = BADGES.get(code, (code, "", "medal", "gray"))
    return {"code": code, "name": info[0], "how": info[1], "icon": info[2], "color": info[3],
            "earned": row is not None, "earned_at": row["earned_at"] if row else None,
            "seen": bool(row["seen"]) if row else False}


# 0.1.52: Abzeichen, die sich zählen lassen: Kennung -> (Wert aus _stats, Ziel). Dieselben Grenzen wie in earned_codes.
COUNTED: dict[str, tuple[str, int]] = {
    "erster_stern": ("stars", 1), "sterne_10": ("stars", 10), "sterne_25": ("stars", 25), "sterne_50": ("stars", 50),
    "sterne_100": ("stars", 100),
    "serie_3": ("best_streak", 3), "serie_5": ("best_streak", 5), "serie_10": ("best_streak", 10),
    "serie_20": ("best_streak", 20), "serie_30": ("best_streak", 30), "serie_50": ("best_streak", 50),
    "fehlerheft_1": ("fixed", 1), "fehlerheft_10": ("fixed", 10), "fehlerheft_25": ("fixed", 25),
    "fehlerheft_50": ("fixed", 50), "fehlerheft_100": ("fixed", 100),
    "aufgaben_100": ("solved", 100), "aufgaben_500": ("solved", 500), "aufgaben_2000": ("solved", 2000),
    "aufgaben_5000": ("solved", 5000), "aufgaben_1000": ("solved_math", 1000),
    "blitz_15": ("blitz", 15), "blitz_25": ("blitz", 25),
    "blitz_runden_10": ("rounds", 10), "blitz_runden_25": ("rounds", 25), "blitz_runden_50": ("rounds", 50),
    "wochenziel_1": ("goal_weeks", 1), "wochenziel_4": ("goal_weeks", 4), "wochenziel_10": ("goal_weeks", 10),
    "wochenziel_20": ("goal_weeks", 20),
    "lerntage_10": ("learn_days", 10), "lerntage_30": ("learn_days", 30), "lerntage_100": ("learn_days", 100),
    "lerntage_200": ("learn_days", 200),
    "katalog_100": ("solved_cat", 100), "katalog_500": ("solved_cat", 500), "katalog_1000": ("solved_cat", 1000),
    "probe_1": ("probes", 1), "probe_3": ("probes", 3), "probe_5": ("probes", 5),
    "fehlerfrei": ("flawless", 1), "fehlerfrei_5": ("flawless", 5),
}


def next_up(mw, limit: int = 3) -> list[dict]:
    """Die nächsten erreichbaren Abzeichen mit Stand: am weitesten fortgeschritten zuerst, je Art nur eines."""
    have = {r["code"] for r in mw.db.q("SELECT code FROM badges")}
    st = _stats(mw)
    st["best_streak"] = st["streak"]  # der Weg zur nächsten Serie beginnt bei der laufenden, nicht bei der besten
    best: dict[str, tuple] = {}
    for pos, (code, (key, goal)) in enumerate(COUNTED.items()):
        if code in have:
            continue
        now = min(int(st[key]), goal - 1)
        cand = (-now / goal, goal, pos, code, now)
        if key not in best or cand < best[key]:
            best[key] = cand
    return [{**describe(mw, code), "have": now, "goal": goal}
            for _, goal, _, code, now in sorted(best.values())[:limit]]


def catalog(mw) -> list[dict]:
    """Alle Abzeichen: verdiente zuerst, dann die noch offenen (auch Profi für aktive Themen)."""
    rows = {r["code"]: r for r in mw.db.q("SELECT * FROM badges ORDER BY earned_at")}
    codes = list(BADGES)
    active = mw._usable(mw.config_for(mw.clock.today()))
    codes += [f"profi:{t}" for t in sorted(active)]
    for sub in mw.db.q("SELECT id FROM subjects WHERE enabled=1 AND archived=0 AND id!='mathe' ORDER BY sort, id"):
        codes += [f"fach:{sub['id']}:{k}" for k in SUBJECT_BADGES]
    # Profi-Abzeichen der Katalogthemen erscheinen erst, wenn sie verdient sind (sonst wären es über 80 graue)
    codes += [c for c in rows if c not in codes]
    items = [describe(mw, c, rows.get(c)) for c in codes]
    return sorted(items, key=lambda b: (not b["earned"], b["earned_at"] or ""))


def unseen(mw) -> list[dict]:
    return [describe(mw, r["code"], r) for r in mw.db.q("SELECT * FROM badges WHERE seen=0 ORDER BY earned_at")]


def mark_seen(mw) -> None:
    mw.db.x("UPDATE badges SET seen=1 WHERE seen=0")
