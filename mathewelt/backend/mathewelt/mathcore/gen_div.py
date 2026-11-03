"""Generatoren: Division."""

from __future__ import annotations

from .build import dec_expr, number_task, remainder_task
from .numbers import F, decimal_places, num, paren
from .registry import generator

T = "division"


def long_division_steps(dividend: int, divisor: int) -> list[str]:
    """Schriftliches Dividieren Schritt für Schritt (deutsche Schreibweise)."""
    steps = [f"Teile {num(dividend)} : {divisor} Stelle für Stelle von links."]
    digits = str(dividend)
    cur = 0
    started = False
    for ch in digits:
        cur = cur * 10 + int(ch)
        if not started and cur < divisor:
            continue
        started = True
        q, r = divmod(cur, divisor)
        steps.append(f"{cur} : {divisor} = {q}, denn {q} · {divisor} = {q * divisor}, Rest {r}")
        cur = r
    q, r = divmod(dividend, divisor)
    if not started:
        steps.append(f"{dividend} ist kleiner als {divisor}, das Ergebnis ist 0.")
    steps.append(f"Ergebnis: {num(q)}" + (f" Rest {r}" if r else ""))
    return steps


@generator("div.ohne_rest", T, "Ohne Rest", "Teilen ohne Rest",
           "Divisionsaufgaben, die glatt aufgehen")
def ohne_rest(rng, level):
    if level == 1:
        d, q = rng.randint(2, 10), rng.randint(2, 10)
    elif level == 2:
        d, q = rng.randint(2, 9), rng.randint(12, 99)
    else:
        d, q = rng.randint(11, 25), rng.randint(12, 99)
    n = d * q
    hints = [f"Frage dich: Welche Zahl mal {d} ergibt {num(n)}?",
             "Du kannst die Probe mit einer Malaufgabe machen."]
    steps = long_division_steps(n, d) if n >= 100 else [f"{d} · {q} = {n}, also {n} : {d} = {q}"]
    steps.append(f"Probe: {q} · {d} = {num(n)}")
    return number_task(f"Berechne {num(n)} : {d}", q, hints, steps, f"dor:{n}:{d}", expr=f"F({n},{d})")


@generator("div.mit_rest", T, "Mit Rest", "Teilen mit Rest",
           "Ergebnis und Rest getrennt angeben")
def mit_rest(rng, level):
    if level == 1:
        d = rng.randint(2, 9)
        n = d * rng.randint(2, 10) + rng.randint(1, d - 1)
    elif level == 2:
        d = rng.randint(3, 9)
        n = d * rng.randint(12, 99) + rng.randint(1, d - 1)
    else:
        d = rng.randint(11, 25)
        n = d * rng.randint(21, 199) + rng.randint(1, d - 1)
    q, r = divmod(n, d)
    hints = [f"Suche die größte Zahl, die mal {d} noch höchstens {num(n)} ergibt.",
             "Was dann bis zur Ausgangszahl fehlt, ist der Rest. Er ist immer kleiner als der Teiler."]
    steps = long_division_steps(n, d) if n >= 100 else [
        f"{q} · {d} = {q * d}, das passt noch in {n}.",
        f"{(q + 1)} · {d} = {(q + 1) * d}, das ist schon zu groß.",
        f"Rest: {n} − {q * d} = {r}"]
    steps.append(f"Probe: {q} · {d} + {r} = {num(n)}")
    return remainder_task(f"Berechne {num(n)} : {d} mit Rest", n, d, hints, steps, f"dmr:{n}:{d}")


@generator("div.schriftlich", T, "Schriftlich", "Schriftliches Dividieren",
           "Mehrstellige Zahlen schriftlich teilen")
def schriftlich(rng, level):
    if level == 1:
        d, q = rng.randint(2, 9), rng.randint(102, 299)
    elif level == 2:
        d, q = rng.randint(3, 9), rng.randint(301, 1999)
    else:
        d, q = rng.randint(12, 48), rng.randint(102, 899)
    n = d * q
    hints = ["Beginne links: Wie oft passt der Teiler in die ersten Ziffern?",
             "Schreibe den Rest auf und hole die nächste Ziffer herunter."]
    steps = long_division_steps(n, d) + [f"Probe: {num(q)} · {d} = {num(n)}"]
    return number_task(f"Rechne schriftlich: {num(n)} : {d}", q, hints, steps, f"dsc:{n}:{d}",
                       expr=f"F({n},{d})")


@generator("div.dezimal", T, "Dezimalzahlen", "Teilen mit Dezimalzahlen",
           "Kommazahlen teilen, Komma verschieben")
def dezimal(rng, level):
    if level == 1:
        d = F(rng.randint(2, 9))
        q = F(rng.randint(11, 99), 10)
    elif level == 2:
        d = F(rng.randint(2, 9), 10)
        q = F(rng.randint(2, 99), rng.choice([1, 10]))
    else:
        d = F(rng.choice([12, 15, 25, 5, 4, 8]), rng.choice([10, 100]))
        q = F(rng.randint(11, 99), rng.choice([1, 10]))
    n = q * d
    shift = decimal_places(d)
    if shift == 0:
        hints = ["Teile wie gewohnt und setze das Komma im Ergebnis, sobald du das Komma der ersten Zahl überschreitest.",
                 f"Du kannst auch mit {num(n * 10)} : {num(d)} rechnen und das Ergebnis durch 10 teilen."]
        steps = [f"{num(n)} : {num(d)}: Komma im Ergebnis an der gleichen Stelle setzen.",
                 f"{num(n)} : {num(d)} = {num(q)}", f"Probe: {num(q)} · {num(d)} = {num(n)}"]
    else:
        nn, dd = n * 10**shift, d * 10**shift
        hints = ["Verschiebe das Komma bei beiden Zahlen gleich weit nach rechts, bis der Teiler eine ganze Zahl ist.",
                 f"Aus {num(n)} : {num(d)} wird {num(nn)} : {num(dd)}."]
        steps = [f"Komma bei beiden Zahlen um {shift} Stelle{'n' if shift > 1 else ''} nach rechts: {num(nn)} : {num(dd)}",
                 f"{num(nn)} : {num(dd)} = {num(q)}", f"Probe: {num(q)} · {num(d)} = {num(n)}"]
    return number_task(f"Berechne {num(n)} : {num(d)}", q, hints, steps, f"dde:{n}:{d}",
                       expr=f"{dec_expr(n)}/{dec_expr(d)}")


