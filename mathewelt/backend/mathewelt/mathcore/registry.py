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
    input: str = "number"  # number | remainder | compare
    sample: dict = field(default_factory=dict)  # eine korrekte Beispielantwort
    expr: str | None = None  # unabhängige Rechnung für Tests (Fraction-Ausdruck)
    unit: str = ""  # Einheit, die neben dem Eingabefeld steht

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

TOPICS = {
    "multiplikation": ("Multiplikation", "Malnehmen vom Einmaleins bis zu Sachaufgaben"),
    "division": ("Division", "Teilen mit und ohne Rest bis zu Sachaufgaben"),
    "brueche": ("Bruchrechnung", "Brüche verstehen, umformen und damit rechnen"),
}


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
