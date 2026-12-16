"""Erzeugt mathewelt/backend/mathewelt/packs/physik.json (Physik und Astronomie, Gymnasium Thüringen, Klasse 7 bis 10).

Aufruf: python tools/gen_physik.py mathewelt/backend/mathewelt/packs/physik.json

Bilder kommen aus tools/gen_physik_bilder.py. Rechenaufgaben sind Kurzantworten: Zahlen werden genau geprüft,
die Einheit darf fehlen, aber nicht falsch sein (katalog.text_matches).
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", img=None, **kw):
    cur["n"] += 1
    t = {"id": f"phy-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    t.update(kw)
    if img:
        t["image"] = img
    if hint:
        t["hint"] = hint
    t["explain"] = explain
    T.append(t)


def mc(q, options, answer, explain, hint="", img=None):
    add("mc", q, explain, hint, img, options=options, answer=answer)


def multi(q, options, answer, explain, hint="", img=None):
    add("multi", q, explain, hint, img, options=options, answer=answer)


def tf(q, answer, explain, hint="", img=None):
    add("tf", q, explain, hint, img, answer=answer)


def short(q, answers, explain, hint="", img=None):
    add("short", q, explain, hint, img, answers=answers)


def calc(q, answer, explain, hint="", alt=()):
    """Rechenaufgabe: answer wie „12 m/s“. Die Zahl allein gilt auch. alt: weitere richtige Schreibweisen."""
    add("short", q, explain, hint, answers=[answer, *alt], strict=True)


def cloze(q, gaps, explain, hint=""):
    add("cloze", q, explain, hint, gaps=gaps)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def image(q, img, answer, explain, hint=""):
    regions = REGIONS[img]
    assert answer in regions, (img, answer)
    add("image", q, explain, hint, image=img, regions=regions, answer=answer)


def free(q, model, criteria):
    add("free", q, "", model=model, criteria=criteria)


REGIONS = {
    "phy_schaltzeichen": {"lampe": "Lampe", "batterie": "Batterie (Spannungsquelle)", "schalter": "Schalter",
                          "widerstand": "Widerstand", "amperemeter": "Strommesser (Amperemeter)",
                          "voltmeter": "Spannungsmesser (Voltmeter)", "motor": "Elektromotor", "diode": "Diode"},
    "phy_schaltungen": {"reihe": "Bild A: Reihenschaltung", "parallel": "Bild B: Parallelschaltung"},
    "phy_schatten": {"kernschatten": "Kernschatten (dunkelste Stelle)", "halbschatten": "Halbschatten",
                     "hell": "beleuchtete Stelle"},
    "phy_linsen": {"sammellinse": "Bild A: Sammellinse", "zerstreuungslinse": "Bild B: Zerstreuungslinse"},
    "phy_brennpunkt": {"p4": "Punkt 1", "p1": "Punkt 2 (Mitte der Linse)", "p2": "Punkt 3 (Brennpunkt)", "p3": "Punkt 4"},
    "phy_mondphasen": {"voll": "A: Vollmond", "abnehmend": "B: abnehmender Halbmond", "neu": "C: Neumond",
                       "zunehmend": "D: zunehmender Halbmond"},
    "phy_mondbahn": {"pos1": "Position 1 (Neumond)", "pos2": "Position 2 (abnehmender Halbmond)",
                     "pos3": "Position 3 (Vollmond)", "pos4": "Position 4 (zunehmender Halbmond)"},
    "phy_finsternis": {"sonnenfinsternis": "Bild A: Sonnenfinsternis", "mondfinsternis": "Bild B: Mondfinsternis"},
    "phy_sonnensystem": {"merkur": "Merkur", "venus": "Venus", "erde": "Erde", "mars": "Mars", "jupiter": "Jupiter",
                         "saturn": "Saturn", "uranus": "Uranus", "neptun": "Neptun"},
    "phy_teilchen": {"gasfoermig": "A: gasförmig", "fest": "B: fest", "fluessig": "C: flüssig"},
    "phy_erwaermung": {"eis": "Abschnitt 1: Eis wird erwärmt", "schmelzen": "Abschnitt 2: Eis schmilzt",
                       "wasser": "Abschnitt 3: Wasser wird erwärmt", "sieden": "Abschnitt 4: Wasser siedet",
                       "dampf": "Abschnitt 5: Wasserdampf wird erwärmt"},
    "phy_stabmagnet": {"nah": "Punkt A (direkt am Pol)", "weit": "Punkt B", "mitte": "Punkt C", "rand": "Punkt D"},
}

TOPICS = [
    {"id": "kennenlernen", "name": "Physik und Astronomie kennenlernen", "grade": "7/8"},
    {"id": "masse_dichte", "name": "Masse, Volumen und Dichte", "grade": "7/8"},
    {"id": "bewegung", "name": "Weg, Zeit und Geschwindigkeit", "grade": "7/8"},
    {"id": "kraft", "name": "Kraft, Gewichtskraft und Reibung", "grade": "7/8"},
    {"id": "druck", "name": "Druck und Auftrieb", "grade": "7/8"},
    {"id": "licht", "name": "Licht: Schatten, Reflexion und Brechung", "grade": "7/8"},
    {"id": "linsen", "name": "Linsen, Auge und Kamera", "grade": "7/8"},
    {"id": "erde_mond", "name": "Erde, Mond und Raumfahrt", "grade": "7/8"},
    {"id": "energie", "name": "Energie, Arbeit und Wirkungsgrad", "grade": "7/8"},
    {"id": "sonnensystem", "name": "Sonnensystem und Weltbilder", "grade": "7/8"},
    {"id": "stromkreis", "name": "Ladung und Stromkreis", "grade": "7/8"},
    {"id": "strom_spannung", "name": "Stromstärke, Spannung und Widerstand", "grade": "7/8"},
    {"id": "waerme", "name": "Wärmelehre", "grade": "7/8"},
    {"id": "temperatur", "name": "Temperatur und Thermometer", "grade": "7/8"},
    {"id": "ausdehnung", "name": "Ausdehnung bei Erwärmung", "grade": "7/8"},
    {"id": "waermeuebertragung", "name": "Wärmeübertragung und Wärmedämmung", "grade": "7/8"},
    {"id": "magnetismus", "name": "Magnetismus und Elektromotor", "grade": "7/8"},
    {"id": "protokoll", "name": "Experimente und Versuchsprotokoll", "grade": "7/8"},
]

# ------------------------------------------------------------------ Kennenlernen
topic("kennenlernen")
mc("Womit beschäftigt sich die Astronomie?", ["mit den Himmelskörpern und dem Weltall", "mit Horoskopen",
                                              "mit Gesteinen", "mit Pflanzen"], 0,
   "Die Astronomie ist die Wissenschaft von Sternen, Planeten, Monden und dem Weltall.")
tf("Astronomie und Astrologie sind dasselbe.", False,
   "Falsch. Astronomie ist eine Naturwissenschaft. Astrologie (Horoskope) behauptet einen Einfluss der Sterne auf das Leben, das ist wissenschaftlich nicht belegt.")
mc("Wie findet man nachts die Nordrichtung?", ["mit dem Polarstern", "mit dem Mond", "mit der Venus", "mit dem Orion"], 0,
   "Der Polarstern steht fast genau über dem Nordpol. Man findet ihn, indem man die Hinterkante des Großen Wagens etwa fünfmal verlängert.")
mc("Wofür brauchten Menschen früher die Astronomie besonders?", ["Kalender und Navigation", "Kochen", "Hausbau", "Medizin"], 0,
   "Sonne, Mond und Sterne zeigten die Jahreszeiten an und halfen Seefahrern, ihren Weg zu finden.")
mc("Woher stammen viele Namen heutiger Sternbilder, zum Beispiel Orion, Perseus oder Andromeda?",
   ["aus der griechischen Mythologie", "aus der Bibel", "aus Märchen der Brüder Grimm", "aus dem Englischen"], 0,
   "Die alten Griechen sahen in Sterngruppen Helden und Tiere aus ihren Sagen.")
match("Ordne die Begriffe zu.",
      [["Kohäsion", "Teilchen desselben Stoffes halten zusammen"],
       ["Adhäsion", "Teilchen verschiedener Stoffe haften aneinander"],
       ["Kapillarität", "Wasser steigt in engen Röhrchen nach oben"]],
      "Wassertropfen halten durch Kohäsion zusammen, Wasser haftet durch Adhäsion am Glas, in dünnen Röhrchen steigt es (Kapillarität).")
mc("Warum ist die Beobachtung in der Astronomie so wichtig?",
   ["Man kann mit Sternen keine Experimente machen, nur beobachten.", "weil Sterne laut sind",
    "weil man zu Sternen hinfahren kann", "weil es Pflicht ist"], 0,
   "Sterne sind unerreichbar weit weg. Alles, was wir über sie wissen, stammt aus Licht und anderer Strahlung, die bei uns ankommt.")
mc("Was zeigt ein Schattenstab im Laufe eines Tages?",
   ["dass sich die Erde dreht: Der Schatten wandert und ändert seine Länge", "dass die Sonne stillsteht",
    "dass es regnet", "die Mondphase"], 0,
   "Weil sich die Erde dreht, scheint die Sonne über den Himmel zu wandern. Mittags ist der Schatten am kürzesten.")
tf("In der Physik schreibt man über ein Experiment ein Protokoll mit Aufbau, Durchführung, Beobachtung und Auswertung.", True,
   "Richtig. So kann jeder das Experiment nachvollziehen und wiederholen.")
mc("Welche Beobachtung zeigt, dass sich Körper beim Erwärmen ausdehnen?",
   ["Eisenbahnschienen haben Lücken (Dehnungsfugen).", "Wasser ist nass.", "Ein Ball fällt nach unten.", "Glas ist durchsichtig."], 0,
   "Im Sommer dehnen sich die Schienen aus. Ohne Lücken würden sie sich verbiegen.")

# ------------------------------------------------------------------ Masse, Volumen, Dichte
topic("masse_dichte")
match("Ordne jeder Größe ihre Einheit zu.", [["Masse", "Kilogramm (kg)"], ["Volumen", "Kubikmeter (m³)"],
                                             ["Dichte", "Gramm pro Kubikzentimeter (g/cm³)"], ["Zeit", "Sekunde (s)"]],
      "Jede physikalische Größe hat ein Formelzeichen und eine Einheit, zum Beispiel m für Masse in kg.")
mc("Womit misst man die Masse?", ["mit einer Waage", "mit einem Messzylinder", "mit einem Thermometer", "mit einem Lineal"], 0,
   "Die Masse misst man mit einer Waage. Das Volumen von Flüssigkeiten misst man mit dem Messzylinder.")
mc("Wie bestimmt man das Volumen eines unregelmäßigen Steins?",
   ["Man taucht ihn in einen Messzylinder mit Wasser und liest ab, um wie viel der Wasserstand steigt.",
    "Man wiegt ihn.", "Man misst seine Temperatur.", "Das geht gar nicht."], 0,
   "Der Stein verdrängt so viel Wasser, wie er selbst Volumen hat (Verdrängungsmethode).")
cloze("Die Dichte berechnet man so: Dichte = ___ geteilt durch ___.", [["Masse"], ["Volumen"]],
      "ρ = m : V. Ein Körper mit großer Masse auf kleinem Raum hat eine große Dichte.")
calc("Ein Würfel aus Aluminium hat eine Masse von 54 g und ein Volumen von 20 cm³. Berechne seine Dichte in g/cm³.",
     "2,7 g/cm³", "ρ = m : V = 54 g : 20 cm³ = 2,7 g/cm³. Das ist die Dichte von Aluminium.", "Teile die Masse durch das Volumen.")
calc("Ein Stein hat eine Masse von 75 g und ein Volumen von 30 cm³. Wie groß ist seine Dichte in g/cm³?",
     "2,5 g/cm³", "ρ = 75 g : 30 cm³ = 2,5 g/cm³.")
calc("Wie viel Gramm wiegen 3 cm³ Eisen? Eisen hat die Dichte 7,9 g/cm³.", "23,7 g",
     "m = ρ · V = 7,9 g/cm³ · 3 cm³ = 23,7 g.", "Masse = Dichte mal Volumen.")
mc("Welche Dichte hat Wasser ungefähr?", ["1 g/cm³", "0,1 g/cm³", "10 g/cm³", "100 g/cm³"], 0,
   "1 cm³ Wasser hat eine Masse von etwa 1 g. 1 Liter Wasser wiegt also etwa 1 kg.")
tf("Ein Kilogramm Federn ist schwerer als ein Kilogramm Eisen.", False,
   "Falsch. Beide haben dieselbe Masse (1 kg). Federn brauchen aber viel mehr Platz, weil ihre Dichte viel kleiner ist.")
mc("Warum schwimmt Holz auf Wasser?", ["weil seine Dichte kleiner ist als die von Wasser", "weil es braun ist",
                                         "weil es leicht brennt", "weil es Wurzeln hat"], 0,
   "Körper mit kleinerer Dichte als Wasser schwimmen, Körper mit größerer Dichte gehen unter.")
mc("Wie viele Milliliter sind ein Liter?", ["10 ml", "100 ml", "1000 ml", "10 000 ml"], 2,
   "1 l = 1000 ml. Außerdem gilt 1 ml = 1 cm³ und 1 l = 1 dm³.")

# ------------------------------------------------------------------ Bewegung
topic("bewegung")
cloze("Die Durchschnittsgeschwindigkeit ist der zurückgelegte ___ geteilt durch die benötigte ___.", [["Weg", "Strecke"], ["Zeit"]],
      "v = s : t. Wer in kurzer Zeit einen langen Weg schafft, ist schnell.")
calc("Ein Radfahrer fährt 30 km in 2 Stunden. Wie groß ist seine Durchschnittsgeschwindigkeit in km/h?", "15 km/h",
     "v = s : t = 30 km : 2 h = 15 km/h.", "Teile den Weg durch die Zeit.")
calc("Ein Läufer schafft 100 m in 20 s. Berechne seine Geschwindigkeit in m/s.", "5 m/s", "v = 100 m : 20 s = 5 m/s.")
calc("Ein Zug fährt mit 120 km/h. Wie weit kommt er in 3 Stunden (in km)?", "360 km",
     "s = v · t = 120 km/h · 3 h = 360 km.", "Weg = Geschwindigkeit mal Zeit.")
calc("Wie lange braucht ein Auto mit 80 km/h für 240 km (in Stunden)?", "3 h", "t = s : v = 240 km : 80 km/h = 3 h.",
     "Zeit = Weg geteilt durch Geschwindigkeit.")
mc("Wie viele km/h sind 10 m/s?", ["10 km/h", "36 km/h", "100 km/h", "3,6 km/h"], 1,
   "1 m/s = 3,6 km/h, weil eine Stunde 3600 s hat und ein Kilometer 1000 m. 10 m/s = 36 km/h.")
match("Ordne Größe, Formelzeichen und Einheit zu.", [["Weg", "s in Meter (m)"], ["Zeit", "t in Sekunde (s)"],
                                                    ["Geschwindigkeit", "v in Meter pro Sekunde (m/s)"]],
      "s kommt von lateinisch spatium (Raum), t von tempus (Zeit), v von velocitas (Schnelligkeit).")
mc("Was bedeutet „Durchschnittsgeschwindigkeit“?",
   ["die Geschwindigkeit, wenn man gleichmäßig gefahren wäre", "die höchste Geschwindigkeit",
    "die Geschwindigkeit beim Start", "die erlaubte Geschwindigkeit"], 0,
   "Unterwegs fährt man mal schneller, mal langsamer. Der Durchschnitt tut so, als wäre man immer gleich schnell gewesen.")
tf("Wer doppelt so schnell fährt, braucht für denselben Weg nur halb so lange.", True,
   "Richtig. Bei gleichem Weg halbiert sich die Zeit, wenn sich die Geschwindigkeit verdoppelt.")
calc("Schall legt in Luft etwa 340 m pro Sekunde zurück. Wie weit ist ein Gewitter entfernt, wenn der Donner 3 s nach dem Blitz kommt (in m)?",
     "1020 m", "s = 340 m/s · 3 s = 1020 m, also etwa 1 km. Faustregel: Sekunden durch 3 ergibt Kilometer.")

# ------------------------------------------------------------------ Kraft
topic("kraft")
mc("Woran erkennt man, dass eine Kraft wirkt?",
   ["Ein Körper wird verformt oder ändert seine Bewegung.", "Ein Körper wird wärmer.", "Ein Körper wird farbig.",
    "Gar nicht."], 0, "Kräfte können verformen, beschleunigen, bremsen oder die Richtung ändern.")
mc("In welcher Einheit misst man Kräfte?", ["Newton (N)", "Kilogramm (kg)", "Watt (W)", "Joule (J)"], 0,
   "Die Einheit der Kraft ist das Newton, benannt nach Isaac Newton. Gemessen wird mit dem Federkraftmesser.")
mc("Welche Gewichtskraft wirkt auf der Erde ungefähr auf einen Körper mit 1 kg Masse?", ["1 N", "10 N", "100 N", "0,1 N"], 1,
   "Auf der Erde wirken auf 1 kg etwa 10 N (genauer 9,81 N).")
calc("Welche Gewichtskraft wirkt auf der Erde auf einen Rucksack mit 5 kg (rechne mit 10 N pro kg)?", "50 N",
     "F = m · g = 5 kg · 10 N/kg = 50 N.")
tf("Auf dem Mond hat ein Astronaut eine kleinere Masse als auf der Erde.", False,
   "Falsch. Die Masse bleibt gleich. Kleiner ist die Gewichtskraft: Auf dem Mond nur etwa ein Sechstel.")
match("Ordne jeder Reibungsart ein Beispiel zu.", [["Haftreibung", "Ein schwerer Schrank lässt sich kaum anschieben."],
                                                  ["Gleitreibung", "Ein Schlitten rutscht über den Schnee."],
                                                  ["Rollreibung", "Ein Fahrrad rollt über die Straße."]],
      "Haftreibung ist am größten, Rollreibung am kleinsten. Darum gibt es Räder.")
multi("Wo ist Reibung erwünscht?", ["Bremsen am Fahrrad", "Schuhsohlen auf glattem Boden", "Streusand auf Eis",
                                     "Achse eines Rades", "Schlittschuhkufen auf Eis"], [0, 1, 2],
      "Bei Bremsen, Sohlen und Streusand brauchen wir Reibung. An Achsen und Kufen soll sie möglichst klein sein.")
mc("Eine Feder wird mit 2 N um 4 cm gedehnt. Wie weit dehnt sie sich bei 4 N?", ["2 cm", "4 cm", "8 cm", "16 cm"], 2,
   "Bei einer Feder sind Kraft und Verlängerung proportional: doppelte Kraft, doppelte Verlängerung (hookesches Gesetz).")
tf("Masse und Gewichtskraft sind dasselbe.", False,
   "Falsch. Die Masse (kg) gibt an, wie schwer und träge ein Körper ist, überall gleich. Die Gewichtskraft (N) hängt vom Ort ab.")
mc("Wie stellt man eine Kraft in einer Zeichnung dar?", ["als Pfeil", "als Kreis", "als Wellenlinie", "als Punkt"], 0,
   "Der Pfeil zeigt Angriffspunkt, Richtung und mit seiner Länge den Betrag der Kraft.")

# ------------------------------------------------------------------ Druck
topic("druck")
cloze("Druck ist ___ geteilt durch ___.", [["Kraft"], ["Fläche"]],
      "p = F : A. Dieselbe Kraft auf einer kleinen Fläche ergibt einen großen Druck.")
mc("Warum sinkt man mit Schneeschuhen weniger tief ein?",
   ["Die Kraft verteilt sich auf eine größere Fläche, der Druck wird kleiner.", "Schneeschuhe sind leichter.",
    "Der Schnee wird härter.", "Man wird kleiner."], 0, "Größere Auflagefläche, kleinerer Auflagedruck.")
mc("Warum ist ein Messer scharf, wenn die Schneide dünn ist?",
   ["Die Kraft wirkt auf eine winzige Fläche, dadurch ist der Druck sehr groß.", "weil Metall kalt ist",
    "weil es spitz aussieht", "weil das Messer schwer ist"], 0, "Kleine Fläche, großer Druck: So schneidet das Messer.")
calc("Eine Kiste drückt mit 600 N auf eine Fläche von 2 m². Berechne den Auflagedruck in N/m².", "300 N/m²",
     "p = F : A = 600 N : 2 m² = 300 N/m². 1 N/m² heißt auch 1 Pascal (Pa).")
mc("Wie ändert sich der Druck im Wasser, wenn man tiefer taucht?", ["Er wird größer.", "Er wird kleiner.", "Er bleibt gleich.", "Er wird null."], 0,
   "Je tiefer, desto mehr Wasser liegt darüber und drückt mit seiner Gewichtskraft. Pro 10 m Wassertiefe kommt etwa 1 bar dazu.")
mc("Was ist die Ursache des Luftdrucks?", ["die Gewichtskraft der Luft über uns", "der Wind", "die Sonne", "der Mond"], 0,
   "Über uns liegt eine kilometerdicke Luftschicht. Ihre Gewichtskraft erzeugt den Luftdruck.")
mc("Wann schwimmt ein Körper?", ["wenn die Auftriebskraft größer ist als die Gewichtskraft",
                                  "wenn er schwerer als Wasser ist", "wenn er nass ist", "immer"], 0,
   "Ist der Auftrieb größer, steigt der Körper und schwimmt. Sind beide gleich, schwebt er. Ist die Gewichtskraft größer, sinkt er.")
match("Ordne zu.", [["Auftrieb größer als Gewichtskraft", "Steigen"], ["Auftrieb gleich Gewichtskraft", "Schweben"],
                    ["Auftrieb kleiner als Gewichtskraft", "Sinken"]],
      "Ein U-Boot nutzt das: Es füllt Tanks mit Wasser oder Luft und steigt, schwebt oder sinkt.")
mc("Wie groß ist die Auftriebskraft nach dem archimedischen Prinzip?",
   ["so groß wie die Gewichtskraft der verdrängten Flüssigkeit", "immer 10 N", "so groß wie das Volumen",
    "null"], 0, "Ein Körper verliert scheinbar so viel Gewicht, wie die von ihm verdrängte Flüssigkeit wiegt.")
tf("Ein Schiff aus Stahl kann schwimmen, weil es durch seine Form viel Wasser verdrängt.", True,
   "Richtig. Der hohle Rumpf verdrängt so viel Wasser, dass der Auftrieb die Gewichtskraft trägt.")
mc("Warum lassen sich Gase leicht zusammendrücken, Flüssigkeiten aber kaum?",
   ["In Gasen sind die Teilchen weit voneinander entfernt.", "Gase sind wärmer.", "Flüssigkeiten sind nass.", "Gase sind leichter."], 0,
   "Im Teilchenmodell haben Gasteilchen viel Platz zwischen sich. In Flüssigkeiten liegen die Teilchen dicht beieinander.")

# ------------------------------------------------------------------ Licht
topic("licht")
multi("Welche dieser Körper sind Lichtquellen (selbstleuchtend)?", ["Sonne", "Kerzenflamme", "Glühlampe (eingeschaltet)", "Mond", "Spiegel"],
      [0, 1, 2], "Der Mond und ein Spiegel leuchten nicht selbst. Sie werden beleuchtet und werfen Licht zurück.")
tf("Licht breitet sich von einer Lichtquelle geradlinig und nach allen Seiten aus.", True,
   "Richtig. Deshalb zeichnen wir Licht als gerade Lichtstrahlen. Das ist ein Modell, eine Vereinfachung.")
image("Zwei Lampen beleuchten einen Gegenstand. Tippe auf den Kernschatten.", "phy_schatten", "kernschatten",
      "In den Kernschatten fällt Licht von keiner der beiden Lampen. Er ist am dunkelsten.")
image("Tippe auf eine Stelle im Halbschatten.", "phy_schatten", "halbschatten",
      "In den Halbschatten fällt Licht von nur einer der beiden Lampen.")
mc("Der Lichtstrahl trifft mit 35° zum Lot auf den Spiegel. Wie groß ist der Reflexionswinkel?", ["35°", "55°", "70°", "90°"], 0,
   "Reflexionsgesetz: Einfallswinkel gleich Reflexionswinkel. Beide misst man zum Lot.", img="phy_reflexion")
mc("Was passiert, wenn Licht schräg von Luft in Wasser übergeht?",
   ["Es wird an der Grenzfläche gebrochen und ändert seine Richtung.", "Es bleibt stehen.", "Es wird zu Wärme.",
    "Es wird immer vollständig reflektiert."], 0,
   "Das nennt man Brechung. Darum sieht ein Stab im Wasser geknickt aus.")
mc("Was ist Totalreflexion?",
   ["Licht wird beim Übergang in einen „dünneren“ Stoff ab einem bestimmten Winkel vollständig reflektiert.",
    "Licht wird verschluckt.", "Licht wird bunt.", "Licht wird schneller."], 0,
   "Totalreflexion gibt es beim Übergang von Glas oder Wasser in Luft bei flachem Einfall. Lichtleiter (Glasfaserkabel) nutzen sie.")
mc("Warum entsteht ein Regenbogen?", ["Sonnenlicht wird in Regentropfen gebrochen und in Farben zerlegt.",
                                      "Wolken sind bunt.", "Der Himmel spiegelt Blumen.", "Die Sonne ist bunt."], 0,
   "Weißes Licht besteht aus vielen Farben. Sie werden unterschiedlich stark gebrochen (Dispersion).")
mc("Welche Stadt in Thüringen ist durch Carl Zeiss, Ernst Abbe und Otto Schott für Optik und Glas bekannt?",
   ["Jena", "Erfurt", "Eisenach", "Suhl"], 0,
   "In Jena entstanden im 19. Jahrhundert Weltfirmen für Mikroskope, Linsen und Spezialglas. Bis heute ist Jena ein Optik-Standort.")
tf("Der Mond ist eine Lichtquelle.", False, "Falsch. Der Mond wird von der Sonne beleuchtet und wirft ihr Licht zurück.")
mc("Wie schnell ist Licht ungefähr?", ["300 000 km pro Sekunde", "300 km pro Stunde", "340 m pro Sekunde", "1000 km pro Sekunde"], 0,
   "Licht ist das Schnellste, was es gibt. Vom Mond zur Erde braucht es nur gut eine Sekunde.")

# ------------------------------------------------------------------ Linsen
topic("linsen")
image("Tippe auf die Sammellinse.", "phy_linsen", "sammellinse",
      "Eine Sammellinse ist in der Mitte dicker als am Rand (konvex). Sie bündelt parallele Strahlen in einem Punkt.")
image("Tippe auf die Zerstreuungslinse.", "phy_linsen", "zerstreuungslinse",
      "Eine Zerstreuungslinse ist in der Mitte dünner (konkav). Die Strahlen laufen hinter ihr auseinander.")
image("Parallele Lichtstrahlen fallen auf eine Sammellinse. Tippe auf den Brennpunkt.", "phy_brennpunkt", "p2",
      "Im Brennpunkt treffen sich alle Strahlen, die parallel zur optischen Achse einfallen.")
mc("Was ist die Brennweite einer Linse?", ["der Abstand von der Linsenmitte zum Brennpunkt", "die Dicke der Linse",
                                            "die Farbe der Linse", "der Durchmesser der Linse"], 0,
   "Je stärker eine Sammellinse gewölbt ist, desto kleiner ist ihre Brennweite.")
mc("Wie lassen sich Sammellinse und Zerstreuungslinse ertasten?",
   ["Sammellinse in der Mitte dicker, Zerstreuungslinse in der Mitte dünner", "Sammellinse ist eckig",
    "Zerstreuungslinse ist schwerer", "gar nicht"], 0, "Sammellinsen sind konvex, Zerstreuungslinsen konkav.")
mc("Welches Bild entsteht im Auge auf der Netzhaut?", ["verkleinert und auf dem Kopf stehend", "vergrößert und aufrecht",
                                                        "gleich groß und aufrecht", "gar keins"], 0,
   "Die Augenlinse erzeugt ein umgekehrtes, verkleinertes Bild. Das Gehirn dreht es für uns richtig herum.")
match("Vergleiche Auge und Kamera. Ordne zu.", [["Augenlinse", "Objektiv"], ["Netzhaut", "Bildsensor"],
                                                ["Pupille (Iris)", "Blende"]],
      "Auge und Kamera arbeiten ähnlich: Eine Sammellinse erzeugt ein Bild auf einer lichtempfindlichen Fläche.")
mc("Wie stellt das Auge auf nahe Gegenstände scharf?", ["Die Augenlinse wird stärker gewölbt.", "Das Auge wird größer.",
                                                         "Die Pupille wird farbig.", "Man schließt ein Auge."], 0,
   "Ein Muskel verändert die Wölbung der Linse. Beim Fotoapparat verschiebt man dagegen das Objektiv.")
mc("Womit korrigiert man Kurzsichtigkeit?", ["mit einer Zerstreuungslinse", "mit einer Sammellinse", "mit einem Spiegel", "mit einem Prisma"], 0,
   "Bei Kurzsichtigkeit entsteht das Bild vor der Netzhaut. Eine Zerstreuungslinse verschiebt es nach hinten.")
tf("Eine Lupe ist eine Sammellinse.", True, "Richtig. Hält man einen Gegenstand innerhalb der Brennweite, sieht man ihn vergrößert.")

# ------------------------------------------------------------------ Erde und Mond
topic("erde_mond")
mc("Warum gibt es Tag und Nacht?", ["weil sich die Erde um sich selbst dreht", "weil sich die Sonne um die Erde dreht",
                                     "weil der Mond die Sonne verdeckt", "weil die Sonne nachts ausgeht"], 0,
   "Die Erde dreht sich in etwa 24 Stunden einmal um ihre Achse (Rotation). Die Seite zur Sonne hat Tag.")
mc("Warum gibt es Jahreszeiten?", ["weil die Erdachse schräg steht", "weil die Erde im Sommer näher an der Sonne ist",
                                    "weil der Mond warm ist", "weil sich die Sonne dreht"], 0,
   "Die Erdachse ist um etwa 23,5° geneigt. Im Sommer ist unsere Halbkugel der Sonne zugeneigt: Die Sonne steht höher und scheint länger.")
tf("Im Juli ist die Erde der Sonne am nächsten.", False,
   "Falsch. Am nächsten ist sie Anfang Januar. Die Jahreszeiten entstehen durch die schräge Erdachse, nicht durch den Abstand.")
image("Tippe auf den zunehmenden Halbmond.", "phy_mondphasen", "zunehmend",
      "Bei uns ist der zunehmende Mond rechts hell. Merkhilfe: Der abnehmende Mond ist links hell und sieht aus wie die Rundung eines kleinen „a“.")
image("Tippe auf den Neumond.", "phy_mondphasen", "neu",
      "Bei Neumond steht der Mond zwischen Erde und Sonne. Wir sehen seine unbeleuchtete Seite.")
image("Das Sonnenlicht kommt von links. Tippe auf die Position des Mondes bei Vollmond.", "phy_mondbahn", "pos3",
      "Bei Vollmond steht der Mond auf der sonnenabgewandten Seite der Erde. Wir sehen seine ganze beleuchtete Hälfte.")
image("Das Sonnenlicht kommt von links. Tippe auf die Position des Mondes bei Neumond.", "phy_mondbahn", "pos1",
      "Bei Neumond steht der Mond zwischen Sonne und Erde. Uns zugewandt ist seine dunkle Seite.")
image("Tippe auf das Bild, das eine Sonnenfinsternis zeigt.", "phy_finsternis", "sonnenfinsternis",
      "Bei einer Sonnenfinsternis steht der Mond zwischen Sonne und Erde. Sein Schatten fällt auf die Erde.")
image("Tippe auf das Bild, das eine Mondfinsternis zeigt.", "phy_finsternis", "mondfinsternis",
      "Bei einer Mondfinsternis steht die Erde zwischen Sonne und Mond. Der Mond wandert durch den Erdschatten und leuchtet oft rötlich.")
mc("Wie lange dauert es ungefähr von Vollmond zu Vollmond?", ["etwa 1 Woche", "etwa 29,5 Tage", "etwa 1 Jahr", "etwa 24 Stunden"], 1,
   "Der Mondphasenzyklus dauert etwa 29,5 Tage. Davon kommt unser Wort „Monat“.")
multi("Wie unterscheiden sich die Bedingungen auf dem Mond von denen auf der Erde?",
      ["keine Atmosphäre zum Atmen", "nur etwa ein Sechstel der Gewichtskraft", "sehr große Temperaturunterschiede",
       "viel flüssiges Wasser an der Oberfläche"], [0, 1, 2],
      "Ohne Lufthülle gibt es keinen Schutz vor Strahlung und Meteoriten, tagsüber über 100 °C, nachts unter −150 °C.")
mc("Wer betrat 1969 als erster Mensch den Mond?", ["Neil Armstrong", "Juri Gagarin", "Sigmund Jähn", "Alexander Gerst"], 0,
   "Neil Armstrong landete mit Apollo 11. Juri Gagarin war 1961 der erste Mensch im All, Sigmund Jähn 1978 der erste Deutsche.")
mc("Woher stammen die Krater auf dem Mond hauptsächlich?", ["von Einschlägen von Gesteinsbrocken", "von Vulkanen auf der Erde",
                                                            "von Raketen", "von Erdbeben"], 0,
   "Ohne Atmosphäre verglühen Meteoriten nicht. Sie schlagen auf und hinterlassen Krater, die nicht verwittern.")
tf("Wir sehen vom Mond immer dieselbe Seite.", True,
   "Richtig. Der Mond dreht sich in genau der Zeit einmal um sich selbst, in der er die Erde umkreist.")

# ------------------------------------------------------------------ Energie
topic("energie")
match("Ordne jedem Beispiel die Energieform zu.", [["gespannter Bogen", "Spannenergie"], ["fahrendes Fahrrad", "Bewegungsenergie"],
                                                  ["Wasser im Stausee", "Lageenergie"], ["Batterie", "chemische Energie"]],
      "Energie steckt in Bewegung, Lage, Spannung, chemischen Stoffen, Wärme, Licht und Elektrizität.")
mc("In welcher Einheit misst man Energie?", ["Joule (J)", "Newton (N)", "Volt (V)", "Meter (m)"], 0,
   "Energie und Arbeit misst man in Joule. Beim Strom rechnet man oft in Kilowattstunden (kWh).")
mc("Was sagt der Energieerhaltungssatz?", ["Energie geht nie verloren, sie wird nur umgewandelt.",
                                            "Energie verschwindet mit der Zeit.", "Energie entsteht aus nichts.",
                                            "Nur Strom ist Energie."], 0,
   "Die Gesamtenergie bleibt gleich. „Verbrauchte“ Energie ist in eine weniger nutzbare Form übergegangen, meist Wärme.")
mc("Welche Energieumwandlung findet in einer Glühlampe statt?", ["elektrische Energie → Licht und Wärme",
                                                                  "Licht → elektrische Energie", "Wärme → Bewegungsenergie",
                                                                  "chemische Energie → Lageenergie"], 0,
   "Eine Glühlampe macht aus elektrischer Energie nur wenig Licht und viel Wärme. LEDs sind viel effizienter.")
calc("Ein Motor bekommt 200 J elektrische Energie und gibt 150 J Bewegungsenergie ab. Wie groß ist sein Wirkungsgrad in Prozent?",
     "75 %", "η = nutzbare Energie : zugeführte Energie = 150 J : 200 J = 0,75 = 75 %.", "Teile die nutzbare durch die zugeführte Energie.")
tf("Ein Wirkungsgrad von 120 % ist möglich.", False,
   "Falsch. Keine Maschine gibt mehr Energie ab, als sie bekommt. Der Wirkungsgrad ist immer kleiner als 100 %.")
mc("Was bedeutet Energieentwertung?", ["Energie wird in eine weniger nutzbare Form umgewandelt, meist Wärme an die Umgebung.",
                                        "Energie wird teurer.", "Energie verschwindet.", "Energie wird gespeichert."], 0,
   "Die Wärme, die bei Reibung entsteht, verteilt sich in der Umgebung und lässt sich kaum noch nutzen.")
calc("Ein Kran hebt eine Last mit der Gewichtskraft 500 N um 4 m an. Welche Hubarbeit verrichtet er (in J)?", "2000 J",
     "W = F · s = 500 N · 4 m = 2000 J (= 2000 Nm).", "Arbeit = Kraft mal Weg.")
mc("Was gibt die Leistung an?", ["wie viel Arbeit in einer bestimmten Zeit verrichtet wird", "wie schwer etwas ist",
                                 "wie schnell etwas fährt", "wie warm etwas ist"], 0,
   "Leistung = Arbeit : Zeit. Die Einheit ist Watt (W): 1 W = 1 J pro Sekunde.")
multi("Welche Energiequellen sind erneuerbar?", ["Sonne", "Wind", "Wasserkraft", "Erdöl", "Kohle"], [0, 1, 2],
      "Sonne, Wind und Wasser stehen immer wieder zur Verfügung. Erdöl und Kohle gehen zur Neige und setzen CO₂ frei.")
mc("Welches Pumpspeicherwerk in Thüringen speichert Energie, indem es Wasser nach oben pumpt?",
   ["Goldisthal", "Wartburg", "Kyffhäuser", "Inselsberg"], 0,
   "Das Pumpspeicherwerk Goldisthal im Thüringer Schiefergebirge gehört zu den größten in Europa. Bei Strombedarf fließt das Wasser zurück und treibt Turbinen an.")

# ------------------------------------------------------------------ Sonnensystem
topic("sonnensystem")
mc("Was besagt das geozentrische Weltbild (Ptolemäus)?", ["Die Erde steht im Mittelpunkt, alles kreist um sie.",
                                                          "Die Sonne steht im Mittelpunkt.", "Die Erde ist eine Scheibe auf Elefanten.",
                                                          "Es gibt keine Planeten."], 0,
   "Über 1000 Jahre glaubten die Menschen, die Erde sei der Mittelpunkt der Welt.")
mc("Wer begründete das heliozentrische Weltbild mit der Sonne im Mittelpunkt?", ["Nikolaus Kopernikus", "Ptolemäus",
                                                                                  "Albert Einstein", "Isaac Newton"], 0,
   "Kopernikus veröffentlichte es 1543. Galilei und Kepler lieferten später wichtige Belege.")
order("Ordne die Planeten nach ihrem Abstand von der Sonne, den nächsten zuerst.",
      ["Merkur", "Venus", "Erde", "Mars", "Jupiter", "Saturn", "Uranus", "Neptun"],
      "Merkspruch: „Mein Vater erklärt mir jeden Sonntag unseren Nachthimmel.“")
image("Tippe auf den größten Planeten des Sonnensystems.", "phy_sonnensystem", "jupiter",
      "Jupiter ist der größte Planet. In ihn würden über 1000 Erden passen.")
image("Tippe auf den Planeten mit dem auffälligsten Ringsystem.", "phy_sonnensystem", "saturn",
      "Saturns Ringe bestehen aus Eis- und Gesteinsbrocken. Auch Jupiter, Uranus und Neptun haben Ringe, aber sehr schwache.")
image("Tippe auf den Planeten, der der Sonne am nächsten ist.", "phy_sonnensystem", "merkur",
      "Merkur ist der sonnennächste und kleinste Planet.")
image("Tippe auf den roten Planeten, unseren äußeren Nachbarn.", "phy_sonnensystem", "mars",
      "Mars ist rot, weil sein Boden viel Eisenoxid (Rost) enthält.")
match("Ordne jedem Begriff die richtige Beschreibung zu.",
      [["Planet", "großer Himmelskörper, der die Sonne umkreist und seine Bahn freigeräumt hat"],
       ["Zwergplanet", "kreist um die Sonne, hat seine Bahn aber nicht freigeräumt, z. B. Pluto"],
       ["Mond", "Himmelskörper, der einen Planeten umkreist"],
       ["Komet", "Brocken aus Eis und Staub, der in Sonnennähe einen Schweif bildet"]],
      "Seit 2006 zählt Pluto als Zwergplanet. Unser Sonnensystem hat acht Planeten.")
mc("Welche Planeten sind Gesteinsplaneten (erdähnlich)?", ["Merkur, Venus, Erde, Mars", "Jupiter, Saturn, Uranus, Neptun",
                                                           "nur die Erde", "alle acht"], 0,
   "Die vier inneren Planeten haben eine feste Oberfläche. Die vier äußeren sind Gasplaneten (Riesenplaneten).")
mc("Was ist eine Sternschnuppe?", ["ein kleiner Brocken, der in der Atmosphäre verglüht", "ein Stern, der herunterfällt",
                                    "ein Flugzeug", "ein Satellit"], 0,
   "Ein Meteoroid tritt in die Atmosphäre ein und verglüht. Erreicht ein Rest den Boden, heißt er Meteorit.")
tf("Die Sonne ist ein Stern.", True, "Richtig. Die Sonne ist ein ganz normaler Stern, nur viel näher als alle anderen.")
mc("Wie lange braucht das Sonnenlicht ungefähr bis zur Erde?", ["8 Minuten", "8 Sekunden", "8 Stunden", "8 Tage"], 0,
   "Die Sonne ist etwa 150 Millionen km entfernt. Licht braucht dafür gut 8 Minuten.")

# ------------------------------------------------------------------ Stromkreis
topic("stromkreis")
image("Tippe auf das Schaltzeichen für eine Lampe.", "phy_schaltzeichen", "lampe",
      "Eine Lampe zeichnet man als Kreis mit einem Kreuz.")
image("Tippe auf das Schaltzeichen für eine Batterie (Spannungsquelle).", "phy_schaltzeichen", "batterie",
      "Die Batterie hat einen langen dünnen Strich (Pluspol) und einen kurzen dicken Strich (Minuspol).")
image("Tippe auf das Schaltzeichen für einen geöffneten Schalter.", "phy_schaltzeichen", "schalter",
      "Beim geöffneten Schalter ist die Verbindung unterbrochen, es fließt kein Strom.")
image("Tippe auf das Schaltzeichen eines Messgeräts für die Stromstärke.", "phy_schaltzeichen", "amperemeter",
      "Die Stromstärke misst man mit dem Strommesser (Amperemeter), Zeichen: Kreis mit A.")
mc("Wodurch wird ein Körper negativ geladen?", ["durch einen Überschuss an Elektronen", "durch einen Mangel an Elektronen",
                                                 "durch Wärme", "durch Licht"], 0,
   "Elektronen sind negativ. Wer Elektronen dazubekommt, ist negativ geladen, wer welche abgibt, positiv.")
tf("Gleichnamige Ladungen (+ und +) ziehen sich an.", False,
   "Falsch. Gleichnamige Ladungen stoßen sich ab, ungleichnamige ziehen sich an.")
mc("Was ist elektrischer Strom in einem Metalldraht?", ["die gerichtete Bewegung von Elektronen", "fließendes Wasser",
                                                         "Licht im Draht", "Wärme im Draht"], 0,
   "In Metallen gibt es frei bewegliche Elektronen. Liegt eine Spannung an, wandern sie gemeinsam in eine Richtung.")
multi("Welche Stoffe leiten den elektrischen Strom gut?", ["Kupfer", "Eisen", "Graphit (Bleistiftmine)", "Kunststoff", "Glas", "trockenes Holz"],
      [0, 1, 2], "Metalle und Graphit sind Leiter. Kunststoff, Glas und trockenes Holz sind Isolatoren.")
mc("Warum leuchtet eine Lampe nur, wenn der Stromkreis geschlossen ist?",
   ["Strom kann nur in einem geschlossenen Kreis fließen.", "weil die Lampe sonst kalt ist", "weil der Schalter Licht macht",
    "Das stimmt nicht."], 0, "Die Elektronen brauchen einen geschlossenen Weg von einem Pol der Quelle zum anderen.")
multi("Welche Wirkungen hat der elektrische Strom?", ["Wärmewirkung", "Lichtwirkung", "magnetische Wirkung", "chemische Wirkung",
                                                       "Schwerkraftwirkung"], [0, 1, 2, 3],
      "Wasserkocher (Wärme), Lampe (Licht), Elektromagnet (Magnetismus) und Akku laden (chemisch).")
multi("Was ist im Umgang mit Strom gefährlich?", ["mit nassen Händen an Steckdosen fassen", "auf Strommasten klettern",
                                                   "Drachen unter Hochspannungsleitungen steigen lassen", "eine 1,5-V-Batterie anfassen"],
      [0, 1, 2], "Die Netzspannung von 230 V ist lebensgefährlich, Hochspannung erst recht. Eine 1,5-V-Batterie ist ungefährlich.")

# ------------------------------------------------------------------ Strom und Spannung
topic("strom_spannung")
match("Ordne jeder Größe ihre Einheit zu.", [["Stromstärke I", "Ampere (A)"], ["Spannung U", "Volt (V)"], ["Widerstand R", "Ohm (Ω)"]],
      "Die Einheiten sind nach den Forschern Ampère, Volta und Ohm benannt.")
image("Tippe auf die Parallelschaltung.", "phy_schaltungen", "parallel",
      "In der Parallelschaltung hat jede Lampe ihren eigenen Zweig. Geht eine kaputt, leuchtet die andere weiter.")
mc("In einer Reihenschaltung geht eine Lampe kaputt. Was passiert mit der anderen?", ["Sie geht auch aus.", "Sie leuchtet heller.",
                                                                                       "Nichts.", "Sie explodiert."], 0,
   "In der Reihenschaltung gibt es nur einen Weg für den Strom. Ist er unterbrochen, fließt nirgends Strom.", img="phy_schaltungen")
mc("Wie werden die Lampen und Geräte im Haushalt geschaltet?", ["parallel", "in Reihe", "gar nicht", "abwechselnd"], 0,
   "Jedes Gerät bekommt die volle Spannung von 230 V und lässt sich unabhängig ein- und ausschalten.")
cloze("Das ohmsche Gesetz: Widerstand = ___ geteilt durch ___.", [["Spannung"], ["Stromstärke", "Strom"]],
      "R = U : I. Daraus folgt auch U = R · I und I = U : R.")
calc("An einem Widerstand liegen 12 V, es fließen 0,5 A. Berechne den Widerstand in Ohm.", "24 Ω",
     "R = U : I = 12 V : 0,5 A = 24 Ω.", "R = U geteilt durch I.")
calc("Ein Widerstand von 100 Ω liegt an 230 V. Wie groß ist die Stromstärke in Ampere?", "2,3 A", "I = U : R = 230 V : 100 Ω = 2,3 A.")
calc("Durch einen 20-Ω-Widerstand fließen 0,3 A. Welche Spannung liegt an (in Volt)?", "6 V", "U = R · I = 20 Ω · 0,3 A = 6 V.")
mc("Wie wird ein Spannungsmesser angeschlossen?", ["parallel zum Bauteil", "in Reihe zum Bauteil", "gar nicht", "an die Steckdose"], 0,
   "Der Spannungsmesser misst den Unterschied zwischen zwei Punkten, darum parallel. Der Strommesser kommt in Reihe in den Stromkreis.")
mc("Wie ändert sich der Widerstand eines Drahtes, wenn er länger wird?", ["Er wird größer.", "Er wird kleiner.", "Er bleibt gleich.", "Er wird null."], 0,
   "Längerer Draht, größerer Widerstand. Dickerer Draht (größerer Querschnitt), kleinerer Widerstand. Auch das Material spielt eine Rolle.")
tf("In einer Reihenschaltung ist die Stromstärke überall gleich groß.", True,
   "Richtig. Es gibt nur einen Weg, also fließt überall derselbe Strom. Die Spannung teilt sich auf die Bauteile auf.")

# ------------------------------------------------------------------ Wärme
topic("waerme")
image("Tippe auf die Teilchen eines Gases.", "phy_teilchen", "gasfoermig",
      "In Gasen sind die Teilchen weit voneinander entfernt und bewegen sich schnell und frei durch den Raum.")
image("Tippe auf die Teilchen eines festen Körpers.", "phy_teilchen", "fest",
      "In festen Körpern sitzen die Teilchen dicht und geordnet auf festen Plätzen und schwingen nur hin und her.")
image("Tippe auf den Abschnitt, in dem das Eis schmilzt.", "phy_erwaermung", "schmelzen",
      "Während das Eis schmilzt, bleibt die Temperatur bei 0 °C, obwohl Wärme zugeführt wird. Die Wärme löst die Teilchen aus ihrer festen Ordnung.")
image("Tippe auf den Abschnitt, in dem das Wasser siedet.", "phy_erwaermung", "sieden",
      "Beim Sieden bleibt die Temperatur bei 100 °C. Die zugeführte Wärme wird gebraucht, um Wasser in Dampf zu verwandeln.")
mc("Was ist der absolute Nullpunkt?", ["−273 °C, die tiefste mögliche Temperatur", "0 °C", "−100 °C", "die Temperatur im Weltall bei Tag"], 0,
   "Am absoluten Nullpunkt (0 K = −273,15 °C) würden sich die Teilchen gar nicht mehr bewegen. Kälter geht es nicht.")
match("Ordne jeder Art der Wärmeübertragung ein Beispiel zu.",
      [["Wärmeleitung", "Ein Metalllöffel im heißen Tee wird am Griff warm."],
       ["Wärmeströmung (Konvektion)", "Warme Luft steigt über dem Heizkörper auf."],
       ["Wärmestrahlung", "Die Sonne wärmt uns durch das leere Weltall."]],
      "Leitung braucht einen Stoff, Strömung ein bewegliches Gas oder eine Flüssigkeit, Strahlung braucht gar keinen Stoff.")
mc("Welche Besonderheit (Anomalie) hat Wasser?", ["Es hat bei 4 °C die größte Dichte und dehnt sich beim Gefrieren aus.",
                                                   "Es siedet bei 50 °C.", "Es ist bei 0 °C gasförmig.", "Es leitet keine Wärme."], 0,
   "Darum schwimmt Eis oben, und Seen frieren von oben zu. Am Grund bleibt 4 °C warmes Wasser, Fische überleben.")
mc("Warum kühlt Schwitzen den Körper?", ["Beim Verdunsten nimmt der Schweiß Wärme von der Haut auf.", "weil Schweiß kalt ist",
                                          "weil Schweiß blau ist", "Schwitzen kühlt nicht."], 0,
   "Zum Verdunsten braucht Wasser Energie. Die holt es sich als Wärme von der Haut.")
match("Ordne die Übergänge zu.", [["fest → flüssig", "Schmelzen"], ["flüssig → gasförmig", "Verdampfen"],
                                 ["gasförmig → flüssig", "Kondensieren"], ["flüssig → fest", "Erstarren"]],
      "Beim Schmelzen und Verdampfen muss Wärme zugeführt werden, beim Kondensieren und Erstarren wird sie wieder frei.")
mc("Was gibt die spezifische Wärmekapazität eines Stoffes an?",
   ["wie viel Wärme man braucht, um 1 kg des Stoffes um 1 K zu erwärmen", "wie schwer der Stoff ist",
    "wie heiß der Stoff höchstens werden kann", "welche Farbe der Stoff hat"], 0,
   "Wasser hat eine sehr große Wärmekapazität. Darum speichern Meere viel Wärme und gleichen das Klima aus.")
mc("Wie funktioniert eine Wärmepumpe?", ["Sie holt Wärme aus der Umgebung und bringt sie mit elektrischer Energie auf eine höhere Temperatur.",
                                         "Sie verbrennt Kohle.", "Sie erzeugt Wärme aus dem Nichts.", "Sie kühlt nur."], 0,
   "Ein Kühlschrank arbeitet genauso, nur pumpt er Wärme aus dem Innenraum nach außen.")
tf("Mehr Treibhausgase in der Luft halten mehr Wärmestrahlung der Erde zurück, dadurch wird es wärmer.", True,
   "Richtig. Das ist der verstärkte Treibhauseffekt, die Hauptursache des heutigen Klimawandels.")

# ------------------------------------------------------------------ Magnetismus
topic("magnetismus")
image("Tippe auf den Punkt, an dem das Magnetfeld am stärksten ist.", "phy_stabmagnet", "nah",
      "An den Polen liegen die Feldlinien am dichtesten. Dort ist die Kraftwirkung am größten.")
tf("Zwei Nordpole ziehen sich an.", False, "Falsch. Gleichnamige Pole stoßen sich ab, ungleichnamige (Nord und Süd) ziehen sich an.")
multi("Welche Stoffe werden von einem Magneten angezogen?", ["Eisen", "Nickel", "Kobalt", "Kupfer", "Aluminium", "Holz"], [0, 1, 2],
      "Eisen, Nickel und Kobalt sind ferromagnetisch. Kupfer, Aluminium und Holz werden nicht angezogen.")
mc("Was erklärt das Modell der Elementarmagnete?", ["Ein Magnet besteht aus vielen winzigen, gleich ausgerichteten Magneten.",
                                                    "Magnete sind aus Strom gemacht.", "Magnete sind immer rund.", "Magnete wirken nur im Wasser."], 0,
   "Zerbricht man einen Magneten, hat jedes Stück wieder einen Nord- und einen Südpol.")
mc("Wo zeigt der Nordpol einer Kompassnadel hin?", ["nach Norden, weil dort ein magnetischer Südpol der Erde liegt",
                                                     "nach Süden", "zur Sonne", "nach Osten"], 0,
   "Der magnetische Pol der Erde in der Arktis ist physikalisch ein Südpol. Er zieht den Nordpol der Nadel an.")
multi("Wie wird das Magnetfeld einer Spule stärker?", ["größere Stromstärke", "mehr Windungen", "Eisenkern in die Spule",
                                                       "dünnere Isolierung", "Spule anmalen"], [0, 1, 2],
      "Mehr Strom, mehr Windungen und ein Eisenkern verstärken das Feld. So entsteht ein starker Elektromagnet.")
mc("Was ist der Vorteil eines Elektromagneten gegenüber einem Dauermagneten?", ["Man kann ihn ein- und ausschalten.",
                                                                                  "Er ist immer schwächer.", "Er braucht keinen Strom.",
                                                                                  "Er zieht auch Holz an."], 0,
   "Ein Schrottkran hebt mit einem Elektromagneten Eisenteile an und lässt sie durch Abschalten wieder fallen.")
mc("Welche Energieumwandlung findet in einem Elektromotor statt?", ["elektrische Energie → Bewegungsenergie",
                                                                     "Bewegungsenergie → elektrische Energie",
                                                                     "Licht → Wärme", "chemische Energie → Licht"], 0,
   "Im Motor erzeugt der Strom in einer Spule ein Magnetfeld. Die Kräfte zwischen Spule und Dauermagnet drehen den Anker.")
mc("Wozu dient der Stromwender (Kommutator) im Gleichstrommotor?", ["Er polt den Strom in der Spule bei jeder halben Drehung um.",
                                                                     "Er kühlt den Motor.", "Er misst die Spannung.", "Er macht Licht."], 0,
   "Ohne Umpolen würde der Anker stehen bleiben, sobald sich die Pole gegenüberstehen.")
mc("Wie sehen die Feldlinien im Inneren einer langen stromdurchflossenen Spule aus?", ["parallel und gleichmäßig verteilt",
                                                                                         "kreisförmig um einen Punkt", "gar keine", "zickzack"], 0,
   "Innen ist das Feld fast überall gleich stark (homogen). Außen ähnelt es dem Feld eines Stabmagneten.")
multi("Wo werden Elektromagnete genutzt?", ["Lautsprecher", "Elektromotor", "Relais", "Kerze"], [0, 1, 2],
      "Lautsprecher, Motoren, Relais, Klingeln und Türöffner arbeiten mit Elektromagneten.")


# ================================================================== Zweite Runde (0.1.5): mehr Aufgaben je Thema
def more(tid):
    """Setzt ein Thema fort, die Nummern laufen weiter (alte Kennungen bleiben gleich)."""
    cur["topic"], cur["n"] = tid, sum(t["topic"] == tid for t in T)


more("kennenlernen")
mc("Was ist ein Lichtjahr?", ["die Strecke, die das Licht in einem Jahr zurücklegt", "die Zeit, bis ein Stern verglüht",
                              "ein besonders helles Jahr", "die Dauer eines Erdumlaufs"], 0,
   "Ein Lichtjahr ist eine Entfernung, keine Zeit: etwa 9,5 Billionen Kilometer.")
tf("Ein Lichtjahr ist eine Zeitangabe.", False,
   "Falsch. Das Lichtjahr ist eine Längeneinheit für sehr große Entfernungen im Weltall.")
match("Ordne jeder Größe ein passendes Messgerät zu.",
      [["Länge", "Maßband"], ["Zeit", "Stoppuhr"], ["Temperatur", "Thermometer"], ["Masse", "Waage"]],
      "Für jede physikalische Größe gibt es ein eigenes Messgerät.")
order("Bringe die Schritte eines Experiments in die richtige Reihenfolge.",
      ["Frage und Vermutung aufschreiben", "Versuchsaufbau planen", "Versuch durchführen und beobachten",
       "Messwerte notieren", "Ergebnis auswerten und Vermutung prüfen"],
      "Erst kommt die Frage mit Vermutung, am Ende prüft man, ob die Vermutung stimmt.")
mc("Warum misst man in der Physik oft mehrmals und bildet einen Mittelwert?",
   ["damit zufällige Messfehler weniger ins Gewicht fallen", "weil die erste Messung immer falsch ist",
    "damit das Protokoll länger wird", "weil das Messgerät sonst kaputtgeht"], 0,
   "Jede Messung schwankt ein wenig. Der Mittelwert aus mehreren Messungen ist zuverlässiger.")
calc("Mia misst dreimal die Zeit für eine Pendelschwingung: 2,1 s, 1,9 s und 2,0 s. Wie groß ist der Mittelwert in s?",
     "2 s", "(2,1 + 1,9 + 2,0) : 3 = 6,0 : 3 = 2,0 s.", "Addiere alle Werte und teile durch die Anzahl der Messungen.")
multi("Welche davon sind physikalische Größen, die man messen kann?", ["Länge", "Zeit", "Temperatur", "Schönheit"], [0, 1, 2],
      "Eine physikalische Größe hat einen Zahlenwert und eine Einheit, zum Beispiel 3 m oder 20 °C. Schönheit kann man nicht messen.")
mc("Warum scheinen die Sterne im Laufe der Nacht über den Himmel zu wandern?",
   ["weil sich die Erde um sich selbst dreht", "weil die Sterne um die Erde fliegen", "weil der Mond sie anzieht",
    "weil die Sonne sie verschiebt"], 0,
   "Die Sterne stehen fast fest. Die Drehung der Erde lässt sie scheinbar von Osten nach Westen ziehen.")

more("masse_dichte")
calc("Ein Holzklotz hat eine Masse von 24 g und ein Volumen von 40 cm³. Berechne seine Dichte in g/cm³.", "0,6 g/cm³",
     "ρ = m : V = 24 g : 40 cm³ = 0,6 g/cm³. Das ist weniger als bei Wasser, darum schwimmt das Holz.", "Dichte = Masse : Volumen")
calc("Ein Goldstück hat eine Masse von 38,6 g. Gold hat die Dichte 19,3 g/cm³. Wie groß ist sein Volumen in cm³?", "2 cm³",
     "V = m : ρ = 38,6 g : 19,3 g/cm³ = 2 cm³.", "Volumen = Masse : Dichte")
calc("Wie viele Kilogramm sind 750 g?", "0,75 kg", "1 kg = 1000 g, also 750 g = 0,75 kg.", "Teile durch 1000.")
mc("Welche Größe bleibt gleich, wenn man einen Körper von der Erde auf den Mond bringt?",
   ["die Masse", "die Gewichtskraft", "beide ändern sich", "keine von beiden"], 0,
   "Die Masse ist überall gleich. Die Gewichtskraft ist auf dem Mond etwa sechsmal kleiner.")
order("Ordne die Stoffe nach ihrer Dichte, den mit der kleinsten Dichte zuerst.",
      ["Luft", "Kiefernholz", "Wasser", "Aluminium", "Eisen", "Gold"],
      "Luft etwa 0,0013 g/cm³, Holz etwa 0,5, Wasser 1, Aluminium 2,7, Eisen 7,9, Gold 19,3 g/cm³.")
mc("Wie liest man einen Messzylinder richtig ab?", ["auf Augenhöhe am tiefsten Punkt der Wölbung",
                                                    "von oben am Rand des Glases", "von unten durch den Boden",
                                                    "am höchsten Tropfen an der Wand"], 0,
   "Wasser wölbt sich am Rand nach oben. Man liest auf Augenhöhe in der Mitte am tiefsten Punkt ab.")
tf("Sägt man einen Eisenstab in zwei Hälften, hat jede Hälfte nur noch die halbe Dichte.", False,
   "Falsch. Masse und Volumen halbieren sich beide, die Dichte bleibt gleich. Sie hängt nur vom Stoff ab.")
match("Ordne die gleich großen Angaben einander zu.",
      [["1 kg", "1000 g"], ["1 t", "1000 kg"], ["1 l", "1 dm³"], ["1 ml", "1 cm³"]],
      "Diese Umrechnungen braucht man bei Dichteaufgaben oft.")
mc("Öl schwimmt auf Wasser. Was folgt daraus?", ["Öl hat eine kleinere Dichte als Wasser", "Öl ist schwerer als Wasser",
                                                 "Öl hat eine größere Dichte als Wasser", "Öl hat keine Masse"], 0,
   "Ein Stoff mit kleinerer Dichte schwimmt auf einem Stoff mit größerer Dichte.")

more("bewegung")
calc("Eine Schwimmerin schwimmt 50 m in 25 s. Wie groß ist ihre Geschwindigkeit in m/s?", "2 m/s",
     "v = s : t = 50 m : 25 s = 2 m/s.", "v = s : t")
calc("Wie viele m/s sind 36 km/h?", "10 m/s", "36 km/h = 36 000 m : 3600 s = 10 m/s. Kurz: km/h durch 3,6 teilen.",
     "Teile die Zahl in km/h durch 3,6.")
calc("Eine Schnecke kriecht 2 mm pro Sekunde. Wie viele Millimeter schafft sie in 60 s?", "120 mm",
     "s = v · t = 2 mm/s · 60 s = 120 mm.", "Weg = Geschwindigkeit · Zeit")
calc("Mia fährt mit dem Fahrrad 15 km/h. Wie viele Minuten braucht sie für 5 km zur Schule?", "20 min",
     "t = s : v = 5 km : 15 km/h = 1/3 h = 20 min.", "Rechne erst in Stunden, dann in Minuten um.")
mc("Was zeigt eine steigende Gerade in einem Weg-Zeit-Diagramm?", ["eine Bewegung mit gleichbleibender Geschwindigkeit",
                                                                  "einen ruhenden Körper", "einen Körper, der immer schneller wird",
                                                                  "einen Körper, der rückwärts fährt"], 0,
   "In gleichen Zeiten wird der gleiche Weg zurückgelegt. Das heißt gleichförmige Bewegung.")
mc("Was zeigt eine waagerechte Linie in einem Weg-Zeit-Diagramm?", ["Der Körper ruht.", "Der Körper wird schneller.",
                                                                    "Der Körper fährt sehr schnell.", "Der Körper fällt."], 0,
   "Die Zeit läuft weiter, aber der Weg ändert sich nicht. Der Körper steht still.")
match("Ordne jeder Bewegungsform ein Beispiel zu.",
      [["geradlinige Bewegung", "ein Zug auf einer geraden Strecke"], ["Kreisbewegung", "ein Kind im Karussell"],
       ["Schwingung", "eine Schaukel"]],
      "Bewegungen unterscheidet man nach der Form der Bahn.")
tf("Ob sich ein Körper bewegt, hängt davon ab, von wo aus man ihn beobachtet.", True,
   "Richtig. Im fahrenden Zug sitzt du für deinen Nachbarn still, für jemanden am Bahnsteig bewegst du dich. Man braucht einen Bezugskörper.")
mc("Ein Auto fährt an der Ampel los und wird immer schneller. Wie nennt man diese Bewegung?",
   ["beschleunigte Bewegung", "gleichförmige Bewegung", "Schwingung", "Ruhe"], 0,
   "Ändert sich die Geschwindigkeit, ist die Bewegung beschleunigt. Bremsen ist auch eine beschleunigte Bewegung.")

more("kraft")
calc("Welche Gewichtskraft wirkt auf der Erde auf eine Tasche mit 2,5 kg (rechne mit 10 N pro kg)?", "25 N",
     "F = m · 10 N/kg = 2,5 kg · 10 N/kg = 25 N.", "Gewichtskraft = Masse · 10 N/kg")
calc("Auf einen Hund wirkt auf der Erde eine Gewichtskraft von 300 N (10 N pro kg). Welche Masse hat er in kg?", "30 kg",
     "m = F : 10 N/kg = 300 N : 10 N/kg = 30 kg.", "Teile die Gewichtskraft durch 10 N/kg.")
calc("Auf dem Mond ist die Gewichtskraft etwa sechsmal kleiner als auf der Erde. Auf einen Astronauten wirken auf der Erde 840 N. "
     "Wie groß ist seine Gewichtskraft auf dem Mond in N?", "140 N", "840 N : 6 = 140 N. Seine Masse bleibt gleich.",
     "Teile durch 6.")
mc("Wie funktioniert ein Federkraftmesser?", ["Je größer die Kraft, desto weiter dehnt sich die Feder.",
                                              "Die Feder wird bei Kraft kürzer und leuchtet.", "Er misst die Masse mit einem Magneten.",
                                              "Er wiegt den Körper mit Wasser."], 0,
   "Die Dehnung der Feder ist proportional zur Kraft. Darum kann man eine gleichmäßige Skala anbringen.")
mc("Was gehört zur vollständigen Beschreibung einer Kraft?", ["Betrag, Richtung und Angriffspunkt", "nur der Betrag",
                                                              "Farbe und Form", "Masse und Volumen"], 0,
   "Deshalb zeichnet man Kräfte als Pfeile: Länge = Betrag, Pfeilspitze = Richtung, Anfang = Angriffspunkt.")
tf("Drückst du gegen eine Wand, drückt die Wand mit gleich großer Kraft zurück.", True,
   "Richtig. Kräfte treten immer paarweise auf (Wechselwirkung).")
mc("Zwei Kinder ziehen an einem Seil in entgegengesetzte Richtungen, eines mit 100 N, das andere mit 80 N. Was passiert?",
   ["Es bleibt eine Kraft von 20 N in Richtung des stärkeren Kindes.", "Es bleibt eine Kraft von 180 N.",
    "Nichts, die Kräfte heben sich ganz auf.", "Das Seil bewegt sich zum schwächeren Kind."], 0,
   "Entgegengesetzte Kräfte werden voneinander abgezogen: 100 N − 80 N = 20 N.")
mc("Du willst mit einer Brechstange (Hebel) einen schweren Stein anheben. Wo fasst du an, um möglichst wenig Kraft zu brauchen?",
   ["möglichst weit weg vom Drehpunkt", "direkt am Drehpunkt", "genau in der Mitte", "das ist egal"], 0,
   "Je länger der Kraftarm, desto kleiner die nötige Kraft. Das ist das Hebelgesetz.")
multi("Womit kann man Reibung verringern?", ["Öl oder Schmierfett", "Kugellager", "glatte Oberflächen", "Sand streuen"], [0, 1, 2],
      "Sand streuen erhöht die Reibung, zum Beispiel bei Glatteis.")

more("druck")
calc("Ein Kind mit der Gewichtskraft 600 N steht mit beiden Füßen auf einer Fläche von 300 cm². Wie groß ist der Druck in N/cm²?",
     "2 N/cm²", "p = F : A = 600 N : 300 cm² = 2 N/cm².", "Druck = Kraft : Fläche")
calc("Ein Ziegelstein drückt mit 40 N auf eine Fläche von 200 cm². Berechne den Druck in N/cm².", "0,2 N/cm²",
     "p = F : A = 40 N : 200 cm² = 0,2 N/cm².", "Druck = Kraft : Fläche")
mc("Wie heißt die Einheit des Drucks?", ["Pascal (Pa)", "Newton (N)", "Joule (J)", "Watt (W)"], 0,
   "1 Pa = 1 N/m². Beim Wetter gibt man den Luftdruck in Hektopascal (hPa) an.")
calc("Ein Stein hängt an einem Kraftmesser. In Luft zeigt er 5 N, im Wasser nur noch 3 N. Wie groß ist die Auftriebskraft in N?",
     "2 N", "Das Wasser drückt mit 5 N − 3 N = 2 N nach oben.", "Ziehe den Wert im Wasser vom Wert in Luft ab.")
mc("Ein Körper hat eine Gewichtskraft von 3 N. Ganz untergetaucht erfährt er eine Auftriebskraft von 2 N. Was passiert?",
   ["Er sinkt.", "Er steigt.", "Er schwebt.", "Er löst sich auf."], 0,
   "Die Gewichtskraft ist größer als der Auftrieb, darum sinkt er.")
tf("Auf einem hohen Berg ist der Luftdruck größer als am Meer.", False,
   "Falsch. Oben liegt weniger Luft über einem, darum ist der Luftdruck kleiner.")
mc("Wie kann eine hydraulische Hebebühne mit kleiner Kraft ein Auto heben?",
   ["Der Druck in der Flüssigkeit ist überall gleich, am großen Kolben entsteht deshalb eine große Kraft.",
    "Die Flüssigkeit wird beim Pumpen leichter.", "Ein Magnet zieht das Auto nach oben.", "Die Luft im Raum hilft mit."], 0,
   "Kraft = Druck · Fläche. Bei gleichem Druck bekommt der Kolben mit der größeren Fläche die größere Kraft.")
mc("Womit misst man den Luftdruck?", ["mit einem Barometer", "mit einem Thermometer", "mit einem Tachometer", "mit einem Voltmeter"], 0,
   "Barometer zeigen den Luftdruck an. Fallender Luftdruck deutet oft auf schlechtes Wetter hin.")
mc("Warum kannst du mit einem Trinkhalm trinken?", ["Beim Saugen wird der Druck im Halm kleiner, der äußere Luftdruck drückt das Getränk hoch.",
                                                    "Der Mund zieht das Getränk mit Magnetkraft an.", "Das Getränk ist leichter als Luft.",
                                                    "Der Halm erwärmt das Getränk."], 0,
   "Nicht das Saugen zieht, sondern der Luftdruck außen drückt die Flüssigkeit in den Halm.")

more("licht")
image("Tippe auf eine Stelle, die überhaupt nicht im Schatten liegt.", "phy_schatten", "hell",
      "Dort kommt das Licht beider Lampen an.")
mc("Was sagt das Reflexionsgesetz?", ["Einfallswinkel und Reflexionswinkel sind gleich groß.",
                                      "Der Reflexionswinkel ist immer 90°.", "Licht wird nur von Spiegeln reflektiert.",
                                      "Der Reflexionswinkel ist doppelt so groß wie der Einfallswinkel."], 0,
   "Beide Winkel misst man zum Lot, der Senkrechten auf dem Spiegel.")
calc("Ein Lichtstrahl trifft mit 50° zum Lot auf einen Spiegel. Wie groß ist der Winkel zwischen einfallendem und reflektiertem Strahl in Grad?",
     "100°", "Einfallswinkel 50° + Reflexionswinkel 50° = 100°.", "Einfallswinkel = Reflexionswinkel")
mc("Warum sehen wir ein Buch, obwohl es selbst nicht leuchtet?", ["Es wirft Licht zurück, das in unser Auge fällt.",
                                                                 "Unsere Augen senden Licht aus.", "Das Buch speichert Licht.",
                                                                 "Das Papier leuchtet schwach von selbst."], 0,
   "Beleuchtete Körper streuen Licht in alle Richtungen. Ein Teil davon gelangt ins Auge.")
tf("Ein Stab, der schräg im Wasser steht, sieht an der Wasseroberfläche geknickt aus, weil das Licht gebrochen wird.", True,
   "Richtig. Beim Übergang von Wasser in Luft ändert das Licht seine Richtung.")
mc("Welches Bild erzeugt eine Lochkamera?", ["ein umgekehrtes, seitenvertauschtes Bild", "ein aufrechtes Bild",
                                             "gar kein Bild", "nur einen hellen Punkt"], 0,
   "Die Lichtstrahlen kreuzen sich im Loch. Was oben war, landet unten, was links war, rechts.")
match("Ordne zu.", [["weißes Licht durch ein Prisma", "zerlegt sich in die Spektralfarben"],
                    ["rote Folie", "lässt nur rotes Licht durch"], ["schwarzer Gegenstand", "verschluckt fast alles Licht"]],
      "Weißes Licht ist eine Mischung aus allen Farben.")
mc("Welche Farbe hat ein weißes Blatt Papier, wenn es nur mit rotem Licht beleuchtet wird?", ["rot", "weiß", "grün", "blau"], 0,
   "Das Papier wirft das Licht zurück, das ankommt. Kommt nur rotes Licht an, sieht es rot aus.")
multi("Wo nutzt man Totalreflexion?", ["Glasfaserkabel fürs Internet", "Endoskop beim Arzt", "Umlenkprisma im Fernglas", "Lupe"],
      [0, 1, 2], "In Glasfasern wird das Licht immer wieder an der Wand totalreflektiert und so weitergeleitet. Die Lupe bricht nur Licht.")

more("linsen")
image("Parallele Lichtstrahlen fallen auf eine Sammellinse. Tippe auf die Mitte der Linse.", "phy_brennpunkt", "p1",
      "Durch die Linsenmitte geht ein Strahl ohne Knick hindurch.")
mc("Womit korrigiert man Weitsichtigkeit?", ["mit einer Sammellinse", "mit einer Zerstreuungslinse", "mit einem Spiegel",
                                             "mit einer Glasscheibe ohne Wölbung"], 0,
   "Bei Weitsichtigkeit liegt das scharfe Bild hinter der Netzhaut. Die Sammellinse hilft, es nach vorn zu holen.")
mc("Was passiert mit parallelen Lichtstrahlen hinter einer Zerstreuungslinse?", ["Sie laufen auseinander.",
                                                                                 "Sie treffen sich in einem Punkt.",
                                                                                 "Sie bleiben parallel.", "Sie werden zurückgeworfen."], 0,
   "Darum heißt sie Zerstreuungslinse. Die Strahlen scheinen von einem Punkt vor der Linse zu kommen.")
mc("Wann wirkt eine Sammellinse als Lupe?", ["wenn der Gegenstand näher an der Linse ist als der Brennpunkt",
                                             "wenn der Gegenstand sehr weit weg ist", "wenn die Linse nass ist",
                                             "nur bei Sonnenschein"], 0,
   "Liegt der Gegenstand innerhalb der Brennweite, sieht man ein vergrößertes, aufrechtes Bild.")
calc("Eine Linse hat eine Brennweite von 0,5 m. Wie groß ist ihre Brechkraft in Dioptrien (dpt)?", "2 dpt",
     "D = 1 : f = 1 : 0,5 m = 2 dpt.", "Brechkraft = 1 geteilt durch die Brennweite in Metern")
tf("Bei hellem Licht wird die Pupille größer.", False,
   "Falsch. Bei hellem Licht macht die Iris die Pupille kleiner, damit weniger Licht ins Auge fällt.")
match("Ordne jedem Teil des Auges seine Aufgabe zu.",
      [["Hornhaut", "durchsichtige Schutzschicht vorne"], ["Iris", "regelt, wie viel Licht hineinkommt"],
       ["Netzhaut", "hier liegen die Lichtsinneszellen"], ["Sehnerv", "leitet die Signale zum Gehirn"]],
      "Erst im Gehirn wird das umgekehrte Netzhautbild richtig herum wahrgenommen.")
mc("Welches Gerät nutzt zwei Sammellinsen, um weit entfernte Dinge vergrößert zu sehen?", ["Fernrohr", "Lochkamera",
                                                                                           "Spiegel", "Taschenlampe"], 0,
   "Das Keplersche Fernrohr hat ein Objektiv und ein Okular, beides Sammellinsen.")

more("erde_mond")
image("Tippe auf den Vollmond.", "phy_mondphasen", "voll", "Bei Vollmond sehen wir die ganze beleuchtete Seite des Mondes.")
image("Tippe auf den abnehmenden Halbmond.", "phy_mondphasen", "abnehmend",
      "Der abnehmende Halbmond ist links beleuchtet. Merkhilfe: Er sieht aus wie die Rundung eines kleinen a.")
mc("Wie lange braucht die Erde für eine Umdrehung um sich selbst?", ["etwa 24 Stunden", "etwa eine Woche", "etwa einen Monat",
                                                                     "etwa ein Jahr"], 0,
   "Eine Erddrehung ergibt einen Tag mit Tag und Nacht.")
mc("Warum gibt es alle vier Jahre ein Schaltjahr?", ["Ein Erdumlauf um die Sonne dauert etwa 365 ¼ Tage.",
                                                     "Weil der Mond alle vier Jahre langsamer wird.", "Damit der Februar länger Ferien hat.",
                                                     "Weil die Erde alle vier Jahre stehen bleibt."], 0,
   "Vier Vierteltage ergeben einen ganzen Tag. Er wird als 29. Februar eingefügt.")
mc("In welcher Himmelsrichtung geht die Sonne ungefähr auf?", ["im Osten", "im Westen", "im Norden", "im Süden"], 0,
   "Die Sonne geht im Osten auf, steht mittags im Süden und geht im Westen unter.")
tf("Bei einer Mondfinsternis steht die Erde zwischen Sonne und Mond.", True,
   "Richtig. Der Mond wandert durch den Erdschatten. Das geht nur bei Vollmond.")
mc("Was hat der Mond mit Ebbe und Flut zu tun?", ["Seine Anziehungskraft hebt das Meerwasser an.", "Er leuchtet das Wasser warm.",
                                                  "Er hat damit nichts zu tun.", "Er bläst mit Wind über das Meer."], 0,
   "Die Gravitation des Mondes (und etwas auch der Sonne) verursacht die Gezeiten.")
mc("Wie weit ist der Mond ungefähr von der Erde entfernt?", ["etwa 384 000 km", "etwa 400 km", "etwa 150 Millionen km", "etwa 38 km"], 0,
   "Licht braucht für diese Strecke gut eine Sekunde. 150 Millionen km ist der Abstand zur Sonne.")
mc("Was ist die ISS?", ["eine Raumstation, die in etwa 400 km Höhe um die Erde kreist", "ein Planet", "ein Mond des Mars",
                        "ein Teleskop auf dem Mond"], 0,
   "Auf der Internationalen Raumstation leben und forschen Astronautinnen und Astronauten aus vielen Ländern.")

more("energie")
calc("Eine LED bekommt 10 J elektrische Energie und gibt 4 J als Licht ab. Wie groß ist ihr Wirkungsgrad in Prozent?", "40 %",
     "η = 4 J : 10 J = 0,4 = 40 %. Der Rest wird zu Wärme.", "Wirkungsgrad = nutzbare Energie : zugeführte Energie")
calc("Mia trägt einen Rucksack mit der Gewichtskraft 50 N eine 6 m hohe Treppe hinauf. Wie groß ist die Hubarbeit am Rucksack in J?",
     "300 J", "W = F · h = 50 N · 6 m = 300 J.", "Hubarbeit = Gewichtskraft · Höhe")
calc("Ein Motor verrichtet in 10 s eine Arbeit von 600 J. Wie groß ist seine Leistung in Watt?", "60 W",
     "P = W : t = 600 J : 10 s = 60 W.", "Leistung = Arbeit : Zeit")
calc("Ein Wasserkocher mit 2 kW Leistung läuft 0,1 Stunden. Wie viel Energie braucht er in kWh?", "0,2 kWh",
     "E = P · t = 2 kW · 0,1 h = 0,2 kWh.", "Energie = Leistung · Zeit")
mc("Was ist eine Kilowattstunde (kWh)?", ["eine Einheit für Energie", "eine Einheit für Zeit", "eine Einheit für Spannung",
                                          "eine Einheit für Geschwindigkeit"], 0,
   "Auf der Stromrechnung steht, wie viele Kilowattstunden verbraucht wurden. 1 kWh = 3 600 000 J.")
order("Ordne die Energieumwandlungen beim Fahrrad mit Dynamo in die richtige Reihenfolge.",
      ["chemische Energie in der Nahrung", "Bewegungsenergie der Pedale und Räder", "elektrische Energie im Dynamo",
       "Lichtenergie der Lampe"],
      "Die Muskeln wandeln Nahrungsenergie in Bewegung um, der Dynamo macht daraus Strom, die Lampe Licht.")
tf("Beim Bremsen eines Fahrrads verschwindet die Bewegungsenergie spurlos.", False,
   "Falsch. Sie wird zu Wärme an Bremsen und Reifen. Energie geht nie verloren.")
mc("Ein Ball fällt von einem Turm. Welche Energieumwandlung findet statt?", ["Lageenergie wird zu Bewegungsenergie.",
                                                                            "Bewegungsenergie wird zu Lageenergie.",
                                                                            "Lichtenergie wird zu chemischer Energie.",
                                                                            "Es findet keine Umwandlung statt."], 0,
   "Je tiefer er fällt, desto weniger Lageenergie und desto mehr Bewegungsenergie hat er.")
multi("Wie kann man im Haushalt Energie sparen?", ["LED-Lampen nutzen", "Geräte ganz ausschalten statt Stand-by",
                                                   "kurz und kräftig stoßlüften", "Fenster im Winter dauernd gekippt lassen"], [0, 1, 2],
      "Ein dauernd gekipptes Fenster kühlt die Wand aus und verschwendet viel Heizenergie.")

more("sonnensystem")
image("Tippe auf den Planeten, der zwischen Merkur und Erde kreist.", "phy_sonnensystem", "venus",
      "Das ist die Venus, der zweite Planet von der Sonne aus.")
image("Tippe auf unseren Heimatplaneten.", "phy_sonnensystem", "erde", "Die Erde ist der dritte Planet von der Sonne aus.")
image("Tippe auf den Planeten, der am weitesten von der Sonne entfernt ist.", "phy_sonnensystem", "neptun",
      "Neptun ist der äußerste Planet. Pluto zählt heute als Zwergplanet.")
mc("Welcher Planet ist an der Oberfläche am heißesten?", ["Venus", "Merkur", "Mars", "Jupiter"], 0,
   "Merkur ist näher an der Sonne, aber die dichte Atmosphäre der Venus hält die Wärme fest (über 400 °C).")
mc("Wer entdeckte 1610 mit einem Fernrohr vier große Monde des Jupiter?", ["Galileo Galilei", "Ptolemäus", "Isaac Newton",
                                                                           "Albert Einstein"], 0,
   "Diese Monde kreisen nicht um die Erde. Das sprach gegen das geozentrische Weltbild.")
mc("Welche Form haben die Planetenbahnen nach Johannes Kepler?", ["Ellipsen", "genaue Kreise", "Quadrate", "gerade Linien"], 0,
   "Kepler fand heraus, dass die Bahnen leicht ovale Ellipsen sind, mit der Sonne in einem Brennpunkt.")
tf("Pluto gilt seit 2006 als Zwergplanet.", True, "Richtig. Er hat seine Umlaufbahn nicht von anderen Körpern freigeräumt.")
mc("Wo liegt der Asteroidengürtel?", ["zwischen Mars und Jupiter", "zwischen Erde und Mond", "hinter Neptun",
                                      "zwischen Sonne und Merkur"], 0,
   "Dort kreisen sehr viele kleine Gesteinsbrocken um die Sonne.")
mc("Wie heißt die Galaxie, in der unser Sonnensystem liegt?", ["Milchstraße", "Andromeda", "Großer Wagen", "Orion"], 0,
   "Die Milchstraße hat mehr als 100 Milliarden Sterne. Andromeda ist eine Nachbargalaxie.")
mc("Woraus besteht der Schweif eines Kometen?", ["aus Gas und Staub, den die Sonne aus dem Kometen löst",
                                                 "aus Feuer", "aus flüssigem Wasser", "aus Sternen"], 0,
   "Kometen sind Brocken aus Eis und Staub. Nahe der Sonne verdampft Eis, der Schweif zeigt von der Sonne weg.")

more("stromkreis")
image("Tippe auf das Schaltzeichen für einen Widerstand.", "phy_schaltzeichen", "widerstand",
      "Ein Widerstand wird als Rechteck gezeichnet.")
image("Tippe auf das Schaltzeichen für eine Diode.", "phy_schaltzeichen", "diode",
      "Die Diode ist ein Dreieck mit einem Strich. Sie lässt Strom nur in eine Richtung durch.")
mc("Was muss ein einfacher Stromkreis mindestens enthalten?", ["Spannungsquelle, Leitungen und ein elektrisches Gerät",
                                                               "nur eine Lampe", "nur eine Batterie", "einen Magneten"], 0,
   "Ohne Spannungsquelle fließt kein Strom, ohne geschlossene Leitungen auch nicht.")
mc("Was ist ein Kurzschluss?", ["Der Strom fließt direkt von Pol zu Pol, fast ohne Widerstand, und wird sehr groß.",
                                "Ein sehr kurzes Kabel.", "Eine Lampe, die schnell blinkt.", "Ein ausgeschalteter Stromkreis."], 0,
   "Bei einem Kurzschluss können Leitungen sehr heiß werden. Darum gibt es Sicherungen.")
mc("Wozu dient eine Sicherung?", ["Sie unterbricht den Stromkreis, wenn der Strom zu groß wird.", "Sie macht den Strom stärker.",
                                  "Sie speichert Strom für später.", "Sie misst die Spannung."], 0,
   "So schützt sie Leitungen vor Überhitzung und Brand.")
multi("Welche Stoffe sind Isolatoren?", ["Gummi", "Kunststoff", "Glas", "Kupfer"], [0, 1, 2],
      "Isolatoren leiten den Strom kaum. Kupfer ist ein sehr guter Leiter.")
mc("Welche Aufgabe hat eine Diode im Stromkreis?", ["Sie lässt Strom nur in eine Richtung durch.", "Sie verstärkt den Strom.",
                                                     "Sie erzeugt Spannung.", "Sie macht aus Strom Magnetismus."], 0,
   "Leuchtdioden (LEDs) leuchten deshalb nur, wenn man sie richtig herum anschließt.")
mc("Eine Glimmlampe leuchtet kurz auf, wenn man sie an einen geriebenen Luftballon hält. Was zeigt das?",
   ["Der Luftballon ist elektrisch geladen.", "Der Luftballon ist heiß.", "Der Luftballon ist magnetisch.",
    "Der Luftballon enthält eine Batterie."], 0,
   "Mit einer Glimmlampe kann man Ladung nachweisen. Durch Reibung wurde der Ballon geladen.")

more("strom_spannung")
image("Tippe auf das Schaltzeichen für einen Spannungsmesser.", "phy_schaltzeichen", "voltmeter",
      "Ein Kreis mit V ist das Voltmeter, ein Kreis mit A das Amperemeter.")
image("Tippe auf die Reihenschaltung.", "phy_schaltungen", "reihe",
      "In der Reihenschaltung liegen die Lampen hintereinander in einem einzigen Stromkreis.")
calc("Zwei Widerstände mit 30 Ω und 20 Ω sind in Reihe geschaltet. Wie groß ist der Gesamtwiderstand in Ω?", "50 Ω",
     "In Reihe addieren sich die Widerstände: 30 Ω + 20 Ω = 50 Ω.", "In Reihe: Widerstände addieren")
calc("In einer Reihenschaltung liegen an Lampe 1 eine Spannung von 4 V und an Lampe 2 von 8 V. Wie groß ist die Gesamtspannung in V?",
     "12 V", "In Reihe teilt sich die Spannung auf: 4 V + 8 V = 12 V.", "In Reihe: Teilspannungen addieren")
calc("In einer Parallelschaltung fließen durch Lampe 1 0,2 A und durch Lampe 2 0,3 A. Wie groß ist die Gesamtstromstärke in A?",
     "0,5 A", "Parallel teilt sich der Strom auf die Zweige auf: 0,2 A + 0,3 A = 0,5 A.", "Parallel: Teilströme addieren")
calc("Eine Lampe liegt an 12 V, es fließen 2 A. Wie groß ist ihre elektrische Leistung in Watt?", "24 W",
     "P = U · I = 12 V · 2 A = 24 W.", "Leistung = Spannung · Stromstärke")
mc("Wie wird ein Strommesser (Amperemeter) angeschlossen?", ["in Reihe zum Gerät", "parallel zum Gerät",
                                                             "gar nicht, er misst ohne Kabel", "direkt an die Steckdose"], 0,
   "Der ganze Strom soll durch das Messgerät fließen. Spannungsmesser schließt man parallel an.")
tf("In einer Parallelschaltung liegt an jedem Zweig dieselbe Spannung.", True,
   "Richtig. Darum bekommt jedes Gerät im Haushalt die vollen 230 V.")
mc("Welche Spannung hat eine Steckdose in Deutschland?", ["230 V", "1,5 V", "12 V", "9 V"], 0,
   "230 V sind lebensgefährlich. Eine Batterie hat oft 1,5 V oder 9 V, ein Autoakku 12 V.")
mc("In einer Parallelschaltung wird eine weitere Lampe dazugeschaltet. Was passiert mit der Gesamtstromstärke?",
   ["Sie wird größer.", "Sie wird kleiner.", "Sie bleibt gleich.", "Sie wird null."], 0,
   "Durch jeden zusätzlichen Zweig fließt zusätzlicher Strom. Darum darf man Mehrfachsteckdosen nicht überlasten.")

more("waerme")
image("Tippe auf die Teilchen einer Flüssigkeit.", "phy_teilchen", "fluessig",
      "In Flüssigkeiten liegen die Teilchen dicht, können sich aber gegeneinander verschieben.")
image("Tippe auf den Abschnitt, in dem Eis erwärmt wird, aber noch nicht schmilzt.", "phy_erwaermung", "eis",
      "Im ersten Abschnitt steigt die Temperatur des Eises bis 0 °C.")
image("Tippe auf den Abschnitt, in dem Wasserdampf weiter erwärmt wird.", "phy_erwaermung", "dampf",
      "Nach dem Sieden steigt die Temperatur des Dampfes wieder an.")
mc("Bei welcher Temperatur siedet Wasser bei normalem Luftdruck?", ["100 °C", "0 °C", "50 °C", "273 °C"], 0,
   "Auf hohen Bergen ist der Luftdruck kleiner, dort siedet Wasser schon unter 100 °C.")
calc("Wie viel Kelvin sind 20 °C? Rechne mit 273.", "293 K", "T = 20 + 273 = 293 K.", "Kelvin = Grad Celsius + 273")
calc("Die Temperatur steigt von 15 °C auf 23 °C. Um wie viel Kelvin ist sie gestiegen?", "8 K",
     "23 − 15 = 8. Ein Temperaturunterschied von 8 °C ist genau 8 K.", "Ein Kelvin Unterschied ist gleich einem Grad Celsius Unterschied.")
mc("Warum haben Brücken Dehnungsfugen?", ["Die Brücke dehnt sich im Sommer aus und zieht sich im Winter zusammen.",
                                          "Damit Regen abfließen kann.", "Damit Autos leiser fahren.", "Damit die Brücke leichter wird."], 0,
   "Ohne Fugen könnte sich der Belag verbiegen oder reißen.")
mc("Beim Schmelzen von Eis bleibt die Temperatur bei 0 °C, obwohl weiter Wärme zugeführt wird. Warum?",
   ["Die Energie wird gebraucht, um den Zusammenhalt der Teilchen zu lösen.", "Das Thermometer ist kaputt.",
    "Die Wärme verschwindet.", "Eis kann keine Wärme aufnehmen."], 0,
   "Erst wenn alles Eis geschmolzen ist, steigt die Temperatur weiter.")
tf("Je höher die Temperatur eines Körpers, desto schneller bewegen sich seine Teilchen.", True,
   "Richtig. Die Temperatur ist ein Maß für die Bewegung der Teilchen.")
mc("Warum hält eine Thermoskanne Tee lange heiß?", ["Zwischen den zwei Wänden ist fast keine Luft, das bremst Wärmeleitung und Wärmeströmung.",
                                                     "Der Deckel erzeugt Wärme.", "Das Glas ist besonders dick.", "Der Tee leuchtet innen."], 0,
   "Die verspiegelte Innenwand hält zusätzlich die Wärmestrahlung zurück.")

more("magnetismus")
image("Tippe auf das Schaltzeichen für einen Elektromotor.", "phy_schaltzeichen", "motor",
      "Der Elektromotor ist ein Kreis mit einem M.")
mc("Wie kann man das Magnetfeld eines Magneten sichtbar machen?", ["mit Eisenfeilspänen", "mit Wasser", "mit Salz",
                                                                   "mit einer Taschenlampe"], 0,
   "Die Späne ordnen sich entlang der Feldlinien an.")
tf("Die Erde hat ein Magnetfeld.", True, "Richtig. Danach richtet sich die Kompassnadel aus. Es schützt uns auch vor Teilchen von der Sonne.")
mc("Wo liegt der magnetische Südpol der Erde?", ["in der Nähe des geografischen Nordpols", "in der Nähe des geografischen Südpols",
                                                 "am Äquator", "im Erdmittelpunkt"], 0,
   "Der Nordpol der Kompassnadel wird angezogen, also muss im Norden ein magnetischer Südpol liegen.")
mc("Was passiert, wenn man einen Stabmagneten in der Mitte durchbricht?", ["Es entstehen zwei Magnete mit je einem Nord- und Südpol.",
                                                                           "Man hat einen einzelnen Nordpol und einen einzelnen Südpol.",
                                                                           "Beide Teile sind nicht mehr magnetisch.",
                                                                           "Die Teile stoßen alles Eisen ab."], 0,
   "Das passt zum Modell der Elementarmagnete: Jedes Stück besteht weiter aus vielen kleinen Magneten.")
mc("Wer entdeckte 1820, dass ein elektrischer Strom eine Kompassnadel ablenkt?", ["Hans Christian Ørsted", "Galileo Galilei",
                                                                                  "Nikolaus Kopernikus", "Carl Zeiss"], 0,
   "Damit war klar: Jeder elektrische Strom erzeugt ein Magnetfeld.")
mc("Welche Form haben die Feldlinien um einen geraden stromdurchflossenen Draht?", ["Kreise um den Draht", "gerade Linien parallel zum Draht",
                                                                                     "Sterne", "es gibt keine Feldlinien"], 0,
   "Die Feldlinien bilden Kreise. Ihre Richtung hängt von der Stromrichtung ab.")
multi("Was braucht man für einen einfachen Elektromagneten?", ["eine Spule aus Draht", "einen Eisenkern", "eine Stromquelle",
                                                               "einen Holzkern"], [0, 1, 2],
      "Der Eisenkern verstärkt das Magnetfeld der Spule stark. Holz würde nichts verstärken.")
mc("Wie kann man die Pole eines Elektromagneten vertauschen?", ["indem man die Stromrichtung umkehrt", "indem man ihn erwärmt",
                                                                 "indem man ihn schüttelt", "das geht nicht"], 0,
   "Ändert sich die Stromrichtung in der Spule, tauschen Nord- und Südpol ihren Platz.")


# ================================================================== Erweiterung 0.1.9: mindestens 24 Aufgaben je Thema

# ------------------------------------------------------------------ Kennenlernen (+6)
more("kennenlernen")
mc("Womit beobachtet man weit entfernte Sterne und Planeten?", ["mit einem Fernrohr (Teleskop)", "mit einem Mikroskop", "mit einer Lupe",
   "mit einem Thermometer"], 0, "Ein Fernrohr sammelt viel mehr Licht als das Auge. So sieht man auch lichtschwache Himmelskörper.")
mc("Wie heißt das auffällige Sternbild aus sieben hellen Sternen, das man das ganze Jahr am Nordhimmel sieht?", ["Großer Wagen (im Großen Bären)",
   "Orion", "Kreuz des Südens", "Skorpion"], 0, "Verlängert man die hintere Wagenkante etwa fünfmal, findet man den Polarstern.")
tf("Beobachtung, Vermutung, Experiment und Auswertung gehören zur Arbeitsweise der Physik.", True,
   "Richtig. Eine Vermutung (Hypothese) wird mit einem Experiment überprüft.")
mc("Was ist eine Hypothese?", ["eine begründete Vermutung, die man mit einem Experiment prüft", "ein bewiesenes Naturgesetz", "ein Messgerät",
   "das Ergebnis eines Experiments"], 0, "Bestätigt das Experiment die Vermutung nicht, muss man sie verwerfen oder ändern.")
match("Ordne jeder Größe ihre Grundeinheit zu.", [["Länge", "Meter"], ["Masse", "Kilogramm"], ["Zeit", "Sekunde"], ["Temperatur", "Kelvin"]],
      "Das sind Basiseinheiten des internationalen Einheitensystems (SI).")
mc("Warum sieht man in der Stadt weniger Sterne als auf dem Land?", ["Das künstliche Licht der Stadt überstrahlt schwache Sterne.",
   "In der Stadt gibt es weniger Sterne.", "Hochhäuser verdecken alle Sterne.", "Die Luft ist in der Stadt wärmer."], 0,
   "Man spricht von Lichtverschmutzung. In der Rhön gibt es deshalb einen Sternenpark mit besonders dunklem Himmel.")

# ------------------------------------------------------------------ Masse und Dichte (+4)
more("masse_dichte")
calc("Ein Stein mit der Dichte 2,5 g/cm³ hat ein Volumen von 40 cm³. Welche Masse hat er in Gramm?", "100 g",
     "m = ρ · V = 2,5 g/cm³ · 40 cm³ = 100 g.")
mc("Ein Messzylinder zeigt 50 ml. Nach dem Eintauchen eines Steins zeigt er 65 ml. Wie groß ist das Volumen des Steins?", ["15 cm³", "65 cm³",
   "50 cm³", "115 cm³"], 0, "Der Stein verdrängt 65 ml − 50 ml = 15 ml Wasser. 1 ml = 1 cm³.")
tf("Ein großer Holzklotz hat eine größere Dichte als ein kleiner Holzklotz aus demselben Holz.", False,
   "Falsch. Die Dichte hängt nur vom Stoff ab, nicht von der Größe. Der große Klotz hat mehr Masse, aber auch mehr Volumen.")
mc("Wie viele Gramm sind 2,5 kg?", ["2500 g", "250 g", "25 g", "25 000 g"], 0, "1 kg = 1000 g, also 2,5 kg = 2500 g.")

# ------------------------------------------------------------------ Bewegung (+5)
more("bewegung")
calc("Ein ICE fährt 300 km in 1,5 Stunden. Wie groß ist seine Durchschnittsgeschwindigkeit in km/h?", "200 km/h",
     "v = s : t = 300 km : 1,5 h = 200 km/h.")
calc("Wie viele km/h sind 25 m/s?", "90 km/h", "Man rechnet m/s mal 3,6: 25 · 3,6 = 90 km/h.")
mc("Zwei Wege-Zeit-Geraden starten im Ursprung. Gerade A ist steiler als Gerade B. Was bedeutet das?", ["A ist schneller als B.",
   "B ist schneller als A.", "Beide sind gleich schnell.", "A steht still."], 0, "Je steiler die Gerade, desto mehr Weg in derselben Zeit.")
tf("Bei einer gleichförmigen Bewegung legt ein Körper in gleichen Zeiten gleiche Wege zurück.", True,
   "Richtig. Die Geschwindigkeit bleibt dabei gleich.")
mc("Warum ist der Anhalteweg bei 50 km/h länger als bei 30 km/h?", ["Reaktionsweg und Bremsweg werden mit der Geschwindigkeit länger.",
   "Die Bremsen sind bei 50 km/h schwächer.", "Das Auto wird schwerer.", "Der Fahrer sieht schlechter."], 0,
   "Der Bremsweg wächst sogar mit dem Quadrat der Geschwindigkeit. Deshalb gilt vor Schulen oft Tempo 30.")

# ------------------------------------------------------------------ Kraft (+5)
more("kraft")
mc("Was besagt das Trägheitsgesetz?", ["Ein Körper bleibt in Ruhe oder bewegt sich gleichförmig weiter, solange keine Kraft wirkt.",
   "Jeder Körper wird von selbst langsamer.", "Schwere Körper fallen schneller.", "Kräfte wirken nur bei Berührung."], 0,
   "Deshalb wird man im Bus nach vorn geschoben, wenn er plötzlich bremst. Der Gurt hält einen fest.")
mc("Warum soll man im Auto immer angeschnallt sein?", ["Bei einer Vollbremsung bewegt sich der Körper wegen der Trägheit weiter.",
   "Damit das Auto schneller fährt.", "Weil der Sitz sonst kippt.", "Damit man besser sieht."], 0,
   "Der Gurt bringt den Körper zusammen mit dem Auto zum Stehen.")
calc("Eine Feder wird mit 3 N um 6 cm gedehnt. Wie weit dehnt sie sich bei 5 N (in cm)?", "10 cm",
     "Bei einer elastischen Feder ist die Dehnung proportional zur Kraft: 1 N dehnt 2 cm, also 5 N dehnen 10 cm.")
tf("Die Gewichtskraft eines Körpers zeigt immer zum Erdmittelpunkt.", True, "Richtig. Deshalb fällt ein Apfel überall auf der Erde nach „unten“.")
match("Ordne jeder Kraft ihre Ursache zu.", [["Gewichtskraft", "Anziehung der Erde"], ["Reibungskraft", "raue Oberflächen"],
      ["Magnetkraft", "Magnet und Eisen"], ["Muskelkraft", "Muskeln"]], "Kräfte haben ganz verschiedene Ursachen.")

# ------------------------------------------------------------------ Druck (+4)
more("druck")
calc("Taucher rechnen grob: Je 10 m Wassertiefe steigt der Druck um 1 bar. Wie groß ist der Wasserdruck in 30 m Tiefe (in bar, ohne Luftdruck)?", "3 bar",
     "30 m : 10 m = 3. Dazu kommt an der Oberfläche noch etwa 1 bar Luftdruck.")
mc("Warum knacken einem die Ohren bei einer schnellen Fahrt in einem Aufzug oder auf einen Berg?", ["Der Luftdruck außen ändert sich schneller als im Ohr.",
   "Die Ohren werden kalt.", "Der Schall wird lauter.", "Die Schwerkraft wird größer."], 0,
   "Beim Schlucken gleicht sich der Druck im Mittelohr wieder aus.")
tf("Ein Körper, dessen Dichte größer ist als die von Wasser, geht unter.", True,
   "Richtig, wenn er massiv ist. Ein hohler Stahlrumpf hat insgesamt eine kleinere mittlere Dichte und schwimmt.")
mc("Wie hoch ist der normale Luftdruck auf Meereshöhe ungefähr?", ["1013 hPa", "100 hPa", "10 hPa", "5000 hPa"], 0,
   "Der Normaldruck beträgt 1013 Hektopascal, das ist etwa 1 bar.")

# ------------------------------------------------------------------ Licht (+4)
more("licht")
mc("Warum ist der Himmel tagsüber blau?", ["Die Luft streut blaues Licht stärker als rotes.", "Das Meer spiegelt sich im Himmel.",
   "Die Sonne leuchtet blau.", "Der Weltraum ist blau."], 0, "Das blaue Licht wird in alle Richtungen gestreut und kommt von überall am Himmel zu uns.")
mc("Aus welchen Farben besteht weißes Sonnenlicht?", ["aus allen Spektralfarben von Rot bis Violett", "nur aus Weiß", "nur aus Gelb",
   "aus Schwarz und Weiß"], 0, "Ein Prisma zerlegt weißes Licht in seine Spektralfarben.")
tf("Ein Schatten entsteht, weil ein lichtundurchlässiger Körper das Licht abhält.", True, "Richtig. Hinter dem Körper kommt kein Licht an.")
mc("Wie ändert sich der Schatten eines Stabes, wenn die Lampe näher an den Stab rückt?", ["Der Schatten wird größer.", "Der Schatten wird kleiner.",
   "Der Schatten verschwindet.", "Der Schatten bleibt gleich."], 0, "Die Lichtstrahlen laufen dann stärker auseinander, der Schatten wird breiter.")

# ------------------------------------------------------------------ Linsen (+6)
more("linsen")
mc("Wie heißt der Fehler, bei dem man nahe Dinge scharf, ferne aber unscharf sieht?", ["Kurzsichtigkeit", "Weitsichtigkeit", "Farbenblindheit",
   "Nachtblindheit"], 0, "Bei Kurzsichtigkeit entsteht das Bild ferner Gegenstände vor der Netzhaut.")
calc("Eine Brillenlinse hat eine Brechkraft von 4 dpt. Wie groß ist ihre Brennweite in cm?", "25 cm",
     "f = 1 : D = 1 : 4 dpt = 0,25 m = 25 cm.")
mc("Was passiert mit dem Bild auf der Netzhaut, bevor wir es aufrecht sehen?", ["Das Gehirn dreht das umgekehrte Bild richtig herum.",
   "Die Linse dreht es zweimal.", "Die Pupille dreht es.", "Es wird gar nicht gedreht."], 0,
   "Die Augenlinse erzeugt ein umgekehrtes Bild. Das Gehirn verarbeitet es so, dass wir die Welt aufrecht sehen.")
tf("Ein Diaprojektor oder Beamer erzeugt mit einer Sammellinse ein vergrößertes Bild.", True,
   "Richtig. Das Bild auf der Leinwand ist größer als das Bild im Gerät.")
mc("Wie heißt der Teil des Auges, der die Pupille umgibt und ihre Größe regelt?", ["Regenbogenhaut (Iris)", "Netzhaut", "Hornhaut", "Sehnerv"], 0,
   "Die Iris gibt dem Auge seine Farbe und wirkt wie die Blende einer Kamera.")
mc("Welche Linse ist in der Mitte dünner als am Rand?", ["Zerstreuungslinse", "Sammellinse", "Lupe", "Augenlinse"], 0,
   "Zerstreuungslinsen (konkav) sind innen dünn, Sammellinsen (konvex) innen dick.")

# ------------------------------------------------------------------ Erde und Mond (+1)
more("erde_mond")
mc("Wie lange braucht die Erde für einen Umlauf um die Sonne?", ["etwa 365 Tage", "24 Stunden", "etwa 29 Tage", "etwa 10 Jahre"], 0,
   "Ein Umlauf dauert etwa 365 Tage und 6 Stunden. Daraus ergibt sich alle vier Jahre ein Schalttag.")

# ------------------------------------------------------------------ Energie (+4)
more("energie")
calc("Ein Föhn hat eine Leistung von 1500 W und läuft 20 Minuten. Wie viel Energie braucht er in kWh?", "0,5 kWh",
     "E = P · t = 1,5 kW · 1/3 h = 0,5 kWh.")
mc("Welche Energieumwandlung findet in einer Solarzelle statt?", ["Lichtenergie → elektrische Energie", "elektrische Energie → Licht",
   "Wärme → Bewegungsenergie", "chemische Energie → Wärme"], 0, "Solarzellen auf dem Dach wandeln Sonnenlicht direkt in Strom um.")
tf("Ein Ball, der hochgeworfen wird, hat am höchsten Punkt die meiste Lageenergie.", True,
   "Richtig. Die Bewegungsenergie wurde dort vollständig in Lageenergie umgewandelt. Beim Fallen läuft es umgekehrt.")
mc("Was bedeutet ein Wirkungsgrad von 25 % bei einem Automotor?", ["Nur ein Viertel der Energie des Treibstoffs wird zu Bewegungsenergie.",
   "Der Motor läuft nur ein Viertel der Zeit.", "Das Auto fährt nur 25 km/h.", "Ein Viertel des Benzins verdunstet."], 0,
   "Der Rest wird vor allem als Wärme an die Umgebung abgegeben.")

# ------------------------------------------------------------------ Sonnensystem (+2)
more("sonnensystem")
mc("Welcher Planet hat einen Tag, der länger ist als sein Jahr?", ["Venus", "Mars", "Jupiter", "Erde"], 0,
   "Die Venus dreht sich sehr langsam und rückwärts. Eine Drehung dauert 243 Erdtage, ein Umlauf um die Sonne nur 225.")
mc("Wie viele Planeten hat unser Sonnensystem?", ["8", "9", "7", "12"], 0, "Merkur, Venus, Erde, Mars, Jupiter, Saturn, Uranus und Neptun.")

# ------------------------------------------------------------------ Stromkreis (+5)
more("stromkreis")
mc("Was passiert bei einem Gewitter, wenn ein Blitz entsteht?", ["Zwischen Wolke und Erde gleichen sich große Ladungen aus.",
   "Die Wolke verbrennt.", "Die Sonne spiegelt sich in der Wolke.", "Regentropfen werden heiß."], 0,
   "Ein Blitz ist eine riesige elektrische Entladung. Der Donner entsteht, weil sich die Luft dabei schlagartig ausdehnt.")
tf("Ungleichnamige Ladungen (+ und −) ziehen sich an.", True, "Richtig. Gleichnamige Ladungen stoßen sich ab.")
mc("Warum hat ein Kabel einen Kupferdraht innen und eine Kunststoffhülle außen?", ["Kupfer leitet, Kunststoff isoliert.",
   "Kunststoff leitet besser als Kupfer.", "Die Hülle macht das Kabel schwerer.", "Kupfer ist billiger als Kunststoff."], 0,
   "Die Isolierung schützt vor Stromschlag und Kurzschluss.")
mc("In welche Richtung fließt der Strom nach der technischen Stromrichtung?", ["vom Pluspol zum Minuspol", "vom Minuspol zum Pluspol",
   "im Kreis ohne Richtung", "nur bei Wechselstrom"], 0,
   "Die Elektronen bewegen sich tatsächlich vom Minuspol zum Pluspol. Die technische Stromrichtung wurde festgelegt, bevor man das wusste.")
multi("Welche Geräte nutzen vor allem die Wärmewirkung des Stroms?", ["Wasserkocher", "Toaster", "Föhn", "Taschenrechner"], [0, 1, 2],
      "Im Taschenrechner ist Wärme nur ein unerwünschter Nebeneffekt.")

# ------------------------------------------------------------------ Strom und Spannung (+3)
more("strom_spannung")
calc("Ein Föhn liegt an 230 V und nimmt 1150 W auf. Wie groß ist die Stromstärke in Ampere?", "5 A", "I = P : U = 1150 W : 230 V = 5 A.")
calc("Zwei Widerstände mit je 10 Ω sind in Reihe geschaltet und liegen an 6 V. Wie groß ist die Stromstärke in Ampere?", "0,3 A",
     "R = 10 Ω + 10 Ω = 20 Ω. I = U : R = 6 V : 20 Ω = 0,3 A.")
mc("Eine Batterie hat 9 V. Was gibt die Zahl an?", ["die Spannung, also den Antrieb für den Strom", "die Stromstärke", "den Widerstand",
   "die Lebensdauer in Stunden"], 0, "Die Spannung wird in Volt gemessen. Sie treibt die Elektronen durch den Stromkreis.")

# ------------------------------------------------------------------ Wärme (+2)
more("waerme")
mc("Warum trägt man im Winter mehrere Schichten Kleidung?", ["Die Luft zwischen den Schichten ist ein schlechter Wärmeleiter.",
   "Kleidung erzeugt Wärme.", "Mehr Stoff ist schwerer.", "Die Kälte kann nicht durch Stoff."], 0,
   "Ruhende Luft isoliert gut. Deshalb wärmen auch Daunenjacken und Doppelfenster.")
calc("Wie viel Grad Celsius sind 300 K? Rechne mit 273.", "27 °C", "300 − 273 = 27 °C.")

# ------------------------------------------------------------------ Magnetismus (+4)
more("magnetismus")
mc("Was ist elektromagnetische Induktion?", ["Ein bewegter Magnet in einer Spule erzeugt eine Spannung.", "Ein Magnet wird warm.",
   "Strom macht Eisen schwerer.", "Ein Kompass zeigt nach Süden."], 0,
   "Darauf beruhen Fahrraddynamo und Generator in Kraftwerken.")
mc("Welches Gerät wandelt Bewegungsenergie in elektrische Energie um?", ["Generator", "Elektromotor", "Glühlampe", "Kompass"], 0,
   "Der Generator ist das Gegenstück zum Elektromotor.")
tf("Ein Kompass zeigt in der Nähe eines Magneten nicht mehr zuverlässig nach Norden.", True,
   "Richtig. Das Magnetfeld des Magneten überlagert das schwache Erdmagnetfeld.")
mc("Wozu dient ein Transformator?", ["um Wechselspannungen herauf- oder herabzusetzen", "um Gleichstrom zu speichern", "um Licht zu erzeugen",
   "um Wasser zu erwärmen"], 0, "Ein Ladegerät setzt zum Beispiel die 230 V der Steckdose auf wenige Volt herab.")


# ================================================================== Lernorbit 0.1.13: Wärmelehre in drei weiteren Themen
topic("temperatur")
mc("Mit welchem Gerät misst man die Temperatur?", ["Thermometer", "Barometer", "Tachometer", "Kompass"], 0,
   "Das Thermometer misst die Temperatur. Ein Barometer misst den Luftdruck, ein Tachometer die Geschwindigkeit.")
mc("Welche beiden Fixpunkte legte Anders Celsius für seine Skala fest?",
   ["Gefrierpunkt (0 °C) und Siedepunkt (100 °C) von Wasser", "Körpertemperatur und Zimmertemperatur",
    "den absoluten Nullpunkt und 100 °C", "die Temperatur im Sommer und im Winter"], 0,
   "Celsius teilte den Abstand zwischen gefrierendem und siedendem Wasser (bei normalem Luftdruck) in 100 gleiche Teile.")
mc("Wie funktioniert ein Flüssigkeitsthermometer?",
   ["Die Flüssigkeit dehnt sich beim Erwärmen aus und steigt im dünnen Röhrchen nach oben.",
    "Die Flüssigkeit wird beim Erwärmen dunkler.", "Die Flüssigkeit verdampft und drückt einen Zeiger.",
    "Ein Magnet zieht die Flüssigkeit nach oben."], 0,
   "Wird es wärmer, braucht die Flüssigkeit mehr Platz. Sie kann nur im Röhrchen nach oben ausweichen.")
tf("Ein Thermometer zeigt die richtige Temperatur sofort an, auch wenn man es nur ganz kurz eintaucht.", False,
   "Falsch. Das Thermometer muss erst die Temperatur des Stoffes annehmen (Temperaturausgleich). Deshalb wartet man, bis die Anzeige stillsteht.")
calc("Wie viel Kelvin sind 37 °C? Rechne mit 273.", "310 K", "37 + 273 = 310 K.", "Zur Celsius-Temperatur 273 addieren.")
calc("Wie viel Grad Celsius sind 290 K? Rechne mit 273.", "17 °C", "290 − 273 = 17 °C.", "Von der Kelvin-Temperatur 273 abziehen.")
calc("Morgens sind es 4 °C, mittags 17 °C. Um wie viel Kelvin ist die Temperatur gestiegen?", "13 K",
     "17 − 4 = 13. Ein Unterschied von 13 °C ist genau ein Unterschied von 13 K.")
calc("Die Temperatur sinkt von 5 °C auf −3 °C. Um wie viel Kelvin ist sie gesunken?", "8 K",
     "Von 5 °C bis 0 °C sind es 5 K, von 0 °C bis −3 °C noch einmal 3 K. Zusammen 8 K.")
mc("Warum ist das Röhrchen eines Thermometers sehr dünn?",
   ["Damit schon eine kleine Ausdehnung der Flüssigkeit gut sichtbar wird.", "Damit das Thermometer leichter ist.",
    "Damit die Flüssigkeit nicht verdunstet.", "Damit es nicht zerbricht."], 0,
   "Je dünner das Röhrchen, desto weiter steigt die Flüssigkeit bei derselben Ausdehnung. So kann man genauer ablesen.")
mc("Welche Flüssigkeit steckt heute meist in Thermometern für den Haushalt?",
   ["gefärbter Alkohol", "Wasser", "Milch", "Speiseöl"], 0,
   "Gefärbter Alkohol ist gut zu sehen und gefriert erst weit unter 0 °C. Das giftige Quecksilber wird kaum noch verwendet.")
tf("Wasser eignet sich schlecht als Thermometerflüssigkeit, weil es schon bei 0 °C gefriert und sich nicht gleichmäßig ausdehnt.", True,
   "Richtig. Unter 4 °C dehnt sich Wasser beim Abkühlen sogar wieder aus (Anomalie). Die Anzeige wäre falsch.")
mc("Wie liest man ein Flüssigkeitsthermometer richtig ab?",
   ["Die Augen sind auf Höhe der Flüssigkeitssäule, man schaut gerade darauf.", "von schräg oben",
    "von schräg unten", "mit geschlossenen Augen"], 0,
   "Schaut man schräg auf die Skala, liest man einen zu hohen oder zu niedrigen Wert ab (Ablesefehler).")
match("Ordne jedem Thermometer zu, wofür man es benutzt.",
      [["Fieberthermometer", "Körpertemperatur messen"], ["Außenthermometer", "Lufttemperatur draußen messen"],
       ["Bratenthermometer", "Temperatur im Inneren von Fleisch messen"],
       ["Infrarot-Thermometer", "berührungslos über die Wärmestrahlung messen"]],
      "Jedes Thermometer hat einen passenden Messbereich und eine passende Bauform.")
cloze("Wasser gefriert bei ___ °C und siedet bei ___ °C (bei normalem Luftdruck).", [["0"], ["100"]],
      "Diese beiden Temperaturen sind die Fixpunkte der Celsius-Skala.")
order("Ordne nach der Temperatur, das Kälteste zuerst.",
      ["absoluter Nullpunkt", "gefrierendes Wasser", "Körpertemperatur des Menschen", "siedendes Wasser"],
      "−273 °C, 0 °C, etwa 37 °C, 100 °C.")
mc("Was passiert, wenn ein warmer und ein kalter Körper sich berühren?",
   ["Der warme kühlt ab, der kalte erwärmt sich, bis beide gleich warm sind.", "Beide werden wärmer.",
    "Beide werden kälter.", "Nichts, jeder behält seine Temperatur."], 0,
   "Das nennt man Temperaturausgleich. Wärme fließt immer vom wärmeren zum kälteren Körper.")
tf("Hält man eine Hand aus kaltem und eine aus warmem Wasser in lauwarmes Wasser, fühlt es sich für beide Hände gleich warm an.", False,
   "Falsch. Für die kalte Hand fühlt es sich warm an, für die warme Hand kühl. Unser Temperatursinn täuscht.")
mc("Warum misst man die Temperatur mit einem Thermometer und nicht mit der Hand?",
   ["Unser Temperaturempfinden ist ungenau und lässt sich täuschen.", "Weil die Hand zu klein ist.",
    "Weil man sich sonst immer verbrennt.", "Weil die Hand keine Temperatur spürt."], 0,
   "Die Haut spürt nur, ob etwas wärmer oder kälter ist als sie selbst. Einen genauen Wert liefert nur ein Messgerät.")
short("Wie heißt die Temperatureinheit, deren Skala beim absoluten Nullpunkt mit 0 beginnt?", ["Kelvin", "K"],
      "Die Kelvin-Skala beginnt bei −273 °C. Ein Schritt von 1 K ist genauso groß wie 1 °C.")
mc("Wie misst ein Infrarot-Thermometer die Temperatur?",
   ["Es empfängt die Wärmestrahlung des Körpers, ohne ihn zu berühren.", "Es wird in den Körper gesteckt.",
    "Es wiegt den Körper.", "Es misst den Luftdruck."], 0,
   "Jeder Körper sendet Wärmestrahlung aus, und zwar umso mehr, je wärmer er ist.")
multi("Welche Aussagen über die Kelvin-Skala stimmen?",
      ["Sie beginnt beim absoluten Nullpunkt.", "Ein Unterschied von 1 °C ist ein Unterschied von 1 K.",
       "Es gibt keine negativen Kelvin-Werte.", "0 K ist der Gefrierpunkt von Wasser."], [0, 1, 2],
      "Wasser gefriert bei 273 K. Kälter als 0 K geht es nicht, deshalb gibt es keine negativen Kelvin-Werte.")
mc("Das Fieberthermometer zeigt 39 °C. Normal sind etwa 37 °C. Wie viel höher ist die Temperatur?", ["2 K", "39 K", "37 K", "76 K"], 0,
   "39 − 37 = 2. Der Unterschied beträgt 2 °C, also 2 K.")
tf("Die Temperatur gibt an, wie schnell sich die Teilchen eines Körpers im Mittel bewegen.", True,
   "Richtig. Je höher die Temperatur, desto schneller bewegen sich die Teilchen.")
mc("Was zeigt ein Thermometer an, das man in die Sonne legt?",
   ["einen zu hohen Wert, weil es selbst von der Sonne erwärmt wird", "genau die Lufttemperatur",
    "einen zu niedrigen Wert", "gar nichts"], 0,
   "Die Lufttemperatur misst man im Schatten. In der Sonne nimmt das Thermometer Wärmestrahlung auf.")

topic("ausdehnung")
mc("Was passiert mit einem Metallstab, wenn man ihn erwärmt?", ["Er wird ein wenig länger.", "Er wird kürzer.",
   "Er bleibt genau gleich lang.", "Er wird leichter."], 0,
   "Fast alle Körper dehnen sich beim Erwärmen aus. Bei Metallen ist das gut messbar.")
tf("Beim Abkühlen zieht sich ein Metallstab wieder zusammen.", True,
   "Richtig. Kühlt er auf die alte Temperatur ab, hat er wieder seine alte Länge.")
mc("Warum dehnen sich Körper beim Erwärmen aus?", ["Die Teilchen bewegen sich stärker und brauchen mehr Platz.",
   "Es kommen neue Teilchen hinzu.", "Die Teilchen werden selbst größer.", "Die Luft drückt sie auseinander."], 0,
   "Die Teilchen werden nicht größer und es werden nicht mehr. Sie schwingen nur heftiger und halten mehr Abstand.")
mc("Was ist ein Bimetallstreifen?", ["zwei fest verbundene Streifen aus verschiedenen Metallen",
   "ein Streifen aus zwei Lagen Papier", "ein Magnet mit zwei Polen", "ein Thermometer mit zwei Skalen"], 0,
   "Die beiden Metalle dehnen sich bei Erwärmung unterschiedlich stark aus. Deshalb biegt sich der Streifen.")
mc("Ein Bimetallstreifen wird erwärmt. Wohin biegt er sich?", ["zur Seite des Metalls, das sich weniger ausdehnt",
   "zur Seite des Metalls, das sich stärker ausdehnt", "gar nicht", "immer nach unten"], 0,
   "Das Metall, das sich stärker ausdehnt, wird länger und liegt außen in der Kurve.")
multi("Wo werden Bimetallstreifen genutzt?", ["Thermostat im Bügeleisen", "Abschaltung im Wasserkocher",
      "Zeigerthermometer", "Lineal"], [0, 1, 2],
      "Der Streifen biegt sich bei einer bestimmten Temperatur so weit, dass er einen Kontakt öffnet oder einen Zeiger bewegt.")
mc("Warum hängen Stromleitungen im Sommer stärker durch als im Winter?", ["Die Drähte dehnen sich in der Wärme aus.",
   "Im Sommer fließt mehr Strom.", "Die Vögel sitzen im Sommer öfter darauf.", "Der Wind ist im Sommer stärker."], 0,
   "Die Leitungen werden in der Wärme länger. Im Winter ziehen sie sich zusammen und hängen straffer.")
mc("Warum hatten Eisenbahnschienen früher kleine Lücken zwischen den Stücken?",
   ["Damit sich die Schienen im Sommer ausdehnen können, ohne sich zu verbiegen.", "Damit es beim Fahren klackert.",
    "Um Material zu sparen.", "Damit Regenwasser abläuft."], 0,
   "Ohne Lücken könnten sich die Schienen bei Hitze verbiegen. Heute werden sie unter Spannung verlegt und verschweißt.")
order("Alle Stoffe werden gleich stark erwärmt. Ordne nach der Ausdehnung, die schwächste zuerst.",
      ["Eisenstab (fest)", "Alkohol (flüssig)", "Luft (gasförmig)"],
      "Feste Körper dehnen sich am wenigsten aus, Flüssigkeiten mehr, Gase am meisten.")
tf("Gase dehnen sich beim Erwärmen stärker aus als feste Körper.", True,
   "Richtig. Die Teilchen eines Gases sind kaum aneinander gebunden und brauchen bei Erwärmung viel mehr Platz.")
mc("Ein Luftballon kommt aus der Kälte in ein warmes Zimmer. Was passiert?", ["Er wird etwas größer.", "Er wird kleiner.",
   "Er platzt sofort.", "Nichts."], 0, "Die Luft im Ballon erwärmt sich und dehnt sich aus.")
mc("Warum füllt man Getränkeflaschen nicht ganz bis zum Rand?", ["Die Flüssigkeit dehnt sich bei Wärme aus und braucht Platz.",
   "Damit man sie besser schütteln kann.", "Um Getränk zu sparen.", "Weil die Maschine es nicht schafft."], 0,
   "Ohne Luftraum könnte der Druck bei Wärme so groß werden, dass die Flasche undicht wird oder platzt.")
mc("Warum platzt eine volle, verschlossene Glasflasche mit Wasser im Gefrierfach?", ["Wasser dehnt sich beim Gefrieren aus.",
   "Glas zieht sich in der Kälte stark zusammen.", "Das Wasser fängt an zu kochen.", "Die Kälte macht Glas weich."], 0,
   "Das ist die Anomalie des Wassers: Eis braucht mehr Platz als flüssiges Wasser.")
tf("Wasser zieht sich beim Gefrieren zusammen, so wie fast alle anderen Stoffe.", False,
   "Falsch. Wasser dehnt sich beim Gefrieren aus. Deshalb schwimmt Eis auf dem Wasser.")
mc("Bei welcher Temperatur hat Wasser die größte Dichte?", ["4 °C", "0 °C", "100 °C", "−4 °C"], 0,
   "Bei 4 °C nimmt Wasser den kleinsten Raum ein. Deshalb ist es am Grund eines zugefrorenen Sees 4 °C warm.")
mc("Ein Metalldeckel sitzt fest auf einem Glas. Warum hilft es, den Deckel unter heißes Wasser zu halten?",
   ["Das Metall dehnt sich stärker aus als das Glas, der Deckel sitzt lockerer.", "Das heiße Wasser macht den Deckel glatt.",
    "Das Glas schrumpft im heißen Wasser.", "Es hilft gar nicht."], 0,
   "Metall dehnt sich bei Erwärmung deutlich stärker aus als Glas.")
calc("Ein Stahlstab ist 1 m lang. Je Kelvin Erwärmung wird er um 0,012 mm länger. Um wie viel mm wird er bei einer Erwärmung um 50 K länger?",
     "0,6 mm", "50 · 0,012 mm = 0,6 mm.", "Multipliziere die Verlängerung je Kelvin mit der Temperaturänderung.")
calc("Eine Stahlbrücke ist 100 m lang. Stahl wird je Meter und je Kelvin um 0,012 mm länger. Um wie viel mm dehnt sie sich aus, wenn sie sich um 40 K erwärmt?",
     "48 mm", "100 · 40 · 0,012 mm = 48 mm. Fast 5 cm, dafür braucht die Brücke Dehnungsfugen.",
     "Rechne Länge in m mal Temperaturänderung mal 0,012 mm.")
calc("Eine Aluminiumstange ist 2 m lang. Aluminium wird je Meter und je Kelvin um 0,024 mm länger. Um wie viel mm wird die Stange bei 10 K Erwärmung länger?",
     "0,48 mm", "2 · 10 · 0,024 mm = 0,48 mm.")
mc("Versuch: Ein Metallrohr liegt an einem Ende fest, das andere Ende liegt auf einer Nadel mit Zeiger. Was passiert beim Erhitzen des Rohres?",
   ["Das Rohr wird länger, rollt die Nadel ein Stück und der Zeiger dreht sich.", "Der Zeiger bleibt stehen.",
    "Das Rohr wird kürzer.", "Das Rohr schmilzt sofort."], 0,
   "So macht man die winzige Verlängerung des Metalls sichtbar. Beim Abkühlen dreht sich der Zeiger zurück.")
mc("Kugel-Ring-Versuch: Die kalte Metallkugel passt genau durch den Ring. Was passiert, wenn man nur die Kugel stark erhitzt?",
   ["Sie passt nicht mehr durch den Ring.", "Sie fällt noch leichter hindurch.", "Sie wird leichter.", "Der Ring wird größer."], 0,
   "Die erhitzte Kugel dehnt sich aus und ist nun zu groß. Kühlt sie ab, passt sie wieder hindurch.")
cloze("Beim Erwärmen ___ sich die meisten Körper aus, beim Abkühlen ziehen sie sich wieder ___.", [["dehnen"], ["zusammen"]],
      "Diese Längen- und Volumenänderung ist bei Gasen am größten, bei festen Körpern am kleinsten.")
match("Ordne jedem Beispiel zu, wie man mit der Ausdehnung umgeht.",
      [["Brücke", "Dehnungsfuge"], ["Bügeleisen", "Bimetall-Schalter"], ["Heizungsanlage", "Ausdehnungsgefäß"],
       ["Stromleitung", "lässt man durchhängen"]],
      "Wo sich Bauteile ausdehnen, muss man ihnen Platz geben oder die Ausdehnung gezielt nutzen.")
tf("Verschiedene Metalle dehnen sich bei gleicher Erwärmung gleich stark aus.", False,
   "Falsch. Aluminium dehnt sich zum Beispiel etwa doppelt so stark aus wie Stahl. Darauf beruht der Bimetallstreifen.")

topic("waermeuebertragung")
mc("Welche drei Arten der Wärmeübertragung gibt es?", ["Wärmeleitung, Wärmeströmung, Wärmestrahlung",
   "Wärmeleitung, Wärmedruck, Wärmefarbe", "Schmelzen, Sieden, Verdampfen", "Reibung, Kraft, Druck"], 0,
   "Leitung, Strömung und Strahlung. Oft wirken mehrere gleichzeitig.")
mc("Welche Art der Wärmeübertragung braucht keinen Stoff?", ["Wärmestrahlung", "Wärmeleitung", "Wärmeströmung", "keine"], 0,
   "Strahlung gelangt auch durch den leeren Weltraum. So wärmt uns die Sonne.")
mc("Was passiert bei der Wärmeleitung?", ["Die Wärme wird von Teilchen zu Teilchen weitergegeben, der Stoff bleibt an seinem Platz.",
   "Der warme Stoff fließt davon.", "Die Wärme springt durch die Luft.", "Der Stoff wird schwerer."], 0,
   "Die schnellen Teilchen stoßen ihre Nachbarn an. So wandert die Wärme durch den Körper.")
mc("Was passiert bei der Wärmeströmung?", ["Ein erwärmtes Gas oder eine Flüssigkeit bewegt sich und nimmt die Wärme mit.",
   "Die Wärme wird ohne Stoff übertragen.", "Ein fester Körper fließt.", "Die Teilchen bleiben still stehen."], 0,
   "Strömung gibt es nur in Flüssigkeiten und Gasen, weil sich nur deren Teilchen frei bewegen können.")
multi("Welche Stoffe sind gute Wärmeleiter?", ["Kupfer", "Aluminium", "Silber", "Styropor"], [0, 1, 2],
      "Metalle leiten Wärme gut. Styropor ist ein Dämmstoff.")
multi("Welche Stoffe leiten Wärme schlecht?", ["Luft", "Styropor", "Holz", "Kupfer"], [0, 1, 2],
      "Schlechte Wärmeleiter nutzt man zur Wärmedämmung. Kupfer ist einer der besten Wärmeleiter.")
tf("Metalle sind gute Wärmeleiter.", True, "Richtig. Darum sind Kochtöpfe aus Metall.")
mc("Ein Metallgeländer und ein Holzgeländer sind beide 10 °C warm. Warum fühlt sich das Metall kälter an?",
   ["Metall leitet die Wärme schneller von der Hand weg.", "Das Metall ist in Wirklichkeit kälter.",
    "Holz erzeugt Wärme.", "Metall ist schwerer."], 0,
   "Beide haben dieselbe Temperatur. Die Hand verliert am Metall aber viel schneller Wärme, das fühlt sich kalt an.")
mc("Warum sind Topfgriffe oft aus Kunststoff oder Holz?", ["Diese Stoffe leiten Wärme schlecht, man verbrennt sich nicht.",
   "Weil sie billiger als Metall sind.", "Weil sie schöner aussehen.", "Damit der Topf leichter wird."], 0,
   "Ein schlechter Wärmeleiter lässt die Hitze vom Topf kaum bis zur Hand durch.")
mc("Wie wird mit einem Heizkörper die Luft im ganzen Zimmer warm?",
   ["Warme Luft steigt auf, kühlere Luft strömt nach, es entsteht eine Luftwalze.", "Die Wärme springt von Wand zu Wand.",
    "Nur durch Wärmeleitung im Fußboden.", "Der Heizkörper bläst die Luft mit einem Motor."], 0,
   "Das ist Wärmeströmung. Darum hängen Heizkörper meist unten an der Wand.")
mc("Warum steigt warme Luft nach oben?", ["Sie hat eine geringere Dichte als kalte Luft.", "Sie ist schwerer.",
   "Der Wind treibt sie nach oben.", "Sie wird von der Decke angezogen."], 0,
   "Warme Luft dehnt sich aus. Bei gleicher Menge braucht sie mehr Platz und ist deshalb leichter als die kalte Luft daneben.")
mc("Warum ist es im Sommer in einem schwarzen Auto heißer als in einem weißen?",
   ["Dunkle Flächen nehmen mehr Wärmestrahlung auf.", "Schwarze Autos fahren schneller.",
    "Weiße Autos haben eine Klimaanlage.", "Schwarzer Lack ist dicker."], 0,
   "Helle Flächen werfen einen großen Teil der Strahlung zurück, dunkle nehmen sie auf.")
tf("Helle, glänzende Flächen werfen Wärmestrahlung gut zurück.", True,
   "Richtig. Deshalb haben Rettungsdecken eine glänzende Seite.")
match("Ordne jedem Beispiel die Art der Wärmeübertragung zu.",
      [["Die Herdplatte erwärmt den Topfboden.", "Wärmeleitung"], ["Warmes Wasser steigt im Topf nach oben.", "Wärmeströmung"],
       ["Am Lagerfeuer wird das Gesicht warm.", "Wärmestrahlung"]],
      "Leitung durch den Stoff, Strömung mit dem Stoff, Strahlung ohne Stoff.")
mc("Was bedeutet Wärmedämmung?", ["Man verringert die Wärmeübertragung, zum Beispiel mit Dämmstoffen an Hauswänden.",
   "Man macht ein Haus heller.", "Man heizt stärker.", "Man öffnet die Fenster."], 0,
   "Gute Dämmung hält im Winter die Wärme im Haus und im Sommer draußen. Das spart Energie.")
mc("Warum haben moderne Fenster zwei oder drei Glasscheiben?", ["Die Luft- oder Gasschicht dazwischen dämmt.",
   "Damit sie nicht zerbrechen.", "Damit mehr Licht hineinkommt.", "Damit man nicht hindurchsehen kann."], 0,
   "Ruhende Gase leiten Wärme sehr schlecht.")
mc("Warum plustern sich Vögel im Winter auf?", ["Die Luft zwischen den Federn dämmt und hält warm.",
   "Damit sie größer aussehen.", "Damit sie besser fliegen.", "Weil ihnen die Federn ausfallen."], 0,
   "Zwischen den Federn ist ruhende Luft eingeschlossen, ein schlechter Wärmeleiter.")
mc("Leidenfrost-Effekt: Ein Wassertropfen tanzt auf einer sehr heißen Herdplatte lange herum. Warum verdampft er nicht sofort?",
   ["Unter dem Tropfen bildet sich eine Dampfschicht, die Wärme schlecht leitet.", "Die Herdplatte ist in Wirklichkeit kalt.",
    "Wasser kann nicht verdampfen.", "Der Tropfen ist magnetisch."], 0,
   "Die Unterseite des Tropfens verdampft sofort. Das Dampfpolster trägt den Tropfen und schützt ihn vor der Hitze.")
tf("Beim Leidenfrost-Effekt hält ein Tropfen auf einer sehr heißen Platte länger durch als auf einer nur mäßig heißen.", True,
   "Richtig. Auf der mäßig heißen Platte berührt der Tropfen das Metall und verdampft schnell. Auf der sehr heißen schützt ihn das Dampfpolster.")
mc("Warum ist Styropor ein guter Dämmstoff?", ["Es enthält sehr viele kleine eingeschlossene Luftbläschen.",
   "Es ist weiß.", "Es ist besonders schwer.", "Es erzeugt selbst Wärme."], 0,
   "Die Luft in den Bläschen kann nicht strömen und leitet Wärme schlecht.")
order("Ordne nach der Wärmeleitung, den besten Wärmeleiter zuerst.", ["Kupfer", "Eisen", "Glas", "Luft"],
      "Metalle leiten am besten, Kupfer besser als Eisen. Glas leitet schlecht, ruhende Luft noch schlechter.")
mc("Wie gelangt die Wärme der Sonne zur Erde?", ["durch Wärmestrahlung durch den leeren Weltraum", "durch Wärmeleitung",
   "durch Wärmeströmung der Luft im Weltall", "gar nicht, die Erde wärmt sich selbst"], 0,
   "Zwischen Sonne und Erde ist fast kein Stoff. Nur Strahlung kann diesen Weg nehmen.")
cloze("Bei der ___ wird die Wärme von Teilchen zu Teilchen weitergegeben. Bei der ___ bewegt sich der erwärmte Stoff mit.",
      [["Wärmeleitung", "Waermeleitung", "Leitung"], ["Wärmeströmung", "Waermestroemung", "Strömung", "Konvektion"]],
      "Leitung geht auch in festen Körpern, Strömung nur in Flüssigkeiten und Gasen.")
tf("Im luftleeren Weltraum kann Wärme nur durch Strahlung übertragen werden.", True,
   "Richtig. Für Leitung und Strömung braucht man einen Stoff.")


# ------------------------------------------------------------------ 0.1.13: je Thema 48 Aufgaben (Fabi)
more("temperatur")
mc("Welches Formelzeichen hat die Temperatur in Grad Celsius?", ["ϑ (Theta)", "T", "v", "m"], 0,
   "Die Celsius-Temperatur heißt ϑ (griechisch Theta), die Kelvin-Temperatur T.")
mc("Welches Zeichen hat die Einheit Kelvin?", ["K", "°K", "Kv", "°C"], 0, "Man schreibt nur K, ohne Gradzeichen: 300 K.")
calc("Wie viel Kelvin sind 0 °C? Rechne mit 273.", "273 K", "0 + 273 = 273 K.")
calc("Wie viel Kelvin sind 100 °C? Rechne mit 273.", "373 K", "100 + 273 = 373 K.")
calc("Wie viel Grad Celsius sind 323 K? Rechne mit 273.", "50 °C", "323 − 273 = 50 °C.")
calc("Wasser im Topf wird von 18 °C bis zum Sieden bei 100 °C erhitzt. Um wie viel Kelvin steigt die Temperatur?", "82 K", "100 − 18 = 82 K.")
calc("Nachts waren es −7 °C, am Tag 6 °C. Wie groß ist der Temperaturunterschied in Kelvin?", "13 K",
     "Von −7 °C bis 0 °C sind es 7 K, von 0 °C bis 6 °C noch 6 K. Zusammen 13 K.")
mc("Welche Körpertemperatur hat ein gesunder Mensch ungefähr?", ["37 °C", "25 °C", "42 °C", "30 °C"], 0,
   "Ab etwa 38 °C spricht man von erhöhter Temperatur, ab etwa 38,5 °C von Fieber.")
mc("Welche Temperatur hat ein Wohnzimmer ungefähr?", ["etwa 20 °C", "etwa 5 °C", "etwa 37 °C", "etwa 60 °C"], 0,
   "Zimmertemperatur liegt meist zwischen 19 °C und 22 °C.")
mc("Welchen Messbereich hat ein Fieberthermometer ungefähr?", ["etwa 35 °C bis 42 °C", "−50 °C bis 50 °C", "0 °C bis 300 °C", "100 °C bis 200 °C"], 0,
   "Es misst nur den Bereich, der für die Körpertemperatur wichtig ist, dafür sehr genau.")
tf("Mit einem Fieberthermometer kann man die Temperatur von kochendem Wasser messen.", False,
   "Falsch. 100 °C liegen weit außerhalb seines Messbereichs. Das Thermometer kann kaputtgehen.")
mc("Warum soll man ein Thermometer nur innerhalb seines Messbereichs benutzen?", ["Sonst zeigt es falsch an oder geht kaputt.",
   "Weil es sonst die Farbe wechselt.", "Weil es sonst schwerer wird.", "Das ist egal."], 0,
   "Jedes Thermometer ist nur für einen bestimmten Bereich gebaut.")
mc("Nach wem ist die Einheit Kelvin benannt?", ["nach William Thomson, Lord Kelvin", "nach Anders Celsius", "nach Isaac Newton", "nach einem Fluss"], 0,
   "Lord Kelvin war ein britischer Physiker des 19. Jahrhunderts.")
mc("In welchem Land gibt man Temperaturen im Alltag meist in Grad Fahrenheit an?", ["USA", "Deutschland", "Frankreich", "Japan"], 0,
   "In den USA sind 32 °F der Gefrierpunkt und 212 °F der Siedepunkt von Wasser.")
tf("0 °C bedeutet, dass ein Körper gar keine Temperatur hat.", False,
   "Falsch. 0 °C ist nur der Gefrierpunkt von Wasser. Es gibt viel tiefere Temperaturen.")
mc("Ein heißer Tee kühlt im Zimmer ab. Wie sieht die Temperaturkurve aus?",
   ["Erst sinkt die Temperatur schnell, dann immer langsamer bis zur Zimmertemperatur.", "Sie sinkt immer gleich schnell bis 0 °C.",
    "Sie steigt erst und fällt dann.", "Sie bleibt gleich."], 0,
   "Je größer der Unterschied zur Umgebung, desto schneller kühlt der Tee ab. Kälter als das Zimmer wird er nicht.")
mc("Womit misst ein Digitalthermometer?", ["mit einem elektrischen Bauteil, dessen Widerstand sich mit der Temperatur ändert",
   "mit einer Flüssigkeitssäule", "mit einem Magneten", "mit einer Feder"], 0,
   "Der Temperatursensor ändert seine elektrischen Eigenschaften. Ein Chip rechnet das in eine Temperatur um.")
match("Ordne jeder Sache eine passende Temperatur zu.",
      [["Oberfläche der Sonne", "etwa 5500 °C"], ["kochendes Wasser", "100 °C"], ["menschlicher Körper", "etwa 37 °C"],
       ["Gefrierfach", "etwa −18 °C"]], "Temperaturen in Natur und Technik reichen über einen riesigen Bereich.")
order("Bringe die Schritte beim Messen mit einem Thermometer in die richtige Reihenfolge.",
      ["Messbereich prüfen", "Thermometer eintauchen", "warten, bis die Anzeige stillsteht", "auf Augenhöhe ablesen"],
      "Wer zu früh oder schräg abliest, macht einen Messfehler.")
cloze("Celsius teilte den Abstand zwischen Gefrier- und Siedepunkt des Wassers in ___ gleiche Teile. Einen Teil nennt man ein ___.",
      [["100", "hundert"], ["Grad", "Grad Celsius"]], "Deshalb heißt die Einheit Grad Celsius.")
tf("Temperaturunterschiede gibt man in der Physik in Kelvin an.", True,
   "Richtig. Ein Unterschied von 5 °C ist ein Unterschied von 5 K.")
mc("Welche Temperatur hat eine Mischung aus Eis und Wasser?", ["0 °C", "4 °C", "−10 °C", "20 °C"], 0,
   "Solange noch Eis da ist und noch Wasser, bleibt die Mischung bei 0 °C.")
mc("Warum hängt man ein Außenthermometer an die Nordseite des Hauses?", ["Damit die Sonne es nicht bescheint und erwärmt.",
   "Weil es dort windstill ist.", "Weil es dort schöner aussieht.", "Weil man es von dort besser sieht."], 0,
   "Die Lufttemperatur wird im Schatten gemessen.")
calc("Die Flüssigkeit in einem Thermometer steigt je Kelvin um 2 mm. Um wie viel mm steigt sie, wenn es von 20 °C auf 25 °C wärmer wird?",
     "10 mm", "25 − 20 = 5 K. 5 · 2 mm = 10 mm.")

more("ausdehnung")
mc("Warum knacken Heizungsrohre beim Aufheizen manchmal?", ["Sie dehnen sich aus und reiben an ihren Halterungen.",
   "Das Wasser darin friert.", "Es sind Tiere in der Leitung.", "Sie werden kürzer."], 0,
   "Die Rohre werden beim Erwärmen länger und rutschen ruckartig in den Halterungen.")
mc("Warum sind Betonplatten auf Gehwegen durch Fugen getrennt?", ["Damit sie sich bei Hitze ausdehnen können, ohne zu brechen.",
   "Damit Gras wachsen kann.", "Damit man die Platten zählen kann.", "Um Beton zu sparen."], 0,
   "Ohne Fugen würden die Platten im Sommer gegeneinander drücken und reißen.")
tf("Ein Körper wird beim Erwärmen schwerer.", False, "Falsch. Seine Masse bleibt gleich. Nur das Volumen wird etwas größer.")
mc("Eine Eisenkugel wird erwärmt. Was ändert sich NICHT?", ["ihre Masse", "ihr Volumen", "ihr Durchmesser", "ihre Temperatur"], 0,
   "Es kommen keine Teilchen hinzu, deshalb bleibt die Masse gleich.")
mc("Was passiert mit der Dichte eines Körpers, wenn er sich beim Erwärmen ausdehnt?", ["Sie wird kleiner.", "Sie wird größer.",
   "Sie bleibt gleich.", "Sie wird null."], 0, "Dichte = Masse : Volumen. Gleiche Masse, größeres Volumen, also kleinere Dichte.")
mc("Ein Kolbenprober enthält Luft und ist verschlossen. Man erwärmt ihn. Was passiert mit dem Kolben?",
   ["Er wird ein Stück herausgeschoben.", "Er wird hineingezogen.", "Er bewegt sich nicht.", "Er schmilzt."], 0,
   "Die Luft dehnt sich aus und drückt den Kolben nach außen.")
mc("Ein Glaskolben mit Luft steckt mit einem Röhrchen im Wasser. Legt man die warme Hand auf den Kolben, steigen Blasen auf. Warum?",
   ["Die Luft im Kolben wird erwärmt, dehnt sich aus und entweicht.", "Die Hand macht das Wasser warm.", "Das Glas wird weich.",
    "Die Hand drückt den Kolben zusammen."], 0, "Schon die Handwärme reicht, damit sich Luft merklich ausdehnt.")
mc("Wozu hat eine Heizungsanlage ein Ausdehnungsgefäß?", ["Das Heizungswasser dehnt sich beim Erwärmen aus und braucht dort Platz.",
   "Um Wasser zu sparen.", "Um das Wasser zu färben.", "Damit die Heizung leiser ist."], 0,
   "Ohne Ausdehnungsgefäß würde der Druck in den Rohren gefährlich steigen.")
mc("Warum kann ein dickes Glas springen, wenn man plötzlich kochendes Wasser hineingießt?",
   ["Innen dehnt es sich schneller aus als außen, dadurch entstehen Spannungen.", "Weil kochendes Wasser schwer ist.",
    "Weil Glas Wasser aufsaugt.", "Weil das Wasser gefriert."], 0,
   "Glas leitet Wärme schlecht. Die Innenseite ist schon heiß und groß, die Außenseite noch kalt.")
tf("Laborglas dehnt sich bei Erwärmung nur wenig aus und springt deshalb seltener.", True,
   "Richtig. Darum nimmt man im Labor besonderes Glas für Bechergläser und Reagenzgläser.")
mc("Wie nennt man die Längenänderung eines Körpers beim Erwärmen?", ["Längenausdehnung", "Verdunstung", "Wärmestrahlung", "Schmelzen"], 0,
   "Bei Stäben, Drähten und Schienen ist vor allem die Längenausdehnung wichtig.")
calc("Ein Kupferdraht ist 10 m lang. Kupfer wird je Meter und je Kelvin um 0,017 mm länger. Um wie viel mm wird der Draht bei 20 K Erwärmung länger?",
     "3,4 mm", "10 · 20 · 0,017 mm = 3,4 mm.")
calc("Eine Stahlschiene ist 30 m lang (0,012 mm je Meter und Kelvin). Sie erwärmt sich von −10 °C auf 30 °C. Um wie viel mm wird sie länger?",
     "14,4 mm", "Temperaturänderung: 40 K. 30 · 40 · 0,012 mm = 14,4 mm.", "Erst den Temperaturunterschied bestimmen.")
calc("Ein 1 m langer Stab wird bei 50 K Erwärmung um 0,6 mm länger. Um wie viel mm wird er je Kelvin länger?", "0,012 mm",
     "0,6 mm : 50 = 0,012 mm. Das ist der Wert für Stahl.")
mc("Was macht ein Bimetallstreifen, wenn er wieder abkühlt?", ["Er biegt sich in die andere Richtung zurück.", "Er bleibt gebogen.",
   "Er bricht.", "Er wird magnetisch."], 0, "Beim Abkühlen zieht sich das stärker ausdehnende Metall auch stärker zusammen.")
mc("Wie schaltet ein Bimetall-Thermostat ein Bügeleisen ab?", ["Der Streifen biegt sich bei Hitze, öffnet einen Kontakt und unterbricht den Strom.",
   "Er schmilzt durch.", "Er misst die Uhrzeit.", "Er bläst kalte Luft."], 0,
   "Kühlt das Bügeleisen ab, biegt sich der Streifen zurück und schließt den Kontakt wieder.")
tf("Ein Streifen aus zwei Lagen desselben Metalls würde sich beim Erwärmen biegen.", False,
   "Falsch. Beide Lagen dehnen sich gleich stark aus. Der Streifen wird nur länger.")
mc("Warum schwimmt Eis auf Wasser?", ["Eis hat eine geringere Dichte als Wasser.", "Eis ist schwerer als Wasser.",
   "Im Eis sind Luftblasen aus dem Kühlschrank.", "Eis ist magnetisch."], 0,
   "Wasser dehnt sich beim Gefrieren aus. Eis hat daher eine kleinere Dichte und schwimmt.")
mc("Wo ist das Wasser eines zugefrorenen Sees im Winter am wärmsten?", ["am Grund, mit etwa 4 °C", "direkt unter dem Eis",
   "an der Oberfläche des Eises", "überall gleich bei 0 °C"], 0,
   "Wasser mit 4 °C hat die größte Dichte und sinkt nach unten. Deshalb überleben Fische am Grund.")
mc("Wie können Felsen durch Frost gesprengt werden?", ["Wasser in Spalten gefriert, dehnt sich aus und drückt den Spalt auseinander.",
   "Der Fels zieht sich zusammen und zerbricht.", "Schnee ist sehr schwer.", "Der Wind bläst den Fels um."], 0,
   "Das nennt man Frostsprengung. Sie ist ein wichtiger Teil der Verwitterung.")
multi("Wo zeigt sich die Anomalie des Wassers?", ["Frostsprengung von Gestein", "Eis schwimmt auf dem Wasser",
      "Seen frieren von oben nach unten zu", "Nudeln werden beim Kochen weich"], [0, 1, 2],
      "Alle drei Beispiele beruhen darauf, dass Eis mehr Platz braucht als Wasser.")
order("Gleich lange Stäbe werden gleich stark erwärmt. Ordne nach der Ausdehnung, die kleinste zuerst.",
      ["Laborglas", "Stahl", "Aluminium"], "Laborglas dehnt sich kaum, Stahl mittel, Aluminium etwa doppelt so stark wie Stahl.")
match("Ordne jedem Stoff zu, um wie viel 1 m bei 1 K Erwärmung länger wird.",
      [["Stahl", "0,012 mm"], ["Kupfer", "0,017 mm"], ["Aluminium", "0,024 mm"]],
      "Diese Werte heißen Längenausdehnungskoeffizienten.")
tf("Beton und Stahl dehnen sich bei Erwärmung fast gleich stark aus. Deshalb kann man Stahlbeton bauen.", True,
   "Richtig. Würden sie sich unterschiedlich ausdehnen, würde der Beton bei Hitze um den Stahl herum reißen.")

more("waermeuebertragung")
mc("Wie nennt man einen Stoff, der Wärme schlecht leitet?", ["Wärmedämmstoff (Isolator)", "Wärmeleiter", "Magnet", "Brennstoff"], 0,
   "Dämmstoffe wie Styropor, Wolle oder Mineralwolle bremsen den Wärmefluss.")
mc("Luft mit 22 °C fühlt sich angenehm an, Wasser mit 22 °C eher kühl. Warum?", ["Wasser leitet Wärme besser und entzieht dem Körper mehr Wärme.",
   "Wasser ist in Wirklichkeit kälter.", "Luft erzeugt Wärme.", "Wasser ist nass."], 0,
   "Gleiche Temperatur, aber Wasser nimmt die Körperwärme viel schneller auf.")
tf("Wasser leitet Wärme besser als Luft.", True, "Richtig. Etwa 25-mal so gut. Darum kühlt man im kalten Wasser schnell aus.")
mc("Warum spürt man im Winter am offenen Fenster unten kalte Luft hereinkommen?", ["Kalte Luft sinkt und strömt unten herein, warme Luft entweicht oben.",
   "Weil der Boden kalt ist.", "Weil das Fenster unten kaputt ist.", "Weil es draußen windstill ist."], 0,
   "Das ist Wärmeströmung zwischen innen und außen.")
mc("Am Tag weht an der Küste oft Wind vom Meer aufs Land. Warum?", ["Das Land wird schneller warm, dort steigt Luft auf, kühlere Meeresluft strömt nach.",
   "Das Meer ist wärmer als das Land.", "Die Wellen erzeugen den Wind.", "Das ist reiner Zufall."], 0,
   "Seewind ist eine große Wärmeströmung.")
mc("Warum ist bei vielen Kühlschränken das Kühlelement oben?", ["Kalte Luft sinkt nach unten und verteilt sich so im ganzen Kühlschrank.",
   "Weil oben mehr Platz ist.", "Damit es nicht nass wird.", "Weil Strom von oben kommt."], 0,
   "Die abgekühlte Luft sinkt, wärmere steigt zum Kühlelement auf: eine Luftströmung.")
mc("Was hemmt in einer Thermoskanne die Wärmeleitung und Wärmeströmung?", ["der luftleere Raum (Vakuum) zwischen den Doppelwänden",
   "die Farbe außen", "der Henkel", "der Deckel allein"], 0, "Ohne Stoff gibt es weder Leitung noch Strömung.")
mc("Wogegen hilft die verspiegelte Innenwand einer Thermoskanne?", ["gegen Wärmestrahlung", "gegen Wärmeleitung", "gegen Schmutz", "gegen Schall"], 0,
   "Die Spiegelschicht wirft die Wärmestrahlung zurück in das Getränk.")
mc("Warum tragen Menschen in heißen Ländern oft helle, weite Kleidung?", ["Helle Stoffe werfen Sonnenstrahlung zurück, unter weiter Kleidung kann Luft strömen.",
   "Weil helle Kleidung billiger ist.", "Weil sie schneller trocknet.", "Weil Schwarz verboten ist."], 0,
   "So nimmt der Körper weniger Strahlung auf und kann Wärme abgeben.")
mc("Wie funktioniert ein Sonnenkollektor auf dem Dach?", ["Eine dunkle Fläche nimmt Sonnenstrahlung auf und erwärmt Wasser in Rohren.",
   "Er erzeugt Strom aus Wind.", "Er spiegelt die Sonne weg.", "Er kühlt das Haus."], 0,
   "Dunkle Flächen nehmen Wärmestrahlung gut auf.")
mc("Warum ist es in einem Iglu wärmer als draußen?", ["Schnee enthält viel eingeschlossene Luft und dämmt gut.", "Schnee erzeugt Wärme.",
   "Im Iglu scheint die Sonne.", "Eis ist ein guter Wärmeleiter."], 0, "Die Körperwärme der Menschen bleibt im Iglu.")
tf("Ein Wollpullover erzeugt selbst Wärme.", False, "Falsch. Er hält nur die Körperwärme fest, weil er Luft einschließt.")
mc("Warum fühlt sich ein Fliesenboden kälter an als ein Teppich im selben Raum?", ["Fliesen leiten Wärme besser von den Füßen weg.",
   "Fliesen sind immer kälter als Teppiche.", "Teppiche erzeugen Wärme.", "Fliesen sind glatt."], 0,
   "Beide haben Raumtemperatur. Der Unterschied liegt in der Wärmeleitung.")
mc("Man pustet über heißen Kaffee. Welche Art der Wärmeübertragung hilft dabei vor allem?", ["Wärmeströmung", "Wärmestrahlung", "Wärmeleitung im Löffel", "keine"], 0,
   "Die bewegte Luft trägt die warme, feuchte Luft über dem Kaffee weg. Außerdem verdunstet mehr Kaffee, das kühlt zusätzlich.")
mc("Was zeigt eine Wärmebildkamera?", ["die Wärmestrahlung von Gegenständen, warme Stellen leuchten hell", "nur sichtbares Licht",
   "Geräusche", "den Luftdruck"], 0, "Damit findet man zum Beispiel undichte Stellen an Häusern.")
mc("Wo verliert ein schlecht gedämmtes Haus besonders viel Wärme?", ["über Dach, Fenster und Außenwände", "über die Klingel",
   "nur über den Keller", "gar nicht"], 0, "Warme Luft steigt nach oben, deshalb ist ein gedämmtes Dach besonders wichtig.")
multi("Welche Maßnahmen sparen im Winter Heizenergie?", ["Dach dämmen", "Fenster mit Mehrfachverglasung", "nachts die Rollläden schließen",
      "Fenster dauernd gekippt lassen"], [0, 1, 2], "Kurz und kräftig stoßlüften ist besser als ein dauernd gekipptes Fenster.")
tf("Ein im Winter dauernd gekipptes Fenster spart Heizenergie.", False,
   "Falsch. Die Wand um das Fenster kühlt aus, und ständig strömt warme Luft hinaus.")
mc("Bei einer Fußbodenheizung werden die Füße warm. Welche Wärmeübertragung wirkt zwischen Boden und Füßen?", ["Wärmeleitung", "Wärmeströmung",
   "nur Wärmestrahlung", "gar keine"], 0, "Die Füße berühren den warmen Boden, die Wärme wird direkt weitergegeben.")
match("Ordne jedem Gerät die Art der Wärmeübertragung zu, die es vor allem nutzt.",
      [["Bügeleisen auf dem Stoff", "Wärmeleitung"], ["Föhn", "Wärmeströmung"], ["Infrarot-Wärmelampe", "Wärmestrahlung"]],
      "Leitung durch Berührung, Strömung mit bewegter Luft, Strahlung ohne Stoff.")
mc("Warum haben gute Kochtöpfe oft einen Boden mit Kupfer- oder Aluminiumkern?", ["Diese Metalle leiten Wärme sehr gut und verteilen sie gleichmäßig.",
   "Damit der Topf schwerer ist.", "Damit er glänzt.", "Damit er magnetisch wird."], 0,
   "So brennt nichts an einer heißen Stelle an.")
order("Ordne, wie die Luftwalze an einem Heizkörper entsteht.",
      ["Die Luft am Heizkörper wird erwärmt.", "Die warme Luft steigt nach oben.", "An Decke und Fenster kühlt sie ab und sinkt.",
       "Die kühle Luft strömt am Boden zurück zum Heizkörper."], "Dieser Kreislauf verteilt die Wärme im ganzen Raum.")
cloze("Dunkle Flächen ___ Wärmestrahlung gut, helle glänzende Flächen ___ sie.",
      [["absorbieren", "nehmen auf", "schlucken", "nehmen sie auf"], ["reflektieren", "werfen zurück", "spiegeln", "werfen sie zurück"]],
      "Deshalb sind Sonnenkollektoren schwarz und Rettungsdecken glänzend.")
tf("Wärme fließt von selbst immer vom kälteren zum wärmeren Körper.", False,
   "Falsch. Von selbst fließt Wärme immer vom wärmeren zum kälteren Körper.")

# ------------------------------------------------------------------ 0.1.38: Experimente und Versuchsprotokoll (48)
topic("protokoll")
order("Bring die Teile eines Versuchsprotokolls in die richtige Reihenfolge.",
      ["Frage bzw. Aufgabe", "Vermutung (Hypothese)", "Geräte und Aufbau", "Durchführung", "Beobachtung bzw. Messwerte", "Auswertung"],
      "So kann jeder den Versuch nachvollziehen und wiederholen.")
mc("Was gehört in die „Durchführung“ eines Versuchsprotokolls?", ["was man nacheinander gemacht hat",
   "was man vorher vermutet hat", "nur die Ergebnisse", "die Erklärung, warum es so ist"], 0,
   "Die Durchführung beschreibt Schritt für Schritt, was getan wurde, damit andere es nachmachen können.")
mc("Was ist eine Vermutung (Hypothese)?", ["eine begründete Annahme, was beim Versuch herauskommt",
   "das Ergebnis des Versuchs", "eine Liste der Geräte", "eine Zeichnung des Aufbaus"], 0,
   "Die Vermutung steht vor dem Versuch. Danach prüft man, ob sie stimmt.")
mc("In welchen Teil des Protokolls gehört der Satz „Die Kugel rollt schneller, je steiler die Rampe ist.“, wenn man ihn gesehen hat?",
   ["Beobachtung", "Geräte", "Vermutung", "Aufbau"], 0, "Was man sieht oder misst, ist Beobachtung. Erst die Auswertung erklärt es.")
mc("In welchen Teil gehört: „Wir glauben, dass die Kugel auf der steileren Rampe schneller ist.“?",
   ["Vermutung", "Beobachtung", "Auswertung", "Durchführung"], 0, "„Wir glauben …“ vor dem Versuch ist eine Vermutung.")
mc("In welchen Teil gehört: „Je größer die Neigung, desto größer die Geschwindigkeit. Die Vermutung wurde bestätigt.“?",
   ["Auswertung", "Beobachtung", "Geräte", "Aufbau"], 0, "In der Auswertung zieht man aus den Messwerten einen Schluss und prüft die Vermutung.")
tf("In der Beobachtung erklärt man schon, warum etwas passiert.", False,
   "Falsch. In der Beobachtung steht nur, was man sieht oder misst. Das Warum kommt in die Auswertung.")
tf("Ein Versuchsprotokoll soll so genau sein, dass jemand anderes den Versuch nachmachen kann.", True,
   "Richtig. Das ist der wichtigste Zweck eines Protokolls.")
mc("Wie schreibt man die Durchführung üblicherweise?", ["sachlich, in der Reihenfolge, oft im Präsens oder Präteritum",
   "als spannende Geschichte mit Gefühlen", "nur in Stichpunkten ohne Reihenfolge", "in der Ich-Form mit Ausrufezeichen"], 0,
   "Ein Protokoll ist ein Sachtext: knapp, genau und in der richtigen Reihenfolge.")
mc("Wie stellt man den Versuchsaufbau am besten dar?", ["mit einer beschrifteten Skizze", "mit einem Foto ohne Beschriftung",
   "gar nicht", "nur mit einem Satz"], 0, "Eine Skizze mit Beschriftung zeigt, wie alles angeordnet ist.")
multi("Was gehört in eine gute Messwerttabelle?", ["Überschriften für jede Spalte", "Einheiten der Größen",
      "die Messwerte in der richtigen Zeile", "Smileys für gute Werte"], [0, 1, 2],
      "Ohne Einheit weiß niemand, ob 5 Sekunden oder 5 Minuten gemeint sind.")
mc("Wo steht in einer Messwerttabelle die Einheit?", ["im Kopf der Spalte, z. B. „Zeit t in s“", "nirgends",
   "nur unter der Tabelle", "bei jedem Wert dreimal"], 0, "So muss man sie nicht bei jedem Wert wiederholen.")
mc("Warum misst man bei einem Versuch oft mehrmals?", ["um Messfehler zu erkennen und einen Mittelwert zu bilden",
   "weil es Spaß macht", "weil die erste Messung immer falsch ist", "damit das Protokoll länger wird"], 0,
   "Einzelne Messungen schwanken. Der Mittelwert ist verlässlicher.")
calc("Drei Messungen der Fallzeit ergeben 1,2 s, 1,4 s und 1,3 s. Wie groß ist der Mittelwert?", "1,3 s",
     "(1,2 + 1,4 + 1,3) s : 3 = 3,9 s : 3 = 1,3 s.", "Alle Werte addieren und durch die Anzahl teilen.")
calc("Vier Messungen ergeben 20 cm, 22 cm, 21 cm und 21 cm. Wie groß ist der Mittelwert?", "21 cm",
     "(20 + 22 + 21 + 21) cm : 4 = 84 cm : 4 = 21 cm.")
mc("Bei fünf Messungen liegt ein Wert weit weg von den anderen. Was macht man?", ["den Ausreißer prüfen und den Versuch wenn nötig wiederholen",
   "den Wert heimlich ändern", "alle anderen Werte streichen", "einfach weitermachen, ohne es zu erwähnen"], 0,
   "Ausreißer haben oft einen Grund, z. B. einen Ablesefehler. Man nennt ihn im Protokoll.")
mc("Was ist ein Messfehler durch falsches Ablesen?", ["Man schaut schräg auf die Skala und liest einen falschen Wert ab.",
   "Das Messgerät ist zu teuer.", "Man misst bei Sonne.", "Man schreibt mit Bleistift."], 0,
   "Beim Ablesen schaut man immer senkrecht auf die Skala (Parallaxenfehler vermeiden).")
mc("Mit der Stoppuhr per Hand gemessene Zeiten sind ungenau. Woran liegt das vor allem?", ["an der Reaktionszeit beim Drücken",
   "an der Batterie", "an der Farbe der Uhr", "an der Uhrzeit"], 0, "Der Mensch reagiert etwa 0,2 s verzögert, beim Start und beim Stopp.")
match("Ordne jedem Teil des Protokolls einen passenden Satz zu.",
      [["Frage", "Hängt die Fallzeit von der Masse ab?"], ["Vermutung", "Schwere Kugeln fallen schneller."],
       ["Beobachtung", "Beide Kugeln kamen fast gleichzeitig unten an."],
       ["Auswertung", "Die Fallzeit hängt nicht von der Masse ab, die Vermutung stimmt nicht."]],
      "Eine Vermutung darf auch falsch sein. Das zeigt dann der Versuch.")
tf("Wenn die Vermutung nicht stimmt, war der Versuch umsonst.", False,
   "Falsch. Auch eine widerlegte Vermutung ist ein Ergebnis. Man hat etwas gelernt.")
mc("Was bedeutet „nur eine Größe verändern“ bei einem Experiment?", ["Man ändert eine Sache und lässt alles andere gleich.",
   "Man ändert möglichst viel auf einmal.", "Man misst nur einmal.", "Man benutzt nur ein Gerät."], 0,
   "Nur so weiß man, welche Änderung die Wirkung verursacht hat.")
mc("Lena will prüfen, ob die Länge eines Pendels die Schwingdauer beeinflusst. Was muss gleich bleiben?",
   ["Masse des Pendelkörpers und Auslenkung", "nur die Länge", "gar nichts", "die Schwingdauer"], 0,
   "Nur die Länge wird verändert, alles andere bleibt gleich (Variablenkontrolle).")
mc("Bei einem Versuch wird die Temperatur von Wasser jede Minute gemessen. Wie stellt man die Werte am besten dar?",
   ["als Liniendiagramm: Zeit nach rechts, Temperatur nach oben", "als Kreisdiagramm", "als Foto", "gar nicht"], 0,
   "Ein Liniendiagramm zeigt, wie sich eine Größe mit der Zeit ändert.")
mc("Welche Größe trägt man im Diagramm meistens nach rechts (x-Achse) ab?", ["die Größe, die man selbst verändert, z. B. die Zeit",
   "immer die Temperatur", "das Ergebnis", "die Seitenzahl"], 0, "Nach rechts die veränderte Größe, nach oben die gemessene Größe.")
multi("Was muss an jede Achse eines Diagramms?", ["Name der Größe", "Einheit", "eine gleichmäßige Einteilung", "der Name des Lehrers"], [0, 1, 2],
      "Zum Beispiel „Zeit t in min“ mit gleich großen Abständen.")
mc("Was gehört in die Geräteliste?", ["alle Geräte und Stoffe, die man braucht", "nur das wichtigste Gerät",
   "die Ergebnisse", "die Namen der Gruppe"], 0, "Mit der Liste kann jemand anderes alles bereitlegen.")
multi("Welche Regeln gelten beim Experimentieren im Fachraum?", ["Anweisungen der Lehrkraft befolgen", "Schutzbrille tragen, wenn verlangt",
      "Geräte erst nach der Erlaubnis einschalten", "Versuche auf eigene Faust abwandeln"], [0, 1, 2],
      "Sicherheit geht immer vor.")
tf("Man darf im Physikraum zwischen den Versuchen essen und trinken.", False, "Falsch. Im Fachraum wird nicht gegessen und getrunken.")
cloze("Im Protokoll steht zuerst die ___, dann die Vermutung. Nach der Durchführung notiert man die ___ und zieht in der ___ einen Schluss.",
      [["Frage", "Fragestellung", "Aufgabe"], ["Beobachtung", "Beobachtungen", "Messwerte", "Messergebnisse"], ["Auswertung", "Erklärung"]],
      "Frage, Vermutung, Aufbau, Durchführung, Beobachtung, Auswertung.")
short("Wie heißt der Fachbegriff für eine begründete Vermutung vor einem Versuch?", ["Hypothese"],
      "Eine Hypothese wird durch den Versuch geprüft.")
short("Wie nennt man einen einzelnen Messwert, der stark von den anderen abweicht?", ["Ausreißer", "Ausreisser"],
      "Ausreißer prüft man besonders genau.")
mc("Was ist der Unterschied zwischen Beobachtung und Auswertung?", ["Beobachtung beschreibt, Auswertung erklärt und zieht Schlüsse.",
   "Es gibt keinen.", "Beobachtung kommt am Ende.", "Auswertung enthält nur Zahlen."], 0,
   "Erst sammeln, dann deuten.")
mc("Welcher Satz ist eine gute Beobachtung?", ["Das Wasser begann nach 4 Minuten zu sieden.", "Das Wasser war cool.",
   "Wasser ist immer heiß.", "Ich mag Wasser."], 0, "Eine gute Beobachtung ist genau und überprüfbar, am besten mit Zahl und Einheit.")
mc("Welche Messwertangabe ist vollständig?", ["12,5 cm", "12,5", "ungefähr viel", "cm 12"], 0, "Zahl und Einheit gehören immer zusammen.")
tf("„Die Lampe leuchtet heller, weil mehr Strom fließt.“ ist eine reine Beobachtung.", False,
   "Falsch. „weil …“ ist schon eine Erklärung und gehört in die Auswertung.")
mc("Ein Versuch soll zeigen, ob Wärme in Metall schneller geleitet wird als in Holz. Was ist eine faire Durchführung?",
   ["gleich lange und gleich dicke Stäbe gleich lange erhitzen", "den Metallstab länger erhitzen", "nur den Holzstab erhitzen",
    "unterschiedlich dicke Stäbe nehmen"], 0, "Nur das Material ist verschieden, sonst ist alles gleich.")
calc("Eine Kerze ist vor dem Versuch 12,0 cm lang, nach 30 Minuten 10,5 cm. Um wie viel ist sie kürzer geworden?", "1,5 cm",
     "12,0 cm − 10,5 cm = 1,5 cm.")
calc("Ein Wagen fährt in 4 s eine Strecke von 2 m. Wie groß ist die Geschwindigkeit in m/s?", "0,5 m/s",
     "v = s : t = 2 m : 4 s = 0,5 m/s.", "Geschwindigkeit = Weg geteilt durch Zeit.")
order("Ordne die Schritte, wie man eine Temperaturkurve aufnimmt.",
      ["Thermometer ins Wasser stellen und Anfangstemperatur notieren", "Brenner anzünden und Stoppuhr starten",
       "jede Minute die Temperatur ablesen und in die Tabelle schreiben", "aus der Tabelle ein Diagramm zeichnen"],
      "Erst messen und notieren, dann darstellen.")
mc("Warum notiert man auch Dinge, die schiefgegangen sind?", ["Sie können das Ergebnis erklären und beim nächsten Mal vermieden werden.",
   "Damit die Lehrkraft schimpft.", "Das macht man nicht.", "Damit das Protokoll lustig wird."], 0,
   "Das nennt man Fehlerbetrachtung. Sie gehört zu einer guten Auswertung.")
multi("Was sind typische Fehlerquellen bei einem Schulversuch?", ["Ablesefehler an der Skala", "Reaktionszeit beim Stoppen",
      "ungenaue Messgeräte", "das richtige Notieren der Einheit"], [0, 1, 2], "Richtig notierte Einheiten sind kein Fehler.")
mc("Was ist ein Modellexperiment?", ["ein Versuch im Kleinen, der etwas Großes nachstellt", "ein Versuch mit Spielzeug ohne Sinn",
   "ein Versuch, der nicht funktioniert", "eine Rechnung im Kopf"], 0, "Zum Beispiel ein Tisch-Vulkan oder ein Modell der Mondphasen.")
tf("Ein Experiment kann eine Vermutung bestätigen oder widerlegen.", True, "Richtig. Dafür macht man es.")
mc("Zwei Gruppen messen dieselbe Größe und bekommen leicht verschiedene Werte. Was ist die beste Erklärung?",
   ["Jede Messung hat kleine Ungenauigkeiten.", "Eine Gruppe hat geschummelt.", "Physik gilt nicht immer.", "Das Gerät war kaputt, sicher."], 0,
   "Kleine Abweichungen sind normal. Große Abweichungen sollte man untersuchen.")
mc("Was beschreibt der Satz „Je länger das Pendel, desto länger die Schwingdauer.“?", ["einen Je-desto-Zusammenhang aus der Auswertung",
   "eine Geräteliste", "einen Sicherheitshinweis", "eine Beobachtung ohne Bezug"], 0,
   "Je-desto-Sätze fassen zusammen, wie zwei Größen zusammenhängen.")
match("Ordne jedem Messgerät die Größe zu.", [["Messzylinder", "Volumen"], ["Waage", "Masse"], ["Thermometer", "Temperatur"],
      ["Stoppuhr", "Zeit"]], "Jede Größe hat ihr Messgerät.")
mc("Wie liest man einen Messzylinder richtig ab?", ["auf Augenhöhe am unteren Rand der Wölbung", "von oben schräg",
   "am oberen Rand des Glases", "egal wie"], 0, "Die Wasseroberfläche wölbt sich. Man liest unten an der Wölbung ab, mit dem Auge auf gleicher Höhe.")
free("Schreibe eine kurze Durchführung (3 bis 5 Sätze) für den Versuch: „Wie lange braucht ein Eiswürfel in warmem und in kaltem Wasser zum Schmelzen?“",
     "Wir füllen zwei gleiche Gläser mit gleich viel Wasser, eins mit warmem und eins mit kaltem Wasser. Wir messen die Temperaturen. "
     "Dann legen wir gleichzeitig in jedes Glas einen gleich großen Eiswürfel und starten die Stoppuhr. Wir stoppen die Zeit, bis der Eiswürfel ganz geschmolzen ist.",
     ["Schritte in sinnvoller Reihenfolge", "gleiche Bedingungen (gleiche Menge, gleich große Eiswürfel)", "Messung der Zeit genannt"])
free("Erkläre in 2 bis 3 Sätzen, warum man in einem Versuch immer nur eine Größe verändern soll.",
     "Wenn man mehrere Dinge gleichzeitig ändert, weiß man nicht, welche Änderung das Ergebnis verursacht hat. Ändert man nur eine Größe, "
     "kann man die Wirkung genau dieser Größe zuordnen.",
     ["mehrere Änderungen machen die Ursache unklar", "nur so lässt sich die Wirkung einer Größe zuordnen"])


# ================================================================== 0.1.40: Klassenstufen 9 und 10 (Lehrplan 2026)
# Der Lehrplan trennt Klasse 9 und Klasse 10, darum steht bei grade die einzelne Klasse.

# ------------------------------------------------------------------ Kl. 9: Induktion, Generator und Transformator (48)
TOPICS.append({"id": "induktion", "name": "Induktion, Generator und Transformator", "grade": "9"})
topic("induktion")
mc("Wann wird in einer Spule eine Spannung induziert?",
   ["wenn sich das Magnetfeld in der Spule ändert", "wenn ein Magnet ruhig in der Spule liegt",
    "wenn die Spule warm wird", "wenn die Spule aus Kupfer ist"], 0,
   "Induktion entsteht nur bei einer Änderung des Magnetfelds, zum Beispiel wenn man einen Magneten in die Spule hineinschiebt oder herauszieht.",
   "Denk an das Wort „Änderung“.")
tf("Ein Stabmagnet, der still in einer Spule liegt, induziert eine Spannung.", False,
   "Falsch. Ohne Bewegung oder andere Änderung des Magnetfelds wird keine Spannung induziert.",
   "Was muss sich ändern?")
multi("Wodurch wird die induzierte Spannung größer?", ["mehr Windungen der Spule", "schnellere Bewegung des Magneten",
      "stärkerer Magnet", "dünnere Kabel zum Messgerät"], [0, 1, 2],
      "Die Induktionsspannung wächst mit der Windungszahl und mit der Geschwindigkeit und Stärke der Magnetfeldänderung.",
      "Drei Dinge machen die Änderung „stärker“ oder vervielfachen sie.")
mc("Ein Magnet wird in eine Spule hineingeschoben, das Messgerät schlägt nach rechts aus. Was passiert beim Herausziehen?",
   ["Das Messgerät schlägt nach links aus.", "Es schlägt wieder nach rechts aus.", "Es zeigt nichts an.",
    "Es zeigt dauerhaft einen Wert an."], 0,
   "Die Richtung der Induktionsspannung hängt von der Richtung der Änderung ab. Beim Herausziehen kehrt sie sich um.",
   "Die Bewegung kehrt sich um.")
mc("Wer entdeckte 1831 die elektromagnetische Induktion?", ["Michael Faraday", "Isaac Newton", "Albert Einstein", "Galileo Galilei"], 0,
   "Der Engländer Michael Faraday zeigte, dass ein sich änderndes Magnetfeld eine Spannung erzeugt.")
cloze("Bewegt man einen Magneten schneller in einer Spule, wird die induzierte Spannung ___. Bei doppelter Windungszahl wird sie etwa ___ so groß.",
      [["größer", "groesser", "höher", "hoeher"], ["doppelt", "zweimal"]],
      "U ist umso größer, je schneller sich das Magnetfeld ändert und je mehr Windungen die Spule hat.",
      "Mehr Windungen bedeuten mehr „Einzelspannungen“, die sich addieren.")
mc("Was besagt das lenzsche Gesetz?",
   ["Der Induktionsstrom ist so gerichtet, dass er seiner Ursache entgegenwirkt.",
    "Der Induktionsstrom verstärkt immer die Bewegung des Magneten.",
    "Induktion funktioniert nur mit Wechselstrom.", "Die Spannung ist immer 230 V."], 0,
   "Der Induktionsstrom erzeugt ein Magnetfeld, das die Änderung hemmt. Sonst würde Energie aus dem Nichts entstehen.",
   "Es geht um ein „Dagegen“.")
mc("Warum muss der Induktionsstrom seiner Ursache entgegenwirken?", ["sonst würde der Energieerhaltungssatz verletzt",
   "weil Kupfer magnetisch ist", "weil Spulen immer kalt sind", "weil Strom nur in eine Richtung fließen kann"], 0,
   "Würde der Strom die Bewegung verstärken, könnte man ohne Arbeit immer mehr Energie gewinnen. Das ist unmöglich.",
   "Denk an den Energieerhaltungssatz.")
tf("Ein Aluminiumring springt weg, wenn man einen Magneten schnell auf ihn zubewegt.", True,
   "Richtig. Im Ring wird ein Strom induziert, dessen Magnetfeld den Magneten abstößt (lenzsches Gesetz). Das zeigt der Thomsonsche Ringversuch.",
   "Der Ring „wehrt sich“ gegen die Änderung.")
mc("Warum ist es schwerer, die Kurbel eines Generators zu drehen, wenn eine Lampe angeschlossen ist?",
   ["Der Induktionsstrom bremst die Drehung, man muss mehr Arbeit verrichten.", "Weil die Lampe schwer ist.",
    "Weil die Kurbel heiß wird.", "Das ist gar nicht so."], 0,
   "Fließt Strom, entsteht ein bremsendes Magnetfeld. Die elektrische Energie der Lampe kommt aus der Arbeit an der Kurbel.",
   "Energie kommt nicht aus dem Nichts.")
order("Bring die Energieumwandlung in einem Fahrraddynamo in die richtige Reihenfolge.",
      ["Bewegungsenergie des Rades", "Drehung des Magneten im Dynamo", "elektrische Energie", "Licht (und etwas Wärme) in der Lampe"],
      "Ein Generator wandelt mechanische Energie in elektrische Energie um.", "Am Anfang steht das Fahren.")
mc("Welche Energieumwandlung findet in einem Generator statt?", ["mechanische Energie → elektrische Energie",
   "elektrische Energie → mechanische Energie", "Wärme → Licht", "chemische Energie → elektrische Energie"], 0,
   "Generatoren erzeugen aus Bewegung elektrische Energie. Ein Elektromotor macht es umgekehrt.",
   "Generator = Stromerzeuger.")
match("Ordne die Bauteile eines Generators ihrer Aufgabe zu.",
      [["Rotor (Läufer)", "dreht sich und erzeugt ein sich änderndes Magnetfeld"],
       ["Stator (Ständer)", "feststehende Spulen, in denen die Spannung induziert wird"],
       ["Eisenkern", "verstärkt das Magnetfeld"],
       ["Antrieb (z. B. Turbine)", "liefert die Bewegungsenergie"]],
      "Im Kraftwerk dreht eine Turbine den Magneten (Rotor) innerhalb fester Spulen (Stator).",
      "Rotor kommt von „rotieren“.")
tf("Ein Elektromotor und ein Generator sind ähnlich aufgebaut.", True,
   "Richtig. Man kann einen kleinen Motor sogar als Generator nutzen, wenn man seine Achse dreht.",
   "Vergleiche die Bauteile.")
mc("Was erzeugt ein Generator, in dem sich ein Magnet gleichmäßig dreht?", ["Wechselspannung", "Gleichspannung",
   "gar keine Spannung", "nur Wärme"], 0,
   "Bei jeder halben Umdrehung kehrt sich die Richtung der Magnetfeldänderung um, darum wechselt die Spannung ihre Richtung.",
   "Nord- und Südpol kommen abwechselnd an der Spule vorbei.")
mc("Wie oft wechselt der Strom im deutschen Haushaltsnetz pro Sekunde zwischen den Richtungen hin und her (Frequenz)?",
   ["50-mal (50 Hz)", "230-mal", "1-mal", "1000-mal"], 0,
   "Das Netz in Europa hat die Frequenz 50 Hz: 50 vollständige Schwingungen pro Sekunde.", "Steht oft auf Netzteilen: „50/60 Hz“.")
match("Ordne die Begriffe der Wechselspannung zu.",
      [["Frequenz", "Anzahl der Schwingungen pro Sekunde"], ["Amplitude", "größter Wert der Spannung (Scheitelwert)"],
       ["Effektivwert", "Wert, der dieselbe Wärmewirkung wie eine gleich große Gleichspannung hat"],
       ["Periodendauer", "Zeit für eine vollständige Schwingung"]],
      "Auf Geräten steht meist der Effektivwert, zum Beispiel 230 V.", "Effektiv = wirksam.")
mc("Auf einer Steckdose steht 230 V. Was ist damit gemeint?", ["der Effektivwert der Wechselspannung",
   "der größte Wert der Spannung", "die Frequenz", "die Stromstärke"], 0,
   "230 V ist der Effektivwert. Der Scheitelwert (Amplitude) liegt bei etwa 325 V.", "Was steht auf Geräten?")
calc("Eine Wechselspannung hat die Frequenz 50 Hz. Wie lange dauert eine Periode in Millisekunden?", "20 ms",
     "T = 1 : f = 1 : 50 Hz = 0,02 s = 20 ms.", "Periodendauer = 1 geteilt durch Frequenz.")
tf("Bei Gleichstrom fließen die Elektronen immer in dieselbe Richtung.", True,
   "Richtig. Bei Wechselstrom ändert sich die Richtung ständig, bei Gleichstrom nicht.", "Gleich = gleiche Richtung.")
mc("Welche Quelle liefert Gleichspannung?", ["eine Batterie", "die Steckdose", "ein Fahrraddynamo ohne Gleichrichter",
   "ein Kraftwerksgenerator"], 0, "Batterien und Akkus liefern Gleichspannung. Generatoren liefern Wechselspannung.",
   "Woran schließt man eine Taschenlampe an?")
multi("Welche Geräte nutzen die elektromagnetische Induktion?", ["Transformator", "Induktionsherd", "Fahrraddynamo",
      "Glühlampe"], [0, 1, 2],
      "Transformator, Induktionsherd, Dynamo, kabelloses Laden und Metalldetektor arbeiten mit Induktion. Eine Glühlampe leuchtet durch Wärme.",
      "Wo ändert sich ein Magnetfeld?")
mc("Wie wird beim Induktionsherd der Topf erwärmt?", ["Ein wechselndes Magnetfeld induziert Ströme im Topfboden, die ihn erwärmen.",
   "Eine Heizspirale glüht unter der Platte.", "Eine Flamme brennt unter dem Glas.", "Mikrowellen bringen das Wasser zum Kochen."], 0,
   "Im Topfboden entstehen Wirbelströme. Darum braucht man Töpfe mit magnetischem Boden.", "Der Topf selbst wird zur „Heizung“.")
mc("Wie lädt ein Smartphone auf einer kabellosen Ladestation?", ["durch Induktion zwischen zwei Spulen",
   "durch Licht", "durch Schall", "durch Wärmeleitung"], 0,
   "In der Ladestation fließt Wechselstrom durch eine Spule. Ihr Magnetfeld induziert eine Spannung in einer Spule im Handy.",
   "Zwei Spulen, kein Kabel.")
mc("Woraus besteht ein Transformator?", ["aus zwei Spulen auf einem gemeinsamen Eisenkern",
   "aus einer Batterie und einer Lampe", "aus einem Magneten und einer Kurbel", "aus zwei Widerständen"], 0,
   "Primärspule und Sekundärspule sitzen auf einem geschlossenen Eisenkern.", "Zwei Spulen und ein Kern.")
match("Ordne die Teile eines Transformators zu.",
      [["Primärspule", "an die Spannungsquelle angeschlossen"], ["Sekundärspule", "liefert die umgewandelte Spannung"],
       ["Eisenkern", "leitet das Magnetfeld von einer Spule zur anderen"]],
      "Primär heißt „zuerst“, sekundär „danach“.", "Wo geht die Energie hinein, wo heraus?")
tf("Ein Transformator funktioniert auch mit Gleichspannung.", False,
   "Falsch. Nur eine Wechselspannung erzeugt ein sich ständig änderndes Magnetfeld, das in der Sekundärspule eine Spannung induziert.",
   "Induktion braucht Änderung.")
cloze("Am unbelasteten Transformator gilt: U₁ : U₂ = ___ : ___.", [["N₁", "N1"], ["N₂", "N2"]],
      "Die Spannungen verhalten sich wie die Windungszahlen.", "Spannung und Windungszahl gehören zusammen.")
calc("Ein Transformator hat 500 Windungen in der Primärspule und 50 in der Sekundärspule. Er wird an 230 V angeschlossen. Welche Spannung liegt an der Sekundärspule?",
     "23 V", "U₂ = U₁ · N₂ : N₁ = 230 V · 50 : 500 = 23 V.", "U₂ = U₁ · N₂ : N₁")
calc("Primärspule 1200 Windungen, Sekundärspule 60 Windungen, Primärspannung 230 V. Berechne U₂.", "11,5 V",
     "U₂ = 230 V · 60 : 1200 = 11,5 V.", "Das Windungsverhältnis ist 20 : 1.")
calc("Ein Transformator hat N₁ = 200 und N₂ = 1000. An der Primärspule liegen 12 V. Wie groß ist U₂?", "60 V",
     "U₂ = 12 V · 1000 : 200 = 60 V. Die Sekundärspule hat mehr Windungen, darum wird die Spannung größer.",
     "Mehr Windungen auf der Sekundärseite → größere Spannung.")
calc("Aus 230 V sollen 6 V werden. Die Primärspule hat 1150 Windungen. Wie viele Windungen braucht die Sekundärspule?", "30",
     "N₂ = N₁ · U₂ : U₁ = 1150 · 6 V : 230 V = 30.", "N₂ = N₁ · U₂ : U₁", alt=["30 Windungen"])
calc("Ein Transformator wandelt 230 V in 23 V um. Die Sekundärspule hat 100 Windungen. Wie viele Windungen hat die Primärspule?", "1000",
     "N₁ = N₂ · U₁ : U₂ = 100 · 230 : 23 = 1000.", "Das Verhältnis der Spannungen ist 10 : 1.", alt=["1000 Windungen"])
calc("An einem Transformator mit N₁ = 600 und N₂ = 300 liegen primär 24 V. Welche Spannung misst man sekundär?", "12 V",
     "U₂ = 24 V · 300 : 600 = 12 V.", "Halbe Windungszahl, halbe Spannung.")
mc("Ein Transformator hat auf der Sekundärseite mehr Windungen als auf der Primärseite. Was passiert mit der Spannung?",
   ["Sie wird hochtransformiert (größer).", "Sie wird kleiner.", "Sie bleibt gleich.", "Sie wird zu Gleichspannung."], 0,
   "N₂ > N₁ bedeutet U₂ > U₁. Man spricht von Hochtransformieren.", "U₁ : U₂ = N₁ : N₂")
mc("Warum transportiert man elektrische Energie über weite Strecken mit Hochspannung (z. B. 380 kV)?",
   ["Bei hoher Spannung ist die Stromstärke klein, darum sind die Wärmeverluste in den Leitungen gering.",
    "Weil Hochspannung billiger zu erzeugen ist.", "Damit die Vögel nicht auf den Leitungen sitzen.",
    "Weil Haushaltsgeräte Hochspannung brauchen."], 0,
   "Für dieselbe Leistung P = U · I braucht man bei hoher Spannung nur eine kleine Stromstärke. Kleine Ströme erwärmen die Leitungen weniger.",
   "Die Wärme in der Leitung hängt von der Stromstärke ab.")
order("Ordne die Stationen vom Kraftwerk bis zur Steckdose.",
      ["Generator im Kraftwerk", "Transformator: Hochspannung", "Überlandleitung", "Umspannwerk: Mittelspannung",
       "Ortsnetztransformator: 230 V", "Steckdose im Haushalt"],
      "Die Spannung wird zum Transport hochtransformiert und vor den Häusern wieder heruntertransformiert.",
      "Erst hoch, dann schrittweise herunter.")
mc("Wozu dient ein Netzteil (Ladegerät) für ein Handy unter anderem?", ["Es setzt die 230 V auf eine kleine Spannung herab.",
   "Es erhöht die Spannung auf 1000 V.", "Es erzeugt Wechselstrom aus Licht.", "Es kühlt das Handy."], 0,
   "Im Netzteil wird die Spannung heruntergesetzt und gleichgerichtet, zum Beispiel auf 5 V Gleichspannung.",
   "Lies, was auf einem Ladegerät steht: „Output 5 V“.")
tf("Ein idealer Transformator gibt auf der Sekundärseite genauso viel Leistung ab, wie er auf der Primärseite aufnimmt.", True,
   "Richtig. Ein Transformator kann keine Energie erzeugen. Wird die Spannung größer, wird die Stromstärke kleiner. Echte Transformatoren haben kleine Verluste.",
   "Energieerhaltung.")
mc("Warum wird ein echter Transformator im Betrieb etwas warm?", ["Wegen Verlusten in den Spulen und im Eisenkern",
   "weil Strom erzeugt wird", "weil er Licht abgibt", "weil der Eisenkern brennt"], 0,
   "Ein Teil der Energie wird in den Drähten und im Eisenkern in Wärme umgewandelt. Der Wirkungsgrad großer Transformatoren liegt trotzdem bei über 95 %.",
   "Kein Gerät ist ohne Verluste.")
mc("Warum ist der Eisenkern eines Transformators aus vielen dünnen, voneinander isolierten Blechen aufgebaut?",
   ["um Wirbelströme und damit Wärmeverluste klein zu halten", "damit er leichter wird", "damit er besser aussieht",
    "weil Eisen sonst rostet"], 0,
   "In einem massiven Eisenkern würden große Wirbelströme fließen und ihn erhitzen. Isolierte Bleche unterbrechen sie.",
   "Denk an den Induktionsherd: Dort sind Wirbelströme erwünscht, hier nicht.")
short("Wie heißt die Spule eines Transformators, an die die Spannungsquelle angeschlossen wird?", ["Primärspule", "Primaerspule", "Eingangsspule"],
      "Die Primärspule nimmt die Energie auf, die Sekundärspule gibt sie ab.", "Lateinisch primus = der Erste.")
short("Mit welchem Fachbegriff bezeichnet man das Erzeugen einer Spannung durch ein sich änderndes Magnetfeld?",
      ["Induktion", "elektromagnetische Induktion"], "Das Wort kommt von lateinisch inducere = hineinführen.", "Beginnt mit I.")
short("Wie heißt die Einheit der Frequenz?", ["Hertz", "Hz"], "1 Hz = eine Schwingung pro Sekunde, benannt nach Heinrich Hertz.",
      "Benannt nach einem deutschen Physiker.")
mc("Was zeigt ein Oszilloskop bei Netzwechselspannung?", ["eine Sinuskurve", "eine waagerechte Linie", "einen Kreis", "einen Punkt"], 0,
   "Die Spannung schwingt gleichmäßig zwischen positiven und negativen Werten hin und her.", "Wellenförmig.")
mc("Was zeigt ein Oszilloskop bei einer Batterie?", ["eine waagerechte Linie", "eine Sinuskurve", "eine Zickzacklinie",
   "gar nichts"], 0, "Gleichspannung ist zeitlich konstant, die Linie bleibt auf einer Höhe.", "Gleichspannung ändert sich nicht.")
calc("Eine Wechselspannung hat die Periodendauer 0,01 s. Wie groß ist ihre Frequenz?", "100 Hz",
     "f = 1 : T = 1 : 0,01 s = 100 Hz.", "Frequenz = 1 geteilt durch Periodendauer.")
tf("Wenn man eine Leiterschleife im Magnetfeld schneller dreht, steigen sowohl die Frequenz als auch die Amplitude der Wechselspannung.", True,
   "Richtig. Mehr Umdrehungen pro Sekunde bedeuten eine höhere Frequenz. Die schnellere Änderung macht die Spannung zusätzlich größer.",
   "Was ändert sich bei schnellerer Drehung?")
mc("Welches Gerät setzt man ein, um aus Wechselstrom Gleichstrom zu machen?", ["einen Gleichrichter (Dioden)", "einen Transformator",
   "einen Generator", "eine Glühlampe"], 0, "Dioden lassen Strom nur in eine Richtung durch und können so Wechselstrom gleichrichten.",
   "Ein Bauteil mit „Ventilwirkung“.")
mc("Lea schiebt einen Magneten mit dem Nordpol voran in eine Spule. Welcher Pol entsteht an dem Spulenende, das zum Magneten zeigt?",
   ["ein Nordpol, der den Magneten abstößt", "ein Südpol, der den Magneten anzieht", "gar kein Pol", "abwechselnd beide"], 0,
   "Nach dem lenzschen Gesetz wehrt sich die Spule gegen das Hineinschieben, also entsteht ein abstoßender Nordpol.",
   "Die Spule wirkt der Bewegung entgegen.")
free("Erkläre in 3 bis 4 Sätzen, wie ein Transformator eine Spannung umwandelt.",
     "An der Primärspule liegt eine Wechselspannung. Der Wechselstrom erzeugt im Eisenkern ein sich ständig änderndes Magnetfeld. "
     "Dieses Magnetfeld durchsetzt auch die Sekundärspule und induziert dort eine Spannung. Das Verhältnis der Spannungen entspricht dem Verhältnis der Windungszahlen.",
     ["Wechselspannung an der Primärspule", "sich änderndes Magnetfeld im Eisenkern", "Induktion in der Sekundärspule",
      "U₁ : U₂ = N₁ : N₂ genannt"])

# ------------------------------------------------------------------ Kl. 9: Halbleiter, elektrische Leistung und Energieversorgung (48)
TOPICS.append({"id": "energieversorgung", "name": "Halbleiter, elektrische Leistung und Energieversorgung", "grade": "9"})
topic("energieversorgung")
cloze("Die elektrische Leistung berechnet man mit P = ___ · ___.", [["U"], ["I"]],
      "Leistung = Spannung mal Stromstärke. Die Einheit ist Watt: 1 W = 1 V · 1 A.", "Spannung mal Stromstärke.")
calc("Eine Lampe liegt an 230 V, es fließen 0,2 A. Wie groß ist ihre Leistung?", "46 W",
     "P = U · I = 230 V · 0,2 A = 46 W.", "P = U · I")
calc("Ein Wasserkocher nimmt an 230 V eine Stromstärke von 10 A auf. Berechne die Leistung in Watt.", "2300 W",
     "P = 230 V · 10 A = 2300 W = 2,3 kW.", "P = U · I")
calc("Eine Lampe hat die Leistung 23 W und liegt an 230 V. Wie groß ist die Stromstärke in A?", "0,1 A",
     "I = P : U = 23 W : 230 V = 0,1 A.", "I = P : U")
calc("Ein Föhn hat die Leistung 1150 W und wird an 230 V betrieben. Welche Stromstärke fließt?", "5 A",
     "I = P : U = 1150 W : 230 V = 5 A.", "Stelle P = U · I nach I um.")
calc("Ein Handy-Ladegerät liefert 5 V und 2 A. Wie groß ist die abgegebene Leistung?", "10 W", "P = 5 V · 2 A = 10 W.", "P = U · I")
cloze("Die elektrische Energie berechnet man mit E = ___ · ___.", [["P"], ["t"]],
      "Energie = Leistung mal Zeit. Im Haushalt rechnet man in Kilowattstunden (kWh).", "Leistung mal Zeit.")
calc("Ein Fernseher mit 100 W läuft 5 Stunden. Wie viel Energie braucht er in kWh?", "0,5 kWh",
     "E = P · t = 0,1 kW · 5 h = 0,5 kWh.", "Rechne 100 W in kW um: 0,1 kW.")
calc("Ein Backofen mit 2 kW läuft 1,5 Stunden. Wie viel elektrische Energie wird umgesetzt (in kWh)?", "3 kWh",
     "E = 2 kW · 1,5 h = 3 kWh.", "E = P · t")
calc("Eine 10-W-LED leuchtet 100 Stunden. Wie viel Energie braucht sie in kWh?", "1 kWh",
     "E = 10 W · 100 h = 1000 Wh = 1 kWh.", "1000 Wh = 1 kWh")
calc("1 kWh kostet 0,35 €. Wie viel kosten 3 kWh (in €)?", "1,05 €", "3 · 0,35 € = 1,05 €.", "Energie mal Preis pro kWh.")
calc("Ein Kühlschrank braucht 150 kWh im Jahr, 1 kWh kostet 0,40 €. Wie hoch sind die Stromkosten pro Jahr in €?", "60 €",
     "150 kWh · 0,40 €/kWh = 60 €.", "Energie mal Preis.")
calc("Ein Elektroauto lädt 40 kWh in den Akku. 1 kWh kostet 0,30 €. Wie viel kostet die Ladung in €?", "12 €",
     "40 kWh · 0,30 €/kWh = 12 €.", "Energie mal Preis.")
calc("Eine Wallbox lädt ein Elektroauto mit 11 kW. Wie lange dauert es, 44 kWh zu laden (in Stunden)? Verluste werden vernachlässigt.", "4 h",
     "t = E : P = 44 kWh : 11 kW = 4 h.", "t = E : P")
calc("Ein Gerät im Standby braucht 5 W, und zwar 8000 Stunden im Jahr. Wie viel Energie ist das in kWh?", "40 kWh",
     "E = 5 W · 8000 h = 40 000 Wh = 40 kWh.", "Erst in Wh rechnen, dann durch 1000 teilen.")
mc("Welche Einheit steht auf der Stromrechnung für die gelieferte Energie?", ["Kilowattstunde (kWh)", "Kilowatt (kW)", "Volt (V)", "Ampere (A)"], 0,
   "Bezahlt wird die Energie, nicht die Leistung. 1 kWh = 3 600 000 J.", "Energie = Leistung mal Zeit.")
tf("Kilowatt (kW) und Kilowattstunde (kWh) bedeuten dasselbe.", False,
   "Falsch. kW ist eine Leistung (wie schnell Energie umgesetzt wird), kWh ist eine Energiemenge.", "Eine der Einheiten enthält eine Zeit.")
match("Ordne jedem Gerät eine typische Leistung zu.",
      [["LED-Lampe", "etwa 8 W"], ["Laptop", "etwa 50 W"], ["Staubsauger", "etwa 800 W"], ["Wasserkocher", "etwa 2000 W"]],
      "Geräte, die heizen, haben meist eine besonders große Leistung.", "Heizgeräte brauchen viel.")
mc("Eine LED-Lampe (8 W) ersetzt eine Glühlampe (60 W) mit gleicher Helligkeit. Warum spart sie Energie?",
   ["Sie wandelt einen viel größeren Anteil der Energie in Licht um, statt in Wärme.", "Sie leuchtet kürzer.",
    "Sie braucht eine höhere Spannung.", "Sie ist kleiner."], 0,
   "Eine Glühlampe wandelt nur etwa 5 % der Energie in Licht um, der Rest wird Wärme. Eine LED ist viel effizienter.",
   "Wirkungsgrad.")
mc("Was gibt die Energieeffizienzklasse (A bis G) auf einem Kühlschrank an?", ["wie sparsam das Gerät mit Energie umgeht",
   "wie groß das Gerät ist", "wie laut das Gerät ist", "wie alt das Gerät ist"], 0,
   "A steht für sehr sparsam, G für hohen Energiebedarf bei gleicher Leistung des Geräts.", "Effizienz = Sparsamkeit.")
multi("Wie kann man im Haushalt elektrische Energie sparen?", ["Geräte ganz ausschalten statt Standby", "LED statt Glühlampen nutzen",
      "Wäsche an der Luft trocknen", "die Kühlschranktür lange offen lassen"], [0, 1, 2],
      "Jede vermiedene Kilowattstunde spart Geld und schont die Umwelt.", "Eine Antwort verschwendet Energie.")
mc("Was ist ein Halbleiter?", ["ein Stoff, dessen Leitfähigkeit zwischen der von Leitern und Isolatoren liegt und stark von Licht und Temperatur abhängt",
   "ein halb so langer Leiter", "ein Kabel mit nur einer Ader", "ein Metall, das nur halb so gut leitet wie Kupfer"], 0,
   "Silicium und Germanium sind typische Halbleiter. Ihre Leitfähigkeit lässt sich gezielt verändern.", "Weder richtig Leiter noch Isolator.")
short("Welcher Halbleiterstoff wird am häufigsten für Computerchips und Solarzellen verwendet?", ["Silicium", "Silizium", "Si"],
      "Silicium wird aus Quarzsand gewonnen und ist der wichtigste Halbleiter.", "Er steckt im Sand.")
tf("Ein Halbleiter leitet bei höherer Temperatur besser.", True,
   "Richtig. Durch Wärme werden mehr Elektronen frei beweglich. Bei Metallen ist es umgekehrt: Sie leiten bei Wärme schlechter.",
   "Wärme setzt Ladungsträger frei.")
mc("Wie verändert sich der Widerstand eines Fotowiderstands (LDR), wenn mehr Licht auf ihn fällt?", ["Er wird kleiner.",
   "Er wird größer.", "Er bleibt gleich.", "Er wird null und der Fotowiderstand geht kaputt."], 0,
   "Licht setzt im Halbleiter Ladungsträger frei, er leitet besser. So schaltet sich zum Beispiel eine Straßenlampe in der Dämmerung ein.",
   "Mehr Licht → mehr freie Ladungsträger.")
match("Ordne die Halbleiterbauteile ihrer Anwendung zu.",
      [["Leuchtdiode (LED)", "Beleuchtung und Anzeigen"], ["Heißleiter (NTC)", "Temperaturfühler im Thermometer"],
       ["Fotowiderstand (LDR)", "Dämmerungsschalter"], ["Solarzelle", "elektrische Energie aus Sonnenlicht"]],
      "Halbleiter stecken in fast jedem elektronischen Gerät.", "Achte auf die Wörter Licht, Wärme, Leuchten.")
mc("Was macht eine Diode im Stromkreis?", ["Sie lässt Strom nur in eine Richtung durch.", "Sie verstärkt den Strom.",
   "Sie speichert Energie wie ein Akku.", "Sie erzeugt Wechselstrom."], 0,
   "In Durchlassrichtung leitet sie, in Sperrrichtung sperrt sie. Das nutzt man zum Gleichrichten.", "Wie ein Ventil.")
mc("Welche Energieumwandlung findet in einer Solarzelle statt?", ["Strahlungsenergie (Licht) → elektrische Energie",
   "Wärme → Licht", "elektrische Energie → Licht", "chemische Energie → elektrische Energie"], 0,
   "In der Solarzelle setzt Licht im Halbleiter Elektronen frei, die als Strom fließen können (Fotovoltaik).", "Solar = Sonne.")
multi("Wovon hängt die Leistung einer Solarzelle ab?", ["von der Beleuchtungsstärke", "vom Einfallswinkel des Lichts",
      "von Verschattung", "von der Farbe des Hauses daneben"], [0, 1, 2],
      "Am meisten liefert eine Solarzelle, wenn viel Licht senkrecht und ohne Schatten auf sie fällt.", "Licht, Winkel, Schatten.")
mc("Warum werden Solaranlagen in Deutschland meist nach Süden ausgerichtet?", ["weil die Sonne mittags im Süden steht und dort am meisten Licht liefert",
   "weil es im Norden regnet", "damit sie im Winter nicht einfrieren", "weil das Gesetz es verlangt"], 0,
   "Auf der Nordhalbkugel steht die Sonne mittags im Süden. Ost-West-Anlagen liefern dafür morgens und abends mehr.",
   "Wo steht die Sonne mittags?")
tf("Schon ein kleiner Schatten auf einem Teil eines Solarmoduls kann die Leistung des ganzen Moduls deutlich senken.", True,
   "Richtig. Die Zellen sind in Reihe geschaltet. Eine verschattete Zelle bremst den Strom der anderen.",
   "Denk an eine Reihenschaltung.")
calc("Eine Solaranlage liefert im Jahr 4500 kWh. Ein Haushalt braucht 3000 kWh. Wie viel kWh bleiben übrig?", "1500 kWh",
     "4500 kWh − 3000 kWh = 1500 kWh. Sie können ins Netz eingespeist oder gespeichert werden.", "Subtrahiere.")
mc("Was zeigt eine Tageslastkurve?", ["wie viel elektrische Leistung im Netz zu jeder Tageszeit gebraucht wird",
   "wie warm es an einem Tag ist", "wie viele Autos fahren", "wann die Sonne aufgeht"], 0,
   "Der Bedarf ist nachts klein und mittags und abends groß. Die Kraftwerke müssen sich danach richten.", "Last = Bedarf im Netz.")
mc("Warum müssen im Stromnetz Erzeugung und Verbrauch in jedem Moment gleich groß sein?", ["sonst ändert sich die Netzfrequenz und das Netz wird instabil",
   "sonst wird der Strom teurer", "weil Strom sonst verloren geht und die Kabel leer werden", "das ist gar nicht nötig"], 0,
   "Ist zu wenig Leistung im Netz, sinkt die Frequenz unter 50 Hz, bei zu viel steigt sie. Netzbetreiber regeln ständig nach.",
   "Denk an die 50 Hz.")
multi("Womit kann man elektrische Energie für später speichern?", ["Akku bzw. Batteriespeicher", "Pumpspeicherkraftwerk",
      "Wasserstoff aus Elektrolyse", "Glühlampe"], [0, 1, 2],
      "Speicher gleichen Schwankungen von Wind und Sonne aus. Eine Glühlampe speichert nichts.", "Eins davon verbraucht nur.")
mc("Wie funktioniert ein Pumpspeicherkraftwerk?", ["Bei Überschuss wird Wasser nach oben gepumpt, bei Bedarf fließt es durch Turbinen wieder herab.",
   "Es verbrennt Wasser.", "Es speichert Strom in Kabeln.", "Es kühlt Wasser zu Eis."], 0,
   "Elektrische Energie wird als Lageenergie des Wassers gespeichert und bei Bedarf zurückgewonnen.", "Lageenergie.")
match("Ordne jedem Kraftwerk die Energieform zu, mit der es arbeitet.",
      [["Windkraftanlage", "Bewegungsenergie der Luft"], ["Wasserkraftwerk", "Lageenergie und Bewegungsenergie des Wassers"],
       ["Kohlekraftwerk", "chemische Energie des Brennstoffs"], ["Solaranlage", "Strahlungsenergie der Sonne"]],
      "Fast alle Kraftwerke treiben am Ende einen Generator an, die Solaranlage braucht keinen.", "Woher kommt die Energie?")
order("Ordne die Energieumwandlungen in einem Kohlekraftwerk.",
      ["chemische Energie der Kohle", "thermische Energie (heißer Dampf)", "Bewegungsenergie der Turbine", "elektrische Energie aus dem Generator"],
      "Verbrennen, Dampf erzeugen, Turbine drehen, Generator antreiben. Dabei geht viel Energie als Abwärme verloren.", "Erst verbrennen.")
mc("Was zeigt ein Energieflussdiagramm (Sankey-Diagramm)?", ["wie viel zugeführte Energie in nutzbare Energie und in Verluste umgewandelt wird",
   "den Weg der Stromkabel", "die Höhe der Strompreise", "die Lage der Kraftwerke"], 0,
   "Die Breite der Pfeile zeigt die Größe der Energiebeträge.", "Pfeile verschiedener Breite.")
calc("Ein Kraftwerk erhält 1000 MJ chemische Energie und gibt 400 MJ elektrische Energie ab. Wie groß ist der Wirkungsgrad in %?", "40 %",
     "η = 400 MJ : 1000 MJ = 0,4 = 40 %.", "Nutzenergie geteilt durch zugeführte Energie.")
mc("Was ist ein Vorteil von Wind- und Solarenergie?", ["Sie verursachen im Betrieb kein Kohlenstoffdioxid.",
   "Sie liefern immer gleich viel Energie.", "Sie brauchen keine Fläche.", "Sie funktionieren nachts besser."], 0,
   "Ein Nachteil ist die schwankende Einspeisung. Darum braucht man Speicher und ein gut ausgebautes Netz.", "Denk ans Klima.")
mc("Was ist ein Nachteil von Wind- und Solarenergie?", ["Die Einspeisung schwankt mit Wetter und Tageszeit.",
   "Sie erzeugen viel Abgas.", "Ihre Brennstoffe sind teuer.", "Sie erzeugen radioaktiven Abfall."], 0,
   "Wind weht nicht immer und die Sonne scheint nachts nicht. Speicher und Netze gleichen das aus.", "Wetterabhängig.")
mc("Was ist ein dynamischer Stromtarif?", ["Der Preis pro kWh ändert sich je nach Angebot und Nachfrage im Laufe des Tages.",
   "Man zahlt für jedes Gerät einzeln.", "Strom ist nachts verboten.", "Der Preis gilt nur für Elektroautos."], 0,
   "So lohnt es sich, Geräte dann laufen zu lassen, wenn viel Wind- und Sonnenstrom im Netz ist.", "Dynamisch = veränderlich.")
short("Wie heißt die Einheit der elektrischen Leistung?", ["Watt", "W"], "Benannt nach James Watt. 1 kW = 1000 W.", "Benannt nach dem Erfinder einer verbesserten Dampfmaschine.")
short("Wie nennt man die Gewinnung von elektrischer Energie aus Licht mit Solarzellen?", ["Fotovoltaik", "Photovoltaik", "PV"],
      "Foto (Licht) und Volt (Spannung). Solarthermie dagegen erwärmt Wasser.", "Licht + Spannung.")
tf("Auf der Stromrechnung steht ein Zählerstand. Der Verbrauch ist die Differenz zwischen neuem und altem Zählerstand.", True,
   "Richtig. Der Stromzähler zählt die gelieferten Kilowattstunden fortlaufend.", "Neu minus alt.")
calc("Der Zählerstand war am 1. Januar 12 480 kWh und am 31. Dezember 14 980 kWh. Wie viel Energie wurde verbraucht?", "2500 kWh",
     "14 980 kWh − 12 480 kWh = 2500 kWh.", "Neuer Stand minus alter Stand.")
mc("Welche Aufgabe hat ein Umspannwerk?", ["Es wandelt mit Transformatoren die Spannung zwischen den Netzebenen um.",
   "Es erzeugt elektrische Energie.", "Es speichert Strom für den Winter.", "Es misst den Verbrauch der Haushalte."], 0,
   "Zwischen Höchstspannungs-, Hochspannungs-, Mittelspannungs- und Niederspannungsnetz wird umgespannt.", "Umspannen = Spannung ändern.")
free("Ben will seinem Opa erklären, warum man Geräte nicht im Standby lassen sollte. Schreibe eine kurze Erklärung mit einer Beispielrechnung.",
     "Auch im Standby nimmt ein Gerät Leistung auf, zum Beispiel 5 W. Das ist rund um die Uhr: 5 W · 24 h · 365 ≈ 44 kWh im Jahr. "
     "Bei 0,35 € pro kWh sind das etwa 15 € pro Gerät und Jahr, ohne dass man es nutzt. Mit einer abschaltbaren Steckerleiste spart man das.",
     ["Standby braucht Leistung", "Rechnung E = P · t", "Umrechnung in Kosten", "Lösungsvorschlag (ausschalten, Steckerleiste)"])

# ------------------------------------------------------------------ Kl. 9: Bewegungen beschreiben (48)
TOPICS.append({"id": "bewegungen", "name": "Bewegungen beschreiben: gleichförmig, beschleunigt, Kreis und Wurf", "grade": "9"})
topic("bewegungen")
mc("Jonas sitzt im fahrenden Zug. Ist er in Ruhe oder in Bewegung?", ["Das hängt vom Bezugssystem ab.",
   "Er ist immer in Ruhe.", "Er ist immer in Bewegung.", "Weder noch."], 0,
   "Gegenüber dem Zug ruht er, gegenüber den Bahngleisen bewegt er sich. Bewegung ist immer relativ zu einem Bezugssystem.",
   "Von wo aus betrachtet?")
tf("Ob ein Körper ruht oder sich bewegt, hängt davon ab, von wo aus man ihn betrachtet.", True,
   "Richtig. Man muss immer ein Bezugssystem angeben, meist die Erdoberfläche.", "Bezugssystem.")
match("Ordne jeder Bewegungsform ein Beispiel zu.",
      [["geradlinige Bewegung", "ein Aufzug fährt nach oben"], ["Kreisbewegung", "ein Kettenkarussell dreht sich"],
       ["Schwingung", "eine Schaukel pendelt hin und her"], ["Wurfbewegung", "ein Basketball fliegt zum Korb"]],
      "Man unterscheidet Bewegungen nach der Form der Bahn.", "Achte auf die Form der Bahn.")
match("Ordne jeder Bewegungsart ihre Beschreibung zu.",
      [["gleichförmig", "Die Geschwindigkeit bleibt gleich."], ["beschleunigt", "Die Geschwindigkeit nimmt zu."],
       ["verzögert", "Die Geschwindigkeit nimmt ab."]],
      "Auch Bremsen ist physikalisch eine Beschleunigung, nur mit negativem Vorzeichen.", "Was passiert mit v?")
cloze("Bei der gleichförmigen Bewegung gilt s = ___ · ___.", [["v"], ["t"]], "Weg = Geschwindigkeit mal Zeit.", "Weg = …")
calc("Ein Auto fährt 15 s lang mit konstant 20 m/s. Welchen Weg legt es zurück?", "300 m", "s = v · t = 20 m/s · 15 s = 300 m.", "s = v · t")
calc("Rechne 72 km/h in m/s um.", "20 m/s", "72 : 3,6 = 20, also 72 km/h = 20 m/s.", "Teile durch 3,6.")
calc("Rechne 25 m/s in km/h um.", "90 km/h", "25 · 3,6 = 90, also 25 m/s = 90 km/h.", "Multipliziere mit 3,6.")
calc("Ein Radfahrer fährt gleichförmig 6 m/s. Wie lange braucht er für 1,2 km (in Sekunden)?", "200 s",
     "t = s : v = 1200 m : 6 m/s = 200 s.", "Erst 1,2 km in m umrechnen.")
mc("Wie sieht das Weg-Zeit-Diagramm einer gleichförmigen Bewegung aus?", ["eine schräge Gerade durch den Ursprung",
   "eine waagerechte Linie", "eine nach oben gekrümmte Kurve (Parabel)", "eine senkrechte Linie"], 0,
   "Der Weg wächst gleichmäßig mit der Zeit. Je steiler die Gerade, desto größer die Geschwindigkeit.", "Gleich viel Weg in gleicher Zeit.")
mc("Wie sieht das Geschwindigkeit-Zeit-Diagramm einer gleichförmigen Bewegung aus?", ["eine waagerechte Linie",
   "eine schräge Gerade durch den Ursprung", "eine Parabel", "eine fallende Kurve"], 0,
   "v ist konstant, also bleibt die Linie auf einer Höhe.", "v ändert sich nicht.")
mc("Im s-t-Diagramm sind zwei Geraden eingezeichnet: A ist steiler als B. Was folgt daraus?", ["A ist schneller als B.",
   "B ist schneller als A.", "Beide sind gleich schnell.", "A steht still."], 0,
   "Die Steigung im s-t-Diagramm ist die Geschwindigkeit.", "Steigung = Weg pro Zeit.")
mc("Was gibt im v-t-Diagramm die Fläche unter der Kurve an?", ["den zurückgelegten Weg", "die Beschleunigung", "die Masse", "die Kraft"], 0,
   "Bei konstantem v ist die Fläche ein Rechteck v · t, und das ist der Weg.", "v · t = ?")
cloze("Die Beschleunigung gibt an, wie schnell sich die ___ ändert. Ihre Einheit ist ___.",
      [["Geschwindigkeit"], ["m/s²", "Meter pro Sekunde zum Quadrat", "m/s2", "Meter pro Quadratsekunde"]],
      "a = Δv : Δt. 3 m/s² bedeutet: Die Geschwindigkeit wächst jede Sekunde um 3 m/s.", "a = Δv : Δt")
calc("Ein Auto beschleunigt in 9 s aus dem Stand auf 27 m/s. Wie groß ist die Beschleunigung?", "3 m/s²",
     "a = Δv : Δt = 27 m/s : 9 s = 3 m/s².", "a = Δv : Δt")
calc("Ein Motorrad beschleunigt aus dem Stand 5 s lang mit 2 m/s². Wie schnell ist es dann?", "10 m/s",
     "v = a · t = 2 m/s² · 5 s = 10 m/s.", "v = a · t")
calc("Wie weit kommt das Motorrad aus der vorigen Aufgabe (a = 2 m/s², 5 s, Start aus dem Stand) in dieser Zeit?", "25 m",
     "s = a/2 · t² = 1 m/s² · 25 s² = 25 m.", "s = a/2 · t²")
calc("Ein Zug fährt aus dem Stand mit a = 0,5 m/s² an. Welchen Weg hat er nach 20 s zurückgelegt?", "100 m",
     "s = 0,5 : 2 · 20² m = 0,25 · 400 m = 100 m.", "s = a/2 · t²")
calc("Ein Auto bremst gleichmäßig von 20 m/s bis zum Stillstand mit 4 m/s². Wie lange dauert das Bremsen (in s)?", "5 s",
     "t = v : a = 20 m/s : 4 m/s² = 5 s.", "t = v : a")
calc("Wie lang ist der Bremsweg des Autos aus der vorigen Aufgabe (von 20 m/s mit 4 m/s² bis zum Stillstand)?", "50 m",
     "s = v² : (2a) = 400 : 8 m = 50 m. Oder: s = a/2 · t² = 2 · 25 m = 50 m.", "s = a/2 · t² mit t = 5 s")
mc("Wie sieht das s-t-Diagramm einer gleichmäßig beschleunigten Bewegung aus dem Stand aus?", ["eine nach oben gekrümmte Kurve (Parabelast)",
   "eine waagerechte Gerade", "eine schräge Gerade", "eine fallende Gerade"], 0,
   "Der Weg wächst mit dem Quadrat der Zeit: doppelte Zeit, vierfacher Weg.", "s = a/2 · t²")
mc("Wie sieht das v-t-Diagramm einer gleichmäßig beschleunigten Bewegung aus dem Stand aus?", ["eine schräge Gerade durch den Ursprung",
   "eine waagerechte Linie", "eine Parabel", "eine senkrechte Linie"], 0,
   "v = a · t wächst gleichmäßig. Die Steigung der Geraden ist die Beschleunigung.", "v = a · t")
tf("Wird die Zeit bei einer gleichmäßig beschleunigten Bewegung aus dem Stand verdoppelt, verdoppelt sich auch der Weg.", False,
   "Falsch. s = a/2 · t²: Bei doppelter Zeit wird der Weg viermal so groß.", "Achte auf das Quadrat.")
tf("Bei einer gleichmäßig beschleunigten Bewegung aus dem Stand wächst die Geschwindigkeit proportional zur Zeit.", True,
   "Richtig. v = a · t, doppelte Zeit bedeutet doppelte Geschwindigkeit.", "v = a · t")
mc("Was ist der freie Fall?", ["eine gleichmäßig beschleunigte Bewegung ohne Luftwiderstand mit a = g ≈ 9,81 m/s²",
   "eine gleichförmige Bewegung nach unten", "eine Bewegung, bei der schwere Körper schneller fallen", "ein Fall mit Fallschirm"], 0,
   "Ohne Luft fallen alle Körper gleich schnell, egal wie schwer sie sind.", "Ohne Luftwiderstand.")
tf("Im luftleeren Raum fallen eine Feder und eine Stahlkugel gleich schnell.", True,
   "Richtig. Das zeigt der Fallröhrenversuch und auch ein berühmtes Experiment auf dem Mond (Apollo 15).", "Ohne Luft.")
calc("Ein Stein fällt frei. Wie schnell ist er nach 2 s? Rechne mit g = 10 m/s².", "20 m/s", "v = g · t = 10 m/s² · 2 s = 20 m/s.", "v = g · t")
calc("Ein Stein fällt 3 s lang frei. Welche Strecke hat er zurückgelegt? Rechne mit g = 10 m/s².", "45 m",
     "s = g/2 · t² = 5 m/s² · 9 s² = 45 m.", "s = g/2 · t²")
calc("Mia lässt einen Stein in einen Brunnen fallen und hört ihn nach 2 s aufschlagen. Wie tief ist der Brunnen ungefähr? Rechne mit g = 10 m/s² und vernachlässige die Schalllaufzeit.",
     "20 m", "s = g/2 · t² = 5 m/s² · 4 s² = 20 m.", "s = g/2 · t²")
mc("Warum fällt ein Blatt Papier langsamer als ein Apfel?", ["wegen des Luftwiderstands", "weil Papier keine Masse hat",
   "weil die Gravitation auf Papier nicht wirkt", "weil Äpfel magnetisch sind"], 0,
   "Zerknüllt man das Papier zu einer Kugel, fällt es fast so schnell wie der Apfel.", "Was fehlt im Vakuum?")
cloze("Bei der gleichförmigen Kreisbewegung gilt für die Bahngeschwindigkeit v = 2 · π · ___ : ___.", [["r"], ["T"]],
      "In einer Umlaufzeit T legt der Körper den Kreisumfang 2πr zurück.", "Umfang geteilt durch Umlaufzeit.")
calc("Ein Karussellsitz bewegt sich auf einem Kreis mit r = 5 m und braucht für eine Runde 10 s. Berechne die Bahngeschwindigkeit. Rechne mit π = 3,14.",
     "3,14 m/s", "v = 2 · π · r : T = 2 · 3,14 · 5 m : 10 s = 3,14 m/s.", "v = 2πr : T")
calc("Eine Waschmaschine schleudert mit 1200 Umdrehungen pro Minute. Wie viele Umdrehungen sind das pro Sekunde?", "20",
     "1200 : 60 = 20 Umdrehungen pro Sekunde (n = 20 s⁻¹).", "Eine Minute hat 60 s.", alt=["20 pro Sekunde", "20 Umdrehungen", "20 1/s"])
calc("Ein Rad dreht sich 4-mal pro Sekunde. Wie groß ist die Umlaufzeit T in Sekunden?", "0,25 s",
     "T = 1 : n = 1 : 4 s⁻¹ = 0,25 s.", "T = 1 : n")
match("Ordne die Größen der Kreisbewegung ihrer Bedeutung zu.",
      [["Umlaufzeit T", "Zeit für eine volle Umdrehung"], ["Drehzahl n", "Anzahl der Umdrehungen pro Zeit"],
       ["Bahngeschwindigkeit v", "Weg auf der Kreisbahn pro Zeit"], ["Radius r", "Abstand zum Mittelpunkt"]],
      "Zwischen Umlaufzeit und Drehzahl gilt n = 1 : T.", "n und T sind Kehrwerte.")
tf("Bei einer gleichförmigen Kreisbewegung ändert sich ständig die Richtung der Geschwindigkeit.", True,
   "Richtig. Der Betrag bleibt gleich, die Richtung zeigt immer tangential zur Bahn und ändert sich ständig.", "Betrag und Richtung.")
mc("Zwei Kinder sitzen auf einem Karussell, Lea außen, Ben innen. Wer hat die größere Bahngeschwindigkeit?", ["Lea, weil ihr Kreis größer ist",
   "Ben", "beide gleich", "keiner von beiden bewegt sich"], 0,
   "Beide haben dieselbe Umlaufzeit, aber Lea legt in dieser Zeit einen längeren Weg zurück.", "v = 2πr : T")
mc("Was versteht man unter Superposition von Bewegungen?", ["Eine Bewegung setzt sich aus Teilbewegungen zusammen, die sich nicht gegenseitig stören.",
   "Zwei Körper stoßen zusammen.", "Ein Körper ist schneller als das Licht.", "Eine Bewegung hört plötzlich auf."], 0,
   "Beim waagerechten Wurf überlagern sich eine gleichförmige Bewegung nach vorn und der freie Fall nach unten.", "Überlagerung.")
mc("Aus welchen Teilbewegungen setzt sich der waagerechte Wurf zusammen?", ["gleichförmige Bewegung waagerecht und freier Fall senkrecht",
   "zwei Kreisbewegungen", "nur freier Fall", "gleichförmige Bewegung nach oben und nach unten"], 0,
   "Waagerecht wirkt keine Kraft (ohne Luft), senkrecht zieht die Gewichtskraft.", "Waagerecht + senkrecht.")
tf("Eine Kugel wird waagerecht vom Tisch gestoßen, eine zweite fällt zur gleichen Zeit aus derselben Höhe einfach herunter. Beide kommen (ohne Luftwiderstand) gleichzeitig am Boden an.", True,
   "Richtig. Die senkrechte Bewegung ist bei beiden ein freier Fall. Die waagerechte Bewegung ändert daran nichts.", "Superposition.")
calc("Ein Ball rollt mit 8 m/s waagerecht über die Kante einer 5 m hohen Mauer. Nach welcher Zeit landet er (g = 10 m/s²)?", "1 s",
     "5 m = 5 m/s² · t², also t² = 1 s², t = 1 s.", "Nur die Fallhöhe bestimmt die Flugzeit: h = g/2 · t²")
calc("Wie weit vom Fuß der Mauer landet der Ball aus der vorigen Aufgabe (8 m/s waagerecht, Flugzeit 1 s)?", "8 m",
     "Waagerechter Weg: s = v · t = 8 m/s · 1 s = 8 m.", "Waagerecht ist die Bewegung gleichförmig.")
mc("Wie heißt die Bahnkurve beim waagerechten Wurf?", ["Parabel (Wurfparabel)", "Kreis", "Gerade", "Spirale"], 0,
   "Waagerecht wächst der Weg linear, senkrecht quadratisch mit der Zeit, das ergibt eine Parabel.", "Wie der Graph von y = x².")
calc("Ein Auto fährt 54 km/h. Der Fahrer reagiert nach 1 s. Wie lang ist der Reaktionsweg in Metern?", "15 m",
     "54 km/h = 15 m/s. In 1 s fährt das Auto noch ungebremst 15 m.", "Erst in m/s umrechnen.")
mc("Warum verlängert Ablenkung durch das Handy beim Radfahren den Anhalteweg?", ["Die Reaktionszeit wird länger, man fährt länger ungebremst.",
   "Das Handy macht das Rad schwerer.", "Die Bremsen werden schwächer.", "Das stimmt nicht."], 0,
   "Anhalteweg = Reaktionsweg + Bremsweg. Der Reaktionsweg wächst mit jeder Sekunde Ablenkung.", "Anhalteweg = Reaktionsweg + Bremsweg")
order("Ordne nach der Geschwindigkeit, die kleinste zuerst.", ["Fußgänger (5 km/h)", "Radfahrer (5 m/s)", "Auto in der Stadt (50 km/h)",
      "ICE (300 km/h)"], "5 m/s = 18 km/h. Fußgänger 5 km/h < Rad 18 km/h < Auto 50 km/h < ICE 300 km/h.", "Rechne alles in km/h um.")
short("Wie heißt die Größe, die angibt, wie schnell sich die Geschwindigkeit ändert?", ["Beschleunigung"],
      "Formelzeichen a von lateinisch accelerare.", "Formelzeichen a.")
short("Welches Formelzeichen hat die Fallbeschleunigung?", ["g"], "Auf der Erde ist g ≈ 9,81 m/s².", "Ein kleiner Buchstabe.")
free("Beschreibe, wie man mit einem Smartphone-Video die Bewegung eines rollenden Balls untersuchen kann und wie man erkennt, ob sie gleichförmig ist.",
     "Man filmt den Ball neben einem Maßstab und wertet das Video Bild für Bild aus. Für jeden Zeitpunkt notiert man den Ort. "
     "Dann zeichnet man ein s-t-Diagramm. Liegen die Punkte auf einer Geraden, ist die Bewegung gleichförmig; ist die Kurve gekrümmt, ist sie beschleunigt.",
     ["Video mit Maßstab", "Ort und Zeit ablesen", "s-t-Diagramm", "Gerade = gleichförmig"])

# ------------------------------------------------------------------ Kl. 9: Kraft als Ursache für Bewegungen (48)
TOPICS.append({"id": "newton", "name": "Kraft als Ursache für Bewegungen (Newton)", "grade": "9"})
topic("newton")
mc("Was kann eine Kraft bei einem Körper bewirken?", ["seine Geschwindigkeit nach Betrag oder Richtung ändern oder ihn verformen",
   "nur seine Farbe ändern", "nur seine Masse ändern", "gar nichts, wenn er sich bewegt"], 0,
   "Kräfte erkennt man an ihren Wirkungen: Bewegungsänderung oder Verformung.", "Zwei Arten von Wirkungen.")
mc("Wie stellt man eine Kraft zeichnerisch dar?", ["als Pfeil: Länge = Betrag, Richtung = Richtung der Kraft, Beginn = Angriffspunkt",
   "als Kreis", "als Zahl ohne Einheit", "als Wellenlinie"], 0,
   "Die Kraft ist eine gerichtete (vektorielle) Größe. Dazu braucht man einen Maßstab, z. B. 1 cm ≙ 10 N.", "Gerichtete Größe.")
cloze("Das Trägheitsgesetz: Ein Körper bleibt in Ruhe oder in gleichförmiger geradliniger Bewegung, solange keine ___ auf ihn wirkt.",
      [["Kraft", "resultierende Kraft", "äußere Kraft", "aeussere Kraft"]],
      "Das ist das erste newtonsche Gesetz. Um eine Bewegung zu ändern, braucht man eine Kraft.", "Was braucht man, um eine Bewegung zu ändern?")
mc("Warum soll man im Auto immer angeschnallt sein?", ["Beim plötzlichen Bremsen bewegt sich der Körper wegen seiner Trägheit weiter nach vorn.",
   "Weil der Gurt das Auto schneller macht.", "Weil man sonst nach hinten fällt.", "Damit man besser sitzt."], 0,
   "Der Gurt übt die Kraft aus, die den Körper zusammen mit dem Auto abbremst.", "Trägheit.")
tf("Ein Puck auf glattem Eis gleitet lange weiter, weil auf ihn kaum Reibungskraft wirkt.", True,
   "Richtig. Ohne Reibung würde er nach dem Trägheitsgesetz immer weitergleiten.", "Trägheitsgesetz.")
mc("Ein Bus fährt plötzlich an. Was passiert mit den stehenden Fahrgästen?", ["Sie kippen nach hinten.", "Sie kippen nach vorn.",
   "Nichts.", "Sie springen nach oben."], 0,
   "Ihr Körper will in Ruhe bleiben, während sich der Bus nach vorn bewegt. Darum scheinen sie nach hinten zu kippen.", "Trägheit.")
cloze("Das newtonsche Grundgesetz lautet F = ___ · ___.", [["m"], ["a"]],
      "Kraft = Masse mal Beschleunigung. 1 N ist die Kraft, die 1 kg mit 1 m/s² beschleunigt.", "Masse und Beschleunigung.")
calc("Ein Auto mit der Masse 1000 kg wird mit 2 m/s² beschleunigt. Welche Kraft ist dafür nötig?", "2000 N",
     "F = m · a = 1000 kg · 2 m/s² = 2000 N.", "F = m · a")
calc("Auf einen Wagen der Masse 1200 kg wirkt eine resultierende Kraft von 600 N. Wie groß ist die Beschleunigung?", "0,5 m/s²",
     "a = F : m = 600 N : 1200 kg = 0,5 m/s².", "a = F : m")
calc("Eine Kraft von 30 N beschleunigt einen Körper mit 6 m/s². Wie groß ist seine Masse?", "5 kg",
     "m = F : a = 30 N : 6 m/s² = 5 kg.", "m = F : a")
calc("Ein Radfahrer (mit Rad 80 kg) beschleunigt mit 1,5 m/s². Welche resultierende Kraft wirkt?", "120 N",
     "F = 80 kg · 1,5 m/s² = 120 N.", "F = m · a")
calc("Welche Gewichtskraft wirkt auf einen Körper mit 50 kg? Rechne mit g = 10 N/kg.", "500 N", "F_G = m · g = 50 kg · 10 N/kg = 500 N.", "F_G = m · g")
mc("Was passiert mit der Beschleunigung, wenn man dieselbe Kraft auf einen doppelt so schweren Wagen wirken lässt?", ["Sie halbiert sich.",
   "Sie verdoppelt sich.", "Sie bleibt gleich.", "Sie wird null."], 0, "a = F : m. Doppelte Masse bedeutet halbe Beschleunigung.", "a = F : m")
mc("Was passiert mit der Beschleunigung eines Körpers, wenn man die Kraft verdreifacht?", ["Sie verdreifacht sich.",
   "Sie wird ein Drittel so groß.", "Sie bleibt gleich.", "Sie verneunfacht sich."], 0, "a ist proportional zu F.", "a = F : m")
tf("Ein Körper, der sich mit konstanter Geschwindigkeit geradeaus bewegt, braucht keine resultierende Kraft.", True,
   "Richtig. Alle Kräfte heben sich auf. Nur Änderungen der Geschwindigkeit brauchen eine resultierende Kraft.", "Trägheitsgesetz.")
cloze("Das Wechselwirkungsgesetz: Übt ein Körper A eine Kraft auf B aus, so übt B auf A eine gleich große, ___ gerichtete Kraft aus.",
      [["entgegengesetzt", "entgegen", "umgekehrt"]], "Kraft und Gegenkraft (actio = reactio) wirken immer auf verschiedene Körper.",
      "Actio und Reactio.")
multi("Welche Vorgänge erklärt man mit dem Wechselwirkungsgesetz?", ["Eine Rakete stößt Gas nach hinten aus und fliegt nach vorn.",
      "Beim Abstoßen vom Boot bewegt sich das Boot zurück.", "Ein Schwimmer drückt das Wasser nach hinten und kommt voran.",
      "Ein Stein liegt ruhig auf dem Tisch, ohne dass irgendeine Kraft wirkt."], [0, 1, 2],
      "Immer wirkt eine Kraft auf den einen und die Gegenkraft auf den anderen Körper. Auf einen ruhenden Stein wirken Kräfte, die sich aufheben.",
      "Kraft und Gegenkraft.")
mc("Ben steht auf einem Skateboard und wirft einen schweren Ball nach vorn. Was passiert?", ["Ben rollt nach hinten.",
   "Ben rollt nach vorn.", "Ben bleibt stehen.", "Ben springt hoch."], 0,
   "Ben drückt den Ball nach vorn, der Ball drückt Ben mit gleich großer Kraft nach hinten.", "Wechselwirkung.")
match("Ordne die newtonschen Gesetze zu.",
      [["1. Gesetz", "Trägheitsgesetz"], ["2. Gesetz", "Grundgesetz F = m · a"], ["3. Gesetz", "Wechselwirkungsgesetz"]],
      "Isaac Newton veröffentlichte die Gesetze 1687 in seinem Werk „Principia“.", "Trägheit kommt zuerst.")
calc("Zwei Jungen ziehen in dieselbe Richtung an einem Schlitten, mit 30 N und 40 N. Wie groß ist die resultierende Kraft?", "70 N",
     "Gleiche Richtung: Die Kräfte werden addiert. 30 N + 40 N = 70 N.", "Gleiche Richtung → addieren.")
calc("Beim Tauziehen zieht Team A mit 800 N nach links, Team B mit 750 N nach rechts. Wie groß ist die resultierende Kraft (Betrag)?", "50 N",
     "Entgegengesetzte Richtungen: subtrahieren. 800 N − 750 N = 50 N nach links.", "Entgegengesetzt → subtrahieren.")
calc("Zwei Kräfte von 30 N und 40 N greifen im rechten Winkel an einem Körper an. Wie groß ist die resultierende Kraft?", "50 N",
     "Kräfteparallelogramm: F = √(30² + 40²) N = √2500 N = 50 N.", "Satz des Pythagoras.")
mc("Wie bestimmt man zeichnerisch die Resultierende zweier Kräfte, die in verschiedene Richtungen zeigen?", ["mit einem Kräfteparallelogramm",
   "mit einem Kreis", "indem man die Pfeile nebeneinander legt und die Längen addiert", "gar nicht"], 0,
   "Die Diagonale des Parallelogramms aus beiden Kraftpfeilen ist die resultierende Kraft.", "Superposition.")
tf("Zwei gleich große, entgegengesetzt gerichtete Kräfte an einem Körper heben sich auf. Man sagt: Kräftegleichgewicht.", True,
   "Richtig. Die resultierende Kraft ist null. Der Körper ändert seine Bewegung nicht.", "Resultierende = 0.")
mc("In welche zwei Teilkräfte zerlegt man die Gewichtskraft auf einer geneigten Ebene?", ["Hangabtriebskraft und Normalkraft",
   "Reibungskraft und Auftriebskraft", "Zugkraft und Druckkraft", "Federkraft und Magnetkraft"], 0,
   "Die Hangabtriebskraft wirkt parallel zur Ebene nach unten, die Normalkraft drückt senkrecht auf die Ebene.", "Parallel und senkrecht zur Ebene.")
mc("Wie ändert sich die Hangabtriebskraft, wenn die Ebene steiler wird?", ["Sie wird größer.", "Sie wird kleiner.",
   "Sie bleibt gleich.", "Sie wird null."], 0,
   "Je steiler die Ebene, desto größer die Hangabtriebskraft und desto kleiner die Normalkraft.", "Denk an eine steile Rodelbahn.")
calc("Auf einer geneigten Ebene gilt F_H = F_G · h : l. Ein Wagen hat die Gewichtskraft 600 N, die Ebene ist 3 m lang und 1 m hoch. Wie groß ist die Hangabtriebskraft?",
     "200 N", "F_H = 600 N · 1 m : 3 m = 200 N.", "F_H = F_G · h : l")
calc("Ein Kasten mit der Gewichtskraft 100 N liegt auf einer Rampe mit 30° Neigung. Wie groß ist die Hangabtriebskraft? (sin 30° = 0,5)", "50 N",
     "F_H = F_G · sin α = 100 N · 0,5 = 50 N.", "F_H = F_G · sin α")
tf("Auf einer waagerechten Ebene ist die Hangabtriebskraft null.", True,
   "Richtig. Ohne Neigung zieht die Gewichtskraft nur senkrecht nach unten, es gibt keine Teilkraft entlang der Ebene.", "Neigungswinkel 0°.")
mc("Welche Kraft hält einen Körper auf einer Kreisbahn?", ["die Radialkraft (Zentripetalkraft), die zum Mittelpunkt zeigt",
   "eine Kraft, die nach außen zeigt", "gar keine Kraft", "die Auftriebskraft"], 0,
   "Ohne Kraft zum Mittelpunkt würde sich der Körper geradeaus weiterbewegen (Trägheit).", "Radius → Mittelpunkt.")
cloze("Für die Radialkraft gilt F = m · ___² : ___.", [["v"], ["r"]],
      "F_r = m · v² : r. Doppelte Geschwindigkeit bedeutet vierfache Radialkraft.", "Masse, Geschwindigkeit, Radius.")
calc("Ein Ball mit 2 kg wird an einer Schnur mit 3 m/s auf einem Kreis mit r = 1,5 m herumgeschleudert. Wie groß ist die Radialkraft?", "12 N",
     "F = m · v² : r = 2 kg · 9 m²/s² : 1,5 m = 12 N.", "F = m · v² : r")
calc("Ein Auto (1000 kg) fährt mit 10 m/s durch eine Kurve mit r = 50 m. Welche Radialkraft ist nötig?", "2000 N",
     "F = 1000 kg · 100 m²/s² : 50 m = 2000 N.", "F = m · v² : r")
mc("Ein Auto fährt doppelt so schnell durch dieselbe Kurve. Wie ändert sich die nötige Radialkraft?", ["Sie wird viermal so groß.",
   "Sie wird doppelt so groß.", "Sie bleibt gleich.", "Sie halbiert sich."], 0,
   "F ~ v². Darum ist zu schnelles Fahren in Kurven so gefährlich.", "v steht im Quadrat.")
mc("Welche Kraft liefert die Radialkraft, wenn ein Auto durch eine Kurve fährt?", ["die Haftreibung zwischen Reifen und Straße",
   "der Motor", "der Fahrtwind", "die Gewichtskraft"], 0,
   "Bei Glatteis ist die Haftreibung zu klein, das Auto rutscht geradeaus weiter aus der Kurve.", "Was fehlt bei Glatteis?")
mc("Lässt man beim Hammerwurf los, wohin fliegt der Hammer?", ["tangential, also in Richtung der Geschwindigkeit im Moment des Loslassens",
   "genau nach außen vom Mittelpunkt weg", "zum Mittelpunkt", "senkrecht nach oben"], 0,
   "Ohne Radialkraft bewegt er sich nach dem Trägheitsgesetz geradeaus in Richtung seiner momentanen Geschwindigkeit.", "Trägheitsgesetz.")
tf("Fährt ein Auto mit konstantem Tempo durch eine Kurve, wird es beschleunigt.", True,
   "Richtig. Die Richtung der Geschwindigkeit ändert sich, dafür ist eine Kraft nötig. Das ist auch eine Beschleunigung.", "Richtung zählt.")
mc("Was beschreibt die Masse eines Körpers unter anderem?", ["seine Trägheit", "seine Farbe", "seine Temperatur", "seine Geschwindigkeit"], 0,
   "Je größer die Masse, desto schwerer lässt sich die Bewegung des Körpers ändern.", "Ein voller Einkaufswagen …")
short("Wie heißt die Einheit der Kraft?", ["Newton", "N"], "1 N = 1 kg · m/s². Benannt nach Isaac Newton.", "Benannt nach einem englischen Physiker.")
short("Wie nennt man die Kraft, die einen Körper auf einer Kreisbahn zum Mittelpunkt hin zieht?", ["Radialkraft", "Zentripetalkraft"],
      "Radial = in Richtung des Radius. Zentripetal = zum Zentrum strebend.", "Radius …")
short("Wie heißt die Kraft, die einen Körper auf einer geneigten Ebene parallel zur Ebene nach unten zieht?", ["Hangabtriebskraft"],
      "Sie ist eine Teilkraft der Gewichtskraft.", "Hang …")
order("Ordne die Schritte, um die Beschleunigung eines Wagens zu berechnen.", ["Kräfte auf den Wagen einzeichnen",
      "resultierende Kraft bestimmen", "Masse des Wagens bestimmen", "a = F : m berechnen"],
      "Erst alle Kräfte, dann die Resultierende, dann das Grundgesetz.", "Am Ende steht die Rechnung.")
mc("Warum ist der Bremsweg eines voll beladenen Lkw länger als der eines leeren (bei gleicher Bremskraft)?", ["Größere Masse bedeutet kleinere Bremsverzögerung.",
   "Volle Lkw fahren schneller.", "Die Bremsen sind dann nass.", "Das stimmt nicht."], 0,
   "a = F : m. Bei gleicher Kraft und größerer Masse ist die Verzögerung kleiner, der Bremsweg länger.", "a = F : m")
mc("Ein Fallschirmspringer fällt mit konstanter Geschwindigkeit. Was gilt?", ["Luftwiderstand und Gewichtskraft sind gleich groß.",
   "Die Gewichtskraft ist verschwunden.", "Der Luftwiderstand ist größer als die Gewichtskraft.", "Es wirken keine Kräfte."], 0,
   "Bei konstanter Geschwindigkeit ist die resultierende Kraft null. Gewichtskraft und Luftwiderstand gleichen sich aus.", "Kräftegleichgewicht.")
mc("Welcher Zusammenhang gilt nach dem Grundgesetz bei konstanter Masse zwischen Kraft und Beschleunigung?", ["Sie sind proportional.",
   "Sie sind umgekehrt proportional.", "Es gibt keinen Zusammenhang.", "Die Beschleunigung ist immer 9,81 m/s²."], 0,
   "Doppelte Kraft, doppelte Beschleunigung: F ~ a.", "F = m · a")
tf("Kraft und Gegenkraft heben sich immer auf, darum kann sich nie etwas bewegen.", False,
   "Falsch. Kraft und Gegenkraft wirken auf verschiedene Körper. Sie können sich deshalb nicht gegenseitig aufheben.",
   "Auf welchen Körper wirkt welche Kraft?")
free("Erkläre mit den newtonschen Gesetzen, warum ein Airbag und ein Sicherheitsgurt bei einem Unfall schützen.",
     "Nach dem Trägheitsgesetz bewegt sich der Körper beim Aufprall weiter nach vorn. Gurt und Airbag bremsen ihn ab. "
     "Weil sie nachgeben, ist der Bremsweg länger und die Bremsbeschleunigung kleiner. Nach F = m · a ist dann auch die Kraft auf den Körper kleiner.",
     ["Trägheit nennen", "Abbremsen über einen längeren Weg bzw. eine längere Zeit", "kleinere Beschleunigung → kleinere Kraft (F = m · a)"])
calc("Ein Aufzug (500 kg) wird mit 1 m/s² nach oben beschleunigt. Welche resultierende Kraft wirkt auf ihn?", "500 N",
     "F = m · a = 500 kg · 1 m/s² = 500 N. Das Seil muss zusätzlich noch die Gewichtskraft tragen.", "F = m · a")
match("Ordne jeder Situation die passende Erklärung zu.",
      [["Tischdecke wird ruckartig unter dem Geschirr weggezogen", "Trägheit des Geschirrs"],
       ["Ein Ruderer drückt mit dem Ruder Wasser nach hinten", "Wechselwirkung: das Boot fährt nach vorn"],
       ["Ein leerer Einkaufswagen lässt sich leichter anschieben als ein voller", "kleinere Masse, größere Beschleunigung"]],
      "Alle drei newtonschen Gesetze begegnen uns im Alltag.", "Trägheit, Wechselwirkung, F = m · a.")

# ------------------------------------------------------------------ Kl. 9: Sonnensystem II – Gravitation und keplersche Gesetze (48)
TOPICS.append({"id": "gravitation", "name": "Gravitation und Kepler (Sonnensystem II)", "grade": "9"})
topic("gravitation")
mc("Was ist die Gravitation?", ["die anziehende Kraft zwischen allen Körpern mit Masse", "eine abstoßende Kraft zwischen Planeten",
   "eine magnetische Kraft der Erde", "eine Kraft, die es nur auf der Erde gibt"], 0,
   "Jeder Körper mit Masse zieht jeden anderen an. Bei kleinen Massen ist die Kraft aber winzig.", "Massenanziehung.")
tf("Auch zwei Äpfel auf einem Tisch ziehen sich durch Gravitation gegenseitig an.", True,
   "Richtig. Die Kraft ist aber so klein, dass man sie im Alltag nicht bemerkt.", "Alle Massen ziehen sich an.")
cloze("Das Gravitationsgesetz: F = G · m₁ · m₂ : ___². Die Kraft wird also kleiner, wenn der ___ zwischen den Körpern größer wird.",
      [["r"], ["Abstand", "Entfernung"]], "r ist der Abstand der Mittelpunkte. G ist die Gravitationskonstante.", "r steht im Nenner.")
mc("Der Abstand zwischen zwei Körpern wird verdoppelt. Wie ändert sich die Gravitationskraft?", ["Sie wird ein Viertel so groß.",
   "Sie halbiert sich.", "Sie verdoppelt sich.", "Sie bleibt gleich."], 0, "F ~ 1 : r². (1 : 2)² = 1 : 4.", "r steht im Quadrat im Nenner.")
mc("Der Abstand zwischen zwei Körpern wird verdreifacht. Wie ändert sich die Gravitationskraft?", ["Sie wird ein Neuntel so groß.",
   "Sie wird ein Drittel so groß.", "Sie wird neunmal so groß.", "Sie bleibt gleich."], 0, "(1 : 3)² = 1 : 9.", "Quadrat des Abstands.")
mc("Die Masse eines der beiden Körper wird verdoppelt. Wie ändert sich die Gravitationskraft?", ["Sie verdoppelt sich.",
   "Sie vervierfacht sich.", "Sie halbiert sich.", "Sie bleibt gleich."], 0, "F ist proportional zu jeder der beiden Massen.", "F ~ m₁ · m₂")
calc("Die Gravitationskraft zwischen zwei Körpern ist 36 N. Wie groß ist sie, wenn man den Abstand verdreifacht?", "4 N",
     "36 N : 9 = 4 N.", "Teile durch 3².")
mc("Wer stellte das Gravitationsgesetz auf?", ["Isaac Newton", "Johannes Kepler", "Nikolaus Kopernikus", "Galileo Galilei"], 0,
   "Newton erkannte, dass dieselbe Kraft den Apfel fallen lässt und den Mond auf seiner Bahn hält.", "Derselbe wie beim Grundgesetz.")
mc("Warum fällt der Mond nicht auf die Erde?", ["Er bewegt sich so schnell seitwärts, dass er ständig um die Erde „herumfällt“.",
   "Weil die Gravitation dort nicht wirkt.", "Weil er von der Sonne festgehalten wird.", "Weil er leichter als Luft ist."], 0,
   "Die Gravitation der Erde wirkt als Radialkraft und zwingt den Mond auf eine Kreisbahn.", "Radialkraft.")
tf("Die Gravitation der Erde wirkt als Radialkraft auf den Mond und hält ihn auf seiner Bahn.", True,
   "Richtig. Ohne sie würde der Mond nach dem Trägheitsgesetz geradeaus davonfliegen.", "Kreisbewegung braucht eine Kraft.")
tf("Astronauten auf der Raumstation ISS schweben, weil dort keine Gravitation wirkt.", False,
   "Falsch. In 400 km Höhe ist die Gravitation fast so stark wie am Boden. Die ISS und die Astronauten fallen gemeinsam ständig um die Erde herum, darum fühlen sie sich schwerelos.",
   "Was macht die ISS ständig?")
calc("Auf dem Mond ist g = 1,6 N/kg. Welche Gewichtskraft hat dort ein Astronaut mit 60 kg Masse (ohne Anzug)?", "96 N",
     "F_G = m · g = 60 kg · 1,6 N/kg = 96 N.", "F_G = m · g")
calc("Auf dem Jupiter ist g etwa 25 N/kg. Welche Gewichtskraft hätte dort ein Rucksack mit 4 kg?", "100 N",
     "F_G = 4 kg · 25 N/kg = 100 N.", "F_G = m · g")
mc("Warum ist der Ortsfaktor g auf dem Mond kleiner als auf der Erde?", ["Der Mond hat viel weniger Masse als die Erde.",
   "Der Mond hat keine Luft.", "Der Mond ist weiter von der Sonne entfernt.", "Auf dem Mond ist es kalt."], 0,
   "Die Mondmasse ist nur etwa 1/81 der Erdmasse. Weil der Mond auch kleiner ist, beträgt g dort etwa 1/6 des Erdwertes.", "Masse des Himmelskörpers.")
mc("Wodurch entstehen vor allem die Gezeiten (Ebbe und Flut)?", ["durch die Anziehung des Mondes (und der Sonne) auf das Wasser der Meere",
   "durch den Wind", "durch Erdbeben", "durch die Erwärmung des Wassers"], 0,
   "Die Anziehung des Mondes ist auf der mondzugewandten Seite größer als auf der abgewandten. So entstehen zwei Flutberge.", "Mond.")
mc("Wie oft gibt es an einem Ort an der Nordsee ungefähr Flut pro Tag?", ["zweimal", "einmal", "viermal", "nie"], 0,
   "Es gibt zwei Flutberge, einen auf der dem Mond zugewandten und einen auf der abgewandten Seite. Die Erde dreht sich unter beiden hindurch.",
   "Es gibt zwei Flutberge.")
mc("Wann ist der Tidenhub (Unterschied zwischen Ebbe und Flut) besonders groß (Springflut)?", ["bei Neumond und Vollmond",
   "nur bei Halbmond", "nur im Winter", "bei Sonnenuntergang"], 0,
   "Bei Neu- und Vollmond stehen Sonne, Erde und Mond in einer Linie, ihre Gezeitenwirkungen addieren sich.", "Sonne, Erde, Mond in einer Linie.")
tf("Bei Halbmond ist der Tidenhub kleiner (Nippflut), weil Sonne und Mond im rechten Winkel zur Erde stehen.", True,
   "Richtig. Ihre Gezeitenwirkungen schwächen sich dann teilweise ab.", "Rechter Winkel.")
mc("Warum ist eine Wattwanderung ohne kundige Führung gefährlich?", ["Die Flut kommt schnell und kann Wanderern den Rückweg abschneiden.",
   "Weil das Watt giftig ist.", "Weil es dort Haie gibt.", "Weil es dort immer stürmt."], 0,
   "Das Wasser steigt in den Prielen oft schneller als erwartet. Man muss die Gezeitenzeiten kennen.", "Gezeiten.")
mc("Was beschreibt der Begriff „Spaghettisierung“?", ["Ein Körper wird nahe einem Schwarzen Loch durch die sehr unterschiedlich starke Anziehung in die Länge gezogen.",
   "Planeten werden zu Ringen.", "Sterne werden länglich, wenn sie sich drehen.", "Kometen haben lange Schweife."], 0,
   "Das Ende, das näher am Schwarzen Loch ist, wird viel stärker angezogen als das andere. Das ist dieselbe Ursache wie bei den Gezeiten, nur extrem.",
   "Unterschiedlich starke Anziehung an den beiden Enden.")
mc("Was ist ein Schwarzes Loch?", ["ein Objekt mit so starker Gravitation, dass nicht einmal Licht entkommen kann",
   "ein Loch in der Erdkruste", "ein dunkler Planet", "ein Bereich ohne Sterne"], 0,
   "Schwarze Löcher entstehen zum Beispiel, wenn sehr massereiche Sterne am Ende ihres Lebens zusammenstürzen.", "Nicht einmal Licht …")
match("Ordne die keplerschen Gesetze ihrem Inhalt zu.",
      [["1. keplersches Gesetz", "Die Planeten bewegen sich auf Ellipsen, die Sonne steht in einem Brennpunkt."],
       ["2. keplersches Gesetz", "Die Verbindungslinie Sonne–Planet überstreicht in gleichen Zeiten gleiche Flächen."],
       ["3. keplersches Gesetz", "T² : a³ ist für alle Planeten gleich."]],
      "Johannes Kepler fand die Gesetze Anfang des 17. Jahrhunderts aus Beobachtungsdaten von Tycho Brahe.", "Bahnform, Flächen, Umlaufzeiten.")
mc("Welche Form haben die Bahnen der Planeten nach dem 1. keplerschen Gesetz?", ["Ellipsen", "genaue Kreise", "Geraden", "Spiralen"], 0,
   "Die Ellipsen der meisten Planeten sind allerdings fast kreisförmig.", "Eine „gestreckte“ Kreisform.")
mc("Wo steht die Sonne bei einer Planetenbahn?", ["in einem Brennpunkt der Ellipse", "genau im Mittelpunkt der Ellipse",
   "außerhalb der Bahn", "auf der Bahn"], 0, "Eine Ellipse hat zwei Brennpunkte. In einem davon steht die Sonne.", "Ellipsen haben zwei besondere Punkte.")
mc("Wann bewegt sich ein Planet nach dem 2. keplerschen Gesetz am schnellsten?", ["wenn er der Sonne am nächsten ist (Perihel)",
   "wenn er am weitesten weg ist (Aphel)", "immer gleich schnell", "nur im Winter"], 0,
   "In Sonnennähe muss er in gleicher Zeit die gleiche Fläche überstreichen wie in Sonnenferne, also einen längeren Bahnbogen zurücklegen.",
   "Gleiche Flächen in gleichen Zeiten.")
tf("Die Erde ist im Januar der Sonne am nächsten und bewegt sich dann am schnellsten auf ihrer Bahn.", True,
   "Richtig. Das Perihel liegt Anfang Januar. Die Jahreszeiten entstehen nicht durch den Abstand, sondern durch die Neigung der Erdachse.",
   "Perihel Anfang Januar.")
match("Ordne die Begriffe zu.", [["Perihel", "sonnennächster Punkt einer Planetenbahn"], ["Aphel", "sonnenfernster Punkt einer Planetenbahn"],
      ["große Halbachse a", "halber längster Durchmesser der Ellipse"]],
      "Peri (griechisch) = nahe bei, apo = weg von.", "Peri = nahe.")
cloze("Das 3. keplersche Gesetz: Für alle Planeten ist T² : ___³ gleich. Dabei ist T die ___.",
      [["a"], ["Umlaufzeit", "Umlaufdauer", "siderische Umlaufzeit"]],
      "Je weiter ein Planet von der Sonne entfernt ist, desto länger braucht er für einen Umlauf.", "a ist die große Halbachse.")
calc("Ein Planet hat die große Halbachse 4 AE. Wie lang ist seine Umlaufzeit in Jahren? (Für die Erde: a = 1 AE, T = 1 Jahr.)", "8 Jahre",
     "T² = a³ = 4³ = 64, also T = 8 Jahre.", "T² = a³ in den Einheiten Jahr und AE")
calc("Ein Asteroid umläuft die Sonne mit a = 9 AE. Berechne seine Umlaufzeit in Jahren.", "27 Jahre",
     "T² = 9³ = 729, T = 27 Jahre.", "T² = a³")
calc("Ein Komet hat eine Umlaufzeit von 1000 Jahren. Wie groß ist seine große Halbachse in AE?", "100 AE",
     "a³ = T² = 1 000 000, a = 100 AE.", "a³ = T²")
calc("Wie lang ist die Umlaufzeit eines Himmelskörpers mit a = 16 AE um die Sonne (in Jahren)?", "64 Jahre",
     "T² = 16³ = 4096, T = 64 Jahre.", "T² = a³")
mc("Welcher Planet braucht am längsten für einen Umlauf um die Sonne?", ["Neptun", "Merkur", "Erde", "Jupiter"], 0,
   "Neptun ist am weitesten entfernt und braucht etwa 165 Jahre. Merkur braucht nur 88 Tage.", "3. keplersches Gesetz.")
short("Wie heißt die Längeneinheit, die dem mittleren Abstand Erde–Sonne entspricht?", ["Astronomische Einheit", "AE"],
      "1 AE ≈ 150 Millionen km.", "Abkürzung AE.")
short("Wie heißt der Astronom, der die drei Gesetze der Planetenbewegung fand?", ["Kepler", "Johannes Kepler"],
      "Johannes Kepler (1571–1630) arbeitete unter anderem in Prag.", "Vorname Johannes.")
mc("Warum erscheint der Vollmond nicht immer gleich groß?", ["Die Mondbahn ist eine Ellipse, der Abstand zur Erde ändert sich.",
   "Der Mond wächst und schrumpft.", "Die Erdatmosphäre ist unterschiedlich dick.", "Er dreht sich unterschiedlich schnell."], 0,
   "In Erdnähe erscheint er etwa 14 % größer als in Erdferne. Ein „Supermond“ ist ein Vollmond in Erdnähe.", "1. keplersches Gesetz gilt auch für Monde.")
tf("Die keplerschen Gesetze gelten auch für Monde, die um einen Planeten kreisen, und für Satelliten um die Erde.", True,
   "Richtig. Sie gelten für alle Körper, die durch Gravitation um einen viel schwereren Zentralkörper laufen.", "Allgemeingültig.")
mc("Ein Satellit soll die Erde in geringerer Höhe umkreisen. Was gilt für seine Umlaufzeit?", ["Sie ist kürzer.",
   "Sie ist länger.", "Sie bleibt gleich.", "Er kann gar nicht kreisen."], 0,
   "Nach dem 3. keplerschen Gesetz haben kleinere Bahnen kürzere Umlaufzeiten. Die ISS braucht nur etwa 90 Minuten.", "Kleineres a.")
mc("Was ist ein geostationärer Satellit?", ["ein Satellit, der in 24 h die Erde umläuft und daher immer über demselben Punkt steht",
   "ein Satellit, der auf der Erde steht", "ein Satellit, der nicht kreist", "ein Satellit am Nordpol"], 0,
   "Er umläuft die Erde in etwa 36 000 km Höhe über dem Äquator. Fernsehsatelliten nutzen solche Bahnen.", "Er steht scheinbar still.")
tf("Die Gravitation hat auch Sterne und Planeten aus Gas und Staub geformt.", True,
   "Richtig. Gas- und Staubwolken ziehen sich durch ihre eigene Gravitation zusammen. So entstanden Sonne und Planeten.", "Zusammenziehen.")
multi("Wo zeigt sich die Wirkung der Gravitation?", ["Ein Apfel fällt vom Baum.", "Der Mond umkreist die Erde.",
      "Ebbe und Flut an der Küste", "Ein Kompass zeigt nach Norden."], [0, 1, 2],
      "Der Kompass richtet sich nach dem Magnetfeld der Erde, das ist keine Gravitation.", "Einer davon ist Magnetismus.")
mc("Warum sind Planeten und große Monde kugelförmig?", ["Die eigene Gravitation zieht alle Teile möglichst nah zum Mittelpunkt.",
   "Weil sie sich im All abschleifen.", "Weil das Licht sie rund macht.", "Zufall."], 0,
   "Bei genügend großer Masse ist die Kugel die Form, bei der alles möglichst nah am Zentrum liegt. Kleine Asteroiden sind oft unregelmäßig.",
   "Alle Teile werden zum Zentrum gezogen.")
order("Ordne nach der Entfernung von der Sonne, den nächsten zuerst.", ["Merkur", "Venus", "Erde", "Mars", "Jupiter", "Saturn"],
      "Merkur, Venus, Erde, Mars sind Gesteinsplaneten. Jupiter und Saturn sind Gasplaneten.", "Mein Vater erklärt mir jeden Sonntag …")
order("Ordne die Personen nach der Zeit, in der sie lebten, die früheste zuerst.", ["Nikolaus Kopernikus", "Johannes Kepler",
      "Isaac Newton"], "Kopernikus (1473–1543) setzte die Sonne in die Mitte, Kepler (1571–1630) fand die Bahngesetze, Newton (1643–1727) erklärte sie mit der Gravitation.",
      "Vom Weltbild zum Gesetz.")
mc("Was erklärte Newton mit dem Gravitationsgesetz, was Kepler nur beschrieben hatte?", ["warum die Planeten sich so bewegen, wie es die keplerschen Gesetze sagen",
   "dass es Planeten gibt", "dass die Erde rund ist", "wie viele Monde Jupiter hat"], 0,
   "Kepler fand die Regeln aus Messdaten, Newton lieferte mit der Gravitation die Ursache.", "Beschreiben oder erklären?")
tf("Die Gravitationskraft der Erde auf den Mond ist genauso groß wie die Gravitationskraft des Mondes auf die Erde.", True,
   "Richtig. Das folgt aus dem Wechselwirkungsgesetz. Die Erde wird aber wegen ihrer großen Masse kaum beschleunigt.", "Wechselwirkungsgesetz.")
short("Wie nennt man den sonnennächsten Punkt einer Planetenbahn?", ["Perihel"], "Der sonnenfernste Punkt heißt Aphel.", "Griechisch peri = nahe.")
calc("Ein Planet eines anderen Sterns mit Sonnenmasse hat die große Halbachse a = 0,25 AE. Wie lang ist seine Umlaufzeit in Jahren?",
     "0,125 Jahre", "T² = 0,25³ = 0,015625, T = 0,125 Jahre (etwa 46 Tage).", "T² = a³")
free("Erkläre, wie die Gezeiten entstehen und warum es pro Tag ungefähr zweimal Flut gibt.",
     "Der Mond zieht das Wasser auf der ihm zugewandten Seite der Erde stärker an als die Erde als Ganzes, dort entsteht ein Flutberg. "
     "Auf der abgewandten Seite wird das Wasser schwächer angezogen als die Erde und bleibt zurück, so entsteht ein zweiter Flutberg. "
     "Weil sich die Erde in etwa einem Tag einmal dreht, kommt jeder Ort zweimal durch einen Flutberg.",
     ["Anziehung des Mondes", "zwei Flutberge (zugewandte und abgewandte Seite)", "Erddrehung führt jeden Ort durch beide Flutberge"])

# ------------------------------------------------------------------ Kl. 10: Bedeutung von Radioaktivität (48)
TOPICS.append({"id": "radioaktivitaet", "name": "Atomkern, Radioaktivität und Strahlenschutz", "grade": "10"})
topic("radioaktivitaet")
match("Ordne die Teilchen des Atoms ihren Eigenschaften zu.",
      [["Proton", "positiv geladen, im Kern"], ["Neutron", "ungeladen, im Kern"], ["Elektron", "negativ geladen, in der Hülle"]],
      "Protonen und Neutronen heißen zusammen Nukleonen (Kernbausteine).", "Neutron = neutral.")
cloze("Die Ordnungszahl (Kernladungszahl) gibt die Zahl der ___ an. Die Massenzahl ist die Zahl der Protonen plus die Zahl der ___.",
      [["Protonen"], ["Neutronen"]], "Massenzahl A = Z + N.", "A = Z + N")
calc("Uran-238 hat die Ordnungszahl 92. Wie viele Neutronen hat ein Kern dieses Isotops?", "146", "N = A − Z = 238 − 92 = 146.", "N = A − Z", alt=["146 Neutronen"])
calc("Kohlenstoff-14 hat die Ordnungszahl 6. Wie viele Neutronen enthält sein Kern?", "8", "N = 14 − 6 = 8.", "N = A − Z", alt=["8 Neutronen"])
calc("Wie viele Neutronen hat der Kern ⁶⁰₂₇Co (Cobalt-60)?", "33", "Oben steht die Massenzahl 60, unten die Ordnungszahl 27. N = 60 − 27 = 33.",
     "Oben Massenzahl, unten Ordnungszahl.", alt=["33 Neutronen"])
calc("Wie viele Elektronen hat ein neutrales Atom von ²³⁵₉₂U?", "92", "Im neutralen Atom gibt es so viele Elektronen wie Protonen: 92.",
     "Neutral: Elektronen = Protonen.", alt=["92 Elektronen"])
calc("Wie viele Protonen hat ein Kern von ¹³¹₅₃I (Iod-131)?", "53", "Die untere Zahl ist die Ordnungszahl, also 53 Protonen.", "Die untere Zahl.", alt=["53 Protonen"])
mc("Was sind Isotope?", ["Atome desselben Elements mit verschieden vielen Neutronen", "Atome mit verschieden vielen Protonen",
   "Atome ohne Elektronen", "Moleküle aus zwei Atomen"], 0,
   "Zum Beispiel C-12 und C-14: beide 6 Protonen, aber 6 bzw. 8 Neutronen.", "Gleiche Ordnungszahl, andere Massenzahl.")
tf("Kohlenstoff-12 und Kohlenstoff-14 haben gleich viele Protonen.", True, "Richtig. Beide haben 6 Protonen, sonst wären sie kein Kohlenstoff.",
   "Was legt das Element fest?")
mc("Was passiert bei der Ionisation eines Atoms?", ["Es werden Elektronen aus der Hülle entfernt oder hinzugefügt, das Atom wird geladen.",
   "Der Kern spaltet sich.", "Das Atom wird größer.", "Protonen werden zu Neutronen."], 0,
   "Ionisierende Strahlung hat genug Energie, um Elektronen aus Atomen herauszuschlagen. Das kann Zellen schädigen.", "Ion = geladenes Teilchen.")
mc("Was versteht man unter Radioaktivität?", ["die Eigenschaft instabiler Atomkerne, sich spontan umzuwandeln und dabei ionisierende Strahlung auszusenden",
   "Strahlung von Radios und Handys", "das Leuchten von Glühwürmchen", "die Wärmestrahlung heißer Körper"], 0,
   "Der Zerfall geschieht von selbst und lässt sich nicht beeinflussen, etwa durch Temperatur oder Druck.", "Instabile Kerne.")
match("Ordne jeder Strahlungsart ihre Natur zu.",
      [["α-Strahlung", "Heliumkerne (2 Protonen, 2 Neutronen)"], ["β⁻-Strahlung", "schnelle Elektronen aus dem Kern"],
       ["γ-Strahlung", "energiereiche elektromagnetische Strahlung"]],
      "α und β sind Teilchenstrahlung, γ ist eine elektromagnetische Welle.", "Alpha, Beta, Gamma.")
match("Ordne jeder Strahlungsart zu, wodurch sie abgeschirmt wird.",
      [["α-Strahlung", "ein Blatt Papier"], ["β-Strahlung", "einige Millimeter Aluminium"], ["γ-Strahlung", "dicke Bleiplatten oder Beton (nur abgeschwächt)"]],
      "α hat die kleinste, γ die größte Durchdringungsfähigkeit.", "Je größer das Teilchen, desto schneller wird es gestoppt.")
mc("Welche Strahlung hat in Luft die kleinste Reichweite (nur wenige Zentimeter)?", ["α-Strahlung", "β-Strahlung", "γ-Strahlung", "Licht"], 0,
   "α-Teilchen ionisieren sehr stark und geben ihre Energie deshalb schnell ab.", "Die schwersten Teilchen.")
tf("α-Strahler sind besonders gefährlich, wenn sie mit der Atemluft oder Nahrung in den Körper gelangen.", True,
   "Richtig. Von außen hält schon die Haut sie ab. Im Körper geben sie ihre ganze Energie auf engem Raum an das Gewebe ab.", "Innen oder außen?")
mc("Wie ändern sich Massenzahl und Ordnungszahl beim α-Zerfall?", ["Massenzahl − 4, Ordnungszahl − 2", "Massenzahl − 2, Ordnungszahl − 4",
   "Massenzahl gleich, Ordnungszahl + 1", "beide bleiben gleich"], 0,
   "Der Kern verliert ein Heliumkern-Teilchen mit 2 Protonen und 2 Neutronen.", "α = Heliumkern.")
mc("Wie ändern sich Massenzahl und Ordnungszahl beim β⁻-Zerfall?", ["Massenzahl gleich, Ordnungszahl + 1",
   "Massenzahl − 4, Ordnungszahl − 2", "Massenzahl + 1, Ordnungszahl gleich", "Massenzahl − 1, Ordnungszahl − 1"], 0,
   "Ein Neutron wandelt sich in ein Proton und ein Elektron um. Das Elektron verlässt den Kern.", "n → p + e")
calc("Radium-226 (Ordnungszahl 88) zerfällt durch α-Zerfall. Welche Massenzahl hat der neue Kern?", "222",
     "226 − 4 = 222. Es entsteht Radon-222 mit der Ordnungszahl 86.", "Massenzahl − 4")
calc("Radium-226 (Ordnungszahl 88) ist ein α-Strahler. Welche Ordnungszahl hat der Tochterkern?", "86",
     "88 − 2 = 86. Das ist das Edelgas Radon.", "Ordnungszahl − 2")
calc("Kohlenstoff-14 (Ordnungszahl 6) ist ein β⁻-Strahler. Welche Ordnungszahl hat der Tochterkern?", "7",
     "6 + 1 = 7, es entsteht Stickstoff-14.", "Ordnungszahl + 1")
short("Welches Element entsteht beim β⁻-Zerfall von Kohlenstoff-14?", ["Stickstoff", "N", "Stickstoff-14", "N-14"],
      "¹⁴₆C → ¹⁴₇N + e⁻. Ordnungszahl 7 ist Stickstoff.", "Ordnungszahl 7.")
mc("Welche Strahlung entsteht oft zusätzlich, wenn ein Kern nach einem Zerfall noch Energie abgibt?", ["γ-Strahlung", "α-Strahlung",
   "Schall", "Neutronen"], 0, "Bei γ-Strahlung ändern sich weder Massenzahl noch Ordnungszahl, der Kern gibt nur Energie ab.", "Elektromagnetisch.")
mc("Womit weist man radioaktive Strahlung nach?", ["mit einem Geiger-Müller-Zählrohr", "mit einem Thermometer", "mit einem Kompass",
   "mit einem Mikrofon"], 0, "Jedes registrierte Teilchen erzeugt einen Impuls, oft als Knacken hörbar.", "Geigerzähler.")
mc("Was ist die Nullrate?", ["die Zählrate ohne Präparat, verursacht durch natürliche Umgebungsstrahlung",
   "die Zählrate, wenn das Gerät kaputt ist", "die Zählrate bei 0 °C", "die Zählrate von Blei"], 0,
   "Strahlung aus dem Boden, der Luft (Radon), dem Weltall und dem eigenen Körper ist immer vorhanden.", "Ohne Präparat.")
multi("Woher stammt die natürliche Strahlenbelastung?", ["kosmische Strahlung aus dem Weltall", "radioaktive Stoffe in Boden und Gestein",
      "Radon in der Atemluft", "Stromleitungen im Haus"], [0, 1, 2],
      "Stromleitungen erzeugen keine ionisierende Strahlung.", "Eine Antwort ist keine ionisierende Strahlung.")
calc("Ein Zählrohr misst mit Präparat 80 Impulse pro Minute, ohne Präparat 20 Impulse pro Minute. Wie groß ist die Zählrate, die vom Präparat stammt?", "60",
     "80 − 20 = 60 Impulse pro Minute.", "Nullrate abziehen.",
     alt=["60 Impulse pro Minute", "60 Impulse", "60 1/min"])
cloze("Die Halbwertszeit ist die Zeit, nach der die ___ der noch nicht zerfallenen Kerne zerfallen ist.", [["Hälfte"]],
      "Nach einer Halbwertszeit ist noch die Hälfte übrig, nach zwei noch ein Viertel usw.", "Halb …")
calc("Iod-131 hat die Halbwertszeit 8 Tage. Ein Präparat hat die Aktivität 800 Bq. Wie groß ist sie nach 24 Tagen?", "100 Bq",
     "24 Tage = 3 Halbwertszeiten. 800 → 400 → 200 → 100 Bq.", "Wie viele Halbwertszeiten sind 24 Tage?")
calc("Von 1000 radioaktiven Kernen sind wie viele nach drei Halbwertszeiten noch nicht zerfallen?", "125",
     "1000 → 500 → 250 → 125.", "Dreimal halbieren.", alt=["125 Kerne"])
calc("Wie viel Prozent der Kerne sind nach zwei Halbwertszeiten noch vorhanden?", "25 %", "100 % → 50 % → 25 %.", "Zweimal halbieren.")
calc("Die Aktivität eines Präparats sinkt in 20 Minuten von 640 Bq auf 40 Bq. Wie groß ist die Halbwertszeit in Minuten?", "5 min",
     "640 → 320 → 160 → 80 → 40: vier Halbwertszeiten in 20 min, also 5 min.", "Zähle die Halbierungen.")
calc("Ein Präparat hat eine Halbwertszeit von 2 Stunden. Nach wie vielen Stunden ist nur noch ein Achtel der Kerne übrig?", "6 h",
     "1/8 = (1/2)³, also drei Halbwertszeiten: 3 · 2 h = 6 h.", "1/8 = 1/2 · 1/2 · 1/2")
mc("Was gibt die Aktivität eines Präparats an?", ["die Zahl der Kernzerfälle pro Sekunde", "die Masse des Präparats",
   "die Temperatur des Präparats", "die Reichweite der Strahlung"], 0, "Einheit Becquerel: 1 Bq = 1 Zerfall pro Sekunde.", "Zerfälle pro Zeit.")
short("Wie heißt die Einheit der Aktivität?", ["Becquerel", "Bq"], "Benannt nach Henri Becquerel, der 1896 die Radioaktivität entdeckte.",
      "Benannt nach einem französischen Physiker.")
mc("Wie sieht eine Zerfallskurve (Zahl der Kerne über der Zeit) aus?", ["Sie fällt erst steil und dann immer flacher ab, ohne null ganz zu erreichen.",
   "Sie fällt gleichmäßig als Gerade bis null.", "Sie steigt an.", "Sie bleibt waagerecht."], 0,
   "In jeder Halbwertszeit halbiert sich der Rest. Man spricht von exponentiellem Abfall.", "Immer die Hälfte vom Rest.")
mc("Warum müssen Abfälle mit langlebigen radioaktiven Stoffen sehr lange sicher gelagert werden?", ["Bei großer Halbwertszeit nimmt die Aktivität nur sehr langsam ab.",
   "Weil sie explodieren könnten.", "Weil sie wertvoll sind.", "Weil sie schnell zerfallen."], 0,
   "Plutonium-239 hat zum Beispiel eine Halbwertszeit von etwa 24 000 Jahren.", "Halbwertszeit.")
tf("Ein Stoff mit kurzer Halbwertszeit hat bei gleicher Anzahl von Kernen eine größere Aktivität als ein Stoff mit langer Halbwertszeit.", True,
   "Richtig. Seine Kerne zerfallen schneller, also gibt es mehr Zerfälle pro Sekunde. Dafür ist er auch schneller abgeklungen.", "Schneller Zerfall …")
multi("Welche Regeln gelten für den Strahlenschutz?", ["Abstand halten", "Aufenthaltsdauer kurz halten", "Abschirmen", "Präparate in die Hosentasche stecken"],
      [0, 1, 2], "Die „drei A“: Abstand, Aufenthaltsdauer, Abschirmung. Dazu kommt: radioaktive Stoffe nicht aufnehmen.", "Drei A.")
mc("Wofür nutzt man radioaktive Stoffe in der Medizin?", ["für Diagnose (z. B. Schilddrüsenuntersuchung) und Tumortherapie",
   "zum Desinfizieren von Pflastern im Haushalt", "zum Kühlen von Medikamenten", "zum Messen der Körpertemperatur"], 0,
   "In der Nuklearmedizin werden Stoffe mit kurzer Halbwertszeit eingesetzt, damit die Belastung klein bleibt.", "Diagnose und Therapie.")
mc("Wozu nutzt man die C-14-Methode?", ["zur Altersbestimmung von Funden aus organischem Material", "zum Messen der Temperatur",
   "zur Herstellung von Strom", "zur Bestimmung der Dichte"], 0,
   "Lebende Organismen nehmen C-14 auf. Nach dem Tod zerfällt es mit einer Halbwertszeit von etwa 5730 Jahren.", "Archäologie.")
mc("Was passiert bei der Kernspaltung?", ["Ein schwerer Kern (z. B. Uran-235) zerfällt nach Neutroneneinfang in zwei mittelschwere Kerne und gibt Energie und Neutronen ab.",
   "Zwei leichte Kerne verschmelzen.", "Ein Elektron verlässt die Hülle.", "Ein Atom wird ionisiert."], 0,
   "Die frei werdenden Neutronen können weitere Kerne spalten (Kettenreaktion).", "Spalten = teilen.")
mc("Was passiert bei der Kernfusion?", ["Leichte Kerne (z. B. Wasserstoff) verschmelzen zu schwereren Kernen, dabei wird Energie frei.",
   "Ein schwerer Kern wird gespalten.", "Elektronen verschmelzen.", "Ein Atom verliert seine Hülle."], 0,
   "Kernfusion ist die Energiequelle der Sonne.", "Fusion = Verschmelzung.")
match("Ordne zu.", [["Kernspaltung", "Uran-235 im Kernkraftwerk"], ["Kernfusion", "Wasserstoff in der Sonne"],
      ["Kettenreaktion", "freigesetzte Neutronen spalten weitere Kerne"]],
      "Spaltung nutzt schwere, Fusion leichte Kerne.", "Schwer oder leicht?")
mc("Wie groß ist die Energie aus der vollständigen Spaltung von 1 kg Uran-235 ungefähr im Vergleich zur Verbrennung von 1 kg Steinkohle?",
   ["mehrere Millionen Mal so groß", "etwa doppelt so groß", "etwa gleich groß", "etwa zehnmal so groß"], 0,
   "Kernreaktionen setzen pro Masse Millionen Mal mehr Energie frei als chemische Reaktionen.", "Kernkräfte sind sehr stark.")
tf("Bei der Kernspaltung entstehen radioaktive Spaltprodukte, die sicher entsorgt werden müssen.", True,
   "Richtig. Ein Teil davon bleibt sehr lange radioaktiv. Die Suche nach einem Endlager ist eine große Aufgabe.", "Abfall.")
order("Ordne die Strahlungsarten nach ihrer Durchdringungsfähigkeit, die kleinste zuerst.", ["α-Strahlung", "β-Strahlung", "γ-Strahlung"],
      "α wird von Papier gestoppt, β von Aluminium, γ nur von dickem Blei abgeschwächt.", "Papier, Aluminium, Blei.")
short("Wie nennt man Atome desselben Elements mit unterschiedlicher Neutronenzahl?", ["Isotope", "Isotop"],
      "Griechisch isos = gleich, topos = Ort: Sie stehen am gleichen Platz im Periodensystem.", "Gleicher Platz im Periodensystem.")
free("Bewerte in 4 bis 5 Sätzen die Nutzung der Kernspaltung zur Stromerzeugung. Nenne dabei mindestens je ein Argument dafür und dagegen.",
     "Für die Kernspaltung spricht, dass sie im Betrieb kaum Kohlenstoffdioxid ausstößt und rund um die Uhr zuverlässig Energie liefert. "
     "Dagegen spricht, dass langlebiger radioaktiver Abfall entsteht, der sehr lange sicher gelagert werden muss, und dass Unfälle große Gebiete verstrahlen können. "
     "Deutschland hat 2023 die letzten Kernkraftwerke abgeschaltet, andere Länder bauen neue. Am Ende muss man die Argumente abwägen und begründet Stellung nehmen.",
     ["mindestens ein Pro-Argument", "mindestens ein Contra-Argument", "sachliche Begründung", "eigene begründete Position"])
mc("Wer entdeckte 1896 die Radioaktivität an Uransalzen?", ["Henri Becquerel", "Marie Curie", "Albert Einstein", "Isaac Newton"], 0,
   "Becquerel bemerkte, dass Uransalze Fotoplatten schwärzen. Marie und Pierre Curie erforschten danach Polonium und Radium.",
   "Nach ihm ist die Einheit der Aktivität benannt.")

# ------------------------------------------------------------------ Kl. 10: Objekte und Strukturen im Kosmos (48)
TOPICS.append({"id": "kosmos", "name": "Die Sonne, Sternentwicklung und das Universum", "grade": "10"})
topic("kosmos")
order("Ordne die Schichten der Sonne von innen nach außen.", ["Kern", "Strahlungszone", "Konvektionszone", "Photosphäre", "Chromosphäre", "Korona"],
      "Im Kern läuft die Fusion. Die Energie wandert durch Strahlung, dann durch Strömung nach außen. Die Photosphäre ist die sichtbare Oberfläche.",
      "Innen der Kern, außen die Korona.")
mc("Woher stammt die Energie der Sonne?", ["aus der Kernfusion von Wasserstoff zu Helium im Sonnenkern", "aus der Verbrennung von Kohle",
   "aus der Kernspaltung von Uran", "aus der Reibung der Gasschichten"], 0,
   "Im Kern verschmelzen bei etwa 15 Millionen Kelvin Wasserstoffkerne zu Helium.", "Fusion.")
mc("Wie heißt die sichtbare „Oberfläche“ der Sonne?", ["Photosphäre", "Korona", "Kern", "Konvektionszone"], 0,
   "Photo bedeutet Licht. Von dort kommt der größte Teil des Sonnenlichts, sie ist etwa 5800 K heiß.", "Photo = Licht.")
mc("Welche Temperatur hat die Oberfläche (Photosphäre) der Sonne ungefähr?", ["etwa 5800 K", "etwa 15 Millionen K", "etwa 300 K", "etwa 1000 K"], 0,
   "15 Millionen K herrschen im Kern. Die Korona ist mit über 1 Million K überraschend heiß.", "Einige tausend Kelvin.")
match("Ordne die Erscheinungen der Sonnenaktivität zu.",
      [["Sonnenflecken", "kühlere, dunkler erscheinende Stellen in der Photosphäre"],
       ["Protuberanzen", "riesige Bögen aus Gas über dem Sonnenrand"],
       ["Flares (Eruptionen)", "plötzliche, sehr starke Strahlungsausbrüche"],
       ["Sonnenwind", "Strom geladener Teilchen von der Sonne ins All"]],
      "Die Sonnenaktivität schwankt in einem Zyklus von etwa 11 Jahren.", "Flecken sind kühler.")
tf("Sonnenflecken sind dunkel, weil sie kühler sind als ihre Umgebung.", True,
   "Richtig. Sie sind etwa 1500 K kühler als die übrige Photosphäre, leuchten aber immer noch hell. Nur im Vergleich wirken sie dunkel.",
   "Dunkel im Vergleich.")
calc("Die Zahl der Sonnenflecken schwankt in einem Zyklus. Wie viele Jahre dauert ein Zyklus ungefähr?", "11 Jahre",
     "Etwa alle 11 Jahre gibt es ein Maximum der Sonnenaktivität.", "Etwas mehr als 10.")
mc("Wie entstehen Polarlichter?", ["Geladene Teilchen des Sonnenwinds werden vom Erdmagnetfeld zu den Polen gelenkt und bringen die Luft zum Leuchten.",
   "durch Spiegelung des Mondlichts am Eis", "durch Blitze über den Polen", "durch Vulkanausbrüche"], 0,
   "Nach starken Eruptionen auf der Sonne kann man Polarlichter manchmal sogar in Thüringen sehen.", "Sonnenwind und Magnetfeld.")
mc("Warum darf man niemals ohne Spezialfilter in die Sonne oder mit einem Fernglas zur Sonne schauen?",
   ["Das Licht kann die Netzhaut dauerhaft zerstören, bis zur Erblindung.", "Weil man dann niest.", "Weil das Fernglas kaputtgeht.", "Weil es verboten ist."], 0,
   "Die gebündelte Strahlung verbrennt die Netzhaut in Sekunden. Schäden sind nicht heilbar. Nur zertifizierte Sonnenfilter schützen.",
   "Augenschutz.")
multi("Welche Bedeutung hat die Sonne für die Erde?", ["Sie liefert Licht und Wärme.", "Ihre Gravitation hält die Erde auf ihrer Bahn.",
      "Sie ermöglicht Fotosynthese.", "Sie erzeugt das Magnetfeld der Erde."], [0, 1, 2],
      "Das Magnetfeld entsteht im Erdinneren. Es schützt uns aber vor dem Sonnenwind.", "Das Magnetfeld hat eine andere Ursache.")
mc("Was ist die habitable Zone um einen Stern?", ["der Abstandsbereich, in dem auf einem Planeten flüssiges Wasser möglich ist",
   "die Zone, in der keine Planeten existieren", "der heißeste Bereich eines Sterns", "der Bereich innerhalb der Korona"], 0,
   "Die Erde liegt in der habitablen Zone der Sonne, Venus zu nah, Mars am äußeren Rand.", "Habitabel = bewohnbar.")
mc("Welche Strahlung der Sonne verursacht vor allem Sonnenbrand?", ["UV-Strahlung", "Infrarotstrahlung", "sichtbares grünes Licht", "Radiowellen"], 0,
   "UV-Strahlung kann die Haut schädigen und das Hautkrebsrisiko erhöhen. Sonnencreme, Kleidung und Schatten schützen.", "Ultraviolett.")
mc("Wie entsteht Licht in einem Atom?", ["Ein Elektron wechselt von einem höheren auf ein niedrigeres Energieniveau und gibt die Energie als Licht ab.",
   "Der Atomkern verbrennt.", "Protonen stoßen zusammen.", "Das Atom dreht sich schnell."], 0,
   "Jedes Element sendet Licht ganz bestimmter Farben aus. Daran erkennt man, woraus Sterne bestehen.", "Energieniveaus.")
tf("Aus dem Licht eines Sterns kann man ablesen, welche Elemente in seiner Atmosphäre vorkommen.", True,
   "Richtig. Jedes Element hat typische Spektrallinien wie einen Fingerabdruck. So wurde Helium zuerst auf der Sonne entdeckt.", "Spektrallinien.")
mc("Was verrät die Farbe eines Sterns?", ["seine Oberflächentemperatur", "seine Entfernung", "sein Alter genau", "die Zahl seiner Planeten"], 0,
   "Blaue Sterne sind sehr heiß, rote vergleichsweise kühl.", "Wie bei glühendem Eisen.")
order("Ordne die Sternfarben nach der Oberflächentemperatur, die kühlste zuerst.", ["rot", "orange", "gelb", "weiß", "blau"],
      "Rote Sterne haben etwa 3000 K, die gelbe Sonne etwa 5800 K, blaue Sterne über 10 000 K.", "Rot ist am kühlsten.")
mc("Beteigeuze im Orion leuchtet rötlich, Rigel bläulich-weiß. Was folgt daraus?", ["Rigel hat die heißere Oberfläche.",
   "Beteigeuze ist heißer.", "Beide sind gleich heiß.", "Rigel ist näher."], 0, "Bläuliche Sterne sind heißer als rötliche.", "Blau = heiß.")
mc("Auf einer LED-Lampe steht „2700 K, warmweiß“. Was bedeutet die Angabe?", ["Das Licht hat eine Farbe wie ein Körper mit 2700 K, also rötlich-gelb.",
   "Die Lampe wird 2700 °C heiß.", "Die Lampe hält 2700 Stunden.", "Die Lampe hat 2700 Watt."], 0,
   "Die Farbtemperatur beschreibt die Lichtfarbe. Tageslichtweiß liegt bei etwa 5500 bis 6500 K, wie die Sonne.", "Farbtemperatur.")
tf("Eine Lampe mit 6500 K Farbtemperatur leuchtet bläulicher als eine mit 2700 K.", True,
   "Richtig. Höhere Farbtemperatur bedeutet bläulicheres, „kälteres“ Licht, genau wie bei heißen Sternen.", "Wie bei Sternen.")
mc("Wie entstehen Sterne?", ["Eine Gas- und Staubwolke zieht sich durch ihre Gravitation zusammen, bis im Kern die Kernfusion zündet.",
   "Sie werden von Planeten ausgestoßen.", "Sie entstehen aus Kometen.", "Sie bestehen seit jeher unverändert."], 0,
   "Der Orionnebel ist ein bekanntes Sternentstehungsgebiet, das man schon mit einem Fernglas sieht.", "Gravitation und Fusion.")
mc("Wovon hängt vor allem ab, wie sich ein Stern entwickelt und wie er endet?", ["von seiner Masse", "von seiner Farbe am Anfang",
   "von seinem Namen", "von der Zahl seiner Planeten"], 0, "Massereiche Sterne leben kurz und enden spektakulär, massearme leben lange.", "Masse.")
match("Ordne den Sternen ihr Endstadium zu.",
      [["Stern wie die Sonne", "Weißer Zwerg (nach Roter-Riese-Phase)"], ["Stern mit etwa 10 Sonnenmassen", "Supernova und Neutronenstern"],
       ["Stern mit sehr großer Masse (über etwa 25 Sonnenmassen)", "Supernova und Schwarzes Loch"]],
      "Je größer die Masse, desto dichter ist das Endstadium.", "Je schwerer, desto extremer.")
tf("Massereiche Sterne leben länger als massearme Sterne.", False,
   "Falsch. Massereiche Sterne verbrauchen ihren Brennstoff viel schneller. Sie leben nur einige Millionen Jahre, die Sonne etwa 10 Milliarden Jahre.",
   "Wer verbraucht schneller?")
mc("Was wird die Sonne in etwa 5 Milliarden Jahren?", ["ein Roter Riese, danach ein Weißer Zwerg", "ein Schwarzes Loch", "ein Neutronenstern",
   "ein Planet"], 0, "Für eine Supernova ist die Sonne zu massearm.", "Die Sonne ist ein eher kleiner Stern.")
mc("Was ist eine Supernova?", ["die gewaltige Explosion eines massereichen Sterns am Ende seines Lebens", "ein neu entstehender Stern",
   "ein besonders heller Planet", "ein Komet in Sonnennähe"], 0,
   "Eine Supernova kann kurze Zeit heller leuchten als eine ganze Galaxie. Dabei entstehen auch schwere Elemente.", "Explosion.")
tf("Viele Atome in unserem Körper, zum Beispiel Kohlenstoff und Sauerstoff, wurden einst in Sternen erzeugt.", True,
   "Richtig. Schwerere Elemente als Helium entstanden durch Kernfusion in Sternen und wurden bei deren Ende ins All verteilt.", "Sternenstaub.")
mc("Was ist ein Lichtjahr?", ["die Strecke, die das Licht in einem Jahr zurücklegt", "die Zeit, die ein Stern leuchtet",
   "ein Jahr mit besonders viel Sonnenschein", "die Umlaufzeit eines Sterns"], 0, "1 Lichtjahr ≈ 9,5 Billionen km.", "Eine Strecke.")
calc("Die Sonne ist 150 000 000 km entfernt, Licht legt 300 000 km pro Sekunde zurück. Wie viele Sekunden braucht das Licht von der Sonne zur Erde?", "500 s",
     "t = s : c = 150 000 000 km : 300 000 km/s = 500 s ≈ 8,3 min.", "t = s : c")
mc("Mit welcher Methode bestimmt man die Entfernung naher Sterne?", ["mit der Parallaxe: Man beobachtet die scheinbare Verschiebung des Sterns von zwei Positionen der Erdbahn aus",
   "mit einem Maßband", "mit einem Radarecho", "durch Wiegen des Sterns"], 0,
   "Je näher der Stern, desto größer seine scheinbare Verschiebung vor dem Hintergrund. Das kennt man vom Daumensprung.",
   "Halte den Daumen hoch und schließe abwechselnd die Augen.")
tf("Je weiter ein Stern entfernt ist, desto kleiner ist seine Parallaxe.", True,
   "Richtig. Darum funktioniert die Methode nur für relativ nahe Sterne. Es gilt d (in pc) = 1 : p (in Bogensekunden).", "Daumensprung mit weit entferntem Daumen.")
calc("Ein Stern hat die Parallaxe 0,1 Bogensekunden. Wie weit ist er in Parsec entfernt? (d = 1 : p)", "10 pc",
     "d = 1 : 0,1 = 10 pc. Das sind etwa 32,6 Lichtjahre.", "d = 1 : p")
calc("Ein Stern ist 4 Parsec entfernt. 1 pc sind etwa 3,26 Lichtjahre. Wie viele Lichtjahre sind das?", "13,04 Lichtjahre",
     "4 · 3,26 Lj = 13,04 Lj.", "Mit 3,26 multiplizieren.", alt=["13,04 Lj", "13,04 ly"])
mc("Welcher Stern ist der Sonne am nächsten?", ["Proxima Centauri (etwa 4,2 Lichtjahre)", "Polarstern", "Sirius", "Beteigeuze"], 0,
   "Proxima Centauri gehört zum Alpha-Centauri-System und ist vom Südhimmel aus zu sehen.", "Proxima = die Nächste.")
mc("Wie alt ist das Universum nach heutigem Wissen ungefähr?", ["etwa 13,8 Milliarden Jahre", "etwa 6000 Jahre", "etwa 4,6 Milliarden Jahre",
   "unendlich alt"], 0, "4,6 Milliarden Jahre ist das Alter der Sonne und der Erde.", "Älter als das Sonnensystem.")
mc("Wie nennt man die Theorie über den Anfang des Universums aus einem sehr heißen, dichten Zustand?", ["Urknall", "Kopernikanische Wende",
   "Plattentektonik", "Gravitationsgesetz"], 0, "Seitdem dehnt sich das Universum aus und kühlt ab.", "Englisch: Big Bang.")
multi("Welche Beobachtungen stützen die Urknalltheorie?", ["Die Galaxien entfernen sich voneinander (Expansion).",
      "Es gibt eine schwache Hintergrundstrahlung aus allen Richtungen.", "Im All gibt es viel Wasserstoff und Helium.",
      "Die Erde dreht sich um sich selbst."], [0, 1, 2],
      "Die Erddrehung hat mit dem Urknall nichts zu tun.", "Eins betrifft nur die Erde.")
mc("Welche Form hat unsere Galaxie, die Milchstraße?", ["eine Balkenspirale (flache Scheibe mit Spiralarmen)", "eine Kugel",
   "ein Würfel", "ein Ring ohne Mitte"], 0, "Von der Erde aus sehen wir die Scheibe von innen als helles Band am Himmel.", "Spiralarme.")
mc("Wie groß ist der Durchmesser der Milchstraßenscheibe ungefähr?", ["etwa 100 000 Lichtjahre", "etwa 100 Lichtjahre",
   "etwa 1 Lichtjahr", "etwa 100 Milliarden Lichtjahre"], 0, "Sie enthält etwa 100 bis 400 Milliarden Sterne.", "Sehr groß, aber nicht das ganze Universum.")
tf("Die Sonne steht im Zentrum der Milchstraße.", False,
   "Falsch. Sie liegt in einem Spiralarm, etwa 26 000 Lichtjahre vom Zentrum entfernt, und umläuft es in etwa 230 Millionen Jahren.",
   "Wo liegt unser Sonnensystem?")
mc("Was befindet sich im Zentrum der Milchstraße?", ["ein supermassereiches Schwarzes Loch", "die Sonne", "die Erde", "nichts"], 0,
   "Es heißt Sagittarius A* und hat etwa 4 Millionen Sonnenmassen.", "Sehr viel Masse auf kleinem Raum.")
match("Ordne die Sternhaufen zu.",
      [["Kugelsternhaufen", "sehr alte Sterne, kugelförmig, im Halo um die Milchstraße"],
       ["offener Sternhaufen", "junge Sterne, locker verteilt, in der Scheibe (z. B. Plejaden)"],
       ["Sternentstehungsgebiet", "leuchtende Gaswolke, in der neue Sterne entstehen (z. B. Orionnebel)"]],
      "Der Herkuleshaufen ist ein bekannter Kugelsternhaufen am Nordhimmel.", "Kugel = alt, offen = jung.")
order("Ordne von der kleinsten zur größten Struktur.", ["Erde", "Sonnensystem", "Milchstraße", "Lokale Gruppe", "Virgo-Superhaufen"],
      "Die Milchstraße gehört mit der Andromeda-Galaxie zur Lokalen Gruppe, diese zum Virgo-Superhaufen.", "Vom Planeten zum Superhaufen.")
mc("Was ist die Andromeda-Galaxie?", ["die nächste große Spiralgalaxie, etwa 2,5 Millionen Lichtjahre entfernt", "ein Sternbild ohne Bedeutung",
   "ein Planet im Sonnensystem", "ein Stern in der Milchstraße"], 0,
   "Sie ist das am weitesten entfernte Objekt, das man in dunklen Nächten mit bloßem Auge sehen kann.", "Mit bloßem Auge sichtbar.")
tf("Das Licht der Andromeda-Galaxie, das wir heute sehen, wurde vor etwa 2,5 Millionen Jahren ausgesandt.", True,
   "Richtig. Ein Blick in die Ferne ist immer ein Blick in die Vergangenheit.", "Lichtlaufzeit.")
short("Wie heißt die Galaxie, in der unser Sonnensystem liegt?", ["Milchstraße", "Milchstrasse", "Galaxis", "Milchstraßensystem"],
      "Der Name kommt vom milchig hellen Band am Nachthimmel.", "Sie hat einen Namen wie ein Getränk.")
short("Wie heißt das Endstadium eines Sterns wie der Sonne?", ["Weißer Zwerg", "weisser Zwerg"],
      "Ein Weißer Zwerg ist etwa so groß wie die Erde, aber sehr dicht.", "Klein und heiß.")
short("Mit welchem Gerät beobachtet man in der Astronomie vor allem?", ["Teleskop", "Fernrohr"],
      "Große Teleskope sammeln viel Licht und machen so auch lichtschwache Objekte sichtbar.", "Fern …")
mc("Warum stehen große Sternwarten oft auf hohen Bergen in trockenen Gegenden?", ["Dort ist die Luft klar, trocken und ruhig, und es gibt wenig Lichtverschmutzung.",
   "weil es dort wärmer ist", "weil man den Sternen dort näher ist", "weil es dort häufiger regnet"], 0,
   "Wolken, Wasserdampf und Stadtlicht stören astronomische Beobachtungen.", "Störungen vermeiden.")
free("Beschreibe den Lebensweg eines Sterns wie der Sonne von der Entstehung bis zum Endstadium.",
     "Der Stern entsteht aus einer Gas- und Staubwolke, die sich durch Gravitation zusammenzieht, bis im Kern die Fusion von Wasserstoff zu Helium zündet. "
     "Milliarden Jahre lang leuchtet er stabil. Wenn der Wasserstoff im Kern verbraucht ist, bläht er sich zum Roten Riesen auf. "
     "Schließlich stößt er seine äußeren Schichten ab und der Kern bleibt als Weißer Zwerg zurück.",
     ["Entstehung aus Gaswolke durch Gravitation", "Kernfusion im Kern", "Roter Riese", "Weißer Zwerg"])

# ------------------------------------------------------------------ Kl. 10: Erhaltungssätze (48)
TOPICS.append({"id": "erhaltungssaetze", "name": "Erhaltungssätze: Arbeit, Energie und Impuls", "grade": "10"})
topic("erhaltungssaetze")
cloze("Mechanische Arbeit wird verrichtet, wenn eine Kraft längs eines Weges wirkt: W = ___ · ___.", [["F"], ["s"]],
      "Die Kraft muss dabei in Wegrichtung wirken. Einheit: 1 J = 1 N · 1 m.", "Kraft mal Weg.")
calc("Mia schiebt einen Wagen mit 50 N über 4 m. Wie viel Arbeit verrichtet sie?", "200 J", "W = F · s = 50 N · 4 m = 200 J.", "W = F · s")
calc("Ein Kasten mit 20 kg wird 3 m hoch gehoben. Wie groß ist die Hubarbeit? Rechne mit g = 10 N/kg.", "600 J",
     "W = m · g · h = 20 kg · 10 N/kg · 3 m = 600 J.", "Hubarbeit = Gewichtskraft · Höhe")
tf("Wer einen schweren Koffer nur ruhig in der Hand hält, verrichtet im physikalischen Sinne keine Arbeit am Koffer.", True,
   "Richtig. Der Koffer bewegt sich nicht, der Weg ist null. Man wird trotzdem müde, weil die Muskeln Energie umsetzen.", "Weg = 0.")
short("Wie heißt die Einheit der Arbeit und der Energie?", ["Joule", "J"], "Benannt nach James Prescott Joule. 1 J = 1 N · m.",
      "Benannt nach einem englischen Physiker.")
cloze("Goldene Regel der Mechanik: Was man an ___ spart, muss man an ___ zusetzen.", [["Kraft"], ["Weg"]],
      "Kraftwandler wie Hebel, Rollen und schiefe Ebenen verringern die nötige Kraft, verlängern aber den Weg. Die Arbeit bleibt gleich.",
      "Kraft und Weg.")
mc("Was bleibt bei einer kraftumformenden Einrichtung (ohne Reibung) gleich?", ["die Arbeit", "die Kraft", "der Weg", "die Masse des Seils"], 0,
   "Kraft mal Weg bleibt gleich. Darum kann man mit keiner Maschine Arbeit sparen.", "W = F · s")
calc("Ein Hebel: Eine Last von 600 N hängt 0,5 m vom Drehpunkt entfernt. Mit welcher Kraft muss man am anderen Ende in 1,5 m Abstand ziehen, damit Gleichgewicht herrscht?",
     "200 N", "Hebelgesetz: F₁ · a₁ = F₂ · a₂, also F = 600 N · 0,5 m : 1,5 m = 200 N.", "Kraft mal Kraftarm = Last mal Lastarm")
calc("Mit einer losen Rolle wird eine Last von 400 N gehoben. Welche Zugkraft ist nötig (Rolle und Reibung vernachlässigt)?", "200 N",
     "Die Last hängt an zwei Seilstücken, jedes trägt die Hälfte: 200 N.", "Zwei tragende Seilstücke.")
calc("Mit der losen Rolle soll die Last um 1 m gehoben werden. Wie viel Seil muss man ziehen (in m)?", "2 m",
     "Halbe Kraft, doppelter Weg: 2 m. Die Arbeit bleibt 400 J.", "Goldene Regel.")
calc("Ein Flaschenzug hat 4 tragende Seilstücke. Wie groß ist die Zugkraft, um eine Last von 800 N zu heben?", "200 N",
     "F = 800 N : 4 = 200 N.", "Last durch Zahl der tragenden Seile.")
calc("Mit dem Flaschenzug (4 tragende Seilstücke) wird eine Last 1,5 m hoch gehoben. Wie viel Seil muss man ziehen?", "6 m",
     "s = 4 · 1,5 m = 6 m.", "Viertel Kraft, vierfacher Weg.")
calc("Ein Fass mit der Gewichtskraft 900 N wird über eine 3 m lange Rampe 1 m hoch gerollt. Welche Kraft braucht man mindestens (ohne Reibung)?", "300 N",
     "Gleiche Arbeit: F · 3 m = 900 N · 1 m, also F = 300 N.", "F · l = F_G · h")
multi("Welche Werkzeuge nutzen die Hebelwirkung?", ["Schere", "Zange", "Schubkarre", "Lineal"], [0, 1, 2],
      "Lange Griffe ergeben einen langen Kraftarm und damit eine kleine nötige Kraft.", "Wo gibt es einen Drehpunkt?")
mc("Warum lassen sich Schrauben mit einem langen Schraubenschlüssel leichter lösen?", ["Der längere Hebelarm verringert die nötige Kraft.",
   "Weil der Schlüssel schwerer ist.", "Weil die Schraube wärmer wird.", "Das stimmt nicht."], 0,
   "Das Drehmoment ist Kraft mal Hebelarm. Mit langem Arm reicht eine kleinere Kraft.", "Hebelgesetz.")
match("Ordne jeder Energieform ihre Formel zu.",
      [["kinetische Energie", "E = ½ · m · v²"], ["potenzielle Energie (Lageenergie)", "E = m · g · h"], ["mechanische Arbeit", "W = F · s"]],
      "Kinetisch kommt von griechisch kinesis = Bewegung.", "Bewegung → v, Lage → h.")
calc("Ein Ball (2 kg) fliegt mit 3 m/s. Wie groß ist seine kinetische Energie?", "9 J", "E = ½ · 2 kg · (3 m/s)² = 9 J.", "E = ½ · m · v²")
calc("Ein Auto mit 1000 kg fährt 20 m/s. Wie groß ist seine kinetische Energie in kJ?", "200 kJ",
     "E = ½ · 1000 kg · 400 m²/s² = 200 000 J = 200 kJ.", "E = ½ · m · v²")
calc("Ein Blumentopf (5 kg) steht 4 m hoch auf einem Balkon. Wie groß ist seine potenzielle Energie gegenüber dem Boden? Rechne mit g = 10 N/kg.", "200 J",
     "E = m · g · h = 5 kg · 10 N/kg · 4 m = 200 J.", "E = m · g · h")
mc("Ein Auto fährt doppelt so schnell. Wie verändert sich seine kinetische Energie?", ["Sie wird viermal so groß.", "Sie wird doppelt so groß.",
   "Sie bleibt gleich.", "Sie halbiert sich."], 0, "E ~ v². Darum ist auch der Bremsweg bei doppelter Geschwindigkeit etwa viermal so lang.", "v steht im Quadrat.")
cloze("Energieerhaltungssatz: In einem abgeschlossenen System bleibt die ___ Energie konstant. Energie kann nur ___ werden.",
      [["gesamte"], ["umgewandelt", "übertragen", "uebertragen", "umgeformt"]],
      "Energie entsteht nicht aus dem Nichts und verschwindet nicht.", "Gesamtenergie bleibt.")
calc("Ein Stein fällt aus 5 m Höhe. Wie schnell ist er unten, wenn man den Luftwiderstand vernachlässigt? Rechne mit g = 10 m/s².", "10 m/s",
     "m · g · h = ½ · m · v², also v = √(2 · g · h) = √100 m/s = 10 m/s.", "Lageenergie wird ganz zu Bewegungsenergie.")
calc("Ein Ball wird mit 10 m/s senkrecht nach oben geworfen. Wie hoch steigt er ohne Luftwiderstand? Rechne mit g = 10 m/s².", "5 m",
     "½ · v² = g · h, also h = v² : (2g) = 100 : 20 m = 5 m.", "Bewegungsenergie wird ganz zu Lageenergie.")
order("Ordne die Energieumwandlungen bei einem springenden Ball, der losgelassen wird.",
      ["potenzielle Energie oben", "kinetische Energie kurz vor dem Boden", "Spannenergie bei der Verformung am Boden",
       "kinetische Energie beim Hochspringen", "potenzielle Energie oben (etwas weniger als vorher)"],
      "Bei jedem Aufprall wird ein Teil in Wärme umgewandelt, darum springt der Ball nicht ganz so hoch.", "Lage → Bewegung → Spannung → …")
tf("Ein Ball springt nach dem Aufprall nicht mehr ganz so hoch, weil Energie verloren geht und verschwindet.", False,
   "Falsch. Die Energie verschwindet nicht, sondern wird zum Teil in Wärme (thermische Energie) und Schall umgewandelt.", "Energie verschwindet nie.")
mc("Wo hat ein schwingendes Pendel die größte kinetische Energie?", ["am tiefsten Punkt", "an den Umkehrpunkten", "überall gleich", "nirgends"], 0,
   "Unten ist die Lageenergie am kleinsten, also die Bewegungsenergie am größten.", "Wo ist es am schnellsten?")
mc("Was ist ein Perpetuum mobile?", ["eine gedachte Maschine, die ohne Energiezufuhr ewig läuft und Arbeit verrichtet",
   "ein Elektromotor", "ein Uhrwerk mit Batterie", "ein Windrad"], 0,
   "Ein Perpetuum mobile ist unmöglich, weil es den Energieerhaltungssatz verletzen würde.", "Lateinisch: das sich ewig Bewegende.")
tf("Ein Perpetuum mobile ist unmöglich, weil durch Reibung immer Energie entwertet wird und keine Energie aus dem Nichts entstehen kann.", True,
   "Richtig. Viele historische Entwürfe (z. B. Räder mit beweglichen Gewichten) wirken auf den ersten Blick überzeugend, scheitern aber am Energieerhaltungssatz.",
   "Energieerhaltung.")
mc("Ein Erfinder behauptet, sein Gerät gebe mehr Energie ab, als ihm zugeführt wird. Was sagt die Physik dazu?", ["Das ist unmöglich, es widerspricht dem Energieerhaltungssatz.",
   "Das ist mit guten Magneten möglich.", "Das ist möglich, wenn das Gerät groß genug ist.", "Das ist bei Kälte möglich."], 0,
   "Kein Gerät kann einen Wirkungsgrad über 100 % haben.", "Wirkungsgrad.")
cloze("Der Impuls eines Körpers ist p = ___ · ___.", [["m"], ["v"]], "Einheit: kg · m/s. Der Impuls hat eine Richtung wie die Geschwindigkeit.", "Masse mal Geschwindigkeit.")
calc("Ein Läufer (80 kg) rennt mit 5 m/s. Wie groß ist sein Impuls in kg·m/s?", "400 kg·m/s", "p = m · v = 80 kg · 5 m/s = 400 kg·m/s.", "p = m · v",
     alt=["400 kg*m/s", "400 kgm/s", "400 Ns", "400 N·s"])
calc("Ein Tennisball (0,06 kg) fliegt mit 50 m/s. Berechne seinen Impuls in kg·m/s.", "3 kg·m/s", "p = 0,06 kg · 50 m/s = 3 kg·m/s.", "p = m · v",
     alt=["3 kg*m/s", "3 kgm/s", "3 Ns", "3 N·s"])
mc("Was besagt der Impulserhaltungssatz?", ["In einem abgeschlossenen System bleibt der Gesamtimpuls konstant.",
   "Jeder Körper hat immer denselben Impuls.", "Der Impuls ist immer null.", "Der Impuls wird bei Stößen größer."], 0,
   "Der Impuls, den ein Körper abgibt, nimmt ein anderer auf.", "Gesamtimpuls.")
calc("Ein Wagen (1000 kg) fährt mit 10 m/s auf einen gleich schweren, stehenden Wagen auf. Beide bleiben aneinander hängen. Wie schnell sind sie danach?", "5 m/s",
     "Vorher: p = 1000 kg · 10 m/s = 10 000 kg·m/s. Nachher: 2000 kg · v = 10 000 kg·m/s, also v = 5 m/s.", "Gesamtimpuls bleibt gleich.")
calc("Zwei Kinder stehen auf Rollschuhen und stoßen sich voneinander ab. Lea (40 kg) rollt mit 3 m/s weg. Wie schnell rollt Ben (60 kg) in die andere Richtung?", "2 m/s",
     "Vorher ist der Gesamtimpuls null. 40 kg · 3 m/s = 60 kg · v, also v = 2 m/s.", "Die Impulse sind gleich groß und entgegengesetzt.")
mc("Warum fliegt eine Rakete auch im luftleeren Weltraum?", ["Sie stößt Gas mit großem Impuls nach hinten aus und erhält dadurch Impuls nach vorn.",
   "Sie stößt sich an der Luft ab.", "Sie wird von der Sonne gezogen.", "Sie braucht Luft zum Fliegen."], 0,
   "Rückstoßprinzip: Der Gesamtimpuls von Rakete und Gas bleibt null bzw. gleich.", "Impulserhaltung.")
mc("Warum springt ein Gewehr oder eine Wasserspritzpistole beim Abfeuern nach hinten zurück?", ["wegen der Impulserhaltung (Rückstoß)",
   "wegen der Schwerkraft", "wegen der Reibung", "weil es leichter wird"], 0, "Das Geschoss bzw. Wasser erhält Impuls nach vorn, das Gerät nach hinten.", "Rückstoß.")
tf("Beim Billard stößt eine Kugel zentral auf eine gleich schwere ruhende Kugel. Die stoßende Kugel bleibt fast liegen, die andere rollt weiter.", True,
   "Richtig. Beim elastischen Stoß gleicher Massen wird der Impuls vollständig übertragen.", "Impulsübertragung.")
match("Ordne zu.", [["Erhaltungsgröße beim Stoß, mit Richtung", "Impuls"], ["Erhaltungsgröße ohne Richtung, Einheit Joule", "Energie"],
      ["keine Erhaltungsgröße, wird beim Hebel umgeformt", "Kraft"]],
      "Energie und Impuls bleiben erhalten, Kräfte können mit Kraftwandlern verändert werden.", "Was bleibt beim Hebel nicht gleich?")
short("Wie nennt man die Größe m · v?", ["Impuls"], "Der Impuls (englisch momentum) ist eine Erhaltungsgröße.", "Beginnt mit I.")
short("Wie heißt die Maschine, die es nach dem Energieerhaltungssatz nicht geben kann?", ["Perpetuum mobile"],
      "Lateinisch: das sich ständig Bewegende.", "Lateinischer Name.")
mc("Bei einer Achterbahn ohne Antrieb: Warum muss der erste Hügel der höchste sein?", ["Die Bahn kann später nie mehr Lageenergie haben als anfangs Gesamtenergie vorhanden war.",
   "Weil es sonst langweilig ist.", "Weil die Wagen sonst zu leicht sind.", "Weil der Wind von vorne kommt."], 0,
   "Wegen Reibung muss jeder spätere Hügel sogar etwas niedriger sein.", "Energieerhaltung mit Reibung.")
calc("Ein Kran hebt eine Last von 5000 N in 10 s um 6 m. Wie groß ist seine mechanische Leistung in W?", "3000 W",
     "W = 5000 N · 6 m = 30 000 J; P = W : t = 30 000 J : 10 s = 3000 W.", "Erst die Arbeit, dann P = W : t.")
mc("Was bedeutet „Energieentwertung“?", ["Energie wird in Formen umgewandelt (meist Wärme an die Umgebung), die man kaum noch nutzen kann.",
   "Energie verschwindet.", "Energie wird teurer.", "Energie entsteht neu."], 0,
   "Die Energie ist noch da, aber verteilt und nicht mehr nützlich.", "Nicht weg, aber wertlos.")
tf("Mit einem Flaschenzug spart man Arbeit.", False,
   "Falsch. Man spart Kraft, muss aber einen längeren Weg ziehen. Wegen Reibung braucht man sogar etwas mehr Arbeit.", "Goldene Regel.")
free("Beschreibe ein Experiment, mit dem man die Goldene Regel der Mechanik an einer losen Rolle überprüfen kann.",
     "Man hängt eine Last an eine lose Rolle und misst mit einem Kraftmesser die Zugkraft. Dann hebt man die Last um eine gemessene Höhe "
     "und misst, wie viel Seil man ziehen muss. Man vergleicht die Arbeit F · s am Seil mit der Hubarbeit an der Last. "
     "Ergebnis: halbe Kraft, doppelter Weg, die Arbeit ist (bis auf Reibung) gleich.",
     ["Kraft messen (Kraftmesser)", "Wege messen (Hubhöhe und Seillänge)", "Arbeit vergleichen", "Ergebnis: Kraft halb, Weg doppelt"])
calc("Ein Kind (30 kg) rutscht eine 2 m hohe Rutsche hinunter. Wie viel potenzielle Energie wird umgewandelt? Rechne mit g = 10 N/kg.", "600 J",
     "E = m · g · h = 30 kg · 10 N/kg · 2 m = 600 J. Ein Teil davon wird durch Reibung zu Wärme.", "E = m · g · h")
mc("Bei welchem Gerät ist der Kraftarm kürzer als der Lastarm, sodass man Kraft zusetzt, aber Weg gewinnt?", ["Pinzette",
   "langer Schraubenschlüssel", "Brechstange", "Nussknacker"], 0,
   "Bei der Pinzette drückt man nahe am Drehpunkt. Man braucht mehr Kraft, die Spitzen bewegen sich dafür weiter. Auch das folgt der Goldenen Regel.",
   "Wo drückt man nah am Drehpunkt?")
tf("Ein Lkw und ein Pkw fahren gleich schnell. Der Lkw hat wegen seiner größeren Masse den größeren Impuls.", True,
   "Richtig. p = m · v, bei gleichem v ist p proportional zur Masse.", "p = m · v")
mc("Ein Auto fährt mit 2 m/s gegen eine Wand und mit 4 m/s gegen eine zweite. Wie verhalten sich die kinetischen Energien?", ["Bei 4 m/s ist sie viermal so groß.",
   "Bei 4 m/s ist sie doppelt so groß.", "Sie sind gleich.", "Bei 2 m/s ist sie größer."], 0, "E ~ v²: (4 : 2)² = 4.", "Quadrat der Geschwindigkeit.")

# ------------------------------------------------------------------ Kl. 10: Mechanische Schwingungen und Wellen (48)
TOPICS.append({"id": "schwingungen_wellen", "name": "Mechanische Schwingungen und Wellen", "grade": "10"})
topic("schwingungen_wellen")
mc("Was ist eine mechanische Schwingung?", ["eine periodische Hin- und Herbewegung um eine Gleichgewichtslage", "eine Bewegung immer geradeaus",
   "eine einmalige Bewegung nach oben", "eine Kreisbewegung um die Sonne"], 0,
   "Beispiele sind Pendel, Federschwinger, Schaukel und Gitarrensaite.", "Hin und her.")
match("Ordne die Kenngrößen einer Schwingung ihrer Bedeutung zu.",
      [["Elongation (Auslenkung) y", "momentaner Abstand von der Gleichgewichtslage"], ["Amplitude", "größte Auslenkung"],
       ["Periodendauer T", "Zeit für eine vollständige Schwingung"], ["Frequenz f", "Anzahl der Schwingungen pro Sekunde"]],
      "Zwischen T und f gilt f = 1 : T.", "Amplitude = Maximum.")
cloze("Frequenz und Periodendauer hängen so zusammen: f = 1 : ___.", [["T"]], "Je kürzer eine Schwingung dauert, desto größer ist die Frequenz.", "Kehrwert.")
calc("Ein Pendel macht 20 Schwingungen in 10 s. Wie groß ist die Periodendauer?", "0,5 s", "T = 10 s : 20 = 0,5 s.", "Zeit geteilt durch Zahl der Schwingungen.")
calc("Ein Pendel macht 20 Schwingungen in 10 s. Wie groß ist die Frequenz in Hz?", "2 Hz", "f = 20 : 10 s = 2 Hz.", "Schwingungen pro Sekunde.")
calc("Eine Schwingung hat die Periodendauer 0,002 s. Wie groß ist die Frequenz?", "500 Hz", "f = 1 : 0,002 s = 500 Hz.", "f = 1 : T")
calc("Eine Stimmgabel schwingt mit 440 Hz. Wie viele Schwingungen macht sie in 5 s?", "2200", "440 · 5 = 2200 Schwingungen.", "Frequenz mal Zeit.", alt=["2200 Schwingungen"])
mc("Warum misst man beim Pendelversuch die Zeit für 10 Schwingungen statt für eine?", ["Die Reaktionszeit beim Stoppen fällt dann weniger ins Gewicht.",
   "weil eine Schwingung zu langsam ist", "weil das Pendel sonst stehen bleibt", "weil die Stoppuhr es verlangt"], 0,
   "Der Fehler von etwa 0,2 s verteilt sich auf 10 Schwingungen. Danach teilt man durch 10.", "Messunsicherheit verkleinern.")
mc("Wovon hängt die Periodendauer eines Fadenpendels (bei kleiner Auslenkung) ab?", ["von der Pendellänge", "von der Masse des Pendelkörpers",
   "von der Farbe des Fadens", "von der Amplitude"], 0, "Längere Pendel schwingen langsamer. Masse und kleine Amplituden spielen keine Rolle.", "Was muss man am Pendel ändern, damit es langsamer schwingt?")
tf("Ein schwererer Pendelkörper schwingt bei gleicher Fadenlänge langsamer.", False,
   "Falsch. Die Periodendauer eines Fadenpendels hängt nicht von der Masse ab, nur von Länge und Fallbeschleunigung.", "Masse egal.")
mc("Eine Feder mit angehängtem Körper schwingt. Wie ändert sich die Periodendauer, wenn man einen schwereren Körper anhängt?", ["Sie wird größer.",
   "Sie wird kleiner.", "Sie bleibt gleich.", "Die Feder schwingt nicht mehr."], 0,
   "Beim Federschwinger hängt T von der Masse und der Härte der Feder ab: Größere Masse, langsamere Schwingung.", "Beim Federpendel zählt die Masse.")
mc("Welche Energieumwandlung findet beim Fadenpendel statt?", ["ständig zwischen potenzieller und kinetischer Energie", "nur kinetische Energie in Wärme",
   "elektrische in mechanische Energie", "gar keine"], 0,
   "An den Umkehrpunkten ist die Lageenergie am größten, im tiefsten Punkt die Bewegungsenergie.", "Hoch und schnell wechseln sich ab.")
mc("Was ist eine gedämpfte Schwingung?", ["eine Schwingung, deren Amplitude wegen Reibung mit der Zeit abnimmt", "eine Schwingung mit wachsender Amplitude",
   "eine Schwingung ohne Energie", "eine Schwingung unter Wasser"], 0, "Ohne Energiezufuhr kommt jede reale Schwingung irgendwann zur Ruhe.", "Amplitude nimmt ab.")
tf("Bei einer ungedämpften Schwingung bleibt die Amplitude gleich.", True, "Richtig. Das gelingt in der Praxis nur, wenn man Energie nachliefert, z. B. beim Anschubsen einer Schaukel.", "Ungedämpft.")
mc("Wie sieht das y-t-Diagramm einer ungedämpften Schwingung aus?", ["eine Sinuskurve mit gleichbleibender Amplitude", "eine Gerade",
   "eine Sinuskurve mit kleiner werdender Amplitude", "eine Parabel"], 0, "Bei gedämpften Schwingungen werden die Ausschläge immer kleiner.", "Gleichmäßig auf und ab.")
mc("Im y-t-Diagramm liegen zwischen zwei Wellenbergen der Schwingung 0,4 s. Was ist das?", ["die Periodendauer", "die Amplitude", "die Frequenz", "die Wellenlänge"], 0,
   "Von einem Maximum zum nächsten vergeht genau eine Periode. Hier ist f = 1 : 0,4 s = 2,5 Hz.", "Zeitabstand.")
mc("Was ist eine mechanische Welle?", ["die Ausbreitung einer Schwingung im Raum, wobei Energie, aber kein Stoff transportiert wird",
   "ein Strom von Wasser in eine Richtung", "eine Kreisbewegung", "ein Lichtstrahl"], 0,
   "Bei einer Welle schwingen die Teilchen nur um ihre Ruhelage, die Schwingung wandert weiter.", "Energie wandert, Stoff bleibt.")
tf("Bei einer Wasserwelle wandert das Wasser mit der Welle bis ans Ufer.", False,
   "Falsch. Ein Korken auf dem Wasser bewegt sich nur auf und ab. Weiter wandert die Energie der Schwingung.", "Denk an einen Korken.")
match("Ordne die Wellenarten zu.", [["Querwelle (Transversalwelle)", "Teilchen schwingen senkrecht zur Ausbreitungsrichtung"],
      ["Längswelle (Longitudinalwelle)", "Teilchen schwingen in Ausbreitungsrichtung"]],
      "Seilwellen sind Querwellen, Schall in Luft ist eine Längswelle.", "Quer oder längs.")
mc("Was für eine Welle ist Schall in Luft?", ["eine Längswelle aus Verdichtungen und Verdünnungen", "eine Querwelle", "eine elektromagnetische Welle",
   "gar keine Welle"], 0, "Die Luftteilchen schwingen in Ausbreitungsrichtung hin und her.", "Verdichtungen.")
cloze("Für Wellen gilt: Ausbreitungsgeschwindigkeit c = ___ · ___.", [["λ", "Lambda"], ["f"]],
      "Wellenlänge mal Frequenz. Die Wellenlänge ist der Abstand zweier benachbarter Wellenberge.", "Wellenlänge mal Frequenz.")
calc("Schall breitet sich in Luft mit 340 m/s aus. Welche Wellenlänge hat ein Ton mit 340 Hz?", "1 m", "λ = c : f = 340 m/s : 340 Hz = 1 m.", "λ = c : f")
calc("Welche Wellenlänge hat ein Ton mit 680 Hz in Luft (c = 340 m/s)?", "0,5 m", "λ = 340 m/s : 680 Hz = 0,5 m.", "λ = c : f")
calc("Eine Wasserwelle hat die Wellenlänge 2 m und die Frequenz 0,5 Hz. Wie schnell breitet sie sich aus?", "1 m/s", "c = λ · f = 2 m · 0,5 Hz = 1 m/s.", "c = λ · f")
calc("Eine Seilwelle breitet sich mit 6 m/s aus, ihre Wellenlänge ist 1,5 m. Wie groß ist die Frequenz?", "4 Hz", "f = c : λ = 6 m/s : 1,5 m = 4 Hz.", "f = c : λ")
calc("Nach einem Blitz hört Jonas den Donner 3 s später. Wie weit ist das Gewitter ungefähr entfernt? (c = 340 m/s)", "1020 m",
     "s = c · t = 340 m/s · 3 s = 1020 m, also etwa 1 km.", "Das Licht kommt fast sofort an.")
calc("Ben ruft vor einer Felswand und hört das Echo nach 2 s. Wie weit ist die Wand entfernt? (c = 340 m/s)", "340 m",
     "Der Schall legt in 2 s 680 m zurück, hin und zurück. Die Wand ist halb so weit weg: 340 m.", "Hin und zurück!")
tf("Schall kann sich im luftleeren Weltraum ausbreiten.", False, "Falsch. Schall braucht einen Stoff (Luft, Wasser, Festkörper), dessen Teilchen schwingen können.", "Was schwingt beim Schall?")
order("Ordne die Stoffe nach der Schallgeschwindigkeit, die kleinste zuerst.", ["Luft", "Wasser", "Stahl"],
      "Luft etwa 340 m/s, Wasser etwa 1500 m/s, Stahl etwa 5000 m/s.", "Je fester die Teilchen gekoppelt sind …")
mc("Wie hängt die Tonhöhe mit der Frequenz zusammen?", ["Je größer die Frequenz, desto höher der Ton.", "Je größer die Frequenz, desto tiefer der Ton.",
   "Die Tonhöhe hängt von der Amplitude ab.", "Gar nicht."], 0, "Hohe Töne schwingen schnell, tiefe langsam.", "Schnell = hoch.")
mc("Wie hängt die Lautstärke mit der Schwingung zusammen?", ["Je größer die Amplitude, desto lauter der Ton.", "Je größer die Frequenz, desto lauter.",
   "Je kleiner die Amplitude, desto lauter.", "Gar nicht."], 0, "Starkes Anschlagen erzeugt große Ausschläge und damit laute Töne.", "Großer Ausschlag.")
mc("Welchen Frequenzbereich kann ein junger Mensch ungefähr hören?", ["etwa 20 Hz bis 20 000 Hz", "etwa 1 Hz bis 100 Hz",
   "etwa 1000 Hz bis 1 000 000 Hz", "alle Frequenzen"], 0, "Darunter liegt Infraschall, darüber Ultraschall. Mit dem Alter sinkt die obere Grenze.", "20 bis 20 000.")
match("Ordne die Frequenzbereiche zu.", [["Infraschall", "unter etwa 20 Hz"], ["Hörschall", "etwa 20 Hz bis 20 kHz"], ["Ultraschall", "über etwa 20 kHz"]],
      "Fledermäuse und Delfine nutzen Ultraschall, Elefanten verständigen sich auch mit Infraschall.", "Infra = unter, ultra = über.")
mc("Wie kann man bei einer Gitarre einen höheren Ton erzeugen?", ["die Saite verkürzen (greifen) oder stärker spannen", "die Saite länger machen",
   "leiser zupfen", "die Gitarre umdrehen"], 0, "Kürzere, straffere und dünnere Saiten schwingen schneller.", "Kürzer = schneller.")
mc("Wie entsteht bei einer Flöte der Ton?", ["Die Luftsäule im Rohr wird zum Schwingen angeregt.", "Eine Saite schwingt.",
   "Ein Fell schwingt.", "Elektrischer Strom fließt."], 0, "Durch Schließen und Öffnen der Löcher ändert man die Länge der schwingenden Luftsäule.", "Was ist in der Flöte?")
multi("Welche Eigenschaften zeigen alle Wellen?", ["Reflexion", "Brechung", "Beugung", "Rosten"], [0, 1, 2],
      "Dazu kommt noch die Interferenz (Überlagerung). Rosten ist eine chemische Reaktion.", "Eins ist Chemie.")
mc("Was passiert, wenn sich zwei Wellenberge überlagern?", ["Sie verstärken sich (Interferenz).", "Sie verschwinden immer.",
   "Sie prallen ab wie Bälle.", "Sie werden zu Licht."], 0, "Treffen Berg und Tal aufeinander, können sie sich auslöschen. Das nutzen Kopfhörer mit Geräuschunterdrückung.", "Überlagerung.")
mc("Was ist ein Echo?", ["reflektierter Schall", "gebrochener Schall", "besonders lauter Schall", "Schall im Vakuum"], 0,
   "Echolot und Ultraschalluntersuchung arbeiten mit reflektierten Schallwellen.", "Reflexion.")
mc("Warum hört man einen Freund auch um eine Hausecke herum?", ["Schallwellen werden an Kanten gebeugt.", "Schall breitet sich nur geradlinig aus.",
   "Schall wird vom Haus verstärkt.", "Das geht gar nicht."], 0, "Beugung ist bei Schall deutlich, weil seine Wellenlänge im Bereich von Metern liegt.", "Beugung.")
short("Wie heißt die Einheit des Schallpegels, mit der man Lautstärke angibt?", ["Dezibel", "dB"], "Ab etwa 85 dB über längere Zeit kann das Gehör geschädigt werden.", "Abkürzung dB.")
multi("Welche Maßnahmen schützen vor Lärm?", ["Lärmschutzwände an Autobahnen", "Gehörschutz bei lauter Arbeit", "Kopfhörer nicht zu laut stellen",
      "Lautsprecher direkt ans Ohr halten"], [0, 1, 2], "Lärm kann Hörschäden und Stress verursachen. Hörschäden sind oft nicht heilbar.", "Eins schadet.")
short("Wie heißt der Abstand zweier benachbarter Wellenberge?", ["Wellenlänge", "λ", "Lambda"], "Formelzeichen λ (Lambda), Einheit Meter.", "Griechisch λ.")
short("Wie nennt man Schall mit Frequenzen über 20 000 Hz?", ["Ultraschall"], "In der Medizin nutzt man Ultraschall zur Untersuchung (Sonografie).", "Ultra = jenseits.")
free("Beschreibe, wie man mit einem Fadenpendel die Periodendauer möglichst genau bestimmt, und nenne zwei Fehlerquellen.",
     "Man lenkt das Pendel wenig aus und misst mit der Stoppuhr die Zeit für 10 Schwingungen. Diese Messung wiederholt man mehrmals, bildet den Mittelwert "
     "und teilt durch 10. Fehlerquellen sind die Reaktionszeit beim Starten und Stoppen, ungenaues Zählen der Schwingungen und eine zu große Auslenkung.",
     ["mehrere Schwingungen messen und teilen", "Messung wiederholen, Mittelwert", "mindestens zwei Fehlerquellen"])
calc("Ein Fadenpendel braucht für 10 Schwingungen 14 s. Wie groß ist seine Periodendauer?", "1,4 s", "T = 14 s : 10 = 1,4 s.", "Durch 10 teilen.")
mc("Was passiert bei Resonanz?", ["Ein schwingungsfähiger Körper wird im Takt seiner Eigenfrequenz angeregt und schwingt dabei besonders stark.",
   "Eine Schwingung hört sofort auf.", "Zwei Wellen löschen sich aus.", "Ein Ton wird tiefer."], 0,
   "Beim Schaukeln stößt man im richtigen Takt an. Bei Brücken und Maschinen kann Resonanz gefährlich werden.", "Denk an das Anschubsen einer Schaukel.")
tf("Ein Ton mit 100 Hz hat in Luft eine größere Wellenlänge als ein Ton mit 1000 Hz.", True,
   "Richtig. Bei gleicher Geschwindigkeit gilt λ = c : f, also kleinere Frequenz, größere Wellenlänge.", "λ = c : f")
mc("Ein Schiff sendet ein Ultraschallsignal zum Meeresgrund. Das Echo kommt nach 2 s zurück, Schall hat im Wasser 1500 m/s. Wie tief ist das Meer?",
   ["1500 m", "3000 m", "750 m", "6000 m"], 0, "Weg hin und zurück: 1500 m/s · 2 s = 3000 m. Die Tiefe ist die Hälfte: 1500 m.", "Hin und zurück!")
order("Ordne die Töne nach ihrer Höhe, den tiefsten zuerst.", ["50 Hz (Brummen)", "440 Hz (Kammerton a)", "4000 Hz (Pfeifen)", "15 000 Hz (sehr hohes Fiepen)"],
      "Je größer die Frequenz, desto höher der Ton.", "Nach der Frequenz ordnen.")

# ------------------------------------------------------------------ Kl. 10: Elektromagnetische Wellen und Strahlungshaushalt der Erde (48)
TOPICS.append({"id": "strahlung_klima", "name": "Elektromagnetisches Spektrum und Strahlungshaushalt der Erde", "grade": "10"})
topic("strahlung_klima")
order("Ordne die elektromagnetischen Wellen nach der Wellenlänge, die größte zuerst.",
      ["Radiowellen", "Mikrowellen", "Infrarotstrahlung", "sichtbares Licht", "Ultraviolettstrahlung", "Röntgenstrahlung", "Gammastrahlung"],
      "Je kleiner die Wellenlänge, desto größer die Frequenz und die Energie der Strahlung.", "Radio ist am längsten.")
mc("Welche Geschwindigkeit haben alle elektromagnetischen Wellen im Vakuum?", ["etwa 300 000 km/s", "etwa 340 m/s", "etwa 1500 m/s", "etwa 30 km/s"], 0,
   "Die Lichtgeschwindigkeit c ≈ 300 000 km/s gilt für Radiowellen ebenso wie für Gammastrahlung.", "Lichtgeschwindigkeit.")
tf("Elektromagnetische Wellen brauchen keinen Stoff, um sich auszubreiten.", True,
   "Richtig. Darum erreicht uns das Licht der Sonne durch das leere All, Schall dagegen nicht.", "Sonnenlicht.")
match("Ordne den Lichtfarben die passende Wellenlänge zu.", [["rot", "etwa 700 nm"], ["grün", "etwa 530 nm"], ["violett", "etwa 400 nm"]],
      "Sichtbares Licht reicht von etwa 380 nm (violett) bis 780 nm (rot). 1 nm ist ein Milliardstel Meter.", "Rot hat die größte Wellenlänge.")
cloze("Auch für Licht gilt c = λ · f. Je kleiner die Wellenlänge, desto ___ die Frequenz. Blaues Licht hat eine ___ Frequenz als rotes.",
      [["größer", "groesser", "höher", "hoeher"], ["größere", "groessere", "höhere", "hoehere"]],
      "Bei gleicher Geschwindigkeit sind Wellenlänge und Frequenz umgekehrt proportional.", "λ · f bleibt gleich.")
calc("Ein UKW-Radiosender sendet mit 100 MHz (100 000 000 Hz). Wie groß ist die Wellenlänge? (c = 300 000 000 m/s)", "3 m",
     "λ = c : f = 300 000 000 m/s : 100 000 000 Hz = 3 m.", "λ = c : f")
calc("Ein WLAN funkt mit 5 GHz (5 000 000 000 Hz). Wie groß ist die Wellenlänge in cm? (c = 300 000 000 m/s)", "6 cm",
     "λ = 300 000 000 : 5 000 000 000 m = 0,06 m = 6 cm.", "λ = c : f, dann in cm umrechnen.")
calc("Ein Mittelwellensender hat die Wellenlänge 300 m. Wie groß ist seine Frequenz in kHz? (c = 300 000 000 m/s)", "1000 kHz",
     "f = c : λ = 300 000 000 m/s : 300 m = 1 000 000 Hz = 1000 kHz.", "f = c : λ")
match("Ordne jeder Strahlungsart eine Anwendung zu.",
      [["Radiowellen", "Rundfunk und Mobilfunk"], ["Mikrowellen", "Erwärmen von Speisen"], ["Infrarotstrahlung", "Wärmebildkamera und Fernbedienung"],
       ["Ultraviolettstrahlung", "Prüfen von Geldscheinen"], ["Röntgenstrahlung", "Durchleuchten von Knochen und Gepäck"]],
      "Alle diese Strahlungsarten sind elektromagnetische Wellen, sie unterscheiden sich nur in der Wellenlänge.", "Von lang nach kurz.")
mc("Wie kann man Infrarotstrahlung sichtbar machen?", ["mit einer Wärmebildkamera oder der Handykamera bei einer Fernbedienung",
   "mit einer Lupe", "mit einem Spiegel", "gar nicht"], 0,
   "Viele Handykameras zeigen das Infrarotlicht der Fernbedienung als hellen Fleck.", "Probier es mit der Fernbedienung.")
mc("Wer entdeckte 1800 die Infrarotstrahlung, indem er ein Thermometer hinter das rote Ende eines Spektrums legte?",
   ["Wilhelm Herschel", "Wilhelm Conrad Röntgen", "Isaac Newton", "Heinrich Hertz"], 0,
   "Das Thermometer zeigte jenseits des sichtbaren Rots eine Erwärmung an.", "Er entdeckte auch den Uranus.")
mc("Wer entdeckte 1895 die nach ihm benannte Strahlung?", ["Wilhelm Conrad Röntgen", "Wilhelm Herschel", "Albert Einstein", "Marie Curie"], 0,
   "Röntgen erhielt dafür 1901 den ersten Nobelpreis für Physik.", "Die Strahlung trägt seinen Namen.")
mc("Welche Strahlung der Sonne wird zum großen Teil von der Ozonschicht zurückgehalten?", ["UV-Strahlung", "sichtbares Licht", "Infrarotstrahlung",
   "Radiowellen"], 0, "Ozon in der Stratosphäre absorbiert den gefährlichsten Teil der UV-Strahlung.", "Sonnenbrand.")
mc("Welche Strahlungsarten sind ionisierend?", ["Röntgen- und Gammastrahlung (und kurzwelliges UV)", "Radiowellen", "Mikrowellen", "Infrarotstrahlung"], 0,
   "Nur sehr kurzwellige Strahlung hat genug Energie, um Elektronen aus Atomen zu lösen.", "Kurze Wellenlänge, hohe Energie.")
tf("Je kürzer die Wellenlänge einer elektromagnetischen Strahlung, desto energiereicher ist sie.", True,
   "Richtig. Darum ist UV-Licht für die Haut gefährlicher als sichtbares Licht.", "Gamma ist am energiereichsten.")
match("Ordne die Wechselwirkungen von Strahlung mit Materie zu.",
      [["Reflexion", "Strahlung wird zurückgeworfen"], ["Absorption", "Strahlung wird aufgenommen, der Körper erwärmt sich"],
       ["Transmission", "Strahlung geht durch den Stoff hindurch"], ["Streuung", "Strahlung wird in viele Richtungen abgelenkt"],
       ["Emission", "ein Körper sendet Strahlung aus"]],
      "Was passiert, hängt vom Stoff und von der Wellenlänge ab.", "Trans = hindurch.")
mc("Warum ist der Himmel blau?", ["Blaues Licht wird an den Luftteilchen stärker gestreut als rotes.", "Weil er das Meer spiegelt.",
   "Weil die Luft blau gefärbt ist.", "Weil die Sonne blau leuchtet."], 0,
   "Kurzwelliges Licht wird viel stärker gestreut. Bei Sonnenuntergang ist der Weg durch die Luft lang, darum bleibt vor allem Rot übrig.", "Streuung.")
tf("Fensterglas lässt sichtbares Licht durch, hält aber einen großen Teil der langwelligen Infrarotstrahlung zurück.", True,
   "Richtig. Darum heizt sich ein Auto in der Sonne stark auf. Dasselbe Prinzip hat dem Treibhauseffekt seinen Namen gegeben.", "Auto in der Sonne.")
mc("Was versteht man unter dem natürlichen Treibhauseffekt?", ["Gase in der Atmosphäre halten einen Teil der Wärmestrahlung der Erde zurück und erwärmen so die Erde.",
   "die Erwärmung von Gewächshäusern durch Heizungen", "die Abkühlung der Erde in der Nacht", "das Schmelzen von Eis durch Salz"], 0,
   "Ohne ihn hätte die Erde im Mittel etwa −18 °C statt etwa +15 °C. Er macht Leben, wie wir es kennen, erst möglich.", "Gase halten Wärme zurück.")
calc("Ohne natürlichen Treibhauseffekt läge die mittlere Temperatur der Erde bei etwa −18 °C, mit ihm bei etwa 15 °C. Um wie viel Kelvin erwärmt er die Erde?", "33 K",
     "15 °C − (−18 °C) = 33 K.", "Abstand von −18 bis +15.")
order("Ordne die Schritte des Treibhauseffekts.", ["Kurzwelliges Sonnenlicht durchdringt die Atmosphäre.", "Die Erdoberfläche absorbiert das Licht und erwärmt sich.",
      "Die Erde strahlt langwellige Infrarotstrahlung ab.", "Treibhausgase absorbieren einen Teil davon und strahlen ihn auch zur Erde zurück."],
      "Die Atmosphäre ist für Sonnenlicht durchlässiger als für die Wärmestrahlung der Erde.", "Erst Licht, dann Wärmestrahlung.")
multi("Welche Gase sind Treibhausgase?", ["Kohlenstoffdioxid (CO₂)", "Methan (CH₄)", "Wasserdampf (H₂O)", "Stickstoff (N₂)"], [0, 1, 2],
      "Stickstoff und Sauerstoff, die Hauptbestandteile der Luft, absorbieren kaum Infrarotstrahlung.", "Der Hauptbestandteil der Luft ist keins.")
mc("Was ist der anthropogene (vom Menschen verursachte) Treibhauseffekt?", ["die zusätzliche Erwärmung durch Treibhausgase, die der Mensch freisetzt, z. B. aus Kohle, Öl und Gas",
   "der natürliche Treibhauseffekt", "die Abkühlung durch Vulkane", "die Wärme aus dem Erdinneren"], 0,
   "Seit der Industrialisierung ist der CO₂-Anteil der Luft von etwa 280 ppm auf über 420 ppm gestiegen.", "Anthropos = Mensch.")
mc("Was gibt die Albedo einer Oberfläche an?", ["welcher Anteil der einfallenden Strahlung reflektiert wird", "wie warm die Oberfläche ist",
   "wie groß die Fläche ist", "wie viel Wasser sie speichert"], 0, "Frischer Schnee hat eine sehr hohe Albedo (bis 90 %), dunkler Ozean eine sehr niedrige.", "Albus = weiß.")
order("Ordne die Oberflächen nach ihrer Albedo, die größte zuerst.", ["frischer Schnee", "Wüstensand", "Wald", "offener Ozean"],
      "Helle Flächen reflektieren viel, dunkle absorbieren viel und erwärmen sich stärker.", "Hell reflektiert.")
calc("Von 100 Einheiten Sonnenstrahlung, die auf die Erde treffen, werden etwa 30 reflektiert. Wie viele Einheiten werden absorbiert?", "70",
     "100 − 30 = 70 Einheiten. Die mittlere Albedo der Erde ist also etwa 30 %.", "Was nicht reflektiert wird …", alt=["70 Einheiten"])
mc("Was ist die Eis-Albedo-Rückkopplung?", ["Schmilzt Eis, kommt dunkle Fläche zum Vorschein, die mehr Strahlung absorbiert, wodurch noch mehr Eis schmilzt.",
   "Eis kühlt die Erde immer weiter ab.", "Eis reflektiert Radiowellen.", "Eis entsteht durch Strahlung."], 0,
   "Das ist eine sich selbst verstärkende (positive) Rückkopplung.", "Ein Effekt verstärkt sich selbst.")
tf("Wenn das Meereis in der Arktis schmilzt, steigt der Meeresspiegel dadurch kaum.", True,
   "Richtig. Schwimmendes Eis verdrängt schon so viel Wasser, wie es beim Schmelzen liefert. Schmelzendes Festlandeis (Grönland, Antarktis) lässt den Meeresspiegel dagegen steigen.",
   "Eiswürfel im Glas.")
multi("Wodurch steigt der Meeresspiegel bei Erwärmung?", ["Schmelzen von Gletschern und Eisschilden an Land", "Ausdehnung des wärmer werdenden Meerwassers",
      "Schmelzen von schwimmendem Meereis", "mehr Fische im Meer"], [0, 1],
      "Wasser dehnt sich beim Erwärmen aus. Dazu kommt Schmelzwasser vom Festland.", "Zwei Gründe.")
mc("Was ist ein Kippelement im Klimasystem?", ["ein Teil des Klimasystems, der sich nach Überschreiten einer Schwelle stark und oft unumkehrbar verändern kann",
   "ein Thermometer, das umkippt", "ein Wetterballon", "eine Wolke"], 0,
   "Beispiele: Grönländischer Eisschild, Amazonas-Regenwald, Permafrostböden, Golfstromsystem.", "Schwelle.")
multi("Welche Beispiele werden als mögliche Kippelemente genannt?", ["Grönländischer Eisschild", "Permafrostböden", "Amazonas-Regenwald",
      "der Erdkern"], [0, 1, 2], "Taut Permafrost auf, wird zusätzlich Methan frei, ein weiteres Beispiel für Rückkopplung.", "Eins liegt tief im Inneren der Erde.")
mc("Warum sind die Meere ein „Klimapuffer“?", ["Sie speichern große Mengen Wärme und Kohlenstoffdioxid.", "Sie sind blau.",
   "Sie erzeugen Wind.", "Sie reflektieren das meiste Sonnenlicht."], 0,
   "Wasser hat eine große spezifische Wärmekapazität. Die Meere haben bisher über 90 % der zusätzlichen Wärme aufgenommen.", "Wärmekapazität.")
mc("Warum ist es am Äquator wärmer als an den Polen?", ["Die Sonnenstrahlen treffen steiler auf und verteilen ihre Energie auf eine kleinere Fläche.",
   "Der Äquator ist näher an der Sonne.", "Am Äquator gibt es mehr Vulkane.", "Am Äquator ist mehr CO₂."], 0,
   "An den Polen fällt das Licht flach ein und verteilt sich auf eine große Fläche. Das erklärt die Klimazonen.", "Einfallswinkel.")
tf("Ein Strahlungsgleichgewicht der Erde bedeutet: Sie strahlt im Mittel genauso viel Energie ab, wie sie von der Sonne aufnimmt.", True,
   "Richtig. Wird die Abstrahlung behindert, z. B. durch mehr Treibhausgase, erwärmt sich die Erde, bis ein neues Gleichgewicht erreicht ist.", "Bilanz.")
short("Wie heißt die Strahlung jenseits des roten Endes des sichtbaren Spektrums?", ["Infrarot", "Infrarotstrahlung", "IR", "Wärmestrahlung"],
      "Infra = unterhalb: Ihre Frequenz liegt unter der des roten Lichts.", "Infra …")
short("Wie heißt die Strahlung jenseits des violetten Endes des sichtbaren Spektrums?", ["Ultraviolett", "Ultraviolettstrahlung", "UV", "UV-Strahlung"],
      "Ultra = jenseits.", "Ultra …")
short("Welches Treibhausgas entsteht bei der Verbrennung von Kohle, Öl und Gas vor allem?", ["Kohlenstoffdioxid", "CO2", "CO₂", "Kohlendioxid"],
      "Kohlenstoff verbindet sich mit Sauerstoff zu CO₂.", "Formel CO₂.")
mc("Welche Folge des Klimawandels ist in Deutschland bereits messbar?", ["häufigere Hitzetage und längere Trockenperioden", "keine Sommer mehr",
   "ständiger Schnee im Juli", "das Verschwinden der Jahreszeiten"], 0, "Die mittlere Jahrestemperatur in Deutschland ist seit Beginn der Messungen 1881 um mehr als 1,5 K gestiegen.", "Wärmer und trockener.")
mc("Ein Analogieexperiment: Zwei gleiche Gläser, eines mit Luft, eines mit mehr CO₂, werden gleich beleuchtet. Was erwartet man?",
   ["Die Luft im CO₂-Glas erwärmt sich etwas stärker.", "Beide bleiben genau gleich.", "Das CO₂-Glas kühlt ab.", "Das CO₂ leuchtet."], 0,
   "CO₂ absorbiert Infrarotstrahlung. Ein Modellversuch zeigt die Wirkung nur vereinfacht.", "Treibhausgas.")
tf("Ein Analogieexperiment im Klassenzimmer bildet das Klima der Erde vollständig und genau nach.", False,
   "Falsch. Es zeigt nur ein einzelnes Prinzip vereinfacht. Für das echte Klima braucht man Messungen und Klimamodelle.", "Modell und Wirklichkeit.")
match("Ordne die Begriffe zu.", [["Wetter", "Zustand der Atmosphäre an einem Ort zu einem Zeitpunkt"],
      ["Klima", "Durchschnitt des Wetters über mindestens 30 Jahre"]],
      "Ein kalter Winter widerlegt den Klimawandel nicht, denn Klima ist ein langjähriger Mittelwert.", "Zeitraum.")
mc("Wie heißt das Gerät, das die Temperaturverteilung auf Oberflächen sichtbar macht, z. B. Wärmeverluste an Häusern?", ["Wärmebildkamera",
   "Röntgengerät", "Lupe", "Mikroskop"], 0, "Sie misst die Infrarotstrahlung, die jeder warme Körper aussendet.", "Infrarot.")
tf("Jeder Körper sendet elektromagnetische Strahlung aus, und zwar umso mehr, je wärmer er ist.", True,
   "Richtig. Menschen strahlen vor allem im Infrarotbereich. Sehr heiße Körper glühen sichtbar.", "Auch Menschen strahlen.")
mc("Welche Strahlung lässt die Atmosphäre gut bis zum Erdboden durch?", ["sichtbares Licht und Radiowellen", "Gammastrahlung", "Röntgenstrahlung",
   "kurzwelliges UV"], 0, "Darum gibt es optische Teleskope und Radioteleskope am Boden. Röntgenteleskope müssen ins All.", "Fenster der Atmosphäre.")
free("Erkläre den Unterschied zwischen natürlichem und anthropogenem Treibhauseffekt und nenne eine Folge des anthropogenen Treibhauseffekts.",
     "Der natürliche Treibhauseffekt entsteht durch Wasserdampf, CO₂ und andere Gase, die schon immer in der Atmosphäre sind. "
     "Er hält die Erde bei etwa 15 °C statt −18 °C. Der anthropogene Treibhauseffekt entsteht zusätzlich durch Gase, die der Mensch freisetzt, vor allem CO₂ aus Kohle, Öl und Gas. "
     "Folgen sind z. B. steigende Temperaturen, mehr Hitzewellen und ein steigender Meeresspiegel.",
     ["natürlicher Effekt: lebenswichtige Erwärmung durch vorhandene Gase", "anthropogener Effekt: zusätzliche Gase durch den Menschen",
      "mindestens eine Folge"])
mc("Was haben Licht, Radiowellen und Röntgenstrahlung gemeinsam?", ["Sie sind alle elektromagnetische Wellen.",
   "Sie sind alle sichtbar.", "Sie brauchen alle Luft zur Ausbreitung.", "Sie haben alle dieselbe Wellenlänge."], 0,
   "Sie unterscheiden sich nur in Wellenlänge und Frequenz und breiten sich alle mit Lichtgeschwindigkeit aus.", "Spektrum.")
tf("Licht zeigt Welleneigenschaften wie Beugung und Interferenz, zum Beispiel die Farben an einer CD oder an Seifenblasen.", True,
   "Richtig. Die bunten Farben entstehen durch Überlagerung von Lichtwellen. Das spricht für den Wellencharakter des Lichts.", "Welleneigenschaften.")
calc("Ein Mikrowellenherd arbeitet mit 2,5 GHz (2 500 000 000 Hz). Wie groß ist die Wellenlänge in cm? (c = 300 000 000 m/s)", "12 cm",
     "λ = 300 000 000 m/s : 2 500 000 000 Hz = 0,12 m = 12 cm.", "λ = c : f, dann in cm umrechnen.")
mc("Warum schützt man sich mit Sonnencreme und Sonnenbrille?", ["Sie halten einen großen Teil der UV-Strahlung ab.",
   "Sie halten das sichtbare Licht vollständig ab.", "Sie kühlen die Haut mit Infrarot.", "Sie verhindern Radiowellen."], 0,
   "UV-Strahlung schädigt Haut und Augen. Gute Sonnenbrillen tragen die Angabe UV400.", "UV.")


def main(out):
    pack = {"subject": "physik", "version": 4, "title": "Physik und Astronomie Klasse 7 bis 10 (Gymnasium Thüringen)",
            "source": "Lehrplan Physik und Astronomie Gymnasium Thüringen, Erprobungsfassung 2026/27", "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
