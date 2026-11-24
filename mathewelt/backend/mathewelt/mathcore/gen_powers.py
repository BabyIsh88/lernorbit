"""Generatoren: Potenzen, Zehnerpotenzen und Quadratwurzeln (Klasse 9)."""

from __future__ import annotations

from .build import dec_expr, expr_task, number_task
from .numbers import F, fm, is_finite_decimal, num
from .registry import generator

T = "potenzen"
_SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sup(n: int) -> str:
    return str(n).translate(_SUP)


@generator("pot.berechnen", T, "Potenzen berechnen", "Potenzwert berechnen",
           "Auch negative Basis und negative Hochzahlen")
def pot_berechnen(rng, level):
    if level == 1:
        b, e = rng.randint(2, 15), rng.randint(2, 3)
        if b > 5 and b != 10:
            e = 2
    elif level == 2:
        b, e = rng.choice([-5, -4, -3, -2, 2, 3, 4, 5]), rng.randint(0, 4)
        if abs(b) > 3:
            e = min(e, 3)
    else:
        b, e = rng.choice([2, 3, 4, 5, 10]), rng.randint(-3, -1)
    val = F(b) ** e
    base = f"({num(b)})" if b < 0 else num(b)
    hints = [f"{base}{sup(e)} heißt: {base} wird {abs(e)}-mal mit sich selbst malgenommen." if e > 0
             else ("Jede Zahl (außer 0) hoch 0 ergibt 1." if e == 0
                   else f"Eine negative Hochzahl bedeutet: 1 geteilt durch {base}{sup(-e)}.")]
    if b < 0:
        hints.append("Bei negativer Basis: gerade Hochzahl ergibt plus, ungerade ergibt minus.")
    if e > 0:
        steps = [" · ".join([base] * e) + f" = {num(val)}"]
    elif e == 0:
        steps = [f"{base}⁰ = 1"]
    else:
        steps = [f"{base}{sup(e)} = 1 / {base}{sup(-e)}", f"{base}{sup(-e)} = {num(F(b) ** -e)}", f"Ergebnis: {fm(val)}"]
    prompt = f"Berechne: {base}{sup(e)}"
    if not is_finite_decimal(F(val)):  # 3⁻² = 1/9: als Dezimalzahl nicht genau eingebbar
        prompt = f"Berechne {base}{sup(e)}. Gib das Ergebnis als Bruch an."
    return number_task(prompt, val, hints, steps, f"pb:{b}:{e}", expr=dec_expr(val))


@generator("pot.gesetze", T, "Potenzgesetze", "Potenzgesetze anwenden",
           "Gleiche Basis multiplizieren und teilen, Potenz einer Potenz")
def pot_gesetze(rng, level):
    kind = rng.choice(["mal", "pot"] if level == 1 else ["mal", "pot", "geteilt"])
    m, n = rng.randint(2, 6), rng.randint(2, 5)
    if level < 3:
        if kind == "mal":
            shown, res, rule = f"x{sup(m)} · x{sup(n)}", f"x^{m + n}", "Gleiche Basis: Hochzahlen addieren."
        elif kind == "pot":
            m, n = rng.randint(2, 4), rng.randint(2, 3)
            shown, res, rule = f"(x{sup(m)}){sup(n)}", f"x^{m * n}", "Potenz einer Potenz: Hochzahlen malnehmen."
        else:
            m = m + n + rng.randint(0, 3)
            shown, res, rule = f"x{sup(m)} : x{sup(n)}", f"x^{m - n}", "Gleiche Basis teilen: Hochzahlen subtrahieren."
    else:
        a, b = rng.randint(2, 6), rng.randint(2, 5)
        if kind == "mal":
            shown, res, rule = f"{a}x{sup(m)} · {b}x{sup(n)}", f"{a * b}x^{m + n}", "Zahlen malnehmen, Hochzahlen addieren."
        elif kind == "pot":
            m, n = rng.randint(2, 3), rng.choice([2, 3])
            a = rng.randint(2, 3)
            shown, res, rule = f"({a}x{sup(m)}){sup(n)}", f"{a ** n}x^{m * n}", "Jeder Faktor wird potenziert."
        else:
            m = m + n + rng.randint(0, 3)
            shown, res, rule = f"{a * b}x{sup(m)} : {b}x{sup(n)}", f"{a}x^{m - n}", "Zahlen teilen, Hochzahlen subtrahieren."
    if res.endswith("^1"):
        res = res[:-2]
    hints = [rule, "Schreibe die Hochzahl mit ^, z. B. x^7."]
    import re
    pretty = re.sub(r"\^(\d+)", lambda mm: sup(int(mm.group(1))), res)
    steps = [rule, f"Ergebnis: {pretty}"]
    return expr_task(f"Vereinfache: {shown}", res, hints, steps, f"pg:{shown}", form="simplified")


