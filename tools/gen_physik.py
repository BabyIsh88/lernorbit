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
    {"id": "magnetismus", "name": "Magnetismus und Elektromotor", "grade": "7/8"},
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


def main(out):
    pack = {"subject": "physik", "version": 1, "title": "Physik und Astronomie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Physik und Astronomie Gymnasium Thüringen, Erprobungsfassung 2026/27", "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
