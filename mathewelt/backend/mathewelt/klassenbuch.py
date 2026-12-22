"""Klassenbuch: Lehrstoff aus EduPage übernehmen.

Die App meldet sich mit dem Konto aus der App-Konfiguration bei EduPage an (Schülerkonto
oder Elternkonto mit ausgewähltem Kind), liest für die letzten Schultage den eingetragenen
Lehrstoff je Stunde und ordnet ihn den Themen von Lernorbit zu.

Standard ist ein Vorschlag im Elternbereich („Freischalten“ oder „Passt nicht“). In den
Einstellungen lässt sich auf automatisches Freischalten umstellen.

Zugangsdaten stehen nur in ``/data/options.json`` und werden nie gespeichert, ausgegeben
oder protokolliert.
"""

from __future__ import annotations

import json
import logging
import re
import threading
import unicodedata
from datetime import date, timedelta
from pathlib import Path

from .service import MathError

log = logging.getLogger("mathewelt.klassenbuch")

OPTIONS_FILE = Path("/data/options.json")
DAYS = 10           # je Abruf so viele Tage zurück (der erste Abruf holt das ganze Schuljahr)
MATH_FOCUS_DAYS = 7  # Mathe: Lehrstoff dieser Tage wird „Lehrstoff der Woche“
FETCH_HOUR = 15     # ab dieser Uhrzeit einmal täglich abrufen
RETRY_HOURS = 3


# EduPage-Fachname -> Fach von Lernorbit (Teilwort, klein, ohne Umlaute)
SUBJECT_WORDS = [("mathe", "mathe"), ("deutsch", "deutsch"), ("biolog", "biologie"), ("chemie", "chemie"),
                 ("physik", "physik"), ("geograf", "geografie"), ("geograph", "geografie"), ("erdkunde", "geografie")]
SKIP_SUBJECT_WORDS = ("forder", "foerder", "daz")  # Matheförderung, DaZ usw. nicht zuordnen

# Zusätzliche Stichwörter je Thema (neben den Namen von Thema und Unterthemen)
KEYWORDS: dict[str, dict[str, list[str]]] = {
    "mathe": {
        "teilbarkeit": ["teiler", "vielfache", "primzahl", "teilbar", "ggt", "kgv", "primfaktor"],
        "flaechen": ["flaeche", "flaecheninhalt", "volumen", "rechteck", "dreieck", "quader", "wuerfel",
                     "parallelogramm", "oberflaeche", "trapez"],
        "multiplikation": ["multiplikation", "multiplizieren", "einmaleins", "malnehmen"],
        "division": ["division", "dividieren", "teilen"],
        "brueche": ["bruch", "brueche", "bruchrechnung", "kuerzen", "erweitern", "nenner", "zaehler"],
        "rationale": ["rational", "negative", "ganze", "vorzeichen", "zahlengerade", "betrag"],
        "zuordnungen": ["zuordnung", "proportional", "antiproportional", "dreisatz", "wertetabelle"],
        "prozent": ["prozent", "prozentwert", "grundwert", "prozentsatz", "rabatt", "zinsen", "zins"],
        "terme": ["term", "terme", "ausklammern", "ausmultiplizieren", "binomisch", "variable", "termumformung",
                  "zusammenfassen", "klammer"],
        "gleichungen": ["gleichung", "gleichungen", "aequivalenzumformung", "umformung", "loesungsmenge"],
        "lin_funktionen": ["lineare funktion", "steigung", "geradengleichung", "anstieg"],
        "kreis": ["kreis", "zylinder", "kreiszahl"],
        "potenzen": ["potenz", "wurzel", "quadratwurzel", "zehnerpotenz"],
        "pythagoras": ["pythagoras", "hypotenuse", "kathete"],
        "stochastik": ["wahrscheinlichkeit", "zufall", "baumdiagramm", "haeufigkeit"],
        "winkel": ["winkel", "nebenwinkel", "scheitelwinkel", "stufenwinkel", "wechselwinkel", "winkelsumme",
                   "innenwinkel", "geradenkreuzung"],
        "daten": ["mittelwert", "durchschnitt", "median", "zentralwert", "spannweite", "statistik"],
    },
    "physik": {
        "waerme": ["aggregatzustand", "schmelzen", "sieden", "verdampfen", "kondensieren", "teilchenmodell",
                   "erstarren", "waermekapazitaet"],
        "temperatur": ["thermometer", "temperatur", "celsius", "kelvin", "thermo", "temperaturmessung"],
        "ausdehnung": ["ausdehnung", "dehnung", "verlaengerung", "laengenausdehnung", "bimetall", "volumenausdehnung"],
        "waermeuebertragung": ["waermeuebertragung", "waermeleitung", "waermestroemung", "waermestrahlung", "daemmung",
                               "waermedaemmung", "leidenfrost", "konvektion", "isolation"],
        # 0.1.38
        "protokoll": ["protokoll", "versuchsprotokoll", "hypothese", "messfehler", "messreihe", "experimentieren"],
    },
    "geografie": {
        "erdaufbau": ["platten", "plattenbewegung", "plattentektonik", "kontinentaldrift", "erdkruste", "erdmantel",
                      "erdkern", "schalenbau", "wegener", "subduktion"],
        "vulkane_erdbeben": ["vulkan", "erdbeben", "tsunami", "magma", "lava", "seismograph", "richterskala"],
        "gradnetz": ["gradnetz", "breitengrad", "laengengrad", "breitenkreis", "laengenkreis", "aequator", "nullmeridian",
                     "lagebestimmung", "koordinaten"],
        "klima": ["beleuchtungszone", "jahreszeit", "klimafaktor", "sonnenstand", "polartag", "polarnacht"],
        "klimadiagramme": ["klimadiagramm"],
        "vegetation": ["vegetationszone", "klimazone", "regenwald", "savanne", "wueste", "tundra", "taiga"],
        "gesteine": ["gestein", "gesteinskreislauf", "erdgeschichte", "fossil", "magmatit", "sediment", "metamorph"],
        "formung": ["gletscher", "erosion", "verwitterung", "eiszeit", "flusslauf", "duene", "kueste"],
        "bevoelkerung": ["bevoelkerung", "migration", "verstaedterung", "flucht"],
        "landwirtschaft": ["landwirtschaft", "ernaehrung", "anbau", "plantage"],
        "energie": ["energierohstoff", "erdoel", "kohle", "erdgas", "erneuerbar"],
        "tourismus": ["tourismus", "freizeit", "urlaub"],
        # 0.1.38
        "nachhaltigkeit": ["nachhaltigkeit", "nachhaltig", "weihnachtsbaum", "weihnachtsbaeume", "forstwirtschaft", "fussabdruck",
                           "klimaschutz", "klimawandel", "waldsterben", "mischwald", "borkenkaefer"],
    },
    "chemie": {
        "labor": ["labor", "laborfuehrerschein", "belehrung", "sicherheit", "brenner", "laborgeraete", "gasbrenner"],
        "trennverfahren": ["trennverfahren", "stofftrennung", "filtrieren", "filtration", "destillation", "destillieren",
                           "chromatografie", "sedimentieren", "dekantieren", "eindampfen"],
    },
    "biologie": {
        "kennzeichen": ["merkmale des lebens", "kennzeichen", "lebewesen", "lebendig"],
        "einzeller": ["einzeller", "pantoffeltierchen", "amoebe", "euglena", "augentierchen", "wimpertierchen",
                      "geisseltierchen", "protozoen"],
    },
    "deutsch": {
        "komma": ["komma", "kommasetzung", "satzzeichen", "zeichensetzung"],
        "rechtschreibung": ["diktat", "grossschreibung", "kleinschreibung", "schreibung"],
        "satzglieder": ["subjekt", "praedikat", "objekt", "adverbial"],
        "figuren": ["figurencharakterisierung", "charakterisierung", "charakterisieren", "figur", "figuren",
                    "charaktereigenschaft"],
        "epik": ["erzaehler", "erzaehlperspektive", "kurzgeschichte", "anekdote", "novelle", "erzaehltext"],
        "schreiben": ["inhaltsangabe", "bericht", "eroerterung", "beschreibung", "argumentieren"],
    },
}


