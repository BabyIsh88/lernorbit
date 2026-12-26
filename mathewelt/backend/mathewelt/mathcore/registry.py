"""Register aller Aufgabengeneratoren.

Ein Generator ist eine Funktion ``(rng, level) -> Task``. Er wird mit
``@generator(...)`` registriert. Neue Aufgabentypen entstehen, indem man
ein neues Modul mit Generatoren anlegt und es in ``mathcore/__init__.py``
importiert. Ein Generator gilt erst als "unterstützt", wenn sein
Selbsttest beim Start fehlerfrei durchläuft (siehe ``selftest``).
"""

from __future__ import annotations

import random
from dataclasses import asdict, dataclass, field
from typing import Callable

from .checker import check
from .numbers import F

LEVELS = (1, 2, 3)
LEVEL_NAMES = {1: "leicht", 2: "mittel", 3: "schwer"}


@dataclass
class Task:
    prompt: str
    answer: dict
    solution: str  # Markup der Lösung zur Anzeige
    hints: list[str]
    steps: list[str]
    signature: str
    input: str = "number"  # number | remainder | compare | expr | set | numberline | points | angle
    sample: dict = field(default_factory=dict)  # eine korrekte Beispielantwort
    expr: str | None = None  # unabhängige Rechnung für Tests (Fraction-Ausdruck)
    unit: str = ""  # Einheit, die neben dem Eingabefeld steht
    written: dict | None = None  # Stellenraster für schriftliches Rechnen (siehe written.py)
    # Bild als Hilfe (erscheint mit dem ersten Hinweis), z. B.
    #   {"kind": "bars", "bars": [{"n": 3, "d": 4}]}          Bruchstreifen
    #   {"kind": "pie", "n": 5, "d": 8}                        Kreis (Pizza)
    #   {"kind": "dots", "rows": 3, "cols": 4}                 Punktefeld fürs Einmaleins
    #   {"kind": "numberline", "min": -10, "max": 10, "points": [{"x": -3, "label": "a"}]}
    #   {"kind": "coord", "min": -6, "max": 6, "points": [{"x": 2, "y": -3, "label": "P"}]}
    visual: dict | None = None
    # Erster Schritt im Lösungsweg, der das Ergebnis verrät. Vor dem letzten Versuch zeigt die
    # App den Rechenweg nur bis davor. None = nur der letzte Schritt wird zurückgehalten.
    reveal: int | None = None
    # 0.1.37: Zeichnung IN der Aufgabe zum Ziehen und Setzen (nicht erst als Hinweis), siehe gen_board.py:
    #   {"kind": "numberline", "min": "0", "max": "2", "step": "1/4", "labels": "1"}
    #   {"kind": "coord", "min": -6, "max": 6, "points": [...], "lines": [["A", "B"]], "place": ["A'"]}
    #   {"kind": "angle", "deg": 65, "rot": 20, "tool": "fixed"}  Winkel messen mit Geodreieck
    #   {"kind": "angle_draw", "rot": 20, "tool": "vertex"}       Winkel zeichnen
    #   {"kind": "scale", "left": {"x": 3, "n": 4}, "right": {"x": 0, "n": 10}}  Gleichungswaage (gen_waage.py)
    board: dict | None = None
    # 0.1.54: Rechenweg Zeile für Zeile (rechenweg.py): {"kind": "term" | "equation", "start": "3x + 4 = 10"}
    lines: dict | None = None

    def as_dict(self) -> dict:
        return asdict(self)


@dataclass
class GeneratorInfo:
    id: str
    topic: str
    subtopic: str
    title: str
    description: str
    func: Callable[[random.Random, int], Task]
    supported: bool = False
    selftest_error: str = ""


REGISTRY: dict[str, GeneratorInfo] = {}

