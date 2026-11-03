"""Hilfsfunktionen zum Bauen von Aufgaben."""

from __future__ import annotations

from fractions import Fraction

from .numbers import F, fmt_decimal, is_finite_decimal, fm, frac_text, mixed_markup, mixed_text, plain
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
    else:
        display = "decimal"
    sol = solution_markup(value, form, display)
    if unit:
        sol = f"{sol} {unit}"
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
