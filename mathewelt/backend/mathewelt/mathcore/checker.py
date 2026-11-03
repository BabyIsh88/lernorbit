"""Deterministische Antwortprüfung.

Eine Aufgabe trägt eine ``answer``-Spezifikation, die vor dem Anzeigen
feststeht. Die Prüfung vergleicht ausschließlich exakte Werte; keine KI.

Spezifikationen:
    {"type": "number", "value": "3/4", "form": "any"}
        form: any | reduced | mixed | improper | decimal | integer | den:<n>
    {"type": "remainder", "q": 7, "r": 3}
    {"type": "compare", "value": "<"}          # "<", ">" oder "="

Ergebnis-Status:
    correct  richtig
    wrong    falsch (zählt als Versuch)
    form     Wert stimmt, aber die verlangte Form fehlt (zählt als Versuch)
    invalid  Eingabe nicht lesbar (zählt NICHT als Versuch)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from math import gcd

from .numbers import parse_number

F = Fraction


@dataclass
class CheckResult:
    status: str
    code: str = ""
    message: str = ""
    note: str = ""  # freundlicher Zusatz bei richtiger Antwort
    normalized: str = ""
    extra: dict = field(default_factory=dict)

    @property
    def correct(self) -> bool:
        return self.status == "correct"

    @property
    def counts(self) -> bool:
        return self.status != "invalid"

    def as_dict(self) -> dict:
        return {
            "status": self.status,
            "correct": self.correct,
            "code": self.code,
            "message": self.message,
            "note": self.note,
            "normalized": self.normalized,
        }


def _invalid(msg: str = "") -> CheckResult:
    return CheckResult(
        "invalid",
        "unreadable",
        msg
        or "Diese Eingabe kann ich nicht lesen. Schreibe z. B. 12, 0,5, 3/4 oder 1 1/2.",
    )


def check(spec: dict, answer: dict) -> CheckResult:
    kind = spec.get("type")
    if kind == "number":
        return _check_number(spec, answer)
    if kind == "remainder":
        return _check_remainder(spec, answer)
    if kind == "compare":
        return _check_compare(spec, answer)
    raise ValueError(f"Unbekannter Antworttyp: {kind}")


def _diagnose(expected: Fraction, got: Fraction, spec: dict) -> tuple[str, str]:
    for mc in spec.get("misconceptions", []):
        if F(mc["value"]) == got:
            return mc.get("code", "misconception"), mc.get("hint", "")
    if expected != 0 and got == -expected:
        return "sign", "Schau noch einmal auf das Vorzeichen."
    if expected != 0 and got != 0:
        for k in (1, 2, 3):
            if got == expected * 10**k or got * 10**k == expected:
                return "decimal_shift", "Die Ziffern stimmen fast, prüfe die Stelle des Kommas."
    return "wrong", ""


def _check_number(spec: dict, answer: dict) -> CheckResult:
    text = str(answer.get("text", "")).strip()
    if not text:
        return _invalid("Bitte gib zuerst eine Antwort ein.")
    p = parse_number(text)
    if p is None:
        return _invalid()
    expected = F(spec["value"])
    form = spec.get("form", "any")

    if p.value != expected:
        code, hint = _diagnose(expected, p.value, spec)
        return CheckResult("wrong", code, hint, normalized=str(p.value))

    # Wert stimmt: Form prüfen
    if form == "reduced":
        if p.form in ("fraction", "mixed"):
            n, d = p.numerator, p.denominator
            if gcd(n, d) != 1:
                return CheckResult("form", "not_reduced",
                                   "Der Wert stimmt! Die Aufgabe verlangt aber, dass du vollständig kürzt.")
            if p.form == "mixed" and expected.denominator != 1 and spec.get("allow_mixed", True) is False:
                return CheckResult("form", "want_fraction", "Der Wert stimmt! Schreibe ihn bitte als Bruch.")
        elif p.form == "decimal" and expected.denominator != 1:
            return CheckResult("form", "want_fraction",
                               "Der Wert stimmt! Schreibe ihn bitte als gekürzten Bruch.")
    elif form == "mixed":
        if expected.denominator != 1:
            if p.form != "mixed":
                return CheckResult("form", "want_mixed",
                                   "Der Wert stimmt! Schreibe ihn bitte als gemischte Zahl, z. B. 2 1/4.")
            if p.numerator >= p.denominator:
                return CheckResult("form", "want_mixed",
                                   "Der Wert stimmt! Bei einer gemischten Zahl ist der Bruchteil kleiner als 1.")
    elif form == "improper":
        if expected.denominator != 1 and p.form != "fraction":
            return CheckResult("form", "want_fraction",
                               "Der Wert stimmt! Schreibe ihn bitte als einen Bruch, z. B. 9/4.")
    elif form == "decimal":
        if p.form not in ("decimal", "integer"):
            return CheckResult("form", "want_decimal",
                               "Der Wert stimmt! Schreibe ihn bitte als Dezimalzahl mit Komma.")
    elif form == "integer":
        pass  # Wert ist ganzzahlig und gleich, jede Schreibweise ist ok
    elif form.startswith("den:"):
        want = int(form[4:])
        if p.form != "fraction" or p.denominator != want:
            return CheckResult("form", "wrong_denominator",
                               f"Der Wert stimmt! Der Nenner soll aber {want} sein.")

    note = ""
    if form == "any" and p.form in ("fraction", "mixed") and gcd(p.numerator, p.denominator) != 1:
        note = "Richtig! Tipp: Dein Bruch lässt sich noch kürzen."
    return CheckResult("correct", "ok", note=note, normalized=str(p.value))


def _parse_int(text) -> int | None:
    p = parse_number(str(text))
    if p is None or p.value.denominator != 1:
        return None
    return p.value.numerator


def _check_remainder(spec: dict, answer: dict) -> CheckResult:
    q_text, r_text = str(answer.get("q", "")).strip(), str(answer.get("r", "")).strip()
    if not q_text:
        return _invalid("Bitte trage das Ergebnis ein.")
    if not r_text:
        r_text = "0"
    q, r = _parse_int(q_text), _parse_int(r_text)
    if q is None or r is None:
        return _invalid("Bitte gib Ergebnis und Rest als ganze Zahlen ein.")
    eq, er = int(spec["q"]), int(spec["r"])
    if q == eq and r == er:
        return CheckResult("correct", "ok", normalized=f"{q} R {r}")
    divisor = spec.get("divisor")
    if divisor and r >= int(divisor):
        return CheckResult("wrong", "remainder_too_big",
                           "Der Rest muss kleiner sein als die Zahl, durch die du teilst.",
                           normalized=f"{q} R {r}")
    if q == eq:
        return CheckResult("wrong", "remainder_wrong", "Das Ergebnis stimmt, prüfe noch den Rest.",
                           normalized=f"{q} R {r}")
    return CheckResult("wrong", "wrong", "", normalized=f"{q} R {r}")


def _check_compare(spec: dict, answer: dict) -> CheckResult:
    choice = str(answer.get("choice", answer.get("text", ""))).strip()
    if choice not in ("<", ">", "="):
        return _invalid("Bitte wähle <, > oder =.")
    if choice == spec["value"]:
        return CheckResult("correct", "ok", normalized=choice)
    return CheckResult("wrong", "wrong", "", normalized=choice)
