"""Generatoren: Division."""

from __future__ import annotations

from .build import dec_expr, number_task, remainder_task
from .numbers import F, decimal_places, eur, num, paren, person
from .registry import generator
from .written import written_div

T = "division"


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
    grid, steps = written_div(n, d) if n >= 100 else (None, [f"{d} · {q} = {n}, also {n} : {d} = {q}"])
    steps.append(f"Probe: {q} · {d} = {num(n)}")
    t = number_task(f"Berechne {num(n)} : {d}", q, hints, steps, f"dor:{n}:{d}", expr=f"F({n},{d})")
    t.written = grid
    return t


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
             f"Was dann noch bis {num(n)} fehlt, ist der Rest. Er ist immer kleiner als {d}."]
    grid, steps = written_div(n, d) if n >= 100 else (None, [
        f"{q} · {d} = {q * d}, das passt noch in {n}.",
        f"{(q + 1)} · {d} = {(q + 1) * d}, das ist schon zu groß.",
        f"Rest: {n} − {q * d} = {r}"])
    steps.append(f"Probe: {q} · {d} + {r} = {num(n)}")
    t = remainder_task(f"Teile mit Rest: {num(n)} : {d}", n, d, hints, steps, f"dmr:{n}:{d}")
    t.written = grid
    return t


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
    hints = [f"Beginne links: Wie oft passt {d} in die ersten Ziffern von {num(n)}?",
             "Ziehe ab, schreibe den Rest darunter und hole die nächste Ziffer herunter."]
    grid, steps = written_div(n, d)
    steps.append(f"Probe: {num(q)} · {d} = {num(n)}")
    t = number_task(f"Rechne schriftlich: {num(n)} : {d}", q, hints, steps, f"dsc:{n}:{d}",
                    expr=f"F({n},{d})")
    t.written = grid
    return t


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
    if q == 1:  # „0,7 : 0,7“ wäre zu leicht
        q = F(rng.randint(11, 99), 10)
    while level == 1 and q.denominator == 1:  # „40 : 5 = 8“ hätte gar kein Komma
        q = F(rng.randint(11, 99), 10)
    n = q * d
    shift = decimal_places(d)
    if shift == 0:
        if n.denominator == 1:  # z. B. 19 : 2 = 9,5: Es bleibt ein Rest, dann geht es mit Komma weiter
            hints = [f"{num(n)} : {num(d)} geht nicht glatt auf. Schreibe {num(n)} als {num(n)},0 und rechne hinter dem Komma weiter.",
                     f"Du kannst auch {num(n * 10)} : {num(d)} rechnen und das Ergebnis durch 10 teilen."]
            steps = [f"{num(n)} = {num(n)},0. Wenn du beim Teilen das Komma erreichst, setzt du auch im Ergebnis ein Komma.",
                     f"{num(n)} : {num(d)} = {num(q)}", f"Probe: {num(q)} · {num(d)} = {num(n)}"]
        else:
            hints = ["Teile wie gewohnt. Sobald du beim Teilen über das Komma kommst, setzt du auch im Ergebnis ein Komma.",
                     f"Du kannst auch {num(n * 10)} : {num(d)} rechnen und das Ergebnis durch 10 teilen."]
            steps = [f"Teile {num(n)} : {num(d)} wie gewohnt. Kommst du über das Komma, setzt du auch im Ergebnis ein Komma.",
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
            f"{k} Kinder teilen sich {eur(money)} € gerecht. Wie viel Euro bekommt jedes Kind?",
            each, ["Gerecht teilen heißt: durch die Anzahl der Kinder teilen.", f"Rechne {num(money)} : {k}."],
            [f"{eur(money)} € : {k} = {each} €"], f"dsa:teil:{money}:{k}", unit="€", expr=f"F({money.numerator},{k})")
    k = rng.randint(3, 8)
    each = F(rng.randint(150, 1250), 100)
    while (each * 100) % 5:
        each += F(1, 100)
    total = each * k
    return number_task(
        f"{k} Freundinnen bezahlen zusammen {eur(total)} € für eine Pizza-Party und teilen gerecht. "
        "Wie viel bezahlt jede?",
        each, ["Teile den Gesamtbetrag durch die Anzahl der Personen.", f"Rechne {eur(total)} : {k}."],
        [f"{eur(total)} € : {k} = {eur(each)} €", f"Probe: {eur(each)} € · {k} = {eur(total)} €"],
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
        [f"{q} · {per} = {q * per}", f"{n} − {q * per} = {r}", f"{q} volle Schachteln, " + ("1 Ei übrig" if r == 1 else f"{r} Eier übrig")],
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
         (f"Für das übrige 1 Kind braucht man noch einen Bus." if kids - full * seats == 1 else
          f"Für die übrigen {kids - full * seats} Kinder braucht man noch einen Bus."), f"Also {need} Busse"],
        f"dsa:bus:{kids}:{seats}", unit="Busse", expr=f"F({need})")


