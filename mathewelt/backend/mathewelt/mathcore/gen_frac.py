"""Generatoren: Bruchrechnung."""

from __future__ import annotations

from math import gcd

from .build import compare_task, dec_expr, number_task
from .numbers import F, fm, fmt_decimal, frac_markup, genitive, mixed_markup, num, person
from .registry import generator

T = "brueche"


def lcm(a: int, b: int) -> int:
    return a * b // gcd(a, b)


def _proper(rng, dmin=2, dmax=9):
    d = rng.randint(dmin, dmax)
    n = rng.randint(1, d - 1)
    g = gcd(n, d)
    return n // g, d // g


def fx(n, d):
    """Bruch-Markup ohne Kürzen."""
    return frac_markup(n, d)


def fe(x: F) -> str:
    return f"F({x.numerator},{x.denominator})"


# ------------------------------------------------------------------ Verstehen

@generator("frac.verstehen", T, "Brüche verstehen", "Brüche verstehen",
           "Bruchteile erkennen und von Größen berechnen")
def verstehen(rng, level):
    if level == 1:
        n = rng.choice([4, 6, 8, 10, 12])
        k = rng.randint(1, n - 1)
        thing = rng.choice([("Eine Pizza", "Stücke"), ("Eine Schokoladentafel", "Stücke"), ("Ein Kuchen", "Stücke")])
        who, _ = person(rng)
        return number_task(
            f"{thing[0]} ist in {n} gleich große {thing[1]} geteilt. {who} isst {k} davon. "
            "Welcher Bruchteil ist das? (als Bruch, z. B. 3/8)",
            F(k, n),
            ["Der Nenner sagt, in wie viele gleiche Teile das Ganze geteilt ist.",
             "Der Zähler sagt, wie viele Teile genommen werden."],
            [f"Das Ganze hat {n} Teile, also Nenner {n}.", f"Genommen werden {k} Teile, also Zähler {k}.",
             f"Bruchteil: {fx(k, n)}" + (f" = {fm(F(k, n))}" if gcd(k, n) > 1 else "")],
            f"fve1:{k}/{n}", expr=f"F({k},{n})", visual={"kind": "pie", "n": k, "d": n})
    if level == 2:
        n, d = _proper(rng, 2, 10)
        whole = d * rng.randint(2, 12)
        res = F(n, d) * whole
        return number_task(
            f"Wie viel sind {fx(n, d)} von {whole}?",
            res,
            [f"Berechne zuerst {fx(1, d)} von {whole}: Teile {whole} durch {d}.",
             f"Nimm das Ergebnis dann {n}-mal."],
            [f"{fx(1, d)} von {whole} = {whole} : {d} = {whole // d}",
             f"{fx(n, d)} von {whole} = {whole // d} · {n} = {res}"],
            f"fve2:{n}/{d}*{whole}", expr=f"F({n},{d})*{whole}",
            visual={"kind": "bars", "bars": [{"n": n, "d": d, "label": f"{n}/{d} von {whole}"}]})
    n, d = _proper(rng, 3, 10)
    if n == 1:
        n, d = 2, max(d, 3) if gcd(2, max(d, 3)) == 1 else 5
    unit = rng.randint(2, 12)
    part = n * unit
    whole = d * unit
    return number_task(
        f"{fx(n, d)} einer Zahl sind {part}. Wie heißt die Zahl?",
        whole,
        [f"Wenn {fx(n, d)} gleich {part} sind, wie viel ist dann {fx(1, d)}?",
         f"{fx(1, d)} ist {part} : {n} = {unit}. Das Ganze hat {d} solche Teile."],
        [f"{fx(1, d)} der Zahl: {part} : {n} = {unit}",
         f"Die ganze Zahl ({fx(d, d)}): {unit} · {d} = {whole}"],
        f"fve3:{n}/{d}={part}", expr=f"F({part})/F({n},{d})",
        visual={"kind": "bars", "bars": [{"n": n, "d": d, "label": f"{n}/{d} = {part}"}]})


