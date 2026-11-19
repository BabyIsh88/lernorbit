"""Erzeugt mathewelt/backend/mathewelt/packs/chemie.json (Chemie, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_chemie.py mathewelt/backend/mathewelt/packs/chemie.json

Grundlage ist der Lehrplan Chemie Gymnasium Thüringen (Erprobungsfassung 2026/27), Klassenstufen 7/8.
Die ersten vier Themen wiederholen das Vorwissen aus Mensch-Natur-Technik (MNT), das der Lehrplan voraussetzt.
Bilder kommen aus tools/gen_chemie_bilder.py (chem_*.svg), das Teilchenbild aus der Physik (phy_teilchen.svg).
Formeln dürfen mit normalen Ziffern getippt werden (H2O statt H₂O).
"""
import json
import sys


T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", img=None, **kw):
    cur["n"] += 1
    t = {"id": f"chem-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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



def formula(q, f, explain, hint="", extra=()):
    """Kurzantwort mit chemischer Formel: H₂O und H2O zählen beide."""
    plain = f.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉⁺⁻²³", "0123456789+-23"))
    short(q, list(dict.fromkeys([f, plain, *extra])), explain, hint)


REGIONS = {
    "chem_geraete": {"messzylinder": "Messzylinder", "trichter": "Trichter", "erlenmeyer": "Erlenmeyerkolben",
                     "reagenzglas": "Reagenzglas", "brenner": "Gasbrenner", "becherglas": "Becherglas",
                     "rundkolben": "Rundkolben", "schale": "Abdampfschale"},
    "chem_brenner": {"spitze": "1: über der Spitze des inneren Kegels (heißeste Stelle)", "kern": "2: innerer Flammenkegel",
                     "rohr": "3: Brennerrohr", "luft": "4: Luftregulierung", "gas": "5: Gaszufuhr"},
    "chem_trennen": {"filtrieren": "A: Filtrieren", "eindampfen": "B: Eindampfen", "destillieren": "C: Destillieren",
                     "dekantieren": "D: Dekantieren"},
    "chem_schalen": {"natrium": "A: Natrium (2, 8, 1)", "sauerstoff": "B: Sauerstoff (2, 6)", "neon": "C: Neon (2, 8)",
                     "chlor": "D: Chlor (2, 8, 7)"},
    "chem_pse": {"h": "Wasserstoff (H)", "he": "Helium (He)", "li": "Lithium (Li)", "be": "Beryllium (Be)", "b": "Bor (B)",
                 "c": "Kohlenstoff (C)", "n": "Stickstoff (N)", "o": "Sauerstoff (O)", "f": "Fluor (F)", "ne": "Neon (Ne)",
                 "na": "Natrium (Na)", "mg": "Magnesium (Mg)", "al": "Aluminium (Al)", "si": "Silicium (Si)",
                 "p": "Phosphor (P)", "s": "Schwefel (S)", "cl": "Chlor (Cl)", "ar": "Argon (Ar)", "k": "Kalium (K)",
                 "ca": "Calcium (Ca)"},
    "chem_ph": {"stark_sauer": "pH 0 bis 3: stark sauer", "schwach_sauer": "pH 4 bis 6: schwach sauer", "neutral": "pH 7: neutral",
                "schwach_basisch": "pH 8 bis 10: schwach basisch", "stark_basisch": "pH 11 bis 14: stark basisch"},
    "chem_energie": {"exotherm": "Bild A: exotherme Reaktion", "endotherm": "Bild B: endotherme Reaktion"},
    "phy_teilchen": {"gasfoermig": "A: gasförmig", "fest": "B: fest", "fluessig": "C: flüssig"},
}

MNT = "Wiederholung aus Mensch-Natur-Technik (Klasse 5/6). Der Chemie-Lehrplan setzt das voraus."
TOPICS = [
    {"id": "stoffe", "name": "Stoffe und ihre Eigenschaften", "grade": "5/6", "note": MNT},
    {"id": "teilchenmodell", "name": "Teilchenmodell und Aggregatzustände", "grade": "5/6", "note": MNT},
    {"id": "trennverfahren", "name": "Stoffgemische trennen", "grade": "5/6", "note": MNT},
    {"id": "labor", "name": "Laborgeräte, Brenner und Sicherheit", "grade": "7/8"},
    {"id": "reaktion", "name": "Chemische Reaktion und Energie", "grade": "7/8"},
    {"id": "atombau", "name": "Atombau und Schalenmodell", "grade": "7/8"},
    {"id": "pse", "name": "Periodensystem der Elemente", "grade": "7/8"},
    {"id": "stoffmenge", "name": "Stoffmenge und molare Masse", "grade": "7/8"},
    {"id": "sauerstoff", "name": "Luft, Sauerstoff und Verbrennung", "grade": "7/8"},
    {"id": "wasserstoff", "name": "Wasserstoff", "grade": "7/8"},
    {"id": "wasser", "name": "Wasser und Stoffgemische", "grade": "7/8"},
    {"id": "metalle", "name": "Metalle, Metalloxide und Ionenbindung", "grade": "7/8"},
    {"id": "metallgewinnung", "name": "Redoxreaktion, Hochofen und Korrosion", "grade": "7/8"},
    {"id": "saeuren", "name": "Säuren und saure Lösungen", "grade": "7/8"},
    {"id": "basen", "name": "Basen und basische Lösungen", "grade": "7/8"},
    {"id": "neutralisation", "name": "Neutralisation", "grade": "7/8"},
    {"id": "salze", "name": "Salze", "grade": "7/8"},
    {"id": "systematik", "name": "Teilchen, Bindungen und Stoffgruppen", "grade": "7/8"},
]

# ------------------------------------------------------------------ Stoffe (MNT)
topic("stoffe")
mc("Was ist ein Reinstoff?", ["ein Stoff, der nur aus einer Stoffart besteht", "ein besonders sauberer Stoff",
                              "ein Gemisch aus zwei Stoffen", "ein Stoff ohne Farbe"], 0,
   "Ein Reinstoff hat überall dieselben Eigenschaften, zum Beispiel destilliertes Wasser, Eisen oder Zucker.")
multi("Welche davon sind Stoffgemische?", ["Luft", "Meerwasser", "Granit", "destilliertes Wasser"], [0, 1, 2],
      "Luft ist ein Gasgemisch, Meerwasser enthält gelöste Salze, Granit besteht aus Quarz, Feldspat und Glimmer. "
      "Destilliertes Wasser ist ein Reinstoff.")
multi("Welche Eigenschaften helfen, einen Stoff zu erkennen?", ["Schmelztemperatur", "Dichte", "elektrische Leitfähigkeit",
                                                                 "Form des Gegenstands"], [0, 1, 2],
      "Stoffeigenschaften hängen vom Stoff ab, nicht von der Form. Ein Löffel und eine Gabel aus Silber haben dieselben Stoffeigenschaften.")
mc("Wie kannst du Eisenspäne und Aluminiumspäne am einfachsten unterscheiden?", ["mit einem Magneten", "am Geruch",
                                                                                  "mit Wasser", "an der Farbe des Lichts"], 0,
   "Eisen wird von einem Magneten angezogen, Aluminium nicht.")
mc("Bei welcher Temperatur siedet reines Wasser bei normalem Luftdruck?", ["100 °C", "0 °C", "78 °C", "120 °C"], 0,
   "Schmelztemperatur 0 °C und Siedetemperatur 100 °C sind typische Kennzeichen für Wasser. Alkohol (Ethanol) siedet schon bei 78 °C.")
tf("Ein großer und ein kleiner Eisennagel haben dieselbe Dichte.", True,
   "Richtig. Die Dichte ist eine Stoffeigenschaft und hängt nicht von der Größe ab.")
match("Ordne jedem Stoff eine typische Eigenschaft zu.",
      [["Kupfer", "leitet Strom sehr gut"], ["Zucker", "löst sich gut in Wasser und schmeckt süß"],
       ["Schwefel", "gelb und brennbar"], ["Glas", "durchsichtig und zerbrechlich"]],
      "Mehrere Eigenschaften zusammen ergeben einen Steckbrief, an dem man einen Stoff erkennt.")
mc("Was ist ein heterogenes Gemisch?", ["ein Gemisch, in dem man die Bestandteile mit bloßem Auge oder Lupe unterscheiden kann",
                                         "ein Reinstoff", "ein Gemisch, das überall gleich aussieht", "ein Gas"], 0,
   "Beispiele sind Müsli, Granit oder Schlammwasser. Salzwasser sieht dagegen überall gleich aus (homogen).")
tf("Salzwasser ist ein homogenes Gemisch.", True,
   "Richtig. Das Salz ist gelöst, man sieht es nicht mehr. Trotzdem ist es ein Gemisch aus Wasser und Salz.")
mc("Wie kannst du gefahrlos Zucker und Kochsalz unterscheiden, ohne zu kosten?", ["Erhitzen: Zucker schmilzt und wird braun, Salz nicht",
                                                                                   "am Geruch im kalten Zustand", "mit einem Magneten",
                                                                                   "Gar nicht, sie sind gleich."], 0,
   "Im Labor wird nie gekostet. Zucker karamellisiert und verkohlt beim Erhitzen, Kochsalz schmilzt erst bei über 800 °C.")
multi("Welche Stoffe leiten den elektrischen Strom?", ["Eisen", "Kupfer", "Graphit (Bleistiftmine)", "Holz"], [0, 1, 2],
      "Metalle und Graphit leiten Strom. Holz, Glas und Kunststoff sind Isolatoren.")

# ------------------------------------------------------------------ Teilchenmodell (MNT)
topic("teilchenmodell")
image("Tippe auf das Teilchenbild eines festen Stoffes.", "phy_teilchen", "fest",
      "Im festen Zustand liegen die Teilchen dicht und regelmäßig an festen Plätzen und schwingen nur hin und her.")
image("Tippe auf das Teilchenbild eines Gases.", "phy_teilchen", "gasfoermig",
      "Im Gas sind die Teilchen weit voneinander entfernt und bewegen sich schnell in alle Richtungen.")
image("Tippe auf das Teilchenbild einer Flüssigkeit.", "phy_teilchen", "fluessig",
      "In Flüssigkeiten liegen die Teilchen dicht, können sich aber aneinander vorbei bewegen.")
match("Ordne jeder Zustandsänderung ihren Namen zu.",
      [["fest → flüssig", "Schmelzen"], ["flüssig → gasförmig", "Verdampfen (Sieden)"], ["gasförmig → flüssig", "Kondensieren"],
       ["flüssig → fest", "Erstarren"], ["fest → gasförmig", "Sublimieren"]],
      "Beim Sublimieren wird ein Feststoff direkt zum Gas, zum Beispiel Iod oder Trockeneis.")
mc("Was passiert mit den Teilchen, wenn ein Stoff erwärmt wird?", ["Sie bewegen sich schneller.", "Sie werden größer.",
                                                                   "Sie werden mehr.", "Sie bleiben genau gleich."], 0,
   "Die Teilchen selbst wachsen nicht. Sie bewegen sich schneller und brauchen mehr Platz, darum dehnen sich Stoffe aus.")
mc("Ein Tropfen Tinte verteilt sich ohne Umrühren langsam im Wasser. Wie heißt dieser Vorgang?", ["Diffusion", "Filtration",
                                                                                                  "Destillation", "Kondensation"], 0,
   "Die Teilchen bewegen sich ständig und durchmischen sich dadurch von selbst. In warmem Wasser geht es schneller.")
tf("Im Winter bildet sich Reif an Gräsern direkt aus dem Wasserdampf der Luft. Das ist Resublimation.", True,
   "Richtig. Gasförmiges Wasser wird ohne flüssigen Zwischenschritt direkt zu Eis.")
mc("Warum riecht man ein Parfüm nach kurzer Zeit im ganzen Raum?", ["Die Duftteilchen bewegen sich und verteilen sich in der Luft.",
                                                                     "Das Parfüm wird vom Licht verteilt.", "Die Nase saugt den Duft an.",
                                                                     "Duft breitet sich nur bei Wind aus."], 0,
   "Das ist Diffusion in Gasen. Sie geht schneller als in Flüssigkeiten.")
mc("Was beschreibt das Kugelteilchenmodell?", ["Alle Stoffe bestehen aus kleinsten Teilchen, die man sich als Kugeln vorstellt.",
                                               "Alle Stoffe sind rund.", "Atome sind echte kleine Glaskugeln.",
                                               "Nur Gase bestehen aus Teilchen."], 0,
   "Ein Modell ist eine vereinfachte Vorstellung. Es erklärt vieles, aber nicht alles.")
cloze("Beim Schmelzen bleibt die Temperatur gleich. Die zugeführte ___ wird gebraucht, um die festen Plätze der ___ aufzulösen.",
      [["Energie", "Wärme"], ["Teilchen"]], "Erst wenn alles geschmolzen ist, steigt die Temperatur weiter.")

# ------------------------------------------------------------------ Trennverfahren (MNT)
topic("trennverfahren")
image("Tippe auf das Bild, das Filtrieren zeigt.", "chem_trennen", "filtrieren",
      "Beim Filtrieren hält das Filterpapier die festen Teilchen zurück, die Flüssigkeit (das Filtrat) läuft durch.")
image("Tippe auf das Bild, das Eindampfen zeigt.", "chem_trennen", "eindampfen",
      "Beim Eindampfen verdampft das Wasser, der gelöste Feststoff (zum Beispiel Salz) bleibt in der Schale zurück.")
image("Tippe auf das Bild, das Destillieren zeigt.", "chem_trennen", "destillieren",
      "Beim Destillieren verdampft der Stoff mit der niedrigeren Siedetemperatur, wird im Kühler wieder flüssig und aufgefangen.")
image("Tippe auf das Bild, das Dekantieren zeigt.", "chem_trennen", "dekantieren",
      "Beim Dekantieren lässt man den Feststoff absetzen und gießt die Flüssigkeit vorsichtig ab.")
match("Ordne jedem Gemisch das passende Trennverfahren zu.",
      [["Sand und Wasser", "Filtrieren"], ["Salzwasser, das Salz soll übrig bleiben", "Eindampfen"],
       ["Eisenspäne und Schwefelpulver", "Magnettrennung"], ["Wasser und Alkohol", "Destillieren"]],
      "Jedes Trennverfahren nutzt einen Unterschied in den Stoffeigenschaften.")
match("Welche Stoffeigenschaft nutzt das Verfahren?",
      [["Sieben", "Teilchengröße (Korngröße)"], ["Destillieren", "Siedetemperatur"], ["Magnettrennung", "Magnetisierbarkeit"],
       ["Dekantieren", "Dichte"]],
      "Der Feststoff beim Dekantieren ist dichter als die Flüssigkeit und setzt sich deshalb unten ab.")
mc("Wie gewinnt man in südlichen Ländern Salz aus Meerwasser?", ["Das Wasser verdunstet in flachen Becken in der Sonne.",
                                                                 "Man filtriert das Salz heraus.", "Man siebt das Meerwasser.",
                                                                 "Man friert das Meer ein."], 0,
   "In Salzgärten verdunstet das Wasser, das Salz bleibt zurück. Filtrieren geht nicht, weil das Salz gelöst ist.")
tf("Gelöstes Salz kann man aus Salzwasser abfiltrieren.", False,
   "Falsch. Gelöste Teilchen sind so klein, dass sie durch das Filterpapier gehen. Man muss eindampfen.")
mc("Mit welchem Verfahren kann man die Farbstoffe einer Filzstiftfarbe trennen?", ["Chromatografie", "Sieben", "Magnettrennung",
                                                                                   "Dekantieren"], 0,
   "Die Farbstoffe wandern unterschiedlich schnell mit dem Wasser im Papier nach oben und trennen sich.")
mc("Beim Teekochen lösen sich Aroma- und Farbstoffe aus den Blättern im heißen Wasser. Wie heißt dieses Trennverfahren?",
   ["Extrahieren", "Destillieren", "Filtrieren", "Eindampfen"], 0,
   "Beim Extrahieren löst man bestimmte Stoffe mit einem Lösungsmittel heraus. Das Teesieb filtriert danach die Blätter ab.")
mc("Wie trennt man Öl und Wasser am besten?", ["mit einem Scheidetrichter", "mit einem Magneten", "mit einem Sieb",
                                              "durch Eindampfen"], 0,
   "Öl schwimmt oben, weil es eine geringere Dichte hat. Unten lässt man das Wasser ab.")
order("Eine Mischung aus Sand und Salz soll getrennt werden. Bringe die Schritte in die richtige Reihenfolge.",
      ["Wasser zugeben und umrühren, bis sich das Salz löst", "filtrieren: der Sand bleibt im Filter",
       "das Filtrat (Salzwasser) eindampfen", "das Salz bleibt in der Schale zurück"],
      "Erst nutzt man die Löslichkeit, dann die Teilchengröße und zuletzt die Siedetemperatur.")

# ------------------------------------------------------------------ Labor und Sicherheit
topic("labor")
image("Tippe auf den Erlenmeyerkolben.", "chem_geraete", "erlenmeyer", "Der Erlenmeyerkolben hat einen flachen Boden und wird nach oben schmal.")
image("Tippe auf das Becherglas.", "chem_geraete", "becherglas", "Das Becherglas ist ein gerades Glas mit Ausguss.")
image("Tippe auf den Messzylinder.", "chem_geraete", "messzylinder",
      "Mit dem Messzylinder misst man das Volumen von Flüssigkeiten genau ab. Er hat eine Skala und einen Standfuß.")
image("Tippe auf das Reagenzglas.", "chem_geraete", "reagenzglas", "Im Reagenzglas macht man Versuche mit kleinen Mengen.")
image("Tippe auf die Abdampfschale.", "chem_geraete", "schale", "In der Abdampfschale aus Porzellan dampft man Lösungen ein.")
image("Tippe auf den Rundkolben.", "chem_geraete", "rundkolben", "Der Rundkolben wird zum Beispiel beim Destillieren erhitzt.")
image("Tippe auf die heißeste Stelle der rauschenden Flamme.", "chem_brenner", "spitze",
      "Am heißesten ist es knapp über der Spitze des inneren blauen Kegels, über 1000 °C.")
image("Tippe auf die Luftregulierung des Gasbrenners.", "chem_brenner", "luft",
      "Durch die Öffnung strömt Luft ins Brennerrohr. Ist sie offen, entsteht die heiße, rauschende Flamme.")
image("Tippe auf die Stelle, an der das Gas in den Brenner strömt.", "chem_brenner", "gas",
      "Der Gasschlauch wird seitlich unten angeschlossen.")
mc("Wie sieht die Flamme aus, wenn die Luftzufuhr des Brenners geschlossen ist?", ["gelb leuchtend und rußend",
                                                                                   "blau und rauschend", "unsichtbar", "grün"], 0,
   "Ohne Luft verbrennt das Gas unvollständig. Die leuchtende Flamme ist kühler und rußt. Mit offener Luftzufuhr wird sie blau und rauschend.")
order("Bringe die Schritte zum Anzünden des Gasbrenners in die richtige Reihenfolge.",
      ["Schutzbrille aufsetzen, lange Haare zusammenbinden", "Luftzufuhr schließen", "Streichholz anzünden",
       "Gashahn öffnen und das Gas entzünden", "Luftzufuhr langsam öffnen, bis die Flamme rauscht"],
      "Mit geschlossener Luftzufuhr lässt sich das Gas sicher entzünden. Danach regelt man die Flamme ein.")
multi("Was gilt beim Erhitzen im Reagenzglas?", ["Öffnung nie auf Menschen richten", "Glas schräg halten und leicht schütteln",
                                                 "höchstens zu einem Drittel füllen", "Glas mit der Hand halten"], [0, 1, 2],
      "Man hält das Reagenzglas immer mit einer Reagenzglasklammer. Flüssigkeit kann plötzlich herausspritzen (Siedeverzug).")
match("Was bedeutet das Gefahrenpiktogramm (rote Raute)?",
      [["Flamme", "entzündbar"], ["Totenkopf", "giftig"], ["Flüssigkeit tropft auf Hand und Oberfläche", "ätzend"],
       ["toter Baum und Fisch", "umweltgefährlich"], ["Ausrufezeichen", "reizend oder gesundheitsschädlich"]],
      "Diese Zeichen stehen auf Flaschen im Labor und auch auf Reinigern im Haushalt.")
mc("Was bedeutet eine Flamme über einem Kreis als Gefahrenpiktogramm?", ["brandfördernd (oxidierend)", "explosiv",
                                                                         "nur heiß", "frostig"], 0,
   "Brandfördernde Stoffe geben Sauerstoff ab und lassen andere Stoffe heftiger brennen.")
tf("Im Chemieraum darf man Stoffe kosten, wenn sie ungefährlich aussehen.", False,
   "Falsch. Im Labor wird nie gegessen, getrunken oder gekostet. Gerüche prüft man nur durch vorsichtiges Zufächeln.")
mc("Was gehört in ein Versuchsprotokoll?", ["Aufgabe, Vermutung, Geräte und Chemikalien, Durchführung, Beobachtung, Auswertung",
                                            "nur das Ergebnis", "nur eine Zeichnung", "der Name des Lehrers"], 0,
   "Ein vollständiges Protokoll macht den Versuch für andere nachvollziehbar.")

# ------------------------------------------------------------------ Chemische Reaktion und Energie
topic("reaktion")
mc("Woran erkennt man eine chemische Reaktion?", ["Es entstehen neue Stoffe mit neuen Eigenschaften, und Energie wird umgewandelt.",
                                                  "Ein Stoff ändert nur seine Form.", "Ein Stoff wird nur zerkleinert.",
                                                  "Ein Stoff schmilzt."], 0,
   "Stoffumwandlung und Energieumwandlung sind die Merkmale jeder chemischen Reaktion.")
match("Chemische Reaktion oder physikalischer Vorgang?",
      [["Holz verbrennt.", "chemische Reaktion"], ["Eis schmilzt.", "physikalischer Vorgang"]],
      "Beim Schmelzen bleibt Wasser Wasser. Beim Verbrennen entstehen neue Stoffe wie Kohlenstoffdioxid und Asche.")
multi("Welche dieser Vorgänge sind chemische Reaktionen?", ["Ein Eisennagel rostet.", "Ein Kuchen wird gebacken.",
                                                           "Eine Kerze brennt.", "Wasser verdampft."], [0, 1, 2],
      "Beim Verdampfen ändert sich nur der Aggregatzustand. Es entsteht kein neuer Stoff.")
image("Tippe auf das Energiediagramm einer exothermen Reaktion.", "chem_energie", "exotherm",
      "Bei einer exothermen Reaktion haben die Produkte weniger Energie als die Ausgangsstoffe. Die Energie wird abgegeben, zum Beispiel als Wärme.")
image("Tippe auf das Energiediagramm einer endothermen Reaktion.", "chem_energie", "endotherm",
      "Bei einer endothermen Reaktion muss ständig Energie zugeführt werden. Die Produkte liegen energetisch höher.")
mc("Was zeigt der „Berg“ im Energiediagramm zwischen Ausgangsstoffen und Produkten?", ["die Aktivierungsenergie",
                                                                                     "die Masse der Stoffe", "die Temperatur des Raumes",
                                                                                     "die Anzahl der Teilchen"], 0,
   "Auch exotherme Reaktionen brauchen einen Anstoß, zum Beispiel ein Streichholz. Diese Startenergie heißt Aktivierungsenergie.",
   img="chem_energie")
mc("Was macht ein Katalysator?", ["Er senkt die Aktivierungsenergie und wird dabei nicht verbraucht.",
                                  "Er liefert die ganze Energie der Reaktion.", "Er wird bei der Reaktion aufgebraucht.",
                                  "Er verhindert jede Reaktion."], 0,
   "Katalysatoren beschleunigen Reaktionen. Beispiele sind der Abgaskatalysator im Auto und Enzyme im Körper.")
tf("Eine Verbrennung ist eine exotherme Reaktion.", True, "Richtig. Dabei wird Energie als Wärme und Licht abgegeben.")
mc("Wie liest man den Pfeil in einer Wortgleichung, zum Beispiel Kohlenstoff + Sauerstoff → Kohlenstoffdioxid?",
   ["„reagiert zu“ (es entsteht)", "„ist gleich“", "„minus“", "„ist größer als“"], 0,
   "Links stehen die Ausgangsstoffe, rechts die Reaktionsprodukte. Der Pfeil zeigt die Richtung der Reaktion.")
cloze("Magnesium + Sauerstoff → Magnesiumoxid. Magnesium und Sauerstoff sind die ___, Magnesiumoxid ist das ___.",
      [["Ausgangsstoffe", "Edukte"], ["Reaktionsprodukt", "Produkt"]],
      "Ausgangsstoffe stehen links vom Reaktionspfeil, Reaktionsprodukte rechts.")
match("Ordne die Energieumwandlung zu.",
      [["Kerze brennt", "chemische Energie → Wärme und Licht"], ["Batterie betreibt eine Lampe", "chemische Energie → elektrische Energie"],
       ["Wasser wird mit Strom zerlegt", "elektrische Energie → chemische Energie"]],
      "Bei chemischen Reaktionen wird Energie nicht erzeugt, sondern umgewandelt.")
mc("Fotosynthese in Pflanzen braucht dauernd Licht. Welche Art Reaktion ist das?", ["endotherm", "exotherm",
                                                                                   "gar keine Reaktion", "eine Explosion"], 0,
   "Die Pflanze nimmt Lichtenergie auf und speichert sie als chemische Energie im Zucker.")

# ------------------------------------------------------------------ Atombau
topic("atombau")
match("Ordne jedem Baustein des Atoms zu, wo er sitzt und welche Ladung er hat.",
      [["Proton", "im Kern, positiv geladen"], ["Neutron", "im Kern, ungeladen"], ["Elektron", "in der Hülle, negativ geladen"]],
      "Atome sind nach außen neutral, weil sie gleich viele Protonen und Elektronen haben.")
mc("Was gibt die Ordnungszahl eines Elements an?", ["die Anzahl der Protonen im Kern", "die Anzahl der Neutronen",
                                                    "die Masse des Atoms in Gramm", "die Anzahl der Schalen"], 0,
   "Die Protonenzahl legt fest, welches Element es ist. Im neutralen Atom ist die Elektronenzahl genauso groß.")
calc("Ein Atom hat 12 Protonen und 12 Neutronen. Wie groß ist seine Massenzahl?", "24",
     "Massenzahl = Protonen + Neutronen = 12 + 12 = 24. Das ist ein Magnesium-Atom.", "Zähle Protonen und Neutronen zusammen.")
calc("Ein Natrium-Atom hat die Ordnungszahl 11. Wie viele Elektronen hat das neutrale Atom?", "11",
     "Im neutralen Atom gibt es genauso viele Elektronen wie Protonen.")
image("Tippe auf das Atom, das nur ein Valenzelektron hat.", "chem_schalen", "natrium",
      "Natrium (2, 8, 1) hat auf der äußeren Schale nur ein Elektron. Es gibt dieses Elektron leicht ab.")
image("Tippe auf das Atom mit voll besetzter Außenschale (Edelgaskonfiguration).", "chem_schalen", "neon",
      "Neon hat 8 Elektronen auf der äußersten Schale. Darum reagiert es fast nie.")
image("Tippe auf das Atom, dem nur ein Elektron zum Achterzustand (Oktett) fehlt.", "chem_schalen", "chlor",
      "Chlor (2, 8, 7) hat 7 Valenzelektronen und nimmt gern ein Elektron auf.")
image("Tippe auf das Atom mit zwei Schalen und sechs Valenzelektronen.", "chem_schalen", "sauerstoff",
      "Sauerstoff (2, 6) braucht noch zwei Elektronen für das Oktett.")
mc("Wie viele Elektronen passen höchstens auf die erste Schale (K-Schale)?", ["2", "8", "18", "1"], 0,
   "Die erste Schale fasst 2 Elektronen. Bei den ersten 20 Elementen fassen die nächsten Schalen je 8.")
mc("Was sind Valenzelektronen?", ["die Elektronen auf der äußersten Schale", "die Elektronen im Kern",
                                  "alle Elektronen eines Atoms", "die Neutronen"], 0,
   "Valenzelektronen bestimmen, wie ein Atom reagiert. In der Lewis-Schreibweise zeichnet man sie als Punkte oder Striche.")
order("Bringe die Atommodelle in die Reihenfolge, in der du sie kennenlernst, das einfachste zuerst.",
      ["Kugelteilchenmodell", "Kern-Hülle-Modell", "Schalenmodell"],
      "Jedes Modell erklärt etwas mehr. Alle sind Vereinfachungen der Wirklichkeit.")
tf("Fast die gesamte Masse eines Atoms steckt im Atomkern.", True,
   "Richtig. Protonen und Neutronen sind fast 2000-mal schwerer als Elektronen. Der Kern ist aber winzig im Vergleich zur Hülle.")
mc("Wie schreibt man das Sauerstoff-Atom als Lewis-Formel?", ["Symbol O mit sechs Punkten (zwei Paare und zwei einzelne)",
                                                             "O mit acht Punkten", "O mit zwei Punkten", "O ohne Punkte"], 0,
   "Sauerstoff hat 6 Valenzelektronen. In der Lewis-Formel zeichnet man nur die äußeren Elektronen.")

# ------------------------------------------------------------------ Periodensystem
topic("pse")
image("Tippe auf Natrium.", "chem_pse", "na", "Natrium hat das Symbol Na (vom lateinischen Natrium). 1. Hauptgruppe, 3. Periode.")
image("Tippe auf Kohlenstoff.", "chem_pse", "c", "Kohlenstoff hat das Symbol C (lateinisch carboneum).")
image("Tippe auf Sauerstoff.", "chem_pse", "o", "Sauerstoff hat das Symbol O (lateinisch oxygenium).")
image("Tippe auf Stickstoff.", "chem_pse", "n", "Stickstoff hat das Symbol N (lateinisch nitrogenium).")
image("Tippe auf Kalium.", "chem_pse", "k", "Kalium hat das Symbol K. 1. Hauptgruppe, 4. Periode.")
image("Tippe auf Schwefel.", "chem_pse", "s", "Schwefel hat das Symbol S (lateinisch sulfur).")
image("Tippe auf das Element in der 3. Periode und II. Hauptgruppe.", "chem_pse", "mg",
      "Das ist Magnesium (Mg). Es hat 3 Schalen und 2 Valenzelektronen.")
image("Tippe auf das Element in der 3. Periode und VII. Hauptgruppe.", "chem_pse", "cl",
      "Das ist Chlor (Cl), ein Halogen.")
image("Tippe auf das Edelgas der 2. Periode.", "chem_pse", "ne", "Neon (Ne) steht in der VIII. Hauptgruppe bei den Edelgasen.")
formula("Wie lautet das Elementsymbol von Calcium?", "Ca", "Calcium hat das Symbol Ca, Kohlenstoff C und Chlor Cl.")
formula("Wie lautet das Elementsymbol von Eisen?", "Fe", "Fe kommt vom lateinischen ferrum.")
formula("Wie lautet das Elementsymbol von Kupfer?", "Cu", "Cu kommt vom lateinischen cuprum.")
mc("Was verrät die Hauptgruppennummer eines Elements?", ["die Anzahl der Valenzelektronen", "die Anzahl der Schalen",
                                                         "die Anzahl der Neutronen", "die Farbe des Stoffes"], 0,
   "Die Periodennummer verrät die Anzahl der besetzten Schalen.")
mc("Was verrät die Periodennummer?", ["die Anzahl der besetzten Elektronenschalen", "die Anzahl der Valenzelektronen",
                                      "die Ordnungszahl", "ob das Element ein Gas ist"], 0,
   "Natrium steht in der 3. Periode und hat drei Schalen.")
match("Ordne jeder Hauptgruppe ihren Namen zu.",
      [["I. Hauptgruppe", "Alkalimetalle"], ["II. Hauptgruppe", "Erdalkalimetalle"], ["VII. Hauptgruppe", "Halogene"],
       ["VIII. Hauptgruppe", "Edelgase"]],
      "Elemente einer Hauptgruppe haben gleich viele Valenzelektronen und ähnliche Eigenschaften.")
mc("Wo stehen die Metalle im Periodensystem?", ["vor allem links und unten", "nur ganz rechts", "nur in der ersten Periode",
                                                "nur bei den Edelgasen"], 0,
   "Rechts oben stehen die Nichtmetalle. Wasserstoff steht zwar links, ist aber ein Nichtmetall.")
multi("Welche Elemente sind Nichtmetalle?", ["Schwefel", "Sauerstoff", "Chlor", "Magnesium"], [0, 1, 2],
      "Magnesium ist ein Leichtmetall aus der II. Hauptgruppe.")
tf("Alle Elemente einer Hauptgruppe haben gleich viele Valenzelektronen.", True,
   "Richtig. Deshalb reagieren zum Beispiel Lithium, Natrium und Kalium sehr ähnlich.")

# ------------------------------------------------------------------ Stoffmenge und molare Masse
topic("stoffmenge")
mc("In welcher Einheit gibt man die Stoffmenge n an?", ["Mol (mol)", "Gramm (g)", "Liter (l)", "Kelvin (K)"], 0,
   "1 mol enthält etwa 6 · 10²³ Teilchen. Das ist eine riesige, aber feste Anzahl.")
mc("Was gibt die molare Masse M an?", ["die Masse von 1 mol eines Stoffes", "die Masse eines Protons", "das Volumen von 1 mol",
                                       "die Dichte eines Stoffes"], 0,
   "Die Einheit ist g/mol. Die Werte stehen im Periodensystem, zum Beispiel M(C) = 12 g/mol.")
cloze("Stoffmenge = ___ geteilt durch molare ___.", [["Masse"], ["Masse"]], "n = m : M")
calc("Wie groß ist die molare Masse von Wasser (H₂O)? Rechne mit H = 1 g/mol und O = 16 g/mol.", "18 g/mol",
     "M(H₂O) = 2 · 1 + 16 = 18 g/mol.", "Zwei Wasserstoff-Atome und ein Sauerstoff-Atom")
calc("Wie groß ist die molare Masse von Kohlenstoffdioxid (CO₂)? C = 12 g/mol, O = 16 g/mol.", "44 g/mol",
     "M(CO₂) = 12 + 2 · 16 = 44 g/mol.")
calc("Wie groß ist die molare Masse von Magnesiumoxid (MgO)? Mg = 24 g/mol, O = 16 g/mol.", "40 g/mol",
     "M(MgO) = 24 + 16 = 40 g/mol.")
calc("Wie groß ist die molare Masse von Natriumchlorid (NaCl)? Na = 23 g/mol, Cl = 35,5 g/mol.", "58,5 g/mol",
     "M(NaCl) = 23 + 35,5 = 58,5 g/mol.")
calc("Wie viel Mol sind 36 g Wasser? M(H₂O) = 18 g/mol.", "2 mol", "n = m : M = 36 g : 18 g/mol = 2 mol.", "n = m : M")
calc("Wie viel Mol sind 6 g Kohlenstoff? M(C) = 12 g/mol.", "0,5 mol", "n = 6 g : 12 g/mol = 0,5 mol.", "n = m : M")
calc("Welche Masse haben 3 mol Sauerstoff-Atome? M(O) = 16 g/mol.", "48 g", "m = n · M = 3 mol · 16 g/mol = 48 g.",
     "m = n · M")
calc("Welche Masse haben 0,5 mol Kochsalz (NaCl)? M(NaCl) = 58,5 g/mol.", "29,25 g", "m = 0,5 mol · 58,5 g/mol = 29,25 g.",
     "m = n · M")
calc("Wie groß ist die molare Masse von Sauerstoff-Molekülen (O₂)? O = 16 g/mol.", "32 g/mol",
     "Ein Sauerstoff-Molekül besteht aus zwei Atomen: 2 · 16 = 32 g/mol.")
tf("1 mol Wasser und 1 mol Eisen haben dieselbe Masse.", False,
   "Falsch. Sie enthalten gleich viele Teilchen, aber die Teilchen sind unterschiedlich schwer: 18 g Wasser, 56 g Eisen.")

# ------------------------------------------------------------------ Luft, Sauerstoff, Verbrennung
topic("sauerstoff")
match("Woraus besteht trockene Luft ungefähr?",
      [["Stickstoff", "78 %"], ["Sauerstoff", "21 %"], ["Edelgase, vor allem Argon", "knapp 1 %"], ["Kohlenstoffdioxid", "etwa 0,04 %"]],
      "Luft ist ein Gasgemisch. Den größten Teil macht Stickstoff aus.")
mc("Wie weist man Sauerstoff nach?", ["Glimmspanprobe: ein glimmender Holzspan flammt hell auf", "Knallgasprobe: es pfeift",
                                      "Kalkwasser wird trüb", "Das Gas färbt sich rot"], 0,
   "Sauerstoff ist brandfördernd. Ein nur noch glimmender Span fängt darin wieder an zu brennen.")
multi("Welche Eigenschaften hat Sauerstoff?", ["farblos", "geruchlos", "brandfördernd", "selbst brennbar"], [0, 1, 2],
      "Sauerstoff brennt selbst nicht, aber er fördert die Verbrennung anderer Stoffe.")
formula("Wie lautet die Formel des Sauerstoff-Moleküls?", "O₂",
        "Zwei Sauerstoff-Atome teilen sich zwei Elektronenpaare (Doppelbindung) und erreichen so das Oktett.")
mc("Was ist eine Oxidation im Sinne der Klasse 8?", ["eine chemische Reaktion eines Stoffes mit Sauerstoff",
                                                     "das Schmelzen eines Metalls", "das Lösen von Salz", "das Verdampfen von Wasser"], 0,
   "Das Reaktionsprodukt heißt Oxid, zum Beispiel Magnesiumoxid oder Kohlenstoffdioxid.")
match("Ordne jeder Formel den Namen des Oxids zu.",
      [["CO₂", "Kohlenstoffdioxid"], ["SO₂", "Schwefeldioxid"], ["MgO", "Magnesiumoxid"], ["CO", "Kohlenstoffmonooxid"]],
      "Die Vorsilben geben die Anzahl der Sauerstoff-Atome an: mono = 1, di = 2, tri = 3.")
mc("Was braucht man, damit ein Feuer entsteht?", ["brennbarer Stoff, Sauerstoff und Zündtemperatur",
                                                  "nur einen brennbaren Stoff", "Wasser und Wind", "Sauerstoff und Kälte"], 0,
   "Fehlt eine der drei Bedingungen, kann das Feuer nicht brennen. Darauf beruht jedes Löschen.")
mc("Warum löscht eine Decke einen kleinen Brand?", ["Sie hält den Sauerstoff fern.", "Sie kühlt unter die Zündtemperatur.",
                                                    "Sie entfernt den brennbaren Stoff.", "Sie macht das Feuer nass."], 0,
   "Die Decke erstickt die Flammen, weil keine Luft mehr herankommt.")
tf("Einen brennenden Topf mit Fett löscht man mit Wasser.", False,
   "Falsch, das ist sehr gefährlich! Das Wasser verdampft schlagartig und schleudert brennendes Fett heraus. Deckel drauf und Herd aus.")
mc("Warum verbrennt Eisenwolle viel heftiger als ein Eisennagel?", ["Die Wolle hat eine viel größere Oberfläche.",
                                                                    "Eisenwolle ist ein anderer Stoff.", "Der Nagel ist magnetisch.",
                                                                    "Eisenwolle enthält Benzin."], 0,
   "Je feiner verteilt ein Stoff ist, desto mehr Teilchen kommen gleichzeitig mit Sauerstoff in Kontakt.")
cloze("Kohlenstoff + Sauerstoff → ___", [["Kohlenstoffdioxid", "Kohlendioxid"]],
      "Bei der vollständigen Verbrennung von Kohlenstoff entsteht Kohlenstoffdioxid (C + O₂ → CO₂).")
tf("Eine chemische Verbindung lässt sich nur durch eine chemische Reaktion in ihre Elemente zerlegen.", True,
   "Richtig. Ein Gemisch kann man dagegen mit physikalischen Verfahren wie Filtrieren oder Destillieren trennen.")

# ------------------------------------------------------------------ Wasserstoff
topic("wasserstoff")
formula("Wie lautet die Formel des Wasserstoff-Moleküls?", "H₂",
        "Zwei Wasserstoff-Atome teilen sich ein Elektronenpaar (H–H). Jedes Atom hat dann zwei Elektronen wie Helium.")
mc("Wie weist man Wasserstoff nach?", ["Knallgasprobe: Das Gas verbrennt mit Pfeifen oder leisem Knall.",
                                       "Glimmspanprobe: Der Span flammt auf.", "Kalkwasser wird trüb.", "Es riecht nach faulen Eiern."], 0,
   "Ein Gemisch aus Wasserstoff und Luft heißt Knallgas. Ein leises „Plopp“ zeigt reinen Wasserstoff an.")
multi("Welche Eigenschaften hat Wasserstoff?", ["leichtestes Gas", "brennbar", "farb- und geruchlos", "brandfördernd"], [0, 1, 2],
      "Wasserstoff brennt selbst. Brandfördernd ist der Sauerstoff.")
mc("Was entsteht, wenn Wasserstoff verbrennt?", ["Wasser", "Kohlenstoffdioxid", "Ruß", "Sauerstoff"], 0,
   "2 H₂ + O₂ → 2 H₂O. Dabei entsteht kein Kohlenstoffdioxid, deshalb gilt Wasserstoff als sauberer Energieträger.")
mc("Warum fängt man Wasserstoff pneumatisch (unter Wasser) auf?", ["Er löst sich kaum in Wasser und verdrängt es aus dem Gefäß.",
                                                                   "Er ist schwerer als Wasser.", "Er wird so sauberer.",
                                                                   "Damit er nicht brennt."], 0,
   "Das Gas steigt in das mit Wasser gefüllte, umgedrehte Gefäß und drückt das Wasser heraus.")
mc("Warum hält man ein Reagenzglas mit Wasserstoff mit der Öffnung nach unten?", ["Wasserstoff ist leichter als Luft und würde nach oben entweichen.",
                                                                                  "Damit er nicht brennt.", "Weil er schwerer als Luft ist.",
                                                                                  "Damit Wasser hineinkommt."], 0,
   "Wasserstoff hat die kleinste Dichte aller Gase.")
mc("Wie kann man Wasser in Wasserstoff und Sauerstoff zerlegen?", ["mit elektrischem Strom (Elektrolyse)", "durch Filtrieren",
                                                                   "durch Abkühlen", "mit einem Magneten"], 0,
   "Die Zersetzung von Wasser ist die Umkehrung der Wasserbildung und braucht Energie (endotherm).")
cloze("Wasser → Wasserstoff + ___", [["Sauerstoff"]], "2 H₂O → 2 H₂ + O₂. Das ist eine Zersetzung, die Energie braucht.")
tf("Bei der Reaktion von Wasserstoff mit Sauerstoff wird Energie frei.", True,
   "Richtig. Die Reaktion ist stark exotherm. Brennstoffzellen nutzen sie, um Strom zu erzeugen.")
multi("Wofür kann Wasserstoff genutzt werden?", ["als Treibstoff für Brennstoffzellen-Fahrzeuge", "als Raketentreibstoff",
                                                 "als Speicher für Strom aus Wind und Sonne", "als Löschmittel bei Bränden"], [0, 1, 2],
      "Wasserstoff ist brennbar und darf nie zum Löschen verwendet werden.")
mc("Wie viele Elektronenpaare teilen sich die Atome im Wasserstoff-Molekül?", ["eines", "zwei", "drei", "keines"], 0,
   "Eine Elektronenpaarbindung, als Strich geschrieben: H–H.")

# ------------------------------------------------------------------ Wasser und Stoffgemische
topic("wasser")
formula("Wie lautet die Formel von Wasser?", "H₂O", "Ein Wasser-Molekül besteht aus zwei Wasserstoff-Atomen und einem Sauerstoff-Atom.")
tf("Mineralwasser ist ein Reinstoff.", False,
   "Falsch. Mineralwasser enthält gelöste Salze und oft Kohlenstoffdioxid. Reinstoff ist nur reines (destilliertes) Wasser.")
mc("Warum ist das Wasser-Molekül ein Dipol?", ["Sauerstoff zieht die Bindungselektronen stärker an, das Molekül ist gewinkelt.",
                                               "Es hat zwei Wasserstoff-Atome.", "Es ist elektrisch geladen.", "Es ist ein Metall."], 0,
   "Die Sauerstoffseite ist teilweise negativ (δ−), die Wasserstoffseite teilweise positiv (δ+).")
mc("Was ist die Elektronegativität?", ["die Fähigkeit eines Atoms, Bindungselektronen anzuziehen", "die Masse eines Elektrons",
                                       "die Anzahl der Elektronen", "die Ladung eines Ions"], 0,
   "Ist der Unterschied der Elektronegativität zwischen zwei Atomen groß, ist die Bindung polar.")
match("Polare oder unpolare Elektronenpaarbindung?",
      [["H–H im Wasserstoff-Molekül", "unpolar"], ["O–H im Wasser-Molekül", "polar"]],
      "Gleiche Atome ziehen gleich stark, darum ist die Bindung unpolar.")
mc("Was sind Wasserstoffbrücken?", ["Anziehungskräfte zwischen Wasser-Molekülen", "Bindungen innerhalb eines Wasserstoff-Moleküls",
                                    "Brücken aus Wasserstoffgas", "Metallbindungen"], 0,
   "Wegen der Wasserstoffbrücken hat Wasser eine ungewöhnlich hohe Siedetemperatur und eine hohe Oberflächenspannung.")
tf("Wasser hat bei 4 °C seine größte Dichte.", True,
   "Richtig. Darum ist am Grund eines Sees im Winter 4 °C warmes Wasser, und Eis schwimmt oben.")
match("Ordne jedem Gemisch die richtige Art zu.",
      [["Milch", "Emulsion (flüssig in flüssig)"], ["Schlammwasser", "Suspension (fest in flüssig)"],
       ["Zuckerwasser", "Lösung"], ["Nebel", "flüssig in Gas"], ["Rauch", "fest in Gas"]],
      "In einer Lösung sieht man die Bestandteile nicht mehr. Emulsion und Suspension sind trüb.")
mc("Öl und Wasser werden kräftig geschüttelt. Was entsteht kurzzeitig?", ["eine Emulsion", "eine Lösung", "eine Suspension",
                                                                          "ein Reinstoff"], 0,
   "Feine Öltröpfchen verteilen sich im Wasser. Nach einer Weile trennen sich die Schichten wieder.")
multi("Wie kannst du im Haushalt Wasser sparen?", ["Duschen statt Baden", "Wasserhahn beim Zähneputzen zudrehen",
                                                   "Regenwasser zum Gießen nutzen", "Wasser beim Abwaschen dauernd laufen lassen"], [0, 1, 2],
      "Sauberes Trinkwasser ist kostbar, auch wenn es in Deutschland einfach aus der Leitung kommt.")
mc("Warum löst sich Salz gut in Wasser, Öl aber nicht?", ["Wasser-Moleküle sind Dipole und ziehen Ionen an, Öl ist unpolar.",
                                                          "Salz ist leichter als Öl.", "Öl ist ein Salz.", "Wasser ist ein Metall."], 0,
   "Merksatz: Gleiches löst sich in Gleichem. Polare Stoffe lösen sich in Wasser, unpolare in Öl oder Benzin.")

# ------------------------------------------------------------------ Metalle
topic("metalle")
multi("Welche Eigenschaften haben alle Metalle gemeinsam?", ["leiten Strom gut", "leiten Wärme gut", "glänzen metallisch",
                                                             "sind magnetisch"], [0, 1, 2],
      "Nur wenige Metalle wie Eisen, Nickel und Cobalt werden von Magneten angezogen.")
mc("Wie sind Metalle aufgebaut?", ["positive Metall-Ionen in einem Gas aus frei beweglichen Elektronen",
                                   "einzelne Moleküle", "positive und negative Ionen im Wechsel", "nur Neutronen"], 0,
   "Das Elektronengas hält die Metall-Ionen zusammen. Das nennt man Metallbindung.")
mc("Warum leiten Metalle den elektrischen Strom?", ["Die Elektronen im Elektronengas sind frei beweglich.",
                                                    "Metalle enthalten Wasser.", "Metalle sind schwer.", "Die Ionen sind unbeweglich."], 0,
   "Legt man eine Spannung an, wandern die freien Elektronen durch das Metall.")
match("Ordne jeder Legierung ihre Hauptbestandteile zu.",
      [["Messing", "Kupfer und Zink"], ["Bronze", "Kupfer und Zinn"], ["Stahl", "Eisen mit wenig Kohlenstoff"]],
      "Legierungen sind Stoffgemische aus Metallen. Sie sind oft härter oder rostfreier als die reinen Metalle.")
tf("Eine Legierung ist ein Reinstoff.", False, "Falsch. Eine Legierung ist ein Gemisch aus mehreren Metallen (manchmal mit Nichtmetallen).")
match("Ordne die Verwendung der passenden Eigenschaft zu.",
      [["Kupfer für Stromkabel", "sehr gute elektrische Leitfähigkeit"], ["Aluminium für Flugzeuge", "geringe Dichte"],
       ["Gold für Schmuck", "glänzt und reagiert kaum"], ["Eisen für Kochtöpfe", "leitet Wärme und hält viel aus"]],
      "Die Verwendung eines Stoffes hängt von seinen Eigenschaften ab.")
mc("Magnesium verbrennt mit grellweißer Flamme. Was entsteht?", ["Magnesiumoxid", "Magnesiumchlorid", "Wasser", "Rost"], 0,
   "2 Mg + O₂ → 2 MgO. Das weiße Pulver ist Magnesiumoxid.")
mc("Wie wird bei der Bildung von Magnesiumoxid aus einem Magnesium-Atom ein Ion?",
   ["Es gibt zwei Elektronen ab und wird zum Mg²⁺-Ion.", "Es nimmt zwei Elektronen auf.", "Es gibt ein Proton ab.",
    "Es bleibt ungeladen."], 0,
   "Magnesium hat 2 Valenzelektronen. Gibt es sie ab, hat es eine volle äußere Schale (Oktett).")
mc("Was entsteht aus einem Sauerstoff-Atom, das zwei Elektronen aufnimmt?", ["ein O²⁻-Ion (Anion)", "ein O²⁺-Ion (Kation)",
                                                                            "ein Sauerstoff-Molekül", "ein Neutron"], 0,
   "Negativ geladene Ionen heißen Anionen, positiv geladene Kationen.")
mc("Was hält Ionen in einem Ionengitter zusammen?", ["die Anziehung zwischen positiven und negativen Ionen (Ionenbindung)",
                                                     "gemeinsame Elektronenpaare", "Elektronengas", "Klebstoff"], 0,
   "Entgegengesetzte Ladungen ziehen sich an. Diese Bindung heißt Ionenbindung.")
formula("Wie lautet die Formel von Kupferoxid, wenn Kupfer als Cu²⁺ und Sauerstoff als O²⁻ vorliegt?", "CuO",
        "Zwei positive und zwei negative Ladungen gleichen sich aus. Also ein Cu²⁺ und ein O²⁻.")
formula("Wie lautet die Formel von Natriumoxid (Na⁺ und O²⁻)?", "Na₂O",
        "Zwei Na⁺-Ionen gleichen die zwei negativen Ladungen eines O²⁻-Ions aus.")
mc("Magnesium wird an der Luft verbrannt. Was zeigt die Waage danach?", ["Das Produkt ist schwerer, weil Sauerstoff gebunden wurde.",
                                                                         "Das Produkt ist leichter, weil etwas verbrannt ist.",
                                                                         "Die Masse bleibt genau gleich wie vorher das Magnesium.",
                                                                         "Die Waage zeigt null."], 0,
   "Gesetz von der Erhaltung der Masse: Die Masse aller Ausgangsstoffe (Magnesium und Sauerstoff) ist gleich der Masse der Produkte.")
tf("Bei einer chemischen Reaktion geht keine Masse verloren.", True,
   "Richtig. Die Atome werden nur neu geordnet. Das ist das Gesetz von der Erhaltung der Masse.")

# ------------------------------------------------------------------ Redoxreaktion, Hochofen, Korrosion
topic("metallgewinnung")
match("Ordne die Begriffe zu.",
      [["Oxidation", "Aufnahme von Sauerstoff"], ["Reduktion", "Abgabe von Sauerstoff"], ["Redoxreaktion", "Oxidation und Reduktion gleichzeitig"]],
      "Das eine geht nicht ohne das andere: Ein Stoff gibt Sauerstoff ab, ein anderer nimmt ihn auf.")
mc("Kupferoxid wird mit Kohlenstoff erhitzt. Was entsteht?", ["Kupfer und Kohlenstoffdioxid", "Kupferoxid und Kohle",
                                                             "nur Sauerstoff", "Kupfer und Wasser"], 0,
   "2 CuO + C → 2 Cu + CO₂. Kupferoxid wird reduziert, Kohlenstoff wird oxidiert.")
mc("Welcher Stoff ist in der Reaktion 2 CuO + C → 2 Cu + CO₂ das Reduktionsmittel?", ["Kohlenstoff", "Kupferoxid", "Kupfer",
                                                                                    "Kohlenstoffdioxid"], 0,
   "Das Reduktionsmittel nimmt den Sauerstoff auf (Sauerstoff-Akzeptor) und wird dabei selbst oxidiert.")
mc("Was ist der Sauerstoff-Donator in der Reaktion 2 CuO + C → 2 Cu + CO₂?", ["Kupferoxid", "Kohlenstoff", "Kupfer",
                                                                             "Kohlenstoffdioxid"], 0,
   "Donator heißt Geber. Kupferoxid gibt den Sauerstoff ab.")
mc("Welcher Stoff reduziert im Hochofen das Eisenoxid hauptsächlich?", ["Kohlenstoffmonooxid", "Sauerstoff", "Wasser", "Stickstoff"], 0,
   "Aus Koks entsteht Kohlenstoffmonooxid. Es nimmt den Sauerstoff vom Eisenoxid auf: Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂.")
mc("Was bedeutet beim Hochofen das Gegenstromprinzip?", ["Erz und Koks rutschen von oben nach unten, heiße Luft strömt von unten nach oben.",
                                                         "Alles wird von oben eingefüllt und unten wieder herausgeholt.",
                                                         "Der Ofen dreht sich.", "Wasser fließt gegen das Eisen."], 0,
   "So kommen die Stoffe gut in Kontakt und die Wärme wird gut genutzt. Der Hochofen läuft ohne Pause (kontinuierlich).")
tf("Roheisen aus dem Hochofen ist spröde, weil es viel Kohlenstoff enthält.", True,
   "Richtig. Roheisen enthält etwa 4 % Kohlenstoff. Beim Stahl wird der Kohlenstoffanteil auf unter 2 % gesenkt.")
mc("Warum ist Altmetall (Schrott) wichtig für die Stahlherstellung?", ["Es spart Erz und viel Energie.", "Es macht Stahl rostig.",
                                                                      "Es ist leichter als Erz.", "Es enthält Sauerstoff."], 0,
   "Schrott ist ein Wertstoff. Stahl kann fast ohne Verlust immer wieder eingeschmolzen werden.")
multi("Was braucht Eisen zum Rosten?", ["Sauerstoff", "Wasser", "Zeit", "Dunkelheit"], [0, 1, 2],
      "In trockener Luft oder in luftfreiem Wasser rostet Eisen kaum. Salz beschleunigt das Rosten.")
multi("Wie kann man Eisen vor Rost schützen?", ["Lackieren", "Verzinken", "Einölen oder Einfetten", "mit Salzwasser abwaschen"],
      [0, 1, 2], "Die Schutzschicht hält Wasser und Sauerstoff vom Eisen fern. Salzwasser fördert das Rosten.")
mc("Warum lohnt sich Korrosionsschutz?", ["Rost zerstört jedes Jahr Brücken, Autos und Maschinen im Wert von Milliarden.",
                                          "Rost ist giftig.", "Rost ist schwerer als Eisen.", "Rost leuchtet im Dunkeln."], 0,
   "Rost ist porös und bröckelt ab, darunter rostet das Eisen weiter.")

# ------------------------------------------------------------------ Säuren
topic("saeuren")
match("Ordne jeder Säure ihre Formel zu.",
      [["Salzsäure (Chlorwasserstoff)", "HCl"], ["Schwefelsäure", "H₂SO₄"], ["Salpetersäure", "HNO₃"],
       ["Kohlensäure", "H₂CO₃"], ["Phosphorsäure", "H₃PO₄"]],
      "Alle diese Säuren enthalten Wasserstoff, der in Wasser als Wasserstoff-Ion abgegeben wird.")
match("Ordne jedem Säurerest-Ion seinen Namen zu.",
      [["Cl⁻", "Chlorid"], ["SO₄²⁻", "Sulfat"], ["NO₃⁻", "Nitrat"], ["CO₃²⁻", "Carbonat"], ["PO₄³⁻", "Phosphat"], ["SO₃²⁻", "Sulfit"]],
      "Diese Namen begegnen dir auch auf Mineralwasserflaschen und Düngersäcken.")
mc("Was passiert, wenn sich Chlorwasserstoff in Wasser löst?", ["Er zerfällt in Wasserstoff-Ionen und Chlorid-Ionen.",
                                                               "Er verdampft sofort.", "Es entsteht Kochsalz.", "Es passiert nichts."], 0,
   "HCl → H⁺ + Cl⁻. Diesen Zerfall in Ionen nennt man Dissoziation (nach Arrhenius).")
mc("Welche Teilchen haben alle sauren Lösungen gemeinsam?", ["Wasserstoff-Ionen (H⁺)", "Hydroxid-Ionen (OH⁻)", "Natrium-Ionen",
                                                            "Sauerstoff-Moleküle"], 0,
   "Die Wasserstoff-Ionen machen eine Lösung sauer. Hydroxid-Ionen machen sie basisch.")
image("Tippe auf den Bereich, in dem eine verdünnte Salzsäure auf der pH-Skala liegt.", "chem_ph", "stark_sauer",
      "Salzsäure ist stark sauer, ihr pH-Wert liegt bei 0 bis 2. Universalindikator färbt sich rot.")
image("Tippe auf den Bereich von Mineralwasser mit Kohlensäure.", "chem_ph", "schwach_sauer",
      "Kohlensäure ist eine schwache Säure. Sprudel hat etwa pH 5.")
multi("Welche Eigenschaften haben saure Lösungen?", ["pH-Wert kleiner als 7", "leiten den elektrischen Strom", "wirken ätzend",
                                                     "färben Universalindikator blau"], [0, 1, 2],
      "Saure Lösungen färben Universalindikator rot bis orange.")
mc("Was entsteht, wenn Magnesium mit Salzsäure reagiert?", ["Wasserstoff und Magnesiumchlorid", "Sauerstoff und Wasser",
                                                            "Kohlenstoffdioxid", "nichts"], 0,
   "Mg + 2 HCl → MgCl₂ + H₂. Unedle Metalle setzen mit sauren Lösungen Wasserstoff frei.")
mc("Was entsteht, wenn Kalk (ein Carbonat) mit Säure reagiert?", ["Kohlenstoffdioxid, es schäumt", "Wasserstoff", "Sauerstoff",
                                                                  "Rost"], 0,
   "Darum entkalkt man den Wasserkocher mit Essig- oder Zitronensäure.")
mc("Wie bildet sich schweflige Säure aus Schwefel?", ["Schwefel verbrennt zu Schwefeldioxid, das sich in Wasser löst.",
                                                      "Schwefel löst sich direkt in Wasser.", "Schwefel wird mit Eisen erhitzt.",
                                                      "Schwefel wird gefroren."], 0,
   "S + O₂ → SO₂ und SO₂ + H₂O → H₂SO₃. Nichtmetalloxide bilden mit Wasser saure Lösungen, das ist auch der Grund für sauren Regen.")
mc("Welche Merkregel gilt beim Verdünnen einer Säure?", ["Erst das Wasser, dann die Säure, sonst geschieht das Ungeheure.",
                                                         "Erst die Säure, dann das Wasser.", "Säure und Wasser gleichzeitig.",
                                                         "Säure nie verdünnen."], 0,
   "Gießt man Wasser in konzentrierte Säure, kann es durch die Hitze heftig herausspritzen.")
multi("Wo begegnen dir saure Lösungen im Alltag?", ["Zitronensaft", "Essig", "Magensaft", "Seifenlauge"], [0, 1, 2],
      "Seifenlauge ist basisch. Der Magen enthält verdünnte Salzsäure.")
formula("Wie lautet die Formel von Kohlensäure?", "H₂CO₃", "Kohlensäure entsteht, wenn sich Kohlenstoffdioxid in Wasser löst: CO₂ + H₂O → H₂CO₃.")

# ------------------------------------------------------------------ Basen
topic("basen")
match("Ordne jedem Metallhydroxid den Namen seiner Lösung zu.",
      [["Natriumhydroxid (NaOH)", "Natronlauge"], ["Kaliumhydroxid (KOH)", "Kalilauge"], ["Calciumhydroxid (Ca(OH)₂)", "Kalkwasser"]],
      "Wässrige Lösungen von Metallhydroxiden nennt man Laugen.")
mc("Welche Teilchen haben alle basischen Lösungen gemeinsam?", ["Hydroxid-Ionen (OH⁻)", "Wasserstoff-Ionen (H⁺)", "Chlorid-Ionen",
                                                                "Elektronen"], 0,
   "NaOH → Na⁺ + OH⁻. Die Hydroxid-Ionen machen die Lösung basisch.")
image("Tippe auf den Bereich, in dem Natronlauge auf der pH-Skala liegt.", "chem_ph", "stark_basisch",
      "Natronlauge ist stark basisch, pH 13 bis 14. Universalindikator färbt sich dunkelblau bis violett.")
image("Tippe auf den Bereich von Seifenlauge.", "chem_ph", "schwach_basisch", "Seifenlauge ist schwach basisch, etwa pH 9 bis 10.")
image("Tippe auf den Bereich von reinem Wasser.", "chem_ph", "neutral", "Reines Wasser ist neutral und hat den pH-Wert 7.")
multi("Welche Eigenschaften haben basische Lösungen?", ["pH-Wert größer als 7", "fühlen sich seifig an und wirken ätzend",
                                                        "leiten den elektrischen Strom", "färben Universalindikator rot"], [0, 1, 2],
      "Basische Lösungen färben Universalindikator blau. Phenolphthalein wird pink.")
formula("Wie lautet die Formel von Natriumhydroxid?", "NaOH", "Ein Na⁺-Ion und ein OH⁻-Ion. Die Ladungen gleichen sich aus.")
formula("Wie lautet die Formel von Calciumhydroxid?", "Ca(OH)₂",
        "Ein Ca²⁺-Ion braucht zwei OH⁻-Ionen. Die Klammer zeigt, dass die ganze OH-Gruppe zweimal vorkommt.", extra=("Ca(OH)2",))
mc("Was entsteht, wenn Natrium mit Wasser reagiert?", ["Natronlauge und Wasserstoff", "Kochsalz und Sauerstoff",
                                                      "Natriumoxid und Kohlenstoffdioxid", "nur Dampf"], 0,
   "2 Na + 2 H₂O → 2 NaOH + H₂. Die Reaktion ist so heftig, dass nur die Lehrkraft sie mit winzigen Stückchen vorführt.")
mc("Was entsteht, wenn Calciumoxid (Branntkalk) mit Wasser reagiert?", ["Calciumhydroxid", "Calciumchlorid", "Calcium und Sauerstoff",
                                                                        "Kohlensäure"], 0,
   "CaO + H₂O → Ca(OH)₂. Metalloxide bilden mit Wasser basische Lösungen. Dabei wird es sehr heiß (Kalklöschen).")
tf("Laugen sind besonders für die Augen gefährlich, deshalb trägt man immer eine Schutzbrille.", True,
   "Richtig. Laugen zerstören Eiweiß und können das Auge schwer verletzen. Bei Spritzern sofort lange mit Wasser spülen.")
multi("Wofür werden basische Lösungen verwendet?", ["Rohrreiniger", "Seifenherstellung", "Kalkmörtel beim Bauen", "Limonade"], [0, 1, 2],
      "Rohrreiniger enthält oft festes Natriumhydroxid, das Fett und Haare zersetzt.")
cloze("Metalloxid + Wasser → ___", [["Metallhydroxid", "Base", "basische Lösung", "Lauge"]],
      "Zum Vergleich: Nichtmetalloxid + Wasser → saure Lösung.")

# ------------------------------------------------------------------ Neutralisation
topic("neutralisation")
mc("Was passiert bei einer Neutralisation?", ["Wasserstoff-Ionen und Hydroxid-Ionen bilden Wasser-Moleküle.",
                                              "Eine Säure wird zu einer Base.", "Ein Salz zerfällt in Metall und Gas.",
                                              "Wasser wird zerlegt."], 0,
   "H⁺ + OH⁻ → H₂O. Saure und basische Eigenschaften heben sich auf.")
cloze("Salzsäure + Natronlauge → ___ + Wasser", [["Natriumchlorid", "Natriumchlorid-Lösung", "Kochsalz", "Kochsalzlösung"]],
      "HCl + NaOH → NaCl + H₂O. Es entsteht eine Kochsalzlösung.")
mc("Welchen pH-Wert hat die Lösung, wenn genau gleich viele H⁺- und OH⁻-Ionen reagiert haben?", ["7", "0", "14", "3"], 0,
   "Die Lösung ist dann neutral. Universalindikator färbt sich grün.")
mc("Woran erkennst du bei der Neutralisation mit Universalindikator, dass du genug Lauge zugegeben hast?",
   ["Die Farbe wechselt nach Grün.", "Die Lösung wird rot.", "Die Lösung fängt an zu brennen.", "Es bildet sich Eis."], 0,
   "Man gibt die Lauge tropfenweise zu und rührt, bis die Farbe gerade umschlägt.")
tf("Bei der Neutralisation wird Wärme frei.", True, "Richtig. Die Neutralisation ist eine exotherme Reaktion.")
multi("Wo nutzt man die Neutralisation?", ["Mittel gegen Sodbrennen binden überschüssige Magensäure", "Kalk gegen zu saure Böden",
                                           "Abwässer aus Fabriken werden neutralisiert", "Säure mit Wasser verdünnen"], [0, 1, 2],
      "Verdünnen macht eine Säure schwächer, aber neutralisiert sie nicht.")
mc("Ein Insektenstich einer Biene ist sauer. Was hilft nach einer alten Hausregel ein wenig?", ["etwas Seife oder Natron (schwach basisch)",
                                                                                               "Zitronensaft", "Essig", "Salzsäure"], 0,
   "Ein schwach basisches Mittel kann die Säure teilweise neutralisieren.")
mc("Welche Ionen bleiben nach der Neutralisation von Salzsäure mit Natronlauge in der Lösung?", ["Natrium-Ionen und Chlorid-Ionen",
                                                                                                "nur Wasserstoff-Ionen", "nur Hydroxid-Ionen",
                                                                                                "keine Ionen"], 0,
   "Na⁺ und Cl⁻ reagieren nicht. Dampft man ein, bleibt Kochsalz zurück.")
order("Bringe die Schritte einer Neutralisation in die richtige Reihenfolge.",
      ["Salzsäure ins Becherglas geben", "einige Tropfen Universalindikator zugeben (rot)",
       "Natronlauge tropfenweise unter Rühren zugeben", "aufhören, wenn die Farbe grün ist", "Lösung eindampfen: Kochsalz bleibt übrig"],
      "Säure + Lauge → Salz + Wasser.")
match("Ordne die Farbe des Universalindikators zu.",
      [["saure Lösung", "rot bis orange"], ["neutrale Lösung", "grün"], ["basische Lösung", "blau bis violett"]],
      "Indikatoren zeigen durch ihre Farbe an, ob eine Lösung sauer, neutral oder basisch ist.")

# ------------------------------------------------------------------ Salze
topic("salze")
mc("Woraus besteht ein Salz?", ["aus positiv geladenen Metall-Ionen und negativ geladenen Säurerest-Ionen",
                                "aus Molekülen", "nur aus Metall-Atomen", "aus Wasserstoff und Sauerstoff"], 0,
   "Zum Beispiel Natriumchlorid aus Na⁺ und Cl⁻. Salze sind Ionensubstanzen.")
formula("Wie lautet die Formel von Magnesiumchlorid (Mg²⁺ und Cl⁻)?", "MgCl₂",
        "Ein Mg²⁺-Ion braucht zwei Cl⁻-Ionen, damit die Ladungen ausgeglichen sind.")
formula("Wie lautet die Formel von Natriumsulfat (Na⁺ und SO₄²⁻)?", "Na₂SO₄", "Zwei Na⁺-Ionen gleichen die zweifach negative Ladung aus.")
formula("Wie lautet die Formel von Calciumcarbonat (Ca²⁺ und CO₃²⁻)?", "CaCO₃", "Calciumcarbonat ist Kalk, Marmor und Kreide.")
match("Ordne jedem Salz seine Verwendung zu.",
      [["Natriumchlorid", "Speisesalz und Streusalz"], ["Calciumcarbonat", "Kalk, Kreide und Marmor"],
       ["Kaliumchlorid", "Dünger für Pflanzen"], ["Calciumsulfat", "Gips"]],
      "Kalisalze werden in Thüringen seit über 100 Jahren abgebaut, zum Beispiel im Werra-Kalirevier.")
multi("Welche Eigenschaften haben Salze wie Kochsalz?", ["hohe Schmelztemperatur", "spröde, zerspringen beim Schlagen",
                                                         "Schmelze und Lösung leiten Strom", "der feste Kristall leitet Strom"], [0, 1, 2],
      "Im festen Kristall sitzen die Ionen fest. Erst in Lösung oder Schmelze können sie wandern und Strom leiten.")
mc("Warum zerspringt ein Salzkristall, wenn man darauf schlägt?", ["Gleich geladene Ionen werden gegeneinander verschoben und stoßen sich ab.",
                                                                   "Er enthält Luftblasen.", "Er schmilzt durch den Schlag.",
                                                                   "Die Elektronen fliegen weg."], 0,
   "Metalle verformen sich dagegen, weil das Elektronengas die Ionen weiter zusammenhält.")
mc("Wie weist man Chlorid-Ionen in einer Lösung nach?", ["Silbernitrat-Lösung zugeben: Es bildet sich ein weißer Niederschlag.",
                                                         "Glimmspanprobe", "Knallgasprobe", "mit einem Magneten"], 0,
   "Es fällt schwer lösliches Silberchlorid aus. Solche Nachweise heißen Fällungsreaktionen.")
mc("Wie weist man Sulfat-Ionen nach?", ["Bariumchlorid-Lösung zugeben: Es bildet sich ein weißer Niederschlag.",
                                        "Universalindikator wird grün.", "Die Lösung riecht nach Zitrone.", "Glimmspanprobe"], 0,
   "Es fällt schwer lösliches Bariumsulfat aus.")
mc("Was passiert beim Lösen von Kochsalz in Wasser?", ["Wasser-Moleküle umhüllen die einzelnen Ionen (Hydratation).",
                                                       "Das Salz verschwindet vollständig.", "Es entsteht Wasserstoff.",
                                                       "Die Ionen werden zu Atomen."], 0,
   "Die Dipole des Wassers ziehen die Ionen aus dem Gitter. Der Lehrplan sieht das Lösen von Salzen deshalb als chemische Reaktion.")
mc("Wie ist ein Natriumchlorid-Kristall aufgebaut?", ["Na⁺- und Cl⁻-Ionen wechseln sich in einem regelmäßigen Gitter ab.",
                                                      "aus NaCl-Molekülen", "aus Natrium-Atomen mit Elektronengas", "ganz ungeordnet"], 0,
   "Jedes Na⁺ ist von sechs Cl⁻ umgeben und umgekehrt. Darum sind Salzkristalle würfelförmig.")
tf("Unedles Metall + saure Lösung → Salz + Wasserstoff.", True,
   "Richtig, zum Beispiel Zink + Salzsäure → Zinkchlorid + Wasserstoff.")

# ------------------------------------------------------------------ Systematisierung
topic("systematik")
match("Ordne jeder Teilchenart die passende Beschreibung zu.",
      [["Atom", "kleinstes Teilchen eines Elements, elektrisch neutral"], ["Molekül", "mehrere Atome über Elektronenpaare verbunden"],
       ["Ion", "elektrisch geladenes Teilchen"]],
      "Beispiele: Fe-Atome, H₂O-Moleküle, Na⁺- und Cl⁻-Ionen.")
match("Ordne jedem Stoff die Bindungsart zu.",
      [["Eisen", "Metallbindung"], ["Kochsalz", "Ionenbindung"], ["Wasser", "polare Elektronenpaarbindung"],
       ["Sauerstoff (O₂)", "unpolare Elektronenpaarbindung"]],
      "Die Bindungsart erklärt viele Eigenschaften eines Stoffes.")
match("Ordne jedem Stoff seine Stoffgruppe zu.",
      [["Kupfer", "Metalle"], ["Zucker", "Molekülsubstanzen"], ["Magnesiumoxid", "Ionensubstanzen"]],
      "Metalle leiten und glänzen, Molekülsubstanzen schmelzen oft niedrig, Ionensubstanzen sind spröde und schmelzen hoch.")
mc("Welche Stoffgruppe hat meist niedrige Schmelz- und Siedetemperaturen?", ["Molekülsubstanzen", "Ionensubstanzen", "Metalle",
                                                                            "alle gleich"], 0,
   "Zwischen Molekülen wirken nur schwache Kräfte. Viele Molekülsubstanzen sind bei Zimmertemperatur Gase oder Flüssigkeiten.")
multi("Was passiert bei jeder chemischen Reaktion?", ["neue Stoffe entstehen", "Energie wird umgewandelt",
                                                      "chemische Bindungen werden gelöst und neu geknüpft", "Atome verschwinden"], [0, 1, 2],
      "Atome verschwinden nie, sie werden nur neu angeordnet. Darum bleibt die Masse erhalten.")
mc("Was bedeutet die Formel H₂O auf der Teilchenebene?", ["Ein Molekül besteht aus zwei H-Atomen und einem O-Atom.",
                                                          "Wasser ist doppelt so schwer wie Sauerstoff.", "Zwei Liter Wasser.",
                                                          "Wasserstoff und Sauerstoff im Gemisch."], 0,
   "Auf der Stoffebene steht H₂O für den Stoff Wasser.")
mc("Was ist der Unterschied zwischen 2 H und H₂?", ["2 H sind zwei einzelne Atome, H₂ ist ein Molekül aus zwei Atomen.",
                                                   "Es gibt keinen Unterschied.", "H₂ sind zwei Moleküle.", "2 H ist ein Ion."], 0,
   "Die Zahl davor zählt die Teilchen, die kleine Zahl dahinter die Atome in einem Teilchen.")
tf("Wasser ist eine Molekülsubstanz, Kochsalz eine Ionensubstanz.", True,
   "Richtig. Wasser besteht aus H₂O-Molekülen, Kochsalz aus Na⁺- und Cl⁻-Ionen.")
mc("Warum bilden Atome Moleküle oder Ionen?", ["um eine stabile, voll besetzte Außenschale zu erreichen (Oktettregel)",
                                               "um schwerer zu werden", "um ihre Farbe zu ändern", "um Protonen loszuwerden"], 0,
   "Die Edelgase haben diesen Zustand schon. Darum reagieren sie kaum.")
mc("Welcher Stoff leitet im festen Zustand den Strom?", ["Kupfer", "Kochsalz", "Zucker", "Eis"], 0,
   "Nur Metalle (und Graphit) haben frei bewegliche Elektronen im festen Zustand.")


def more(tid):
    """Setzt ein Thema fort, die Nummern laufen weiter (alte Kennungen bleiben gleich)."""
    cur["topic"], cur["n"] = tid, sum(t["topic"] == tid for t in T)


# ================================================================== Erweiterung 0.1.9: mindestens 24 Aufgaben je Thema

# ------------------------------------------------------------------ Stoffe (+13)
more("stoffe")
mc("Was ist ein Stoffgemisch?", ["eine Mischung aus mindestens zwei Reinstoffen", "ein Stoff aus nur einer Teilchenart",
   "ein chemisches Element", "ein Stoff, der nicht schmilzt"], 0, "Stoffgemische wie Luft, Salzwasser oder Granit bestehen aus mehreren Reinstoffen.")
multi("Welche davon sind Reinstoffe?", ["destilliertes Wasser", "Kupfer", "Kochsalz", "Luft", "Orangensaft"], [0, 1, 2],
      "Destilliertes Wasser, Kupfer und Kochsalz bestehen aus einer Stoffart. Luft und Saft sind Gemische.")
mc("Bei welcher Temperatur schmilzt Eis bei normalem Luftdruck?", ["0 °C", "4 °C", "-10 °C", "100 °C"], 0,
   "Die Schmelztemperatur von Wasser liegt bei 0 °C. Sie ist eine Stoffeigenschaft.")
mc("Was ist die Dichte?", ["Masse geteilt durch Volumen", "Volumen mal Masse", "die Härte eines Stoffes", "die Farbe eines Stoffes"], 0,
   "ρ = m : V. Die Dichte ist eine typische Eigenschaft jedes Stoffes.")
calc("Ein Stück Metall hat eine Masse von 54 g und ein Volumen von 20 cm³. Berechne seine Dichte in g/cm³.", "2,7 g/cm³",
     "ρ = m : V = 54 g : 20 cm³ = 2,7 g/cm³. Das passt zu Aluminium.")
tf("Ein Stoff, der auf Wasser schwimmt, hat eine kleinere Dichte als Wasser.", True,
   "Richtig. Wasser hat eine Dichte von 1 g/cm³. Holz oder Öl haben eine kleinere Dichte und schwimmen.")
mc("Welche Eigenschaft haben alle Metalle?", ["Sie leiten Wärme und Strom.", "Sie sind alle magnetisch.", "Sie sind alle silbern.",
   "Sie schwimmen auf Wasser."], 0, "Nur Eisen, Nickel und Cobalt sind magnetisch. Kupfer und Gold sind nicht silbern.")
mc("Was ist eine Lösung?", ["ein homogenes Gemisch, in dem ein Stoff in einem anderen gelöst ist", "ein heterogenes Gemisch aus Sand und Wasser",
   "ein Reinstoff", "ein Gas"], 0, "Bei einer Lösung sieht man die gelösten Teilchen nicht mehr, zum Beispiel Zucker in Tee.")
match("Ordne jedem Gemisch seine Art zu.", [["Nebel", "Flüssigkeit in Gas"], ["Rauch", "Feststoff in Gas"], ["Schaum", "Gas in Flüssigkeit"],
      ["Milch", "Flüssigkeit in Flüssigkeit (Emulsion)"]], "Gemische werden nach den Aggregatzuständen ihrer Bestandteile benannt.")
mc("Wie nennt man ein heterogenes Gemisch aus einem Feststoff in einer Flüssigkeit, zum Beispiel Sand in Wasser?", ["Suspension", "Emulsion",
   "Legierung", "Lösung"], 0, "In einer Suspension schweben Feststoffteilchen in der Flüssigkeit und setzen sich mit der Zeit ab.")
tf("Die Schmelztemperatur eines Reinstoffs hängt von der Größe der Probe ab.", False,
   "Falsch. Schmelz- und Siedetemperatur sind Stoffeigenschaften. Sie sind bei einer großen und einer kleinen Probe gleich.")
mc("Welcher Stoff ist brennbar?", ["Spiritus", "Wasser", "Kochsalz", "Sand"], 0, "Spiritus brennt leicht. Wasser, Salz und Sand brennen nicht.")
mc("Wie heißt ein Gemisch aus Metallen?", ["Legierung", "Lösung", "Suspension", "Emulsion"], 0, "Messing (Kupfer und Zink) und Bronze (Kupfer und Zinn) sind Legierungen.")

# ------------------------------------------------------------------ Teilchenmodell (+14)
more("teilchenmodell")
mc("Wie bewegen sich die Teilchen in einem Feststoff?", ["Sie schwingen an festen Plätzen.", "Sie fliegen frei durch den Raum.",
   "Sie stehen völlig still.", "Sie gleiten aneinander vorbei."], 0, "Im Feststoff sind die Teilchen fest angeordnet und schwingen nur hin und her.")
mc("Wie bewegen sich die Teilchen in einer Flüssigkeit?", ["Sie sind nah beieinander, aber gegeneinander verschiebbar.",
   "Sie sind fest an einem Platz.", "Sie sind weit voneinander entfernt.", "Sie bewegen sich gar nicht."], 0,
   "Deshalb haben Flüssigkeiten ein festes Volumen, aber keine feste Form.")
mc("Warum lässt sich ein Gas zusammendrücken?", ["Zwischen den Teilchen ist viel leerer Raum.", "Die Teilchen werden kleiner.",
   "Die Teilchen verschwinden.", "Gase sind leichter als Luft."], 0, "Gasteilchen sind weit voneinander entfernt. Beim Zusammendrücken rücken sie enger zusammen.")
match("Ordne jedem Vorgang den Namen zu.", [["fest → flüssig", "Schmelzen"], ["flüssig → gasförmig", "Verdampfen"],
      ["gasförmig → flüssig", "Kondensieren"], ["flüssig → fest", "Erstarren"]], "Das sind die Übergänge zwischen den Aggregatzuständen.")
mc("Wie heißt der direkte Übergang von fest zu gasförmig?", ["Sublimieren", "Schmelzen", "Kondensieren", "Erstarren"], 0,
   "Trockeneis (festes Kohlenstoffdioxid) sublimiert bei Zimmertemperatur.")
tf("Beim Erwärmen werden die Teilchen selbst größer.", False,
   "Falsch. Die Teilchen bewegen sich schneller und brauchen mehr Platz. Sie selbst bleiben gleich groß.")
mc("Warum beschlägt eine kalte Brille, wenn man in einen warmen Raum kommt?", ["Wasserdampf aus der Luft kondensiert an der kalten Brille.",
   "Die Brille schwitzt.", "Das Glas schmilzt.", "Die Luft wird zu Eis."], 0, "An der kalten Oberfläche kühlt der Wasserdampf ab und wird wieder flüssig.")
mc("Warum trocknet Wäsche auch ohne Kochen?", ["Wasser verdunstet unterhalb der Siedetemperatur.", "Das Wasser versickert im Stoff.",
   "Die Sonne zerlegt das Wasser.", "Der Wind bläst die Tropfen weg."], 0,
   "Einzelne schnelle Teilchen verlassen die Flüssigkeit auch unter 100 °C. Das nennt man Verdunsten.")
order("Ordne die Aggregatzustände nach dem Abstand der Teilchen, vom kleinsten zum größten.", ["fest", "flüssig", "gasförmig"],
      "Im Feststoff liegen die Teilchen am dichtesten, im Gas am weitesten auseinander.")
mc("Was passiert mit dem Volumen der meisten Stoffe beim Erwärmen?", ["Es wird größer.", "Es wird kleiner.", "Es bleibt immer gleich.", "Es verschwindet."], 0,
   "Die Teilchen bewegen sich schneller und brauchen mehr Platz. Deshalb haben Brücken Dehnungsfugen.")
tf("Diffusion geht in warmem Wasser schneller als in kaltem.", True,
   "Richtig. In warmem Wasser bewegen sich die Teilchen schneller und vermischen sich schneller.")
mc("Woraus bestehen nach dem Teilchenmodell alle Stoffe?", ["aus sehr kleinen Teilchen, die sich bewegen", "aus einem durchgehenden Stoff ohne Lücken",
   "aus Zellen", "aus Licht"], 0, "Die Teilchen sind so klein, dass man sie auch mit dem Mikroskop nicht sieht.")
mc("Bei welcher Temperatur siedet Wasser auf einem hohen Berg?", ["unter 100 °C", "genau bei 100 °C", "über 100 °C", "gar nicht"], 0,
   "Auf Bergen ist der Luftdruck geringer. Deshalb siedet Wasser früher, auf der Zugspitze bei etwa 90 °C.")
cloze("Beim ___ wird ein Gas wieder flüssig. Beim ___ wird ein Feststoff flüssig.", [["Kondensieren", "Kondensation"], ["Schmelzen"]],
      "Kondensieren: gasförmig → flüssig. Schmelzen: fest → flüssig.")

# ------------------------------------------------------------------ Trennverfahren (+12)
more("trennverfahren")
image("Tippe auf das Bild, das ein Trennverfahren mit Erhitzen und Abkühlen eines Dampfes zeigt.", "chem_trennen", "destillieren",
      "Beim Destillieren verdampft die Flüssigkeit mit der niedrigeren Siedetemperatur und kondensiert im Kühler.")
mc("Welche Eigenschaft nutzt man beim Filtrieren?", ["die Teilchengröße", "die Siedetemperatur", "die Farbe", "den Magnetismus"], 0,
   "Große Feststoffteilchen bleiben im Filter hängen, kleine Wasserteilchen gehen hindurch.")
mc("Wie trennt man Eisenspäne von Sand?", ["mit einem Magneten", "durch Filtrieren", "durch Destillieren", "durch Eindampfen"], 0,
   "Eisen ist magnetisch, Sand nicht.")
mc("Wie gewinnt man aus Salzwasser reines Wasser?", ["durch Destillieren", "durch Filtrieren", "mit einem Magneten", "durch Dekantieren"], 0,
   "Beim Destillieren verdampft das Wasser, das Salz bleibt zurück. Der Dampf wird im Kühler wieder flüssig.")
mc("Wie heißt die Flüssigkeit, die beim Filtrieren durch den Filter läuft?", ["Filtrat", "Rückstand", "Destillat", "Sediment"], 0,
   "Das Filtrat läuft durch, der Rückstand bleibt im Filterpapier.")
mc("Was ist Sedimentieren?", ["Absetzenlassen schwerer Teilchen am Boden", "Verdampfen einer Flüssigkeit", "Lösen von Salz", "Schmelzen von Eis"], 0,
   "Lässt man schlammiges Wasser stehen, sinken die schweren Teilchen ab. Danach kann man dekantieren.")
mc("Wie heißt das Trennverfahren in der Waschmaschine beim Schleudern?", ["Zentrifugieren", "Destillieren", "Filtrieren", "Chromatografie"], 0,
   "Durch schnelles Drehen wird das Wasser nach außen geschleudert und aus der Wäsche getrennt.")
match("Ordne jedem Trennverfahren eine Anwendung im Alltag zu.", [["Filtrieren", "Kaffeefilter"], ["Zentrifugieren", "Salatschleuder"],
      ["Extrahieren", "Teebeutel"], ["Destillieren", "Herstellung von destilliertem Wasser"]],
      "Viele Trennverfahren nutzen wir täglich, ohne darüber nachzudenken.")
tf("Beim Eindampfen geht das Wasser verloren, der gelöste Stoff bleibt zurück.", True,
   "Richtig. So gewinnt man zum Beispiel Salz aus einer Salzlösung.")
mc("Wie trennt man ein Gemisch aus Alkohol und Wasser?", ["durch Destillieren", "durch Filtrieren", "mit einem Magneten", "durch Sieben"], 0,
   "Alkohol siedet bei etwa 78 °C, Wasser bei 100 °C. Der Alkohol verdampft zuerst.")
mc("Was ist Sieben?", ["Trennen von Feststoffen nach der Korngröße", "Trennen nach der Dichte", "Trennen nach der Siedetemperatur",
   "Trennen mit einem Magneten"], 0, "Ein Sieb hält große Körner zurück, kleine fallen hindurch, zum Beispiel Kies und Sand.")
order("Schlammiges Wasser soll klar werden. Bringe die Schritte in eine sinnvolle Reihenfolge.",
      ["Wasser stehen lassen, bis sich der Schlamm absetzt", "das obere Wasser vorsichtig abgießen", "das Wasser filtrieren"],
      "Erst sedimentieren, dann dekantieren, dann filtrieren. So verstopft der Filter nicht.")

# ------------------------------------------------------------------ Labor (+8)
more("labor")
image("Tippe auf den Trichter.", "chem_geraete", "trichter", "Mit dem Trichter füllst du Flüssigkeiten um oder filtrierst mit Filterpapier.")
image("Tippe auf den Gasbrenner.", "chem_geraete", "brenner", "Mit dem Gasbrenner erhitzt man Stoffe.")
image("Tippe auf das Brennerrohr.", "chem_brenner", "rohr", "Im Brennerrohr mischen sich Gas und Luft.")
mc("Womit misst man ein Flüssigkeitsvolumen am genauesten?", ["mit dem Messzylinder", "mit dem Becherglas", "mit dem Trichter", "mit der Abdampfschale"], 0,
   "Der Messzylinder hat eine feine Skala. Die Striche am Becherglas sind nur ungefähre Angaben.")
mc("Was bedeutet das Gefahrenpiktogramm mit dem Totenkopf?", ["akut giftig", "brennbar", "ätzend", "umweltgefährlich"], 0,
   "Schon kleine Mengen solcher Stoffe können lebensgefährlich sein.")
mc("Was bedeutet das Piktogramm mit dem toten Baum und Fisch?", ["umweltgefährlich", "giftig für Menschen", "explosiv", "brennbar"], 0,
   "Solche Stoffe dürfen nicht in den Ausguss oder in die Natur gelangen.")
multi("Was gehört zu den Verhaltensregeln im Chemieraum?", ["Schutzbrille tragen", "lange Haare zusammenbinden", "nicht essen und trinken",
      "Reste in den Ausguss kippen"], [0, 1, 2], "Reste werden nach Anweisung entsorgt, nicht einfach in den Ausguss.")
tf("Beim Erhitzen im Reagenzglas zeigt die Öffnung nie auf eine Person.", True,
   "Richtig. Siedende Flüssigkeit kann herausspritzen. Die Öffnung zeigt immer von allen weg.")

# ------------------------------------------------------------------ Reaktion (+12)
more("reaktion")
mc("Was entsteht bei einer chemischen Reaktion?", ["neue Stoffe mit neuen Eigenschaften", "nur ein anderer Aggregatzustand", "nichts Neues",
   "nur Wärme"], 0, "Bei einer chemischen Reaktion werden Stoffe umgewandelt. Beim Schmelzen dagegen bleibt der Stoff derselbe.")
tf("Das Schmelzen von Eis ist eine chemische Reaktion.", False,
   "Falsch. Eis und Wasser sind derselbe Stoff. Schmelzen ist ein physikalischer Vorgang.")
mc("Was ist eine endotherme Reaktion?", ["eine Reaktion, die dauernd Energie aufnimmt", "eine Reaktion, die Energie abgibt",
   "eine Reaktion ohne Energie", "eine Explosion"], 0, "Endotherme Reaktionen laufen nur, solange Energie zugeführt wird.")
mc("Was ist die Aktivierungsenergie?", ["die Energie, die man zum Starten einer Reaktion braucht", "die Energie, die am Ende frei wird",
   "die Energie der Sonne", "die Energie eines Atoms"], 0, "Ein Streichholz muss erst angerieben werden. Diese Startenergie heißt Aktivierungsenergie.")
multi("Welche Vorgänge sind physikalisch?", ["Zucker löst sich in Tee", "Wasser verdampft", "Glas zerbricht", "Holz verbrennt"], [0, 1, 2],
      "Beim Lösen, Verdampfen und Zerbrechen entstehen keine neuen Stoffe. Beim Verbrennen schon.")
cloze("Eisen + Schwefel → ___", [["Eisensulfid"]], "Eisen und Schwefel reagieren beim Erhitzen zu Eisensulfid, einem neuen Stoff.")
mc("Was beschreibt das Gesetz von der Erhaltung der Masse?", ["Die Masse der Ausgangsstoffe ist gleich der Masse der Produkte.",
   "Bei jeder Reaktion geht Masse verloren.", "Gase haben keine Masse.", "Die Masse verdoppelt sich."], 0,
   "Atome gehen bei Reaktionen nicht verloren, sie werden nur neu angeordnet.")
mc("Warum verbrennt ein Holzspan in reinem Sauerstoff heftiger als in Luft?", ["Es sind mehr Sauerstoffteilchen da.", "Sauerstoff ist heißer.",
   "Luft enthält keinen Sauerstoff.", "Holz mag Sauerstoff."], 0, "Luft enthält nur etwa 21 % Sauerstoff. In reinem Sauerstoff treffen mehr Teilchen auf das Holz.")
match("Ordne jede Reaktion ihrer Energieform zu.", [["Kerze brennt", "Wärme und Licht werden frei"], ["Batterie liefert Strom", "elektrische Energie wird frei"],
      ["Fotosynthese", "Lichtenergie wird aufgenommen"]], "Chemische Energie kann in andere Energieformen umgewandelt werden.")
tf("Ein Katalysator wird bei der Reaktion verbraucht.", False, "Falsch. Ein Katalysator beschleunigt die Reaktion und liegt danach unverändert vor.")
mc("Wo befindet sich ein Katalysator im Alltag?", ["im Auspuff eines Autos", "im Kühlschrank", "in der Glühbirne", "im Wasserhahn"], 0,
   "Der Autokatalysator wandelt giftige Abgase in weniger schädliche Stoffe um.")
mc("Was sind Edukte?", ["die Ausgangsstoffe einer Reaktion", "die Endprodukte", "die Laborgeräte", "die Energie"], 0,
   "Edukte stehen links vom Reaktionspfeil, Produkte rechts.")

# ------------------------------------------------------------------ Atombau (+11)
more("atombau")
short("Ein Atom hat die Ordnungszahl 8. Wie viele Protonen hat es?", ["8", "acht"], "Die Ordnungszahl gibt die Zahl der Protonen an. Element 8 ist Sauerstoff.")
short("Ein Kohlenstoff-Atom hat 6 Protonen und die Massenzahl 12. Wie viele Neutronen hat es?", ["6", "sechs"],
      "Neutronen = Massenzahl − Protonen = 12 − 6 = 6.")
mc("Welche Ladung hat ein Elektron?", ["negativ", "positiv", "neutral", "doppelt positiv"], 0, "Elektronen sind negativ, Protonen positiv, Neutronen ungeladen.")
mc("Warum ist ein Atom nach außen neutral?", ["Es hat gleich viele Protonen wie Elektronen.", "Es hat keine Ladungen.",
   "Neutronen heben alle Ladungen auf.", "Es hat mehr Neutronen als Protonen."], 0, "Die positiven und negativen Ladungen gleichen sich aus.")
mc("Wie viele Elektronen passen höchstens auf die zweite Schale (L-Schale)?", ["8", "2", "18", "32"], 0,
   "Auf die zweite Schale passen höchstens 8 Elektronen.")
short("Wie viele Valenzelektronen hat ein Chlor-Atom (2, 8, 7)?", ["7", "sieben"], "Die Elektronen auf der äußersten Schale heißen Valenzelektronen.")
mc("Wer entwickelte das Schalenmodell des Atoms?", ["Niels Bohr", "Isaac Newton", "Albert Einstein", "Marie Curie"], 0,
   "Niels Bohr stellte 1913 ein Atommodell vor, in dem die Elektronen auf bestimmten Bahnen (Schalen) um den Kern kreisen.")
mc("Was zeigte Rutherfords Streuversuch?", ["Atome haben einen winzigen, schweren Kern und sind sonst fast leer.", "Atome sind massive Kugeln.",
   "Elektronen sind schwerer als Protonen.", "Atome sind unteilbar."], 0,
   "Fast alle Alphateilchen flogen durch die Goldfolie hindurch. Nur wenige prallten am kleinen Kern ab.")
image("Tippe auf das Atom mit drei Schalen und einem Valenzelektron.", "chem_schalen", "natrium",
      "Natrium (2, 8, 1) hat drei Schalen. Auf der äußersten sitzt ein Elektron.")
tf("Isotope sind Atome desselben Elements mit unterschiedlich vielen Neutronen.", True,
   "Richtig. Kohlenstoff-12 und Kohlenstoff-14 haben beide 6 Protonen, aber 6 bzw. 8 Neutronen.")
mc("Wie viele Elektronen hat ein Magnesium-Atom (Ordnungszahl 12) auf jeder Schale?", ["2, 8, 2", "2, 10", "8, 4", "2, 2, 8"], 0,
   "Erst die erste Schale mit 2, dann die zweite mit 8, die restlichen 2 auf der dritten.")

# ------------------------------------------------------------------ PSE (+6)
more("pse")
image("Tippe auf Magnesium.", "chem_pse", "mg", "Magnesium steht in der 3. Periode und der II. Hauptgruppe (Erdalkalimetalle).")
image("Tippe auf das Element mit nur einem Proton.", "chem_pse", "h", "Wasserstoff hat die Ordnungszahl 1 und steht oben links.")
image("Tippe auf Chlor.", "chem_pse", "cl", "Chlor steht in der VII. Hauptgruppe bei den Halogenen.")
formula("Wie lautet das Elementsymbol von Natrium?", "Na", "Natrium kommt vom lateinischen „natrium“. Sein Symbol ist Na.")
mc("Wie heißen die Elemente der I. Hauptgruppe (außer Wasserstoff)?", ["Alkalimetalle", "Halogene", "Edelgase", "Erdalkalimetalle"], 0,
   "Lithium, Natrium und Kalium sind Alkalimetalle. Sie reagieren heftig mit Wasser.")
mc("Welches Element ist ein Halogen?", ["Fluor", "Neon", "Natrium", "Kohlenstoff"], 0, "Halogene stehen in der VII. Hauptgruppe: Fluor, Chlor, Brom, Iod.")

# ------------------------------------------------------------------ Stoffmenge (+11)
more("stoffmenge")
calc("Wie groß ist die molare Masse von Methan (CH₄)? C = 12 g/mol, H = 1 g/mol.", "16 g/mol", "M(CH₄) = 12 + 4 · 1 = 16 g/mol.")
calc("Wie groß ist die molare Masse von Calciumoxid (CaO)? Ca = 40 g/mol, O = 16 g/mol.", "56 g/mol", "M(CaO) = 40 + 16 = 56 g/mol.")
calc("Wie groß ist die molare Masse von Ammoniak (NH₃)? N = 14 g/mol, H = 1 g/mol.", "17 g/mol", "M(NH₃) = 14 + 3 · 1 = 17 g/mol.")
calc("Wie viel Mol sind 88 g Kohlenstoffdioxid? M(CO₂) = 44 g/mol.", "2 mol", "n = m : M = 88 g : 44 g/mol = 2 mol.")
calc("Wie viel Mol sind 4 g Wasserstoff-Moleküle (H₂)? M(H₂) = 2 g/mol.", "2 mol", "n = 4 g : 2 g/mol = 2 mol.")
calc("Welche Masse haben 2 mol Magnesium? M(Mg) = 24 g/mol.", "48 g", "m = n · M = 2 mol · 24 g/mol = 48 g.")
calc("Welche Masse haben 0,25 mol Wasser? M(H₂O) = 18 g/mol.", "4,5 g", "m = 0,25 mol · 18 g/mol = 4,5 g.")
calc("Wie groß ist die molare Masse von Schwefelsäure (H₂SO₄)? H = 1, S = 32, O = 16 g/mol.", "98 g/mol",
     "M(H₂SO₄) = 2 · 1 + 32 + 4 · 16 = 98 g/mol.")
mc("Wie viele Teilchen sind in 1 mol enthalten?", ["etwa 6 · 10²³", "genau 100", "etwa 1000", "etwa 6 Millionen"], 0,
   "1 mol enthält etwa 6,02 · 10²³ Teilchen (Avogadro-Konstante).")
tf("2 mol Wasser haben die doppelte Masse von 1 mol Wasser.", True, "Richtig. 1 mol Wasser wiegt 18 g, 2 mol wiegen 36 g.")
mc("Welche Formel verbindet Masse, Stoffmenge und molare Masse?", ["m = n · M", "n = m · M", "M = n · m", "m = n : M"], 0,
   "Masse = Stoffmenge mal molare Masse. Umgestellt: n = m : M.")

# ------------------------------------------------------------------ Sauerstoff (+12)
more("sauerstoff")
mc("Wie viel Prozent der Luft sind ungefähr Sauerstoff?", ["21 %", "78 %", "1 %", "50 %"], 0, "Luft besteht zu etwa 78 % aus Stickstoff und 21 % aus Sauerstoff.")
mc("Welches Gas macht den größten Teil der Luft aus?", ["Stickstoff", "Sauerstoff", "Kohlenstoffdioxid", "Argon"], 0, "Etwa 78 % der Luft sind Stickstoff.")
formula("Wie lautet die Formel von Kohlenstoffdioxid?", "CO₂", "Ein Kohlenstoff-Atom ist mit zwei Sauerstoff-Atomen verbunden.")
mc("Wie weist man Kohlenstoffdioxid nach?", ["Kalkwasser wird trüb.", "Ein glimmender Span flammt auf.", "Es knallt.", "Watesmo-Papier wird blau."], 0,
   "Leitet man CO₂ in Kalkwasser, bildet sich weißer, unlöslicher Kalk. Das Wasser wird trüb.")
multi("Was gehört zum Branddreieck?", ["brennbarer Stoff", "Sauerstoff", "Zündtemperatur", "Wasser"], [0, 1, 2],
      "Fehlt eines der drei, erlischt das Feuer. Darauf beruht jedes Löschen.")
mc("Wie wirkt Löschen mit Wasser hauptsächlich?", ["Es kühlt unter die Zündtemperatur.", "Es liefert Sauerstoff.", "Es macht den Stoff brennbar.",
   "Es erhöht die Temperatur."], 0, "Wasser entzieht dem Feuer Wärme, bis die Zündtemperatur unterschritten ist.")
mc("Warum darf man brennendes Fett nicht mit Wasser löschen?", ["Das Wasser verdampft schlagartig und reißt brennendes Fett mit (Fettexplosion).",
   "Wasser macht Fett brennbarer.", "Wasser ist zu kalt.", "Fett schwimmt auf dem Boden."], 0,
   "Man erstickt einen Fettbrand mit einem Deckel und schaltet die Herdplatte aus.")
mc("Was entsteht, wenn Schwefel verbrennt?", ["Schwefeldioxid", "Wasser", "Kohlenstoffdioxid", "Eisenoxid"], 0,
   "Schwefel + Sauerstoff → Schwefeldioxid. Es riecht stechend.")
formula("Wie lautet die Formel von Schwefeldioxid?", "SO₂", "Ein Schwefel-Atom und zwei Sauerstoff-Atome.")
tf("Bei jeder Verbrennung entsteht ein Oxid.", True, "Richtig. Eine Verbrennung ist eine Reaktion mit Sauerstoff. Dabei entstehen Oxide.")
mc("Was ist der Treibhauseffekt?", ["Gase in der Luft halten Wärme zurück wie das Glas eines Gewächshauses.", "Pflanzen wachsen schneller im Haus.",
   "Die Sonne wird heißer.", "Wolken kühlen die Erde."], 0,
   "Kohlenstoffdioxid und andere Gase halten Wärmestrahlung zurück. Mehr CO₂ verstärkt den Effekt und erwärmt die Erde.")
cloze("Magnesium + Sauerstoff → ___", [["Magnesiumoxid"]], "Magnesium verbrennt mit grellem Licht zu weißem Magnesiumoxid.")

# ------------------------------------------------------------------ Wasserstoff (+13)
more("wasserstoff")
mc("Wie heißt das Gemisch aus Wasserstoff und Sauerstoff, das heftig reagiert?", ["Knallgas", "Lachgas", "Erdgas", "Biogas"], 0,
   "Knallgas reagiert schon mit einem Funken explosionsartig zu Wasser.")
mc("Was beobachtet man bei der Knallgasprobe mit reinem Wasserstoff?", ["ein leises Ploppen", "einen lauten Knall", "nichts", "eine grüne Flamme"], 0,
   "Reiner Wasserstoff verbrennt mit leisem Ploppen. Ein pfeifender Knall zeigt Knallgas an.")
tf("Wasserstoff ist das leichteste Gas.", True, "Richtig. Wasserstoff hat die kleinste Dichte aller Stoffe.")
mc("Welches Element ist das häufigste im ganzen Weltall?", ["Wasserstoff", "Sauerstoff", "Eisen", "Kohlenstoff"], 0,
   "Sterne wie die Sonne bestehen zum größten Teil aus Wasserstoff.")
mc("Wie gewinnt man im Labor Wasserstoff?", ["Zink oder Magnesium reagiert mit Salzsäure.", "Man verbrennt Holz.", "Man erhitzt Kalk.", "Man filtert Luft."], 0,
   "Unedle Metalle bilden mit Säuren Wasserstoff und ein Salz.")
mc("Was ist eine Brennstoffzelle?", ["ein Gerät, das aus Wasserstoff und Sauerstoff Strom erzeugt", "eine Batterie aus Holz",
   "ein Ofen", "eine Glühbirne"], 0, "In der Brennstoffzelle reagieren Wasserstoff und Sauerstoff zu Wasser. Dabei entsteht elektrische Energie.")
mc("Was bedeutet „grüner Wasserstoff“?", ["Wasserstoff, der mit Strom aus erneuerbaren Energien hergestellt wird", "Wasserstoff mit grüner Farbe",
   "Wasserstoff aus Pflanzen", "Wasserstoff, der grün brennt"], 0, "Mit Wind- oder Solarstrom wird Wasser zerlegt. Dabei entsteht kein CO₂.")
cloze("Wasserstoff + Sauerstoff → ___", [["Wasser"]], "Bei der Verbrennung von Wasserstoff entsteht nur Wasser.")
mc("Welche Bindung liegt im Wasserstoff-Molekül vor?", ["Elektronenpaarbindung (Atombindung)", "Ionenbindung", "Metallbindung", "keine Bindung"], 0,
   "Die beiden Wasserstoff-Atome teilen sich ein Elektronenpaar.")
tf("Wasserstoff ist brennbar.", True, "Richtig. Deshalb ist er ein möglicher Energieträger der Zukunft.")
mc("Warum ist Wasserstoff als Treibstoff umweltfreundlich?", ["Beim Verbrennen entsteht nur Wasser.", "Er ist billig.", "Er riecht gut.", "Er ist schwer."], 0,
   "Es entsteht kein Kohlenstoffdioxid. Umweltfreundlich ist er aber nur, wenn er mit Ökostrom hergestellt wird.")
mc("Wie heißt die Zerlegung von Wasser mit elektrischem Strom?", ["Elektrolyse", "Destillation", "Filtration", "Oxidation"], 0,
   "Bei der Elektrolyse entsteht an einem Pol Wasserstoff, am anderen Sauerstoff, im Volumenverhältnis 2 : 1.")
mc("In welchem Volumenverhältnis entstehen Wasserstoff und Sauerstoff bei der Elektrolyse von Wasser?", ["2 : 1", "1 : 1", "1 : 2", "3 : 1"], 0,
   "Ein Wasser-Molekül (H₂O) enthält zwei Wasserstoff- und ein Sauerstoff-Atom. Deshalb entsteht doppelt so viel Wasserstoff.")

# ------------------------------------------------------------------ Wasser (+13)
more("wasser")
mc("Wie viele Atome hat ein Wasser-Molekül?", ["3", "2", "4", "1"], 0, "Zwei Wasserstoff-Atome und ein Sauerstoff-Atom.")
mc("Warum schwimmt Eis auf Wasser?", ["Eis hat eine kleinere Dichte als flüssiges Wasser.", "Eis ist leichter, weil es kalt ist.",
   "Im Eis ist Luft.", "Eis ist ein anderer Stoff."], 0, "Beim Gefrieren ordnen sich die Moleküle mit Lücken an. Eis braucht mehr Platz.")
tf("Seen frieren von oben nach unten zu.", True, "Richtig. Wasser mit 4 °C sinkt nach unten. Oben bildet sich Eis, darunter überleben die Fische.")
mc("Was ist Grundwasser?", ["Wasser, das im Boden versickert ist und sich in Gesteinsschichten sammelt", "Wasser am Grund eines Sees",
   "Regenwasser auf der Straße", "Wasser im Meer"], 0, "In Deutschland kommt der größte Teil des Trinkwassers aus dem Grundwasser.")
mc("Welche Stufe in einer Kläranlage entfernt grobe Stoffe wie Papier und Plastik?", ["die mechanische Stufe (Rechen)", "die biologische Stufe",
   "die chemische Stufe", "die Trinkwasserstufe"], 0, "Rechen und Sandfang halten grobe Teile zurück. Danach bauen Bakterien Schmutz ab.")
order("Bringe die Stufen einer Kläranlage in die richtige Reihenfolge.", ["mechanische Reinigung", "biologische Reinigung", "chemische Reinigung"],
      "Erst grobe Teile entfernen, dann bauen Bakterien Stoffe ab, zuletzt werden zum Beispiel Phosphate gefällt.")
mc("Wie viel Wasser verbraucht ein Mensch in Deutschland ungefähr pro Tag im Haushalt?", ["etwa 125 Liter", "etwa 2 Liter", "etwa 10 Liter", "etwa 1000 Liter"], 0,
   "Das meiste Wasser fließt durch Toilette, Dusche und Waschmaschine.")
tf("Reines Wasser leitet den elektrischen Strom sehr gut.", False,
   "Falsch. Reines Wasser leitet kaum. Erst gelöste Ionen, zum Beispiel aus Salz, machen es leitfähig.")
mc("Was ist eine gesättigte Lösung?", ["eine Lösung, in der sich nichts mehr von dem Stoff löst", "eine besonders saubere Lösung",
   "eine Lösung ohne Wasser", "eine Lösung, die gefroren ist"], 0, "Gibt man mehr Salz hinzu, bleibt es als Bodensatz liegen.")
mc("Wie ändert sich die Löslichkeit von Zucker, wenn man das Wasser erwärmt?", ["Es löst sich mehr.", "Es löst sich weniger.", "Es ändert sich nichts.",
   "Zucker löst sich nur in kaltem Wasser."], 0, "Bei den meisten Feststoffen steigt die Löslichkeit mit der Temperatur.")
match("Ordne jedem Begriff seine Bedeutung zu.", [["Lösungsmittel", "der Stoff, in dem gelöst wird"], ["gelöster Stoff", "der Stoff, der sich auflöst"],
      ["Lösung", "das homogene Gemisch aus beiden"]], "In Salzwasser ist Wasser das Lösungsmittel und Salz der gelöste Stoff.")
mc("Wie nennt man Wasser, aus dem alle gelösten Salze entfernt wurden?", ["destilliertes Wasser", "Mineralwasser", "Leitungswasser", "Salzwasser"], 0,
   "Destilliertes Wasser nutzt man zum Beispiel für Bügeleisen und im Labor.")
cloze("Das Wasser-Molekül hat die Formel ___. Es ist ein ___, weil die Ladungen ungleich verteilt sind.", [["H2O", "H₂O"], ["Dipol", "Dipolmolekül"]],
      "Sauerstoff zieht die Elektronen stärker an. Dadurch ist das Molekül an einem Ende negativ, am anderen positiv.")

# ------------------------------------------------------------------ Metalle (+10)
more("metalle")
mc("Welches Metall ist bei Zimmertemperatur flüssig?", ["Quecksilber", "Eisen", "Kupfer", "Aluminium"], 0, "Quecksilber schmilzt schon bei -39 °C. Es ist giftig.")
mc("Welches Metall leitet den Strom besonders gut und wird für Kabel genutzt?", ["Kupfer", "Blei", "Zink", "Eisen"], 0,
   "Kupfer ist nach Silber der beste elektrische Leiter und viel billiger.")
mc("Was sind edle Metalle?", ["Metalle, die kaum mit Sauerstoff reagieren, zum Beispiel Gold", "Metalle, die schnell rosten",
   "Metalle, die im Wasser brennen", "alle schweren Metalle"], 0, "Gold, Silber und Platin reagieren kaum. Unedle Metalle wie Magnesium reagieren heftig.")
mc("Was ist ein Kation?", ["ein positiv geladenes Ion", "ein negativ geladenes Ion", "ein neutrales Atom", "ein Molekül"], 0,
   "Metall-Atome geben Elektronen ab und werden zu Kationen, zum Beispiel Na⁺.")
mc("Was ist ein Anion?", ["ein negativ geladenes Ion", "ein positiv geladenes Ion", "ein Neutron", "ein Metall"], 0,
   "Nichtmetall-Atome nehmen Elektronen auf und werden zu Anionen, zum Beispiel Cl⁻.")
formula("Wie lautet die Formel von Aluminiumoxid (Al³⁺ und O²⁻)?", "Al₂O₃", "2 · (+3) = +6 und 3 · (−2) = −6. Die Ladungen gleichen sich aus.")
formula("Wie lautet die Formel von Magnesiumoxid (Mg²⁺ und O²⁻)?", "MgO", "+2 und −2 gleichen sich aus: ein Mg²⁺ und ein O²⁻.")
tf("Bei der Reaktion eines Metalls mit Sauerstoff gibt das Metall Elektronen ab.", True,
   "Richtig. Das Metall wird zum positiven Ion, der Sauerstoff nimmt die Elektronen auf und wird zum Oxid-Ion O²⁻.")
mc("Was ist ein Metallgitter?", ["Atomrümpfe in einem See frei beweglicher Elektronen", "Moleküle in Reihen", "Ionen in Wasser",
   "Atome ohne Elektronen"], 0, "Die frei beweglichen Elektronen erklären, warum Metalle Strom leiten und verformbar sind.")
multi("Welche Metalle sind unedel?", ["Magnesium", "Zink", "Eisen", "Gold", "Platin"], [0, 1, 2],
      "Unedle Metalle reagieren leicht mit Sauerstoff und Säuren. Gold und Platin sind edel.")

# ------------------------------------------------------------------ Metallgewinnung (+13)
more("metallgewinnung")
mc("Was ist eine Reduktion?", ["Abgabe von Sauerstoff (Elektronenaufnahme)", "Aufnahme von Sauerstoff", "Verdampfen", "Schmelzen"], 0,
   "Bei der Reduktion gibt ein Oxid Sauerstoff ab. Gleichzeitig wird ein anderer Stoff oxidiert.")
mc("Was ist eine Redoxreaktion?", ["Reduktion und Oxidation laufen gleichzeitig ab.", "Nur eine Reduktion.", "Eine Reaktion ohne Sauerstoff.",
   "Eine Neutralisation."], 0, "Ein Stoff gibt Sauerstoff (oder Elektronen) ab, ein anderer nimmt ihn auf.")
mc("Was ist ein Erz?", ["ein Gestein, aus dem man lohnend Metall gewinnen kann", "ein reines Metall", "ein Edelgas", "eine Säure"], 0,
   "Eisenerz enthält zum Beispiel Eisenoxid. Daraus gewinnt man im Hochofen Eisen.")
mc("Welches Metall wird im Hochofen gewonnen?", ["Eisen", "Aluminium", "Gold", "Natrium"], 0, "Im Hochofen wird Eisenoxid mit Koks zu Roheisen reduziert.")
mc("Was ist Stahl?", ["Eisen mit wenig Kohlenstoff, schmied- und walzbar", "reines Kupfer", "Roheisen mit viel Kohlenstoff", "ein Gestein"], 0,
   "Im Stahlwerk wird der Kohlenstoffgehalt des Roheisens gesenkt. So wird es zäh und verformbar.")
mc("Wie heißt die Reaktion, bei der Aluminium Eisenoxid reduziert und flüssiges Eisen entsteht?", ["Thermitreaktion", "Neutralisation",
   "Elektrolyse", "Fotosynthese"], 0, "Die Thermitreaktion ist so heiß, dass man damit Eisenbahnschienen verschweißt.")
tf("Rost ist ein Eisenoxid.", True, "Richtig. Eisen reagiert mit Sauerstoff und Wasser zu Rost (Eisenoxid-Hydroxid).")
mc("Warum rostet Eisen am Meer schneller?", ["Salz beschleunigt das Rosten.", "Am Meer ist es kälter.", "Die Sonne fehlt.", "Am Meer gibt es keinen Sauerstoff."], 0,
   "Salzwasser leitet besser und beschleunigt die Korrosion.")
mc("Was ist Feuerverzinken?", ["Eisen wird mit einer Schicht Zink überzogen.", "Eisen wird verbrannt.", "Eisen wird gefärbt.", "Eisen wird geschmolzen."], 0,
   "Das unedlere Zink schützt das Eisen, sogar wenn die Schicht beschädigt ist.")
cloze("Kupferoxid + Wasserstoff → Kupfer + ___", [["Wasser"]], "Wasserstoff nimmt den Sauerstoff auf und wird zu Wasser. Kupferoxid wird reduziert.")
match("Ordne die Begriffe zur Metallgewinnung zu.", [["Oxidationsmittel", "gibt Sauerstoff ab"], ["Reduktionsmittel", "nimmt Sauerstoff auf"],
      ["Erz", "Gestein mit Metallverbindungen"], ["Schlacke", "Abfallprodukt im Hochofen"]],
      "Das Reduktionsmittel wird selbst oxidiert, das Oxidationsmittel selbst reduziert. Die Schlacke schwimmt auf dem flüssigen Roheisen.")
mc("Warum ist Recycling von Aluminium sinnvoll?", ["Es spart sehr viel Energie im Vergleich zur Neugewinnung.", "Aluminium ist giftig.",
   "Aluminium gibt es in der Natur nicht.", "Recycling macht Aluminium schwerer."], 0,
   "Für recyceltes Aluminium braucht man nur etwa ein Zwanzigstel der Energie.")
mc("Welcher Stoff wird bei 2 CuO + C → 2 Cu + CO₂ oxidiert?", ["Kohlenstoff", "Kupferoxid", "Kupfer", "Kohlenstoffdioxid"], 0,
   "Kohlenstoff nimmt Sauerstoff auf und wird zu CO₂ oxidiert.")

# ------------------------------------------------------------------ Säuren (+11)
more("saeuren")
image("Tippe auf den Bereich von Zitronensaft auf der pH-Skala.", "chem_ph", "stark_sauer",
      "Zitronensaft hat etwa pH 2 bis 3. Er ist stark sauer.")
formula("Wie lautet die Formel von Salzsäure (Chlorwasserstoff)?", "HCl", "Ein Wasserstoff-Atom und ein Chlor-Atom.")
formula("Wie lautet die Formel von Schwefelsäure?", "H₂SO₄", "Schwefelsäure enthält zwei Wasserstoff-Atome und den Sulfatrest SO₄.")
mc("Welche Farbe zeigt Universalindikator in einer sauren Lösung?", ["rot bis orange", "grün", "blau bis violett", "farblos"], 0,
   "Rot zeigt sauer, grün neutral, blau basisch.")
mc("Was ist ein Indikator?", ["ein Farbstoff, der durch Farbe anzeigt, ob eine Lösung sauer oder basisch ist", "ein Messbecher",
   "eine Säure", "ein Gas"], 0, "Auch Rotkohlsaft ist ein natürlicher Indikator.")
tf("Je kleiner der pH-Wert, desto saurer ist die Lösung.", True, "Richtig. pH 1 ist stark sauer, pH 6 nur schwach sauer.")
mc("Welche Säure ist im Magensaft?", ["Salzsäure", "Zitronensäure", "Essigsäure", "Kohlensäure"], 0, "Die Magensäure (verdünnte Salzsäure) tötet Keime ab und hilft beim Verdauen von Eiweiß.")
mc("Was ist saurer Regen?", ["Regen, in dem Schwefel- und Stickoxide aus Abgasen gelöst sind", "Regen mit Zitronensaft",
   "Regen in der Wüste", "Regen mit Salz"], 0, "Saurer Regen schädigt Wälder, Gewässer und Gebäude.")
match("Ordne jeder Säure ihr Vorkommen zu.", [["Essigsäure", "Speiseessig"], ["Zitronensäure", "Zitronen"], ["Kohlensäure", "Sprudelwasser"],
      ["Salzsäure", "Magensaft"]], "Säuren begegnen uns überall im Alltag.")
mc("Welche Ionen entstehen, wenn Schwefelsäure in Wasser gelöst wird?", ["Wasserstoff-Ionen und Sulfat-Ionen", "Natrium- und Chlorid-Ionen",
   "nur Hydroxid-Ionen", "keine Ionen"], 0, "H₂SO₄ gibt H⁺-Ionen ab. Zurück bleibt das Sulfat-Ion SO₄²⁻.")
tf("Säuren können unedle Metalle wie Zink angreifen.", True, "Richtig. Dabei entsteht Wasserstoff und ein Salz.")

# ------------------------------------------------------------------ Basen (+11)
more("basen")
image("Tippe auf den Bereich von Kernseife auf der pH-Skala.", "chem_ph", "schwach_basisch", "Seifenlösungen sind schwach basisch, etwa pH 9 bis 10.")
mc("Welche Farbe zeigt Universalindikator in einer basischen Lösung?", ["blau bis violett", "rot", "grün", "gelb"], 0, "Blau zeigt basisch, grün neutral, rot sauer.")
mc("Welchen pH-Wert haben basische Lösungen?", ["über 7", "unter 7", "genau 7", "0"], 0, "pH 8 bis 14 ist basisch. Je größer der Wert, desto stärker basisch.")
formula("Wie lautet die Formel des Hydroxid-Ions?", "OH⁻", "Das Hydroxid-Ion besteht aus einem Sauerstoff- und einem Wasserstoff-Atom und ist einfach negativ geladen.",
        extra=("OH-", "OH"))
mc("Wie heißt die Lösung von Calciumhydroxid in Wasser?", ["Kalkwasser", "Natronlauge", "Salzsäure", "Essig"], 0, "Kalkwasser nutzt man zum Nachweis von CO₂.")
mc("Wie heißt die Lösung von Natriumhydroxid in Wasser?", ["Natronlauge", "Kalkwasser", "Kalilauge", "Salzwasser"], 0,
   "Natronlauge ist stark ätzend und wird zum Beispiel in Rohrreinigern verwendet.")
tf("Basische Lösungen fühlen sich seifig an, weil sie die Haut angreifen.", True,
   "Richtig. Deshalb sollte man nie mit bloßen Fingern prüfen. Schutzbrille und Handschuhe tragen.")
mc("Was entsteht, wenn Kalium mit Wasser reagiert?", ["Kalilauge und Wasserstoff", "Kaliumchlorid", "Kohlenstoffdioxid", "nur Wasser"], 0,
   "Alkalimetalle bilden mit Wasser eine Lauge und Wasserstoff. Kalium reagiert sehr heftig.")
mc("Wo kommen basische Lösungen im Haushalt vor?", ["in Rohrreinigern und Seifen", "in Zitronensaft", "in Essig", "in Cola"], 0,
   "Zitronensaft, Essig und Cola sind sauer.")
cloze("Natrium + Wasser → ___ + Wasserstoff", [["Natronlauge", "Natriumhydroxid", "Natriumhydroxidlösung"]],
      "Natrium reagiert mit Wasser zu Natronlauge (Natriumhydroxid-Lösung) und Wasserstoff.")
formula("Wie lautet die Formel von Kaliumhydroxid?", "KOH", "K⁺ und OH⁻ im Verhältnis 1 : 1.")

# ------------------------------------------------------------------ Neutralisation (+14)
more("neutralisation")
mc("Welche Teilchen reagieren bei jeder Neutralisation miteinander?", ["H⁺-Ionen und OH⁻-Ionen", "Na⁺ und Cl⁻", "Protonen und Neutronen", "Elektronen und Atome"], 0,
   "H⁺ + OH⁻ → H₂O. Dabei entsteht Wasser.")
cloze("Säure + Lauge → Salz + ___", [["Wasser"]], "Bei jeder Neutralisation entstehen ein Salz und Wasser.")
mc("Welches Salz entsteht aus Schwefelsäure und Natronlauge?", ["Natriumsulfat", "Natriumchlorid", "Calciumcarbonat", "Kaliumnitrat"], 0,
   "Natrium aus der Lauge und Sulfat aus der Schwefelsäure bilden Natriumsulfat.")
mc("Welches Salz entsteht aus Salzsäure und Kalilauge?", ["Kaliumchlorid", "Natriumchlorid", "Kaliumsulfat", "Calciumchlorid"], 0,
   "Kalium aus der Lauge und Chlorid aus der Salzsäure bilden Kaliumchlorid.")
mc("Welche Farbe zeigt Universalindikator, wenn die Lösung genau neutral ist?", ["grün", "rot", "blau", "gelb"], 0, "Grün bedeutet pH 7.")
mc("Wie heißt das Verfahren, bei dem man eine Lauge tropfenweise zu einer Säure gibt, bis sie neutral ist?", ["Titration", "Destillation", "Filtration",
   "Elektrolyse"], 0, "Bei der Titration misst man, wie viel Lauge man braucht. So bestimmt man die Konzentration der Säure.")
tf("Bei der Neutralisation steigt die Temperatur der Lösung.", True, "Richtig. Die Neutralisation ist exotherm.")
mc("Warum streut man Kalk auf saure Böden?", ["um den Boden zu neutralisieren", "um ihn saurer zu machen", "als Dünger für Stickstoff", "damit Schnee schmilzt"], 0,
   "Kalk reagiert mit den Säuren im Boden. So wird der pH-Wert für Pflanzen günstiger.")
mc("Was hilft gegen Sodbrennen (zu viel Magensäure)?", ["ein basisches Mittel, das die Säure neutralisiert", "noch mehr Säure", "Essig", "Zitronensaft"], 0,
   "Medikamente gegen Sodbrennen enthalten basische Stoffe, die einen Teil der Magensäure neutralisieren.")
mc("Was erhält man, wenn man die neutralisierte Lösung aus Salzsäure und Natronlauge eindampft?", ["Kochsalz", "Zucker", "Säure", "nichts"], 0,
   "Das Wasser verdampft, zurück bleibt Natriumchlorid (Kochsalz).")
match("Ordne die pH-Werte zu.", [["pH 2", "stark sauer"], ["pH 7", "neutral"], ["pH 13", "stark basisch"]], "pH 7 ist neutral, darunter sauer, darüber basisch.")
mc("Wie heißt die Wortgleichung der Neutralisation von Salzsäure mit Natronlauge?", ["Salzsäure + Natronlauge → Natriumchlorid + Wasser",
   "Salzsäure + Natronlauge → Natrium + Chlor", "Salzsäure + Wasser → Natronlauge", "Natriumchlorid → Salzsäure + Natronlauge"], 0,
   "Säure und Lauge reagieren zu Salz und Wasser.")
tf("Bei jeder Neutralisation einer Säure mit einer Lauge entsteht Wasser.", True,
   "Richtig. Die H⁺-Ionen der Säure und die OH⁻-Ionen der Lauge bilden zusammen Wasser.")
mc("Welche Ionen bleiben bei der Neutralisation von Schwefelsäure mit Natronlauge in der Lösung zurück?", ["Natrium- und Sulfat-Ionen",
   "Wasserstoff- und Hydroxid-Ionen", "Chlorid-Ionen", "keine Ionen"], 0, "H⁺ und OH⁻ bilden Wasser. Na⁺ und SO₄²⁻ bleiben gelöst.")

# ------------------------------------------------------------------ Salze (+12)
more("salze")
formula("Wie lautet die Formel von Natriumchlorid?", "NaCl", "Na⁺ und Cl⁻ im Verhältnis 1 : 1.")
formula("Wie lautet die Formel von Calciumchlorid (Ca²⁺ und Cl⁻)?", "CaCl₂", "Ein Ca²⁺ braucht zwei Cl⁻, damit die Ladungen ausgeglichen sind.")
formula("Wie lautet die Formel von Kaliumnitrat (K⁺ und NO₃⁻)?", "KNO₃", "K⁺ und NO₃⁻ im Verhältnis 1 : 1.")
mc("Wie heißt das Salz der Salpetersäure?", ["Nitrat", "Sulfat", "Chlorid", "Carbonat"], 0, "Salze der Salpetersäure heißen Nitrate. Sie sind wichtige Dünger.")
mc("Wie heißt das Salz der Kohlensäure?", ["Carbonat", "Nitrat", "Chlorid", "Sulfat"], 0, "Kalk ist Calciumcarbonat.")
mc("Leitet eine Kochsalzlösung den elektrischen Strom?", ["Ja, weil frei bewegliche Ionen da sind.", "Nein, Salz leitet nie.",
   "Nur wenn sie gefroren ist.", "Nur wenn sie heiß ist."], 0, "Im Salzkristall sitzen die Ionen fest. In der Lösung können sie sich bewegen und Strom leiten.")
tf("Festes Kochsalz leitet den elektrischen Strom.", False, "Falsch. Im festen Kristall sind die Ionen nicht beweglich.")
mc("Wofür nutzt man Streusalz im Winter?", ["Salzwasser gefriert erst bei tieferen Temperaturen.", "Salz macht die Straße wärmer.",
   "Salz färbt den Schnee.", "Salz verdunstet das Eis."], 0, "Salz senkt die Gefriertemperatur. Es schadet aber Pflanzen und Autos.")
mc("Woher stammt das Kalisalz, das bei Bad Salzungen und im Werratal abgebaut wird?", ["aus einem ausgetrockneten Meer vor etwa 250 Millionen Jahren",
   "aus Vulkanen", "aus Meteoriten", "aus Pflanzen"], 0,
   "Im Zechstein-Meer verdunstete Wasser, Salze lagerten sich ab. Im Werra-Kalirevier in Thüringen und Hessen wird es bis heute abgebaut.")
match("Ordne jedes Salz seinem Säurerest zu.", [["Kupfersulfat", "Sulfat"], ["Kaliumnitrat", "Nitrat"], ["Natriumchlorid", "Chlorid"],
      ["Calciumcarbonat", "Carbonat"]], "Der Name des Salzes verrät den Säurerest.")
mc("Welche Farbe hat wasserfreies Kupfersulfat, und welche nach Wasserzugabe?", ["weiß, dann blau", "blau, dann weiß", "rot, dann grün", "farblos, dann gelb"], 0,
   "Wasserfreies Kupfersulfat ist weiß. Mit Wasser wird es blau. So weist man Wasser nach.")
mc("Wie entsteht ein Salz aus einem Metall und einem Nichtmetall?", ["Das Metall gibt Elektronen an das Nichtmetall ab.",
   "Beide teilen sich Elektronen.", "Beide geben Elektronen ab.", "Es werden Neutronen getauscht."], 0,
   "Natrium gibt ein Elektron an Chlor ab. Es entstehen Na⁺ und Cl⁻, die sich anziehen.")

# ------------------------------------------------------------------ Systematik (+14)
more("systematik")
mc("Was ist ein Element?", ["ein Reinstoff, der nur aus einer Atomart besteht", "ein Gemisch", "eine Verbindung aus zwei Atomarten", "ein Molekül aus Ionen"], 0,
   "Elemente wie Eisen, Sauerstoff oder Gold lassen sich chemisch nicht weiter zerlegen.")
mc("Was ist eine chemische Verbindung?", ["ein Reinstoff aus mindestens zwei Elementen", "ein Gemisch aus zwei Stoffen", "ein einzelnes Atom",
   "eine Legierung"], 0, "Wasser (H₂O) ist eine Verbindung aus Wasserstoff und Sauerstoff.")
match("Ordne jeden Stoff seiner Teilchenart zu.", [["Eisen", "Atome im Metallgitter"], ["Wasser", "Moleküle"], ["Kochsalz", "Ionen"]],
      "Metalle bestehen aus Atomen, Molekülsubstanzen aus Molekülen, Salze aus Ionen.")
mc("Welche Bindung liegt zwischen einem Metall und einem Nichtmetall vor?", ["Ionenbindung", "Elektronenpaarbindung", "Metallbindung", "keine"], 0,
   "Zum Beispiel in Natriumchlorid: Das Metall gibt Elektronen ab, das Nichtmetall nimmt sie auf.")
mc("Welche Bindung liegt zwischen zwei Nichtmetall-Atomen vor?", ["Elektronenpaarbindung", "Ionenbindung", "Metallbindung", "Wasserstoffbrücke"], 0,
   "Nichtmetall-Atome teilen sich Elektronenpaare, zum Beispiel in Wasser oder Kohlenstoffdioxid.")
mc("Welche Stoffgruppe hat hohe Schmelztemperaturen und ist spröde?", ["Salze (Ionensubstanzen)", "Molekülsubstanzen", "Metalle", "Gase"], 0,
   "Die starken Anziehungskräfte im Ionengitter machen Salze hart und spröde mit hohen Schmelztemperaturen.")
tf("Ein Molekül besteht aus mindestens zwei Atomen, die durch Elektronenpaare verbunden sind.", True, "Richtig, zum Beispiel H₂, O₂ oder H₂O.")
mc("Was bedeutet die Zahl 2 in O₂?", ["Das Molekül besteht aus zwei Sauerstoff-Atomen.", "Es sind zwei Moleküle.", "Sauerstoff hat zwei Protonen.",
   "Es ist zweimal geladen."], 0, "Eine tiefgestellte Zahl gibt an, wie viele Atome in einem Molekül sind.")
mc("Was bedeutet 3 H₂O?", ["drei Wasser-Moleküle", "ein Molekül mit drei Wasserstoff-Atomen", "drei Sauerstoff-Atome", "Wasser mit 3 °C"], 0,
   "Die große Zahl davor (Koeffizient) gibt die Anzahl der Moleküle an.")
short("Wie viele Wasserstoff-Atome stecken in 3 H₂O?", ["6", "sechs"], "3 Moleküle mit je 2 Wasserstoff-Atomen: 3 · 2 = 6.")
match("Ordne jede Stoffgruppe einer Eigenschaft zu.", [["Metalle", "leiten Strom im festen Zustand"], ["Salze", "leiten Strom nur gelöst oder geschmolzen"],
      ["Molekülsubstanzen", "leiten meist gar nicht"]], "Die elektrische Leitfähigkeit hängt von beweglichen Ladungsträgern ab.")
mc("Welcher Stoff ist eine Molekülsubstanz?", ["Zucker", "Kochsalz", "Kupfer", "Magnesiumoxid"], 0,
   "Zucker besteht aus Molekülen. Kochsalz und Magnesiumoxid sind Ionensubstanzen, Kupfer ist ein Metall.")
tf("Bei einer chemischen Reaktion werden Atome umgruppiert, aber nicht zerstört.", True,
   "Richtig. Deshalb bleibt die Masse erhalten, und auf beiden Seiten einer Reaktionsgleichung stehen gleich viele Atome.")
mc("Wie viele Sauerstoff-Atome stehen auf der rechten Seite von 2 H₂ + O₂ → 2 H₂O?", ["2", "1", "4", "3"], 0,
   "2 H₂O enthält 2 · 1 = 2 Sauerstoff-Atome, genauso viele wie links in O₂.")


def main(out):
    pack = {"subject": "chemie", "version": 1, "title": "Chemie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Chemie Gymnasium Thüringen, Erprobungsfassung 2026/27; Vorwissen aus Mensch-Natur-Technik",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