# 0.1.53: Fach -> {"words": [...], "topics": [...]}: allgemeine Wiederholung („Repaso“) zählt für die Grundlagenthemen
REVIEW: dict[str, dict] = {}
# 0.1.53: (Wort, Fach): eindeutiger Stoff, der auch dann zu diesem Fach zählt, wenn er unter einem anderen eingetragen ist
ANYWHERE: list[tuple[str, str]] = []


def _load_extra_subjects() -> None:
    """0.1.44: Fachnamen und Stichwörter der neuen Fächer stehen neben den Paketen in packs/klassenbuch/<fach>.json."""
    import json
    from pathlib import Path
    for path in sorted((Path(__file__).parent / "packs" / "klassenbuch").glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        sid = path.stem
        for w in d.get("subject_words", []):
            if (w, sid) not in SUBJECT_WORDS:
                SUBJECT_WORDS.append((w, sid))
        KEYWORDS.setdefault(sid, {}).update(d.get("keywords", {}))
        if d.get("review"):
            REVIEW[sid] = d["review"]
        for w in d.get("anywhere", []):
            ANYWHERE.append((w, sid))


_load_extra_subjects()
STOP = {"und", "oder", "der", "die", "das", "den", "dem", "des", "ein", "eine", "einer", "mit", "von", "vom", "zum",
        "zur", "fuer", "auf", "aus", "bei", "nach", "ueber", "unter", "im", "in", "am", "an", "zu", "als",
        "einfuehrung", "wiederholung", "uebung", "uebungen", "ueben", "test", "kontrolle", "lernkontrolle",
        "klassenarbeit", "arbeit", "vergleich", "aufgaben", "aufgabe", "teil", "fortsetzung", "thema", "themen",
        "zahlen", "rechnen", "berechnen", "sachaufgaben", "stunde", "lk", "hausaufgaben", "besprechen", "auswertung",
        "ueberblick", "grundlagen", "allgemein", "einstieg", "abschluss", "schriftlich", "muendlich", "mdl", "lzk",
        "vertretung", "merkstoff", "experiment", "versuch", "kapitel", "zusammenfassung"}
# Lehrstoff ohne Übungsaufgaben: Lektüre (Buch lesen) und Organisatorisches
LEKTUERE_WORDS = ("kapitel", "lektuere", "lesetagebuch", "buchvorstellung")
ORGA_WORDS = ("arbeitsplan", "organisatorisches", "klassenleiter", "wandertag", "exkursion", "projekttag", "zeugnis")
# 0.1.53: gelten nur, wenn kein Thema passt (sonst zählt der Unterrichtsstoff im selben Eintrag)
ORGA_SOFT = ("schulball", "vergleichen der aufgaben", "besprechung", "wahlaufgaben", "exercise grid", "wissenstand",
             "wissensstand", "einfuehrung ap", "materialien", "weihnacht", "christmas", "halloween", "techn. zeichnen",
             "technisches zeichnen", "spontaneinfuehrung")
TEST_RE = re.compile(r"\b(?:lk|lzk|ka|test|tests|kurztest|kurzkontrolle|lernkontrolle|leistungskontrolle|"
                     r"lernzielkontrolle|klassenarbeit|vokabeltest)\d*\b")


# ------------------------------------------------------------------ Hilfen

def _fold(s: str) -> str:
    s = (s or "").lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        s = s.replace(a, b)
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))   # „números“ -> „numeros“
    return re.sub(r"([a-z])\1{2,}", r"\1\1", s)   # Tippfehler „Verzeichnissstruktur“


