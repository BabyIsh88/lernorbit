"""Generatoren: Multiplikation."""

from __future__ import annotations

from .build import dec_expr, number_task
from .numbers import F, decimal_places, num, paren, person
from .registry import generator

T = "multiplikation"


def _dec(rng, lo: int, hi: int, places: int):
    """Zufällige Dezimalzahl mit genau ``places`` Nachkommastellen."""
    while True:
        n = rng.randint(lo, hi)
        if places and n % 10 == 0:
            continue
        return F(n, 10**places)


@generator("mult.einmaleins", T, "Einmaleins", "Einmaleins",
           "Kleines und großes Einmaleins, auch mit fehlendem Faktor")
def einmaleins(rng, level):
    if level == 1:
        a, b = rng.randint(2, 10), rng.randint(2, 10)
    elif level == 2:
        a, b = rng.randint(3, 12), rng.randint(3, 12)
        if rng.random() < 0.5:
            p = a * b
            b1 = b // 2
            return number_task(
                f"Welche Zahl fehlt? {num(a)} · ☐ = {num(p)}",
                b,
                [f"Frage dich: Wie oft passt {a} in {p}?", f"Rechne {p} : {a}."],
                [f"Gesucht ist die Zahl, die mit {a} malgenommen {p} ergibt.",
                 f"{p} : {a} = {b}", f"Probe: {a} · {b} = {p}"],
                f"m1x:{a}*?={p}", expr=f"F({p},{a})")
    else:
        a, b = rng.randint(11, 19), rng.randint(3, 9)
    p = a * b
    b1 = b // 2
    b2 = b - b1
    hints = [
        f"Zerlege eine Zahl: {a} · {b} = {a} · {b1} + {a} · {b2}." if b1 > 0 else f"Zähle {a} in {b}er-Schritten.",
        f"{a} · {b1} = {a * b1}. Jetzt noch {a} · {b2} dazurechnen.",
    ]
    steps = [f"{a} · {b1} = {a * b1}", f"{a} · {b2} = {a * b2}", f"{a * b1} + {a * b2} = {p}"]
    if level == 3:
        t, o = divmod(a, 10)
        hints = [f"Zerlege {a} in {t * 10} + {o}.", f"Rechne {t * 10} · {b} und {o} · {b} getrennt."]
        steps = [f"{t * 10} · {b} = {t * 10 * b}", f"{o} · {b} = {o * b}", f"{t * 10 * b} + {o * b} = {p}"]
    if rng.random() < 0.5:
        a, b = b, a
    return number_task(f"Berechne {num(a)} · {num(b)}", p, hints, steps,
                       f"m1x:{min(a, b)}*{max(a, b)}", expr=f"F({a})*F({b})")


@generator("mult.gross", T, "Große Zahlen", "Große Zahlen",
           "Kopfrechnen mit Zehnern, Hundertern und Tausendern")
def gross(rng, level):
    if level == 1:
        a, b = rng.randint(2, 9) * 10 ** rng.randint(1, 2), rng.randint(2, 9)
    elif level == 2:
        i, j = rng.randint(1, 3), rng.randint(1, 2)
        a, b = rng.randint(2, 9) * 10**i, rng.randint(2, 9) * 10**j
    else:
        a = rng.choice([12, 15, 25, 32, 45, 48, 64, 75]) * 10 ** rng.randint(1, 2)
        b = rng.randint(2, 9) * 10 ** rng.randint(1, 3)
    if rng.random() < 0.5:
        a, b = b, a
    p = a * b

    def strip(n):
        z = 0
        while n % 10 == 0:
            n //= 10
            z += 1
        return n, z

    ca, za = strip(a)
    cb, zb = strip(b)
    z = za + zb
    hints = [f"Rechne zuerst ohne die Nullen: {ca} · {cb}.",
             f"Hänge danach alle {z} Nullen an."]
    steps = [f"Ohne Nullen: {ca} · {cb} = {ca * cb}",
             f"Nullen zählen: {za} + {zb} = {z}",
             f"{ca * cb} mit {z} Nullen: {num(p)}"]
    return number_task(f"Berechne {num(a)} · {num(b)}", p, hints, steps,
                       f"mgr:{min(a, b)}*{max(a, b)}", expr=f"F({a})*F({b})")


