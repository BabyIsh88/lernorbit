"""Generatoren: Prozentrechnung (Klasse 7) und exponentielles Wachstum (Klasse 10)."""

from __future__ import annotations

from .build import approx, dec_expr, number_task, rounded_task
from .numbers import F, frac_markup, eur, num, person, pw
from .registry import generator

T = "prozent"
W = "wachstum"

NICE_P = [1, 2, 4, 5, 10, 12, 15, 20, 25, 30, 40, 50, 60, 75, 80]


def _pg(rng, level):
    """Prozentsatz p und Grundwert G, sodass W = G·p/100 ein schöner Wert ist."""
    if level == 1:
        p = rng.choice([10, 20, 25, 50, 75])
        g = rng.choice([40, 60, 80, 120, 200, 240, 400])
    elif level == 2:
        p = rng.choice([5, 12, 15, 30, 40, 60, 80])
        g = rng.randint(4, 60) * 20
    else:
        p = rng.choice([2.5, 3, 7, 12.5, 16, 17.5, 35, 45])
        g = rng.randint(10, 400) * 4
    p = F(str(p))
    return p, F(g)


@generator("proz.wert", T, "Prozentwert", "Prozentwert berechnen", "Wie viel sind p % von G?")
def prozentwert(rng, level):
    p, g = _pg(rng, level)
    w = g * p / 100
    hints = [f"{num(p)} % bedeutet {num(p)} von 100, also {num(p / 100)}.",
             "Prozentwert = Grundwert · Prozentsatz : 100"]
    steps = [f"1 % von {eur(g)} € ist {eur(g / 100)} €.",
             f"{num(p)} % sind {num(p)} · {eur(g / 100)} € = {eur(w)} €."]
    return number_task(f"Berechne {num(p)} % von {eur(g)} €.", w, hints, steps, f"pw:{p}:{g}",
                       expr=dec_expr(w), unit="€")


@generator("proz.grundwert", T, "Grundwert", "Grundwert berechnen", "Von welcher Zahl sind W genau p %?")
def grundwert(rng, level):
    p, g = _pg(rng, level)
    w = g * p / 100
    hints = [f"Wenn {num(p)} % genau {num(w)} km sind, wie viel ist dann 1 %?",
             "Grundwert = Prozentwert : Prozentsatz · 100"]
    steps = [f"1 % sind {num(w)} km : {num(p)} = {num(w / p)} km.",
             f"100 % sind 100 · {num(w / p)} km = {num(g)} km."]
    return number_task(f"{num(p)} % einer Strecke sind {num(w)} km. Wie lang ist die ganze Strecke?",
                       g, hints, steps, f"gw:{p}:{g}", expr=dec_expr(g), unit="km")


@generator("proz.satz", T, "Prozentsatz", "Prozentsatz berechnen", "Wie viel Prozent sind W von G?")
def prozentsatz(rng, level):
    p, g = _pg(rng, level)
    w = g * p / 100
    name, pron = person(rng)
    hints = [f"Teile den ausgegebenen Betrag durch das Ersparte: {eur(w)} : {eur(g)}.",
             "Prozentsatz = Prozentwert : Grundwert · 100"]
    steps = [f"{eur(w)} € : {eur(g)} € = {num(w / g)}", f"{num(w / g)} · 100 = {num(p)}, also {num(p)} %."]
    return number_task(f"{name} hat {eur(g)} € gespart und gibt davon {eur(w)} € aus. "
                       f"Wie viel Prozent des Ersparten sind das?", p, hints, steps, f"ps:{p}:{g}",
                       expr=dec_expr(p), unit="%")


@generator("proz.rabatt", T, "Rabatt und Aufschlag", "Preis nach Rabatt oder Erhöhung",
           "Neuer Preis nach Rabatt oder Preiserhöhung")
def rabatt(rng, level):
    p, g = _pg(rng, level)
    up = level == 3 and rng.random() < 0.5
    neu = g * (100 + p) / 100 if up else g * (100 - p) / 100
    if up:
        prompt = f"Ein Fahrrad kostet {eur(g)} €. Der Preis steigt um {num(p)} %. Wie viel kostet es danach?"
        hints = [f"Der neue Preis ist {num(100 + p)} % vom alten Preis."]
        steps = [f"{num(p)} % von {eur(g)} € sind {eur(g * p / 100)} €.",
                 f"{eur(g)} € + {eur(g * p / 100)} € = {eur(neu)} €"]
    else:
        # Ware passend zum Preis: eine Jacke für 1180 € wäre unrealistisch
        thing, it = ("Eine Jacke", "sie") if g <= 250 else ("Ein Fahrrad", "es") if g <= 800 else ("Ein Laptop", "er")
        prompt = (f"{thing} kostet {eur(g)} €. Im Angebot gibt es {num(p)} % Rabatt. "
                  f"Wie viel kostet {it} mit Rabatt?")
        hints = [f"Du zahlst noch {num(100 - p)} % des Preises."]
        steps = [f"{num(p)} % von {eur(g)} € sind {eur(g * p / 100)} €.",
                 f"{eur(g)} € − {eur(g * p / 100)} € = {eur(neu)} €"]
    hints.append("Rechne zuerst aus, wie viel Euro die Prozente sind.")
    return number_task(prompt, neu, hints, steps, f"rb:{up}:{p}:{g}", expr=dec_expr(neu), unit="€")


