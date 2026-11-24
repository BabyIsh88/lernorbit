"""Generatoren: Teilbarkeit, Flächen und Volumen (Klasse 5–6), Zuordnungen und rationale Zahlen (Klasse 7)."""

from __future__ import annotations

from math import gcd

from .build import dec_expr, number_task, set_task
from .numbers import F, eur, num, paren, person
from .registry import generator

TB = "teilbarkeit"
FL = "flaechen"
ZU = "zuordnungen"
RA = "rationale"


# ---------------------------------------------------------------- Teilbarkeit


def _lcm(a: int, b: int) -> int:
    return a * b // gcd(a, b)


def _divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


@generator("teil.teiler", TB, "Teiler", "Alle Teiler einer Zahl", "Teilermenge angeben")
def teiler(rng, level):
    pool = {1: range(6, 61), 2: range(30, 121), 3: range(72, 241)}[level]
    n = rng.choice([x for x in pool if 3 <= len(_divisors(x)) <= (8 if level < 3 else 12)])
    ds = _divisors(n)
    pairs = [f"{d} · {n // d}" for d in ds if d * d <= n]
    hints = ["Suche Paare von Zahlen, deren Produkt die Zahl ergibt.",
             f"Fang bei 1 · {n} an und probiere dann 2, 3, 4, …"]
    steps = [f"Teilerpaare: {', '.join(pairs)}", f"Teiler von {n}: {', '.join(str(d) for d in ds)}"]
    return set_task(f"Gib alle Teiler von {n} an. Trenne sie mit einem Strichpunkt (;).", ds, hints, steps, f"t:{n}")


@generator("teil.ggt", TB, "ggT", "Größter gemeinsamer Teiler", "ggT von zwei Zahlen")
def ggt(rng, level):
    g = rng.randint(2, 6) if level == 1 else rng.randint(3, 12) if level == 2 else rng.randint(4, 18)
    hi = {1: 6, 2: 9, 3: 12}[level]
    while True:
        x, y = rng.randint(1, hi), rng.randint(1, hi)
        if x != y and gcd(x, y) == 1:
            break
    a, b = g * x, g * y
    hints = ["Schreibe die Teiler beider Zahlen auf und suche den größten, der in beiden vorkommt.",
             f"Teiler von {a}: {', '.join(str(d) for d in _divisors(a))}"]
    common = [d for d in _divisors(a) if b % d == 0]
    steps = [f"Teiler von {a}: {', '.join(str(d) for d in _divisors(a))}",
             f"Teiler von {b}: {', '.join(str(d) for d in _divisors(b))}",
             f"Gemeinsame Teiler: {', '.join(str(d) for d in common)}. Der größte ist {g}."]
    return number_task(f"Bestimme den ggT von {a} und {b}.", g, hints, steps, f"g:{a}:{b}", form="integer")