def _written_mult_steps(a: int, b: int) -> list[str]:
    steps = [f"Schreibe {num(a)} · {num(b)} und multipliziere {num(a)} mit jeder Ziffer von {num(b)}."]
    digits = str(b)
    partials = []
    for idx, ch in enumerate(digits):
        d = int(ch)
        shift = len(digits) - idx - 1
        part = a * d * 10**shift
        partials.append(part)
        stelle = ["Einer", "Zehner", "Hunderter", "Tausender"][shift]
        steps.append(f"{num(a)} · {d} = {num(a * d)}"
                     + (f", um {shift} Stelle{'n' if shift > 1 else ''} nach links gerückt (wegen der {stelle})" if shift else ""))
    if len(partials) > 1:
        steps.append("Teilergebnisse addieren: " + " + ".join(num(p) for p in partials) + f" = {num(a * b)}")
    else:
        steps.append(f"Ergebnis: {num(a * b)}")
    return steps


@generator("mult.schriftlich", T, "Schriftlich", "Schriftliches Multiplizieren",
           "Mehrstellige Zahlen schriftlich malnehmen")
def schriftlich(rng, level):
    if level == 1:
        a, b = rng.randint(102, 989), rng.randint(3, 9)
    elif level == 2:
        a, b = rng.randint(102, 989), rng.randint(12, 98)
    else:
        if rng.random() < 0.5:
            a, b = rng.randint(1023, 9876), rng.randint(12, 98)
        else:
            a, b = rng.randint(102, 989), rng.randint(102, 989)
    if b % 10 == 0:
        b += 1
    p = a * b
    hints = [f"Beginne mit der letzten Ziffer von {num(b)} und multipliziere {num(a)} damit.",
             "Für die nächste Ziffer rückst du eine Stelle nach links. Am Ende addierst du alles."]
    return number_task(f"Rechne schriftlich: {num(a)} · {num(b)}", p, hints,
                       _written_mult_steps(a, b), f"msc:{a}*{b}", expr=f"F({a})*F({b})")


@generator("mult.dezimal", T, "Dezimalzahlen", "Multiplizieren mit Dezimalzahlen",
           "Kommazahlen malnehmen, Nachkommastellen zählen")
def dezimal(rng, level):
    if level == 1:
        a, b = _dec(rng, 1, 9, 1), F(rng.randint(2, 9))
    elif level == 2:
        if rng.random() < 0.5:
            a, b = _dec(rng, 11, 99, 1), _dec(rng, 2, 9, 1)
        else:
            a, b = _dec(rng, 101, 999, 2), F(rng.randint(2, 9))
    else:
        r = rng.random()
        if r < 0.4:
            a, b = _dec(rng, 101, 999, 2), _dec(rng, 11, 49, 1)
        elif r < 0.7:
            a, b = _dec(rng, 101, 9999, 2), F(rng.choice([10, 100, 1000]))
        else:
            a, b = _dec(rng, 11, 999, 1), F(1, rng.choice([10, 100]))
    if rng.random() < 0.5:
        a, b = b, a
    p = a * b
    pa, pb = decimal_places(a), decimal_places(b)
    ia, ib = int(a * 10**pa), int(b * 10**pb)
    hints = ["Rechne zuerst so, als gäbe es kein Komma.",
             f"Zähle dann die Nachkommastellen beider Zahlen zusammen: {pa} + {pb} = {pa + pb}."]
    steps = [f"Ohne Komma: {num(ia)} · {num(ib)} = {num(ia * ib)}",
             f"Nachkommastellen: {pa} + {pb} = {pa + pb}",
             f"Komma setzen: {num(p)}"]
    if b.denominator == 1 and b.numerator in (10, 100, 1000):
        k = len(str(b.numerator)) - 1
        hints = [f"Beim Malnehmen mit {num(b)} rückt das Komma um {k} Stelle{'n' if k > 1 else ''} nach rechts.",
                 "Fehlen Stellen, hängst du Nullen an."]
        steps = [f"Komma um {k} Stelle{'n' if k > 1 else ''} nach rechts: {num(a)} → {num(p)}"]
    return number_task(f"Berechne {num(a)} · {num(b)}", p, hints, steps,
                       f"mde:{a}*{b}", expr=f"{dec_expr(a)}*{dec_expr(b)}")


