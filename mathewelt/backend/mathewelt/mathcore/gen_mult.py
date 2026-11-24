"""Generatoren: Multiplikation."""

from __future__ import annotations

from .build import dec_expr, number_task
from .numbers import F, decimal_places, eur, num, paren, person
from .registry import generator
from .written import written_mult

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
        a, b = rng.randint(11, 20), rng.randint(3, 12)
    p = a * b
    # Zerlegt wird der größere Faktor: ab 11 in Zehner + Einer, 6 bis 9 in 5 + Rest
    # (Kernaufgaben), kleine Zahlen in zwei Hälften
    split, other = (a, b) if level == 3 else (max(a, b), min(a, b))
    if split >= 11:
        p1, p2 = split // 10 * 10, split % 10
    elif split >= 6 and split != 10:
        p1, p2 = 5, split - 5
    else:
        p1, p2 = split // 2, split - split // 2
    if rng.random() < 0.5:
        a, b = b, a
    # Teilrechnungen in derselben Reihenfolge wie die Aufgabe (keine vertauschten Faktoren)
    first = split == a

    def part(q):
        return f"{q} · {other}" if first else f"{other} · {q}"

    hints = [f"Zerlege {split} in {p1} + {p2}.", f"Rechne {part(p1)} und {part(p2)} getrennt und addiere."]
    steps = [f"Zerlege {split} = {p1} + {p2}.", f"{part(p1)} = {p1 * other}", f"{part(p2)} = {p2 * other}",
             f"{p1 * other} + {p2 * other} = {p}"]
    if 10 in (a, b) and level < 3:
        hints = ["Mal 10: Hänge an die andere Zahl eine Null an."]
        steps = [f"Mal 10 heißt: eine Null anhängen.", f"{a} · {b} = {p}"]
    t = number_task(f"Berechne {num(a)} · {num(b)}", p, hints, steps,
                    f"m1x:{min(a, b)}*{max(a, b)}", expr=f"F({a})*F({b})")
    if level == 1:
        t.visual = {"kind": "dots", "rows": a, "cols": b}
    return t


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
    nullen = "einer Null" if z == 1 else f"{z} Nullen"
    hints = [f"Rechne zuerst ohne die Nullen: {ca} · {cb}.",
             "Hänge danach die Null an." if z == 1 else f"Hänge danach die {z} Nullen an."]
    steps = [f"Ohne Nullen: {ca} · {cb} = {ca * cb}",
             f"Nullen zählen: {za} + {zb} = {z}",
             f"{ca * cb} mit {nullen}: {num(p)}"]
    return number_task(f"Berechne {num(a)} · {num(b)}", p, hints, steps,
                       f"mgr:{min(a, b)}*{max(a, b)}", expr=f"F({a})*F({b})")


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
    if b < 10:
        hints = [f"Rechne {num(a)} · {b} von rechts nach links: erst die Einer, dann die Zehner, dann die Hunderter.",
                 "Was über 9 hinausgeht, merkst du dir als Übertrag und zählst es bei der nächsten Stelle dazu."]
    else:
        hints = [f"Beginne mit der ersten Ziffer von {num(b)} und multipliziere {num(a)} damit. "
                 "Die letzte Ziffer dieser Zeile steht genau unter dieser Ziffer.",
                 "Für jede weitere Ziffer rückst du eine Stelle nach rechts. Am Ende addierst du alle Zeilen."]
    grid, steps = written_mult(a, b)
    t = number_task(f"Rechne schriftlich: {num(a)} · {num(b)}", p, hints, steps, f"msc:{a}*{b}",
                    expr=f"F({a})*F({b})")
    t.written = grid
    return t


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
             f"Komma setzen: {num(p, pa + pb)}" + (f" = {num(p)}" if num(p, pa + pb) != num(p) else "")]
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
        while (price * 100) % 5 or price.denominator == 1:  # glatte Preise wie 1 € wären zu leicht
            price += F(1, 100)
    total = price * n
    who, pr = person(rng)
    # Ein Heft für 8,65 € gibt es nicht: teurere Preise gehören zu einem Taschenbuch
    one, many = ("Ein Heft", "Hefte") if price < 4 else ("Ein Taschenbuch", "Taschenbücher")  # Dativ: + „n“
    return number_task(
        f"{one} kostet {eur(price)} €. "
        f"{who} kauft {n} {many}. Wie viel muss {pr} bezahlen?",
        total,
        ["Gleich viele gleiche Dinge: Das ist eine Malaufgabe.",
         f"Rechne Preis · Anzahl: {num(price, 2 if price.denominator != 1 else None)} · {n}."],
        [f"Gesucht: Preis von {n} {many}n", f"{eur(price)} € · {n} = {eur(total)} €"],
        f"msa:hefte:{price}*{n}", unit="€", expr=f"{dec_expr(price)}*F({n})")