@generator("div.negativ", T, "Negative Zahlen", "Teilen mit negativen Zahlen",
           "Vorzeichenregeln beim Teilen")
def negativ(rng, level):
    if level == 1:
        d, q = rng.randint(2, 10), rng.randint(2, 10)
        s = rng.choice([(-1, 1), (1, -1)])
    elif level == 2:
        d, q = rng.randint(2, 12), rng.randint(2, 15)
        s = rng.choice([(-1, 1), (1, -1), (-1, -1)])
    else:
        d, q = rng.randint(3, 15), rng.randint(11, 40)
        s = rng.choice([(-1, 1), (1, -1), (-1, -1)])
    n = d * q * s[0]
    dv = d * s[1]
    res = F(n, dv)
    hints = ["Teile zuerst ohne Vorzeichen.",
             "Gleiche Vorzeichen ergeben plus, verschiedene Vorzeichen ergeben minus."]
    steps = [f"Ohne Vorzeichen: {abs(n)} : {abs(dv)} = {abs(res)}",
             f"Vorzeichen: {'gleich, also plus' if (n < 0) == (dv < 0) else 'verschieden, also minus'}",
             f"Ergebnis: {num(res)}"]
    return number_task(f"Berechne {paren(n)} : {paren(dv)}", res, hints, steps, f"dng:{n}:{dv}",
                       expr=f"F({n},{dv})")


def _sach_teilen(rng, level):
    if level == 1:
        k, each = rng.randint(2, 6), rng.randint(3, 9)
        money = F(k * each)
        return number_task(
            f"{k} Kinder teilen sich {num(money)} € gerecht. Wie viel bekommt jedes Kind?",
            each, ["Gerecht teilen heißt: durch die Anzahl der Kinder teilen.", f"Rechne {num(money)} : {k}."],
            [f"{num(money)} € : {k} = {each} €"], f"dsa:teil:{money}:{k}", unit="€", expr=f"F({money.numerator},{k})")
    k = rng.randint(3, 8)
    each = F(rng.randint(150, 1250), 100)
    while (each * 100) % 5:
        each += F(1, 100)
    total = each * k
    return number_task(
        f"{k} Freundinnen bezahlen zusammen {num(total, 2)} € für eine Pizza-Party und teilen gerecht. "
        "Wie viel bezahlt jede?",
        each, ["Teile den Gesamtbetrag durch die Anzahl der Personen.", f"Rechne {num(total, 2)} : {k}."],
        [f"{num(total, 2)} € : {k} = {num(each, 2)} €", f"Probe: {num(each, 2)} € · {k} = {num(total, 2)} €"],
        f"dsa:party:{total}:{k}", unit="€", expr=f"{dec_expr(total)}/F({k})")


def _sach_rest(rng, level):
    per = rng.randint(4, 9) if level == 1 else rng.randint(6, 12)
    n = per * rng.randint(3, 12) + rng.randint(1, per - 1)
    q, r = divmod(n, per)
    return remainder_task(
        f"{n} Eier werden in Schachteln zu je {per} Eiern verpackt. Wie viele Schachteln werden voll, "
        "und wie viele Eier bleiben übrig?",
        n, per,
        [f"Rechne {n} : {per}.", "Das Ergebnis sind die vollen Schachteln, der Rest sind die übrigen Eier."],
        [f"{q} · {per} = {q * per}", f"{n} − {q * per} = {r}", f"{q} volle Schachteln, {r} Eier übrig"],
        f"dsa:eier:{n}:{per}")


def _sach_busse(rng, level):
    seats = rng.choice([40, 45, 50, 52, 55])
    full = rng.randint(2, 6)
    kids = seats * full + rng.randint(1, seats - 1)
    need = full + 1
    return number_task(
        f"Für einen Ausflug fahren {kids} Kinder mit Bussen. In einen Bus passen {seats} Kinder. "
        "Wie viele Busse werden mindestens gebraucht?",
        need,
        [f"Rechne {kids} : {seats}.", "Bleiben Kinder übrig, brauchen sie auch noch einen Bus."],
        [f"{kids} : {seats} = {full} Rest {kids - full * seats}",
         f"Für die übrigen {kids - full * seats} Kinder braucht man noch einen Bus.", f"Also {need} Busse"],
        f"dsa:bus:{kids}:{seats}", unit="Busse", expr=f"F({need})")


@generator("div.sach", T, "Sachaufgaben", "Sachaufgaben zur Division",
           "Gerecht teilen, verpacken, Plätze verteilen")
def sach(rng, level):
    if level == 1:
        return rng.choice([_sach_teilen, _sach_rest])(rng, level)
    if level == 2:
        return rng.choice([_sach_teilen, _sach_rest])(rng, level)
    return rng.choice([_sach_teilen, _sach_busse, _sach_rest])(rng, level)