@generator("mult.negativ", T, "Negative Zahlen", "Multiplizieren mit negativen Zahlen",
           "Vorzeichenregeln beim Malnehmen")
def negativ(rng, level):
    if level == 1:
        a, b = rng.randint(2, 10), rng.randint(2, 10)
        if rng.random() < 0.5:
            a = -a
        else:
            b = -b
        factors = [a, b]
    elif level == 2:
        a, b = rng.randint(2, 15), rng.randint(2, 12)
        s = rng.choice([(-1, 1), (1, -1), (-1, -1)])
        factors = [a * s[0], b * s[1]]
    else:
        factors = [rng.randint(2, 9) * rng.choice([-1, 1]) for _ in range(3)]
        if all(f > 0 for f in factors):
            factors[rng.randrange(3)] *= -1
    p = 1
    for f in factors:
        p *= f
    neg = sum(1 for f in factors if f < 0)
    absprod = 1
    for f in factors:
        absprod *= abs(f)
    hints = ["Rechne zuerst ohne Vorzeichen.",
             "Zähle die Minuszeichen: gerade Anzahl ergibt plus, ungerade Anzahl ergibt minus."]
    steps = ["Ohne Vorzeichen: " + " · ".join(str(abs(f)) for f in factors) + f" = {absprod}",
             f"Anzahl der negativen Faktoren: {neg} ({'gerade' if neg % 2 == 0 else 'ungerade'})",
             f"Ergebnis: {num(p)}"]
    prompt = "Berechne " + " · ".join(paren(f) for f in factors)
    return number_task(prompt, p, hints, steps, "mng:" + "*".join(map(str, factors)),
                       expr="*".join(f"F({f})" for f in factors))


def _sach_hefte(rng, level):
    n = rng.randint(3, 9)
    if level == 1:
        price = F(rng.randint(2, 9))
    else:
        price = F(rng.randint(45, 395), 100) if level == 2 else F(rng.randint(105, 995), 100)
        while (price * 100) % 5:
            price += F(1, 100)
    total = price * n
    who, pr = person(rng)
    return number_task(
        f"Ein Heft kostet {num(price, 2 if price.denominator != 1 else None)} €. "
        f"{who} kauft {n} Hefte. Wie viel muss {pr} bezahlen?",
        total,
        ["Gleich viele gleiche Dinge: Das ist eine Malaufgabe.",
         f"Rechne Preis · Anzahl: {num(price, 2 if price.denominator != 1 else None)} · {n}."],
        [f"Gesucht: Preis von {n} Heften", f"{num(price, 2 if price.denominator != 1 else None)} € · {n} = {num(total, 2 if total.denominator != 1 else None)} €"],
        f"msa:hefte:{price}*{n}", unit="€", expr=f"{dec_expr(price)}*F({n})")