def _sach_kino(rng, level):
    kinder = rng.randint(2, 5) if level < 3 else rng.randint(3, 6)
    karte = F(rng.choice([650, 700, 750, 800, 850, 900]), 100)
    if level == 1:
        karte = F(rng.randint(5, 9))
        total = karte * kinder
        return number_task(
            f"Eine Kinokarte kostet {eur(karte)} €. {kinder} Kinder gehen ins Kino. Wie viel kosten alle Karten zusammen?",
            total, ["Jedes Kind braucht eine Karte.", f"Rechne {num(karte)} · {kinder}."],
            [f"{eur(karte)} € · {kinder} = {eur(total)} €"], f"msa:kino1:{karte}*{kinder}",
            unit="€", expr=f"{dec_expr(karte)}*F({kinder})")
    pop = F(rng.choice([250, 300, 350, 400, 450]), 100)
    if level == 2:
        total = karte * kinder
        return number_task(
            f"Eine Kinokarte kostet {eur(karte)} €. {kinder} Kinder gehen ins Kino. Wie viel kosten alle Karten zusammen?",
            total, ["Jedes Kind braucht eine Karte.", f"Rechne {num(karte, 2)} · {kinder}."],
            [f"{eur(karte)} € · {kinder} = {eur(total)} €"], f"msa:kino2:{karte}*{kinder}",
            unit="€", expr=f"{dec_expr(karte)}*F({kinder})")
    total = (karte + pop) * kinder
    return number_task(
        f"Eine Kinokarte kostet {eur(karte)} €, eine Tüte Popcorn {eur(pop)} €. "
        f"{kinder} Kinder kaufen jeweils eine Karte und eine Tüte Popcorn. Wie viel bezahlen sie zusammen?",
        total,
        ["Rechne zuerst aus, was ein Kind bezahlt.", f"Ein Kind: {eur(karte)} € + {eur(pop)} €. Dann mal {kinder}."],
        [f"Ein Kind: {eur(karte)} € + {eur(pop)} € = {eur(karte + pop)} €",
         f"{kinder} Kinder: {eur(karte + pop)} € · {kinder} = {eur(total)} €"],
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
        prompt = f"Ein Garten ist {a} m lang und {b} m breit. Wie groß ist seine Fläche?"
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


def _sach_zug(rng, level):
    w = rng.randint(3, 6) if level == 1 else rng.randint(4, 9) if level == 2 else rng.randint(8, 14)
    s = rng.choice([20, 30, 40, 50]) if level == 1 else rng.randint(48, 96) if level == 2 else rng.randint(56, 124)
    total = w * s
    return number_task(
        f"Ein Zug hat {w} Wagen. In jeden Wagen passen {s} Fahrgäste. Wie viele Fahrgäste passen in den ganzen Zug?",
        total, ["Jeder Wagen hat gleich viele Plätze.", f"Rechne {s} · {w}."],
        [f"{s} · {w} = {num(total)}"], f"msa:zug:{s}*{w}", unit="Fahrgäste", expr=f"F({s})*F({w})")


def _sach_taschengeld(rng, level):
    weeks = rng.randint(3, 8) if level < 3 else rng.randint(6, 15)
    per = F(rng.randint(3, 9)) if level == 1 else F(rng.randint(250, 950), 100)
    while per.denominator != 1 and (per * 100) % 50:
        per += F(1, 100)
    total = per * weeks
    who, _ = person(rng)
    return number_task(
        f"{who} bekommt jede Woche {eur(per)} € Taschengeld. Wie viel Euro sind das in {weeks} Wochen?",
        total, ["Jede Woche gibt es gleich viel.", f"Rechne {num(per, 2 if per.denominator != 1 else None)} · {weeks}."],
        [f"{eur(per)} € · {weeks} = {eur(total)} €"], f"msa:tg:{per}*{weeks}", unit="€",
        expr=f"{dec_expr(per)}*F({weeks})")


def _sach_wasser(rng, level):
    liter = rng.randint(3, 9) * 10 if level == 1 else rng.randint(95, 180) if level == 2 else rng.randint(110, 260)
    days = rng.randint(2, 7) if level == 1 else rng.choice([7, 14, 30, 31])
    total = liter * days
    if level == 1:
        who, _ = person(rng)
        prompt = f"{who} verbraucht beim Duschen jeden Tag {liter} Liter Wasser. Wie viele Liter sind das in {days} Tagen?"
    else:
        prompt = f"Eine Familie verbraucht jeden Tag {liter} Liter Wasser. Wie viele Liter sind das in {days} Tagen?"
    return number_task(
        prompt,
        total, ["Jeden Tag wird gleich viel verbraucht.", f"Rechne {liter} · {days}."],
        [f"{liter} Liter · {days} = {num(total)} Liter"], f"msa:wa:{liter}*{days}", unit="Liter",
        expr=f"F({liter})*F({days})")


def _sach_runden(rng, level):
    bahn = 400 if level < 3 else rng.choice([250, 300, 400])
    r = rng.randint(2, 6) if level == 1 else rng.randint(5, 12) if level == 2 else rng.randint(9, 25)
    total = bahn * r
    who, pr = person(rng)
    return number_task(
        f"Eine Laufbahn ist {bahn} m lang. {who} läuft {r} Runden. Wie viele Meter läuft {pr}?",
        total, ["Jede Runde ist gleich lang.", f"Rechne {bahn} · {r}."],
        [f"{bahn} m · {r} = {num(total)} m"], f"msa:lauf:{bahn}*{r}", unit="m", expr=f"F({bahn})*F({r})")


@generator("mult.sach", T, "Sachaufgaben", "Sachaufgaben zur Multiplikation",
           "Alltagsaufgaben mit Preisen, Flächen und Mengen")
def sach(rng, level):
    return rng.choice([_sach_hefte, _sach_kino, _sach_flaeche, _sach_kisten, _sach_zug, _sach_taschengeld,
                       _sach_wasser, _sach_runden])(rng, level)
