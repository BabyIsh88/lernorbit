"""Generatoren: Prozentrechnung (Klasse 7) und exponentielles Wachstum (Klasse 10)."""

from __future__ import annotations

from .build import dec_expr, number_task, rounded_task
from .numbers import F, frac_markup, num, person, pw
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
    steps = [f"1 % von {num(g)} ist {num(g / 100)}.",
             f"{num(p)} % sind {num(p)} · {num(g / 100)} = {num(w)}."]
    return number_task(f"Berechne {num(p)} % von {num(g)} €.", w, hints, steps, f"pw:{p}:{g}",
                       expr=dec_expr(w), unit="€")


@generator("proz.grundwert", T, "Grundwert", "Grundwert berechnen", "Von welcher Zahl sind W genau p %?")
def grundwert(rng, level):
    p, g = _pg(rng, level)
    w = g * p / 100
    hints = [f"Wenn {num(p)} % genau {num(w)} sind, wie viel ist dann 1 %?",
             "Grundwert = Prozentwert : Prozentsatz · 100"]
    steps = [f"1 % sind {num(w)} : {num(p)} = {num(w / p)}.",
             f"100 % sind 100 · {num(w / p)} = {num(g)}."]
    return number_task(f"{num(p)} % einer Strecke sind {num(w)} km. Wie lang ist die ganze Strecke?",
                       g, hints, steps, f"gw:{p}:{g}", expr=dec_expr(g), unit="km")


@generator("proz.satz", T, "Prozentsatz", "Prozentsatz berechnen", "Wie viel Prozent sind W von G?")
def prozentsatz(rng, level):
    p, g = _pg(rng, level)
    w = g * p / 100
    name, pron = person(rng)
    hints = ["Teile den Teil durch das Ganze.", "Prozentsatz = Prozentwert : Grundwert · 100"]
    steps = [f"{num(w)} : {num(g)} = {num(w / g)}", f"{num(w / g)} · 100 = {num(p)}, also {num(p)} %."]
    return number_task(f"{name} hat {num(g)} € gespart und gibt davon {num(w)} € aus. "
                       f"Wie viel Prozent des Ersparten sind das?", p, hints, steps, f"ps:{p}:{g}",
                       expr=dec_expr(p), unit="%")


@generator("proz.rabatt", T, "Rabatt und Aufschlag", "Preis nach Rabatt oder Erhöhung",
           "Neuer Preis nach Rabatt oder Preiserhöhung")
def rabatt(rng, level):
    p, g = _pg(rng, level)
    up = level == 3 and rng.random() < 0.5
    neu = g * (100 + p) / 100 if up else g * (100 - p) / 100
    if up:
        prompt = f"Ein Fahrrad kostet {num(g)} €. Der Preis steigt um {num(p)} %. Wie viel kostet es jetzt?"
        hints = [f"Der neue Preis ist {num(100 + p)} % vom alten Preis."]
        steps = [f"{num(p)} % von {num(g)} € sind {num(g * p / 100)} €.",
                 f"{num(g)} € + {num(g * p / 100)} € = {num(neu)} €"]
    else:
        prompt = f"Eine Jacke kostet {num(g)} €. Im Sale gibt es {num(p)} % Rabatt. Wie viel kostet sie jetzt?"
        hints = [f"Du zahlst noch {num(100 - p)} % des Preises."]
        steps = [f"{num(p)} % von {num(g)} € sind {num(g * p / 100)} €.",
                 f"{num(g)} € − {num(g * p / 100)} € = {num(neu)} €"]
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
    hints = ["Jahreszinsen = Kapital · Zinssatz : 100"]
    if months != 12:
        hints.append(f"Für {months} Monate gibt es nur {frac_markup(months, 12)} der Jahreszinsen.")
    steps = [f"Jahreszinsen: {num(k)} · {num(p)} : 100 = {num(k * p / 100)} €"]
    if months != 12:
        steps.append(f"Für {months} Monate: {num(k * p / 100)} · {months} : 12 = {num(z)} €")
    return number_task(f"Du legst {num(k)} € für {zeit} zu {num(p)} % Zinsen an. Wie viele Zinsen bekommst du?",
                       z, hints, steps, f"zi:{k}:{p}:{months}", expr=dec_expr(z), unit="€")


# ---------------------------------------------------------------- Wachstum (Klasse 10)

@generator("wachs.zinseszins", W, "Zinseszins", "Kapital nach n Jahren", "K·(1 + p/100)ⁿ, auf Cent gerundet")
def zinseszins(rng, level):
    k = rng.choice([500, 1000, 1500, 2000, 5000])
    p = rng.choice([1, 2, 3, 4, 5]) if level < 3 else rng.choice([1.5, 2.5, 3.5])
    n = rng.randint(2, 3) if level == 1 else rng.randint(3, 8)
    q = 1 + p / 100
    exact = k * q ** n
    hints = [f"Jedes Jahr wird das Kapital mit {str(q).replace('.', ',')} malgenommen.",
             "Kapital nach n Jahren = Anfangskapital · qⁿ. Runde auf Cent."]
    steps = [f"Wachstumsfaktor q = 1 + {num(F(str(p)))} : 100 = {str(q).replace('.', ',')}",
             f"{k} · {pw(str(q).replace('.', ','), n)} ≈ {exact:.2f}".replace(".", ","),
             "Auf zwei Nachkommastellen runden."]
    return rounded_task(f"{num(k)} € werden {n} Jahre lang mit {num(F(str(p)))} % Zinseszins angelegt. "
                        "Wie viel Geld ist es dann? Runde auf Cent.", exact, 2, hints, steps,
                        f"zz:{k}:{p}:{n}", unit="€")


@generator("wachs.abnahme", W, "Wachstum und Abnahme", "Exponentielle Zu- oder Abnahme",
           "Bestand nach n Schritten bei Zu- oder Abnahme in Prozent")
def abnahme(rng, level):
    up = rng.random() < 0.5
    b = rng.choice([200, 400, 800, 1000, 2500])
    p = rng.choice([10, 20, 25, 50]) if level == 1 else rng.choice([5, 8, 12, 15, 20])
    n = rng.randint(2, 3) if level < 3 else rng.randint(4, 6)
    q = (100 + p) / 100 if up else (100 - p) / 100
    exact = b * q ** n
    if up:
        prompt = f"Eine Algenfläche ist {b} cm² groß und wächst jede Woche um {p} %. Wie groß ist sie nach {n} Wochen?"
    else:
        prompt = f"Ein Auto ist {num(b * 10)} € wert und verliert jedes Jahr {p} % an Wert. Wie viel ist es nach {n} Jahren wert?"
        exact *= 10
    unit = "cm²" if up else "€"
    qs = str(q).replace(".", ",")
    hints = [f"Der Wachstumsfaktor ist {qs}." if up else f"Es bleiben jedes Jahr {100 - p} % übrig, der Faktor ist {qs}.",
             "Bestand nach n Schritten = Anfang · qⁿ. Runde auf eine Nachkommastelle."]
    steps = [f"q = {qs}", f"{num(b if up else b * 10)} · {pw(qs, n)} ≈ {exact:.2f}".replace(".", ","),
             "Auf eine Nachkommastelle runden."]
    return rounded_task(prompt + " Runde auf eine Nachkommastelle.", exact, 1, hints, steps,
                        f"ab:{up}:{b}:{p}:{n}", unit=unit)
