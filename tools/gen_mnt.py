"""Erzeugt mathewelt/backend/mathewelt/packs/mnt.json (Mensch – Natur – Technik, Gymnasium Thüringen, Klasse 5/6).

Aufruf: python tools/gen_mnt.py mathewelt/backend/mathewelt/packs/mnt.json

Grundlage ist der Lehrplan Mensch-Natur-Technik für das Gymnasium (Thüringen, 2026, Erprobungsfassung),
der in den Klassenstufen 5 und 6 gilt. Bilder gibt es keine.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"mnt-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    t.update(kw)
    if hint:
        t["hint"] = hint
    t["explain"] = explain
    T.append(t)


def mc(q, options, answer, explain, hint=""):
    add("mc", q, explain, hint, options=options, answer=answer)


def multi(q, options, answer, explain, hint=""):
    add("multi", q, explain, hint, options=options, answer=answer)


def tf(q, answer, explain, hint=""):
    add("tf", q, explain, hint, answer=answer)


def short(q, answers, explain, hint=""):
    add("short", q, explain, hint, answers=answers)


def spell(q, answers, explain, hint=""):
    """Fachbegriff, bei dem die genaue Schreibweise zählt."""
    add("short", q, explain, hint, answers=answers, exact=True)


LANG = {"g": ["Gramm"], "kg": ["Kilogramm", "Kilo"], "mg": ["Milligramm"], "t": ["Tonnen", "Tonne"], "l": ["Liter"],
        "ml": ["Milliliter"], "cm³": ["Kubikzentimeter", "ccm"], "m": ["Meter"], "cm": ["Zentimeter"], "mm": ["Millimeter"],
        "km": ["Kilometer"], "°C": ["Grad", "Grad Celsius", "K", "Kelvin"], "s": ["Sekunden"], "min": ["Minuten"]}


def calc(q, answer, explain, hint=""):
    """Rechenaufgabe wie in Physik: answer wie „250 ml“, die Zahl allein gilt auch, die Einheit auch ausgeschrieben."""
    num, unit = answer.split(" ", 1)
    answers = [answer] + [f"{num} {u}" for u in LANG.get(unit, [])]
    add("short", q, explain, hint, answers=answers, strict=True)


def cloze(q, gaps, explain, hint=""):
    add("cloze", q, explain, hint, gaps=gaps)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def free(q, model, criteria):
    cur["n"] += 1
    T.append({"id": f"mnt-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
              "model": model, "criteria": criteria})


TOPICS = [
    {"id": "arbeiten", "name": "Naturwissenschaftlich arbeiten und sicher experimentieren", "grade": "5/6"},
    {"id": "messen", "name": "Körper, Volumen und Masse messen", "grade": "5/6"},
    {"id": "stoffe", "name": "Stoffe und ihre Eigenschaften", "grade": "5/6"},
    {"id": "teilchen", "name": "Teilchenmodell und Aggregatzustände", "grade": "5/6"},
    {"id": "trennen", "name": "Stoffgemische und Trennverfahren", "grade": "5/6"},
    {"id": "reaktionen", "name": "Chemische Reaktionen und Verbrennung", "grade": "5/6"},
    {"id": "wasser_bionik", "name": "Kohäsion, Adhäsion, Kapillarität und Bionik", "grade": "5/6"},
    {"id": "pflanzen", "name": "Vielfalt der Lebewesen, Bau und Ernährung der Samenpflanzen", "grade": "5/6"},
    {"id": "bluete", "name": "Blüte, Samen, Keimung und Nutzung der Pflanzen", "grade": "5/6"},
    {"id": "wirbeltiere", "name": "Wirbeltiere und ihre Angepasstheit", "grade": "5/6"},
    {"id": "mensch", "name": "Der Mensch: Skelett, Bewegung und Ernährung", "grade": "5/6"},
]

# ------------------------------------------------------------------ Naturwissenschaftlich arbeiten
topic("arbeiten")
order("Bringe die Schritte des Forschenden Lernens in die richtige Reihenfolge.",
      ["Frage formulieren", "Vermutung aufstellen", "Experiment planen", "Experiment durchführen",
       "Beobachten und Messwerte notieren", "Auswerten und die Frage beantworten"],
      "Erst kommt die Frage, dann eine begründete Vermutung. Mit einem geplanten Experiment prüft man sie und wertet am Ende aus.",
      "Am Anfang steht immer eine Frage.")
mc("Was ist eine Vermutung beim Forschenden Lernen?", ["eine begründete Annahme, wie das Ergebnis aussehen könnte",
   "das fertige Ergebnis des Versuchs", "eine Liste der Geräte", "eine Zeichnung des Aufbaus"], 0,
   "Eine Vermutung sagt vorher, was man erwartet, und nennt einen Grund dafür. Das Experiment zeigt dann, ob sie stimmt.")
tf("Wenn ein Experiment die Vermutung widerlegt, ist das Experiment misslungen.", False,
   "Falsch. Auch eine widerlegte Vermutung ist ein Ergebnis. Man hat etwas Neues herausgefunden.",
   "Was lernt man, wenn eine Vermutung nicht stimmt?")
mc("Mia fragt: „Löst sich Zucker in warmem Wasser schneller als in kaltem?“ Welche Vermutung ist begründet?",
   ["Ja, weil sich die Teilchen im warmen Wasser schneller bewegen.", "Ja, weil Zucker weiß ist.",
    "Nein, weil Wasser immer gleich ist.", "Das weiß man erst, wenn man es probiert, also keine Vermutung."], 0,
   "Eine gute Vermutung nennt einen Grund. Im warmen Wasser bewegen sich die Teilchen schneller, deshalb löst sich Zucker schneller.")
match("Ordne jedem Gerät zu, wofür man es benutzt.",
      [["Lupe", "kleine Dinge vergrößert betrachten"], ["Waage", "Masse bestimmen"],
       ["Thermometer", "Temperatur messen"], ["Maßband", "Länge messen"], ["Messzylinder", "Volumen von Flüssigkeiten messen"]],
      "Jedes Messgerät misst eine bestimmte Größe. Die Lupe ist ein Gerät zum Beobachten.")
short("Mit welchem Gerät betrachtet man eine Blüte oder eine Feder vergrößert, ohne sie aufzuschneiden?", ["Lupe", "Becherlupe", "Handlupe"],
      "Eine Lupe vergrößert etwa 2- bis 10-fach. Für noch kleinere Dinge braucht man ein Mikroskop.")
match("Ordne die Laborgeräte ihrer Beschreibung zu.",
      [["Reagenzglas", "schmales Glasröhrchen für kleine Mengen"], ["Becherglas", "breites Glasgefäß mit Ausguss"],
       ["Pipette", "nimmt Flüssigkeit tropfenweise auf"], ["Trichter", "hilft beim Umfüllen und Filtrieren"]],
      "Diese Geräte stehen in jedem Schullabor. Ihren richtigen Namen braucht man für Protokolle.")
multi("Welche Regeln gelten beim Experimentieren in der Schule?",
      ["Schutzbrille tragen, wenn die Lehrkraft es sagt", "lange Haare zusammenbinden", "nur nach Anweisung experimentieren",
       "Chemikalien probieren, um sie zu erkennen", "im Labor essen und trinken"], [0, 1, 2],
      "Im Fachraum wird nie gegessen, getrunken oder etwas probiert. Schutzbrille und zusammengebundene Haare schützen vor Unfällen.")
tf("Im Fachraum darf man Stoffe probieren, wenn sie wie Zucker aussehen.", False,
   "Falsch. Viele Stoffe sehen gleich aus. Im Labor wird nie etwas probiert, auch nicht Zucker.")
mc("Wie prüft man im Labor vorsichtig den Geruch eines Stoffes?",
   ["mit der Hand den Geruch vorsichtig zur Nase fächeln", "die Nase direkt über das Gefäß halten und tief einatmen",
    "den Stoff auf die Hand streuen und riechen", "gar nicht, Gerüche kann man nicht prüfen"], 0,
   "Man fächelt etwas Luft zur Nase. So atmet man nur wenig ein, falls der Stoff gefährlich ist.", "Es heißt „zufächeln“.")
mc("Was macht man zuerst, wenn beim Experimentieren etwas zerbricht oder jemand sich verletzt?",
   ["sofort der Lehrkraft Bescheid sagen", "die Scherben schnell mit der Hand aufsammeln", "einfach weiterarbeiten",
    "den Raum verlassen, ohne etwas zu sagen"], 0,
   "Die Lehrkraft weiß, was zu tun ist. Scherben fasst man nicht mit der bloßen Hand an.")
multi("Was gehört in ein Versuchsprotokoll?",
      ["Frage oder Aufgabe", "Vermutung", "Geräte und Stoffe", "Durchführung", "Beobachtung", "Auswertung"], [0, 1, 2, 3, 4, 5],
      "Ein vollständiges Protokoll enthält alle diese Teile. So kann jeder den Versuch nachmachen.")
order("Ordne die Teile eines Versuchsprotokolls in der üblichen Reihenfolge.",
      ["Frage", "Vermutung", "Geräte und Stoffe", "Durchführung", "Beobachtung", "Auswertung"],
      "Diese Reihenfolge folgt den Schritten des Forschenden Lernens.")
mc("Jonas schreibt ins Protokoll: „Die Flamme wird gelb und rußt.“ Zu welchem Teil gehört der Satz?",
   ["Beobachtung", "Vermutung", "Geräte", "Frage"], 0,
   "In die Beobachtung schreibt man nur, was man sieht, hört, riecht oder misst, noch ohne Erklärung.")
mc("Welcher Satz ist eine Auswertung und keine Beobachtung?",
   ["Die Kerze geht aus, weil der Sauerstoff im Glas verbraucht ist.", "Die Kerze geht nach 12 Sekunden aus.",
    "Am Glas bilden sich Tröpfchen.", "Die Flamme wird kleiner."], 0,
   "Die Auswertung erklärt die Beobachtung. Sie enthält oft das Wort „weil“.", "Achte auf das Wort „weil“.")
tf("Bei der Beobachtung schreibt man auf, was man wahrnimmt, nicht was man erwartet.", True,
   "Richtig. Die Erwartung gehört zur Vermutung. Beobachtungen müssen ehrlich sein.")
cloze("Beim Forschenden Lernen stellt man zuerst eine ___. Dann formuliert man eine begründete ___. Mit einem ___ wird sie überprüft.",
      [["Frage", "Forscherfrage"], ["Vermutung", "Hypothese"], ["Experiment", "Versuch"]],
      "Frage, Vermutung, Experiment: Das sind die ersten Schritte des Forschenden Lernens.")
mc("Was ist ein Kontrollversuch?", ["ein gleicher Versuch, bei dem nur eine Bedingung fehlt oder anders ist, zum Vergleich",
   "ein Versuch, den die Lehrkraft heimlich überprüft", "ein Versuch ohne Geräte", "der letzte Versuch des Schuljahres"], 0,
   "Beim Kontrollversuch ändert man nur eine Bedingung. So sieht man, ob genau diese Bedingung die Wirkung hat.")
mc("Lea will prüfen, ob Kresse Licht zum Wachsen braucht. Was muss bei beiden Schalen gleich sein?",
   ["alles außer dem Licht: Wasser, Erde, Samen, Temperatur", "nur die Farbe der Schalen", "gar nichts", "nur das Licht"], 0,
   "Man ändert nur eine Bedingung. Sonst weiß man nicht, wovon der Unterschied kommt.", "Nur eine Sache darf sich unterscheiden.")
tf("Bei einem fairen Vergleichsversuch ändert man immer nur eine Bedingung.", True,
   "Richtig. Nur so kann man sicher sagen, welche Bedingung die Ursache ist.")
mc("Was ist ein Modell in den Naturwissenschaften?", ["eine vereinfachte Darstellung der Wirklichkeit",
   "eine genaue Kopie in Originalgröße", "ein Spielzeug ohne Nutzen", "ein Foto"], 0,
   "Ein Modell zeigt nur das Wichtige und lässt anderes weg. Ein Globus ist zum Beispiel ein Modell der Erde.")
multi("Welche dieser Dinge sind Modelle?", ["ein Globus", "ein Skelettmodell aus Kunststoff", "Kugeln, die Teilchen darstellen",
      "ein echter Hund", "ein echter Apfel"], [0, 1, 2],
      "Globus, Skelettmodell und Kugelteilchen stellen etwas vereinfacht dar. Hund und Apfel sind Originale.")
tf("Ein Modell stimmt in allen Einzelheiten mit dem Original überein.", False,
   "Falsch. Ein Modell vereinfacht. Es zeigt nur bestimmte Eigenschaften des Originals.")
match("Ordne zu: Was nutzt der Mensch, was hat er erforscht oder gebaut?",
      [["Wald", "Holz als Rohstoff"], ["Acker", "Nahrung"], ["Mikroskop", "Technik zum Erforschen"],
       ["Vogelflug", "Vorbild für Flugzeuge"]],
      "Der Mensch nutzt die Natur als Lebensraum und Rohstoffquelle. Er erforscht sie und baut Technik nach ihrem Vorbild.")
multi("Wo verändert der Mensch die Natur?", ["beim Bau von Straßen", "beim Anlegen eines Teiches", "beim Bau neuer Wohngebiete",
      "wenn ein Specht eine Höhle baut"], [0, 1, 2],
      "Straßen, Teiche und Städte verändern Lebensräume. Der Specht ist ein Tier, kein Mensch.")
short("Wie heißt das Fach, das Biologie, Chemie und Physik in Klasse 5 und 6 verbindet? (Abkürzung genügt)",
      ["MNT", "Mensch Natur Technik", "Mensch-Natur-Technik", "Mensch – Natur – Technik"],
      "MNT heißt Mensch – Natur – Technik. Ab Klasse 7 gibt es dann Biologie, Chemie und Physik einzeln.")
mc("Welche Aussage ist eine Frage, die man mit einem Experiment klären kann?",
   ["Sinkt ein Apfel im Wasser?", "Ist Rot die schönste Farbe?", "Welches Tier ist am niedlichsten?", "Mag Ben Pizza lieber als Nudeln?"], 0,
   "Ob ein Apfel sinkt, kann man messen und beobachten. Die anderen Fragen sind Geschmackssache.")
tf("Ein Experiment sollte man wiederholen, um zufällige Fehler zu erkennen.", True,
   "Richtig. Kommt mehrmals dasselbe heraus, ist das Ergebnis zuverlässiger.")
mc("Ben misst dreimal die Zeit: 10 s, 11 s und 12 s. Welcher Wert ist der Mittelwert?", ["10 s", "11 s", "12 s", "33 s"], 1,
   "Mittelwert: (10 + 11 + 12) : 3 = 33 : 3 = 11 s.", "Addiere und teile durch die Anzahl.")
calc("Lea misst bei drei Versuchen 8 cm, 10 cm und 12 cm Steighöhe. Wie groß ist der Mittelwert in cm?", "10 cm",
     "(8 + 10 + 12) : 3 = 30 : 3 = 10 cm.", "Alle Werte addieren, dann durch 3 teilen.")
mc("Wie stellt man Messwerte am übersichtlichsten dar, wenn man viele Zahlen vergleichen will?",
   ["in einer Tabelle oder einem Diagramm", "als langer Fließtext", "gar nicht", "nur mündlich"], 0,
   "Tabellen und Diagramme machen Zahlen übersichtlich. Man erkennt schnell, was größer oder kleiner ist.")
mc("Was macht man mit einem brennenden Bunsenbrenner, wenn man den Platz kurz verlässt?",
   ["Man dreht ihn ab oder lässt eine Mitschülerin daneben aufpassen.", "Man lässt ihn einfach brennen.",
    "Man stellt Papier darauf.", "Man pustet hinein."], 0,
   "Eine offene Flamme wird nie unbeaufsichtigt gelassen.")
multi("Was gehört zu einem aufgeräumten Arbeitsplatz nach dem Experiment?", ["Geräte säubern", "Reste nach Anweisung entsorgen",
      "Hände waschen", "Chemikalienreste in die Jackentasche stecken"], [0, 1, 2],
      "Reste werden so entsorgt, wie es die Lehrkraft sagt. Danach wäscht man sich die Hände.")
mc("Warum trägt man beim Erhitzen von Flüssigkeiten eine Schutzbrille?", ["Heiße Spritzer könnten die Augen verletzen.",
   "Damit man besser sieht.", "Weil sie gut aussieht.", "Damit die Flüssigkeit schneller kocht."], 0,
   "Die Augen sind sehr empfindlich. Die Schutzbrille fängt Spritzer ab.")
mc("In welche Richtung hält man die Öffnung eines Reagenzglases beim Erhitzen?",
   ["von sich und anderen weg", "auf das eigene Gesicht", "auf die Nachbarin", "nach unten in die Flamme"], 0,
   "Falls die Flüssigkeit plötzlich herausspritzt, trifft sie so niemanden.", "Denke an Spritzer.")
tf("Man darf ein Reagenzglas beim Erhitzen bis zum Rand füllen.", False,
   "Falsch. Man füllt es höchstens zu einem Drittel. Sonst kocht die Flüssigkeit leicht über.")
cloze("Ein Modell ist eine ___ Darstellung der Wirklichkeit. Mit Kugeln kann man zum Beispiel die ___ eines Stoffes darstellen.",
      [["vereinfachte", "einfache", "vereinfachende"], ["Teilchen", "kleinsten Teilchen"]],
      "Das Kugelteilchenmodell ist eines der wichtigsten Modelle in MNT.")
mc("Was bedeutet „kriteriengeleitet beobachten“?", ["nach festgelegten Merkmalen genau hinschauen, z. B. Farbe, Form, Größe",
   "nur kurz hinschauen", "mit geschlossenen Augen raten", "das Ergebnis abschreiben"], 0,
   "Kriterien sind Merkmale. Wer nach Kriterien beobachtet, übersieht weniger.")
mc("Mia vergleicht zwei Blätter. Welches ist ein sinnvolles Vergleichskriterium?", ["Form des Blattrandes", "ob sie das Blatt mag",
   "wer das Blatt gepflückt hat", "der Wochentag"], 0, "Vergleichskriterien sind Merkmale, die man an beiden Blättern beobachten kann.")
tf("Beim Ordnen von Lebewesen nach gemeinsamen Merkmalen nennt man das auch Klassifizieren.", True,
   "Richtig. Klassifizieren heißt: in Gruppen mit gemeinsamen Merkmalen einordnen.")
mc("Vom Einzelfall zur allgemeinen Regel: Lea beobachtet bei Eiche, Buche und Ahorn Wurzeln. Welcher Schluss ist das?",
   ["Samenpflanzen haben Wurzeln.", "Nur die Eiche hat Wurzeln.", "Bäume haben keine Blätter.", "Wurzeln sind grün."], 0,
   "Aus mehreren Beispielen schließt man auf eine allgemeine Aussage. Das nennt man Induktion.")
match("Ordne die Sinne den Sinnesorganen zu, mit denen man Eigenschaften wahrnimmt.",
      [["Sehen", "Augen"], ["Riechen", "Nase"], ["Tasten", "Haut"], ["Hören", "Ohren"]],
      "Mit den Sinnen erkennt man z. B. Farbe, Geruch und Oberfläche. Im Labor wird nie geschmeckt.")
mc("Wo sind die Gefahrstoffzeichen zu finden?", ["auf den Etiketten von Chemikalienflaschen und Reinigern",
   "nur in Schulbüchern", "auf Obst im Supermarkt", "auf Fahrrädern"], 0,
   "Gefahrenzeichen (Piktogramme) warnen auf Flaschen vor Gefahren, z. B. ätzend oder entzündbar.")
mc("Was zeigt ein Gefahrenzeichen mit einer Flamme?", ["Der Stoff ist leicht entzündbar.", "Der Stoff ist essbar.",
   "Der Stoff ist kalt.", "Der Stoff ist magnetisch."], 0,
   "Flammen-Piktogramm heißt entzündbar. Solche Stoffe hält man von offenem Feuer fern.")
short("Welche Schutzausrüstung setzt man im Labor zum Schutz der Augen auf?", ["Schutzbrille", "eine Schutzbrille", "Laborbrille"],
      "Die Schutzbrille schützt vor Spritzern und Splittern.")
mc("Wozu dient ein Diagramm bei der Auswertung?", ["Messwerte bildlich darstellen und Zusammenhänge erkennen",
   "die Geräte aufzählen", "die Vermutung verstecken", "den Versuch abkürzen"], 0,
   "Im Diagramm sieht man zum Beispiel sofort, ob ein Wert steigt oder fällt.")
free("Lea will untersuchen, ob Kresse auch im Dunkeln keimt. Beschreibe kurz, wie sie den Versuch mit Kontrollversuch aufbauen kann.",
     "Lea sät gleich viele Kressesamen in zwei gleiche Schalen mit feuchter Watte. Eine Schale stellt sie ins Helle, die andere in einen "
     "dunklen Schrank. Beide bekommen gleich viel Wasser und stehen bei gleicher Temperatur. Nach einigen Tagen vergleicht sie.",
     ["zwei Ansätze, nur Licht verschieden", "andere Bedingungen (Wasser, Temperatur, Samenzahl) gleich"])
free("Nenne zwei Regeln für sicheres Experimentieren und begründe eine davon.",
     "Man trägt eine Schutzbrille, weil Spritzer die Augen verletzen können. Außerdem isst und trinkt man im Fachraum nicht.",
     ["zwei sinnvolle Regeln", "eine Begründung"])
# ------------------------------------------------------------------ Messen
topic("messen")
mc("In welche drei Gruppen teilt man Körper ein?", ["feste Körper, Flüssigkeiten, Gase", "groß, mittel, klein",
   "Pflanzen, Tiere, Steine", "warm, kalt, heiß"], 0,
   "In der Physik heißt jeder Gegenstand Körper. Er kann fest, flüssig oder gasförmig sein.")
match("Ordne jedes Beispiel zu.", [["Stein", "fester Körper"], ["Milch", "Flüssigkeit"], ["Luft im Ballon", "Gas"]],
      "Feste Körper behalten ihre Form. Flüssigkeiten passen sich dem Gefäß an. Gase füllen jeden Raum aus.")
multi("Welche dieser Körper sind Flüssigkeiten?", ["Apfelsaft", "Speiseöl", "Holzwürfel", "Wasserdampf", "Honig"], [0, 1, 4],
      "Saft, Öl und Honig fließen. Holz ist fest, Wasserdampf ist ein Gas.")
match("Ordne jeder Größe ihr Formelzeichen zu.", [["Masse", "m"], ["Volumen", "V"], ["Länge", "l"], ["Temperatur", "ϑ (Theta)"]],
      "Formelzeichen sind Abkürzungen für Größen: m für Masse, V für Volumen, l für Länge, ϑ für Temperatur in °C.")
match("Ordne jeder Größe eine passende Einheit zu.", [["Masse", "Kilogramm (kg)"], ["Volumen", "Liter (l)"],
      ["Länge", "Meter (m)"], ["Temperatur", "Grad Celsius (°C)"]],
      "Jede Größe hat eigene Einheiten. Ein Messwert besteht aus Zahl und Einheit.")
tf("Ein Messwert besteht aus einer Zahl und einer Einheit, zum Beispiel 5 kg.", True,
   "Richtig. Die Zahl allein reicht nicht: 5 kann 5 g oder 5 kg sein.")
cloze("Eine physikalische Größe wird angegeben als Zahlenwert mal ___. Beispiel: m = 3 kg. Dabei ist m das ___.",
      [["Einheit"], ["Formelzeichen", "Zeichen"]], "Größe = Zahlenwert · Einheit. Das Formelzeichen steht davor.")
short("Wie heißt die Größe, die angibt, wie viel Raum ein Körper einnimmt?", ["Volumen", "Rauminhalt"],
      "Das Volumen ist der Raum, den ein Körper einnimmt. Man misst es z. B. in Litern oder Kubikzentimetern.")
short("Wie heißt die Größe, die man mit einer Waage bestimmt?", ["Masse", "die Masse"],
      "Mit der Waage bestimmt man die Masse. Umgangssprachlich sagt man oft „Gewicht“.")
calc("Wie viele Gramm sind 1 kg?", "1000 g", "1 kg = 1000 g. „Kilo“ bedeutet tausend.", "„Kilo“ heißt 1000.")
calc("Rechne um: 2,5 kg = ? g", "2500 g", "2,5 · 1000 = 2500. Also 2,5 kg = 2500 g.", "Mal 1000 rechnen.")
calc("Rechne um: 750 g = ? kg", "0,75 kg", "750 : 1000 = 0,75. Also 750 g = 0,75 kg.", "Durch 1000 teilen.")
calc("Wie viele Milliliter sind 1 Liter?", "1000 ml", "1 l = 1000 ml. „Milli“ bedeutet ein Tausendstel.")
calc("Rechne um: 1,5 l = ? ml", "1500 ml", "1,5 · 1000 = 1500. Eine große Wasserflasche hat 1,5 l = 1500 ml.")
calc("Rechne um: 250 ml = ? l", "0,25 l", "250 : 1000 = 0,25. Ein Glas mit 250 ml enthält einen Viertelliter.")
calc("Wie viele Kubikzentimeter (cm³) sind 1 ml?", "1 cm³", "1 ml = 1 cm³. Ein Würfel mit 1 cm Kantenlänge fasst genau 1 ml.")
calc("Rechne um: 1 l = ? cm³", "1000 cm³", "1 l = 1000 ml = 1000 cm³. Ein Liter passt in einen Würfel mit 10 cm Kantenlänge.")
calc("Rechne um: 3 m = ? cm", "300 cm", "1 m = 100 cm, also 3 m = 300 cm.", "1 m hat 100 cm.")
calc("Rechne um: 45 mm = ? cm", "4,5 cm", "10 mm = 1 cm, also 45 mm = 4,5 cm.")
calc("Rechne um: 2 km = ? m", "2000 m", "1 km = 1000 m, also 2 km = 2000 m.")
calc("Rechne um: 1,2 m = ? cm", "120 cm", "1,2 · 100 = 120. Also 1,2 m = 120 cm.")
calc("Rechne um: 3 t = ? kg", "3000 kg", "1 t = 1000 kg. Also 3 t = 3000 kg.", "t steht für Tonne.")
calc("Rechne um: 500 mg = ? g", "0,5 g", "1 g = 1000 mg, also 500 mg = 0,5 g.")
calc("Im Messzylinder stehen 60 ml Wasser. Ben legt einen Stein hinein, jetzt zeigt er 85 ml. Welches Volumen hat der Stein (in ml)?",
     "25 ml", "Differenzmethode: 85 ml − 60 ml = 25 ml. Der Stein verdrängt 25 ml Wasser, also hat er ein Volumen von 25 cm³.",
     "Rechne: neuer Stand minus alter Stand.")
calc("Vorher 40 ml, nach dem Eintauchen einer Schraube 47 ml. Welches Volumen hat die Schraube in cm³?", "7 cm³",
     "47 ml − 40 ml = 7 ml = 7 cm³.", "1 ml = 1 cm³.")
calc("Ein Becherglas wiegt leer 120 g, mit Wasser 320 g. Wie groß ist die Masse des Wassers in g?", "200 g",
     "320 g − 120 g = 200 g. Die Masse des Gefäßes muss man abziehen.")
calc("Ein Quader ist 5 cm lang, 4 cm breit und 2 cm hoch. Wie groß ist sein Volumen in cm³?", "40 cm³",
     "V = Länge · Breite · Höhe = 5 cm · 4 cm · 2 cm = 40 cm³.", "Multipliziere alle drei Kanten.")
calc("Ein Würfel hat 3 cm Kantenlänge. Wie groß ist sein Volumen in cm³?", "27 cm³", "V = 3 cm · 3 cm · 3 cm = 27 cm³.")
calc("Morgens zeigt das Thermometer 4 °C, mittags 13 °C. Um wie viel Grad ist es wärmer geworden?", "9 °C",
     "13 − 4 = 9. Es ist um 9 Grad wärmer geworden.")
calc("Nachts sind es −3 °C, mittags 5 °C. Um wie viel Grad ist die Temperatur gestiegen?", "8 °C",
     "Von −3 bis 0 sind es 3 Grad, von 0 bis 5 sind es 5 Grad. Zusammen 8 Grad.", "Zähle über die Null hinweg.")
order("Bringe die Schritte der Differenzmethode in die richtige Reihenfolge.",
      ["Wasser in den Messzylinder füllen", "Wasserstand ablesen", "Körper vorsichtig eintauchen", "neuen Wasserstand ablesen",
       "Differenz berechnen"],
      "Mit der Differenzmethode bestimmt man das Volumen unregelmäßig geformter fester Körper.")
mc("Wie liest man den Wasserstand im Messzylinder richtig ab?", ["Augen auf Höhe der Wasseroberfläche, am tiefsten Punkt ablesen",
   "von schräg oben", "von schräg unten", "am höchsten Rand des Wassers am Glas"], 0,
   "Das Wasser bildet am Rand einen kleinen Bogen. Man liest in Augenhöhe am tiefsten Punkt ab.", "Augenhöhe ist wichtig.")
mc("Bei welcher Methode fängt man das überlaufende Wasser auf, um das Volumen eines Körpers zu bestimmen?",
   ["Überlaufmethode", "Differenzmethode", "Filtrieren", "Wiegen"], 0,
   "Bei der Überlaufmethode ist das Gefäß bis zum Rand voll. Das überlaufende Wasser hat dasselbe Volumen wie der Körper.")
mc("Welches Gerät eignet sich am besten, um 50 ml Wasser genau abzumessen?", ["Messzylinder", "Teelöffel", "Eimer", "Lupe"], 0,
   "Ein Messzylinder hat eine feine Skala. Damit misst man Flüssigkeiten genau ab.")
mc("Mit welcher Waage bestimmt man am besten die Masse eines Briefes (etwa 20 g)?", ["Briefwaage oder Küchenwaage",
   "Personenwaage", "Fahrzeugwaage für LKW", "Balkenwaage für Tonnen"], 0,
   "Man wählt ein Messgerät mit passendem Messbereich. Eine Personenwaage ist für 20 g zu ungenau.")
mc("Welche Einheit passt zur Masse eines Elefanten?", ["Tonne (t)", "Milligramm (mg)", "Gramm (g)", "Milliliter (ml)"], 0,
   "Ein Elefant wiegt mehrere Tonnen. Milliliter ist eine Volumeneinheit.")
mc("Welche Einheit passt zum Volumen eines Medikamententropfens?", ["Milliliter (ml) oder weniger", "Kubikmeter (m³)",
   "Kilogramm (kg)", "Kilometer (km)"], 0, "Ein Tropfen hat etwa 0,05 ml. Kubikmeter wären viel zu groß.")
order("Ordne die Massen von klein nach groß.", ["500 mg", "2 g", "1 kg", "1 t"],
      "500 mg = 0,5 g; 2 g; 1 kg = 1000 g; 1 t = 1000 kg.")
order("Ordne die Volumen von klein nach groß.", ["5 ml", "100 cm³", "0,5 l", "2 l"],
      "5 ml; 100 cm³ = 100 ml; 0,5 l = 500 ml; 2 l = 2000 ml.")
tf("1 cm³ und 1 ml sind gleich groß.", True, "Richtig. 1 cm³ = 1 ml.")
tf("Ein Kilogramm Federn hat dieselbe Masse wie ein Kilogramm Eisen.", True,
   "Richtig. Beide haben 1 kg. Die Federn brauchen aber viel mehr Platz, also mehr Volumen.")
tf("Ein Gas hat keine Masse.", False, "Falsch. Auch Luft hat eine Masse. Ein Liter Luft wiegt etwa 1,3 g.")
mc("Wann siedet reines Wasser bei normalem Luftdruck?", ["bei 100 °C", "bei 0 °C", "bei 50 °C", "bei 37 °C"], 0,
   "Bei 100 °C siedet Wasser. Bei 0 °C gefriert es.")
mc("Welche Temperatur hat ein gesunder Mensch ungefähr?", ["etwa 37 °C", "etwa 20 °C", "etwa 50 °C", "etwa 0 °C"], 0,
   "Die normale Körpertemperatur liegt bei etwa 37 °C. Ab etwa 38 °C spricht man von Fieber.")
cloze("Wasser gefriert bei ___ °C und siedet bei ___ °C.", [["0"], ["100"]],
      "Diese beiden Punkte hat Anders Celsius für seine Temperaturskala genutzt.")
mc("Warum ist es wichtig, im Alltag Volumen und Masse zu messen?", ["z. B. beim Backen, beim Tanken und beim Dosieren von Medizin",
   "Es ist nie wichtig.", "Nur Forscher brauchen das.", "Nur zum Spaß."], 0,
   "Ob Rezept, Benzin oder Hustensaft: Ohne genaue Mengen geht es nicht.")
free("Ben hat einen unregelmäßig geformten Stein. Beschreibe, wie er dessen Volumen mit einem Messzylinder bestimmen kann.",
     "Ben füllt Wasser in den Messzylinder und liest den Stand ab, z. B. 50 ml. Dann taucht er den Stein ganz ein und liest erneut ab, "
     "z. B. 70 ml. Die Differenz 20 ml ist das Volumen des Steins, also 20 cm³.",
     ["Wasserstand vorher und nachher", "Differenz als Volumen"])
calc("Ein Glas fasst 200 ml. Wie viele Gläser kann man aus einer 1-l-Flasche füllen?", "5 Gläser",
     "1 l = 1000 ml. 1000 ml : 200 ml = 5.", "Rechne zuerst Liter in Milliliter um.")
# ------------------------------------------------------------------ Stoffe und ihre Eigenschaften
topic("stoffe")
tf("Körper und Stoff bedeuten in den Naturwissenschaften dasselbe.", False,
   "Falsch. Ein Körper ist ein Gegenstand (z. B. ein Löffel). Der Stoff ist das Material, aus dem er besteht (z. B. Eisen).")
match("Ordne jedem Körper den Stoff zu, aus dem er meist besteht.",
      [["Fensterscheibe", "Glas"], ["Nagel", "Eisen"], ["Bleistift-Mine", "Grafit"], ["Getränkedose", "Aluminium"], ["Tisch", "Holz"]],
      "Der Körper ist der Gegenstand, der Stoff das Material. Eine Mine besteht aus Grafit und Ton, nicht aus Blei.")
mc("Welches ist ein Stoff und kein Körper?", ["Kupfer", "Kupferkabel", "Münze", "Kochtopf"], 0,
   "Kupfer ist ein Stoff. Kabel, Münze und Topf sind Gegenstände, also Körper.")
multi("Welche Eigenschaften kann man mit den Sinnen wahrnehmen?", ["Farbe", "Geruch", "Oberfläche (glatt oder rau)",
      "elektrische Leitfähigkeit", "Siedetemperatur"], [0, 1, 2],
      "Farbe, Geruch und Oberfläche erkennt man mit Augen, Nase und Haut. Leitfähigkeit und Siedetemperatur braucht Hilfsmittel.")
multi("Welche Eigenschaften ermittelt man mit Hilfsmitteln?", ["elektrische Leitfähigkeit", "Löslichkeit in Wasser", "Magnetismus",
      "Schmelztemperatur", "Farbe"], [0, 1, 2, 3],
      "Leitfähigkeit prüft man mit einem Stromkreis, Löslichkeit mit Wasser, Magnetismus mit einem Magneten, Schmelztemperatur mit dem Thermometer.")
mc("Welcher Stoff wird von einem Magneten angezogen?", ["Eisen", "Kupfer", "Aluminium", "Holz"], 0,
   "Eisen (und Nickel und Cobalt) werden angezogen. Kupfer und Aluminium sind zwar Metalle, aber nicht magnetisch.")
tf("Alle Metalle werden von einem Magneten angezogen.", False,
   "Falsch. Nur wenige Metalle wie Eisen, Nickel und Cobalt. Aluminium, Kupfer, Gold und Silber nicht.", "Denke an eine Getränkedose aus Aluminium.")
multi("Welche Gegenstände werden von einem Magneten angezogen?", ["Eisennagel", "Büroklammer aus Stahl", "Aluminiumfolie",
      "Kupfermünze ohne Eisenkern", "Radiergummi"], [0, 1],
      "Stahl besteht größtenteils aus Eisen. Aluminium, reines Kupfer und Gummi sind nicht magnetisch.")
mc("Mit welchem Gerät prüft man, ob ein Stoff den elektrischen Strom leitet?", ["mit einem Stromkreis aus Batterie, Lämpchen und Kabeln",
   "mit einer Lupe", "mit einem Thermometer", "mit einer Waage"], 0,
   "Man baut den Stoff in den Stromkreis ein. Leuchtet das Lämpchen, leitet der Stoff.")
multi("Welche Stoffe leiten den elektrischen Strom gut?", ["Kupfer", "Eisen", "Aluminium", "Kunststoff", "Glas"], [0, 1, 2],
      "Metalle leiten Strom gut. Kunststoff und Glas sind Isolatoren.")
mc("Warum sind Stromkabel innen aus Kupfer und außen mit Kunststoff ummantelt?",
   ["Kupfer leitet den Strom, Kunststoff isoliert und schützt vor Stromschlägen.", "Kupfer ist billig und Kunststoff ist schön bunt.",
    "Kunststoff leitet den Strom besser als Kupfer.", "Weil Kupfer magnetisch ist."], 0,
   "Hier passt die Eigenschaft zur Verwendung: leitend innen, isolierend außen.")
mc("Warum haben Kochtöpfe oft Griffe aus Kunststoff oder Holz?", ["Diese Stoffe leiten Wärme schlecht.",
   "Diese Stoffe sind magnetisch.", "Diese Stoffe sind besonders schwer.", "Diese Stoffe leiten Wärme besonders gut."], 0,
   "Holz und Kunststoff leiten die Wärme schlecht. So verbrennt man sich nicht die Finger.")
mc("Warum bestehen Kochtöpfe selbst meist aus Metall?", ["Metall leitet die Wärme gut zum Essen.", "Metall ist durchsichtig.",
   "Metall löst sich in Wasser.", "Metall ist leicht entzündbar."], 0,
   "Metalle sind gute Wärmeleiter. Die Hitze der Herdplatte gelangt schnell ins Essen.")
match("Ordne jeder Eigenschaft einen passenden Stoff zu.", [["löst sich in Wasser", "Zucker"], ["wird vom Magneten angezogen", "Eisen"],
      ["durchsichtig und hart", "Glas"], ["brennbar", "Holz"]],
      "Zucker ist wasserlöslich, Eisen magnetisch, Glas durchsichtig, Holz brennbar.")
multi("Welche Stoffe lösen sich gut in Wasser?", ["Kochsalz", "Zucker", "Sand", "Speiseöl", "Kreide"], [0, 1],
      "Salz und Zucker lösen sich. Sand, Öl und Kreide lösen sich in Wasser praktisch nicht.")
tf("Speiseöl löst sich in Wasser.", False, "Falsch. Öl schwimmt als Schicht oben auf dem Wasser.")
mc("Bei welcher Temperatur schmilzt Eis?", ["0 °C", "100 °C", "−20 °C", "37 °C"], 0,
   "Die Schmelztemperatur von Eis ist 0 °C. Sie ist eine typische Eigenschaft des Stoffes Wasser.")
short("Wie heißt die Temperatur, bei der ein fester Stoff flüssig wird?", ["Schmelztemperatur", "Schmelzpunkt", "Schmelztemp"],
      "Die Schmelztemperatur ist für jeden Reinstoff verschieden. Eisen schmilzt z. B. erst bei etwa 1540 °C.")
short("Wie heißt die Temperatur, bei der eine Flüssigkeit siedet?", ["Siedetemperatur", "Siedepunkt"],
      "Wasser hat eine Siedetemperatur von 100 °C, Ethanol (Alkohol) von etwa 78 °C.")
mc("Welcher Stoff hat die niedrigste Siedetemperatur?", ["Ethanol (etwa 78 °C)", "Wasser (100 °C)", "Speiseöl (über 200 °C)",
   "Eisen (etwa 2860 °C)"], 0, "Ethanol siedet schon bei etwa 78 °C, also früher als Wasser.")
match("Ordne die Aggregatzustände bei Zimmertemperatur zu.", [["Kupfer", "fest"], ["Wasser", "flüssig"], ["Sauerstoff", "gasförmig"]],
      "Bei etwa 20 °C ist Kupfer fest, Wasser flüssig und Sauerstoff gasförmig.")
mc("Was ist ein Reinstoff?", ["ein Stoff, der nur aus einer Teilchensorte besteht", "ein Stoff, der besonders sauber ist",
   "eine Mischung aus vielen Stoffen", "ein Stoff, der nicht brennt"], 0,
   "Ein Reinstoff besteht aus einer Sorte Teilchen und hat feste Eigenschaften, z. B. eine bestimmte Siedetemperatur.")
multi("Welche Stoffe sind Reinstoffe?", ["destilliertes Wasser", "Eisen", "Zucker", "Limonade", "Luft"], [0, 1, 2],
      "Limonade und Luft sind Gemische aus mehreren Stoffen.")
tf("Jeder Reinstoff hat eine ganz bestimmte Kombination von Eigenschaften, an der man ihn erkennen kann.", True,
   "Richtig. Wie ein Steckbrief: Farbe, Schmelztemperatur, Löslichkeit usw. zusammen verraten den Stoff.")
mc("Ben hat zwei weiße Pulver: Zucker und Mehl. Wie kann er sie im Labor sicher unterscheiden, ohne zu probieren?",
   ["Er gibt beide in Wasser: Zucker löst sich, Mehl nicht.", "Er schmeckt beide.", "Er vergleicht die Farbe.", "Er hält einen Magneten daran."], 0,
   "Beide sind weiß und nicht magnetisch. Die Löslichkeit in Wasser ist unterschiedlich.")
mc("Warum werden Fensterscheiben aus Glas gemacht?", ["Glas ist durchsichtig.", "Glas ist magnetisch.", "Glas leitet Strom.",
   "Glas ist weich."], 0, "Die Durchsichtigkeit ist die wichtigste Eigenschaft für ein Fenster.")
mc("Warum baut man Flugzeuge oft aus Aluminium?", ["Aluminium ist leicht und stabil.", "Aluminium ist magnetisch.",
   "Aluminium ist durchsichtig.", "Aluminium ist flüssig."], 0, "Wenig Masse bei hoher Festigkeit ist für Flugzeuge wichtig.")
match("Ordne die Verwendung der passenden Eigenschaft zu.", [["Kabel", "leitet Strom"], ["Topflappen", "leitet Wärme schlecht"],
      ["Zucker im Tee", "löst sich in Wasser"], ["Kühlschrankmagnet am Kühlschrank", "Tür enthält Eisen"]],
      "Die Eigenschaften eines Stoffes bestimmen, wofür man ihn verwenden kann.")
cloze("Kupfer leitet den elektrischen ___ und die ___ gut. Deshalb nutzt man es für Kabel.", [["Strom"], ["Wärme"]],
      "Metalle wie Kupfer sind gute Leiter für Strom und Wärme.")
cloze("Eisen, Nickel und ___ werden von einem Magneten angezogen.", [["Cobalt", "Kobalt"]],
      "Diese drei Metalle nennt man ferromagnetisch. Man muss sich aber vor allem Eisen merken.")
mc("Woran erkennt man Metalle meist ohne Hilfsmittel?", ["metallischer Glanz", "sie riechen stark", "sie sind immer durchsichtig",
   "sie sind immer flüssig"], 0, "Metalle glänzen, wenn ihre Oberfläche blank ist. Quecksilber ist das einzige flüssige Metall bei Zimmertemperatur.")
tf("Holz leitet den elektrischen Strom (trocken) praktisch nicht.", True,
   "Richtig. Trockenes Holz ist ein Isolator. Nasses Holz kann aber etwas leiten.")
mc("Mia untersucht einen Löffel: Er glänzt, leitet Strom und wird vom Magneten angezogen. Aus welchem Stoff besteht er wahrscheinlich?",
   ["Stahl (Eisen)", "Kunststoff", "Holz", "Aluminium"], 0,
   "Glanz und Leitfähigkeit deuten auf Metall. Magnetisch ist von den genannten nur Stahl.")
mc("Welche Eigenschaft hat Kunststoff meist?", ["leitet Strom nicht", "wird vom Magneten angezogen", "glänzt immer metallisch",
   "löst sich in Wasser"], 0, "Kunststoffe sind Isolatoren. Deshalb ummanteln sie Kabel und Stecker.")
short("Wie nennt man einen Stoff, der den elektrischen Strom nicht leitet?", ["Isolator", "Nichtleiter"],
      "Isolatoren sind z. B. Kunststoff, Glas, Gummi und trockenes Holz.")
mc("Wie heißen die drei Zustände, in denen ein Stoff vorkommen kann?", ["fest, flüssig, gasförmig", "hart, weich, zäh",
   "heiß, warm, kalt", "rot, grün, blau"], 0, "Diese drei Zustände heißen Aggregatzustände.")
spell("Schreibe den Fachbegriff richtig: Fest, flüssig und gasförmig sind die drei A…zustände.", ["Aggregatzustände", "Aggregatzustand"],
      "Aggregat schreibt man mit zwei g. Der Begriff kommt aus dem Lateinischen.", "Zwei g in der Mitte.")
mc("Mit welchem Sinn sollte man im Labor KEINE Stoffeigenschaften prüfen?", ["Schmecken", "Sehen", "Tasten (mit Handschuhen)",
   "vorsichtig Riechen"], 0, "Im Labor wird nie geschmeckt. Viele Stoffe sind giftig oder ätzend.")
multi("Welche Stoffe sind Metalle?", ["Gold", "Kupfer", "Eisen", "Glas", "Schwefel"], [0, 1, 2],
      "Gold, Kupfer und Eisen sind Metalle. Glas und Schwefel sind keine Metalle.")
tf("Gold rostet nicht und wird deshalb für Schmuck verwendet.", True,
   "Richtig. Gold reagiert kaum mit Luft und Wasser. Es bleibt lange glänzend.")
mc("Warum rosten Fahrradketten aus Eisen, wenn sie nass werden?", ["Eisen reagiert mit Sauerstoff und Wasser zu Rost.",
   "Wasser ist magnetisch.", "Eisen löst sich in Wasser auf.", "Die Kette wird zu Kupfer."], 0,
   "Rost ist ein neuer Stoff. Deshalb ölt man die Kette und hält sie trocken.")
match("Ordne den Werkstoff seinem typischen Gegenstand zu.", [["Gummi", "Fahrradschlauch"], ["Porzellan", "Tasse"],
      ["Wolle", "Pullover"], ["Beton", "Brückenpfeiler"]],
      "Jeder Werkstoff wird wegen seiner Eigenschaften genutzt: Gummi ist elastisch, Beton sehr fest.")
mc("Welcher Stoff ist bei Zimmertemperatur flüssig und ein Metall?", ["Quecksilber", "Eisen", "Aluminium", "Wasser"], 0,
   "Quecksilber ist das einzige Metall, das bei Zimmertemperatur flüssig ist. Es ist giftig.")
cloze("Ein ___ besteht nur aus einer Sorte Teilchen, ein Stoffgemisch aus ___ Sorten.", [["Reinstoff"], ["mehreren", "verschiedenen", "mehr als einer", "vielen"]],
      "Reinstoffe und Stoffgemische unterscheiden sich in der Zahl der Teilchensorten.")
order("Ordne die Stoffe nach ihrer Schmelztemperatur, die niedrigste zuerst.", ["Eis (0 °C)", "Kerzenwachs (etwa 60 °C)",
      "Zinn (etwa 230 °C)", "Eisen (etwa 1540 °C)"], "Je höher die Schmelztemperatur, desto mehr Hitze braucht man zum Schmelzen.")
mc("Warum schwimmt Holz auf Wasser, ein Stein geht aber unter?", ["Holz ist bei gleichem Volumen leichter als Wasser, Stein schwerer.",
   "Holz ist größer als jeder Stein.", "Stein ist magnetisch.", "Holz ist wasserlöslich."], 0,
   "Entscheidend ist, wie schwer ein Stoff im Vergleich zu gleich viel Wasser ist. Das nennt man Dichte.")
free("Erkläre am Beispiel einer Bratpfanne, wie die Eigenschaften von Stoffen und ihre Verwendung zusammenhängen.",
     "Die Pfanne besteht aus Metall, weil Metall die Wärme gut von der Herdplatte zum Essen leitet. Der Griff ist aus Kunststoff oder "
     "Holz, weil diese Stoffe Wärme schlecht leiten. So verbrennt man sich nicht.",
     ["Metall leitet Wärme gut", "Griff leitet Wärme schlecht, Schutz"])
mc("Welche Eigenschaft hilft, Eisenspäne aus einem Gemisch mit Sand zu holen?", ["Magnetismus", "Farbe", "Geruch", "Löslichkeit"], 0,
   "Eisen wird vom Magneten angezogen, Sand nicht. So nutzt man eine Stoffeigenschaft zum Trennen.")
# ------------------------------------------------------------------ Teilchenmodell
topic("teilchen")
tf("Alle Stoffe bestehen aus winzig kleinen Teilchen.", True,
   "Richtig. Die Teilchen sind so klein, dass man sie selbst mit einem normalen Mikroskop nicht sieht.")
mc("Wie stellt man die kleinsten Teilchen im Teilchenmodell dar?", ["als kleine Kugeln", "als Würfel mit Gesicht",
   "als Wellenlinien", "als Sterne"], 0, "Im Kugelteilchenmodell ist jedes Teilchen eine kleine Kugel.")
multi("Was gilt im Teilchenmodell?", ["Teilchen eines Stoffes sind untereinander gleich.", "Teilchen bewegen sich ständig.",
      "Zwischen den Teilchen ist leerer Raum.", "Teilchen eines Stoffes haben verschiedene Farben.", "Teilchen stehen völlig still."],
      [0, 1, 2], "Gleiche Teilchen, ständige Bewegung und Abstände: Das sind die Grundideen des Teilchenmodells.")
match("Ordne die Anordnung der Teilchen dem Aggregatzustand zu.",
      [["fest", "dicht und regelmäßig, schwingen am Platz"], ["flüssig", "dicht, aber gegeneinander verschiebbar"],
       ["gasförmig", "weit voneinander entfernt, schnell und frei beweglich"]],
      "Je mehr Abstand und Bewegung die Teilchen haben, desto „lockerer“ ist der Aggregatzustand.")
mc("In welchem Aggregatzustand bewegen sich die Teilchen am schnellsten?", ["gasförmig", "flüssig", "fest", "überall gleich"], 0,
   "In Gasen sind die Teilchen am schnellsten und weit voneinander entfernt.")
mc("Warum behält ein Eiswürfel seine Form?", ["Die Teilchen sind fest an ihren Plätzen und schwingen nur.",
   "Die Teilchen bewegen sich frei durch den Raum.", "Eis hat keine Teilchen.", "Die Teilchen sind größer als bei Wasser."], 0,
   "Im festen Zustand halten die Teilchen zusammen und bleiben auf ihren Plätzen.")
mc("Warum nimmt Wasser die Form jedes Gefäßes an?", ["Die Teilchen sind gegeneinander verschiebbar.",
   "Die Teilchen sind fest verbunden.", "Wasserteilchen sind eckig.", "Wasser hat keine Masse."], 0,
   "In Flüssigkeiten können die Teilchen aneinander vorbeigleiten. Deshalb fließt Wasser.")
tf("Wassereis-Teilchen sind kleiner als die Teilchen von flüssigem Wasser.", False,
   "Falsch. Es sind dieselben Teilchen. Nur Anordnung und Bewegung ändern sich.", "Eis und Wasser sind derselbe Stoff.")
match("Ordne den Übergängen ihren Namen zu.", [["fest → flüssig", "Schmelzen"], ["flüssig → fest", "Erstarren (Gefrieren)"],
      ["flüssig → gasförmig", "Verdampfen"], ["gasförmig → flüssig", "Kondensieren"]],
      "Bei Wasser sagt man statt Erstarren meist Gefrieren.")
short("Wie heißt der Übergang von flüssig zu gasförmig?", ["Verdampfen", "Verdunsten", "Sieden"],
      "Beim Verdampfen werden die Teilchen so schnell, dass sie die Flüssigkeit verlassen. Unterhalb der Siedetemperatur nennt man es Verdunsten.")
short("Wie heißt der Übergang von gasförmig zu flüssig?", ["Kondensieren", "Kondensation"],
      "Beim Kondensieren werden Gasteilchen langsamer und lagern sich wieder dichter zusammen.")
short("Wie heißt der Übergang von fest zu flüssig?", ["Schmelzen"], "Eis schmilzt bei 0 °C zu Wasser.")
short("Wie heißt bei Wasser der Übergang von flüssig zu fest?", ["Gefrieren", "Erstarren"],
      "Wasser gefriert bei 0 °C zu Eis.")
mc("Was passiert mit den Teilchen, wenn man einen Stoff erwärmt?", ["Sie bewegen sich schneller.", "Sie werden größer.",
   "Sie werden weniger.", "Sie bleiben stehen."], 0,
   "Wärme lässt die Teilchen schneller schwingen und sich bewegen. Die Teilchen selbst wachsen nicht.")
mc("Was passiert mit den Teilchen, wenn ein Gas abgekühlt wird?", ["Sie werden langsamer und kommen sich näher.",
   "Sie werden schneller.", "Sie verschwinden.", "Sie werden größer."], 0,
   "Beim Abkühlen werden die Teilchen langsamer. Irgendwann kondensiert das Gas.")
mc("Am kalten Badezimmerspiegel bilden sich nach dem Duschen Tröpfchen. Wie heißt der Vorgang?",
   ["Kondensieren", "Schmelzen", "Verdampfen", "Gefrieren"], 0,
   "Wasserdampf trifft auf den kalten Spiegel, kühlt ab und wird wieder flüssig.")
mc("Eine Pfütze ist nach einem sonnigen Tag verschwunden. Was ist mit dem Wasser passiert?", ["Es ist verdunstet.",
   "Es ist kondensiert.", "Es ist gefroren.", "Es ist geschmolzen."], 0,
   "Wasser kann auch unter 100 °C in die Luft übergehen. Das nennt man Verdunsten.")
order("Ordne die Vorgänge, wenn man einen Eiswürfel im Topf immer weiter erhitzt.", ["Eis ist fest", "Eis schmilzt",
      "Wasser ist flüssig", "Wasser siedet und verdampft", "Wasserdampf ist gasförmig"],
      "Erst schmilzt das Eis bei 0 °C, dann siedet das Wasser bei 100 °C.")
cloze("Beim Erwärmen bewegen sich die Teilchen ___. Wird Eis erwärmt, ___ es bei 0 °C.", [["schneller"], ["schmilzt"]],
      "Mehr Wärme bedeutet mehr Bewegung der Teilchen.")
cloze("Wasserdampf an einer kalten Scheibe wird wieder flüssig. Diesen Vorgang nennt man ___.", [["Kondensieren", "Kondensation"]],
      "Im Unterricht zeigt man das mit einer kalten Glasscheibe über kochendem Wasser.")
mc("Lea legt einen Teebeutel in heißes Wasser. Ohne Umrühren färbt sich das Wasser langsam. Warum?",
   ["Die Teilchen bewegen sich ständig und verteilen sich.", "Das Wasser ist magnetisch.", "Der Teebeutel schmilzt.",
    "Die Farbe ist schwerer als Wasser."], 0, "Die ständige Teilchenbewegung sorgt dafür, dass sich Stoffe von selbst mischen.")
mc("In welchem Wasser verteilt sich Tinte schneller?", ["in heißem Wasser", "in kaltem Wasser", "in beiden gleich schnell",
   "in Eiswasser"], 0, "In heißem Wasser bewegen sich die Teilchen schneller. Deshalb verteilt sich die Tinte schneller.")
tf("Der Geruch von Parfüm verteilt sich im Raum, weil sich die Gasteilchen ständig bewegen.", True,
   "Richtig. Die Duftteilchen fliegen durcheinander und erreichen so auch weit entfernte Nasen.")
mc("Warum kann man Luft in einer Spritze zusammendrücken, Wasser aber kaum?",
   ["Zwischen Gasteilchen ist viel Platz, zwischen Flüssigkeitsteilchen kaum.", "Luft hat keine Teilchen.",
    "Wasserteilchen sind magnetisch.", "Luftteilchen sind weich."], 0, "Gasteilchen haben große Abstände. Man kann sie näher zusammenschieben.")
mc("Was beschreibt das Teilchenmodell NICHT?", ["die Farbe der einzelnen Teilchen", "die Bewegung der Teilchen",
   "die Abstände zwischen den Teilchen", "die Anordnung der Teilchen"], 0,
   "Einzelne Teilchen haben keine Farbe wie die Kugeln im Modell. Das Modell vereinfacht.", "Ein Modell kann nicht alles zeigen.")
tf("Im Modell sind die Teilchen eines Stoffes gleich groß und gleich schwer.", True,
   "Richtig. Teilchen eines Reinstoffes sind gleich. Teilchen verschiedener Stoffe unterscheiden sich.")
mc("Wie erklärt das Teilchenmodell, dass sich Zucker in Wasser auflöst?", ["Zuckerteilchen verteilen sich zwischen den Wasserteilchen.",
   "Zuckerteilchen verschwinden.", "Zucker wird zu Wasser.", "Wasserteilchen werden süß."], 0,
   "Die Zuckerteilchen sind noch da, nur gleichmäßig verteilt. Deshalb schmeckt das Wasser süß.")
tf("Wenn sich Zucker in Wasser löst, verschwindet der Zucker.", False,
   "Falsch. Der Zucker ist nur fein verteilt. Lässt man das Wasser verdampfen, bleibt er übrig.")
mc("Ben gibt 100 ml Wasser und 100 ml Ethanol zusammen. Er misst weniger als 200 ml. Wie erklärt man das?",
   ["Die kleineren Teilchen schlüpfen in Lücken zwischen den größeren.", "Ein Teil verschwindet.", "Er hat falsch gemessen.",
    "Das Gemisch wird fest."], 0,
   "Das zeigt man im Modell mit Erbsen und Senfkörnern: Zusammen haben sie weniger Volumen als einzeln.")
mc("Warum werden Schienen mit kleinen Lücken verlegt?", ["Im Sommer dehnen sie sich aus.", "Damit Regen abfließt.",
   "Damit es lauter klingt.", "Damit sie leichter sind."], 0,
   "Bei Wärme schwingen die Teilchen stärker und brauchen mehr Platz. Die Schiene wird länger.")
tf("Die meisten Stoffe dehnen sich beim Erwärmen aus.", True,
   "Richtig. Die Teilchen bewegen sich stärker und brauchen mehr Platz.")
mc("Warum platzt eine volle, verschlossene Glasflasche mit Wasser im Gefrierschrank?", ["Wasser dehnt sich beim Gefrieren aus.",
   "Eis ist leichter als Glas.", "Glas schmilzt in der Kälte.", "Wasser zieht sich beim Gefrieren stark zusammen."], 0,
   "Wasser ist eine Ausnahme: Eis braucht mehr Platz als flüssiges Wasser. Deshalb schwimmt Eis auch auf dem Wasser.")
mc("Warum schwimmt ein Eiswürfel im Glas oben?", ["Eis ist leichter als die gleiche Menge flüssiges Wasser.",
   "Eis ist schwerer als Wasser.", "Eis enthält Luftballons.", "Eis ist magnetisch."], 0,
   "Beim Gefrieren nimmt Wasser mehr Raum ein. Deshalb ist Eis leichter als gleich viel Wasser.")
match("Ordne die Beobachtung dem Vorgang zu.", [["Butter in der Pfanne wird flüssig", "Schmelzen"],
      ["Wäsche trocknet auf der Leine", "Verdunsten"], ["Brille beschlägt beim Betreten des warmen Raums", "Kondensieren"],
      ["Pfütze wird im Winter zu Eis", "Gefrieren"]],
      "Alltagsbeobachtungen lassen sich mit den Fachbegriffen der Aggregatzustandsänderungen beschreiben.")
mc("Was ist der Unterschied zwischen Verdunsten und Sieden?", ["Verdunsten geschieht unterhalb der Siedetemperatur, Sieden genau bei ihr.",
   "Es gibt keinen Unterschied.", "Sieden geschieht nur bei Eis.", "Verdunsten geschieht nur bei 100 °C."], 0,
   "Beim Sieden bilden sich Blasen im ganzen Wasser. Verdunsten geschieht still an der Oberfläche.")
tf("Wasserdampf ist unsichtbar. Die weiße „Wolke“ über dem Kochtopf sind schon wieder winzige Wassertröpfchen.", True,
   "Richtig. Der weiße Nebel entsteht, wenn der Dampf in der kühleren Luft kondensiert.")
cloze("In einem festen Stoff sind die Teilchen ___ angeordnet. In einem Gas sind die Abstände zwischen den Teilchen sehr ___.",
      [["regelmäßig", "dicht", "geordnet", "dicht und regelmäßig"], ["groß", "weit"]],
      "Feststoff: dicht und geordnet. Gas: weit verteilt.")
mc("Welcher Vorgang ist das Gegenteil von Schmelzen?", ["Erstarren", "Verdampfen", "Kondensieren", "Lösen"], 0,
   "Schmelzen: fest → flüssig. Erstarren: flüssig → fest.")
mc("Welcher Vorgang ist das Gegenteil von Verdampfen?", ["Kondensieren", "Schmelzen", "Erstarren", "Sieden"], 0,
   "Verdampfen: flüssig → gasförmig. Kondensieren: gasförmig → flüssig.")
tf("Beim Schmelzen von Eis entsteht ein neuer Stoff.", False,
   "Falsch. Eis und Wasser sind derselbe Stoff. Nur der Aggregatzustand ändert sich.")
mc("Woher kommt der Tau morgens auf dem Gras?", ["Wasserdampf aus der Luft kondensiert an den kühlen Halmen.",
   "Das Gras schwitzt Regen aus.", "Es hat nachts geschneit.", "Der Boden schmilzt."], 0,
   "Nachts kühlt es ab. Der unsichtbare Wasserdampf der Luft kondensiert zu Tröpfchen.")
mc("Welcher Aggregatzustand hat kein festes Volumen und keine feste Form?", ["gasförmig", "flüssig", "fest", "alle haben ein festes Volumen"], 0,
   "Gase füllen jeden Raum ganz aus. Flüssigkeiten haben ein festes Volumen, aber keine feste Form.")
mc("Welcher Aggregatzustand hat ein festes Volumen, aber keine feste Form?", ["flüssig", "fest", "gasförmig", "keiner"], 0,
   "Ein Liter Wasser bleibt ein Liter, passt sich aber jedem Gefäß an.")
spell("Schreibe richtig: Der Übergang gasförmig → flüssig heißt K…", ["Kondensieren"],
      "Kondensieren schreibt man mit „ns“: Kon-den-sie-ren.", "Achte auf „-ns-“.")
order("Ordne die Aggregatzustände nach dem Abstand der Teilchen, den kleinsten zuerst.", ["fest", "flüssig", "gasförmig"],
      "Bei Wasser ist das Eis eine Ausnahme, im Modell gilt aber diese Reihenfolge.")
mc("Was zeigt man mit dem Modell „Erbsen und Senfkörner mischen“?", ["Beim Mischen können kleine Teilchen in Lücken großer Teilchen passen.",
   "Erbsen sind gesund.", "Senfkörner sind magnetisch.", "Teilchen wachsen beim Mischen."], 0,
   "Das Modell erklärt, warum Ethanol und Wasser zusammen weniger Volumen haben.")
free("Erkläre mit dem Teilchenmodell, warum sich ein Tropfen Tinte in Wasser ohne Umrühren verteilt.",
     "Alle Teilchen bewegen sich ständig. Die Tintenteilchen stoßen mit Wasserteilchen zusammen und wandern zwischen sie. "
     "So verteilen sie sich nach und nach im ganzen Glas. In warmem Wasser geht das schneller.",
     ["ständige Teilchenbewegung", "Teilchen verteilen sich zwischen Wasserteilchen"])
mc("Warum trocknet nasse Wäsche bei Wind und Sonne schneller?", ["Wärme und Wind helfen den Wasserteilchen, in die Luft zu gelangen.",
   "Der Wind presst das Wasser in den Stoff.", "Die Sonne macht das Wasser schwerer.", "Wind kühlt die Wäsche, deshalb gefriert sie."], 0,
   "Wärme macht die Teilchen schneller, der Wind trägt die feuchte Luft weg. So verdunstet das Wasser schneller.")
# ------------------------------------------------------------------ Stoffgemische und Trennen
topic("trennen")
mc("Was ist ein Stoffgemisch?", ["eine Mischung aus zwei oder mehr Reinstoffen", "ein einziger reiner Stoff",
   "ein Stoff, der brennt", "ein Gerät zum Mischen"], 0, "Im Stoffgemisch sind verschiedene Teilchensorten vermischt.")
multi("Welche dieser Stoffe sind Stoffgemische?", ["Luft", "Salzwasser", "Müsli", "Eisen", "destilliertes Wasser"], [0, 1, 2],
      "Luft, Salzwasser und Müsli enthalten mehrere Stoffe. Eisen und destilliertes Wasser sind Reinstoffe.")
match("Ordne zu: Reinstoff oder Stoffgemisch?", [["Zuckerwasser", "Stoffgemisch"], ["Zucker", "Reinstoff"]],
      "Zuckerwasser besteht aus Zucker und Wasser. Zucker allein ist ein Reinstoff.")
multi("Aus welchen Gasen besteht Luft hauptsächlich?", ["Stickstoff", "Sauerstoff", "Kohlenstoffdioxid (in kleiner Menge)", "Wasserstoff in großer Menge",
      "Helium als Hauptbestandteil"], [0, 1, 2],
      "Luft ist ein Gasgemisch: etwa 78 % Stickstoff, 21 % Sauerstoff und sehr wenig Kohlenstoffdioxid.")
mc("Welches Gas macht den größten Anteil der Luft aus?", ["Stickstoff", "Sauerstoff", "Kohlenstoffdioxid", "Wasserdampf"], 0,
   "Etwa vier Fünftel (78 %) der Luft sind Stickstoff.")
mc("Wie viel Prozent der Luft sind ungefähr Sauerstoff?", ["etwa 21 %", "etwa 78 %", "etwa 1 %", "etwa 50 %"], 0,
   "Rund ein Fünftel der Luft ist Sauerstoff. Den brauchen wir zum Atmen.")
tf("Ethanol-Wasser-Lösung ist ein Reinstoff.", False, "Falsch. Sie besteht aus zwei Stoffen: Ethanol und Wasser. Also ein Stoffgemisch.")
cloze("Im Teilchenmodell zeigt man Zuckerwasser mit ___ Sorten von Kugeln, reines Wasser mit ___ Sorte.",
      [["zwei", "2"], ["einer", "1", "eine"]], "Jede Teilchensorte bekommt im Modell eine eigene Farbe.")
match("Ordne jedem Trennverfahren die genutzte Eigenschaft zu.",
      [["Sieben", "Teilchengröße"], ["Magnettrennung", "Magnetismus"], ["Eindampfen", "Siedetemperatur"],
       ["Sedimentieren", "Stoff setzt sich ab, weil er schwerer ist"]],
      "Trennverfahren nutzen Unterschiede in den Eigenschaften der Stoffe.")
mc("Wie trennt man Eisenspäne von Sand am einfachsten?", ["mit einem Magneten", "durch Filtrieren", "durch Eindampfen", "mit Wasser"], 0,
   "Eisen ist magnetisch, Sand nicht.")
mc("Wie trennt man Kies von Sand?", ["mit einem Sieb", "mit einem Magneten", "durch Eindampfen", "durch Chromatographie"], 0,
   "Kieskörner sind größer als Sandkörner. Das Sieb hält die großen zurück.")
order("Ein Gemisch aus Eisenspänen, Sand und Kies soll getrennt werden. Ordne eine sinnvolle Reihenfolge.",
      ["Eisenspäne mit dem Magneten herausziehen", "Rest durch ein Sieb schütten", "Kies bleibt im Sieb, Sand fällt hindurch"],
      "Zuerst nutzt man den Magnetismus, dann die Korngröße.")
mc("Wie bekommt man das Salz aus Salzwasser zurück?", ["durch Eindampfen", "durch Filtrieren", "mit einem Magneten", "durch Sieben"], 0,
   "Das Wasser verdampft, das Salz bleibt zurück. Ein Filter hält gelöstes Salz nicht auf.")
tf("Mit einem Filter kann man gelöstes Salz aus Wasser entfernen.", False,
   "Falsch. Gelöste Salzteilchen sind so klein, dass sie durch den Filter gehen. Man muss eindampfen.")
mc("Wie trennt man Sand aus schmutzigem Wasser?", ["durch Filtrieren", "durch Eindampfen allein", "mit einem Magneten",
   "durch Schütteln"], 0, "Der Filter hält die Sandkörner zurück, das Wasser läuft durch.")
short("Wie heißt die klare Flüssigkeit, die beim Filtrieren durch den Filter läuft?", ["Filtrat"],
      "Was durch den Filter läuft, heißt Filtrat. Was im Filter bleibt, heißt Rückstand.")
short("Wie heißt das, was beim Filtrieren im Filter zurückbleibt?", ["Rückstand", "Filterrückstand"],
      "Der Rückstand bleibt im Filterpapier liegen.")
mc("Was bedeutet Sedimentieren?", ["Feste Teilchen setzen sich am Boden ab.", "Eine Flüssigkeit verdampft.",
   "Ein Stoff wird magnetisch.", "Man sortiert mit der Hand."], 0,
   "Lässt man schlammiges Wasser stehen, sinkt der Schlamm nach unten. Das ist das Sedimentieren.")
mc("Was bedeutet Dekantieren?", ["die Flüssigkeit vorsichtig vom Bodensatz abgießen", "einen Stoff verbrennen",
   "mit dem Magneten trennen", "mit dem Sieb trennen"], 0, "Nach dem Sedimentieren gießt man die Flüssigkeit vorsichtig ab.")
order("Ordne die Schritte, um aus Sand-Salz-Gemisch sauberes Salz zu gewinnen.",
      ["Gemisch in Wasser geben und umrühren", "Salz löst sich, Sand nicht", "Gemisch filtrieren", "Filtrat eindampfen",
       "Salz bleibt in der Schale zurück"],
      "Die verschiedene Löslichkeit trennt Sand und Salz. Dann trennt man Salz und Wasser über die Siedetemperatur.")
mc("Welche Eigenschaft nutzt man bei der Papierchromatographie?", ["Farbstoffe wandern unterschiedlich schnell mit dem Laufmittel.",
   "Farbstoffe sind magnetisch.", "Farbstoffe sind verschieden groß wie Kieselsteine.", "Farbstoffe brennen."], 0,
   "Das Wasser steigt im Papier nach oben und nimmt die Farbstoffe unterschiedlich weit mit.")
tf("Mit der Papierchromatographie kann man zeigen, dass schwarze Filzstifttinte aus mehreren Farbstoffen besteht.", True,
   "Richtig. Auf dem Papier trennt sich die Tinte oft in Blau, Gelb, Rot und andere Farben.")
short("Wie heißt die Flüssigkeit, die bei der Papierchromatographie im Papier nach oben steigt? (In der Schule meist Wasser.)",
      ["Laufmittel", "Fließmittel", "Wasser"], "Das Laufmittel nimmt die Farbstoffe mit. In der Schule nutzt man oft Wasser.")
mc("Warum steigt Wasser bei der Chromatographie im Papier nach oben?", ["wegen der Kapillarität in den feinen Papierfasern",
   "weil Papier magnetisch ist", "weil Wasser leichter als Luft ist", "weil man pustet"], 0,
   "Die feinen Röhrchen zwischen den Fasern saugen Wasser nach oben. Das nennt man Kapillarität.")
match("Ordne jedem Gemisch das passende Trennverfahren zu.", [["Erbsen und Linsen", "Sortieren oder Sieben"],
      ["Sand und Wasser", "Filtrieren"], ["Salzwasser", "Eindampfen"], ["Filzstiftfarben", "Chromatographie"]],
      "Für jedes Gemisch wählt man das Verfahren, das den richtigen Unterschied ausnutzt.")
mc("Welches Trennverfahren nutzt du beim Kaffeekochen mit einer Filtertüte?", ["Filtrieren", "Eindampfen", "Magnettrennung",
   "Chromatographie"], 0, "Das Kaffeepulver bleibt in der Filtertüte, der Kaffee läuft durch.")
mc("Welches Trennverfahren nutzt man beim Abgießen von Nudeln im Sieb?", ["Sieben", "Eindampfen", "Chromatographie", "Magnettrennung"], 0,
   "Die Nudeln sind groß und bleiben im Sieb, das Wasser läuft durch die Löcher.")
mc("Wie gewinnt man in Salzgärten am Meer Speisesalz?", ["Meerwasser verdunstet in der Sonne, das Salz bleibt zurück.",
   "Man filtriert das Meerwasser.", "Man siebt das Meer.", "Man zieht Salz mit Magneten heraus."], 0,
   "Das ist natürliches Eindampfen bzw. Verdunsten.")
multi("Wo begegnet dir Stofftrennung im Alltag?", ["Kaffeefilter", "Staubsauger mit Filter", "Mülltrennung", "Teebeutel",
      "Licht einschalten"], [0, 1, 2, 3], "Filter, Mülltrennung und Teebeutel trennen Stoffe. Lichtschalter haben damit nichts zu tun.")
mc("Warum ist Mülltrennung wichtig?", ["Wertstoffe können wieder verwendet werden (Recycling).", "Müll wird dadurch schwerer.",
   "Damit die Tonnen bunter aussehen.", "Sie hat keinen Sinn."], 0, "Getrennte Stoffe wie Papier, Glas oder Metall können recycelt werden.")
mc("Welche Eigenschaft nutzt eine Kläranlage, wenn sich Schlamm in großen Becken absetzt?", ["Sedimentieren: schwere Teilchen sinken",
   "Magnetismus", "Brennbarkeit", "Farbe"], 0, "In Absetzbecken sinken schwere Schmutzteilchen zu Boden.")
cloze("Ein Gemisch aus Wasser und Sand trennt man durch ___. Ein Gemisch aus Wasser und gelöstem Salz trennt man durch ___.",
      [["Filtrieren", "Filtern", "Filtration"], ["Eindampfen", "Verdampfen", "Verdunsten"]],
      "Ungelöste Teilchen hält ein Filter zurück, gelöste Teilchen trennt man über das Verdampfen des Wassers.")
tf("Öl und Wasser kann man durch Abgießen oder mit einem Scheidetrichter trennen, weil das Öl oben schwimmt.", True,
   "Richtig. Öl ist leichter als Wasser und löst sich nicht. Es bildet eine eigene Schicht oben.")
mc("Mia hat Salz und Pfeffer vermischt. Welche Idee funktioniert?", ["in Wasser geben: Salz löst sich, Pfeffer schwimmt oben und kann abgeschöpft werden",
   "mit dem Magneten", "mit dem Sieb, weil Salz viel größer ist", "durch Erhitzen bis das Salz verbrennt"], 0,
   "Salz löst sich, Pfeffer nicht. Danach wird das Salzwasser eingedampft.")
mc("Was ist eine Lösung?", ["ein Gemisch, in dem ein Stoff in einer Flüssigkeit fein und unsichtbar verteilt ist",
   "die Antwort auf eine Rechenaufgabe", "ein Gemisch aus Sand und Kies", "ein fester Reinstoff"], 0,
   "Zuckerwasser ist eine Lösung. Man sieht den Zucker nicht mehr, aber er ist noch da.")
mc("Ist Zuckerwasser klar oder trüb?", ["klar", "trüb", "schwarz", "es bildet Schichten"], 0,
   "In einer Lösung sind die Teilchen so fein verteilt, dass die Flüssigkeit klar bleibt.")
tf("Ein Stoffgemisch hat immer dieselben Eigenschaften wie seine Bestandteile.", False,
   "Falsch. Salzwasser gefriert zum Beispiel erst unter 0 °C. Die Eigenschaften eines Gemisches können sich ändern.")
mc("Warum streut man im Winter Salz auf Gehwege?", ["Salzwasser gefriert erst bei tieferen Temperaturen als reines Wasser.",
   "Salz wärmt den Boden.", "Salz ist magnetisch.", "Salz macht das Eis härter."], 0,
   "Das Gemisch aus Salz und Wasser hat eine niedrigere Gefriertemperatur. Das Eis taut.")
match("Ordne den Fachbegriff der Tätigkeit zu.", [["Sortieren", "mit der Hand auslesen"], ["Filtrieren", "durch ein Filterpapier gießen"],
      ["Eindampfen", "Flüssigkeit verdampfen lassen"], ["Dekantieren", "Flüssigkeit vorsichtig abgießen"]],
      "Diese Trennverfahren werden im Unterricht ausprobiert.")
short("Welches Trennverfahren benutzt ein Goldsucher, wenn er Sand im Wasser schwenkt und das schwere Gold liegen bleibt? (Fachwort für „sich absetzen“)",
      ["Sedimentieren", "Sedimentation", "Absetzen"], "Gold ist sehr schwer und setzt sich schnell ab.")
mc("Welches Laborgerät braucht man zusätzlich zum Filterpapier beim Filtrieren?", ["Trichter", "Thermometer", "Magnet", "Waage"], 0,
   "Das gefaltete Filterpapier wird in einen Trichter gesetzt.")
mc("Welches Gerät nutzt man beim Eindampfen?", ["Abdampfschale über einer Wärmequelle", "Sieb", "Magnet", "Lupe"], 0,
   "In der flachen Abdampfschale verdampft das Wasser schnell.")
tf("Luft ist ein Reinstoff, weil man sie nicht sehen kann.", False,
   "Falsch. Luft ist ein Gemisch aus Stickstoff, Sauerstoff, Kohlenstoffdioxid und weiteren Gasen.")
spell("Schreibe das Fachwort für das Trennverfahren mit Laufmittel richtig: Papier…graphie", ["Papierchromatographie", "Papierchromatografie"],
      "Chromatographie kommt vom griechischen „chroma“ (Farbe) und „graphein“ (schreiben).", "Es beginnt mit „Chroma“.")
mc("Lea will Sand, Wasser und Öl trennen. Was macht sie zuerst?", ["Öl oben abschöpfen oder abgießen", "eindampfen", "mit dem Magneten",
   "chromatographieren"], 0, "Öl schwimmt oben. Danach kann sie Sand und Wasser filtrieren.")
multi("Welche Trennverfahren nutzen den Unterschied in der Teilchengröße?", ["Sieben", "Filtrieren", "Magnettrennung", "Eindampfen"], [0, 1],
      "Siebe und Filter halten große Teile zurück und lassen kleine durch.")
free("Mia hat Sand, Salz und Eisenspäne vermischt. Beschreibe, wie sie die drei Stoffe trennen kann.",
     "Zuerst zieht Mia die Eisenspäne mit einem Magneten heraus. Dann gibt sie den Rest in Wasser: Das Salz löst sich, der Sand nicht. "
     "Sie filtriert, der Sand bleibt im Filter. Das Filtrat dampft sie ein, dann bleibt das Salz zurück.",
     ["Magnet für Eisen", "Lösen und Filtrieren für Sand", "Eindampfen für Salz"])
mc("Warum nennt man Kies-Sand-Gemisch ein „heterogenes“ Gemisch?", ["Man kann die Bestandteile mit bloßem Auge unterscheiden.",
   "Es ist durchsichtig.", "Es besteht nur aus einem Stoff.", "Es ist flüssig."], 0,
   "Heterogen heißt „uneinheitlich“: Man sieht die einzelnen Bestandteile. Zuckerwasser sieht dagegen einheitlich aus.")
# ------------------------------------------------------------------ Chemische Reaktionen
topic("reaktionen")
mc("Woran erkennt man eine chemische Reaktion?", ["Es entsteht ein neuer Stoff mit anderen Eigenschaften.",
   "Ein Stoff ändert nur seinen Aggregatzustand.", "Zwei Stoffe werden nur vermischt.", "Ein Stoff wird kleiner geschnitten."], 0,
   "Bei einer chemischen Reaktion entstehen neue Stoffe. Außerdem wird Energie umgewandelt.")
tf("Beim Schmelzen von Schokolade entsteht ein neuer Stoff.", False,
   "Falsch. Schmelzen ist ein physikalischer Vorgang. Die Schokolade wird beim Abkühlen wieder fest.")
match("Ordne zu: chemische Reaktion oder physikalischer Vorgang?",
      [["Holz verbrennt zu Asche", "chemische Reaktion"], ["Eis schmilzt", "physikalischer Vorgang"]],
      "Bei der Verbrennung entstehen neue Stoffe. Beim Schmelzen ändert sich nur der Aggregatzustand.")
multi("Welche Vorgänge sind chemische Reaktionen?", ["Holz verbrennt", "Eisen rostet", "Kuchen wird gebacken", "Wasser verdampft",
      "Zucker löst sich in Tee"], [0, 1, 2],
      "Verbrennen, Rosten und Backen bilden neue Stoffe. Verdampfen und Lösen sind physikalische Vorgänge.")
multi("Welche Vorgänge sind physikalische Vorgänge (kein neuer Stoff)?", ["Salz in Wasser lösen", "Sand und Kies sieben",
      "Wasser gefrieren lassen", "eine Kerze verbrennen", "Brot rösten bis es schwarz wird"], [0, 1, 2],
      "Lösen, Trennen und Gefrieren sind umkehrbar und bilden keine neuen Stoffe.")
mc("Welcher Stoff aus der Luft wird für eine Verbrennung gebraucht?", ["Sauerstoff", "Stickstoff", "Helium", "Wasserdampf"], 0,
   "Ohne Sauerstoff gibt es keine Verbrennung. Deshalb erstickt eine Kerze unter einem Glas.")
mc("Lea stülpt ein Glas über eine brennende Kerze. Was passiert?", ["Die Kerze geht nach kurzer Zeit aus.", "Die Kerze brennt heller.",
   "Die Kerze brennt ewig weiter.", "Das Glas schmilzt sofort."], 0,
   "Der Sauerstoff im Glas wird verbraucht. Ohne Sauerstoff erlischt die Flamme.")
multi("Was braucht ein Feuer zum Brennen?", ["brennbarer Stoff", "Sauerstoff", "ausreichende Temperatur (Zündtemperatur)",
      "Wasser", "Dunkelheit"], [0, 1, 2], "Das nennt man das Verbrennungsdreieck: Brennstoff, Sauerstoff, Wärme.")
mc("Warum löscht eine Decke ein kleines Feuer?", ["Sie hält den Sauerstoff fern.", "Sie macht das Feuer nass.",
   "Sie ist magnetisch.", "Sie kühlt das Feuer auf −20 °C."], 0, "Ohne Sauerstoff kann die Verbrennung nicht weitergehen.")
mc("Warum löscht Wasser ein Lagerfeuer?", ["Es kühlt das Holz unter die Zündtemperatur und hält Luft fern.", "Wasser ist brennbar.",
   "Wasser enthält Sauerstoff, der das Feuer stört.", "Wasser macht das Holz magnetisch."], 0,
   "Wasser entzieht Wärme. Dadurch ist das Holz nicht mehr heiß genug zum Brennen.")
tf("Brennendes Fett in der Pfanne darf man niemals mit Wasser löschen.", True,
   "Richtig. Das Wasser verdampft schlagartig und schleudert brennendes Fett heraus. Man legt einen Deckel darauf.")
mc("Wie löscht man brennendes Fett in einer Pfanne richtig?", ["Deckel auflegen und Herd ausschalten", "Wasser darüber gießen",
   "kräftig pusten", "Mehl hineinwerfen und umrühren"], 0, "Der Deckel hält den Sauerstoff fern. Wasser wäre sehr gefährlich.")
mc("In welche Energieformen wird bei einer Verbrennung chemische Energie umgewandelt?", ["Wärme und Licht", "nur Bewegung",
   "Schall und Magnetismus", "gar keine"], 0, "Ein Feuer wird warm und leuchtet. Die Energie steckte vorher im Brennstoff.")
cloze("Bei einer Verbrennung reagiert ein Stoff mit ___. Dabei wird ___ Energie in Wärme und Licht umgewandelt.",
      [["Sauerstoff"], ["chemische"]], "Stoffumwandlung und Energieumwandlung gehören zu jeder chemischen Reaktion.")
mc("Was bleibt übrig, wenn Holz verbrennt?", ["Asche, und Gase entweichen in die Luft", "Holz in kleineren Stücken", "nichts, es verschwindet ganz",
   "flüssiges Holz"], 0, "Aus Holz und Sauerstoff entstehen Asche, Kohlenstoffdioxid und Wasserdampf.")
mc("Wenn man Zucker stark erhitzt, wird er braun und schließlich schwarz. Was ist passiert?", ["Es sind neue Stoffe entstanden.",
   "Der Zucker ist nur geschmolzen.", "Der Zucker hat sich gelöst.", "Der Zucker ist magnetisch geworden."], 0,
   "Karamell und schwarze Kohle sind neue Stoffe. Das ist eine chemische Reaktion.")
mc("Eisenwolle wird über der Flamme zum Glühen gebracht. Was beobachtet man danach?", ["Sie ist dunkler, spröde und schwerer geworden.",
   "Sie ist verschwunden.", "Sie ist flüssig geworden.", "Sie ist unverändert."], 0,
   "Eisen verbindet sich mit Sauerstoff aus der Luft. Der neue Stoff ist schwerer, weil Sauerstoff dazukommt.")
tf("Bei der Verbrennung von Eisenwolle wird das Produkt schwerer als die Eisenwolle vorher.", True,
   "Richtig. Der Sauerstoff aus der Luft wird gebunden und bringt zusätzliche Masse mit.")
mc("Was passiert bei einer Wunderkerze?", ["Metallpulver verbrennt mit Funken, es entstehen neue Stoffe.",
   "Sie schmilzt nur.", "Sie verdampft.", "Sie löst sich auf."], 0, "Die Funken sind glühende, verbrennende Metallteilchen.")
mc("Wofür nutzt man die Wärme einer Verbrennung im Alltag?", ["Heizen und Grillen", "Wäschetrocknen im Kühlschrank",
   "Zähneputzen", "Musik hören"], 0, "Holzkohle im Grill, Gas in der Heizung: Die Wärme der Verbrennung wird genutzt.")
multi("Welche Stoffe stellt man mit chemischen Reaktionen her?", ["Glas", "Kunststoffe", "Medikamente", "Sand am Strand"], [0, 1, 2],
      "Glas entsteht aus Sand und anderen Stoffen beim Schmelzen in großer Hitze. Sand am Strand entsteht natürlich durch Verwitterung.")
tf("Glas wird aus Sand und weiteren Stoffen bei sehr hohen Temperaturen hergestellt.", True,
   "Richtig. Quarzsand, Soda und Kalk werden bei über 1000 °C zu Glas.")
mc("Welches Gas entsteht bei der Verbrennung von Holz, Kohle oder Benzin?", ["Kohlenstoffdioxid", "Sauerstoff", "Stickstoff", "Helium"], 0,
   "Kohlenstoffdioxid (CO₂) entsteht bei jeder Verbrennung von kohlenstoffhaltigen Stoffen.")
short("Wie heißt die Mindesttemperatur, die ein Stoff haben muss, damit er zu brennen beginnt?", ["Zündtemperatur", "Entzündungstemperatur"],
      "Papier hat z. B. eine Zündtemperatur von etwa 230 °C.")
mc("Warum brennt ein Holzspan besser als ein dicker Holzklotz?", ["Er hat im Verhältnis eine größere Oberfläche, an die Sauerstoff gelangt.",
   "Er besteht aus anderem Holz.", "Er ist magnetisch.", "Er ist nasser."], 0,
   "Je feiner zerteilt, desto mehr Oberfläche hat der Stoff. Deshalb zündet man ein Feuer mit dünnen Spänen an.")
order("Ordne die Schritte, um ein Lagerfeuer sicher zu löschen.", ["Holz auseinanderziehen", "viel Wasser darüber gießen",
      "umrühren und nachprüfen, ob noch Glut da ist", "erst gehen, wenn alles kalt ist"],
      "Glut kann noch Stunden später neu aufflammen.")
mc("Was ist das Kennzeichen einer Energieumwandlung bei einer chemischen Reaktion?", ["Wärme oder Licht wird frei (oder aufgenommen).",
   "Der Stoff wird bunt.", "Der Stoff wird schwerer.", "Es wird immer laut."], 0, "Chemische Reaktionen sind immer mit Energieumwandlungen verbunden.")
tf("Beim Lösen von Zucker in Wasser entsteht ein neuer Stoff.", False,
   "Falsch. Der Zucker ist noch da. Nach dem Eindampfen erhält man ihn wieder.")
match("Ordne jeder Beobachtung zu, was sie zeigt.", [["Ein Stoff wird schwarz und riecht verbrannt", "Stoffumwandlung"],
      ["Die Flamme wärmt die Hände", "Energieumwandlung in Wärme"], ["Die Flamme leuchtet", "Energieumwandlung in Licht"]],
      "Jede Verbrennung zeigt Stoff- und Energieumwandlung.")
mc("Was ist Rost?", ["ein neuer Stoff aus Eisen, Sauerstoff und Wasser", "eine Farbe, die man auf Eisen streicht",
   "geschmolzenes Eisen", "Schmutz, der auf Eisen fällt"], 0, "Rosten ist eine langsame chemische Reaktion.")
mc("Wie kann man Eisen vor Rost schützen?", ["mit Lack oder Öl überziehen", "es ins Wasser legen", "es mit Salz einreiben",
   "es draußen liegen lassen"], 0, "Lack oder Öl halten Wasser und Sauerstoff fern.")
mc("Warum dürfen Spraydosen nicht ins Feuer geworfen werden?", ["Sie können explodieren, weil sich das Gas erhitzt und brennbar sein kann.",
   "Sie werden sonst nass.", "Sie schmelzen zu Glas.", "Weil sie magnetisch sind."], 0,
   "Erhitzte Gase dehnen sich aus. Viele Treibgase sind außerdem brennbar.")
cloze("Bei einer chemischen Reaktion entstehen ___ Stoffe mit anderen ___.", [["neue"], ["Eigenschaften"]],
      "Das ist das wichtigste Merkmal einer chemischen Reaktion.")
mc("Welcher Vorgang ist KEINE chemische Reaktion?", ["Papier zerreißen", "Papier verbrennen", "Ei kochen", "Milch wird sauer"], 0,
   "Zerrissenes Papier ist immer noch Papier. Beim Verbrennen, Kochen und Sauerwerden entstehen neue Stoffe.")
tf("Ein gekochtes Ei kann man durch Abkühlen wieder roh machen.", False,
   "Falsch. Beim Kochen verändern sich Stoffe im Ei. Diese chemische Reaktion ist nicht umkehrbar.")
mc("Warum riecht es beim Grillen nach Rauch?", ["Bei der Verbrennung entstehen neue gasförmige Stoffe.", "Holzkohle riecht immer so, auch kalt.",
   "Die Luft wird magnetisch.", "Der Grill schmilzt."], 0, "Rauch enthält neue Stoffe, die bei der Verbrennung entstehen.")
mc("Was gilt bei einem Brand in der Schule?", ["Ruhe bewahren, Alarm geben, Raum verlassen, Lehrkraft folgen",
   "Sachen einpacken und dann gehen", "sich verstecken", "das Fenster öffnen und warten"], 0,
   "Menschenleben gehen vor. Man folgt dem Fluchtweg und der Lehrkraft.")
short("Welche Notrufnummer wählt man in Deutschland bei einem Brand?", ["112"], "Die 112 erreicht Feuerwehr und Rettungsdienst.")
mc("Warum steht im Fachraum ein Eimer Sand oder eine Löschdecke?", ["zum Ersticken kleiner Brände", "zum Bauen von Sandburgen",
   "zum Wiegen", "zum Filtrieren"], 0, "Sand und Löschdecke halten den Sauerstoff vom Feuer fern.")
mc("Ben verbrennt einen Holzspan in einem Glas. Danach hält er Kalkwasser hinein, es wird trüb. Was zeigt das?",
   ["Es ist Kohlenstoffdioxid entstanden.", "Es ist Sauerstoff entstanden.", "Das Glas ist schmutzig.", "Das Holz ist geschmolzen."], 0,
   "Kalkwasser wird durch Kohlenstoffdioxid trüb. Das ist der Nachweis für CO₂.")
match("Ordne den Brennstoff dem Verwendungszweck zu.", [["Holzkohle", "Grill"], ["Erdgas", "Heizung und Herd"],
      ["Benzin", "Automotor"], ["Kerzenwachs", "Kerzenlicht"]],
      "In all diesen Fällen wird chemische Energie durch Verbrennung in Wärme oder Licht umgewandelt.")
tf("Physikalische Vorgänge wie Mischen und Trennen lassen sich meist leicht rückgängig machen.", True,
   "Richtig. Gemischtes kann man trennen, geschmolzenes Eis wieder gefrieren lassen. Chemische Reaktionen sind oft schwer umkehrbar.")
mc("Was passiert beim Backen eines Kuchens?", ["Durch Hitze entstehen neue Stoffe mit neuem Geschmack.", "Der Teig schmilzt nur.",
   "Der Teig verdampft vollständig.", "Es passiert nichts."], 0, "Backen ist eine chemische Reaktion. Den Teig bekommt man nicht zurück.")
mc("Was brennt bei einer Kerze eigentlich?", ["aus dem verdampften Wachs in der Flamme",
   "aus dem festen Wachs unten", "aus dem Docht allein", "aus der Luft"], 0,
   "Das Wachs schmilzt, steigt im Docht nach oben, verdampft und verbrennt als Gas.")
order("Ordne, was mit dem Wachs einer brennenden Kerze passiert.", ["festes Wachs schmilzt", "flüssiges Wachs steigt im Docht nach oben",
      "Wachs verdampft", "Wachsdampf verbrennt mit Sauerstoff"],
      "Bei der Kerze gibt es physikalische Vorgänge (Schmelzen, Verdampfen) und eine chemische Reaktion (Verbrennen).")
mc("Welcher Teil des Kerzenvorgangs ist eine chemische Reaktion?", ["das Verbrennen des Wachsdampfes", "das Schmelzen des Wachses",
   "das Aufsteigen im Docht", "das Verdampfen des Wachses"], 0, "Nur beim Verbrennen entstehen neue Stoffe.")
free("Erkläre den Unterschied zwischen einem physikalischen Vorgang und einer chemischen Reaktion an je einem Beispiel.",
     "Beim physikalischen Vorgang bleibt der Stoff derselbe, z. B. wenn Eis zu Wasser schmilzt. Bei einer chemischen Reaktion entsteht "
     "ein neuer Stoff mit anderen Eigenschaften und Energie wird umgewandelt, z. B. wenn Holz zu Asche verbrennt.",
     ["physikalisch: kein neuer Stoff + Beispiel", "chemisch: neuer Stoff/Energieumwandlung + Beispiel"])
mc("Warum pustet man in die Glut, wenn ein Feuer schlecht brennt?", ["Man bringt mehr Sauerstoff an die Glut.", "Man kühlt das Feuer ab.",
   "Man bringt Wasser an die Glut.", "Man macht das Holz schwerer."], 0, "Mehr Sauerstoff lässt die Verbrennung schneller ablaufen.")
# ------------------------------------------------------------------ Kohäsion, Adhäsion, Kapillarität, Bionik
topic("wasser_bionik")
match("Ordne die Begriffe zu.", [["Kohäsion", "Anziehung zwischen gleichen Teilchen, z. B. Wasser–Wasser"],
      ["Adhäsion", "Anziehung zwischen Teilchen verschiedener Stoffe, z. B. Wasser–Glas"]],
      "Kohäsion hält einen Stoff zusammen, Adhäsion lässt ihn an etwas anderem haften.")
short("Wie heißt die Anziehungskraft zwischen den Teilchen desselben Stoffes?", ["Kohäsion", "Kohäsionskraft", "Kohäsionskräfte"],
      "Kohäsion (lateinisch „Zusammenhang“) hält zum Beispiel einen Wassertropfen zusammen.")
short("Wie heißt die Anziehungskraft zwischen Teilchen verschiedener Stoffe?", ["Adhäsion", "Adhäsionskraft", "Adhäsionskräfte"],
      "Adhäsion (lateinisch „Anhaften“) lässt Kreide an der Tafel haften.")
mc("Warum ist ein Wassertropfen fast kugelförmig?", ["Die Wasserteilchen ziehen sich gegenseitig an (Kohäsion).",
   "Wasser ist magnetisch.", "Wasser ist fest.", "Die Luft drückt ihn eckig."], 0,
   "Die Kohäsion zieht die Teilchen nach innen. So entsteht eine Kugel mit möglichst kleiner Oberfläche.")
short("Wie nennt man die „Haut“ an der Wasseroberfläche, auf der z. B. Wasserläufer laufen können?",
      ["Oberflächenspannung", "Oberflächen-Spannung"], "Die Oberflächenspannung entsteht durch die Kohäsion der Wasserteilchen.")
mc("Was passiert, wenn man einen Wassertropfen mit einer Nadel berührt, die vorher in Spülmittel getaucht war?",
   ["Der Tropfen läuft auseinander, weil die Oberflächenspannung kleiner wird.", "Der Tropfen wird größer und runder.",
    "Der Tropfen gefriert.", "Nichts passiert."], 0, "Spülmittel verringert die Oberflächenspannung. Der Tropfen kann seine Form nicht halten.")
tf("Eine Büroklammer kann vorsichtig auf Wasser gelegt schwimmen, obwohl sie aus Metall ist.", True,
   "Richtig. Die Oberflächenspannung trägt die leichte Klammer. Mit etwas Spülmittel geht sie sofort unter.")
mc("Wann benetzt Wasser eine Oberfläche, also breitet sich flach aus?", ["wenn die Adhäsion größer ist als die Kohäsion",
   "wenn die Kohäsion größer ist als die Adhäsion", "nur bei Metall", "nur bei Kälte"], 0,
   "Zieht die Oberfläche das Wasser stärker an als das Wasser sich selbst, läuft der Tropfen breit.")
mc("Wann perlt Wasser von einer Oberfläche ab?", ["wenn die Adhäsion kleiner ist als die Kohäsion",
   "wenn die Adhäsion größer ist als die Kohäsion", "wenn die Oberfläche aus Glas und sauber ist", "nie"], 0,
   "Hält das Wasser stärker an sich selbst fest als an der Oberfläche, bleibt es ein runder Tropfen und rollt ab.")
match("Ordne zu: Benetzen oder Abperlen?", [["saubere Glasplatte", "Wasser benetzt"], ["gewachstes Holz", "Wasser perlt ab"]],
      "Glas ist „wasserliebend“, Wachs „wasserabweisend“.")
multi("Auf welchen Oberflächen perlt Wasser meist ab?", ["frisch gewachstes Auto", "Kohlrabiblatt", "Regenjacke mit Imprägnierung",
      "Küchenpapier", "Tafelschwamm"], [0, 1, 2], "Wachs und Imprägnierung sind wasserabweisend. Papier und Schwamm saugen Wasser auf.")
multi("Wo spielt Adhäsion im Alltag eine Rolle?", ["Kreide haftet an der Tafel", "Klebstoff hält Papier zusammen",
      "Wasser haftet am Glas", "ein Stein fällt zu Boden"], [0, 1, 2], "Das Fallen des Steins hat mit der Schwerkraft zu tun, nicht mit Adhäsion.")
cloze("Die Anziehung zwischen gleichen Teilchen heißt ___, zwischen verschiedenen Teilchen ___.",
      [["Kohäsion"], ["Adhäsion"]], "Merkhilfe: Ko-häsion = „zusammen“, Ad-häsion = „an etwas dran“.")
mc("Was ist Kapillarität?", ["Flüssigkeiten steigen in engen Röhrchen nach oben.", "Wasser fällt schneller als Luft.",
   "Wasser wird magnetisch.", "Ein Stoff verbrennt."], 0,
   "In engen Röhrchen (Kapillaren) zieht die Adhäsion das Wasser an den Wänden nach oben, entgegen der Schwerkraft.")
mc("In welchem Glasröhrchen steigt Wasser am höchsten?", ["im dünnsten Röhrchen", "im dicksten Röhrchen", "in allen gleich hoch",
   "in keinem"], 0, "Je enger das Röhrchen, desto höher steigt das Wasser.", "Denke an Kapillaren: eng ist wichtig.")
tf("In einem engen Röhrchen steigt Wasser höher als in einem weiten.", True,
   "Richtig. Das kann man mit verschieden dicken Kapillarröhrchen zeigen.")
multi("Wo nutzt man die Kapillarität?", ["Schwamm saugt Wasser auf", "Küchenpapier saugt verschütteten Saft auf",
      "Wasser steigt in Pflanzenstängeln nach oben", "ein Ball rollt bergab"], [0, 1, 2],
      "In feinen Poren und Röhrchen steigt Wasser auf. Das Rollen des Balls hat damit nichts zu tun.")
mc("Warum verwendet man beim Hausbau gebrannte Ziegel oder Sperrschichten im Fundament?", ["um zu verhindern, dass Wasser im Mauerwerk aufsteigt",
   "damit das Haus magnetisch wird", "damit Wasser besser hochsteigt", "zur Verzierung"], 0,
   "Feuchte Wände sind ungesund. Sperrschichten unterbrechen die Kapillarität.")
mc("Woher kommt die Kraft, die Wasser in einem engen Röhrchen nach oben zieht?", ["von der Adhäsion zwischen Wasser und Wand",
   "vom Magnetismus", "von der Luftbewegung", "von der Wärme der Sonne"], 0, "Die Wandteilchen ziehen die Wasserteilchen an.")
short("Wie heißt die Fähigkeit von Flüssigkeiten, in engen Röhrchen aufzusteigen?", ["Kapillarität", "Kapillarwirkung", "Kapillareffekt"],
      "Kapillare sind haarfeine Röhrchen. Das lateinische „capillus“ bedeutet Haar.")
mc("Warum ist Outdoorkleidung oft mit einer wasserabweisenden Schicht versehen?", ["Regen perlt ab und dringt nicht ein.",
   "Damit sie schneller nass wird.", "Damit sie Strom leitet.", "Damit sie schwerer wird."], 0,
   "Ist die Adhäsion zum Stoff klein, bleibt das Wasser als Tropfen außen und rollt ab.")
mc("Was ist Bionik?", ["Man lernt von der Natur und überträgt Ideen auf die Technik.", "die Lehre vom Bio-Essen",
   "eine Sportart", "das Züchten von Pflanzen"], 0, "Bionik setzt sich aus Biologie und Technik zusammen.")
order("Bringe die Schritte der Bionik in die richtige Reihenfolge.", ["Vorbild in der Natur untersuchen", "Prinzip erkennen",
      "Funktionsmodell bauen und prüfen", "auf ein technisches Produkt übertragen"],
      "Erst schaut man genau in die Natur, dann baut und testet man.")
mc("Welches Vorbild hatte der Klettverschluss?", ["Klettfrüchte, die im Fell von Tieren hängen bleiben", "Spinnennetze",
   "Bienenwaben", "Lotusblätter"], 0, "Die Früchte der Klette haben biegsame Widerhaken.")
mc("Was ist das Prinzip des Klettverschlusses?", ["biegsame Widerhaken verhaken sich in Schlaufen und lösen sich wieder",
   "Klebstoff hält beide Teile zusammen", "Magnete ziehen sich an", "Wasser hält die Teile zusammen"], 0,
   "Die Häkchen brechen nicht ab, deshalb kann man den Verschluss sehr oft öffnen und schließen.")
mc("Was ist der Lotuseffekt?", ["Wasser perlt von Oberflächen mit Wachsnoppen ab und nimmt Schmutz mit.",
   "Pflanzen wachsen im Wasser schneller.", "Blätter leuchten im Dunkeln.", "Wasser steigt in Blättern auf."], 0,
   "Die Lotusblume bleibt dadurch sauber. Man spricht von Selbstreinigung.")
cloze("Beim Lotuseffekt ist die ___ eines Wassertropfens größer als die ___ zur Blattoberfläche. Deshalb perlt der Tropfen ab.",
      [["Kohäsion"], ["Adhäsion"]], "Die feinen Wachsnoppen verringern die Kontaktfläche, die Adhäsion wird klein.")
multi("Wo nutzt man den Lotuseffekt in der Technik?", ["Autolack", "Zeltplanen", "Wetterjacken", "Löschpapier"], [0, 1, 2],
      "Löschpapier soll Flüssigkeit aufsaugen, also gerade nicht abweisen.")
mc("Warum bleibt ein Tropfen auf einer genoppten Oberfläche rund?", ["Er berührt nur die Spitzen der Noppen, die Kontaktfläche ist klein.",
   "Die Noppen sind magnetisch.", "Die Noppen sind heiß.", "Die Noppen saugen ihn auf."], 0,
   "Wenig Kontakt bedeutet wenig Adhäsion. Die Kohäsion überwiegt.")
mc("Was ist das Vorbild der Leichtbauweise?", ["Bienenwaben, Knochen und gefaltete Palmenblätter", "Klettfrüchte", "Lotusblätter",
   "Nebeltrinkerkäfer"], 0, "Diese Strukturen sind stabil, obwohl wenig Material verwendet wird.")
mc("Lea faltet ein Blatt Papier wie eine Ziehharmonika und legt es als Brücke über zwei Bücher. Was beobachtet sie?",
   ["Die gefaltete Brücke trägt viel mehr als das glatte Blatt.", "Das gefaltete Blatt trägt weniger.",
    "Beide tragen gleich viel.", "Das Papier wird schwerer."], 0, "Faltungen versteifen das Material. Das ist das Prinzip der Leichtbauweise.")
match("Ordne das Vorbild der Natur der technischen Anwendung zu.",
      [["Klettfrucht", "Klettverschluss an Schuhen"], ["Lotusblatt", "selbstreinigender Autolack"],
       ["Bienenwabe", "leichte, stabile Bauplatten"], ["Nebeltrinkerkäfer", "Nebelnetze für Trinkwasser"]],
      "Jede dieser Erfindungen hat ein Vorbild in der Natur.")
mc("Wie gewinnt der Nebeltrinkerkäfer in der Wüste Wasser?", ["Auf den Höckern seiner Flügeldecken kondensiert Nebel, Rillen leiten die Tropfen zum Mund.",
   "Er gräbt Brunnen.", "Er trinkt aus Flüssen.", "Er frisst nur Kakteen."], 0,
   "Der Käfer streckt sich in den Nebelwind. Die Tropfen rollen über Rillen zu seinem Mund.")
mc("Was sind Nebelkollektoren?", ["große Netze, an denen Nebel kondensiert und Wasser aufgefangen wird", "Maschinen, die Nebel erzeugen",
   "Sammlungen von Nebelfotos", "Brillen gegen Nebel"], 0,
   "In trockenen Küstengebieten gewinnen Menschen so Trinkwasser aus Nebel.")
tf("Beim Nebeltrinkerkäfer sind die Höcker „wasserliebend“ und die Rillen „wasserabweisend“.", True,
   "Richtig. An den wasserliebenden Höckern kondensiert der Nebel, über die wasserabweisenden Rillen läuft das Wasser schnell ab.")
mc("Welcher Vorgang findet an den Netzen eines Nebelkollektors statt?", ["Kondensieren", "Schmelzen", "Verbrennen", "Filtrieren"], 0,
   "Winzige Nebeltröpfchen sammeln sich an den Fäden zu großen Tropfen.")
mc("Welche Eigenschaft wird beim Leichtbau geprüft, wenn man ein Brückenmodell belastet?", ["Stabilität (Festigkeit) bei Druck",
   "Farbe", "Geruch", "elektrische Leitfähigkeit"], 0, "Man legt nach und nach Gewichte auf und schaut, wann die Brücke nachgibt.")
tf("Knochen von Vögeln sind innen hohl, aber durch feine Streben trotzdem stabil.", True,
   "Richtig. Das spart Gewicht beim Fliegen. Ein Vorbild für den Leichtbau.")
mc("Warum ist Wellpappe in Kartons so stabil?", ["Die gewellte Mittelschicht versteift die Pappe.", "Sie ist besonders schwer.",
   "Sie ist aus Metall.", "Sie enthält Wasser."], 0, "Wellen und Faltungen sind Leichtbau-Strukturen.")
mc("Warum bleibt Kreide an der Tafel haften?", ["wegen der Adhäsion zwischen Kreide und Tafel", "wegen der Kohäsion des Wassers",
   "wegen Magnetismus", "wegen Kapillarität"], 0, "Die Kreideteilchen werden von der Tafeloberfläche angezogen.")
mc("Lea legt ein Stück Würfelzucker mit der Ecke in Kaffee. Was passiert?", ["Der Kaffee steigt im Zucker nach oben.",
   "Der Zucker schwimmt.", "Der Kaffee wird kalt.", "Nichts."], 0, "Zwischen den Zuckerkristallen gibt es feine Kanäle. Das ist Kapillarität.")
spell("Schreibe das Fachwort für das Anhaften verschiedener Stoffe richtig: A…ion", ["Adhäsion"],
      "Adhäsion schreibt man mit „h“ und „ä“.", "Es kommt aus dem Lateinischen „adhaerere“.")
multi("Welche Oberflächen sind „wasserliebend“ (Wasser benetzt sie)?", ["saubere Glasplatte", "Wandfliese", "Pappe", "Wachskerze",
      "Teflonpfanne"], [0, 1, 2], "Auf Wachs und Teflon perlt Wasser ab.")
mc("Was haben alle Bionik-Beispiele gemeinsam?", ["Ein Prinzip aus der Natur wird für eine technische Lösung genutzt.",
   "Sie sind alle aus Holz.", "Sie funktionieren nur im Wasser.", "Sie sind alle in Deutschland erfunden worden."], 0,
   "Gemeinsam ist immer der Weg vom Vorbild über das Prinzip zur Technik.")
mc("Woraus besteht das Hakenband eines Klettverschlusses heute oft?", ["aus Kunststoff wie Polyamid", "aus echten Klettfrüchten",
   "aus Glas", "aus Wachs"], 0, "Kunststoffhäkchen sind biegsam und halten lange.")
free("Erkläre mit den Begriffen Adhäsion und Kohäsion, warum Wasser auf einem Lotusblatt abperlt, auf einer Glasplatte aber verläuft.",
     "Auf dem Lotusblatt mit Wachsnoppen ist die Adhäsion zwischen Wasser und Blatt klein, die Kohäsion der Wasserteilchen ist größer. "
     "Deshalb bleibt der Tropfen rund und rollt ab. Auf Glas ist die Adhäsion größer als die Kohäsion, deshalb breitet sich das Wasser aus.",
     ["Lotus: Kohäsion größer als Adhäsion", "Glas: Adhäsion größer als Kohäsion"])
free("Beschreibe an einem Beispiel, wie man in der Bionik von der Natur zur Technik kommt.",
     "Die Klette hat Früchte mit biegsamen Widerhaken, die im Fell hängen bleiben. Das Prinzip ist: Haken verhaken sich und lösen sich "
     "wieder. Ein Modell mit Kunststoffhäkchen und Schlaufen wird gebaut und getestet. Daraus entstand der Klettverschluss für Schuhe.",
     ["Vorbild und Prinzip genannt", "technische Anwendung genannt"])
mc("Warum kann ein Wasserläufer über einen Teich laufen?", ["Die Oberflächenspannung des Wassers trägt ihn.", "Er ist magnetisch.",
   "Er schwimmt mit Flossen.", "Das Wasser ist gefroren."], 0,
   "Der Wasserläufer ist leicht und hat wasserabweisende Härchen an den Beinen. Die „Haut“ des Wassers trägt ihn.")
# ------------------------------------------------------------------ Vielfalt der Lebewesen, Bau und Ernährung der Samenpflanzen
topic("pflanzen")
multi("Welche Kennzeichen haben alle Lebewesen?", ["Stoffwechsel (Nahrung aufnehmen, Stoffe abgeben)", "Wachstum",
      "Fortpflanzung", "Reizbarkeit", "aus Metall bestehen"], [0, 1, 2, 3],
      "Lebewesen ernähren sich, wachsen, pflanzen sich fort, reagieren auf Reize und bewegen sich (auch Pflanzen drehen sich zum Licht).")
match("Ordne zu: Lebewesen oder nicht lebend?", [["Kieselstein", "nicht lebend"], ["Gänseblümchen", "Lebewesen"]],
      "Ein Stein wächst nicht, ernährt sich nicht und pflanzt sich nicht fort.")
tf("Ein Auto ist ein Lebewesen, weil es sich bewegt und „Nahrung“ (Benzin) braucht.", False,
   "Falsch. Ein Auto wächst nicht, pflanzt sich nicht fort und reagiert nicht von selbst auf Reize.")
match("Ordne jedes Lebewesen seiner Gruppe zu.", [["Fliegenpilz", "Pilze"], ["Eichhörnchen", "Tiere"], ["Sonnenblume", "Pflanzen"],
      ["Milchsäurebakterien", "Bakterien"]],
      "Lebewesen teilt man z. B. in Tiere, Pflanzen, Pilze und Bakterien ein.")
match("Ordne die Pflanzen ihrer Gruppe zu.", [["Moos im Wald", "Moose"], ["Wurmfarn", "Farnpflanzen"], ["Apfelbaum", "Samenpflanzen"]],
      "Moose und Farne bilden keine Samen. Samenpflanzen haben Blüten und Samen.")
tf("Pilze sind Pflanzen.", False, "Falsch. Pilze bilden eine eigene Gruppe. Sie haben kein Blattgrün und können keine Fotosynthese machen.")
mc("Welche Lebewesen sind so klein, dass man sie nur mit dem Mikroskop sieht?", ["Bakterien", "Moose", "Farne", "Pilze wie der Steinpilz"], 0,
   "Bakterien sind winzig. Joghurt entsteht z. B. mit Hilfe von Milchsäurebakterien.")
match("Ordne die Teile einer Samenpflanze zu.", [["Wurzel", "verankert die Pflanze und nimmt Wasser auf"],
      ["Sprossachse", "trägt Blätter und Blüten, leitet Wasser"], ["Laubblatt", "bildet mit Licht Traubenzucker"],
      ["Blüte", "dient der Fortpflanzung"]],
      "Wurzel und Spross (Sprossachse, Laubblätter, Blüten) bilden den Grundbauplan jeder Samenpflanze.")
multi("Was gehört zum Spross einer Samenpflanze?", ["Sprossachse", "Laubblätter", "Blüten", "Wurzel"], [0, 1, 2],
      "Der Spross ist der Teil über der Erde. Die Wurzel gehört nicht dazu.")
short("Wie heißt der Stängel oder Stamm einer Pflanze in der Fachsprache?", ["Sprossachse", "Spross-Achse"],
      "Bei Kräutern ist die Sprossachse ein Stängel, bei Bäumen ein Stamm.")
match("Ordne den Pflanzen ihre Wuchsform zu.", [["Löwenzahn", "Kraut"], ["Haselnuss", "Strauch"], ["Eiche", "Baum"]],
      "Kräuter haben einen weichen Stängel, Sträucher mehrere holzige Triebe, Bäume einen Stamm mit Krone.")
mc("Woran erkennt man einen Strauch?", ["mehrere verholzte Triebe direkt vom Boden aus", "ein einziger dicker Stamm mit Krone",
   "weicher grüner Stängel", "keine Blätter"], 0, "Ein Baum hat dagegen einen Stamm und darüber eine Krone.")
tf("Ackersenf, Gartenerbse und Sonnenblume sind ganz verschieden, haben aber denselben Grundbauplan.", True,
   "Richtig. Alle haben Wurzel, Sprossachse, Laubblätter und Blüten.")
mc("Womit nimmt eine Pflanze Wasser und Mineralsalze aus dem Boden auf?", ["mit den Wurzelhaaren der Wurzel", "mit den Blüten",
   "mit den Blättern", "mit der Rinde"], 0, "Die feinen Wurzelhaare vergrößern die Oberfläche. So kann viel Wasser aufgenommen werden.")
mc("Warum hat eine Wurzel so viele feine Wurzelhaare?", ["Sie vergrößern die Oberfläche für die Wasseraufnahme.",
   "Sie halten die Wurzel warm.", "Sie sind zur Fortpflanzung da.", "Sie schützen vor Tieren."], 0,
   "Viel Oberfläche bedeutet viel Kontakt zum Boden und damit viel Aufnahme.")
mc("Wie gelangt Wasser in der Sprossachse nach oben?", ["durch dünne Röhren (Leitgefäße) mit Hilfe der Kapillarität",
   "es wird von Insekten getragen", "es fällt mit dem Regen nach oben", "es gelangt gar nicht nach oben"], 0,
   "In den engen Leitgefäßen steigt Wasser auf, ähnlich wie in Kapillarröhrchen.")
mc("Ben stellt eine Weiße Taubnessel in gefärbtes Wasser. Was sieht er nach einiger Zeit im Querschnitt der Sprossachse?",
   ["gefärbte Punkte: die Leitgefäße", "nichts", "eine ganz gefärbte Fläche ohne Muster", "Blüten"], 0,
   "Das gefärbte Wasser steigt in den Leitgefäßen. Unter der Lupe erkennt man sie als farbige Punkte.")
mc("Über welche Teile nimmt die Pflanze Kohlenstoffdioxid aus der Luft auf?", ["über kleine Öffnungen in den Laubblättern",
   "über die Wurzelhaare", "über die Blütenblätter allein", "gar nicht"], 0, "An der Blattunterseite liegen viele winzige Öffnungen (Spaltöffnungen).")
mc("Lea stülpt eine Plastiktüte über eine Topfpflanze. Nach einigen Stunden sind innen Tropfen. Was zeigt das?",
   ["Die Blätter geben Wasserdampf ab.", "Es hat in der Tüte geregnet.", "Die Tüte ist undicht.", "Die Pflanze nimmt Wasser aus der Tüte auf."], 0,
   "Die Pflanze gibt über die Blätter Wasserdampf ab. Er kondensiert an der Folie.")
multi("Was braucht eine Pflanze, um Traubenzucker herzustellen?", ["Wasser", "Kohlenstoffdioxid", "Licht", "Blattgrün (Chlorophyll)",
      "Sand"], [0, 1, 2, 3], "Mit Licht, Wasser und Kohlenstoffdioxid bildet das Blattgrün Traubenzucker und Sauerstoff.")
order("Ordne zu einem Schema der Fotosynthese.", ["Wasser und Kohlenstoffdioxid", "+ Licht im Blattgrün", "→ Traubenzucker und Sauerstoff"],
      "Wasser + Kohlenstoffdioxid → (Licht, Chlorophyll) → Traubenzucker + Sauerstoff.")
cloze("Im Blattgrün entstehen aus Wasser und ___ mit Hilfe von Sonnenlicht ___ und Sauerstoff.",
      [["Kohlenstoffdioxid", "Kohlendioxid", "CO2", "CO₂"], ["Traubenzucker", "Zucker", "Glucose", "Glukose"]],
      "Diesen Vorgang nennt man Fotosynthese.")
short("Wie heißt der grüne Farbstoff in den Laubblättern?", ["Chlorophyll", "Blattgrün"],
      "Chlorophyll fängt das Sonnenlicht ein. Ohne es keine Fotosynthese.")
spell("Schreibe den Fachbegriff für Blattgrün richtig: Chloro…", ["Chlorophyll"],
      "Chlorophyll schreibt man mit „ph“ und „ll“: Chlo-ro-phyll.", "Es endet auf „-phyll“.")
short("Welches Gas geben Pflanzen bei der Fotosynthese ab?", ["Sauerstoff", "O2", "O₂"],
      "Den Sauerstoff brauchen Menschen und Tiere zum Atmen.")
tf("Pflanzen brauchen zum Herstellen von Traubenzucker Licht.", True,
   "Richtig. Im Dunkeln kann keine Fotosynthese stattfinden.")
mc("Wofür nutzt die Pflanze den gebildeten Traubenzucker?", ["für Wachstum und zur Gewinnung von Energie",
   "nur, um süß zu schmecken", "um Wasser zu speichern", "gar nicht, er wird weggeworfen"], 0,
   "Aus Traubenzucker baut die Pflanze z. B. Stärke, Fette und Farbstoffe auf.")
multi("Welche Stoffe kann die Pflanze aus Traubenzucker aufbauen?", ["Stärke", "Fette", "Farbstoffe", "Eisen"], [0, 1, 2],
      "Traubenzucker ist der Grundbaustoff. Eisen ist ein Mineralstoff aus dem Boden.")
mc("Mia zieht Kresse in zwei Schalen: eine im Hellen, eine im dunklen Schrank. Was beobachtet sie nach einer Woche?",
   ["Im Dunkeln ist die Kresse lang, dünn und gelblich.", "Im Dunkeln ist die Kresse grüner.", "Beide sind gleich.",
    "Im Hellen wächst gar nichts."], 0, "Ohne Licht fehlt die Fotosynthese. Die Keimlinge strecken sich lang und bleiben blass.")
mc("Wie weist man nach, dass die Wurzel Wasser aufnimmt?", ["Pflanze in ein Glas Wasser mit Ölschicht stellen und den Wasserstand beobachten",
   "Pflanze ausreißen und trocknen", "Blätter abschneiden", "Pflanze in Sand ohne Wasser stellen"], 0,
   "Die Ölschicht verhindert das Verdunsten. Sinkt der Wasserstand, hat die Pflanze es aufgenommen.")
mc("Wozu dient im Wurzelversuch das zweite Glas ohne Pflanze, aber mit Wasser und Öl?", ["als Kontrollversuch",
   "als Ersatz, falls das erste kaputtgeht", "zum Trinken", "zur Dekoration"], 0,
   "Im Kontrollglas zeigt sich, dass das Wasser ohne Pflanze nicht weniger wird.")
tf("Der Sauerstoff, den wir atmen, stammt größtenteils von Pflanzen (an Land und im Meer).", True,
   "Richtig. Pflanzen und Algen bilden bei der Fotosynthese den Sauerstoff.")
mc("Wo findet die Fotosynthese vor allem statt?", ["in den grünen Laubblättern", "in der Wurzel", "in den Samen", "in der Rinde"], 0,
   "Dort ist am meisten Blattgrün und Licht.")
mc("Was sind Mineralsalze für die Pflanze?", ["Nährstoffe aus dem Boden, die mit Wasser aufgenommen werden", "Zucker aus den Blättern",
   "Steine im Boden", "Gase aus der Luft"], 0, "Mineralsalze wie Stickstoff- oder Kaliumsalze brauchen Pflanzen zum Wachsen. Dünger enthält sie.")
order("Ordne den Weg des Wassers durch die Pflanze.", ["Boden", "Wurzelhaare", "Leitgefäße der Sprossachse", "Laubblätter",
      "Abgabe als Wasserdampf"], "Das Wasser wird unten aufgenommen und oben über die Blätter verdunstet.")
tf("Auch Moose und Farne bilden Blüten und Samen.", False, "Falsch. Moose und Farne vermehren sich über Sporen, nicht über Samen.")
mc("Welche Pflanze ist ein Kraut?", ["Gänseblümchen", "Holunder", "Linde", "Fichte"], 0,
   "Das Gänseblümchen hat keinen verholzten Stängel. Holunder ist ein Strauch, Linde und Fichte sind Bäume.")
mc("Was unterscheidet Lebewesen von einem Stein?", ["Lebewesen wachsen und pflanzen sich fort.", "Steine sind immer größer.",
   "Lebewesen sind immer grün.", "Steine sind leichter."], 0, "Steine zeigen keine Kennzeichen des Lebens.")
mc("Wie nennt man die Fähigkeit von Lebewesen, auf Reize wie Licht oder Berührung zu reagieren?", ["Reizbarkeit", "Fortpflanzung",
   "Wachstum", "Verdunstung"], 0, "Eine Pflanze am Fenster dreht ihre Blätter zum Licht. Das ist Reizbarkeit.")
match("Ordne das Kennzeichen des Lebens dem Beispiel zu.", [["Wachstum", "aus dem Keimling wird eine Sonnenblume"],
      ["Fortpflanzung", "eine Katze bekommt Junge"], ["Reizbarkeit", "die Mimose klappt bei Berührung die Blätter zusammen"],
      ["Stoffwechsel", "ein Hase frisst Löwenzahn"]], "Alle Lebewesen zeigen diese Kennzeichen.")
mc("Warum wachsen Pflanzen im Gewächshaus oft besser?", ["Es ist warm und hell, und sie bekommen genug Wasser.",
   "Dort gibt es keine Luft.", "Dort ist es dunkel.", "Dort gibt es Magnete."], 0, "Wärme, Licht und Wasser sind wichtige Wachstumsbedingungen.")
mc("Welcher Satz zur Fotosynthese ist richtig?", ["Pflanzen nehmen Kohlenstoffdioxid auf und geben Sauerstoff ab.",
   "Pflanzen nehmen Sauerstoff auf und geben Traubenzucker in die Luft ab.", "Pflanzen brauchen dafür Dunkelheit.",
   "Pflanzen machen Fotosynthese nur in der Wurzel."], 0, "Bei der Fotosynthese wird CO₂ verbraucht und O₂ gebildet.")
mc("Welche Lebewesengruppe zersetzt abgestorbene Blätter im Wald besonders gut?", ["Pilze und Bakterien", "Vögel", "Fische",
   "Samenpflanzen"], 0, "Pilze und Bakterien zerlegen tote Pflanzen. So entsteht Humus.")
short("Wie heißt die Pflanzengruppe, die Blüten bildet und sich mit Samen vermehrt?", ["Samenpflanzen", "Samenpflanze", "Blütenpflanzen"],
      "Zu den Samenpflanzen gehören fast alle Pflanzen in Garten und Feld.")
tf("Auch eine Pflanze atmet und braucht dafür Sauerstoff.", True,
   "Richtig. Pflanzen atmen Tag und Nacht. Tagsüber bilden sie aber mehr Sauerstoff, als sie verbrauchen.")
mc("Warum lässt eine Zimmerpflanze ohne Wasser die Blätter hängen?", ["Den Zellen fehlt Wasser, sie werden schlaff.",
   "Sie schläft.", "Sie hat zu viel Licht.", "Sie bekommt Blüten."], 0, "Wasser gibt der Pflanze Festigkeit. Fehlt es, welkt sie.")
free("Beschreibe, woher eine Pflanze die Stoffe für die Fotosynthese bekommt und was dabei entsteht.",
     "Wasser und Mineralsalze nimmt die Pflanze mit den Wurzelhaaren aus dem Boden auf. Sie werden in Leitgefäßen der Sprossachse "
     "zu den Blättern transportiert. Kohlenstoffdioxid kommt aus der Luft durch kleine Öffnungen ins Blatt. Im Blattgrün entstehen mit "
     "Sonnenlicht Traubenzucker und Sauerstoff.",
     ["Wasser über Wurzel, CO₂ über Blatt", "Licht/Blattgrün", "Traubenzucker und Sauerstoff"])
mc("Wie heißt der Vorgang, bei dem Pflanzen mit Licht Traubenzucker herstellen?", ["Fotosynthese", "Verdauung", "Verbrennung",
   "Kondensation"], 0, "„Foto“ heißt Licht, „Synthese“ heißt Aufbau: Aufbau mit Hilfe von Licht.")
# ------------------------------------------------------------------ Blüte, Samen, Keimung, Nutzung
topic("bluete")
match("Ordne die Blütenteile ihrer Aufgabe zu.", [["Kelchblätter", "schützen die Knospe"], ["Kronblätter", "locken Insekten an"],
      ["Staubblätter", "bilden den Pollen"], ["Fruchtblatt", "enthält die Samenanlagen mit Eizellen"]],
      "Fast jede Blüte hat diese vier Teile, auch wenn sie sehr verschieden aussehen.")
order("Ordne die Blütenteile von außen nach innen.", ["Kelchblätter", "Kronblätter", "Staubblätter", "Fruchtblatt"],
      "Außen der grüne Kelch, dann die bunten Kronblätter, dann die Staubblätter und in der Mitte das Fruchtblatt.")
multi("Aus welchen Teilen besteht ein Fruchtblatt (Stempel)?", ["Narbe", "Griffel", "Fruchtknoten", "Staubbeutel"], [0, 1, 2],
      "Der Staubbeutel gehört zum Staubblatt.")
short("Wie heißt der klebrige obere Teil des Fruchtblatts, auf dem der Pollen landet?", ["Narbe"],
      "Die Narbe ist klebrig, damit der Pollen daran haften bleibt.")
short("Wie heißt der Blütenstaub, der in den Staubblättern gebildet wird?", ["Pollen", "Blütenstaub", "Pollenkörner"],
      "Pollenkörner enthalten die männlichen Samenzellen.")
mc("Was versteht man unter Bestäubung?", ["Übertragung von Pollen auf die Narbe", "Verschmelzen von Eizelle und Samenzelle",
   "Gießen der Pflanze", "Abfallen der Blätter"], 0, "Bestäubung kommt vor der Befruchtung.")
mc("Was versteht man unter Befruchtung?", ["Verschmelzung einer Samenzelle mit einer Eizelle", "Übertragung von Pollen auf die Narbe",
   "Düngen mit Kompost", "Keimen eines Samens"], 0, "Nach der Bestäubung wächst ein Pollenschlauch zur Eizelle. Dort findet die Befruchtung statt.")
order("Ordne die Vorgänge von der Blüte zur Frucht.", ["Pollen gelangt auf die Narbe (Bestäubung)", "Pollenschlauch wächst zur Eizelle",
      "Samenzelle verschmilzt mit Eizelle (Befruchtung)", "aus der Samenanlage wird ein Samen", "aus dem Fruchtknoten wird eine Frucht"],
      "Aus dem Fruchtknoten entsteht die Frucht, die die Samen enthält.")
match("Ordne zu: Windbestäubung oder Insektenbestäubung?", [["große bunte Blüten mit Duft und Nektar", "Insektenbestäubung"],
      ["unscheinbare Blüten mit sehr viel leichtem Pollen", "Windbestäubung"]],
      "Insekten werden durch Farbe, Duft und Nektar angelockt. Der Wind braucht keine Werbung, aber viel Pollen.")
multi("Welche Pflanzen werden vom Wind bestäubt?", ["Haselnuss", "Gräser", "Roggen", "Kirsche", "Sonnenblume"], [0, 1, 2],
      "Hasel, Gräser und Getreide wie Roggen sind windbestäubt. Kirsche und Sonnenblume locken Insekten an.")
mc("Warum haben windbestäubte Pflanzen oft keine bunten Kronblätter?", ["Sie müssen keine Insekten anlocken.",
   "Sie mögen keine Farben.", "Der Wind würde sie abreißen.", "Sie blühen nachts."], 0, "Bunte Blätter sind Werbung für Insekten.")
tf("Heuschnupfen wird oft durch Pollen windbestäubter Pflanzen ausgelöst.", True,
   "Richtig. Gräser und Bäume wie Birke und Hasel geben große Mengen Pollen in die Luft ab.")
mc("Warum sind Bienen für den Obstanbau wichtig?", ["Sie bestäuben die Blüten, sonst entstehen kaum Früchte.",
   "Sie fressen Schädlinge.", "Sie gießen die Bäume.", "Sie düngen den Boden."], 0,
   "Ohne Bestäubung keine Befruchtung und keine Früchte.")
match("Ordne die Teile eines Bohnensamens zu.", [["Samenschale", "schützt den Samen"], ["Keimblätter", "speichern Nährstoffe wie Stärke"],
      ["Keimling", "daraus wächst die neue Pflanze"]], "Ein Samen ist wie ein Lunchpaket mit Baby-Pflanze darin.")
mc("Welcher Speicherstoff ist in Bohnensamen besonders häufig?", ["Stärke", "Kochsalz", "Eisen", "Sand"], 0,
   "Stärke versorgt den Keimling mit Energie, bis er selbst Fotosynthese machen kann.")
mc("Wie weist man Stärke in einem Samen nach?", ["mit Iod-Kaliumiodid-Lösung: Stärke färbt sich blauschwarz",
   "mit einem Magneten", "durch Wiegen", "mit Kalkwasser"], 0, "Iod-Kaliumiodid-Lösung färbt Stärke blauschwarz.")
mc("Wie weist man Fett in Rapssamen nach?", ["Fettfleckprobe: Samen auf Papier zerdrücken, es entsteht ein durchscheinender Fleck",
   "Iodprobe: Blaufärbung", "mit dem Thermometer", "mit dem Magneten"], 0,
   "Ein Fettfleck trocknet nicht weg und lässt Licht durchscheinen. Ein Wasserfleck verschwindet beim Trocknen.")
tf("Ein Wasserfleck auf Papier verschwindet beim Trocknen, ein Fettfleck bleibt.", True,
   "Richtig. Daran unterscheidet man bei der Fettfleckprobe Fett von Wasser.")
order("Ordne die Entwicklung einer Bohne.", ["Samen nimmt Wasser auf (Quellung)", "Keimwurzel bricht durch die Samenschale (Keimung)",
      "Keimstängel wächst nach oben", "erste Laubblätter entfalten sich"],
      "Quellung, Keimung, Wachstum: So entwickelt sich aus dem Samen eine Pflanze.")
short("Wie heißt der Vorgang, bei dem ein trockener Samen Wasser aufnimmt und dicker wird?", ["Quellung", "Quellen", "Aufquellen"],
      "Erst nach der Quellung kann der Samen keimen.")
multi("Was braucht ein Samen zum Keimen?", ["Wasser", "passende Temperatur (Wärme)", "Luft (Sauerstoff)", "Licht unbedingt",
      "Dünger"], [0, 1, 2], "Viele Samen keimen auch im Dunkeln, im Boden. Licht braucht erst die junge Pflanze zum Wachsen.")
tf("Die meisten Samen brauchen zum Keimen unbedingt Licht.", False,
   "Falsch. Samen keimen in der dunklen Erde. Wichtig sind Wasser, Wärme und Luft. Licht brauchen erst die jungen Pflanzen.")
mc("Ben legt Kressesamen auf trockene Watte. Was passiert?", ["Sie keimen nicht, weil das Wasser fehlt.", "Sie keimen schneller.",
   "Sie werden zu Bohnen.", "Sie schmelzen."], 0, "Ohne Wasser gibt es keine Quellung und keine Keimung.")
mc("Lea stellt feuchte Kressesamen in den Kühlschrank (etwa 5 °C). Was erwartet sie?", ["Sie keimen kaum oder nur sehr langsam.",
   "Sie keimen viel schneller als im Warmen.", "Sie verbrennen.", "Sie werden zu Eis und wachsen trotzdem schnell."], 0,
   "Kresse braucht Wärme zum Keimen. Bei Kälte läuft alles sehr langsam.")
cloze("Ein Samen besteht aus Samenschale und ___. Die Keimblätter speichern Nährstoffe wie ___ und Fett.",
      [["Keimling", "Embryo"], ["Stärke"]], "Die Speicherstoffe versorgen den Keimling, bis er eigene Blätter hat.")
mc("Was ist eine Samenpflanze?", ["eine Pflanze, die Blüten bildet und sich durch Samen fortpflanzt", "jede grüne Pflanze",
   "eine Pflanze ohne Wurzel", "ein Pilz"], 0, "Moose und Farne gehören nicht dazu, denn sie bilden keine Samen.")
match("Ordne zu: geschlechtliche oder ungeschlechtliche Fortpflanzung?", [["Steckling einer Geranie", "ungeschlechtlich"],
      ["Samen nach Befruchtung", "geschlechtlich"]], "Bei der geschlechtlichen Fortpflanzung verschmelzen Eizelle und Samenzelle.")
mc("Wie vermehrt man eine Zimmerpflanze ungeschlechtlich?", ["mit einem Steckling, der im Wasser Wurzeln bildet",
   "durch Bestäubung mit einem Pinsel", "durch Aussäen von Samen", "gar nicht"], 0,
   "Ein abgeschnittener Trieb bildet Wurzeln. Die neue Pflanze gleicht der Mutterpflanze.")
tf("Bei ungeschlechtlicher Fortpflanzung findet keine Befruchtung statt.", True,
   "Richtig. Die neue Pflanze entsteht aus einem Teil der Mutterpflanze.")
mc("Was haben geschlechtliche und ungeschlechtliche Fortpflanzung gemeinsam?", ["Es entstehen Nachkommen.",
   "Es wird immer Pollen gebraucht.", "Es entstehen immer Samen.", "Es braucht immer Insekten."], 0,
   "Beide Arten sorgen für Nachkommen.")
mc("Woran erkennt man Kreuzblütengewächse wie Raps und Ackersenf?", ["vier Kronblätter, die über Kreuz stehen", "fünf Kronblätter in Glockenform",
   "gar keine Blüten", "Blüten mit hundert Kronblättern"], 0, "Typisch sind 4 Kelchblätter, 4 Kronblätter über Kreuz und Schotenfrüchte.")
multi("Welche Pflanzen gehören zu den Kreuzblütengewächsen?", ["Raps", "Ackersenf", "Kohlrabi", "Gartenerbse", "Sonnenblume"], [0, 1, 2],
      "Auch alle Kohlsorten sind Kreuzblütengewächse. Die Erbse ist ein Schmetterlingsblütengewächs, die Sonnenblume ein Korbblütengewächs.")
short("Wie heißt die typische längliche Frucht der Kreuzblütengewächse, z. B. beim Raps?", ["Schote", "Schoten"],
      "Die Schote öffnet sich bei Reife und gibt die Samen frei.")
mc("Was ist eine Pflanzenfamilie?", ["eine Gruppe von Pflanzen mit ähnlichen Merkmalen, z. B. im Blütenbau", "Pflanzen in einem Topf",
   "alle Pflanzen in einem Garten", "Pflanzen derselben Farbe"], 0, "Pflanzen einer Familie haben z. B. gleich gebaute Blüten oder Früchte.")
match("Ordne zu: Wildpflanze oder Kulturpflanze?", [["Löwenzahn auf der Wiese", "Wildpflanze"], ["Weizen auf dem Feld", "Kulturpflanze"]],
      "Kulturpflanzen werden vom Menschen angebaut und gezüchtet.")
multi("Welche Bedeutung haben wildwachsende Samenpflanzen in der Natur?", ["Lebensraum für Tiere", "Nahrung für Tiere",
      "Bildung von Sauerstoff", "Erzeugung von Strom"], [0, 1, 2], "Pflanzen sind Grundlage für fast alles Leben an Land.")
match("Ordne die Nutzung der Pflanze zu.", [["Baumwolle", "Textilien"], ["Kamille", "Heilkraut"], ["Fichte", "Bauholz"],
      ["Kartoffel", "Nahrung"], ["Raps", "Öl als Energieträger und Speiseöl"]],
      "Der Mensch nutzt Pflanzen für Nahrung, Kleidung, Bauen, Energie und Medizin.")
mc("Welche Pflanze liefert Fasern für Jeansstoff?", ["Baumwolle", "Kartoffel", "Raps", "Löwenzahn"], 0,
   "Die Samenhaare der Baumwolle werden zu Garn versponnen.")
mc("Welcher Teil der Pflanze wird beim Weizen gegessen?", ["die Samen (Körner)", "die Wurzeln", "die Blätter", "die Blüten"], 0,
   "Aus Weizenkörnern macht man Mehl.")
mc("Welchen Pflanzenteil isst man bei der Kartoffel?", ["eine verdickte unterirdische Sprossknolle", "die Frucht", "die Blüte",
   "den Samen"], 0, "Die Kartoffelknolle ist ein Speicherorgan. Die grünen Früchte der Kartoffel sind giftig!")
tf("Die Früchte der Kartoffelpflanze (grüne Beeren) sind giftig.", True,
   "Richtig. Gegessen werden nur die Knollen, und auch die nur gekocht und ohne grüne Stellen.")
mc("Welche Aufgabe hat die Frucht?", ["Sie schützt die Samen und hilft bei ihrer Verbreitung.", "Sie macht Fotosynthese.",
   "Sie nimmt Wasser aus dem Boden auf.", "Sie bildet Pollen."], 0, "Tiere fressen z. B. Früchte und verbreiten die Samen.")
mc("Wie werden die Samen des Löwenzahns verbreitet?", ["durch den Wind mit kleinen Schirmchen", "durch Eichhörnchen, die sie vergraben",
   "durch Wasser in Flüssen", "gar nicht"], 0, "Die „Pusteblume“ trägt viele Früchte mit Flugschirmen.")
spell("Schreibe richtig: Die Übertragung von Pollen auf die Narbe heißt B…", ["Bestäubung"],
      "Bestäubung kommt von „Staub“: Der Blütenstaub wird übertragen.", "Es steckt das Wort „Staub“ darin.")
mc("Wie heißt die Zeichnung, die zeigt, wie viele Blütenteile eine Blüte hat und wie sie angeordnet sind?",
   ["Blütendiagramm", "Klimadiagramm", "Stammbaum", "Landkarte"], 0, "Im Blütendiagramm sieht man die Blüte wie von oben als Kreise.")
mc("Warum sollte man Wildblumen am Wegrand nicht einfach ausreißen?", ["Sie sind Nahrung und Lebensraum für Insekten.",
   "Sie sind alle giftig.", "Sie wachsen nie nach.", "Es ist zu anstrengend."], 0,
   "Manche Pflanzen stehen sogar unter Naturschutz. Wildbienen sind auf sie angewiesen.")
free("Beschreibe, wie aus einer Kirschblüte eine Kirsche wird. Verwende die Begriffe Bestäubung und Befruchtung.",
     "Eine Biene bringt Pollen von einer anderen Kirschblüte auf die Narbe. Das ist die Bestäubung. Ein Pollenschlauch wächst durch den "
     "Griffel zur Eizelle im Fruchtknoten, Samenzelle und Eizelle verschmelzen. Das ist die Befruchtung. Danach fallen die Kronblätter ab, "
     "aus dem Fruchtknoten wächst die Kirsche mit dem Kern als Samen.",
     ["Bestäubung richtig erklärt", "Befruchtung richtig erklärt", "Fruchtknoten wird Frucht"])
mc("Was entsteht bei der Kirsche aus der befruchteten Samenanlage?", ["der Samen im Kern", "das Fruchtfleisch", "der Stiel",
   "das Laubblatt"], 0, "Die Samenanlage wird zum Samen. Das Fruchtfleisch entsteht aus der Wand des Fruchtknotens.")
# ------------------------------------------------------------------ Wirbeltiere
topic("wirbeltiere")
mc("Was haben alle Wirbeltiere gemeinsam?", ["ein Innenskelett mit Schädel und Wirbelsäule", "Federn", "Fell", "Kiemen"], 0,
   "Die Wirbelsäule gibt den Wirbeltieren ihren Namen.")
multi("Welche fünf Klassen gehören zu den Wirbeltieren?", ["Fische", "Lurche", "Kriechtiere", "Vögel", "Säugetiere", "Insekten"],
      [0, 1, 2, 3, 4], "Insekten haben keine Wirbelsäule. Sie sind Wirbellose.")
match("Ordne jedes Tier seiner Wirbeltierklasse zu.", [["Bachforelle", "Fische"], ["Grasfrosch", "Lurche"], ["Ringelnatter", "Kriechtiere"],
      ["Graugans", "Vögel"], ["Rotfuchs", "Säugetiere"]], "Das sind die Beispieltiere aus dem Unterricht.")
tf("Ein Regenwurm ist ein Wirbeltier.", False, "Falsch. Der Regenwurm hat kein Knochenskelett und keine Wirbelsäule. Er ist ein Wirbelloser.")
multi("Welche Tiere sind Wirbellose?", ["Regenwurm", "Biene", "Weinbergschnecke", "Eidechse", "Maus"], [0, 1, 2],
      "Eidechse und Maus haben eine Wirbelsäule.")
mc("Zu welcher Klasse gehört der Delfin?", ["Säugetiere", "Fische", "Lurche", "Kriechtiere"], 0,
   "Der Delfin atmet mit Lungen, bringt lebende Junge zur Welt und säugt sie.", "Wie atmet ein Delfin?")
mc("Zu welcher Klasse gehört die Fledermaus?", ["Säugetiere", "Vögel", "Insekten", "Kriechtiere"], 0,
   "Fledermäuse haben Fell und säugen ihre Jungen. Sie können als einzige Säugetiere richtig fliegen.")
mc("Zu welcher Klasse gehört die Blindschleiche?", ["Kriechtiere", "Lurche", "Säugetiere", "Fische"], 0,
   "Die Blindschleiche sieht aus wie eine Schlange, ist aber eine Echse ohne Beine. Sie hat trockene Haut mit Schuppen.")
match("Ordne die Atmungsorgane den Klassen zu.", [["Fische", "Kiemen"], ["Säugetiere", "Lungen"],
      ["erwachsene Lurche", "Lunge und feuchte Haut"]], "Kaulquappen atmen noch mit Kiemen, erwachsene Frösche mit Lunge und Haut.")
match("Ordne die Körperbedeckung der Klasse zu.", [["Vögel", "Federn"], ["Säugetiere", "Haare (Fell)"],
      ["Kriechtiere", "trockene Haut mit Hornschuppen"], ["Lurche", "feuchte, schleimige Haut ohne Schuppen"],
      ["Fische", "Schleimhaut mit Schuppen"]], "Die Körperbedeckung ist ein gutes Merkmal zum Bestimmen.")
match("Ordne zu: wechselwarm oder gleichwarm?", [["Eidechse", "wechselwarm"], ["Amsel", "gleichwarm"]],
      "Vögel und Säugetiere halten ihre Körpertemperatur gleich. Fische, Lurche und Kriechtiere sind wechselwarm.")
mc("Was bedeutet „wechselwarm“?", ["Die Körpertemperatur passt sich der Umgebung an.", "Das Tier wechselt seinen Wohnort.",
   "Das Tier ist immer warm.", "Das Tier hat ein Fell."], 0, "Wechselwarme Tiere werden bei Kälte träge. Deshalb sonnen sich Eidechsen.")
multi("Welche Tierklassen sind gleichwarm?", ["Vögel", "Säugetiere", "Fische", "Lurche", "Kriechtiere"], [0, 1],
      "Nur Vögel und Säugetiere halten ihre Körpertemperatur konstant.")
cloze("Wirbeltiere haben ein ___ mit Schädel und ___.", [["Innenskelett", "Skelett", "Knochenskelett"], ["Wirbelsäule"]],
      "Das ist die Definition des Wirbeltiers.")
multi("Welche Teile hat das Skelett eines Wirbeltiers?", ["Schädel", "Wirbelsäule", "Schulter- und Beckengürtel", "Gliedmaßenskelett",
      "Panzer aus Chitin"], [0, 1, 2, 3], "Einen Chitinpanzer haben Insekten, also Wirbellose.")
match("Ordne den Bau der Vordergliedmaßen der Fortbewegung zu.", [["Rotfuchs: Beine", "Laufen an Land"],
      ["Fledermaus: lange Fingerknochen mit Flughaut", "Fliegen"], ["Delfin: Flosse", "Schwimmen"]],
      "Alle haben dieselben Knochen im Arm, aber in unterschiedlicher Form, angepasst an den Lebensraum.")
tf("Die Flosse eines Delfins, der Flügel einer Fledermaus und das Bein eines Fuchses haben denselben Grundbauplan der Knochen.", True,
   "Richtig. Oberarm, Unterarm und Handknochen sind überall vorhanden, nur verschieden geformt.")
multi("Wie ist die Bachforelle an das Leben im Wasser angepasst?", ["stromlinienförmiger Körper", "schleimige Haut mit Schuppen",
      "Flossen", "Schwimmblase", "Federn"], [0, 1, 2, 3], "Die Stromlinienform verringert den Wasserwiderstand.")
mc("Wozu dient die Schwimmblase eines Fisches?", ["zum Schweben in einer bestimmten Wassertiefe", "zum Atmen an Land",
   "zum Fressen", "zum Hören"], 0, "Mit mehr oder weniger Gas in der Schwimmblase kann der Fisch steigen oder sinken.")
mc("Wie atmet ein Fisch?", ["Er nimmt den im Wasser gelösten Sauerstoff über die Kiemen auf.", "Er atmet mit Lungen an der Oberfläche.",
   "Er atmet gar nicht.", "Er atmet durch die Flossen."], 0, "Die dünnen Kiemenblättchen sind gut durchblutet. Dort geht Sauerstoff ins Blut.")
order("Ordne die Entwicklung des Grasfroschs.", ["Laich im Wasser", "Kaulquappe mit Kiemen und Ruderschwanz",
      "Hinterbeine wachsen", "Vorderbeine wachsen, Schwanz bildet sich zurück", "junger Frosch geht an Land"],
      "Diese Verwandlung nennt man Metamorphose.")
mc("Wie atmet eine junge Kaulquappe?", ["mit Kiemen", "mit Lungen", "durch Federn", "gar nicht"], 0,
   "Kaulquappen leben im Wasser wie Fische. Später bilden sich Lungen.")
mc("Wo findet die Befruchtung beim Grasfrosch statt?", ["außerhalb des Körpers im Wasser (äußere Befruchtung)",
   "im Körper des Weibchens", "an Land im Nest", "gar nicht"], 0, "Das Weibchen legt Laich, das Männchen gibt Samenzellen darüber.")
mc("Wie bewegt sich die Ringelnatter fort?", ["Sie schlängelt sich mit Bauchmuskeln und Bauchschuppen.", "Sie hüpft.",
   "Sie läuft auf vier Beinen.", "Sie fliegt."], 0, "Die breiten Bauchschuppen stemmen sich gegen den Boden.")
mc("Warum können Kriechtiere in trockenen Gebieten leben?", ["Ihre Haut mit Hornschuppen schützt vor Austrocknung.",
   "Sie trinken sehr viel.", "Sie haben Kiemen.", "Sie haben eine schleimige Haut."], 0,
   "Lurche brauchen dagegen feuchte Lebensräume, weil ihre Haut leicht austrocknet.")
tf("Ringelnattern sind giftig und für Menschen gefährlich.", False,
   "Falsch. Ringelnattern sind ungiftig. Man erkennt sie an den gelben Flecken am Hinterkopf.")
multi("Wie ist ein Vogel ans Fliegen angepasst?", ["Vordergliedmaßen als Flügel", "hohle, leichte Knochen", "Federn",
      "stromlinienförmiger Körper", "schwere Knochen"], [0, 1, 2, 3], "Alles an einem Vogel spart Gewicht und verringert den Luftwiderstand.")
mc("Warum geht die Graugans im Wasser nicht unter und wird nicht nass?", ["Ihr Gefieder ist eingefettet und sie hat Schwimmfüße.",
   "Sie hat eine Schwimmblase.", "Sie hat Kiemen.", "Sie ist aus Holz."], 0,
   "Das Fett aus der Bürzeldrüse macht die Federn wasserabweisend. Mit den Schwimmhäuten rudert sie.")
mc("Was ist typisch für alle Säugetiere?", ["Die Jungen werden mit Muttermilch gesäugt.", "Sie legen Eier mit Kalkschale.",
   "Sie atmen mit Kiemen.", "Sie haben Federn."], 0, "Daher kommt der Name „Säugetiere“.")
match("Ordne zu: Nesthocker oder Nestflüchter?", [["junge Maus: nackt, blind", "Nesthocker"],
      ["junges Pferd: läuft nach kurzer Zeit", "Nestflüchter"]],
      "Nesthocker sind bei der Geburt hilflos, Nestflüchter können bald laufen und sehen.")
multi("Welche Jungtiere sind Nestflüchter?", ["Fohlen", "Kalb", "Hühnerküken", "junge Katze", "junges Kaninchen"], [0, 1, 2],
      "Katzen und Kaninchen kommen blind und hilflos zur Welt. Feldhasen sind dagegen Nestflüchter.")
order("Ordne die Fortpflanzung eines Säugetiers.", ["Paarung", "innere Befruchtung der Eizelle", "Embryo entwickelt sich in der Gebärmutter",
      "Geburt", "Säugen mit Muttermilch"], "Bei Säugetieren entwickelt sich das Junge im Körper der Mutter.")
mc("Wo entwickelt sich der Embryo eines Säugetiers?", ["im Körper der Mutter (Gebärmutter)", "in einem Ei im Nest", "im Wasser",
   "im Körper des Vaters"], 0, "Vögel, Kriechtiere und die meisten Fische legen dagegen Eier.")
order("Ordne, was mit der Nahrung eines Säugetiers passiert.", ["Nahrung wird aufgenommen und zerkleinert",
      "Nahrung wird in Bausteine zerlegt", "Bausteine gelangen ins Blut", "Blut transportiert sie in alle Körperteile",
      "Nutzung für Wachstum und Energie"], "Diese Schritte gelten für alle Säugetiere, auch für den Menschen.")
mc("Wie gelangt Sauerstoff zu den Muskeln eines Säugetiers?", ["über die Lunge ins Blut und mit dem Blut zu den Muskeln",
   "über die Haut direkt in die Muskeln", "über den Magen", "über die Haare"], 0, "Das Blut ist das Transportmittel des Körpers.")
match("Ordne die Tiere nach ihrer Beziehung zum Menschen.", [["Hund", "Heimtier"], ["Hausschwein", "Nutztier"], ["Reh", "Wildtier"]],
      "Wirbeltiere kann man auch danach ordnen, ob und wie der Mensch sie hält.")
mc("Welche Folge hat das Abholzen von Hecken für Vögel?", ["Sie verlieren Nahrung und Brutplätze.", "Sie bekommen mehr Nistplätze.",
   "Es hat keine Folgen.", "Sie können besser fliegen."], 0, "Hecken bieten Beeren, Insekten und Schutz für Nester.")
mc("Warum sollte man Steinhaufen und Totholz im Garten liegen lassen?", ["Sie sind Lebensraum für Eidechsen, Schlangen und Insekten.",
   "Sie sehen ordentlich aus.", "Sie halten Vögel fern.", "Damit der Rasen schneller wächst."], 0,
   "Kriechtiere sonnen sich dort und finden Verstecke und Nahrung.")
multi("Welche Maßnahmen schützen Wirbeltiere?", ["Nistkästen aufhängen", "Krötenzäune an Straßen", "Teiche anlegen",
      "Hecken roden", "Bäche begradigen und betonieren"], [0, 1, 2],
      "Hecken roden und Bäche betonieren zerstören Lebensräume.")
mc("Was kann passieren, wenn in einem See eine Fischart fast vollständig abgefischt wird?", ["Die Nahrungskette gerät durcheinander.",
   "Der See wird größer.", "Nichts.", "Das Wasser wird wärmer."], 0,
   "Tiere, die diese Fische fressen, finden zu wenig Nahrung. Ihre Beutetiere vermehren sich dagegen stark.")
mc("Welches Merkmal unterscheidet Vögel von allen anderen Wirbeltierklassen?", ["Federn", "Wirbelsäule", "Lungen", "Eier legen"], 0,
   "Nur Vögel haben Federn. Eier legen auch Fische, Lurche und Kriechtiere.")
tf("Fledermäuse sind Vögel, weil sie fliegen können.", False, "Falsch. Fledermäuse haben Fell und säugen ihre Jungen. Sie sind Säugetiere.")
tf("Wale sind Fische, weil sie im Wasser leben.", False, "Falsch. Wale atmen mit Lungen und säugen ihre Jungen. Sie sind Säugetiere.")
spell("Schreibe den Namen der Klasse richtig, zu der Eidechsen und Schlangen gehören: K…tiere", ["Kriechtiere"],
      "Kriechtiere heißen auch Reptilien.", "Sie kriechen über den Boden.")
short("Wie nennt man die Verwandlung von der Kaulquappe zum Frosch?", ["Metamorphose", "Verwandlung"],
      "Metamorphose bedeutet Gestaltwandel.")
match("Ordne die Befruchtung zu.", [["Grasfrosch", "äußere Befruchtung im Wasser"], ["Graugans", "innere Befruchtung, Ei mit Kalkschale"],
      ["Rotfuchs", "innere Befruchtung, Embryo im Mutterleib"]],
      "Je nach Klasse findet Befruchtung und Entwicklung innerhalb oder außerhalb des Körpers statt.")
free("Vergleiche Bachforelle und Rotfuchs in zwei Merkmalen (z. B. Atmung, Körperbedeckung, Körpertemperatur).",
     "Die Bachforelle atmet mit Kiemen, der Rotfuchs mit Lungen. Die Forelle hat eine schleimige Haut mit Schuppen, der Fuchs ein Fell. "
     "Die Forelle ist wechselwarm, der Fuchs gleichwarm.", ["zwei Merkmale richtig verglichen"])
mc("Warum findet man Kröten im Frühjahr oft auf Straßen?", ["Sie wandern zu ihren Laichgewässern.", "Sie suchen warmen Asphalt zum Schlafen.",
   "Sie fliehen vor dem Regen.", "Sie suchen Futter auf Autos."], 0,
   "Viele Kröten werden dabei überfahren. Krötenzäune und Tunnel helfen.")
# ------------------------------------------------------------------ Der Mensch
topic("mensch")
multi("Welche Teile gehören zum Skelett des Menschen?", ["Schädel", "Wirbelsäule", "Brustkorb", "Schulter- und Beckengürtel",
      "Arm- und Beinskelett"], [0, 1, 2, 3, 4], "Das Skelett des Menschen ist wie das aller Wirbeltiere gegliedert.")
match("Ordne die Knochen ihrer Aufgabe zu.", [["Schädel", "schützt das Gehirn"], ["Brustkorb", "schützt Herz und Lunge"],
      ["Wirbelsäule", "trägt den Körper und schützt das Rückenmark"], ["Oberschenkelknochen", "trägt das Körpergewicht beim Gehen"]],
      "Knochen stützen und schützen den Körper.")
match("Ordne die Knochenform ihrer Funktion zu.", [["Röhrenknochen (z. B. Oberschenkel)", "Stabilität beim Tragen"],
      ["Plattenknochen (z. B. Schädeldach)", "Schutz innerer Organe"]],
      "Röhrenknochen sind innen hohl und trotzdem sehr stabil. Plattenknochen bilden schützende Schalen.")
mc("Welcher ist der längste Knochen des Menschen?", ["Oberschenkelknochen", "Schienbein", "Oberarmknochen", "Schlüsselbein"], 0,
   "Der Oberschenkelknochen ist etwa ein Viertel so lang wie der ganze Körper.")
mc("Welche Form hat die Wirbelsäule des Menschen von der Seite?", ["doppelt S-förmig", "ganz gerade", "kreisrund", "zickzackförmig"], 0,
   "Die Doppel-S-Form federt Stöße beim Laufen und Springen ab.")
mc("Was liegt zwischen den Wirbeln und federt Stöße ab?", ["Bandscheiben", "Muskeln", "Zähne", "Haare"], 0,
   "Bandscheiben sind wie kleine Stoßdämpfer aus Knorpel.")
mc("Was ermöglicht die Bewegung zwischen zwei Knochen?", ["ein Gelenk", "eine Sehne allein", "ein Nerv", "die Haut"], 0,
   "Gelenke verbinden Knochen beweglich miteinander.")
match("Ordne die Gelenke den Körperstellen zu.", [["Kugelgelenk", "Schulter und Hüfte"], ["Scharniergelenk", "Knie und Ellenbogen"]],
      "Kugelgelenke lassen Bewegung in alle Richtungen zu, Scharniergelenke nur in eine Richtung wie eine Tür.")
mc("In welche Richtungen kann man den Arm im Schultergelenk bewegen?", ["in viele Richtungen, auch kreisen", "nur nach vorn",
   "gar nicht", "nur nach oben"], 0, "Das Schultergelenk ist ein Kugelgelenk.")
multi("Was gehört zum Aufbau eines Gelenks?", ["Gelenkkopf", "Gelenkpfanne", "Gelenkknorpel", "Gelenkschmiere", "Zahnschmelz"], [0, 1, 2, 3],
      "Knorpel und Gelenkschmiere sorgen dafür, dass die Knochen glatt aufeinander gleiten.")
mc("Wie bewegen Muskeln die Knochen?", ["Sie ziehen sich zusammen und ziehen über Sehnen am Knochen.", "Sie drücken die Knochen weg.",
   "Sie schieben Luft in die Knochen.", "Sie lassen die Knochen wachsen."], 0, "Muskeln können nur ziehen, nicht schieben.")
tf("Ein Muskel kann nur ziehen, nicht drücken.", True,
   "Richtig. Deshalb arbeiten Muskeln immer paarweise als Gegenspieler, z. B. Beuger und Strecker am Arm.")
match("Ordne zu: Was passiert beim Beugen des Unterarms?", [["Bizeps (Beuger)", "zieht sich zusammen"], ["Trizeps (Strecker)", "wird gedehnt"]],
      "Beim Strecken ist es umgekehrt. Die beiden Muskeln sind Gegenspieler.")
short("Wie heißt der Muskel an der Vorderseite des Oberarms, der den Arm beugt?", ["Bizeps", "Beuger", "Armbeuger", "Bizepsmuskel"],
      "Wenn man „die Muckis zeigt“, spannt man den Bizeps an.")
short("Wie heißen die festen Bänder, die Muskeln mit Knochen verbinden?", ["Sehnen", "Sehne"],
      "Die bekannteste ist die Achillessehne an der Ferse.")
cloze("Muskeln arbeiten als ___: Der Beuger zieht den Unterarm hoch, der ___ streckt ihn wieder.",
      [["Gegenspieler", "Paar", "Muskelpaar"], ["Strecker", "Trizeps"]], "Jeder Muskel braucht einen Gegenspieler.")
multi("Was hält Rücken und Gelenke gesund?", ["regelmäßig Sport treiben", "aufrecht sitzen", "schwere Dinge aus der Hocke heben",
      "den Schulranzen nur über eine Schulter tragen", "stundenlang krumm sitzen"], [0, 1, 2],
      "Ein Ranzen gehört auf beide Schultern. Krummes Sitzen belastet die Wirbelsäule.")
mc("Wie hebt man eine schwere Kiste rückenschonend?", ["in die Knie gehen, Rücken gerade, aus den Beinen heben",
   "mit gestreckten Beinen und rundem Rücken bücken", "mit einem Ruck aus dem Rücken", "mit einem Arm seitlich"], 0,
   "So tragen die starken Beinmuskeln die Last, nicht die Bandscheiben.")
mc("Wie schwer sollte ein Schulranzen ungefähr höchstens sein?", ["etwa ein Zehntel bis ein Siebtel des Körpergewichts",
   "so schwer wie das Kind", "die Hälfte des Körpergewichts", "egal"], 0, "Bei 35 kg Körpergewicht also höchstens etwa 3,5 bis 5 kg.")
calc("Lea wiegt 40 kg. Ihr Ranzen soll höchstens ein Zehntel ihres Körpergewichts wiegen. Wie viele Kilogramm sind das?", "4 kg",
     "40 kg : 10 = 4 kg.", "Teile durch 10.")
multi("Welche Nährstoffgruppen gibt es?", ["Kohlenhydrate", "Fette", "Eiweiße", "Ballaststoffe", "Plastik"], [0, 1, 2],
      "Die drei Nährstoffgruppen sind Kohlenhydrate, Fette und Eiweiße. Ballaststoffe sind wichtig, aber kein Nährstoff im engeren Sinn.")
match("Ordne den Nahrungsbestandteilen ein typisches Lebensmittel zu.", [["Stärke (Kohlenhydrat)", "Kartoffeln"],
      ["Eiweiß", "Quark"], ["Fett", "Butter"], ["Vitamin C", "Paprika"], ["Ballaststoffe", "Vollkornbrot"]],
      "Viele Lebensmittel enthalten mehrere Bestandteile, aber diese sind typische Beispiele.")
match("Ordne die Aufgabe im Körper zu.", [["Kohlenhydrate", "schnelle Energie"], ["Eiweiße", "Baustoff für Muskeln und Wachstum"],
      ["Calcium", "Aufbau der Knochen"], ["Wasser", "Transport und Lösen von Stoffen"]],
      "Jeder Bestandteil der Nahrung hat eine eigene Aufgabe.")
multi("Welche Kohlenhydrate kennst du?", ["Traubenzucker", "Haushaltszucker", "Stärke", "Butterfett"], [0, 1, 2],
      "Butterfett gehört zu den Fetten.")
mc("Wofür sind Ballaststoffe gut?", ["Sie quellen auf und halten den Darm gesund.", "Sie liefern sehr viel Energie.",
   "Sie bauen Muskeln auf.", "Sie färben die Haare."], 0, "Ballaststoffe sind unverdaulich, regen aber die Verdauung an.")
mc("Welche Wirkung hat Vitamin C?", ["Es unterstützt das Immunsystem.", "Es baut Knochen auf.", "Es ist ein Fett.",
   "Es macht müde."], 0, "Vitamin C steckt z. B. in Paprika, Kiwi, Zitrusfrüchten und Kartoffeln.")
mc("Welches Mineralsalz braucht man besonders für Knochen und Zähne?", ["Calcium (Kalzium)", "Kochsalz", "Eisen", "Zucker"], 0,
   "Milch, Käse und grünes Gemüse enthalten viel Calcium.")
order("Ordne den Weg der Nahrung durch den Körper.", ["Mund", "Speiseröhre", "Magen", "Dünndarm", "Dickdarm"],
      "Im Dünndarm werden die meisten Nährstoffbausteine ins Blut aufgenommen.")
mc("Was geschieht bei der Verdauung?", ["Nährstoffe werden in kleinere Bausteine zerlegt.", "Nährstoffe werden größer.",
   "Nahrung wird zu Knochen.", "Nahrung verschwindet einfach."], 0, "Stärke wird zum Beispiel in Traubenzucker-Bausteine zerlegt.")
mc("Wo beginnt die Verdauung von Stärke?", ["im Mund durch den Speichel", "im Dickdarm", "in der Lunge", "im Herzen"], 0,
   "Kaut man lange auf Brot, schmeckt es süßlich. Der Speichel zerlegt Stärke in Zucker.")
tf("Wenn man Brot lange kaut, schmeckt es süßer, weil der Speichel Stärke in Zucker zerlegt.", True,
   "Richtig. Das kann man selbst ausprobieren.")
mc("Wo gelangen die Nährstoffbausteine ins Blut?", ["im Dünndarm", "im Mund", "in der Speiseröhre", "in der Nase"], 0,
   "Die Darmzotten vergrößern die Oberfläche des Dünndarms stark.")
mc("Warum hat der Dünndarm viele kleine Falten und Zotten?", ["Sie vergrößern die Oberfläche für die Aufnahme der Nährstoffe.",
   "Sie machen den Darm hübscher.", "Sie zerkleinern Knochen.", "Sie bilden Luft."], 0,
   "Prinzip der Oberflächenvergrößerung, wie bei den Wurzelhaaren der Pflanzen.")
mc("Wie weist man Stärke in einer Kartoffel nach?", ["Iod-Kaliumiodid-Lösung auftropfen: blauschwarze Färbung", "Fettfleckprobe",
   "mit dem Magneten", "mit dem Thermometer"], 0, "Blauschwarz bedeutet: Stärke ist da.")
tf("Mit der Fettfleckprobe kann man prüfen, ob eine Nuss Fett enthält.", True,
   "Richtig. Zerdrückte Nuss auf Papier hinterlässt einen durchscheinenden Fleck, der nicht wegtrocknet.")
mc("Was bewirkt sehr zuckerhaltige Nahrung an den Zähnen?", ["Bakterien bilden aus Zucker Säuren, die den Zahn angreifen (Karies).",
   "Die Zähne werden härter.", "Die Zähne wachsen schneller.", "Nichts."], 0, "Deshalb ist Zähneputzen nach dem Essen so wichtig.")
order("Ordne, wie Karies entsteht.", ["viel Zucker essen", "Zahnbelag mit Bakterien bildet sich", "Bakterien bilden Säuren",
      "Säure zerstört den Zahnschmelz"], "Zahnhygiene unterbricht diese Kette.")
mc("Was ist eine abwechslungsreiche, vollwertige Ernährung?", ["viel Gemüse, Obst und Getreide, mäßig Milchprodukte, wenig Fett und Süßes",
   "jeden Tag nur Nudeln", "möglichst viel Süßigkeiten", "nur Fleisch"], 0,
   "Der Ernährungskreis zeigt, welche Gruppen man wie oft essen sollte.")
mc("Was kann passieren, wenn man dauerhaft zu viel Fett und Zucker isst und sich wenig bewegt?", ["Übergewicht mit Folgeerkrankungen",
   "man wird automatisch größer", "die Knochen werden stärker", "nichts"], 0, "Energie, die nicht verbraucht wird, speichert der Körper als Fett.")
mc("Was kann bei einseitiger Ernährung entstehen?", ["Mangelerscheinungen, weil wichtige Stoffe fehlen", "mehr Muskeln",
   "bessere Zähne", "längere Haare"], 0, "Fehlt z. B. Vitamin C, wird man anfälliger für Krankheiten.")
mc("Wer braucht mehr Energie aus der Nahrung?", ["Ben, der jeden Tag Fußball trainiert", "Jonas, der den ganzen Tag liest",
   "beide genau gleich viel", "keiner von beiden"], 0, "Wer sich viel bewegt, verbraucht mehr Energie.")
mc("Welches Getränk ist als Durstlöscher am besten?", ["Wasser oder ungesüßter Tee", "Cola", "Limonade", "Energydrink"], 0,
   "Wasser hat keinen Zucker und keine Energie, die man nicht braucht.")
calc("Ein Kind soll etwa 1,5 l am Tag trinken. Wie viele Milliliter sind das?", "1500 ml", "1,5 l = 1500 ml.")
cloze("Kohlenhydrate, Fette und Eiweiße heißen ___. Unverdauliche Pflanzenfasern nennt man ___.",
      [["Nährstoffe", "Nährstoffgruppen"], ["Ballaststoffe"]], "Beides gehört zu einer gesunden Ernährung.")
spell("Schreibe das Fachwort richtig: Die Zerstörung der Zähne durch Säuren heißt K…", ["Karies"],
      "Karies schreibt man mit „K“ und „ie“.", "Es endet auf „-ies“.")
free("Stelle ein gesundes Frühstück zusammen und begründe deine Auswahl.",
     "Vollkornbrot mit Quark, dazu Apfelstücke und ein Glas Wasser. Das Brot liefert Kohlenhydrate und Ballaststoffe, der Quark Eiweiß "
     "und Calcium, der Apfel Vitamine. Wasser löscht den Durst ohne Zucker.",
     ["mehrere Nahrungsgruppen", "Begründung mit Nährstoffen"])
mc("Warum ist Bewegung wichtig für die Knochen?", ["Belastung macht Knochen fester.", "Bewegung macht Knochen weich.",
   "Knochen brauchen keine Bewegung.", "Bewegung macht Knochen kürzer."], 0, "Knochen passen sich an Belastung an und werden stabiler.")
mc("Wie viele Knochen hat ein erwachsener Mensch ungefähr?", ["etwa 206", "etwa 20", "etwa 2000", "etwa 50"], 0,
   "Ein Erwachsener hat rund 206 Knochen. Bei Babys sind es mehr, weil einige später zusammenwachsen.")


def check():
    """Eigene Prüfungen zusätzlich zu katalog.validate_pack."""
    qs = set()
    for t in T:
        key = (t["format"], t["q"])
        assert key not in qs, ("Dublette", t["id"])
        qs.add(key)
        if t["format"] == "match":
            rights = [p[1] for p in t["pairs"]]
            assert len(set(rights)) == len(rights), t["id"]
        if t["format"] in ("mc", "multi"):
            assert len(set(t["options"])) == len(t["options"]), t["id"]
        if t["format"] == "cloze":
            assert t["q"].count("___") == len(t["gaps"]), t["id"]
    counts = {}
    for t in T:
        counts[t["topic"]] = counts.get(t["topic"], 0) + 1
    for tp in TOPICS:
        assert counts.get(tp["id"], 0) >= 48, (tp["id"], counts.get(tp["id"], 0))
        assert sum(1 for t in T if t["topic"] == tp["id"] and t["format"] == "free") <= 2, tp["id"]
    return counts


def main(out):
    counts = check()
    pack = {"subject": "mnt", "version": 1, "title": "Mensch – Natur – Technik Klasse 5/6 (Gymnasium Thüringen)",
            "source": "Lehrplan Mensch-Natur-Technik Gymnasium Thüringen 2026 (Erprobungsfassung, Klassenstufen 5/6)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben", counts)


if __name__ == "__main__":
    main(sys.argv[1])