def _sach_kino(rng, level):
    kinder = rng.randint(2, 5) if level < 3 else rng.randint(3, 6)
    karte = F(rng.choice([650, 700, 750, 800, 850, 900]), 100)
    if level == 1:
        karte = F(rng.randint(5, 9))
        total = karte * kinder
        return number_task(
            f"Eine Kinokarte kostet {num(karte)} €. {kinder} Kinder gehen ins Kino. Wie viel kosten alle Karten zusammen?",
            total, ["Jedes Kind braucht eine Karte.", f"Rechne {num(karte)} · {kinder}."],
            [f"{num(karte)} € · {kinder} = {num(total)} €"], f"msa:kino1:{karte}*{kinder}",
            unit="€", expr=f"{dec_expr(karte)}*F({kinder})")
    pop = F(rng.choice([250, 300, 350, 400, 450]), 100)
    if level == 2:
        total = karte * kinder
        return number_task(
            f"Eine Kinokarte kostet {num(karte, 2)} €. {kinder} Kinder gehen ins Kino. Wie viel kosten alle Karten zusammen?",
            total, ["Jedes Kind braucht eine Karte.", f"Rechne {num(karte, 2)} · {kinder}."],
            [f"{num(karte, 2)} € · {kinder} = {num(total, 2)} €"], f"msa:kino2:{karte}*{kinder}",
            unit="€", expr=f"{dec_expr(karte)}*F({kinder})")
    total = (karte + pop) * kinder
    return number_task(
        f"Eine Kinokarte kostet {num(karte, 2)} €, eine Tüte Popcorn {num(pop, 2)} €. "
        f"{kinder} Kinder kaufen jeweils eine Karte und eine Tüte Popcorn. Wie viel bezahlen sie zusammen?",
        total,
        ["Rechne zuerst aus, was ein Kind bezahlt.", f"Ein Kind: {num(karte, 2)} € + {num(pop, 2)} €. Dann mal {kinder}."],
        [f"Ein Kind: {num(karte, 2)} € + {num(pop, 2)} € = {num(karte + pop, 2)} €",
         f"{kinder} Kinder: {num(karte + pop, 2)} € · {kinder} = {num(total, 2)} €"],
        f"msa:kino3:{karte}+{pop}*{kinder}", unit="€",
        expr=f"({dec_expr(karte)}+{dec_expr(pop)})*F({kinder})")


def _sach_flaeche(rng, level):
    if level == 1:
        a, b = rng.randint(3, 9), rng.randint(3, 9)
        unit = "m²"
        prompt = f"Ein Beet ist {a} m lang und {b} m breit. Wie groß ist seine Fläche?"
    elif level == 2:
        a, b = rng.randint(12, 35), rng.randint(6, 19)
        unit = "m²"
        prompt = f"Ein Klassenzimmer ist {a} m lang und {b} m breit. Wie groß ist die Fläche?"
    else:
        a, b = _dec(rng, 21, 89, 1), _dec(rng, 11, 49, 1)
        unit = "m²"
        prompt = f"Ein Zimmer ist {num(a)} m lang und {num(b)} m breit. Wie viele Quadratmeter Teppich braucht man?"
    area = F(a) * F(b)
    return number_task(prompt, area,
                       ["Die Fläche eines Rechtecks ist Länge mal Breite.", f"Rechne {num(a)} · {num(b)}."],
                       [f"Fläche = Länge · Breite", f"{num(a)} m · {num(b)} m = {num(area)} m²"],
                       f"msa:fl:{a}*{b}", unit=unit, expr=f"{dec_expr(F(a))}*{dec_expr(F(b))}")


def _sach_kisten(rng, level):
    if level == 1:
        k, n = rng.randint(3, 9), rng.randint(4, 12)
    elif level == 2:
        k, n = rng.randint(12, 48), rng.randint(6, 24)
    else:
        k, n = rng.randint(24, 144), rng.randint(15, 75)
    total = k * n
    return number_task(
        f"In eine Kiste passen {k} Äpfel. Wie viele Äpfel sind in {n} vollen Kisten?",
        total, ["Jede Kiste enthält gleich viele Äpfel.", f"Rechne {k} · {n}."],
        [f"{k} · {n} = {num(total)}"], f"msa:ki:{k}*{n}", unit="Äpfel", expr=f"F({k})*F({n})")


@generator("mult.sach", T, "Sachaufgaben", "Sachaufgaben zur Multiplikation",
           "Alltagsaufgaben mit Preisen, Flächen und Mengen")
def sach(rng, level):
    return rng.choice([_sach_hefte, _sach_kino, _sach_flaeche, _sach_kisten])(rng, level)