@generator("pot.zehner", T, "Zehnerpotenzen", "Wissenschaftliche Schreibweise",
           "Große und kleine Zahlen mit Zehnerpotenzen")
def pot_zehner(rng, level):
    mant = F(rng.randint(11, 99), 10)
    if level == 1:
        e = rng.randint(3, 6)
    elif level == 2:
        e = rng.choice([-4, -3, -2, 4, 5, 6, 7])
    else:
        e = rng.choice([-6, -5, -4, -3, 5, 6, 7, 8, 9])
    val = mant * F(10) ** e
    if level == 1 or rng.random() < 0.5:
        hints = [f"Mal 10{sup(e)} heißt: Komma um {abs(e)} Stellen nach {'rechts' if e > 0 else 'links'} schieben."]
        steps = [f"{num(mant)} · 10{sup(e)}: Komma {abs(e)} Stellen nach {'rechts' if e > 0 else 'links'}",
                 f"Ergebnis: {num(val)}"]
        return number_task(f"Schreibe als Zahl ohne Zehnerpotenz: {num(mant)} · 10{sup(e)}", val, hints, steps,
                           f"pz:{mant}:{e}", expr=dec_expr(val))
    hints = ["Schiebe das Komma, bis genau eine Ziffer (nicht 0) davor steht.",
             "Zählst du nach links, ist die Hochzahl positiv; nach rechts negativ."]
    steps = [f"{num(val)} = {num(mant)} · 10{sup(e)}", f"Die Hochzahl ist {num(e)}."]
    return number_task(f"Schreibe {num(val)} in der Form {num(mant)} · 10ⁿ. Wie groß ist n?", e, hints, steps,
                       f"pn:{mant}:{e}", expr=str(e))


@generator("pot.wurzel", T, "Quadratwurzeln", "Quadratwurzeln ziehen",
           "Wurzeln aus Quadratzahlen, Dezimalzahlen und Brüchen")
def pot_wurzel(rng, level):
    frac = False
    if level == 1:
        r = F(rng.randint(2, 20))
    elif level == 2:
        r = F(rng.randint(11, 25)) if rng.random() < 0.5 else F(rng.randint(1, 12), 10)
    else:
        frac = rng.random() < 0.6
        r = F(rng.randint(1, 12), rng.randint(2, 13)) if frac else F(rng.randint(2, 15), 100)
        frac = frac and r.denominator != 1
    sq = r * r
    show = fm if frac else num
    shown = show(sq)
    hints = ["Welche Zahl ergibt mit sich selbst malgenommen den Wert unter der Wurzel?"]
    if sq.denominator != 1:
        hints.append("Bei Brüchen: Wurzel aus Zähler und Wurzel aus Nenner." if frac
                     else "Tipp: 0,1 · 0,1 = 0,01. Das Ergebnis hat halb so viele Nachkommastellen.")
    steps = [f"{show(r)} · {show(r)} = {shown}", f"Also √{shown} = {show(r)}"]
    return number_task(f"Berechne: √{shown}", r, hints, steps, f"pw:{sq}", expr=dec_expr(r))
