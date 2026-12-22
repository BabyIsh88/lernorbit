"""Hilfsfunktionen zum Bauen von Aufgaben."""

from __future__ import annotations

from fractions import Fraction

from .numbers import F, eur, fmt_decimal, is_finite_decimal, fm, frac_text, mixed_markup, mixed_text, plain
from .registry import Task


def sample_for(value: Fraction, form: str) -> str:
    value = F(value)
    if form in ("any", "reduced", "integer"):
        return plain(value) if form != "reduced" else (
            frac_text(value) if value.denominator != 1 else plain(value))
    if form == "mixed":
        return mixed_text(value)
    if form == "improper":
        return frac_text(value)
    if form == "decimal":
        return fmt_decimal(value)
    if form.startswith("den:"):
        d = int(form[4:])
        n = value * d
        assert n.denominator == 1, "Nenner passt nicht"
        sign = "-" if n < 0 else ""
        return f"{sign}{abs(n.numerator)}/{d}"
    raise ValueError(form)


def solution_markup(value: Fraction, form: str, display: str = "fraction") -> str:
    value = F(value)
    if form == "any" and value.denominator != 1:
        if display == "decimal" and is_finite_decimal(value):
            return fmt_decimal(value)
        if display == "mixed" and abs(value) > 1:
            return mixed_markup(value)
    if form == "mixed":
        return mixed_markup(value)
    if form == "decimal":
        return fmt_decimal(value)
    if form.startswith("den:"):
        d = int(form[4:])
        n = (value * d).numerator
        return ("−" if n < 0 else "") + f"{{{{f:{abs(n)}/{d}}}}}"
    if value.denominator != 1 and form == "any":
        return fm(value)
    return fm(value) if value.denominator != 1 else plain(value)


def unit_sep(unit: str) -> str:
    """Grad ohne Leerzeichen (60°), alle anderen Einheiten mit (5 cm, 3 %)."""
    return "" if unit == "°" else " "


def number_task(
    prompt: str,
    value,
    hints: list[str],
    steps: list[str],
    signature: str,
    form: str = "any",
    expr: str | None = None,
    unit: str = "",
    misconceptions: list[dict] | None = None,
    visual: dict | None = None,
    reveal: int | None = None,
) -> Task:
    value = F(value)
    answer = {"type": "number", "value": str(value), "form": form}
    if misconceptions:
        answer["misconceptions"] = [
            {**m, "value": str(F(m["value"]))} for m in misconceptions if F(m["value"]) != value
        ]
    if "{{m:" in prompt:
        display = "mixed"
    elif "{{f:" in prompt:
        display = "fraction"
    elif any("{{f:" in s or "{{m:" in s for s in steps):
        # Der Rechenweg endet mit einem Bruch (z. B. 3/4): Lösung genauso zeigen, nicht als 0,75
        display = "fraction"
    else:
        display = "decimal"
    sol = solution_markup(value, form, display)
    if unit == "€" and form == "any" and (value * 100).denominator == 1:
        sol = eur(value)  # Geld immer mit Cent: 3,60 €
    if unit:
        sol = f"{sol}{unit_sep(unit)}{unit}"
    return Task(
        prompt=prompt,
        answer=answer,
        solution=sol,
        hints=hints,
        steps=steps,
        signature=signature,
        input="number",
        sample={"text": sample_for(value, form)},
        expr=expr,
        unit=unit,
        visual=visual,
        reveal=reveal,
    )


def remainder_task(prompt, dividend: int, divisor: int, hints, steps, signature, unit="") -> Task:
    q, r = divmod(dividend, divisor)
    return Task(
        prompt=prompt,
        answer={"type": "remainder", "q": q, "r": r, "divisor": divisor},
        solution=f"{q} Rest {r}",
        hints=hints,
        steps=steps,
        signature=signature,
        input="remainder",
        sample={"q": str(q), "r": str(r)},
        unit=unit,
    )


def compare_task(prompt, left: Fraction, right: Fraction, hints, steps, signature) -> Task:
    sym = "<" if left < right else ">" if left > right else "="
    return Task(
        prompt=prompt,
        answer={"type": "compare", "value": sym},
        solution=sym,
        hints=hints,
        steps=steps,
        signature=signature,
        input="compare",
        sample={"choice": sym},
    )