# ------------------------------------------------------------------ Kürzen / Erweitern

@generator("frac.kuerzen", T, "Kürzen", "Brüche kürzen", "Brüche vollständig kürzen")
def kuerzen(rng, level):
    if level == 1:
        n, d = _proper(rng, 2, 6)
        k = rng.randint(2, 5)
    elif level == 2:
        n, d = _proper(rng, 3, 12)
        k = rng.randint(3, 12)
    else:
        n, d = _proper(rng, 5, 17)
        k = rng.choice([12, 14, 15, 16, 18, 21, 24, 25, 28])
    N, D = n * k, d * k
    g = gcd(N, D)
    return number_task(
        f"Kürze {fx(N, D)} vollständig.",
        F(N, D),
        ["Suche eine Zahl, durch die Zähler und Nenner beide teilbar sind.",
         f"Der größte gemeinsame Teiler von {N} und {D} ist {g}."],
        [f"Gemeinsamer Teiler von {N} und {D}: {g}",
         f"{N} : {g} = {N // g} und {D} : {g} = {D // g}",
         f"{fx(N, D)} = {fx(N // g, D // g)}"],
        f"fku:{N}/{D}", form="reduced", expr=f"F({N},{D})",
        misconceptions=[], visual={"kind": "bars", "bars": [{"n": N, "d": D}]} if D <= 24 else None)


@generator("frac.erweitern", T, "Erweitern", "Brüche erweitern", "Auf einen vorgegebenen Nenner erweitern")
def erweitern(rng, level):
    if level == 1:
        n, d = _proper(rng, 2, 6)
        k = rng.randint(2, 4)
    elif level == 2:
        n, d = _proper(rng, 2, 10)
        k = rng.randint(3, 10)
    else:
        n, d = _proper(rng, 6, 15)
        k = rng.randint(6, 15)
    D = d * k
    return number_task(
        f"Erweitere {fx(n, d)} auf den Nenner {D}. (Schreibe den ganzen Bruch, z. B. 6/{D})",
        F(n, d),
        [f"Mit welcher Zahl musst du {d} malnehmen, um {D} zu erhalten?",
         f"Nimm den Zähler mit derselben Zahl ({k}) mal."],
        [f"{D} : {d} = {k}, also erweitern mit {k}",
         f"Zähler: {n} · {k} = {n * k}", f"{fx(n, d)} = {fx(n * k, D)}"],
        f"fer:{n}/{d}->{D}", form=f"den:{D}", expr=f"F({n},{d})",
        visual={"kind": "bars", "bars": [{"n": n, "d": d}, {"n": 0, "d": D, "label": f"?/{D}"}]} if D <= 30 else None)


# ------------------------------------------------------------------ Vergleichen