# Themen: id -> (Name, Beschreibung, von Klasse, bis Klasse). Wählen die Eltern im
# Elternbereich eine Klasse, werden genau die Themen aktiv, deren Bereich sie enthält.
TOPICS = {
    "teilbarkeit": ("Teilbarkeit", "Teiler, ggT und kgV", 5, 6),
    "flaechen": ("Flächen und Volumen", "Rechteck, Dreieck, Parallelogramm und Quader", 5, 6),
    "multiplikation": ("Multiplikation", "Malnehmen vom Einmaleins bis zu Sachaufgaben", 5, 7),
    "division": ("Division", "Teilen mit und ohne Rest bis zu Sachaufgaben", 5, 7),
    "brueche": ("Bruchrechnung", "Brüche verstehen, umformen und damit rechnen", 6, 7),
    "rationale": ("Rationale Zahlen", "Rechnen mit negativen Zahlen und Vorzeichenregeln", 7, 7),
    "zuordnungen": ("Zuordnungen", "Proportional und antiproportional, Dreisatz, Wertetabellen", 7, 7),
    "prozent": ("Prozentrechnung", "Prozentwert, Grundwert, Prozentsatz und Zinsen", 7, 8),
    "terme": ("Terme", "Zusammenfassen, ausmultiplizieren, ausklammern, binomische Formeln", 7, 8),
    "gleichungen": ("Lineare Gleichungen", "Gleichungen lösen, auch mit Klammern und Brüchen", 7, 9),
    "lin_funktionen": ("Lineare Funktionen", "Steigung, Achsenabschnitt, Funktionswerte und Nullstellen", 8, 9),
    "kreis": ("Kreis und Zylinder", "Umfang, Fläche, Oberfläche und Volumen mit π", 8, 9),
    "potenzen": ("Potenzen und Wurzeln", "Potenzgesetze, Zehnerpotenzen und Quadratwurzeln", 9, 10),
    "pythagoras": ("Satz des Pythagoras", "Seiten im rechtwinkligen Dreieck berechnen", 9, 9),
    "quadratisch": ("Quadratische Gleichungen", "Reinquadratisch, Satz vom Nullprodukt, p-q-Formel", 9, 10),
    "quad_funktionen": ("Quadratische Funktionen", "Scheitelpunkt, Funktionswerte, Nullstellen von Parabeln", 9, 10),
    "trigonometrie": ("Trigonometrie", "Sinus, Kosinus und Tangens im rechtwinkligen Dreieck", 10, 10),
    "wachstum": ("Exponentielles Wachstum", "Zinseszins, Wachstum und Abnahme in Prozent", 10, 10),
    "exp_log": ("Exponentialfunktion und Logarithmus", "Logarithmen, Exponentialgleichungen, ln", 11, 11),
    "ableitungen": ("Differentialrechnung", "Ableitungen, Tangenten, Extrem- und Wendestellen", 11, 12),
    "vektoren": ("Vektoren", "Verbindungsvektor, Länge, Skalarprodukt, Mittelpunkt", 11, 12),
    "stochastik": ("Wahrscheinlichkeitsrechnung", "Laplace, Baumdiagramm, Binomialverteilung", 11, 12),
    "integrale": ("Integralrechnung", "Stammfunktionen, bestimmte Integrale, Flächen", 12, 12),
}

# Aufgabentypen, die erst ab einer höheren Klasse als ihr Thema drankommen
GENERATOR_MIN_GRADE = {"term.binomisch": 8}

# Beim allerersten Start aktiv (ohne gewählte Klasse)
DEFAULT_ACTIVE = ("multiplikation", "division", "brueche")


def generator(gid: str, topic: str, subtopic: str, title: str, description: str = ""):
    def deco(func):
        if gid in REGISTRY:
            raise ValueError(f"Generator {gid} doppelt registriert")
        REGISTRY[gid] = GeneratorInfo(gid, topic, subtopic, title, description, func)
        return func

    return deco


def generate(gid: str, rng: random.Random, level: int) -> Task:
    info = REGISTRY[gid]
    level = max(1, min(3, int(level)))
    task = info.func(rng, level)
    return task


def selftest(gid: str, samples: int = 40, seed: int = 4711) -> str:
    """Prüft, dass jede erzeugte Aufgabe in sich stimmig ist.

    Gibt einen leeren String zurück, wenn alles passt, sonst die
    Fehlerbeschreibung. Geprüft wird: Beispielantwort wird als richtig
    erkannt, unabhängige Rechnung (``expr``) ergibt denselben Wert,
    Hinweise und Lösungsweg sind vorhanden.
    """
    rng = random.Random(seed)
    try:
        for level in LEVELS:
            for _ in range(samples):
                t = generate(gid, rng, level)
                if not t.hints or not t.steps:
                    return f"Stufe {level}: Hinweise oder Lösungsweg fehlen"
                res = check(t.answer, t.sample)
                if not res.correct:
                    return f"Stufe {level}: Beispielantwort {t.sample} wird nicht akzeptiert ({res.code})"
                if t.expr is not None and t.answer["type"] == "number":
                    val = eval(t.expr, {"__builtins__": {}}, {"F": F})  # noqa: S307 - nur eigener Code
                    if F(val) != F(t.answer["value"]):
                        return f"Stufe {level}: Rechnung {t.expr} = {val}, Lösung {t.answer['value']}"
    except Exception as exc:  # pragma: no cover - Fehlerbericht
        return f"Ausnahme: {exc!r}"
    return ""


def run_selftests(samples: int = 40) -> None:
    for gid, info in REGISTRY.items():
        info.selftest_error = selftest(gid, samples)
        info.supported = not info.selftest_error


def by_topic() -> dict[str, list[GeneratorInfo]]:
    out: dict[str, list[GeneratorInfo]] = {}
    for info in REGISTRY.values():
        out.setdefault(info.topic, []).append(info)
    return out


SCHOOL_GRADES = tuple(range(5, 13))  # wählbare Klassen 5 bis 12


def generator_fits_grade(gid: str, grade: int) -> bool:
    return GENERATOR_MIN_GRADE.get(gid, 0) <= grade


def topics_for_grade(grade: int) -> list[str]:
    return [tid for tid, (_, _, lo, hi) in TOPICS.items() if lo <= grade <= hi]