def _sach_band(rng, level):
    piece = rng.choice(range(10, 65, 5)) if level < 3 else rng.choice(range(12, 96, 4))
    k = rng.randint(2, 6) if level == 1 else rng.randint(3, 9)
    cm = piece * k
    who, pr = person(rng)
    return number_task(
        f"Ein Geschenkband ist {num(F(cm, 100))} m lang. {who} schneidet es in {k} gleich lange Stücke. "
        "Wie viele Zentimeter ist jedes Stück lang?",
        piece, ["Rechne die Länge zuerst in Zentimeter um: 1 m = 100 cm.", f"Teile dann durch {k}."],
        [f"{num(F(cm, 100))} m = {cm} cm", f"{cm} cm : {k} = {piece} cm"],
        f"dsa:band:{cm}:{k}", unit="cm", expr=f"F({cm},{k})")


def _sach_wandern(rng, level):
    days = rng.randint(2, 5) if level < 3 else rng.randint(3, 7)
    per = F(rng.randint(8, 18)) if level < 3 else F(rng.randint(150, 290), 10)
    while per.denominator != 1 and (per * 10) % 5:
        per += F(1, 10)
    km = per * days
    return number_task(
        f"Eine Wandergruppe will {num(km)} km in {days} Tagen schaffen und jeden Tag gleich weit gehen. "
        "Wie viele Kilometer sind das pro Tag?",
        per, ["Die ganze Strecke wird gleichmäßig auf die Tage verteilt.", f"Rechne {num(km)} : {days}."],
        [f"{num(km)} km : {days} = {num(per)} km", f"Probe: {num(per)} km · {days} = {num(km)} km"],
        f"dsa:wandern:{km}:{days}", unit="km", expr=f"{dec_expr(km)}/F({days})")


def _sach_tische(rng, level):
    seats = rng.choice([4, 6, 8]) if level < 3 else rng.choice([6, 8, 10, 12])
    full = rng.randint(3, 8) if level < 3 else rng.randint(6, 15)
    guests = seats * full + rng.randint(1, seats - 1)
    need = full + 1
    left = guests - full * seats
    return number_task(
        f"Zu einem Fest kommen {guests} Gäste. An einen Tisch passen {seats} Personen. "
        "Wie viele Tische braucht man mindestens?",
        need,
        [f"Rechne {guests} : {seats}.", "Bleiben Gäste übrig, brauchen sie auch noch einen Tisch."],
        [f"{guests} : {seats} = {full} Rest {left}",
         ("Für den übrigen Gast braucht man noch einen Tisch." if left == 1 else
          f"Für die übrigen {left} Gäste braucht man noch einen Tisch."), f"Also {need} Tische"],
        f"dsa:tisch:{guests}:{seats}", unit="Tische", expr=f"F({need})")


def _sach_packung(rng, level):
    k = rng.choice([4, 5, 6, 8, 10]) if level < 3 else rng.choice([6, 8, 12, 15, 20])
    if level == 1:
        each, many, one = F(rng.randint(1, 3)), "Heften", "ein Heft"
    else:
        each, many, one = F(rng.randint(25, 120), 100), "Joghurts", "ein Joghurt"
    while each.denominator != 1 and (each * 100) % 5:
        each += F(1, 100)
    total = each * k
    return number_task(
        f"Eine Packung mit {k} {many} kostet {eur(total)} €. Wie viel kostet {one}?",
        each, ["Teile den Preis der Packung durch die Anzahl in der Packung.", f"Rechne {eur(total)} : {k}."],
        [f"{eur(total)} € : {k} = {eur(each)} €", f"Probe: {eur(each)} € · {k} = {eur(total)} €"],
        f"dsa:pack:{total}:{k}", unit="€", expr=f"{dec_expr(total)}/F({k})")


@generator("div.sach", T, "Sachaufgaben", "Sachaufgaben zur Division",
           "Gerecht teilen, verpacken, Plätze verteilen")
def sach(rng, level):
    if level == 1:
        return rng.choice([_sach_teilen, _sach_rest, _sach_band, _sach_wandern, _sach_packung])(rng, level)
    if level == 2:
        return rng.choice([_sach_teilen, _sach_rest, _sach_band, _sach_wandern, _sach_tische, _sach_packung])(rng, level)
    return rng.choice([_sach_teilen, _sach_busse, _sach_rest, _sach_band, _sach_wandern, _sach_tische,
                       _sach_packung])(rng, level)
