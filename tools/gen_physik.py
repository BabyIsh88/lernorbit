"""Erzeugt mathewelt/backend/mathewelt/packs/physik.json (Physik und Astronomie, Gymnasium Thüringen, Klasse 7/8).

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


def calc(q, answer, explain, hint=""):
    """Rechenaufgabe: answer wie „12 m/s“. Die Zahl allein gilt auch."""
    add("short", q, explain, hint, answers=[answer], strict=True)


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
calc("Nele misst dreimal die Zeit für eine Pendelschwingung: 2,1 s, 1,9 s und 2,0 s. Wie groß ist der Mittelwert in s?",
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
calc("Nele fährt mit dem Fahrrad 15 km/h. Wie viele Minuten braucht sie für 5 km zur Schule?", "20 min",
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
calc("Nele trägt einen Rucksack mit der Gewichtskraft 50 N eine 6 m hohe Treppe hinauf. Wie groß ist die Hubarbeit am Rucksack in J?",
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


def main(out):
    pack = {"subject": "physik", "version": 3, "title": "Physik und Astronomie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Physik und Astronomie Gymnasium Thüringen, Erprobungsfassung 2026/27", "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