@generator("teil.kgv", TB, "kgV", "Kleinstes gemeinsames Vielfaches", "kgV von zwei Zahlen")
def kgv(rng, level):
    hi = {1: 13, 2: 20, 3: 30}[level]
    while True:
        a, b = rng.randint(2, hi), rng.randint(2, hi)
        if a != b and (level == 1 or (a % b and b % a)):
            break
    k = _lcm(a, b)
    big, small = max(a, b), min(a, b)  # Vielfache der größeren Zahl: kürzere Liste
    mult = [str(big * i) for i in range(1, k // big + 1)]
    hints = [f"Schreibe die Vielfachen von {big} auf und prüfe, welches auch durch {small} teilbar ist.",
             f"Vielfache von {big}: {', '.join(mult[:6])}, …"]
    steps = [f"Vielfache von {big}: {', '.join(mult)}",
             f"{k} ist das erste Vielfache von {big}, das auch durch {small} teilbar ist."]
    return number_task(f"Bestimme das kgV von {a} und {b}.", k, hints, steps, f"k:{a}:{b}", form="integer")


# ---------------------------------------------------------------- Flächen und Volumen


@generator("fl.rechteck", FL, "Rechteck und Quadrat", "Fläche und Umfang von Rechtecken",
           "Flächeninhalt, Umfang oder fehlende Seite")
def rechteck(rng, level):
    if level == 1:
        a, b = rng.randint(2, 15), rng.randint(2, 15)
    elif level == 2:
        a, b = rng.randint(6, 40), rng.randint(3, 25)
    else:
        a, b = F(rng.randint(12, 95), 10), F(rng.randint(5, 60), 10)
    a, b = F(a), F(b)
    if b > a:  # „11 cm lang und 15 cm breit“ wirkt verdreht: die Länge ist die längere Seite
        a, b = b, a
    kind = rng.choice(["fläche", "umfang"] if level == 1 else ["fläche", "umfang", "seite"])
    if kind == "fläche":
        return number_task(f"Ein Rechteck ist {num(a)} cm lang und {num(b)} cm breit. Berechne den Flächeninhalt.",
                           a * b, ["Flächeninhalt = Länge · Breite"], [f"A = {num(a)} cm · {num(b)} cm = {num(a * b)} cm²"],
                           f"rf:{a}:{b}", expr=dec_expr(a * b), unit="cm²")
    if kind == "umfang":
        u = 2 * (a + b)
        return number_task(f"Ein Rechteck ist {num(a)} cm lang und {num(b)} cm breit. Berechne den Umfang.",
                           u, ["Umfang = alle vier Seiten zusammen", "u = 2 · (Länge + Breite)"],
                           [f"u = 2 · ({num(a)} + {num(b)}) cm = 2 · {num(a + b)} cm = {num(u)} cm"],
                           f"ru:{a}:{b}", expr=dec_expr(u), unit="cm")
    return number_task(f"Ein Rechteck hat den Flächeninhalt {num(a * b)} cm² und ist {num(a)} cm lang. Wie breit ist es?",
                       b, ["Flächeninhalt = Länge · Breite, also Breite = Flächeninhalt : Länge"],
                       [f"b = {num(a * b)} cm² : {num(a)} cm = {num(b)} cm"], f"rs:{a}:{b}", expr=dec_expr(b), unit="cm")


@generator("fl.dreieck", FL, "Dreieck und Parallelogramm", "Flächen von Dreieck und Parallelogramm",
           "Grundseite mal Höhe")
def dreieck(rng, level):
    shape = rng.choice(["Dreieck", "Parallelogramm"])
    if level == 1:
        g, h = rng.randint(2, 12) * 2, rng.randint(2, 12)
    elif level == 2:
        g, h = rng.randint(5, 30), rng.randint(4, 25)
    else:
        g, h = F(rng.randint(25, 120), 10), F(rng.randint(15, 80), 10)
    g, h = F(g), F(h)
    a = g * h / 2 if shape == "Dreieck" else g * h
    formula = "A = g · h : 2" if shape == "Dreieck" else "A = g · h"
    calc = f"{num(g)} · {num(h)} : 2" if shape == "Dreieck" else f"{num(g)} · {num(h)}"
    hints = [f"Beim {shape} gilt {formula}.",
             "Die Höhe steht senkrecht auf der Grundseite."]
    return number_task(f"Ein {shape} hat die Grundseite g = {num(g)} cm und die Höhe h = {num(h)} cm. "
                       "Berechne den Flächeninhalt.", a, hints, [f"A = {calc} = {num(a)} cm²"],
                       f"d:{shape}:{g}:{h}", expr=dec_expr(a), unit="cm²")


@generator("fl.quader", FL, "Quader und Würfel", "Volumen und Oberfläche von Quadern",
           "Volumen, Oberfläche oder fehlende Kante")
def quader(rng, level):
    hi = {1: 8, 2: 15, 3: 25}[level]
    a, b, c = (F(rng.randint(2, hi)) for _ in range(3))
    kind = "volumen" if level == 1 else rng.choice(["volumen", "oberfläche"] if level == 2 else ["oberfläche", "kante"])
    dims = f"{num(a)} cm lang, {num(b)} cm breit und {num(c)} cm hoch"
    if kind == "volumen":
        v = a * b * c
        return number_task(f"Ein Quader ist {dims}. Berechne das Volumen.", v,
                           ["Volumen = Länge · Breite · Höhe"], [f"V = {num(a)} · {num(b)} · {num(c)} cm³ = {num(v)} cm³"],
                           f"qv:{a}:{b}:{c}", expr=dec_expr(v), unit="cm³")
    if kind == "oberfläche":
        o = 2 * (a * b + a * c + b * c)
        return number_task(f"Ein Quader ist {dims}. Berechne die Oberfläche.", o,
                           ["Ein Quader hat 6 Flächen, je zwei gegenüberliegende sind gleich groß.",
                            "O = 2 · (Länge · Breite + Länge · Höhe + Breite · Höhe)"],
                           [f"Boden und Deckel: {num(a)} · {num(b)} = {num(a * b)} cm²",
                            f"Vorne und hinten: {num(a)} · {num(c)} = {num(a * c)} cm²",
                            f"Links und rechts: {num(b)} · {num(c)} = {num(b * c)} cm²",
                            f"O = 2 · ({num(a * b)} + {num(a * c)} + {num(b * c)}) cm² = {num(o)} cm²"],
                           f"qo:{a}:{b}:{c}", expr=dec_expr(o), unit="cm²")
    v = a * b * c
    return number_task(f"Ein Quader hat das Volumen {num(v)} cm³. Er ist {num(a)} cm lang und {num(b)} cm breit. "
                       "Wie hoch ist er?", c, ["Volumen = Länge · Breite · Höhe", "Höhe = Volumen : (Länge · Breite)"],
                       [f"Grundfläche: {num(a)} · {num(b)} = {num(a * b)} cm²", f"h = {num(v)} : {num(a * b)} = {num(c)} cm"],
                       f"qk:{a}:{b}:{c}", expr=dec_expr(c), unit="cm")


# ---------------------------------------------------------------- Zuordnungen

# (Ware, Einheit Mehrzahl, Einheit Einzahl); ohne Einheit wird die Ware selbst gezählt („3 Hefte“, „1 Heft“)
GOODS = [("Äpfel", "kg", "kg"), ("Hefte", None, "Heft"), ("Benzin", "Liter", "Liter"), ("Stoff", "m", "m"),
         ("Kekse", "Packungen", "Packung"), ("Saft", "Flaschen", "Flasche"), ("Tomaten", "kg", "kg"),
         ("Brötchen", None, "Brötchen"), ("Stifte", None, "Stift"), ("Kabel", "m", "m"),
         ("Farbe", "Eimer", "Eimer"), ("Joghurt", "Becher", "Becher"), ("Eintrittskarten", None, "Eintrittskarte"),
         ("Briefmarken", None, "Briefmarke")]
# Realistische Preise je Einheit in € (von, bis): kein Becher Joghurt für 4 €, kein Eimer Farbe für 1 €
PRICE_RANGE = {"Äpfel": (1, 5), "Hefte": (1, 4), "Benzin": (1, 2.5), "Stoff": (2, 20), "Kekse": (1, 4),
               "Saft": (1, 5), "Tomaten": (1, 6), "Brötchen": (0.25, 1), "Stifte": (0.5, 4), "Kabel": (1, 10),
               "Farbe": (5, 60), "Joghurt": (0.3, 2), "Eintrittskarten": (3, 20), "Briefmarken": (0.5, 2)}


def _menge(n, good) -> str:
    """Ganze Mengenangabe wie „6 m Stoff“, „4 Packungen Kekse“, „3 Hefte“, „1 Heft“."""
    name, many, one = good
    if many is None:
        return f"{n} {name if n != 1 else one}"
    return f"{n} {many if n != 1 else one} {name}"


@generator("zuord.prop", ZU, "Proportional (Dreisatz)", "Proportionale Zuordnung",
           "Je mehr, desto mehr: Dreisatz")
def proportional(rng, level):
    cur = "€"
    if level == 1:
        price = F(rng.randint(1, 9))
        a = rng.randint(2, 6)
        b = a * rng.randint(2, 4)
    elif level == 2:
        price = F(rng.randint(5, 40), 10) if rng.random() < .5 else F(rng.randint(2, 12))
        a, b = rng.sample(range(2, 13), 2)
    else:
        price = F(rng.randint(11, 99), 20)
        a, b = rng.sample(range(3, 25), 2)
    fits = [g for g in GOODS if PRICE_RANGE[g[0]][0] <= price <= PRICE_RANGE[g[0]][1]]
    good = rng.choice(fits or GOODS)
    pa, pb = price * a, price * b
    hints = [f"Rechne zuerst aus, was {_menge(1, good)} kostet.", "Proportional heißt: doppelt so viel kostet doppelt so viel."]
    steps = [f"{_menge(a, good)} kosten {eur(pa)} {cur}.", f"{_menge(1, good)} kostet {eur(pa)} {cur} : {a} = {eur(price)} {cur}.",
             f"{_menge(b, good)} kosten {b} · {eur(price)} {cur} = {eur(pb)} {cur}."]
    return number_task(f"{_menge(a, good)} kosten {eur(pa)} {cur}. Wie viel kosten {_menge(b, good)}?", pb,
                       hints, steps, f"zp:{good[0]}:{price}:{a}:{b}", expr=dec_expr(pb), unit=cur)


@generator("zuord.anti", ZU, "Antiproportional", "Antiproportionale Zuordnung",
           "Je mehr, desto weniger: Dreisatz")
def antiproportional(rng, level):
    if level == 1:
        total = rng.choice([12, 24, 36, 48, 60])
    elif level == 2:
        total = rng.choice([24, 30, 36, 40, 48, 60, 72, 84, 90, 120])
    else:
        total = rng.choice([60, 72, 90, 120, 144, 168, 180, 240, 360])
    ds = [d for d in _divisors(total) if 2 <= d <= 20 and total // d >= 2]
    a, b = rng.sample(ds, 2)
    kind = rng.choice(["maler", "vorrat", "fahrt", "pumpen", "bagger", "busmiete", "kisten", "lesen"])
    if kind == "fahrt" and (max(a, b) > 13 or total > 90):  # sonst 1800 km mit 200 km/h
        kind = "pumpen"
    x = total // a
    ans = F(total, b)
    if kind == "maler":
        t = (f"{a} Personen streichen einen Zaun in {x} Stunden. Wie lange brauchen {b} Personen, "
             "wenn alle gleich schnell arbeiten?")
        unit = "Stunden"
        first = f"1 Person bräuchte {a} · {x} Stunden = {total} Stunden."
        second = f"{b} Personen brauchen {total} Stunden : {b} = {num(ans)} Stunden."
    elif kind == "vorrat":
        t = f"Ein Futtervorrat reicht für {a} Tiere {x} Tage. Wie viele Tage reicht er für {b} Tiere?"
        unit = "Tage"
        first = f"Für 1 Tier würde er {a} · {x} Tage = {total} Tage reichen."
        second = f"Für {b} Tiere reicht er {total} Tage : {b} = {num(ans)} Tage."
    elif kind == "fahrt":
        t = f"Bei {a * 10} km/h dauert eine Fahrt {x} Stunden. Wie lange dauert sie bei {b * 10} km/h?"
        unit = "Stunden"
        first = f"Die Strecke ist {a * 10} km/h · {x} h = {total * 10} km lang."
        second = f"{total * 10} km : {b * 10} km/h = {num(ans)} Stunden"
    elif kind == "pumpen":
        t = f"{a} gleich starke Pumpen füllen ein Schwimmbecken in {x} Stunden. Wie lange brauchen {b} Pumpen?"
        unit = "Stunden"
        first = f"1 Pumpe bräuchte {a} · {x} Stunden = {total} Stunden."
        second = f"{b} Pumpen brauchen {total} Stunden : {b} = {num(ans)} Stunden."
    elif kind == "bagger":
        t = f"{a} Bagger heben eine Baugrube in {x} Tagen aus. Wie viele Tage brauchen {b} gleiche Bagger?"
        unit = "Tage"
        first = f"1 Bagger bräuchte {a} · {x} Tage = {total} Tage."
        second = f"{b} Bagger brauchen {total} Tage : {b} = {num(ans)} Tage."
    elif kind == "busmiete":
        t = (f"Die Miete für einen Ausflugsbus wird gerecht auf alle Mitfahrenden aufgeteilt. "
             f"Fahren {a} Personen mit, zahlt jede {x * 10} €. Wie viel zahlt jede Person, wenn {b} Personen mitfahren?")
        unit = "€"
        first = f"Der Bus kostet {a} · {x * 10} € = {total * 10} €."
        ans = ans * 10
        second = f"{total * 10} € : {b} = {num(ans)} €"
    elif kind == "kisten":
        t = (f"Äpfel werden verpackt. Mit {a} kg pro Kiste braucht man {x} Kisten. "
             f"Wie viele Kisten braucht man mit {b} kg pro Kiste?")
        unit = "Kisten"
        first = f"Es sind {a} kg · {x} = {total} kg Äpfel."
        second = f"{total} kg : {b} kg = {num(ans)} Kisten"
    else:
        who, pr = person(rng)
        t = (f"Liest {who} jeden Tag {a} Seiten, ist {pr} mit einem Buch nach {x} Tagen fertig. "
             f"Wie viele Tage braucht {pr} bei {b} Seiten am Tag?")
        unit = "Tage"
        first = f"Das Buch hat {a} Seiten · {x} = {total} Seiten."
        second = f"{total} Seiten : {b} Seiten = {num(ans)} Tage"
    hints = ["Antiproportional heißt: Verdoppelt sich das eine, halbiert sich das andere.",
             "Rechne zuerst das Gesamte aus, das immer gleich bleibt (zum Beispiel die ganze Arbeit oder die ganze Strecke)."]
    return number_task(t, ans, hints, [first, second], f"za:{kind}:{total}:{a}:{b}", expr=dec_expr(ans), unit=unit)


@generator("zuord.tabelle", ZU, "Wertetabelle", "Wertetabelle ergänzen",
           "Proportional oder antiproportional ergänzen")
def tabelle(rng, level):
    anti = rng.random() < (0 if level == 1 else .5)
    if anti:
        k = rng.choice([24, 36, 48, 60, 72, 120] if level == 2 else [60, 90, 120, 144, 180, 240, 360])
        xs = rng.sample([d for d in _divisors(k) if 2 <= d <= 30], 3)
        ys = [F(k, x) for x in xs]
        rule = "antiproportional"
    else:
        f = F(rng.randint(2, 9)) if level == 1 else F(rng.randint(3, 40), rng.choice([2, 4, 5, 10]))
        xs = sorted(rng.sample(range(1, 13 if level < 3 else 25), 3))
        ys = [f * x for x in xs]
        rule = "proportional"
    cells = " | ".join(f"x = {xs[i]} → y = {num(ys[i]) if i < 2 else '?'}" for i in range(3))
    hint = ("Bei proportionalen Zuordnungen ist der Quotient y : x immer gleich."
            if rule == "proportional" else "Bei antiproportionalen Zuordnungen ist das Produkt x · y immer gleich.")
    step = (f"y : x = {num(ys[0])} : {xs[0]} = {num(ys[0] / xs[0])}, also y = {xs[2]} · {num(ys[0] / xs[0])} = {num(ys[2])}"
            if rule == "proportional" else
            f"x · y = {xs[0]} · {num(ys[0])} = {num(xs[0] * ys[0])}, also y = {num(xs[0] * ys[0])} : {xs[2]} = {num(ys[2])}")
    return number_task(f"Die Zuordnung ist {rule}. Ergänze den fehlenden Wert: {cells}", ys[2],
                       [hint], [step], f"zt:{rule}:{xs}:{ys[0]}", expr=dec_expr(ys[2]))


# ---------------------------------------------------------------- Rationale Zahlen


def _rat(rng, level):
    if level == 1:
        return F(rng.randint(-20, 20))
    if level == 2:
        return F(rng.randint(-99, 99))
    return F(rng.randint(-150, 150), 10)


@generator("rat.addsub", RA, "Addieren und Subtrahieren", "Plus und Minus mit negativen Zahlen",
           "Rechnen mit Vorzeichen")
def addsub(rng, level):
    while True:
        a, b = _rat(rng, level), _rat(rng, level)
        if (a < 0 or b < 0) and a and b:
            break
    op = rng.choice(["+", "−"])
    res = a + b if op == "+" else a - b
    hints = ["Minus eine negative Zahl ist dasselbe wie plus die positive Zahl.",
             "Stell dir eine Zahlengerade vor: plus heißt nach rechts, minus nach links."]
    if op == "−" and b < 0:
        step = f"{paren(a)} − {paren(b)} = {paren(a)} + {num(-b)} = {num(res)}"
    elif op == "+" and b < 0:
        step = f"{paren(a)} + {paren(b)} = {paren(a)} − {num(-b)} = {num(res)}"
    else:
        step = f"{paren(a)} {op} {paren(b)} = {num(res)}"
    t = number_task(f"Berechne {paren(a)} {op} {paren(b)}.", res, hints, [step],
                    f"ra:{a}:{op}:{b}", expr=dec_expr(res))
    if a.denominator == 1 and abs(a) <= 20 and abs(res) <= 20:
        lo, hi = min(-10, int(a) - 2, int(res) - 2), max(10, int(a) + 2, int(res) + 2)
        t.visual = {"kind": "numberline", "min": lo, "max": hi, "points": [{"x": int(a), "label": "Start"}]}
    return t


@generator("rat.gemischt", RA, "Rechenregeln", "Gemischte Aufgaben mit Vorzeichen",
           "Punkt vor Strich und Klammern mit negativen Zahlen")
def gemischt(rng, level):
    hi = {1: 9, 2: 15, 3: 25}[level]

    def z():
        v = 0
        while not v:
            v = rng.randint(-hi, hi)
        return F(v)
    a, b, c = z(), z(), z()
    form = rng.choice(["a+b*c", "(a+b)*c"] if level < 3 else ["a+b*c", "(a+b)*c", "a-(b-c)"])
    while form != "a-(b-c)" and (abs(c) == 1 or (form == "a+b*c" and abs(b) == 1)):  # „· 1“ wäre zu leicht
        b, c = z(), z()
    if form == "a+b*c":
        res = a + b * c
        p = f"{num(a)} + {paren(b)} · {paren(c)}"
        steps = [f"Punkt vor Strich: {paren(b)} · {paren(c)} = {num(b * c)}", f"{num(a)} + {paren(b * c)} = {num(res)}"]
    elif form == "(a+b)*c":
        res = (a + b) * c
        p = f"({num(a)} + {paren(b)}) · {paren(c)}"
        steps = [f"Klammer zuerst: {num(a)} + {paren(b)} = {num(a + b)}", f"{paren(a + b)} · {paren(c)} = {num(res)}"]
    else:
        res = a - (b - c)
        p = f"{num(a)} − ({num(b)} − {paren(c)})"
        steps = [f"Klammer zuerst: {num(b)} − {paren(c)} = {num(b - c)}", f"{num(a)} − {paren(b - c)} = {num(res)}"]
    hints = ["Klammern zuerst, dann Punkt vor Strich.", "Minus mal minus ergibt plus, minus mal plus ergibt minus."]
    return number_task(f"Berechne {p}.", res, hints, steps, f"rg:{form}:{a}:{b}:{c}", expr=dec_expr(res))