def dec_expr(x: Fraction) -> str:
    """Fraction-Ausdruck für die unabhängige Testrechnung."""
    x = F(x)
    return f"F({x.numerator},{x.denominator})"


# ---------------------------------------------------------------- Klasse 8–10

def expr_task(prompt: str, answer_ascii: str, hints, steps, signature, form: str = "any",
              sample: str | None = None) -> Task:
    """Antwort ist ein Term. ``answer_ascii`` ist lesbar für den Prüfer (z. B. 3x^2-2x+1)."""
    from .algebra import poly_text, term_value
    poly = term_value(answer_ascii)
    shown = sample if sample else poly_text(poly)
    if sample:
        shown = sample.replace("^2", "²").replace("^3", "³").replace("*", "·").replace("-", "−")
    return Task(prompt=prompt, answer={"type": "expr", "value": answer_ascii, "form": form},
                solution=shown, hints=hints, steps=steps, signature=signature, input="expr",
                sample={"text": sample or poly_text(poly, ascii_=True)})


def with_lines(task: Task, start: str) -> Task:
    """0.1.54: Rechenweg Zeile für Zeile anbieten. ``start`` ist der Term oder die Gleichung aus der Aufgabe."""
    from .rechenweg import for_equation, for_term
    task.lines = for_equation(start) if "=" in start else for_term(start)
    return task


def set_task(prompt: str, values, hints, steps, signature, ordered: bool = False, solution: str = "") -> Task:
    """Mehrere Zahlen als Antwort, getrennt durch ';'."""
    vals = [F(v) for v in values]
    if not ordered:
        vals = sorted(set(vals))
    text = "; ".join(plain(v).replace("−", "-") for v in vals)
    return Task(prompt=prompt, answer={"type": "set", "values": [str(v) for v in vals], "ordered": ordered},
                solution=solution or "; ".join(plain(v) for v in vals), hints=hints, steps=steps,
                signature=signature, input="set", sample={"text": text})


def round_half_up(x, places: int) -> Fraction:
    """Kaufmännisch runden. Brüche werden exakt gerundet (3306,25 -> 3306,3), Kommazahlen
    aus Wurzeln, π oder Winkelfunktionen über ihre kürzeste Darstellung."""
    from decimal import ROUND_HALF_UP, Decimal
    if isinstance(x, Fraction):
        k = 10 ** places
        n = abs(x) * k
        r = F(int(n + F(1, 2)), k)
        return -r if x < 0 else r
    return F(Decimal(repr(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


def approx(x, places: int) -> str:
    """Zwischenergebnis für Lösungswege: „= 3306,25“, wenn genau, sonst „≈ 3306,2499“."""
    if isinstance(x, Fraction) and is_finite_decimal(x) and (x * 10 ** places).denominator == 1:
        return "= " + fmt_decimal(x)
    s = fmt_decimal(round_half_up(x, places), places)
    while s.endswith(("5", "50", "500")) and places < 10:  # sonst rundet man beim Abschreiben falsch auf
        places += 1
        s = fmt_decimal(round_half_up(x, places), places)
    return "≈ " + s


def rounded_task(prompt: str, exact, places: int, hints, steps, signature, unit: str = "") -> Task:
    """Ergebnis gerundet auf ``places`` Nachkommastellen (Wurzeln, π, Winkelfunktionen).
    ``exact`` ist ein float oder, wenn möglich, ein exakter Bruch (Zinseszins)."""
    r = round_half_up(exact, places)
    t = number_task(prompt, r, hints, steps, signature, form="any", unit=unit)
    t.answer["round"] = places
    t.answer["exact"] = str(exact) if isinstance(exact, Fraction) else repr(exact)
    t.sample = {"text": fmt_decimal(r, places).replace("−", "-") if places else plain(r)}
    t.solution = (fmt_decimal(r, places) if places else plain(r)) + (f"{unit_sep(unit)}{unit}" if unit else "")
    return t