def _stem(w: str) -> str:
    for suf in ("ungen", "ung", "ern", "en", "er", "es", "e", "n", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


def _words(text: str) -> list[str]:
    out = []
    for w in re.findall(r"[a-z0-9]+", _fold(text)):
        if w in STOP or (len(w) < 4 and w not in ("ggt", "kgv")):
            continue
        out.append(_stem(w))
    return out


def _hits(text_words: list[str], keys: list[str]) -> int:
    """Wie viele der Stichwörter kommen im Text vor (auch als Wortteil, z. B. „Termumformung“)?"""
    n = 0
    for k in dict.fromkeys(keys):
        if any(w == k or (len(k) >= 4 and (w.startswith(k) or k.startswith(w) and len(w) >= 5))
               or (len(k) >= 5 and k in w) for w in text_words):
            n += 1
    return n


def clean(text: str) -> str:
    """„(Vertretung) Sabri: Ausdehnung“ -> „Ausdehnung“."""
    return re.sub(r"^\s*\((?:vertretung|vtr\.?)\)\s*(?:[^:]{1,30}:)?\s*", "", text or "", flags=re.I).strip()


def map_subject(name: str) -> str | None:
    f = _fold(name)
    if any(x in f for x in SKIP_SUBJECT_WORDS):
        return None
    # 0.1.45: das längste passende Teilwort gewinnt („Medienbildung und Informatik“ -> MBI, „Informatik“ -> Informatik)
    hits = [(len(word), -i, sid) for i, (word, sid) in enumerate(SUBJECT_WORDS) if word in f]
    return max(hits)[2] if hits else None


def lesson_subject(subject: str, curriculum: str) -> str | None:
    """Fach einer Stunde. Eindeutiger Stoff, der im falschen Fach steht, zählt zu seinem richtigen Fach."""
    sid = map_subject(subject)
    if sid:
        t = _fold(curriculum)
        for w, other in ANYWHERE:
            if w in t:
                return other
    return sid


def timetable_subjects(m) -> set[str]:
    """Fächer, die in den letzten vier Wochen im EduPage-Stundenplan standen."""
    since = (m.clock.today() - timedelta(days=PLAN_DAYS)).isoformat()
    return {map_subject(r["subject"]) for r in m.db.q("SELECT DISTINCT subject FROM kb_lessons WHERE day>=?",
                                                      (since,))} - {None}


def fits_grade(m, sid: str, timetable: set[str] | None = None) -> bool:
    """Passt das Fach zur Klasse? 0.1.53: Auch ja, wenn die Schule es früher unterrichtet als der Lehrplan
    (Fach steht im Stundenplan) und es Themen für diese Klasse gibt, z. B. Sozialkunde in Klasse 7."""
    from .subjects import in_grade, topic_in_grade
    grade = m.settings.get("child_grade")
    if in_grade(sid, grade):
        return True
    if sid not in (timetable_subjects(m) if timetable is None else timetable):
        return False
    from . import katalog
    katalog.sync(m)
    return any(topic_in_grade(r["grade"], grade)
               for r in m.db.q("SELECT grade FROM subject_topics WHERE subject_id=?", (sid,)))


# ------------------------------------------------------------------ Zuordnung

def _targets(m, subject: str) -> list[dict]:
    """Mögliche Ziele eines Fachs: Mathe-Themen mit Unterthemen, sonst Katalogthemen."""
    kw = KEYWORDS.get(subject, {})
    if subject == "mathe":
        out = []
        for t in m.db.q("SELECT id, name FROM topics WHERE archived=0"):
            subs = [{"id": s["id"], "name": s["name"], "keys": _words(s["name"])}
                    for s in m.db.q("SELECT id, name FROM subtopics WHERE topic_id=? AND archived=0", (t["id"],))]
            keys = _words(t["name"]) + [_stem(w) for k in kw.get(t["id"], []) for w in _words(k)]
            out.append({"id": t["id"], "name": t["name"], "keys": keys, "subs": subs,
                        "name_keys": _words(t["name"])})
        return out
    from . import katalog
    katalog.sync(m)
    return [{"id": t["id"], "name": t["name"],
             "keys": _words(re.sub(r"\(.*?\)", " ", t["name"])) + _words(t["name"])
             + [_stem(w) for k in kw.get(t["id"], []) for w in _words(k)], "subs": [], "name_keys": _words(t["name"]),
             "grade": t["grade"]}
            for t in m.db.q("SELECT id, name, grade FROM subject_topics WHERE subject_id=?", (subject,))]


def _grade_lo(t: dict | None) -> int:
    try:
        return int(re.split(r"[/–-]", str((t or {}).get("grade") or ""))[0])
    except ValueError:
        return 99


def match(m, subject: str, curriculum: str) -> dict | None:
    """Bestes Thema (und bei Mathe Unterthema) zu einem Lehrstoff-Eintrag oder None.

    0.1.53: Themen über der eingestellten Klasse kommen nicht in Frage, für sie gäbe es keine Aufgaben.
    """
    from .subjects import topic_in_grade
    words = _words(clean(curriculum))
    if not words:
        return None
    best, score = None, 0
    grade = m.settings.get("child_grade")
    for t in _targets(m, subject):
        if not topic_in_grade(t.get("grade", ""), grade):
            continue
        s = _hits(words, t["keys"])
        s = s + 0.5 * _hits(words, t["name_keys"]) if s else 0
        if s > score or (s and s == score and _grade_lo(t) < _grade_lo(best)):
            best, score = t, s   # 0.1.50: bei Gleichstand das Thema der früheren Klassenstufe (Grundlagen zuerst)
    if not best:
        return None
    out = {"topic": best["id"], "topic_name": best["name"], "sub": None, "sub_name": None}
    sub_best, sub_score, tie = None, (0, 0.0), False
    for sb in best["subs"]:
        h = _hits(words, sb["keys"])
        sc = (h, h / max(1, len(set(sb["keys"]))))
        if h and sc > sub_score:
            sub_best, sub_score, tie = sb, sc, False
        elif h and sc == sub_score:
            tie = True  # mehrere Unterthemen passen gleich gut: dann das ganze Thema
    if sub_best and not tie:
        out.update(sub=sub_best["id"], sub_name=sub_best["name"])
    return out


def match_all(m, subject: str, curriculum: str) -> list[dict]:
    """Wie match(), aber eine allgemeine Wiederholung („Repaso“, „Revision“) gehört zu allen Grundlagenthemen."""
    mt = match(m, subject, curriculum)
    if mt:
        return [mt]
    rv = REVIEW.get(subject)
    if not rv or not set(re.findall(r"[a-z]+", _fold(clean(curriculum)))) & set(rv["words"]):
        return []
    names = {t["id"]: t["name"] for t in _targets(m, subject)}
    return [{"topic": t, "topic_name": names[t], "sub": None, "sub_name": None} for t in rv["topics"] if t in names]


def _target_id(subject: str, mt: dict) -> str:
    return mt["sub"] or mt["topic"] if subject == "mathe" else mt["topic"]


def _is_active(m, subject: str, mt: dict, cfg=None) -> bool:
    if subject == "mathe":
        cfg = cfg or m.latest_config()
        t = cfg["topics"].get(mt["topic"], {})
        if t.get("status") != "active":
            return False
        if mt["sub"]:
            return t.get("subtopics", {}).get(mt["sub"], {}).get("status") == "active"
        return True
    r = m.db.one("SELECT enabled, paused FROM subject_topics WHERE subject_id=? AND id=?", (subject, mt["topic"]))
    return bool(r and r["enabled"] and not r["paused"])


# ------------------------------------------------------------------ Optionen und Abruf

def options() -> dict:
    try:
        o = json.loads(OPTIONS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {k: str(o.get(f"edupage_{k}") or "").strip() for k in ("username", "password", "subdomain", "child")}


def configured() -> bool:
    o = options()
    return bool(o.get("username") and o.get("password") and o.get("subdomain"))


def edupage_fetch(opts: dict, days: list[date]) -> list[dict]:
    """Lehrstoff der Tage aus EduPage (echte Verbindung). Liefert {day, period, subject, curriculum}."""
    try:
        from edupage_api import Edupage
    except ImportError as exc:  # pragma: no cover - nur im Container installiert
        raise MathError("Das Paket edupage-api fehlt.") from exc
    e = Edupage(request_timeout=20)
    sub = opts["subdomain"].replace("https://", "").split(".edupage.org")[0].strip("/")
    try:
        second = e.login(opts["username"], opts["password"], sub)
    except Exception as exc:  # noqa: BLE001 - Meldung ohne Zugangsdaten weitergeben
        raise MathError(f"Anmeldung bei EduPage fehlgeschlagen ({type(exc).__name__}). "
                        "Benutzername, Passwort und Schul-Adresse prüfen.") from None
    if second is not None:
        raise MathError("Dieses EduPage-Konto verlangt eine Zwei-Faktor-Anmeldung. Das unterstützt Lernorbit nicht.")
    if "rodic" in str(e.get_user_id() or "").lower():  # Elternkonto: Kind auswählen
        kids = e.get_students() or []
        want = _fold(opts.get("child", ""))
        pick = [k for k in kids if want and want in _fold(getattr(k, "name", ""))] or (kids if len(kids) == 1 else [])
        if len(pick) != 1:
            raise MathError("Elternkonto: Bitte unter „edupage_child“ den Namen des Kindes eintragen.")
        e.switch_to_child(pick[0])
    out = []
    for d in days:
        try:
            tt = e.get_my_timetable(d)
        except Exception as exc:  # noqa: BLE001 - ein Tag ohne Plan (Ferien) ist kein Fehler
            log.info("EduPage %s: kein Stundenplan (%s)", d, type(exc).__name__)
            continue
        for les in (tt.lessons if tt else []):
            if getattr(les, "is_cancelled", False) or not les.subject:
                continue
            out.append({"day": d.isoformat(), "period": str(les.period or les.start_time or ""),
                        "subject": les.subject.name, "curriculum": (les.curriculum or "").strip()})
    return out


FETCHER = edupage_fetch  # Tests setzen hier eine Attrappe ein


def school_year_start(today: date) -> date:
    """Schuljahresbeginn: 1. August (in Thüringen beginnt das Schuljahr im August)."""
    return date(today.year if today.month >= 8 else today.year - 1, 8, 1)


def _school_days(start: date, end: date) -> list[date]:
    out, d = [], start
    while d <= end:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def status(m) -> dict:
    return m.db.get_meta("klassenbuch", {}) or {}


_lock = threading.Lock()
_thread: threading.Thread | None = None


def fetch(m, user: str = "Automatik") -> dict:
    """Lehrstoff abrufen, speichern, bei „automatisch“ freischalten. Gibt den Stand zurück.

    Der erste Abruf holt das ganze Schuljahr, danach nur die letzten Tage.
    """
    st = status(m)
    now = m.clock.iso()
    if not configured():
        raise MathError("EduPage ist nicht eingerichtet. In der App-Konfiguration edupage_username, "
                        "edupage_password und edupage_subdomain eintragen und die App neu starten.")
    today = m.clock.today()
    start = today - timedelta(days=DAYS) if st.get("last_ok") else school_year_start(today)
    days = _school_days(start, today)
    try:
        rows = FETCHER(options(), days)
    except MathError as exc:
        m.db.set_meta("klassenbuch", {**st, "last_try": now, "error": exc.message})
        raise
    except Exception as exc:  # noqa: BLE001
        msg = f"EduPage nicht erreichbar ({type(exc).__name__})."
        m.db.set_meta("klassenbuch", {**st, "last_try": now, "error": msg})
        raise MathError(msg) from None
    new = 0
    with m.db.tx():
        for r in rows:
            if not r.get("curriculum"):
                continue
            cur = m.db.x("INSERT INTO kb_lessons(day, period, subject, curriculum, fetched_at) VALUES(?,?,?,?,?) "
                         "ON CONFLICT(day, period, subject) DO UPDATE SET curriculum=excluded.curriculum "
                         "WHERE kb_lessons.curriculum!=excluded.curriculum",
                         (r["day"], r.get("period", ""), r["subject"], r["curriculum"], now))
            new += cur.rowcount
    info = {"last_ok": now, "last_try": now, "error": None, "lessons": len(rows), "days": len(days),
            "from": days[0].isoformat() if days else None,
            "with_curriculum": sum(1 for r in rows if r.get("curriculum")), "new": new,
            "first_ok": st.get("first_ok") or now}
    m.db.set_meta("klassenbuch", info)
    m.audit(user, "klassenbuch_abruf", {"tage": len(days), "stunden": len(rows), "neu": new})
    applied = auto_apply(m) if m.settings.get("klassenbuch_auto") else []
    if m.settings.get("klassenbuch_faecher_auto"):
        applied += auto_subjects(m)   # 0.1.47: Fächer aus dem Stundenplan selbst einschalten
    if math_auto_on(m):
        auto_math(m)   # 0.1.33: Mathe-Lehrstoff ohne Freigabe aus dem Klassenbuch
    else:
        # Von Hand abgerufen oder „täglich vorschlagen“ an: neuer Mathe-Stoff gibt auch unter der Woche einen Vorschlag
        maybe_propose(m, midweek=user != "Automatik" or bool(m.settings.get("klassenbuch_mathe_taeglich")))
    return {**overview(m), "applied": applied}


def _run(m, user: str) -> None:
    with _lock:
        try:
            fetch(m, user)
        except MathError as exc:
            log.warning("Klassenbuch: %s", exc.message)
        except Exception:  # noqa: BLE001 - Hintergrund darf nicht sterben
            log.exception("Klassenbuch: Fehler beim Abruf")


def start_fetch(m, user: str) -> dict:
    """Abruf im Hintergrund starten (der erste Abruf über das ganze Schuljahr dauert etwas)."""
    global _thread
    if not configured():
        raise MathError("EduPage ist nicht eingerichtet.")
    if not _lock.locked():
        _thread = threading.Thread(target=_run, args=(m, user), name="klassenbuch", daemon=True)
        _thread.start()
    return {**overview(m), "running": True}


def tick(m) -> bool:
    """Aus der Hintergrundaufgabe: einmal täglich ab FETCH_HOUR, nach Fehlern erneut nach RETRY_HOURS."""
    if not configured():
        return False
    now = m.clock.now()
    if now.hour < FETCH_HOUR or now.weekday() > 4:
        return False
    st = status(m)
    today = now.date().isoformat()
    if (st.get("last_ok") or "")[:10] == today:
        return False
    last_try = st.get("last_try")
    if last_try and last_try[:10] == today and st.get("error"):
        from datetime import datetime
        if (now - datetime.fromisoformat(last_try)).total_seconds() < RETRY_HOURS * 3600:
            return False
    if not _lock.acquire(blocking=False):
        return False
    try:
        fetch(m)
    except MathError as exc:
        log.warning("Klassenbuch: %s", exc.message)
        return False
    finally:
        _lock.release()
    return True


# ------------------------------------------------------------------ Übersicht je Thema

def topics(m) -> list[dict]:
    """Was war im Schuljahr dran? Je Fach und Thema: wie oft, zuerst, zuletzt, Beispiele, Status."""
    since = school_year_start(m.clock.today()).isoformat()
    dismissed = {(r["subject_id"], r["target"]) for r in m.db.q("SELECT * FROM kb_dismissed")}
    cfg = m.latest_config()
    names = {r["id"]: r["name"] for r in m.db.q("SELECT id, name FROM subjects")}
    groups: dict[tuple, dict] = {}
    cache: dict[tuple, list[dict]] = {}
    rows = [r for r in m.db.q("SELECT * FROM kb_lessons WHERE day>=? ORDER BY day", (since,)) if map_subject(r["subject"])]
    books = _book_words(rows)
    for r in rows:
        sid = lesson_subject(r["subject"], r["curriculum"])
        kind = _no_tasks(sid, r["curriculum"], books)
        key = (sid, r["curriculum"])
        if key not in cache:
            cache[key] = [] if kind else match_all(m, sid, r["curriculum"])
        mts = cache[key]
        if not mts and not kind:
            kind = _no_topic_kind(r["curriculum"])
        for mt in mts or [None]:
            if kind:
                gk = (sid, f"#{kind}:{books.get(sid, {}).get('title', '') if kind == 'lektuere' else ''}")
            else:
                gk = (sid, _target_id(sid, mt)) if mt else (sid, "?" + clean(r["curriculum"]))
            g = groups.get(gk)
            if not g:
                g = groups[gk] = {"subject_id": sid, "subject_name": names.get(sid, sid), "count": 0, "first": r["day"],
                                  "last": r["day"], "examples": [], "match": None, "status": kind or "unbekannt",
                                  "book": books.get(sid, {}).get("title", "").capitalize() if kind == "lektuere" else None}
                if mt:
                    g["match"] = {**mt, "target": gk[1],
                                  "label": f"{mt['topic_name']} → {mt['sub_name']}" if mt["sub"] else mt["topic_name"]}
                    g["status"] = ("frei" if _is_active(m, sid, mt, cfg)
                                   else "abgelehnt" if gk in dismissed else "neu")
            g["count"] += 1
            g["last"] = r["day"]
            if r["curriculum"] not in g["examples"]:
                g["examples"].append(r["curriculum"])
    order = {"neu": 0, "unbekannt": 1, "frei": 2, "abgelehnt": 3, "lektuere": 4, "orga": 5, "test": 6}
    out = sorted(groups.values(), key=lambda g: g["last"], reverse=True)
    for g in out:
        g["examples"] = g["examples"][-4:]
    return sorted(out, key=lambda g: order[g["status"]])


def _book_words(rows) -> dict:
    """Buchtitel einer Lektüre erkennen: Wörter, die zusammen mit „Kapitel“ vorkommen (z. B. „Krabat Kapitel 1-2“)."""
    out: dict[str, dict] = {}
    for sid in {map_subject(r["subject"]) for r in rows}:
        texts = [_fold(clean(r["curriculum"])) for r in rows if map_subject(r["subject"]) == sid]
        cand: dict[str, int] = {}
        for t in texts:
            if any(w in t for w in LEKTUERE_WORDS):
                for w in re.findall(r"[a-z]{4,}", t):
                    if w not in STOP and w not in LEKTUERE_WORDS:
                        cand[w] = cand.get(w, 0) + 1
        # ein Wort, das in mehreren Stunden vorkommt, ist der Titel
        words = {w for w in cand if sum(w in re.findall(r"[a-z]{4,}", t) for t in texts) >= 3}
        if words:
            title = max(words, key=lambda w: sum(w in t for t in texts))
            out[sid] = {"words": words, "title": title}
    return out


def _no_tasks(sid: str, curriculum: str, books: dict) -> str | None:
    """„lektuere“ (Buch lesen), „orga“ (Organisatorisches) oder None."""
    t = _fold(clean(curriculum))
    ws = set(re.findall(r"[a-z]{4,}", t))
    if any(w in t for w in LEKTUERE_WORDS) or ws & books.get(sid, {}).get("words", set()):
        return "lektuere"
    if any(w in t for w in ORGA_WORDS):
        return "orga"
    return None


def _no_topic_kind(curriculum: str) -> str | None:
    """Eintrag ohne passendes Thema: „test“ (LK, Kurzkontrolle …), „orga“ oder None (hier fehlt wirklich ein Thema)."""
    t = _fold(clean(curriculum))
    if TEST_RE.search(t):
        return "test"
    return "orga" if any(w in t for w in ORGA_SOFT) else None


# ------------------------------------------------------------------ Gewichtung (außer Mathe)

WEIGHT_MAX, WEIGHT_HALF_DAYS = 4.0, 21  # gerade dran: 4-mal so oft; der Vorsprung halbiert sich alle 3 Wochen


def class_weight(last: str | None, today: date) -> float:
    """Gewicht eines Themas nach dem letzten Klassenbuch-Eintrag. Nie im Klassenbuch: 1."""
    if not last:
        return 1.0
    age = max(0, (today - date.fromisoformat(last)).days)
    return 1.0 + (WEIGHT_MAX - 1.0) * 0.5 ** (age / WEIGHT_HALF_DAYS)


def _last_in_class(m, groups=None) -> dict[tuple, str]:
    out: dict[tuple, str] = {}
    for g in groups if groups is not None else topics(m):
        if g["subject_id"] != "mathe" and g["match"] and g["status"] not in ("lektuere", "orga", "test"):
            k = (g["subject_id"], g["match"]["target"])
            out[k] = max(out.get(k, ""), g["last"])
    return out


def weighting_on(m) -> bool:
    return bool(m.settings.get("klassenbuch_gewichtung", True))


def class_weights(m, subject: str, groups=None) -> dict[str, float]:
    """Thema -> Gewicht für ein Katalogfach. Leer, wenn ausgeschaltet oder nichts im Klassenbuch steht."""
    if subject == "mathe" or not weighting_on(m):
        return {}
    last = {t: d for (s, t), d in _last_in_class(m, groups).items() if s == subject}
    if not last:
        return {}
    today = m.clock.today()
    ids = [r["id"] for r in m.db.q("SELECT id FROM subject_topics WHERE subject_id=? AND enabled=1 AND paused=0", (subject,))]
    rates = _catalog_rates(m, subject, school_year_start(today))
    recent = school_year_start(today).isoformat()  # 0.1.34: ganzes Schuljahr
    out = {}
    for t in ids:
        w = class_weight(last.get(t), today)
        if last.get(t, "") >= recent:  # im Unterricht dran und noch nicht sicher: zusätzlich öfter
            w *= festigen_weight(*rates.get(t, (0, 0))) or 1.0
        out[t] = w
    return out


# Festigen: Unterrichtsstoff des ganzen Schuljahrs mit vielen Fehlern kommt öfter, bis er sitzt (0.1.34).
# Bewertet werden die letzten RATE_LAST Erstversuche je Thema, damit Besserung zählt und alter Stoff genug Daten hat.
# Stoff, der länger als FESTIGEN_DAYS zurückliegt, kommt nur dazu, wenn er eingeschaltet ist (nichts Abgeschaltetes
# wieder einschalten); höchstens FESTIGEN_MAX Mathe-Ziele, die unsichersten zuerst.
FESTIGEN_DAYS, RATE_LAST, FESTIGEN_MIN, FESTIGEN_MAX = 42, 15, 5, 6


def festigen_weight(n: int, ok: int) -> float | None:
    """Zusatzgewicht nach der Quote „beim ersten Versuch richtig“; None = sitzt (oder zu wenig Aufgaben)."""
    if n < FESTIGEN_MIN:
        return None
    rate = ok / n
    return 2.5 if rate < 0.5 else 2.0 if rate < 0.65 else 1.5 if rate < 0.8 else None


def _catalog_rates(m, subject: str, since: date) -> dict[str, tuple[int, int]]:
    """Quote je Thema aus den letzten RATE_LAST erledigten Aufgaben seit ``since``."""
    out: dict[str, list[int]] = {}
    for r in m.db.q("SELECT b.topic_id, t.first_correct, t.review FROM lw_tasks t JOIN lw_sessions s ON s.id=t.session_id "
                    "JOIN task_bank b ON b.id=t.bank_id WHERE s.subject_id=? AND s.day>=? AND t.done=1 "
                    "ORDER BY s.day DESC, t.id DESC",
                    (subject, since.isoformat())):
        ok = r["review"] == "ok" if r["review"] in ("ok", "wrong") else bool(r["first_correct"])
        x = out.setdefault(r["topic_id"], [0, 0])
        if x[0] >= RATE_LAST:
            continue
        x[0] += 1
        x[1] += int(ok)
    return {k: (v[0], v[1]) for k, v in out.items()}


def _math_rates(m, since: date) -> dict[str, tuple[int, int]]:
    """Quote je Unterthema und je Thema (beim ersten Versuch richtig, ohne Einstufung), letzte RATE_LAST Aufgaben."""
    out: dict[str, list[int]] = {}
    for r in m.db.q("SELECT t.topic_id, t.subtopic_id, t.first_correct FROM tasks t JOIN sessions s ON s.id=t.session_id "
                    "WHERE s.day>=? AND s.kind!='placement' AND t.retry_of IS NULL AND t.status='done' "
                    "ORDER BY s.day DESC, t.id DESC",
                    (since.isoformat(),)):
        for k in (r["subtopic_id"], r["topic_id"]):
            x = out.setdefault(k, [0, 0])
            if x[0] >= RATE_LAST:
                continue
            x[0] += 1
            x[1] += int(bool(r["first_correct"]))
    return {k: (v[0], v[1]) for k, v in out.items()}


def overview(m) -> dict:
    groups = topics(m)
    shares: dict[tuple, int] = {}
    for sid in {g["subject_id"] for g in groups if g["subject_id"] != "mathe"}:
        w = class_weights(m, sid, groups)
        total = sum(w.values())
        for t, x in w.items():
            shares[(sid, t)] = round(100 * x / total) if total else 0
    for g in groups:
        g["share"] = shares.get((g["subject_id"], g["match"]["target"])) if g["match"] and g["status"] == "frei" else None
    return {"configured": configured(), "auto": bool(m.settings.get("klassenbuch_auto")), "subjects_auto": bool(m.settings.get("klassenbuch_faecher_auto")), "status": status(m),
            "weighting": weighting_on(m), "math_daily": daily_on(m), "math_auto": math_auto_on(m), "math_proposal": math_proposal(m), "plan_proposal": plan_proposal(m),
            "running": _lock.locked(), "school_year_start": school_year_start(m.clock.today()).isoformat(),
            "topics": groups}


# ------------------------------------------------------------------ Freischalten

def _recent_math(m) -> list[str]:
    """Mathe-Ziele der letzten Tage (für „Lehrstoff der Woche“)."""
    since = (m.clock.today() - timedelta(days=MATH_FOCUS_DAYS)).isoformat()
    dismissed = {r["target"] for r in m.db.q("SELECT target FROM kb_dismissed WHERE subject_id='mathe'")}
    ids = []
    for r in m.db.q("SELECT subject, curriculum FROM kb_lessons WHERE day>=? ORDER BY day", (since,)):
        if map_subject(r["subject"]) != "mathe":
            continue
        mt = match(m, "mathe", r["curriculum"])
        if mt and _target_id("mathe", mt) not in dismissed:
            ids.append(_target_id("mathe", mt))
    return list(dict.fromkeys(ids))


def _activate_math(m, targets: list[str], user: str) -> None:
    """Mathe-Unterthemen (oder ganze Themen) einschalten, ohne Gewichte zu ändern."""
    if not targets:
        return
    cfg = m.latest_config()
    subs = {r["id"]: r["topic_id"] for r in m.db.q("SELECT id, topic_id FROM subtopics WHERE archived=0")}
    changed = []
    for tg in targets:
        tid = subs.get(tg, tg)
        t = cfg["topics"].setdefault(tid, {"status": "inactive", "weight": 1, "count": None,
                                           "difficulty": "auto", "subtopics": {}})
        sc = t.setdefault("subtopics", {})
        wanted = [tg] if tg in subs else (
            [s for s, v in sc.items() if v.get("status") == "active"] or [s for s, x in subs.items() if x == tid])
        if t.get("status") != "active":
            t["status"] = "active"
            changed.append(tid)
        if not t.get("weight"):
            t["weight"] = 1
        for sid in wanted:
            cur = sc.setdefault(sid, {"status": "inactive", "difficulty": "auto", "weight": 1})
            if cur.get("status") != "active":
                cur["status"] = "active"
                changed.append(sid)
    if changed:
        m.save_config(cfg, "immediate", user, "Klassenbuch: im Unterricht dran")


def _math_focus(m, user: str) -> None:
    recent = _recent_math(m)
    if recent and m.db.get_meta("klassenbuch_focus") != recent:
        m.apply_lehrstoff(", ".join(recent), user)
        m.db.set_meta("klassenbuch_focus", recent)


def _enable_topic(m, subject: str, topic: str, user: str) -> None:
    from . import katalog
    katalog.set_topic(m, subject, topic, True, user)
    m.db.x("UPDATE subject_topics SET paused=0 WHERE subject_id=? AND id=?", (subject, topic))


def apply(m, subject: str, target: str, user: str) -> dict:
    """Ein Thema aus dem Klassenbuch freischalten."""
    m.db.x("DELETE FROM kb_dismissed WHERE subject_id=? AND target=?", (subject, target))
    who = f"{user} (Klassenbuch)"
    if subject == "mathe":
        _activate_math(m, [target], who)
        _math_focus(m, who)
    else:
        _enable_topic(m, subject, target, who)
    return overview(m)


def apply_all(m, user: str) -> dict:
    """Alle neuen Vorschläge auf einmal freischalten."""
    applied = auto_apply(m, f"{user} (Klassenbuch)", notify=False, include_math=True)
    return {**overview(m), "applied": applied}


def dismiss(m, subject: str, target: str, user: str) -> dict:
    m.db.x("INSERT OR IGNORE INTO kb_dismissed(subject_id, target, created_at) VALUES(?,?,?)",
           (subject, target, m.clock.iso()))
    m.audit(user, "klassenbuch_passt_nicht", {"subject": subject, "target": target})
    return overview(m)


def auto_apply(m, user: str = "Klassenbuch", notify: bool = True, include_math: bool = False) -> list[str]:
    """Alle neuen Vorschläge freischalten und Home Assistant Bescheid geben."""
    done: list[str] = []
    math_targets = []
    for g in topics(m):
        if g["status"] != "neu":
            continue
        if g["subject_id"] == "mathe":
            if not include_math:
                continue  # Mathe nur über den Wochenvorschlag, den die Eltern genehmigen
            math_targets.append(g["match"]["target"])
        else:
            _enable_topic(m, g["subject_id"], g["match"]["target"], user)
        done.append(f"{g['subject_name']}: {g['match']['label']}")
    if math_targets:
        _activate_math(m, math_targets, user)
        _math_focus(m, user)
    if done and notify:
        m._event("klassenbuch", {"freigeschaltet": done})
    return done


# ------------------------------------------------------------------ Wochenvorschlag

FOCUS_DAYS, REPEAT_DAYS = 7, 28  # Schwerpunkt: letzte Woche; Wiederholung: 8 bis 28 Tage her
PLAN_DAYS, PLAN_COUNT = 28, 5    # Stundenplan aus den letzten 4 Wochen; Vorschlag 5 Aufgaben
WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"]
LEVEL_CODE = {"auto": "auto", "leicht": "1", "mittel": "2", "schwer": "3"}
LEVEL_WORD = {v: k for k, v in LEVEL_CODE.items()}


def proposal_week(today: date) -> date:
    """Für welche Woche gilt ein Vorschlag? Ab Freitag die nächste, sonst die laufende."""
    monday = today - timedelta(days=today.weekday())
    return monday + timedelta(days=7) if today.weekday() >= 4 else monday


def _math_targets(m, since: date, until: date) -> dict[str, str]:
    """Mathe-Ziele mit letztem Tag im Zeitraum (ohne „Passt nicht“)."""
    dismissed = {r["target"] for r in m.db.q("SELECT target FROM kb_dismissed WHERE subject_id='mathe'")}
    out: dict[str, str] = {}
    cache: dict[str, dict | None] = {}
    for r in m.db.q("SELECT day, subject, curriculum FROM kb_lessons WHERE day>=? AND day<=? ORDER BY day",
                    (since.isoformat(), until.isoformat())):
        if map_subject(r["subject"]) != "mathe" or not r["curriculum"]:
            continue
        if r["curriculum"] not in cache:
            cache[r["curriculum"]] = match(m, "mathe", r["curriculum"])
        mt = cache[r["curriculum"]]
        if mt:
            tg = _target_id("mathe", mt)
            if tg not in dismissed:
                out[tg] = r["day"]
    return out


def _math_item(m, cfg, target: str, kind: str, last: str) -> dict | None:
    sub = m.db.one("SELECT id, topic_id, name FROM subtopics WHERE id=? AND archived=0", (target,))
    if sub:
        tid = sub["topic_id"]
        sc = cfg["topics"].get(tid, {}).get("subtopics", {}).get(target, {})
        active = cfg["topics"].get(tid, {}).get("status") == "active" and sc.get("status") == "active"
        level = sc.get("difficulty", "auto")
        label = f"{m._topic_name(tid)} → {sub['name']}"
    else:
        t = m.db.one("SELECT id, name FROM topics WHERE id=? AND archived=0", (target,))
        if not t:
            return None
        tc = cfg["topics"].get(target, {})
        active, level, label = tc.get("status") == "active", tc.get("difficulty", "auto"), t["name"]
    return {"target": target, "kind": kind, "label": label, "last": last, "active": active,
            "current_level": LEVEL_WORD.get(str(level or "auto"), "auto"), "level": None if active else "leicht", "on": True}


def build_math_proposal(m) -> dict:
    today = m.clock.today()
    cfg = m.latest_config()
    focus = _math_targets(m, today - timedelta(days=FOCUS_DAYS - 1), today)
    older = _math_targets(m, today - timedelta(days=REPEAT_DAYS), today - timedelta(days=FOCUS_DAYS))
    items = []
    for tg, last in sorted(focus.items(), key=lambda x: x[1], reverse=True):
        it = _math_item(m, cfg, tg, "schwerpunkt", last)
        if it:
            items.append(it)
    year = school_year_start(today)
    rates = _math_rates(m, year)
    taught = _math_targets(m, year, today)  # 0.1.34: Festigen aus dem ganzen Schuljahr
    recent = (today - timedelta(days=FESTIGEN_DAYS)).isoformat()
    for it in items:
        n, ok = rates.get(it["target"], (0, 0))
        it["rate"] = round(100 * ok / n) if n else None
    strong = []
    for tg, last in sorted(taught.items(), key=lambda x: x[1], reverse=True):
        if tg in focus:
            continue
        n, ok = rates.get(tg, (0, 0))
        w = festigen_weight(n, ok)
        kind = "festigen" if w else "wiederholung" if tg in older else None
        if kind:
            it = _math_item(m, cfg, tg, kind, last)
            if not it or (kind == "festigen" and last < recent and not it["active"]):
                continue  # älterer Stoff, der abgeschaltet ist, bleibt aus
            it["rate"] = round(100 * ok / n) if n else None
            it["weight"] = w
            (strong if kind == "festigen" else items).append(it)
    strong.sort(key=lambda i: (i["rate"], i["last"]))  # unsicherstes zuerst, bei Gleichstand das ältere
    items += strong[:FESTIGEN_MAX]
    order = {"schwerpunkt": 0, "festigen": 1, "wiederholung": 2}
    items.sort(key=lambda i: order[i["kind"]])
    return {"week": proposal_week(today).isoformat(), "created": m.clock.iso(), "items": items, "status": "offen"}


def math_proposal(m) -> dict | None:
    return m.db.get_meta("kb_math_proposal")


def math_auto_on(m) -> bool:
    """0.1.33 (Fabi, 03.12.2026): Mathe-Lehrstoff automatisch aus dem Klassenbuch, ohne Freigabe."""
    return bool(m.settings.get("klassenbuch_mathe_auto", True)) and configured()


def auto_math(m, notify: bool = True) -> dict | None:
    """Mathe-Stoff der letzten 7 Tage im Klassenbuch automatisch als Lehrstoff der Woche setzen.

    Es gilt derselbe Vorschlag wie beim Wochenvorschlag (Schwerpunkt, Festigen, Wiederholung, neue Unterthemen auf
    „leicht“), nur ohne Tippen. Ohne Mathe-Stoff in den letzten 7 Tagen (Ferien) bleibt der bisherige Lehrstoff.
    Geändert wird nur, wenn sich der Schwerpunkt geändert hat oder jemand den Lehrstoff anders gesetzt hat.
    Home Assistant bekommt dann das Ereignis ``mathewelt_klassenbuch_mathe``.
    """
    if not math_auto_on(m):
        return None
    prop = build_math_proposal(m)
    focus = sorted(_focus_targets(prop))
    if not focus:
        return None
    same = (focus == sorted(m.db.get_meta("klassenbuch_focus") or [])
            and m.lehrstoff().get("text") == m.db.get_meta("kb_auto_text"))
    if same:
        return None
    prop["auto"] = True
    m.db.set_meta("kb_math_proposal", prop)
    accept_math(m, None, "Klassenbuch")
    m.db.set_meta("kb_auto_text", m.lehrstoff().get("text"))
    if notify:
        m._event("klassenbuch_mathe", {
            "schwerpunkt": [i["label"] for i in prop["items"] if i["kind"] == "schwerpunkt"],
            "festigen": [i["label"] for i in prop["items"] if i["kind"] == "festigen"],
            "wiederholung": [i["label"] for i in prop["items"] if i["kind"] == "wiederholung"]})
    return math_proposal(m)


def daily_on(m) -> bool:
    return bool(m.settings.get("klassenbuch_mathe_taeglich"))


def _focus_targets(prop: dict | None) -> set[str]:
    return {i["target"] for i in (prop or {}).get("items", []) if i["kind"] == "schwerpunkt"}


def maybe_propose_midweek(m, notify: bool = True) -> dict | None:
    """Montag bis Donnerstag: kam neuer Mathe-Stoff dazu, den laufenden Wochenplan zum Anpassen vorschlagen.

    Neu heißt: im Unterricht der letzten 7 Tage, aber weder im aktuellen Schwerpunkt noch im letzten Vorschlag
    dieser Woche (egal ob übernommen, abgelehnt oder offen). So kommt derselbe Stoff nicht immer wieder.
    """
    today = m.clock.today()
    if today.weekday() > 3:
        return None
    week = proposal_week(today).isoformat()
    cur = math_proposal(m)
    known = set(m.db.get_meta("klassenbuch_focus") or [])
    if cur and cur.get("week") == week:
        known |= _focus_targets(cur)
    prop = build_math_proposal(m)
    new = sorted(_focus_targets(prop) - known)
    if not new:
        return None
    for it in prop["items"]:
        it["neu"] = it["target"] in new
    prop["midweek"] = True
    m.db.set_meta("kb_math_proposal", prop)
    if notify:
        m._event("klassenbuch_vorschlag", {"woche": week, "unter_der_woche": True,
                                         "neu": [i["label"] for i in prop["items"] if i.get("neu")],
                                         "schwerpunkt": [i["label"] for i in prop["items"] if i["kind"] == "schwerpunkt"],
                                         "wiederholung": [i["label"] for i in prop["items"] if i["kind"] == "wiederholung"]})
    return prop


def maybe_propose(m, notify: bool = True, midweek: bool = False) -> dict | None:
    """Nach dem Abruf ab Freitag: Mathe-Vorschlag für die nächste Woche anlegen (einmal je Woche).

    Mit ``midweek`` (von Hand abgerufen oder „täglich vorschlagen“ an) auch Montag bis Donnerstag, sobald neuer
    Mathe-Stoff im Klassenbuch steht; der Vorschlag gilt dann für die laufende Woche.
    """
    today = m.clock.today()
    if today.weekday() < 4:
        return maybe_propose_midweek(m, notify) if midweek else None
    cur = math_proposal(m)
    week = proposal_week(today).isoformat()
    if cur and cur.get("week") == week:
        return None
    prop = build_math_proposal(m)
    if not prop["items"]:
        return None
    m.db.set_meta("kb_math_proposal", prop)
    if notify:
        m._event("klassenbuch_vorschlag", {"woche": week, "schwerpunkt": [i["label"] for i in prop["items"]
                                                                        if i["kind"] == "schwerpunkt"],
                                           "wiederholung": [i["label"] for i in prop["items"] if i["kind"] == "wiederholung"]})
    return prop


def new_math_proposal(m) -> dict:
    """Vorschlag jetzt neu erstellen (Knopf im Elternbereich)."""
    prop = build_math_proposal(m)
    if not prop["items"]:
        from .service import MathError
        raise MathError("Im Klassenbuch der letzten vier Wochen steht kein Mathe-Stoff, den Lernorbit zuordnen kann.", 409)
    m.db.set_meta("kb_math_proposal", prop)
    return overview(m)


def _set_level(cfg, m, target: str, level: str) -> None:
    level = LEVEL_CODE[level]
    sub = m.db.one("SELECT topic_id FROM subtopics WHERE id=?", (target,))
    if sub:
        cfg["topics"][sub["topic_id"]]["subtopics"][target]["difficulty"] = level
    elif target in cfg["topics"]:
        for sc in cfg["topics"][target].get("subtopics", {}).values():
            if sc.get("status") == "active":
                sc["difficulty"] = level


def accept_math(m, choices: list | None, user: str) -> dict:
    """Mathe-Vorschlag übernehmen. choices: [{"target", "on", "level"}] (fehlt: wie vorgeschlagen)."""
    from .service import MathError
    prop = math_proposal(m)
    if not prop or prop.get("status") != "offen":
        raise MathError("Es gibt keinen offenen Mathe-Vorschlag.", 409)
    want = {c.get("target"): c for c in (choices or []) if isinstance(c, dict)}
    levels = set(LEVEL_CODE)
    focus, repeat = [], []
    strong: dict[str, float] = {}
    for it in prop["items"]:
        c = want.get(it["target"], {})
        on = c.get("on", it["on"]) if want else it["on"]
        if not on:
            continue
        lv = c.get("level", it["level"]) if want else it["level"]
        lv = lv if lv in levels else None
        (focus if it["kind"] == "schwerpunkt" else repeat).append((it["target"], lv))
        if it["kind"] == "festigen":
            strong[it["target"]] = it["weight"]
    if not focus and not repeat:
        raise MathError("Kein Thema ausgewählt.")
    who = f"{user} (Wochenvorschlag)"
    _activate_math(m, [t for t, _ in focus + repeat], who)
    with_level = [(t, lv) for t, lv in focus + repeat if lv]
    if with_level:
        cfg = m.latest_config()
        for t, lv in with_level:
            _set_level(cfg, m, t, lv)
        m.save_config(cfg, "immediate", who, "Wochenvorschlag: Stufen")
    if focus:
        m.apply_lehrstoff(", ".join(t for t, _ in focus), who)
        m.db.set_meta("klassenbuch_focus", [t for t, _ in focus])
    _apply_festigen(m, strong, {t for t, _ in focus}, who)
    m.db.set_meta("kb_math_proposal", {**prop, "status": "uebernommen", "decided_at": m.clock.iso(), "by": user,
                                       "taken": [t for t, _ in focus + repeat]})
    m.audit(user, "klassenbuch_vorschlag", {"week": prop["week"], "focus": [t for t, _ in focus],
                                            "repeat": [t for t, _ in repeat]})
    return overview(m)


def _weight_ref(cfg, m, target: str) -> dict | None:
    sub = m.db.one("SELECT topic_id FROM subtopics WHERE id=?", (target,))
    if sub:
        return cfg["topics"].get(sub["topic_id"], {}).get("subtopics", {}).get(target)
    return cfg["topics"].get(target)


def _apply_festigen(m, strong: dict[str, float], focus: set, user: str) -> None:
    """Festigen-Gewichte setzen; was letzte Woche gefestigt wurde und jetzt sitzt, bekommt sein altes Gewicht zurück."""
    before: dict[str, float] = m.db.get_meta("kb_festigen") or {}
    cfg = m.latest_config()
    keep: dict[str, float] = {}
    changed = False
    for tg, old in before.items():
        if tg not in strong and tg not in focus:
            ref = _weight_ref(cfg, m, tg)
            if ref is not None:
                ref["weight"] = old
                changed = True
    for tg, w in strong.items():
        ref = _weight_ref(cfg, m, tg)
        if ref is None:
            continue
        keep[tg] = before.get(tg, ref.get("weight", 1) or 1)
        ref["weight"] = w
        changed = True
    if changed:
        m.save_config(cfg, "immediate", user, "Wochenvorschlag: festigen")
    m.db.set_meta("kb_festigen", keep)


def reject_math(m, user: str) -> dict:
    prop = math_proposal(m)
    if prop and prop.get("status") == "offen":
        m.db.set_meta("kb_math_proposal", {**prop, "status": "abgelehnt", "decided_at": m.clock.iso(), "by": user})
    return overview(m)


def plan_proposal(m) -> list[dict]:
    """Lernplan-Vorschlag für die anderen Fächer: üben am Schultag nach der Stunde (Freitag -> Montag)."""
    from . import lernwelt
    today = m.clock.today()
    since = (today - timedelta(days=PLAN_DAYS)).isoformat()
    days: dict[str, set[int]] = {}
    for r in m.db.q("SELECT DISTINCT day, subject FROM kb_lessons WHERE day>=?", (since,)):
        sid = map_subject(r["subject"])
        wd = date.fromisoformat(r["day"]).weekday()
        if sid and sid != "mathe" and wd < 5:
            days.setdefault(sid, set()).add(wd)
    week = proposal_week(today)
    out = []
    for row in m.db.q("SELECT id, name, enabled FROM subjects WHERE archived=0 AND id!='mathe' ORDER BY sort, id"):
        sid = row["id"]
        if sid not in days or not (row["enabled"] or fits_grade(m, sid, set(days))):
            continue
        practice = {(wd + 1) % 5 if wd < 4 else 0 for wd in days[sid]}
        current = lernwelt.plan_for(m, sid, week)
        counts = [d["count"] for d in current if d["count"]]
        n = max(counts) if counts else PLAN_COUNT
        proposed = [{"count": n if i in practice else 0, "required": False} for i in range(5)]  # nur Mathe ist Pflicht
        out.append({"subject_id": sid, "name": row["name"], "enabled": bool(row["enabled"]),
                    "available": lernwelt.has_tasks(m, sid),
                    "lesson_days": [WEEKDAYS[i] for i in sorted(days[sid])],
                    "practice_days": [WEEKDAYS[i] for i in sorted(practice)],
                    "current": current, "proposed": proposed, "changed": proposed != current})
    return out


def auto_subjects(m, user: str = "Klassenbuch", notify: bool = True) -> list[str]:
    """0.1.47 (Fabi): Fächer aus dem Stundenplan selbst einschalten.

    Ein Fach, das in den letzten vier Wochen im Stundenplan stand und zur Klasse passt, wird eingeschaltet: die Themen,
    die laut Klassenbuch schon dran waren, werden freigegeben, das Fach geht an und bekommt den Lernplan aus dem
    Stundenplan (üben am Tag nach der Stunde). Jedes Fach nur einmal: Schalten die Eltern es danach aus, bleibt es aus.
    Solange kein Thema zum Unterrichtsstoff passt, wartet das Fach auf den nächsten Abruf.
    """
    from . import lernwelt
    done_before = set(m.db.get_meta("kb_faecher_auto") or [])
    in_plan = timetable_subjects(m)
    rows = {r["id"]: r for r in m.db.q("SELECT id, name, enabled FROM subjects WHERE archived=0 AND id!='mathe'")}
    handled = set(done_before)
    for sid, r in rows.items():
        if r["enabled"]:
            handled.add(sid)   # schon an: später ausgeschaltet bleibt es aus
    for a in m.db.q("SELECT details FROM audit WHERE action='fach'"):
        d = json.loads(a["details"] or "{}")
        if d.get("enabled") is False:
            handled.add(d.get("subject"))   # von Hand ausgeschaltet: bleibt aus
    todo = [sid for sid in sorted(in_plan - {"mathe"}) if sid in rows and sid not in handled
            and fits_grade(m, sid, in_plan)]
    out: list[str] = []
    if todo:
        new_topics = [g for g in topics(m) if g["status"] == "neu" and g["subject_id"] in todo]
        for g in new_topics:
            _enable_topic(m, g["subject_id"], g["match"]["target"], user)
        props = {p["subject_id"]: p for p in plan_proposal(m)}
        mode = "naechste_woche" if m.clock.today().weekday() >= 4 else "morgen"
        for sid in todo:
            if not lernwelt.has_tasks(m, sid):
                continue   # noch kein passendes Thema: beim nächsten Abruf wieder prüfen
            lernwelt.update_subject(m, sid, {"enabled": True}, user)
            if sid in props:
                lernwelt.set_plan(m, {sid: props[sid]["proposed"]}, mode, user)
            handled.add(sid)
            out.append(f"Fach {rows[sid]['name']} eingeschaltet")
    if handled != done_before:
        m.db.set_meta("kb_faecher_auto", sorted(handled))
    if out and notify:
        m._event("klassenbuch", {"freigeschaltet": out})
    return out


def accept_plan(m, subjects: list | None, user: str) -> dict:
    """Lernplan-Vorschlag ab nächster Woche übernehmen (nur eingeschaltete Fächer)."""
    from . import lernwelt
    from .service import MathError
    props = {p["subject_id"]: p for p in plan_proposal(m) if p["enabled"] and p["changed"]}
    pick = [s for s in (subjects or list(props)) if s in props]
    if not pick:
        raise MathError("Kein geänderter Plan für ein eingeschaltetes Fach.", 409)
    mode = "naechste_woche" if m.clock.today().weekday() >= 4 else "morgen"
    lernwelt.set_plan(m, {s: props[s]["proposed"] for s in pick}, mode, f"{user} (Wochenvorschlag)")
    return overview(m)