@generator("frac.vergleichen", T, "Vergleichen", "Brüche vergleichen", "Größer, kleiner oder gleich?")
def vergleichen(rng, level):
    if level == 1:
        d = rng.randint(3, 12)
        a, b = rng.sample(range(1, d), 2) if d > 2 else (1, 1)
        left, right = (a, d), (b, d)
        if rng.random() < 0.4:
            n = rng.randint(1, 5)
            d1, d2 = rng.sample(range(n + 1, n + 9), 2)
            left, right = (n, d1), (n, d2)
        hints = ["Bei gleichem Nenner ist der Bruch mit dem größeren Zähler größer.",
                 "Bei gleichem Zähler ist der Bruch mit dem kleineren Nenner größer, weil die Teile größer sind."]
    elif level == 2:
        while True:
            left, right = _proper(rng, 2, 10), _proper(rng, 2, 10)
            if left[1] != right[1]:
                break
        if rng.random() < 0.25:  # gleichwertig
            k = rng.randint(2, 4)
            right = (left[0] * k, left[1] * k)
        hints = ["Bringe beide Brüche auf einen gemeinsamen Nenner.",
                 f"Ein gemeinsamer Nenner ist {lcm(left[1], right[1])}."]
    else:
        while True:
            a, b = _proper(rng, 5, 15), _proper(rng, 5, 15)
            if F(*a) != F(*b) and abs(F(*a) - F(*b)) < F(1, 6):
                break
        left, right = a, b
        if rng.random() < 0.3:
            w = rng.randint(1, 3)
            left = (left[0] + w * left[1], left[1])
            right = (right[0] + w * right[1], right[1])
        hints = ["Die Brüche liegen nah beieinander. Bringe sie auf einen gemeinsamen Nenner.",
                 f"Ein gemeinsamer Nenner ist {lcm(left[1], right[1])}."]
    L, R = F(*left), F(*right)
    m = lcm(left[1], right[1])
    ln, rn = left[0] * (m // left[1]), right[0] * (m // right[1])
    sym = "<" if L < R else ">" if L > R else "="
    steps = [f"Gemeinsamer Nenner: {m}",
             f"{fx(*left)} = {fx(ln, m)} und {fx(*right)} = {fx(rn, m)}",
             f"Vergleiche die Zähler {ln} und {rn}: {fx(*left)} {sym} {fx(*right)}"]
    t = compare_task(f"Setze <, > oder = ein: {fx(*left)} ☐ {fx(*right)}", L, R, hints, steps,
                     f"fvg:{left}?{right}")
    if L <= 1 and R <= 1 and max(left[1], right[1]) <= 24:
        t.visual = {"kind": "bars", "bars": [{"n": left[0], "d": left[1]}, {"n": right[0], "d": right[1]}]}
    return t


# ------------------------------------------------------------------ Addieren / Subtrahieren

def _addsub(rng, level, op):
    sign = "+" if op == "add" else "−"
    if level == 1:
        d = rng.randint(3, 12)
        if op == "add":
            a = rng.randint(1, d - 2)
            b = rng.randint(1, d - 1 - a)
        else:
            a = rng.randint(2, d - 1)
            b = rng.randint(1, a - 1)
        x, y = (a, d), (b, d)
        mixed = False
    elif level == 2:
        while True:
            x, y = _proper(rng, 2, 10), _proper(rng, 2, 10)
            if x[1] != y[1] and lcm(x[1], y[1]) <= 40 and (op == "add" or F(*x) > F(*y)):
                break
        mixed = False
    else:
        while True:
            x, y = _proper(rng, 2, 9), _proper(rng, 2, 9)
            if x[1] != y[1]:
                break
        wx, wy = rng.randint(1, 4), rng.randint(0, 3)
        if op == "sub" and wx <= wy:
            wx = wy + 1
        x = (x[0] + wx * x[1], x[1])
        y = (y[0] + wy * y[1], y[1])
        if op == "sub" and F(*x) <= F(*y):
            x = (x[0] + x[1], x[1])
        mixed = True
    X, Y = F(*x), F(*y)
    res = X + Y if op == "add" else X - Y
    m = lcm(x[1], y[1])
    xn, yn = x[0] * (m // x[1]), y[0] * (m // y[1])
    rn = xn + yn if op == "add" else xn - yn
    show = (lambda f: mixed_markup(f)) if mixed else (lambda f: fm(f))
    left = mixed_markup(X) if mixed else fx(*x)
    right = mixed_markup(Y) if mixed else fx(*y)
    steps = []
    if mixed:
        steps.append(f"Gemischte Zahlen in Brüche umwandeln: {left} = {fx(*x)} und {right} = {fx(*y)}")
    if x[1] == y[1]:
        steps.append(f"Gleicher Nenner {m}: Zähler {'addieren' if op == 'add' else 'subtrahieren'}, Nenner bleibt.")
    else:
        steps.append(f"Gemeinsamer Nenner: {m}. {fx(*x)} = {fx(xn, m)} und {fx(*y)} = {fx(yn, m)}")
    steps.append(f"{fx(xn, m)} {sign} {fx(yn, m)} = {fx(rn, m)}")
    if gcd(abs(rn), m) > 1 or (mixed and abs(rn) >= m):
        steps.append(f"Kürzen bzw. umwandeln: {fx(rn, m)} = {show(res)}")
    hints = (["Bei gleichem Nenner rechnest du nur mit den Zählern. Der Nenner bleibt gleich."] if x[1] == y[1] else
             ["Du brauchst zuerst einen gemeinsamen Nenner.", f"Ein gemeinsamer Nenner ist {m}."])
    if mixed:
        hints = ["Wandle die gemischten Zahlen zuerst in Brüche um."] + hints[-1:]
    misc = []
    if op == "add":
        misc.append({"value": F(x[0] + y[0], x[1] + y[1]), "code": "added_denominators",
                     "hint": "Nenner werden nicht addiert! Bringe die Brüche auf einen gemeinsamen Nenner."})
    else:
        if x[1] + 0 != y[1] and (x[1] - y[1]) != 0:
            misc.append({"value": F(x[0] - y[0], abs(x[1] - y[1]) or 1), "code": "subtracted_denominators",
                         "hint": "Nenner werden nicht subtrahiert! Bringe die Brüche auf einen gemeinsamen Nenner."})
    prompt = f"Berechne {left} {sign} {right}"
    if mixed:
        prompt += " (als Bruch oder gemischte Zahl)"
    return number_task(prompt, res, hints, steps, f"f{op}:{x}{sign}{y}",
                       expr=f"{fe(X)}{'+' if op == 'add' else '-'}{fe(Y)}", misconceptions=misc)


@generator("frac.addieren", T, "Addieren", "Brüche addieren", "Gleichnamige und ungleichnamige Brüche addieren")
def addieren(rng, level):
    return _addsub(rng, level, "add")


@generator("frac.subtrahieren", T, "Subtrahieren", "Brüche subtrahieren",
           "Gleichnamige und ungleichnamige Brüche subtrahieren")
def subtrahieren(rng, level):
    return _addsub(rng, level, "sub")


# ------------------------------------------------------------------ Multiplizieren / Dividieren

@generator("frac.multiplizieren", T, "Multiplizieren", "Brüche multiplizieren",
           "Bruch mal Zahl und Bruch mal Bruch")
def multiplizieren(rng, level):
    if level == 1:
        x = _proper(rng, 2, 10)
        k = rng.randint(2, 9)
        X = F(*x)
        res = X * k
        return number_task(
            f"Berechne {fx(*x)} · {k}", res,
            ["Bei Bruch mal Zahl nimmst du nur den Zähler mal.", f"Rechne {x[0]} · {k} im Zähler."],
            [f"{fx(*x)} · {k} = {fx(x[0] * k, x[1])}"] +
            ([f"Kürzen bzw. umwandeln: {fx(x[0] * k, x[1])} = {fm(res)}"] if F(x[0] * k, x[1]) != F(x[0] * k, x[1]) or gcd(x[0] * k, x[1]) > 1 else []),
            f"fmu1:{x}*{k}", expr=f"{fe(X)}*{k}")
    if level == 2:
        x, y = _proper(rng, 2, 10), _proper(rng, 2, 10)
        left, right = fx(*x), fx(*y)
        X, Y = F(*x), F(*y)
    else:
        x = _proper(rng, 2, 6)
        w = rng.randint(1, 3)
        x = (x[0] + w * x[1], x[1])
        y = _proper(rng, 2, 9)
        X, Y = F(*x), F(*y)
        left, right = mixed_markup(X), fx(*y)
    res = X * Y
    pn, pd = x[0] * y[0], x[1] * y[1]
    steps = []
    if level == 3:
        steps.append(f"Gemischte Zahl als Bruch: {left} = {fx(*x)}")
    steps += [f"Zähler mal Zähler: {x[0]} · {y[0]} = {pn}", f"Nenner mal Nenner: {x[1]} · {y[1]} = {pd}",
              f"Ergebnis: {fx(pn, pd)}" + (f" = {fm(res)}" if gcd(pn, pd) > 1 else "")]
    hints = ["Rechne Zähler mal Zähler und Nenner mal Nenner.",
             "Du kannst vor dem Ausrechnen über Kreuz kürzen, das macht die Zahlen kleiner."]
    if level == 3:
        hints = ["Wandle die gemischte Zahl zuerst in einen Bruch um."] + hints[:1]
    return number_task(f"Berechne {left} · {right}", res, hints, steps, f"fmu:{x}*{y}",
                       expr=f"{fe(X)}*{fe(Y)}")


@generator("frac.dividieren", T, "Dividieren", "Brüche dividieren", "Durch eine Zahl und durch einen Bruch teilen")
def dividieren(rng, level):
    if level == 1:
        x = _proper(rng, 2, 9)
        k = rng.randint(2, 6)
        X = F(*x)
        res = X / k
        return number_task(
            f"Berechne {fx(*x)} : {k}", res,
            ["Teilen durch eine Zahl heißt: Nenner mit der Zahl malnehmen.",
             f"Rechne {x[1]} · {k} im Nenner (oder teile den Zähler, wenn es aufgeht)."],
            [f"{fx(*x)} : {k} = {fx(x[0], x[1] * k)}"] +
            ([f"Kürzen: {fx(x[0], x[1] * k)} = {fm(res)}"] if gcd(x[0], x[1] * k) > 1 else []),
            f"fdi1:{x}:{k}", expr=f"{fe(X)}/{k}")
    if level == 2:
        x, y = _proper(rng, 2, 10), _proper(rng, 2, 10)
        X, Y = F(*x), F(*y)
        left = fx(*x)
    else:
        x = _proper(rng, 2, 6)
        w = rng.randint(1, 3)
        x = (x[0] + w * x[1], x[1])
        y = _proper(rng, 2, 9)
        X, Y = F(*x), F(*y)
        left = mixed_markup(X)
    res = X / Y
    steps = []
    if level == 3:
        steps.append(f"Gemischte Zahl als Bruch: {left} = {fx(*x)}")
    pn, pd = x[0] * y[1], x[1] * y[0]
    steps += [f"Mit dem Kehrwert malnehmen: {fx(*x)} · {fx(y[1], y[0])}",
              f"Zähler: {x[0]} · {y[1]} = {pn}, Nenner: {x[1]} · {y[0]} = {pd}",
              f"Ergebnis: {fx(pn, pd)}" + (f" = {fm(res)}" if gcd(pn, pd) > 1 else "")]
    hints = ["Durch einen Bruch teilt man, indem man mit dem Kehrwert malnimmt.",
             f"Der Kehrwert von {fx(*y)} ist {fx(y[1], y[0])}."]
    if level == 3:
        hints = ["Wandle die gemischte Zahl zuerst in einen Bruch um."] + hints
    return number_task(f"Berechne {left} : {fx(*y)}", res, hints[:2], steps, f"fdi:{x}:{y}",
                       expr=f"{fe(X)}/{fe(Y)}",
                       misconceptions=[{"value": X * Y, "code": "multiplied",
                                        "hint": "Du hast malgenommen. Beim Teilen nimmst du mit dem Kehrwert mal."}])


# ------------------------------------------------------------------ Gemischte Zahlen

@generator("frac.gemischt", T, "Gemischte Zahlen", "Gemischte Zahlen",
           "Gemischte Zahlen und unechte Brüche umwandeln")
def gemischt(rng, level):
    n, d = _proper(rng, 2, 9 if level < 3 else 12)
    w = rng.randint(1, 4 if level < 3 else 9)
    X = F(w * d + n, d)
    if level == 1 or (level == 3 and rng.random() < 0.5):
        N = w * d + n
        return number_task(
            f"Schreibe {fx(N, d)} als gemischte Zahl.", X,
            [f"Wie oft passt {d} in {N}? Das ist der ganze Teil.", "Der Rest kommt in den Zähler, der Nenner bleibt."],
            [f"{N} : {d} = {w} Rest {n}", f"{fx(N, d)} = {mixed_markup(X)}"],
            f"fgm1:{N}/{d}", form="mixed", expr=f"F({N},{d})")
    return number_task(
        f"Schreibe {mixed_markup(X)} als Bruch.", X,
        ["Ein Ganzes hat so viele Teile, wie der Nenner angibt.",
         f"{w} Ganze sind {w} · {d} = {w * d} Teile. Zähle die {n} Teile dazu."],
        [f"{w} Ganze = {fx(w * d, d)}", f"{fx(w * d, d)} + {fx(n, d)} = {fx(w * d + n, d)}"],
        f"fgm2:{w} {n}/{d}", form="improper", expr=f"F({w * d + n},{d})")


# ------------------------------------------------------------------ Dezimalzahlen

_NICE_DEN = {1: [2, 4, 5, 10], 2: [4, 8, 20, 25, 50], 3: [8, 16, 40, 125, 200]}


@generator("frac.dezimal", T, "Dezimalzahlen", "Brüche und Dezimalzahlen",
           "Brüche in Dezimalzahlen umwandeln und umgekehrt")
def dezimal(rng, level):
    d = rng.choice(_NICE_DEN[level])
    n = rng.randint(1, d - 1)
    X = F(n, d)
    if level >= 2 and rng.random() < 0.4:
        X = X + rng.randint(0, 3)
    if rng.random() < 0.6:
        k = 0
        while (X.denominator * 1) % 1 == 0 and (10**k) % X.denominator != 0:
            k += 1
        factor = 10**k // X.denominator
        if factor == 1:  # Nenner ist schon 10, 100 oder 1000: kein Erweitern nötig
            hints = [f"Der Nenner ist schon {10**k}.",
                     f"{10**k} hat {k} Null{'en' if k > 1 else ''}, also {k} Nachkommastelle{'n' if k > 1 else ''}."]
            steps = [f"Der Nenner ist schon {10**k}, also {k} Nachkommastelle{'n' if k > 1 else ''}.",
                     f"{fx(X.numerator, X.denominator)} = {fmt_decimal(X)}"]
        else:
            hints = ["Erweitere den Bruch so, dass im Nenner 10, 100 oder 1000 steht.",
                     f"{X.denominator} · {factor} = {10**k}."]
            steps = [f"Erweitern mit {factor}: {fx(X.numerator, X.denominator)} = {fx(X.numerator * factor, 10**k)}",
                     f"{fx(X.numerator * factor, 10**k)} = {fmt_decimal(X)}"]
        return number_task(
            f"Schreibe {fm(X) if X < 1 else fx(X.numerator, X.denominator)} als Dezimalzahl.", X,
            hints, steps, f"fdz1:{X}", form="decimal", expr=fe(X))
    places = len(fmt_decimal(X).split(",")[1]) if "," in fmt_decimal(X) else 0
    den = 10**places
    num_ = int(X * den)
    g = gcd(num_, den)
    return number_task(
        f"Schreibe {fmt_decimal(X)} als vollständig gekürzten Bruch.", X,
        [f"{fmt_decimal(X)} hat {places} Nachkommastelle{'n' if places > 1 else ''}, also Nenner {den}.",
         "Kürze dann so weit wie möglich."],
        [f"{fmt_decimal(X)} = {fx(num_, den)}",
         f"Kürzen mit {g}: {fx(num_ // g, den // g)}" if g > 1 else "Der Bruch lässt sich nicht weiter kürzen."],
        f"fdz2:{X}", form="reduced", expr=fe(X))


# ------------------------------------------------------------------ Sachaufgaben

def _s_klasse(rng, level):
    n, d = _proper(rng, 3, 8)
    kids = d * rng.randint(3, 4)
    res = F(n, d) * kids
    who, _ = person(rng)
    return number_task(
        f"In {genitive(who)} Klasse sind {kids} Kinder. {fx(n, d)} davon kommen mit dem Fahrrad. Wie viele Kinder sind das?",
        res, [f"Berechne {fx(n, d)} von {kids}.", f"{fx(1, d)} von {kids} ist {kids} : {d} = {kids // d}."],
        [f"{fx(1, d)} von {kids} = {kids // d}", f"{fx(n, d)} von {kids} = {kids // d} · {n} = {res}"],
        f"fsa:kl:{n}/{d}*{kids}", unit="Kinder", expr=f"F({n},{d})*{kids}")


def _s_geld(rng, level):
    n, d = _proper(rng, 2, 5)
    money = d * rng.randint(2, 6) * (1 if level < 3 else 5)
    spent = F(n, d) * money
    rest = money - spent
    who, pr = person(rng)
    return number_task(
        f"{who} hat {money} € Taschengeld. {pr.capitalize()} gibt {fx(n, d)} davon für ein Buch aus. "
        f"Wie viel Euro hat {pr} noch?",
        rest, [f"Berechne zuerst, wie viel {fx(n, d)} von {money} € sind.", "Ziehe das dann vom Taschengeld ab."],
        [f"{fx(n, d)} von {money} € = {num(spent)} €", f"{money} € − {num(spent)} € = {num(rest)} €"],
        f"fsa:geld:{n}/{d}*{money}", unit="€", expr=f"{money}-F({n},{d})*{money}")


def _s_kuchen(rng, level):
    while True:
        a, b = _proper(rng, 2, 6), _proper(rng, 2, 6)
        A, B = F(*a), F(*b)
        if A + B < 1 and a[1] != b[1]:
            break
    rest = 1 - A - B
    m = lcm(a[1], b[1])
    who, _ = person(rng)
    return number_task(
        f"Von einem Kuchen isst Oma {fx(*a)} und {who} {fx(*b)}. Welcher Bruchteil des Kuchens ist noch übrig?",
        rest, ["Rechne zuerst aus, wie viel zusammen gegessen wurde.", "Der ganze Kuchen ist 1. Ziehe das Gegessene davon ab."],
        [f"Zusammen: {fx(*a)} + {fx(*b)} = {fx(a[0] * (m // a[1]) + b[0] * (m // b[1]), m)}",
         f"Übrig: 1 − {fm(A + B)} = {fm(rest)}"],
        f"fsa:ku:{a}+{b}", expr=f"1-{fe(A)}-{fe(B)}")


def _s_strecke(rng, level):
    n, d = _proper(rng, 2, 5)
    km = F(rng.randint(2, 9) * d, rng.choice([1, 2]))
    while (km * F(n, d)).denominator not in (1, 2, 4, 5, 10):
        km = F(rng.randint(2, 9) * d)
    res = km * F(n, d)
    who, _ = person(rng)
    return number_task(
        f"Der Schulweg ist {num(km) if km.denominator == 1 else fmt_decimal(km)} km lang. "
        f"{who} ist schon {fx(n, d)} des Weges gelaufen. Wie viele Kilometer sind das?",
        res, [f"Berechne {fx(n, d)} von {num(km) if km.denominator == 1 else fmt_decimal(km)} km.",
              "Teile durch den Nenner und nimm mit dem Zähler mal."],
        [f"{fx(n, d)} · {num(km) if km.denominator == 1 else fmt_decimal(km)} km = {fmt_decimal(res)} km"],
        f"fsa:st:{n}/{d}*{km}", unit="km", expr=f"F({n},{d})*{fe(km)}")


@generator("frac.sach", T, "Sachaufgaben", "Sachaufgaben mit Brüchen", "Bruchteile im Alltag")
def sach(rng, level):
    if level == 1:
        return _s_klasse(rng, level)
    if level == 2:
        return rng.choice([_s_klasse, _s_geld, _s_kuchen])(rng, level)
    return rng.choice([_s_geld, _s_kuchen, _s_strecke])(rng, level)