@generator("proz.zinsen", T, "Zinsen", "Jahreszinsen", "Zinsen für ein Jahr oder einige Monate")
def zinsen(rng, level):
    while True:
        k = F(rng.randint(2, 40) * 100 if level > 1 else rng.choice([100, 200, 500, 1000, 2000]))
        p = F(str(rng.choice([1, 2, 3, 4, 5] if level < 3 else [1.5, 2.5, 3, 3.5, 4])))
        months = 12 if level < 3 else rng.choice([3, 4, 6, 8, 9])
        z = k * p / 100 * months / 12
        if (z * 100).denominator == 1:  # glatte Cent-Beträge
            break
    zeit = "ein Jahr" if months == 12 else f"{months} Monate"
    # „zu 4 % Zinsen“ für 9 Monate wäre mehrdeutig: Der Zinssatz gilt immer pro Jahr.
    hints = ["Jahreszinsen = Kapital · Zinssatz : 100"]
    if months != 12:
        hints.append(f"Für {months} Monate gibt es nur {frac_markup(months, 12)} der Jahreszinsen.")
    steps = [f"Jahreszinsen: {eur(k)} € · {num(p)} : 100 = {eur(k * p / 100)} €"]
    if months != 12:
        steps.append(f"Für {months} Monate: {eur(k * p / 100)} € · {months} : 12 = {eur(z)} €")
    return number_task(f"Du legst {eur(k)} € für {zeit} an. Die Bank zahlt {num(p)} % Zinsen pro Jahr. "
                       "Wie viel Euro Zinsen bekommst du?",
                       z, hints, steps, f"zi:{k}:{p}:{months}", expr=dec_expr(z), unit="€")


# ---------------------------------------------------------------- Wachstum (Klasse 10)

@generator("wachs.zinseszins", W, "Zinseszins", "Kapital nach n Jahren", "K·(1 + p/100)ⁿ, auf Cent gerundet")
def zinseszins(rng, level):
    k = rng.choice([500, 1000, 1500, 2000, 5000])
    p = F(rng.choice([1, 2, 3, 4, 5])) if level < 3 else F(rng.choice([15, 25, 35]), 10)
    n = rng.randint(2, 3) if level == 1 else rng.randint(3, 8)
    q = 1 + p / 100
    exact = k * q ** n  # exakt als Bruch, damit genau auf Cent gerundet wird
    hints = [f"Jedes Jahr wird das Kapital mit {num(q)} malgenommen.",
             "Kapital nach n Jahren = Anfangskapital · qⁿ. Runde auf Cent."]
    steps = [f"Wachstumsfaktor q = 1 + {num(p)} : 100 = {num(q)}",
             f"{num(k)} · {pw(num(q), n)} {approx(exact, 4)}",
             "Auf zwei Nachkommastellen (Cent) runden."]
    return rounded_task(f"{eur(k)} € werden {n} Jahre lang mit {num(p)} % Zinseszins angelegt. "
                        "Wie viel Geld ist es dann insgesamt? Runde auf Cent.", exact, 2, hints, steps,
                        f"zz:{k}:{p}:{n}", unit="€")


@generator("wachs.abnahme", W, "Wachstum und Abnahme", "Exponentielle Zu- oder Abnahme",
           "Bestand nach n Schritten bei Zu- oder Abnahme in Prozent")
def abnahme(rng, level):
    up = rng.random() < 0.5
    b = rng.choice([200, 400, 800, 1000, 2500])
    p = rng.choice([10, 20, 25, 50]) if level == 1 else rng.choice([5, 8, 12, 15, 20])
    n = rng.randint(2, 3) if level < 3 else rng.randint(4, 6)
    q = F(100 + p, 100) if up else F(100 - p, 100)
    start = b if up else b * 10
    exact = start * q ** n  # exakt als Bruch
    if up:
        prompt = (f"Eine Algenfläche ist {num(b)} cm² groß und wächst jede Woche um {p} %. "
                  f"Wie groß ist sie nach {n} Wochen? Runde auf eine Nachkommastelle.")
        places, unit, rule = 1, "cm²", "Runde auf eine Nachkommastelle."
    else:
        prompt = (f"Ein Auto ist {eur(start)} € wert und verliert jedes Jahr {p} % an Wert. "
                  f"Wie viel ist es nach {n} Jahren wert? Runde auf Cent.")
        places, unit, rule = 2, "€", "Runde auf Cent."
    hints = [f"Der Wachstumsfaktor ist {num(q)}." if up else f"Es bleiben jedes Jahr {100 - p} % übrig, der Faktor ist {num(q)}.",
             "Bestand nach n Schritten = Anfang · qⁿ. " + rule]
    steps = [f"q = {num(q)}", f"{num(start)} · {pw(num(q), n)} {approx(exact, places + 2)}",
             "Auf eine Nachkommastelle runden." if places == 1 else "Auf zwei Nachkommastellen (Cent) runden."]
    return rounded_task(prompt, exact, places, hints, steps, f"ab:{up}:{b}:{p}:{n}", unit=unit)
