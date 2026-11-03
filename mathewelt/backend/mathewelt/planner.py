"""Verteilung der Aufgaben auf Themen (reine Funktionen, gut testbar)."""

from __future__ import annotations

from fractions import Fraction


def largest_remainder(weights: dict[str, float], total: int) -> dict[str, int]:
    """Teilt ``total`` ganzzahlig nach Gewichten auf (Größte-Reste-Verfahren).

    - Gewichte werden normalisiert (Summe muss nicht 100 sein).
    - Erst bekommt jedes Thema den ganzzahligen Anteil, die übrigen
      Aufgaben gehen an die größten Reste.
    - Gleichstand: höheres Gewicht zuerst, dann alphabetisch (stabil).
    Die Summe ist immer genau ``total``.
    """
    w = {k: Fraction(str(v)) for k, v in weights.items() if v and float(v) > 0}
    if total <= 0 or not w:
        return {k: 0 for k in weights}
    s = sum(w.values())
    quotas = {k: v * total / s for k, v in w.items()}
    base = {k: int(q) for k, q in quotas.items()}
    left = total - sum(base.values())
    order = sorted(w, key=lambda k: (-(quotas[k] - base[k]), -w[k], k))
    for k in order[:left]:
        base[k] += 1
    out = {k: 0 for k in weights}
    out.update(base)
    return out


def allocate(total: int, weights: dict[str, float], fixed: dict[str, int] | None = None) -> tuple[dict[str, int], list[str]]:
    """Feste Anzahlen zuerst, der Rest nach Gewichten. Liefert auch eine Erklärung."""
    fixed = {k: int(v) for k, v in (fixed or {}).items() if v is not None and int(v) > 0}
    explain: list[str] = []
    result: dict[str, int] = {}
    fixed_sum = sum(fixed.values())
    if fixed_sum > total:
        explain.append(f"Feste Anzahlen ({fixed_sum}) sind mehr als {total}; sie werden anteilig gekürzt.")
        result.update(largest_remainder(fixed, total))
        for k in weights:
            result.setdefault(k, 0)
        return result, explain
    result.update(fixed)
    if fixed:
        explain.append("Feste Anzahlen: " + ", ".join(f"{k} {v}" for k, v in fixed.items()))
    rest = total - fixed_sum
    rest_weights = {k: v for k, v in weights.items() if k not in fixed}
    if rest and not any(float(v) > 0 for v in rest_weights.values()):
        if fixed:
            explain.append(f"Keine weiteren Gewichte: die restlichen {rest} Aufgaben werden auf die festen Themen verteilt.")
            extra = largest_remainder(fixed, rest)
            for k, v in extra.items():
                result[k] += v
        return result, explain
    if rest:
        s = sum(float(v) for v in rest_weights.values() if float(v) > 0)
        parts = largest_remainder(rest_weights, rest)
        quotas = ", ".join(
            f"{k}: {float(v) / s * 100:.0f} % von {rest} = {float(v) / s * rest:.2f}"
            for k, v in rest_weights.items() if float(v) > 0)
        explain.append(f"Gewichtung normalisiert: {quotas}")
        explain.append("Gerundet nach größten Resten: " + ", ".join(f"{k} {parts[k]}" for k in parts if parts[k]))
        result.update(parts)
    for k in weights:
        result.setdefault(k, 0)
    explain.append(f"Summe: {sum(result.values())}")
    return result, explain
