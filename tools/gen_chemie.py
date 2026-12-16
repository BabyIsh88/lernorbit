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


# ================================================================== Erweiterung: Klassenstufen 9 und 10
# Lehrplan Chemie Gymnasium Thüringen (Erprobungsfassung 2026/27): Der Lehrplan trennt die Klassen 9 und 10,
# deshalb steht bei den neuen Themen grade „9“ oder „10“. Die Qualifikationsphase (11/12) folgt weiter unten.


def num(q, answers, explain, hint=""):
    """Rechenaufgabe mit mehreren erlaubten Schreibweisen der Einheit (22,4 l, 22,4 Liter, 22,4 dm³)."""
    add("short", q, explain, hint, answers=list(answers), strict=True)


def formel(q, f, explain, hint="", extra=()):
    """Formel, bei der Groß- und Kleinschreibung zählt (CO ist nicht Co): H₂O und H2O zählen beide."""
    plain = f.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉⁺⁻²³", "0123456789+-23"))
    add("short", q, explain, hint, answers=list(dict.fromkeys([f, plain, *extra])), exact=True)


def word(q, answers, explain, hint=""):
    """Fachbegriff, der genau so geschrieben werden soll (Rechtschreibung zählt)."""
    add("short", q, explain, hint, answers=list(answers), exact=True)


def new_topic(tid, name, grade):
    TOPICS.append({"id": tid, "name": name, "grade": grade})
    topic(tid)


# ------------------------------------------------------------------ Kohlenstoff und Kohlenstoffoxide (Kl. 9)
new_topic("kohlenstoff", "Kohlenstoff und Kohlenstoffoxide", "9")
image("Tippe auf das Element, das in allen organischen Verbindungen vorkommt.", "chem_pse", "c",
      "Kohlenstoff (C) ist das Grundelement der organischen Chemie. Er steht in der IV. Hauptgruppe und 2. Periode.",
      "Es steht in der IV. Hauptgruppe.")
mc("Wie viele Valenzelektronen hat ein Kohlenstoff-Atom?", ["4", "2", "6", "8"], 0,
   "Kohlenstoff steht in der IV. Hauptgruppe, also hat er 4 Valenzelektronen (Elektronenverteilung 2, 4).",
   "Die Hauptgruppennummer verrät es.")
mc("Wie viele Elektronenpaarbindungen bildet ein Kohlenstoff-Atom in seinen Verbindungen meist aus?", ["4", "1", "2", "8"], 0,
   "Mit 4 Valenzelektronen kann Kohlenstoff 4 Elektronenpaarbindungen bilden und so das Oktett erreichen.",
   "Jedes Valenzelektron kann ein gemeinsames Elektronenpaar bilden.")
cloze("Kohlenstoff hat die Ordnungszahl ___ und steht in der ___. Periode.", [["6", "sechs"], ["2", "zweiten", "zwei"]],
      "6 Protonen, 6 Elektronen auf zwei Schalen (2, 4). Zwei besetzte Schalen bedeuten 2. Periode.",
      "Die Periode entspricht der Zahl der besetzten Schalen.")
mc("Was sind Modifikationen eines Elements?", ["verschiedene Erscheinungsformen desselben Elements mit unterschiedlicher Struktur",
                                               "verschiedene Elemente mit gleicher Struktur", "Verbindungen eines Elements mit Sauerstoff",
                                               "Isotope mit gleicher Neutronenzahl"], 0,
   "Diamant und Graphit bestehen beide nur aus Kohlenstoff-Atomen. Die Atome sind aber verschieden angeordnet.",
   "Denk an Diamant und Graphit.")
match("Ordne jeder Eigenschaft die passende Modifikation des Kohlenstoffs zu.",
      [["härtester natürlicher Stoff", "Diamant"], ["leitet den elektrischen Strom", "Graphit"],
       ["kugelförmige Moleküle aus 60 Atomen", "Fulleren"]],
      "Diamant ist sehr hart, Graphit leitet und ist weich, Fullerene sind fußballförmige Moleküle wie C₆₀.",
      "Bleistiftminen enthalten Graphit.")
mc("Warum ist Diamant so hart?", ["Jedes C-Atom ist fest mit vier anderen C-Atomen in einem räumlichen Gitter verbunden.",
                                  "Diamant enthält viel Eisen.", "Zwischen den Atomen liegen frei bewegliche Elektronen.",
                                  "Diamant besteht aus Molekülen, die sich kaum anziehen."], 0,
   "Im Diamantgitter ist jedes Atom über vier starke Elektronenpaarbindungen in alle Raumrichtungen gebunden (Tetraeder).",
   "Wie viele Bindungen hat jedes C-Atom im Diamant?")
mc("Warum leitet Graphit den elektrischen Strom?", ["Jedes C-Atom ist nur an drei Nachbarn gebunden, ein Elektron ist frei beweglich.",
                                                    "Graphit enthält Metall-Ionen.", "Graphit ist ein Salz.",
                                                    "Graphit ist flüssig."], 0,
   "In den Schichten des Graphits bleibt je Atom ein Elektron übrig. Diese Elektronen sind innerhalb der Schichten beweglich.",
   "Vier Valenzelektronen, aber nur drei Bindungen.")
mc("Warum schreibt eine Bleistiftmine auf Papier?", ["Die Graphitschichten sind nur schwach verbunden und gleiten leicht ab.",
                                                     "Die Mine enthält Blei, das abfärbt.", "Graphit schmilzt beim Schreiben.",
                                                     "Das Papier reagiert mit dem Graphit."], 0,
   "Zwischen den Schichten wirken nur schwache Kräfte. Beim Schreiben bleiben dünne Schichten am Papier haften. Blei ist nicht enthalten.",
   "Graphit ist aus Schichten aufgebaut.")
multi("Wofür verwendet man Graphit?", ["Bleistiftminen", "Elektroden", "Schmiermittel", "Bohrkronen für hartes Gestein"], [0, 1, 2],
      "Graphit ist weich, leitfähig und gleitfähig. Für Bohrkronen braucht man den harten Diamant.",
      "Weich und leitfähig")
multi("Wofür verwendet man Diamant?", ["Schmuck", "Bohr- und Schneidwerkzeuge", "Glasschneider", "Batterie-Elektroden"], [0, 1, 2],
      "Diamant ist sehr hart und funkelt. Für Elektroden braucht man einen Leiter wie Graphit.", "Hart, aber kein Leiter")
tf("Diamant und Graphit bestehen aus demselben Element.", True,
   "Richtig. Beide bestehen nur aus Kohlenstoff-Atomen. Verbrennt man sie, entsteht jeweils nur Kohlenstoffdioxid.")
tf("Diamant leitet den elektrischen Strom gut.", False,
   "Falsch. Im Diamant sind alle vier Valenzelektronen in Bindungen fest. Es gibt keine beweglichen Elektronen.",
   "Gibt es im Diamant frei bewegliche Elektronen?")
mc("Was entsteht, wenn man einen Diamanten in reinem Sauerstoff stark erhitzt?", ["Kohlenstoffdioxid", "Wasser", "Graphitpulver und Wasser",
                                                                                  "gar nichts, Diamant ist unbrennbar"], 0,
   "Diamant ist reiner Kohlenstoff und verbrennt bei hoher Temperatur zu Kohlenstoffdioxid. Das zeigte schon Lavoisier im 18. Jahrhundert.",
   "Woraus besteht Diamant?")
formel("Gib die Summenformel des Gases an, das Kalkwasser trübt.", "CO₂", "Kohlenstoffdioxid trübt Kalkwasser. Formel: ein Kohlenstoff-Atom und zwei Sauerstoff-Atome.", "di = zwei")
formel("Wie lautet die Formel von Kohlenstoffmonooxid?", "CO", "Ein Kohlenstoff-Atom und ein Sauerstoff-Atom. „mono“ heißt eins. "
       "Achtung: Co (mit kleinem o) ist das Metall Cobalt.", "mono = eins")
mc("Welche Valenzstrichformel hat das Kohlenstoffdioxid-Molekül?", ["O=C=O", "O–C–O", "C=O=O", "O≡C–O"], 0,
   "Das C-Atom bildet zu jedem O-Atom eine Doppelbindung. So haben alle drei Atome ein Oktett.",
   "Kohlenstoff bildet vier Bindungen, Sauerstoff zwei.")
mc("Welche Form hat das Kohlenstoffdioxid-Molekül?", ["linear (gestreckt)", "gewinkelt wie Wasser", "pyramidenförmig", "ringförmig"], 0,
   "Die beiden Doppelbindungen stoßen sich ab und liegen sich genau gegenüber. Der Winkel beträgt 180°.",
   "O=C=O liegt auf einer Linie.")
mc("Die C=O-Bindungen sind polar. Warum ist das CO₂-Molekül trotzdem kein Dipol?",
   ["Das Molekül ist linear gebaut, die Ladungsschwerpunkte fallen zusammen.", "Kohlenstoff und Sauerstoff sind gleich elektronegativ.",
    "CO₂ ist ein Gas.", "CO₂ enthält keine Elektronen."], 0,
   "Beide O-Atome ziehen gleich stark in entgegengesetzte Richtungen. Die Wirkungen heben sich auf, das Molekül ist nach außen unpolar.",
   "Denk an zwei gleich starke Mannschaften beim Tauziehen.")
tf("Die Bindungen im CO₂-Molekül sind polare Elektronenpaarbindungen.", True,
   "Richtig. Sauerstoff ist elektronegativer als Kohlenstoff und zieht die Bindungselektronen stärker an. Das C-Atom ist positiv teilgeladen (δ+).",
   "Vergleiche die Elektronegativität von C und O.")
mc("Mit welchem Nachweis erkennt man Kohlenstoffdioxid?", ["Kalkwasser (Calciumhydroxid-Lösung) trübt sich milchig.", "Die Knallgasprobe knallt.",
                                            "Ein glimmender Span flammt auf.", "Wasserfreies Kupfersulfat wird blau."], 0,
   "Es entsteht schwer lösliches Calciumcarbonat, das die Lösung milchig trübt. Knallgasprobe: Wasserstoff, Glimmspan: Sauerstoff, Kupfersulfat: Wasser.",
   "Calciumhydroxid-Lösung hat noch einen anderen Namen.")
cloze("Kohlenstoffdioxid + Calciumhydroxid → ___ + Wasser", [["Calciumcarbonat", "Kalk", "Kalziumcarbonat", "Calciumkarbonat"]],
      "Das Calciumcarbonat (Kalk) ist in Wasser schwer löslich und fällt als weiße Trübung aus.", "Ein Salz der Kohlensäure")
formel("Gib die Verhältnisformel von Kalk (Calciumcarbonat, aus Ca²⁺ und CO₃²⁻) an.", "CaCO₃",
       "Ein Ca²⁺ und ein CO₃²⁻ gleichen sich aus. Calciumcarbonat kennt man als Kalkstein, Marmor und Kreide.",
       "Ladungen +2 und −2")
match("Ordne die Eigenschaften dem richtigen Gas zu.",
      [["sehr giftig, bindet an den roten Blutfarbstoff", "Kohlenstoffmonooxid"], ["trübt Kalkwasser", "Kohlenstoffdioxid"]],
      "Beide Gase sind farb- und geruchlos. CO ist brennbar und sehr giftig, CO₂ ist nicht brennbar und erstickt Flammen.",
      "Welches Gas entsteht bei der Atmung?")
multi("Welche Aussagen treffen auf Kohlenstoffmonooxid zu?", ["farblos und geruchlos", "sehr giftig", "brennbar", "trübt Kalkwasser"],
      [0, 1, 2], "Kohlenstoffmonooxid verbrennt mit blauer Flamme zu CO₂. Kalkwasser trübt erst das Kohlenstoffdioxid.",
      "Drei Aussagen stimmen.")
multi("Welche Aussagen treffen auf Kohlenstoffdioxid zu?", ["nicht brennbar", "dichter als Luft", "löst sich in Wasser", "sehr giftig schon in Spuren"],
      [0, 1, 2], "CO₂ ist nicht giftig wie CO, in hoher Konzentration verdrängt es aber den Sauerstoff und wirkt erstickend.",
      "Drei Aussagen stimmen.")
mc("Wann entsteht bei einer Verbrennung vor allem Kohlenstoffmonooxid?", ["wenn zu wenig Sauerstoff vorhanden ist", "wenn sehr viel Sauerstoff da ist",
                                                                         "nur unter Wasser", "nur bei Metallen"], 0,
   "Bei Sauerstoffmangel verbrennt Kohlenstoff unvollständig. Deshalb sind schlecht belüftete Öfen und Holzkohlegrills in Innenräumen lebensgefährlich.",
   "unvollständige Verbrennung")
match("Ordne die Reaktionsgleichung zu.", [["C + O₂ → CO₂", "vollständige Verbrennung"], ["2 C + O₂ → 2 CO", "unvollständige Verbrennung"]],
      "Bei der vollständigen Verbrennung reicht der Sauerstoff, jedes C-Atom bekommt zwei O-Atome.", "Wo reicht der Sauerstoff?")
mc("Warum ist Kohlenstoffmonooxid so gefährlich?", ["Es bindet viel fester an den roten Blutfarbstoff als Sauerstoff und blockiert den Sauerstofftransport.",
                                                    "Es riecht stark und reizt die Augen.", "Es ist radioaktiv.", "Es löst Knochen auf."], 0,
   "Man bemerkt es nicht, weil es farb- und geruchlos ist. CO-Melder warnen rechtzeitig.", "Es geht um den Transport im Blut.")
mc("Welches Gerät warnt in Wohnungen mit Gasthermen oder Kaminöfen vor einer Vergiftung?", ["ein CO-Melder", "ein Thermometer", "ein Hygrometer",
                                                                                           "ein Barometer"], 0,
   "CO-Melder messen Kohlenstoffmonooxid. Rauchmelder reagieren auf Rauch, aber nicht zuverlässig auf CO.", "Das giftige Gas heißt CO.")
cloze("Kohlenstoffmonooxid verbrennt mit blauer Flamme: 2 CO + O₂ → 2 ___", [["CO2", "CO₂", "Kohlenstoffdioxid"]],
      "CO kann noch ein Sauerstoff-Atom aufnehmen. Darum ist es brennbar.", "Das Produkt einer vollständigen Verbrennung")
mc("Was ist Trockeneis?", ["festes Kohlenstoffdioxid", "gefrorenes Wasser ohne Luft", "festes Kohlenstoffmonooxid", "gefrorener Stickstoff"], 0,
   "Festes CO₂ sublimiert bei etwa −78 °C direkt zu Gas, ohne flüssig zu werden. Deshalb heißt es Trockeneis.",
   "Es wird beim Erwärmen nicht nass.")
mc("Warum kann man mit Kohlenstoffdioxid Brände löschen?", ["Es brennt nicht, ist dichter als Luft und verdrängt den Sauerstoff.",
                                                           "Es kühlt nur durch Wasser.", "Es reagiert mit dem Feuer zu Wasser.",
                                                           "Es ist leichter als Luft und bläst die Flamme aus."], 0,
   "CO₂ legt sich wie eine Decke über den Brand. Ohne Sauerstoff erlischt das Feuer.", "Was braucht ein Feuer zum Brennen?")
tf("Kohlenstoffdioxid sammelt sich in Gärkellern und Höhlen am Boden.", True,
   "Richtig. CO₂ ist dichter als Luft. Deshalb ist es in Gärkellern gefährlich, man prüfte früher mit einer Kerze.",
   "Ist CO₂ schwerer oder leichter als Luft?")
mc("Welche Säure entsteht, wenn sich Kohlenstoffdioxid in Wasser löst?", ["Kohlensäure", "Salzsäure", "Essigsäure", "Schwefelsäure"], 0,
   "CO₂ + H₂O ⇌ H₂CO₃. Ein kleiner Teil des gelösten CO₂ bildet Kohlensäure, darum ist Sprudelwasser schwach sauer.", "Sprudelwasser")
order("Ordne die Schritte des Kohlenstoffdioxid-Nachweises.",
      ["Kalkwasser in ein Reagenzglas füllen", "das zu prüfende Gas einleiten", "beobachten, ob sich die Lösung milchig trübt",
       "Trübung zeigt: Das Gas enthielt Kohlenstoffdioxid."],
      "Die Trübung entsteht durch ausfallendes Calciumcarbonat.", "Erst vorbereiten, dann einleiten, dann beobachten")
mc("Wie lautet die Wortgleichung der Fotosynthese?", ["Kohlenstoffdioxid + Wasser → Traubenzucker + Sauerstoff",
                                                      "Traubenzucker + Sauerstoff → Kohlenstoffdioxid + Wasser",
                                                      "Sauerstoff + Wasser → Kohlenstoffdioxid", "Kohlenstoff + Wasser → Zucker"], 0,
   "Pflanzen nehmen CO₂ auf und bilden mit Lichtenergie Traubenzucker. Die Zellatmung läuft umgekehrt.",
   "Pflanzen nehmen CO₂ auf und geben Sauerstoff ab.")
tf("Bei der Zellatmung von Mensch und Tier wird Kohlenstoffdioxid abgegeben.", True,
   "Richtig. Traubenzucker wird mit Sauerstoff zu CO₂ und Wasser umgesetzt. Die ausgeatmete Luft enthält etwa 4 % CO₂.",
   "Was trübt Kalkwasser, wenn man mit einem Strohhalm hineinpustet?")
mc("Welchen Anteil hat Kohlenstoffdioxid heute ungefähr an der Luft?", ["etwa 0,04 %", "etwa 21 %", "etwa 78 %", "etwa 4 %"], 0,
   "Der Anteil ist klein, aber seit der Industrialisierung von etwa 0,028 % auf über 0,04 % gestiegen. 21 % ist Sauerstoff, 78 % Stickstoff.",
   "Es ist nur ein winziger Anteil.")
mc("Warum nennt man Kohlenstoffdioxid ein Treibhausgas?", ["Es hält einen Teil der Wärmestrahlung der Erde in der Atmosphäre zurück.",
                                                          "Es wird nur in Gewächshäusern gebildet.", "Es zerstört die Ozonschicht.",
                                                          "Es färbt den Himmel blau."], 0,
   "CO₂ nimmt Wärmestrahlung (Infrarot) auf und gibt sie zum Teil zur Erde zurück. Mehr CO₂ verstärkt diesen Treibhauseffekt.",
   "Es geht um Wärmestrahlung.")
multi("Welche Maßnahmen verringern den Ausstoß von Kohlenstoffdioxid?", ["Strom aus Wind und Sonne nutzen", "Energie sparen und gut dämmen",
                                                                       "Bus, Bahn oder Fahrrad statt Auto nutzen", "mehr Kohle verbrennen"],
      [0, 1, 2], "Beim Verbrennen von Kohle, Erdöl und Erdgas entsteht CO₂. Wälder und Moore binden dagegen CO₂.",
      "Was vermeidet das Verbrennen fossiler Brennstoffe?")
mc("Welcher Vorgang entzieht der Atmosphäre Kohlenstoffdioxid?", ["Fotosynthese der Pflanzen", "Verbrennung von Erdgas", "Atmung der Tiere",
                                                                 "Brandrodung von Wäldern"], 0,
   "Pflanzen bauen CO₂ in Zucker ein. Verbrennung, Atmung und Brandrodung setzen CO₂ frei.", "Was machen grüne Pflanzen im Licht?")
tf("Beim Verbrennen von Holz entsteht kein Kohlenstoffdioxid.", False,
   "Falsch. Holz enthält Kohlenstoff und verbrennt zu CO₂ und Wasser. Der Baum hat dieses CO₂ aber vorher beim Wachsen aufgenommen.",
   "Woraus besteht Holz zu einem großen Teil?")
match("Ordne die Stoffe zu.", [["Kalkstein und Marmor", "Calciumcarbonat"], ["Sprudel", "Kohlensäure"], ["Holzkohle und Ruß", "Kohlenstoff"],
                               ["Erdgas", "Methan"]],
      "Kohlenstoff kommt elementar und in vielen Verbindungen vor.", "Kalk ist ein Carbonat.")
mc("Was entsteht, wenn man Salzsäure auf Kalkstein tropft?", ["Es schäumt, weil Kohlenstoffdioxid entsteht.", "Es entsteht Wasserstoff.",
                                                              "Es entsteht Sauerstoff.", "Es passiert nichts."], 0,
   "Säuren setzen aus Carbonaten Kohlenstoffdioxid frei. So erkennt man Kalk im Gestein.", "Carbonate und Säuren")
calc("Wie groß ist die molare Masse von Kohlenstoffmonooxid (CO)? C = 12 g/mol, O = 16 g/mol.", "28 g/mol", "M(CO) = 12 + 16 = 28 g/mol.",
     "Addiere die Atommassen.")
calc("Wie groß ist die molare Masse von Calciumcarbonat (CaCO₃)? Ca = 40 g/mol, C = 12 g/mol, O = 16 g/mol.", "100 g/mol",
     "M(CaCO₃) = 40 + 12 + 3 · 16 = 100 g/mol.", "Drei Sauerstoff-Atome")
mc("Welche Aussage über Kohlenstoff in der Natur stimmt?", ["Kohlenstoff wandert in einem Kreislauf zwischen Luft, Lebewesen, Meer und Gestein.",
                                                           "Kohlenstoff kommt nur in Diamanten vor.", "Kohlenstoff verschwindet beim Verbrennen.",
                                                           "Kohlenstoff gibt es nur in der Luft."], 0,
   "Im Kohlenstoffkreislauf geht kein Kohlenstoff verloren. Er wechselt nur zwischen verschiedenen Verbindungen und Speichern.",
   "Atome gehen bei Reaktionen nicht verloren.")
word("Wie heißt die Erscheinungsform des Kohlenstoffs, aus der Bleistiftminen bestehen?", ["Graphit", "Grafit"],
     "Graphit (auch Grafit) ist weich, grau-schwarz und leitet Strom.", "Es beginnt mit G.")
word("Wie heißt der Fachbegriff für verschiedene Erscheinungsformen desselben Elements, zum Beispiel Diamant und Graphit?",
     ["Modifikationen", "Modifikation"], "Modifikationen unterscheiden sich in der Anordnung der Atome, nicht im Element.",
     "Es beginnt mit M.")
mc("Lea pustet mit einem Strohhalm in Kalkwasser. Was beobachtet sie?", ["Das Kalkwasser wird milchig trüb.", "Das Kalkwasser färbt sich blau.",
                                                                         "Das Kalkwasser beginnt zu brennen.", "Es passiert nichts."], 0,
   "Ausgeatmete Luft enthält etwa 4 % Kohlenstoffdioxid. Das reicht für die Trübung.", "Ausgeatmete Luft enthält ein bestimmtes Gas.")
free("Erkläre mit dem Bau von Diamant und Graphit, warum Graphit weich ist und Strom leitet, Diamant dagegen hart ist und nicht leitet.",
     "Im Diamant ist jedes C-Atom über vier Elektronenpaarbindungen mit vier Nachbarn in einem räumlichen Gitter verbunden. Das macht ihn sehr "
     "hart, und alle Valenzelektronen sind fest in Bindungen, daher leitet er nicht. Im Graphit ist jedes C-Atom nur mit drei Nachbarn in "
     "Schichten verbunden. Das vierte Elektron ist beweglich und leitet den Strom. Die Schichten halten nur schwach zusammen und gleiten "
     "leicht aufeinander, darum ist Graphit weich.",
     ["Diamant: vier Bindungen je Atom, räumliches Gitter", "Graphit: drei Bindungen, Schichten", "bewegliche Elektronen im Graphit",
      "schwacher Zusammenhalt der Schichten"])


# ------------------------------------------------------------------ Molares Volumen und Stöchiometrie (Kl. 9)
def L(x):
    return [f"{x} l", f"{x} Liter", f"{x} dm³", f"{x} L"]


def G(x):
    return [f"{x} g", f"{x} Gramm"]


VM = "Rechne mit Vm = 22,4 l/mol (Normbedingungen)."
new_topic("stoechiometrie", "Molares Volumen und stöchiometrisches Rechnen", "9")
mc("Was gibt das molare Volumen Vm an?", ["das Volumen, das 1 mol eines Gases einnimmt", "die Masse von 1 mol eines Stoffes",
                                         "das Volumen eines einzelnen Moleküls", "die Anzahl der Teilchen in 1 Liter"], 0,
   "Das molare Volumen hat die Einheit l/mol. Es gilt für Gase bei festgelegtem Druck und festgelegter Temperatur.",
   "Molar heißt: bezogen auf 1 mol.")
mc("Wie groß ist das molare Volumen eines Gases bei Normbedingungen (0 °C, 1013 hPa)?", ["22,4 l/mol", "1 l/mol", "18 g/mol", "6 · 10²³ l/mol"], 0,
   "Bei Normbedingungen nimmt 1 mol jedes Gases etwa 22,4 Liter ein. Das ist ungefähr der Inhalt von zwei großen Wassereimern.",
   "Eine Zahl zwischen 20 und 25")
mc("Was sind Normbedingungen?", ["0 °C und 1013 hPa", "20 °C und 1000 hPa", "100 °C und 1013 hPa", "25 °C und 2000 hPa"], 0,
   "Bei 0 °C und normalem Luftdruck (1013 hPa) gilt Vm = 22,4 l/mol. Bei 25 °C ist es etwas mehr, rund 24,5 l/mol.",
   "Der Gefrierpunkt des Wassers spielt eine Rolle.")
tf("Bei gleicher Temperatur und gleichem Druck nimmt 1 mol Wasserstoff etwa dasselbe Volumen ein wie 1 mol Kohlenstoffdioxid.", True,
   "Richtig. Das Volumen eines Gases hängt von der Teilchenzahl ab, kaum von der Art der Teilchen. Die Abstände zwischen den Teilchen sind riesig.",
   "Im Gas sind die Teilchen weit voneinander entfernt.")
tf("1 mol Wasserstoff und 1 mol Kohlenstoffdioxid haben dieselbe Masse.", False,
   "Falsch. 1 mol H₂ wiegt 2 g, 1 mol CO₂ aber 44 g. Gleich ist nur die Teilchenzahl und bei Gasen das Volumen.",
   "Vergleiche die molaren Massen.")
mc("Nach welchem Forscher ist das Gesetz benannt, dass gleiche Gasvolumina bei gleichen Bedingungen gleich viele Teilchen enthalten?",
   ["Amedeo Avogadro", "Marie Curie", "Isaac Newton", "Dmitri Mendelejew"], 0,
   "Avogadro stellte das Gesetz 1811 auf. Nach ihm ist auch die Avogadro-Konstante (etwa 6,022 · 10²³ Teilchen je mol) benannt.",
   "Die Teilchenzahl je mol trägt auch seinen Namen.")
cloze("Für Gase gilt: Stoffmenge n = Volumen V geteilt durch ___.", [["Vm", "V m", "molares Volumen", "das molare Volumen"]],
      "n = V : Vm. Umgekehrt gilt V = n · Vm.", "Das Volumen von 1 mol")
match("Ordne jeder Größe ihre Einheit zu.", [["Stoffmenge n", "mol"], ["molare Masse M", "g/mol"], ["molares Volumen Vm", "l/mol"],
                                             ["Masse m", "g"]],
      "Aus den Einheiten kann man die Rechenwege ablesen, zum Beispiel g : g/mol = mol.", "Molar heißt „je mol“.")
match("Was berechnet man mit welcher Formel?", [["n = m : M", "Stoffmenge aus der Masse"], ["V = n · Vm", "Gasvolumen aus der Stoffmenge"],
                                                ["m = n · M", "Masse aus der Stoffmenge"], ["n = V : Vm", "Stoffmenge aus dem Gasvolumen"]],
      "Die Stoffmenge n ist immer die Brücke zwischen Masse und Volumen.", "Achte darauf, welche Größe links steht.")
num("Welches Volumen nehmen 2 mol Sauerstoff bei Normbedingungen ein? " + VM, L("44,8"),
    "V = n · Vm = 2 mol · 22,4 l/mol = 44,8 l.", "V = n · Vm")
num("Welches Volumen nehmen 0,5 mol Wasserstoff bei Normbedingungen ein? " + VM, L("11,2"),
    "V = 0,5 mol · 22,4 l/mol = 11,2 l.", "V = n · Vm")
num("Welche Stoffmenge sind 11,2 l Kohlenstoffdioxid bei Normbedingungen? " + VM, ["0,5 mol"],
    "n = V : Vm = 11,2 l : 22,4 l/mol = 0,5 mol.", "n = V : Vm")
num("Welche Stoffmenge sind 67,2 l Stickstoff bei Normbedingungen? " + VM, ["3 mol"],
    "n = 67,2 l : 22,4 l/mol = 3 mol.", "n = V : Vm")
num("Welche Stoffmenge sind 5,6 l Methan bei Normbedingungen? " + VM, ["0,25 mol"],
    "n = 5,6 l : 22,4 l/mol = 0,25 mol.", "n = V : Vm")
num("Welche Masse haben 22,4 l Kohlenstoffdioxid bei Normbedingungen? M(CO₂) = 44 g/mol. " + VM, G("44"),
    "22,4 l sind genau 1 mol. m = n · M = 1 mol · 44 g/mol = 44 g.", "Erst die Stoffmenge, dann die Masse")
num("Welche Masse haben 11,2 l Sauerstoff (O₂) bei Normbedingungen? M(O₂) = 32 g/mol. " + VM, G("16"),
    "n = 11,2 l : 22,4 l/mol = 0,5 mol. m = 0,5 mol · 32 g/mol = 16 g.", "Erst n = V : Vm")
num("Welches Volumen haben 8 g Wasserstoff (H₂) bei Normbedingungen? M(H₂) = 2 g/mol. " + VM, L("89,6"),
    "n = 8 g : 2 g/mol = 4 mol. V = 4 mol · 22,4 l/mol = 89,6 l.", "Erst n = m : M, dann V = n · Vm")
num("Welches Volumen haben 64 g Sauerstoff (O₂) bei Normbedingungen? M(O₂) = 32 g/mol. " + VM, L("44,8"),
    "n = 64 g : 32 g/mol = 2 mol. V = 2 mol · 22,4 l/mol = 44,8 l.", "Erst n = m : M")
mc("Welches dieser Gase hat bei Normbedingungen die größte Dichte?", ["Kohlenstoffdioxid (M = 44 g/mol)", "Wasserstoff (M = 2 g/mol)",
                                                                     "Methan (M = 16 g/mol)", "Stickstoff (M = 28 g/mol)"], 0,
   "Gleich große Volumina enthalten gleich viele Teilchen. Das Gas mit der größten molaren Masse ist also am schwersten.",
   "Gleiches Volumen, gleiche Teilchenzahl")
mc("Was bedeutet die Gleichung 2 H₂ + O₂ → 2 H₂O mengenmäßig?", ["2 mol Wasserstoff reagieren mit 1 mol Sauerstoff zu 2 mol Wasser.",
                                                                 "2 g Wasserstoff reagieren mit 1 g Sauerstoff zu 2 g Wasser.",
                                                                 "2 Liter Wasser entstehen aus 1 Liter Sauerstoff.",
                                                                 "Wasserstoff und Sauerstoff reagieren im Massenverhältnis 1 : 1."], 0,
   "Die Koeffizienten geben das Verhältnis der Teilchenzahlen und damit der Stoffmengen an, nicht der Massen.",
   "Die Zahlen vor den Formeln zählen Teilchen.")
num("Nach 2 H₂ + O₂ → 2 H₂O: Wie viel Liter Sauerstoff braucht man für 2 Liter Wasserstoff (gleiche Bedingungen)?", L("1"),
    "Bei Gasen entspricht das Volumenverhältnis dem Stoffmengenverhältnis: 2 : 1. Also 1 Liter Sauerstoff.",
    "Volumenverhältnis = Verhältnis der Koeffizienten")
cloze("In der Gleichung 2 Mg + O₂ → 2 MgO gilt n(Mg) : n(O₂) = ___ : ___.", [["2", "zwei"], ["1", "eins"]],
      "Das Stoffmengenverhältnis liest man an den Koeffizienten ab. Eine fehlende Zahl bedeutet 1.", "Vor O₂ steht keine Zahl.")
mc("Warum entspricht bei Gasen das Volumenverhältnis dem Verhältnis der Koeffizienten?",
   ["Gleiche Volumina enthalten bei gleichen Bedingungen gleich viele Teilchen.", "Alle Gase haben dieselbe Masse.",
    "Gase haben keine Teilchen.", "Weil Gase immer 1 Liter einnehmen."], 0,
   "Nach Avogadro ist das Volumen eines Gases proportional zu seiner Stoffmenge.", "Avogadro")
num("Kohlenstoff verbrennt vollständig: C + O₂ → CO₂. Wie viel Liter CO₂ entstehen bei Normbedingungen aus 12 g Kohlenstoff? "
    "M(C) = 12 g/mol. " + VM, L("22,4"), "n(C) = 12 g : 12 g/mol = 1 mol. Daraus entsteht 1 mol CO₂, also 22,4 l.",
    "1 mol C ergibt 1 mol CO₂.")
num("C + O₂ → CO₂. Welche Masse Kohlenstoffdioxid entsteht aus 6 g Kohlenstoff? M(C) = 12 g/mol, M(CO₂) = 44 g/mol.", G("22"),
    "n(C) = 6 g : 12 g/mol = 0,5 mol. n(CO₂) = 0,5 mol. m = 0,5 mol · 44 g/mol = 22 g.", "Rechne über die Stoffmenge.")
num("C + O₂ → CO₂. Welche Masse Kohlenstoffdioxid entsteht aus 24 g Kohlenstoff? M(C) = 12 g/mol, M(CO₂) = 44 g/mol.", G("88"),
    "n(C) = 2 mol, also n(CO₂) = 2 mol und m = 2 mol · 44 g/mol = 88 g.", "24 g sind 2 mol Kohlenstoff.")
num("2 Mg + O₂ → 2 MgO. Welche Masse Magnesiumoxid entsteht aus 48 g Magnesium? M(Mg) = 24 g/mol, M(MgO) = 40 g/mol.", G("80"),
    "n(Mg) = 48 g : 24 g/mol = 2 mol. Verhältnis 2 : 2, also n(MgO) = 2 mol und m = 80 g.", "n(Mg) : n(MgO) = 2 : 2")
num("2 Mg + O₂ → 2 MgO. Welche Masse Magnesiumoxid entsteht aus 12 g Magnesium? M(Mg) = 24 g/mol, M(MgO) = 40 g/mol.", G("20"),
    "n(Mg) = 0,5 mol, n(MgO) = 0,5 mol, m = 0,5 mol · 40 g/mol = 20 g.", "Erst die Stoffmenge an Magnesium")
num("2 Mg + O₂ → 2 MgO. Wie viel Liter Sauerstoff braucht man bei Normbedingungen für 48 g Magnesium? M(Mg) = 24 g/mol. " + VM, L("22,4"),
    "n(Mg) = 2 mol. Nach der Gleichung braucht man halb so viel O₂, also 1 mol = 22,4 l.", "n(Mg) : n(O₂) = 2 : 1")
num("2 H₂ + O₂ → 2 H₂O. Welche Masse Wasser entsteht aus 4 g Wasserstoff? M(H₂) = 2 g/mol, M(H₂O) = 18 g/mol.", G("36"),
    "n(H₂) = 4 g : 2 g/mol = 2 mol. Daraus entstehen 2 mol Wasser, also 2 · 18 g = 36 g.", "n(H₂) : n(H₂O) = 1 : 1")
num("2 H₂ + O₂ → 2 H₂O. Wie viel Gramm Wasserstoff braucht man für 9 g Wasser? M(H₂) = 2 g/mol, M(H₂O) = 18 g/mol.", G("1"),
    "n(H₂O) = 9 g : 18 g/mol = 0,5 mol. Man braucht ebenso 0,5 mol H₂, also 0,5 mol · 2 g/mol = 1 g.", "Rückwärts rechnen: erst n(H₂O)")
num("Kalk reagiert mit Salzsäure: CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂. Wie viel Liter CO₂ entstehen bei Normbedingungen aus 10 g Kalk? "
    "M(CaCO₃) = 100 g/mol. " + VM, L("2,24"), "n(CaCO₃) = 10 g : 100 g/mol = 0,1 mol. Es entsteht 0,1 mol CO₂, also 0,1 · 22,4 l = 2,24 l.",
    "n(CaCO₃) : n(CO₂) = 1 : 1")
num("CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂. Wie viel Liter CO₂ entstehen bei Normbedingungen aus 50 g Calciumcarbonat? "
    "M(CaCO₃) = 100 g/mol. " + VM, L("11,2"), "n = 50 g : 100 g/mol = 0,5 mol CaCO₃ ergibt 0,5 mol CO₂ = 11,2 l.", "Erst die Stoffmenge an Kalk")
num("Methan verbrennt: CH₄ + 2 O₂ → CO₂ + 2 H₂O. Welche Masse CO₂ entsteht aus 16 g Methan? M(CH₄) = 16 g/mol, M(CO₂) = 44 g/mol.", G("44"),
    "16 g Methan sind 1 mol. Daraus entsteht 1 mol CO₂ mit 44 g.", "1 mol CH₄ ergibt 1 mol CO₂.")
num("CH₄ + 2 O₂ → CO₂ + 2 H₂O. Wie viel Liter Sauerstoff braucht man für 1 Liter Methan (gleiche Bedingungen)?", L("2"),
    "Das Volumenverhältnis entspricht den Koeffizienten: 1 : 2. Für 1 l Methan braucht man 2 l Sauerstoff.", "Lies die Koeffizienten ab.")
num("Propan verbrennt: C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O. Wie viel Liter CO₂ entstehen bei Normbedingungen aus 1 mol Propan? " + VM, L("67,2"),
    "Aus 1 mol Propan entstehen 3 mol CO₂: 3 · 22,4 l = 67,2 l.", "n(C₃H₈) : n(CO₂) = 1 : 3")
num("Zink reagiert mit Salzsäure: Zn + 2 HCl → ZnCl₂ + H₂. Wie viel Liter Wasserstoff entstehen bei Normbedingungen aus 13 g Zink? "
    "M(Zn) = 65 g/mol. " + VM, L("4,48"), "n(Zn) = 13 g : 65 g/mol = 0,2 mol. Es entstehen 0,2 mol H₂, also 0,2 · 22,4 l = 4,48 l.",
    "n(Zn) : n(H₂) = 1 : 1")
num("Eisen reagiert mit Schwefel: Fe + S → FeS. Welche Masse Eisensulfid entsteht aus 28 g Eisen? M(Fe) = 56 g/mol, M(FeS) = 88 g/mol.", G("44"),
    "n(Fe) = 28 g : 56 g/mol = 0,5 mol. Daraus entstehen 0,5 mol FeS, also 0,5 · 88 g = 44 g.", "Erst n(Fe)")
num("2 Cu + O₂ → 2 CuO. Welche Masse Kupferoxid entsteht aus 6,35 g Kupfer? M(Cu) = 63,5 g/mol, M(CuO) = 79,5 g/mol.", G("7,95"),
    "n(Cu) = 6,35 g : 63,5 g/mol = 0,1 mol, also 0,1 mol CuO mit 0,1 · 79,5 g = 7,95 g.", "Kupfer und Kupferoxid stehen im Verhältnis 2 : 2.")
num("Ammoniak-Synthese: N₂ + 3 H₂ → 2 NH₃. Wie viel Liter Ammoniak entstehen bei Normbedingungen aus 6 g Wasserstoff? "
    "M(H₂) = 2 g/mol. " + VM, L("44,8"), "n(H₂) = 3 mol. Aus 3 mol H₂ entstehen 2 mol NH₃, also 2 · 22,4 l = 44,8 l.", "n(H₂) : n(NH₃) = 3 : 2")
num("2 CO + O₂ → 2 CO₂. Wie viel Liter Sauerstoff braucht man, um 44,8 l Kohlenstoffmonooxid zu verbrennen (gleiche Bedingungen)?", L("22,4"),
    "Volumenverhältnis CO : O₂ = 2 : 1, also braucht man die Hälfte: 22,4 l.", "Halb so viel Sauerstoff")
num("56 g Eisen reagieren vollständig mit 32 g Schwefel zu Eisensulfid. Welche Masse Eisensulfid entsteht?", G("88"),
    "Nach dem Gesetz von der Erhaltung der Masse ist die Masse der Produkte gleich der Masse der Ausgangsstoffe: 56 g + 32 g = 88 g.",
    "Masse geht bei Reaktionen nicht verloren.")
order("Bringe die Schritte einer stöchiometrischen Berechnung in die richtige Reihenfolge.",
      ["Reaktionsgleichung aufstellen", "Stoffmengenverhältnis ablesen", "gegebene Masse in Stoffmenge umrechnen",
       "Stoffmenge des gesuchten Stoffes berechnen", "gesuchte Masse oder gesuchtes Volumen berechnen"],
      "Der Weg führt immer über die Stoffmenge: Masse → Stoffmenge → Stoffmenge des anderen Stoffes → Masse oder Volumen.",
      "Am Anfang steht die Gleichung.")
mc("Wie viele Teilchen enthält 1 mol eines Stoffes ungefähr?", ["6 · 10²³", "1000", "22,4", "12"], 0,
   "Die Avogadro-Konstante beträgt etwa 6,022 · 10²³ je mol. 22,4 ist das molare Volumen in Litern.", "Eine riesige Zahl")
mc("Wie viele Moleküle enthalten 2 mol Wasser ungefähr?", ["12 · 10²³", "6 · 10²³", "3 · 10²³", "36"], 0,
   "N = n · NA = 2 mol · 6 · 10²³ je mol = 12 · 10²³ (also 1,2 · 10²⁴) Moleküle.", "Verdopple die Avogadro-Konstante.")
multi("Was gilt für 22,4 l eines beliebigen Gases bei Normbedingungen?", ["Es ist 1 mol des Gases.", "Es enthält etwa 6 · 10²³ Teilchen.",
                                                                        "Bei Kohlenstoffdioxid wiegt es 44 g.", "Es wiegt immer genau 22,4 g."],
      [0, 1, 2], "Die Masse hängt vom Gas ab: 1 mol CO₂ wiegt 44 g, 1 mol H₂ nur 2 g.", "Volumen und Teilchenzahl sind gleich, die Masse nicht.")
tf("Bei 25 °C ist das molare Volumen eines Gases etwas größer als bei 0 °C.", True,
   "Richtig. Gase dehnen sich beim Erwärmen aus. Bei 25 °C und 1013 hPa sind es etwa 24,5 l/mol.", "Gase dehnen sich beim Erwärmen aus.")
tf("Die Koeffizienten einer Reaktionsgleichung geben das Massenverhältnis der Stoffe an.", False,
   "Falsch. Sie geben das Verhältnis der Teilchenzahlen und Stoffmengen an. Für Massen muss man mit der molaren Masse umrechnen.",
   "Koeffizienten zählen Teilchen.")
word("Wie heißt das Teilgebiet der Chemie, das die Mengenverhältnisse bei Reaktionen berechnet?", ["Stöchiometrie", "Stoechiometrie"],
     "Das Wort kommt aus dem Griechischen: stoicheion (Grundstoff) und metron (Maß).", "Es beginnt mit Stö.")
mc("Ben will wissen, wie viel Gramm Wasser bei der Verbrennung von 4 g Wasserstoff entstehen. Was muss er zuerst tun?",
   ["die Reaktionsgleichung aufstellen", "die Masse durch 22,4 teilen", "das Volumen messen", "die Temperatur senken"], 0,
   "Ohne Reaktionsgleichung kennt er das Stoffmengenverhältnis nicht.", "Woher kommt das Stoffmengenverhältnis?")
mc("Warum rechnet man in der Chemie mit der Stoffmenge statt nur mit Massen?", ["Atome reagieren in festen Anzahlverhältnissen, nicht in gleichen Massen.",
                                                                               "Massen kann man nicht messen.", "Die Stoffmenge ist immer 1.",
                                                                               "Weil Gase keine Masse haben."], 0,
   "Ein Kohlenstoff-Atom ist leichter als ein Sauerstoff-Atom. Gleiche Massen enthalten deshalb verschieden viele Atome.",
   "Reaktionen zählen Teilchen.")
mc("Welche Masse hat 1 Liter Kohlenstoffdioxid bei Normbedingungen ungefähr?", ["etwa 2 g", "etwa 44 g", "etwa 22 g", "etwa 0,1 g"], 0,
   "1 l sind 1/22,4 mol. 44 g/mol : 22,4 l/mol ≈ 1,96 g/l. Luft wiegt nur etwa 1,3 g pro Liter.", "Teile die molare Masse durch das molare Volumen.")
free("Berechne, welches Volumen Kohlenstoffdioxid bei Normbedingungen entsteht, wenn 36 g Kohlenstoff vollständig verbrennen. "
     "Schreibe alle Schritte auf. M(C) = 12 g/mol, Vm = 22,4 l/mol.",
     "C + O₂ → CO₂. n(C) : n(CO₂) = 1 : 1. n(C) = m : M = 36 g : 12 g/mol = 3 mol. Also n(CO₂) = 3 mol. "
     "V(CO₂) = n · Vm = 3 mol · 22,4 l/mol = 67,2 l.",
     ["Reaktionsgleichung", "Stoffmengenverhältnis 1 : 1", "n(C) = 3 mol", "Ergebnis 67,2 l mit Einheit"])


# ------------------------------------------------------------------ Alkane (Kl. 9)
new_topic("alkane", "Alkane: homologe Reihe, Namen und Reaktionen", "9")
mc("Was ist eine organische Verbindung?", ["eine Kohlenstoffverbindung (außer einfachen wie CO₂, CO und Carbonaten)",
                                           "jeder Stoff aus der Natur", "nur Stoffe aus Lebewesen ohne Kohlenstoff", "jede Verbindung mit Sauerstoff"], 0,
   "Früher dachte man, nur Lebewesen könnten solche Stoffe bilden. Heute zählen fast alle Kohlenstoffverbindungen zur organischen Chemie.",
   "Ein bestimmtes Element ist immer dabei.")
multi("Welche Stoffe zählt man zu den anorganischen Verbindungen?", ["Kohlenstoffdioxid", "Calciumcarbonat", "Wasser", "Methan"], [0, 1, 2],
      "CO₂ und Carbonate enthalten zwar Kohlenstoff, zählen aber zur anorganischen Chemie. Methan ist eine organische Verbindung.",
      "Drei sind anorganisch.")
mc("Was ist ein Kohlenwasserstoff?", ["eine Verbindung, die nur aus Kohlenstoff und Wasserstoff besteht", "Wasser, in dem Kohle gelöst ist",
                                      "eine Verbindung aus Kohlenstoff, Wasserstoff und Sauerstoff", "ein Gemisch aus Kohle und Wasserstoff"], 0,
   "Beispiele sind Methan (CH₄), Propan (C₃H₈) und Ethen (C₂H₄).", "Der Name verrät beide Elemente.")
mc("Was bedeutet „gesättigt“ bei einem Kohlenwasserstoff?", ["Im Molekül gibt es nur C-C-Einfachbindungen.",
                                                             "Der Stoff löst sich nicht mehr in Wasser.", "Das Molekül enthält Doppelbindungen.",
                                                             "Der Stoff ist satt an Sauerstoff."], 0,
   "Alkane sind gesättigt: Jedes C-Atom hat so viele Wasserstoff-Atome gebunden wie möglich.", "Einfach- oder Mehrfachbindung?")
mc("Wie lautet die allgemeine Summenformel der Alkane?", ["CₙH₂ₙ₊₂", "CₙH₂ₙ", "CₙH₂ₙ₋₂", "CₙHₙ"], 0,
   "Beispiel Propan: n = 3, also C₃H₈ (2 · 3 + 2 = 8).", "Prüfe mit Methan: CH₄.")
match("Ordne jeder Summenformel den Namen des Alkans zu.", [["CH₄", "Methan"], ["C₂H₆", "Ethan"], ["C₃H₈", "Propan"], ["C₄H₁₀", "Butan"]],
      "Die ersten vier Namen muss man lernen: Meth-, Eth-, Prop-, But-. Ab fünf zählt man griechisch: Pent-, Hex-, Hept-, Oct- ...",
      "Die Endung -an steht für Alkan.")
match("Ordne jedem Namen die Anzahl der Kohlenstoff-Atome zu.", [["Pentan", "5"], ["Hexan", "6"], ["Heptan", "7"], ["Octan", "8"], ["Decan", "10"]],
      "Die Vorsilben kommen von griechischen Zahlwörtern: penta = 5, hexa = 6, hepta = 7, octa = 8, deca = 10.", "Pentagon hat 5 Ecken.")
order("Ordne die Alkane nach der Zahl der Kohlenstoff-Atome, das kleinste zuerst.", ["Methan", "Ethan", "Propan", "Butan", "Pentan", "Hexan"],
      "Das ist der Anfang der homologen Reihe der Alkane.", "Meth-, Eth-, Prop-, But- ...")
formel("Gib die Summenformel von Hexan an.", "C₆H₁₄", "n = 6: 2 · 6 + 2 = 14 Wasserstoff-Atome.", "CₙH₂ₙ₊₂")
formel("Gib die Summenformel von Octan an.", "C₈H₁₈", "n = 8: 2 · 8 + 2 = 18 Wasserstoff-Atome.", "CₙH₂ₙ₊₂")
formel("Gib die Summenformel von Pentan an.", "C₅H₁₂", "n = 5: 2 · 5 + 2 = 12 Wasserstoff-Atome.", "CₙH₂ₙ₊₂")
formel("Gib die Summenformel von Decan an.", "C₁₀H₂₂", "n = 10: 2 · 10 + 2 = 22 Wasserstoff-Atome.", "CₙH₂ₙ₊₂")
short("Wie heißt das Alkan mit der Summenformel C₇H₁₆?", ["Heptan", "n-Heptan"], "7 Kohlenstoff-Atome: hepta = sieben.", "griechisch sieben")
short("Wie heißt das Alkan mit der Summenformel C₉H₂₀?", ["Nonan", "n-Nonan"], "9 Kohlenstoff-Atome: nona = neun.", "Die Vorsilbe für neun")
mc("Was ist eine homologe Reihe?", ["eine Reihe ähnlich gebauter Verbindungen, die sich jeweils um eine CH₂-Gruppe unterscheiden",
                                    "eine Reihe von Elementen im Periodensystem", "eine Reihe von Isomeren mit gleicher Summenformel",
                                    "eine Liste aller Gase"], 0,
   "Methan, Ethan, Propan ... unterscheiden sich jeweils um CH₂. Sie haben gleiche Strukturmerkmale und ähnliche chemische Eigenschaften.",
   "Von Glied zu Glied kommt dieselbe Gruppe dazu.")
cloze("In der homologen Reihe der Alkane unterscheiden sich benachbarte Glieder um eine ___-Gruppe.", [["CH2", "CH₂"]],
      "Zum Beispiel CH₄ → C₂H₆: Es kommen ein C-Atom und zwei H-Atome hinzu.", "ein C und zwei H")
mc("Welche Halbstrukturformel gehört zu Propan?", ["CH₃–CH₂–CH₃", "CH₃–CH₃", "CH₂=CH–CH₃", "CH₃–CH₂–CH₂–CH₃"], 0,
   "Propan hat drei C-Atome in einer Kette. Die äußeren tragen je drei, das mittlere zwei H-Atome.", "Zähle die C-Atome.")
mc("Welche Siedetemperatur hat Methan ungefähr?", ["−162 °C", "36 °C", "100 °C", "−1 °C"], 0,
   "Methan ist bei Zimmertemperatur gasförmig. Die kleinen Moleküle ziehen sich kaum an.", "Methan ist Hauptbestandteil von Erdgas.")
mc("Warum steigen die Siedetemperaturen in der homologen Reihe der Alkane an?",
   ["Größere Moleküle ziehen sich durch stärkere van-der-Waals-Kräfte an.", "Größere Moleküle sind Ionen.",
    "Längere Ketten enthalten Sauerstoff.", "Die Elektronenpaarbindungen in der Kette werden schwächer."], 0,
   "Mit der Kettenlänge wächst die Oberfläche der Moleküle. Die van-der-Waals-Kräfte zwischen ihnen werden stärker.",
   "Es geht um Kräfte zwischen den Molekülen.")
mc("Was sind van-der-Waals-Kräfte?", ["schwache Anziehungskräfte zwischen Molekülen durch kurzzeitige Ladungsverschiebungen",
                                      "Bindungen innerhalb eines Moleküls", "Anziehung zwischen Ionen im Salzgitter", "Kräfte im Atomkern"], 0,
   "Sie wirken zwischen allen Molekülen und sind bei unpolaren Molekülen wie den Alkanen die einzigen zwischenmolekularen Kräfte.",
   "Sie wirken zwischen den Molekülen.")
match("Ordne den Aggregatzustand bei Zimmertemperatur zu.", [["Methan bis Butan", "gasförmig"], ["Pentan bis etwa Hexadecan", "flüssig"],
                                                             ["Octadecan (Kerzenwachs)", "fest"]],
      "Je länger die Kette, desto höher Schmelz- und Siedetemperatur.", "Erdgas, Benzin, Kerze")
order("Ordne nach steigender Siedetemperatur.", ["Methan", "Propan", "Pentan", "Octan", "Decan"],
      "Methan −162 °C, Propan −42 °C, Pentan 36 °C, Octan 126 °C, Decan 174 °C.", "Längere Kette, höhere Siedetemperatur")
mc("Warum lösen sich Alkane nicht in Wasser?", ["Alkan-Moleküle sind unpolar, Wasser-Moleküle sind Dipole.", "Alkane sind zu schwer.",
                                                 "Alkane reagieren mit Wasser.", "Wasser ist unpolar."], 0,
   "Ähnliches löst sich in Ähnlichem. Alkane sind hydrophob (wasserabweisend) und lipophil (fettliebend).", "polar und unpolar")
match("Ordne die Fachbegriffe zu.", [["hydrophob", "wasserabweisend"], ["hydrophil", "wasserliebend"], ["lipophil", "fettliebend"],
                                     ["lipophob", "fettabweisend"]],
      "hydro = Wasser, lipo = Fett, phil = liebend, phob = meidend.", "hydro heißt Wasser.")
tf("Alkane lösen sich gut in Benzin und anderen unpolaren Lösemitteln.", True,
   "Richtig. Benzin besteht selbst aus Alkanen. Unpolare Stoffe lösen sich in unpolaren Lösemitteln.", "Ähnliches löst sich in Ähnlichem.")
tf("Flüssige Alkane schwimmen auf Wasser.", True, "Richtig. Ihre Dichte ist kleiner als die von Wasser, und sie mischen sich nicht.",
   "Denk an Ölflecken auf Pfützen.")
match("Ordne jedem Alkan eine typische Verwendung zu.", [["Methan", "Erdgas zum Heizen"], ["Propan und Butan", "Flüssiggas für Campingkocher"],
                                                         ["Octan", "Bestandteil von Benzin"], ["Decan", "Bestandteil von Diesel"],
                                                         ["Octadecan", "Kerzenparaffin"]],
      "Kurze Ketten sind Gase, mittlere flüssige Kraftstoffe, lange Ketten feste Wachse.", "Vom Gas bis zum Wachs")
mc("Welches Gas ist in Feuerzeugen meist enthalten?", ["Butan", "Methan", "Wasserstoff", "Kohlenstoffdioxid"], 0,
   "Butan wird schon bei geringem Druck flüssig und lässt sich so gut speichern.", "Ein Flüssiggas")
mc("Was sind Isomere?", ["Verbindungen mit gleicher Summenformel, aber verschiedener Struktur", "Atome mit verschiedener Neutronenzahl",
                         "Verbindungen mit gleichem Namen", "Moleküle mit gleicher Struktur und verschiedener Summenformel"], 0,
   "Butan und 2-Methylpropan haben beide die Summenformel C₄H₁₀, ihre Ketten sind aber verschieden gebaut.", "gleiche Formel, anderer Bau")
mc("Wie viele Isomere gibt es mit der Summenformel C₄H₁₀?", ["2", "1", "3", "4"], 0,
   "Butan (unverzweigt) und 2-Methylpropan (verzweigt).", "eine Kette und eine Verzweigung")
mc("Wie viele Isomere gibt es mit der Summenformel C₅H₁₂?", ["3", "2", "4", "5"], 0,
   "Pentan, 2-Methylbutan und 2,2-Dimethylpropan.", "Eine gerade Kette und zwei verzweigte Formen")
mc("Wie heißt CH₃–CH(CH₃)–CH₂–CH₃ nach IUPAC?", ["2-Methylbutan", "3-Methylbutan", "Pentan", "1-Methylbutan"], 0,
   "Die längste Kette hat vier C-Atome (Butan). Man nummeriert so, dass die Methylgruppe die kleinste Nummer bekommt: 2.",
   "Längste Kette suchen, dann kleinste Nummer")
mc("Wie heißt CH₃–C(CH₃)₂–CH₃ nach IUPAC?", ["2,2-Dimethylpropan", "Tetramethylmethan", "2-Methylbutan", "1,1-Dimethylpropan"], 0,
   "Die Hauptkette hat drei C-Atome (Propan). Am mittleren C-Atom hängen zwei Methylgruppen: 2,2-Dimethyl.", "di = zwei gleiche Gruppen")
mc("Wie heißt CH₃–CH(CH₃)–CH(CH₃)–CH₃ nach IUPAC?", ["2,3-Dimethylbutan", "2-Ethylbutan", "Dimethylbutan", "1,2-Dimethylbutan"], 0,
   "Hauptkette: vier C-Atome. Methylgruppen an C2 und C3. Jede Gruppe bekommt eine eigene Nummer.", "Jede Methylgruppe braucht eine Nummer.")
mc("Welcher Name ist nach den IUPAC-Regeln richtig gebildet?", ["3-Methylhexan", "4-Methylhexan", "1-Methylhexan", "2-Ethylpropan"], 0,
   "4-Methylhexan nummeriert falsch herum (richtig: 3-Methylhexan). 1-Methylhexan wäre Heptan, 2-Ethylpropan wäre 2-Methylbutan.",
   "Kleinste Nummern und längste Kette")
mc("Ein Schüler nennt ein Molekül „2-Ethylbutan“. Wie heißt es richtig?", ["3-Methylpentan", "2-Ethylbutan ist richtig", "Hexan", "2-Methylbutan"], 0,
   "Die Ethylgruppe verlängert die Kette. Die längste Kette hat fünf C-Atome, am mittleren hängt eine Methylgruppe.",
   "Zähle die längste Kette noch einmal.")
order("Bringe die Schritte zur Benennung eines verzweigten Alkans in die richtige Reihenfolge.",
      ["längste Kohlenstoffkette suchen und benennen", "Kette so nummerieren, dass die Seitenketten kleine Nummern bekommen",
       "Seitenketten benennen (Methyl, Ethyl ...) und gleiche zählen (di, tri)", "Seitenketten alphabetisch mit Nummern vor den Namen der Hauptkette setzen"],
      "Beispiel: 3-Ethyl-2-methylpentan. Die Vorsilben di und tri zählen beim Alphabet nicht mit.", "Erst die Hauptkette")
match("Ordne jeder Seitenkette ihren Namen zu.", [["–CH₃", "Methyl"], ["–C₂H₅", "Ethyl"], ["–C₃H₇", "Propyl"]],
      "Seitenketten heißen Alkylgruppen. Aus Methan wird Methyl, aus Ethan Ethyl.", "Endung -yl statt -an")
cloze("Wenn eine Seitenkette zweimal vorkommt, setzt man die Vorsilbe ___ davor, bei dreimal die Vorsilbe ___.", [["di"], ["tri"]],
      "Beispiel: 2,2-Dimethylpropan, 2,2,4-Trimethylpentan.", "lateinisch und griechisch: zwei und drei")
tf("Verzweigte Alkane haben niedrigere Siedetemperaturen als unverzweigte Isomere.", True,
   "Richtig. Verzweigte Moleküle sind kompakter und berühren sich weniger. Die van-der-Waals-Kräfte sind schwächer.",
   "Kugel oder lange Kette: Wo berühren sich Moleküle mehr?")
mc("Welche Produkte entstehen bei der vollständigen Verbrennung eines Alkans?", ["Kohlenstoffdioxid und Wasser", "Kohlenstoffmonooxid und Ruß",
                                                                               "Wasserstoff und Kohlenstoff", "nur Wasser"], 0,
   "Alle C-Atome werden zu CO₂, alle H-Atome zu H₂O. Bei Sauerstoffmangel entstehen auch CO und Ruß.", "C wird zu ..., H wird zu ...")
cloze("Methan verbrennt vollständig: CH₄ + ___ O₂ → CO₂ + 2 H₂O", [["2", "zwei"]],
      "Rechts stehen 2 + 2 = 4 Sauerstoff-Atome, also braucht man links 2 O₂.", "Zähle die O-Atome rechts.")
cloze("Propan verbrennt vollständig: C₃H₈ + ___ O₂ → 3 CO₂ + 4 H₂O", [["5", "fünf"]],
      "Rechts: 3 · 2 + 4 · 1 = 10 Sauerstoff-Atome. Links also 5 O₂.", "Zähle die O-Atome rechts.")
mc("Welche Gleichung beschreibt die vollständige Verbrennung von Butan richtig?",
   ["2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O", "C₄H₁₀ + O₂ → CO₂ + H₂O", "C₄H₁₀ + 4 O₂ → 4 CO₂ + 5 H₂", "2 C₄H₁₀ + 9 O₂ → 8 CO + 10 H₂O"], 0,
   "Links: 8 C, 20 H, 26 O. Rechts: 8 C, 20 H, 16 + 10 = 26 O. Die Gleichung ist ausgeglichen.", "Zähle jede Atomart auf beiden Seiten.")
mc("Woran erkennt man eine unvollständige Verbrennung eines Alkans?", ["an einer rußenden, gelb leuchtenden Flamme", "an einer blauen Flamme ohne Ruß",
                                                                       "daran, dass Wasser entsteht", "daran, dass die Flamme rauscht"], 0,
   "Bei Sauerstoffmangel bleibt Kohlenstoff als Ruß übrig, und es kann giftiges CO entstehen.", "Was bleibt bei Sauerstoffmangel übrig?")
mc("Wie heißt die Reaktion CH₄ + Br₂ → CH₃Br + HBr?", ["Substitution", "Addition", "Eliminierung", "Neutralisation"], 0,
   "Ein Wasserstoff-Atom wird durch ein Brom-Atom ersetzt (substituiert). Die Reaktion braucht Licht als Anstoß.", "lateinisch substituere = ersetzen")
cloze("Bei der Substitution von Ethan mit Brom entstehen Bromethan und ___.", [["Bromwasserstoff", "HBr", "Hydrogenbromid"]],
      "C₂H₆ + Br₂ → C₂H₅Br + HBr. Bromwasserstoff färbt feuchtes Indikatorpapier rot.", "Das zweite Brom-Atom nimmt ein H-Atom mit.")
mc("Wie heißt die Reaktion C₂H₆ → C₂H₄ + H₂?", ["Eliminierung", "Substitution", "Addition", "Polymerisation"], 0,
   "Aus einem Molekül werden zwei Atome abgespalten, und es entsteht eine Doppelbindung. Das Gegenteil ist die Addition.",
   "lateinisch eliminare = hinausschaffen")
match("Ordne jeder Reaktionsart die passende Beschreibung zu.", [["Substitution", "ein Atom wird gegen ein anderes ausgetauscht"],
                                                                ["Eliminierung", "Atome werden abgespalten, eine Mehrfachbindung entsteht"],
                                                                ["Verbrennung", "Reaktion mit Sauerstoff zu CO₂ und Wasser"]],
      "Alkane reagieren wenig. Die typische Reaktion ist die Substitution.", "Ersetzen, Abspalten, Verbrennen")
tf("Alkane reagieren bei Zimmertemperatur kaum mit Säuren, Laugen oder Wasser.", True,
   "Richtig. Darum nannte man sie früher Paraffine (lateinisch parum affinis: wenig reaktionsfreudig).", "Paraffin")
calc("Wie groß ist die molare Masse von Propan (C₃H₈)? C = 12 g/mol, H = 1 g/mol.", "44 g/mol", "M = 3 · 12 + 8 · 1 = 44 g/mol.",
     "Drei C und acht H")
calc("Wie groß ist die molare Masse von Butan (C₄H₁₀)? C = 12 g/mol, H = 1 g/mol.", "58 g/mol", "M = 4 · 12 + 10 · 1 = 58 g/mol.",
     "Vier C und zehn H")
mc("Welches Gas entsteht in Kuhmägen und Mooren und ist ein starkes Treibhausgas?", ["Methan", "Propan", "Sauerstoff", "Stickstoff"], 0,
   "Methan entsteht, wenn Bakterien organisches Material ohne Sauerstoff abbauen. Es ist auch Hauptbestandteil von Biogas.",
   "Der einfachste Kohlenwasserstoff")
free("Erkläre, warum Methan bei Zimmertemperatur ein Gas ist, Octan aber eine Flüssigkeit.",
     "Beide sind unpolare Alkane. Zwischen ihren Molekülen wirken nur van-der-Waals-Kräfte. Octan-Moleküle sind viel größer und haben eine "
     "größere Oberfläche als Methan-Moleküle. Deshalb ziehen sie sich stärker an, und man braucht mehr Energie, um sie zu trennen. "
     "Die Siedetemperatur von Octan (126 °C) liegt über, die von Methan (−162 °C) weit unter Zimmertemperatur.",
     ["van-der-Waals-Kräfte genannt", "Molekülgröße bzw. Oberfläche verglichen", "Zusammenhang mit der Siedetemperatur"])


# ------------------------------------------------------------------ Alkene, Alkine und Kunststoffe (Kl. 9)
new_topic("alkene", "Alkene, Alkine und Kunststoffe", "9")
mc("Was ist ein ungesättigter Kohlenwasserstoff?", ["ein Kohlenwasserstoff mit mindestens einer C-C-Doppel- oder Dreifachbindung",
                                                    "ein Kohlenwasserstoff, der sich in Wasser löst", "ein Kohlenwasserstoff mit nur Einfachbindungen",
                                                    "ein Kohlenwasserstoff mit Sauerstoff-Atomen"], 0,
   "Ungesättigte Moleküle können an der Mehrfachbindung weitere Atome aufnehmen. Gesättigte Alkane können das nicht.",
   "Gegenteil von gesättigt")
formel("Gib die Summenformel von Ethen an.", "C₂H₄", "Ethen: H₂C=CH₂. Zwei C-Atome mit Doppelbindung und vier H-Atome.", "Zwei H weniger als Ethan")
formel("Gib die Summenformel von Ethin an.", "C₂H₂", "Ethin: HC≡CH. Zwei C-Atome mit Dreifachbindung und zwei H-Atome.", "Vier H weniger als Ethan")
mc("Welche Valenzstrichformel gehört zu Ethen?", ["H₂C=CH₂", "H₃C–CH₃", "HC≡CH", "H₂C=CH–CH₃"], 0,
   "Zwischen den beiden C-Atomen liegt eine Doppelbindung. Jedes C-Atom bindet zusätzlich zwei H-Atome.", "Endung -en")
mc("Welche Valenzstrichformel gehört zu Ethin?", ["HC≡CH", "H₂C=CH₂", "H₃C–CH₃", "HC≡C–CH₃"], 0,
   "Ethin hat eine C-C-Dreifachbindung. Das Molekül ist gestreckt (linear).", "Endung -in")
match("Ordne jeder Stoffklasse ihre allgemeine Summenformel zu.", [["Alkane", "CₙH₂ₙ₊₂"], ["Alkene (eine Doppelbindung)", "CₙH₂ₙ"],
                                                                   ["Alkine (eine Dreifachbindung)", "CₙH₂ₙ₋₂"]],
      "Jede zusätzliche Bindung zwischen C-Atomen kostet zwei H-Atome.", "Je mehr Mehrfachbindungen, desto weniger H")
match("Ordne die Endung der Bindungsart zu.", [["-an", "nur Einfachbindungen"], ["-en", "Doppelbindung"], ["-in", "Dreifachbindung"]],
      "Ethan, Ethen, Ethin: Die Endung verrät die Bindung zwischen den C-Atomen.", "Ethan, Ethen, Ethin")
cloze("Die C-C-Doppelbindung ist die ___ Gruppe der Alkene.", [["funktionelle"]],
      "Die funktionelle Gruppe bestimmt, wie ein Stoff reagiert. Bei Alkenen ist es die Doppelbindung.", "Sie bestimmt die Funktion, also das Reaktionsverhalten.")
mc("Wie viele gemeinsame Elektronenpaare bilden eine Doppelbindung?", ["2", "1", "3", "4"], 0,
   "Einfachbindung: ein Elektronenpaar, Doppelbindung: zwei, Dreifachbindung: drei.", "Doppelt")
formel("Gib die Summenformel von Propen an.", "C₃H₆", "Alkene: CₙH₂ₙ. Für n = 3: C₃H₆.", "CₙH₂ₙ")
short("Wie heißt das Alken mit der Summenformel C₄H₈ und der Doppelbindung am ersten C-Atom?", ["But-1-en", "Buten-1"],
      "Vier C-Atome: But-. Die Zahl gibt an, wo die Doppelbindung beginnt: But-1-en. But-1-en und But-2-en sind Isomere.",
      "Name der Kette mit vier C, Endung -en")
mc("Was beobachtet man, wenn man Ethen in Bromwasser einleitet?", ["Das braune Bromwasser wird farblos.", "Das Bromwasser wird blau.",
                                                                   "Es entsteht ein weißer Niederschlag.", "Es passiert nichts."], 0,
   "Brom lagert sich an die Doppelbindung an. Die Entfärbung von Bromwasser ist der Nachweis für C-C-Mehrfachbindungen.",
   "Das Brom wird verbraucht.")
tf("Die schnelle Entfärbung von Bromwasser zeigt eine C-C-Mehrfachbindung an.", True,
   "Richtig. Alkene und Alkine entfärben Bromwasser rasch. Alkane reagieren mit Brom nur langsam und nur im Licht.", "Nachweis für ungesättigte Stoffe")
mc("Wie heißt die Reaktion H₂C=CH₂ + Br₂ → BrH₂C–CH₂Br?", ["Addition", "Substitution", "Eliminierung", "Neutralisation"], 0,
   "Die Doppelbindung öffnet sich, und beide Brom-Atome lagern sich an. Es entsteht nur ein Produkt: 1,2-Dibromethan.",
   "lateinisch addere = hinzufügen")
mc("Wie heißt das Produkt der Addition von Brom an Ethen?", ["1,2-Dibromethan", "Bromethen", "Bromwasserstoff", "Ethanol"], 0,
   "An jedes der beiden C-Atome lagert sich ein Brom-Atom an: C1 und C2.", "Zwei Brom-Atome an zwei verschiedenen C-Atomen")
mc("Was entsteht bei der Addition von Wasserstoff an Ethen?", ["Ethan", "Ethin", "Ethanol", "Methan"], 0,
   "H₂C=CH₂ + H₂ → H₃C–CH₃. Diese Hydrierung braucht einen Katalysator, zum Beispiel Nickel oder Platin.", "Aus dem Alken wird ein Alkan.")
mc("Was entsteht bei der Addition von Wasser an Ethen (mit Katalysator)?", ["Ethanol", "Ethan", "Ethansäure", "Kohlenstoffdioxid"], 0,
   "H₂C=CH₂ + H₂O → CH₃–CH₂OH. So wird in der Industrie Ethanol hergestellt.", "Ein Alkohol")
mc("Was entsteht bei der Addition von Chlorwasserstoff an Ethen?", ["Chlorethan", "Dichlorethan", "Ethan", "Chlorethin"], 0,
   "H₂C=CH₂ + HCl → CH₃–CH₂Cl. Das H-Atom geht an das eine, das Cl-Atom an das andere C-Atom.", "Ein H und ein Cl lagern sich an.")
match("Additions-, Substitutions- oder Eliminierungsreaktion?", [["C₂H₄ + Br₂ → C₂H₄Br₂", "Addition"], ["C₂H₆ + Br₂ → C₂H₅Br + HBr", "Substitution"],
                                                                 ["C₂H₅Br → C₂H₄ + HBr", "Eliminierung"]],
      "Addition: zwei Moleküle werden eins. Substitution: Austausch. Eliminierung: Abspaltung mit Bildung einer Doppelbindung.",
      "Zähle Moleküle links und rechts.")
tf("Bei einer Addition entsteht aus zwei Molekülen ein einziges Produktmolekül.", True,
   "Richtig. Bei der Substitution entstehen dagegen zwei Produkte, zum Beispiel Bromethan und Bromwasserstoff.", "Addieren heißt zusammenzählen.")
mc("Welche Gleichung beschreibt die vollständige Verbrennung von Ethen?", ["C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O", "C₂H₄ + O₂ → 2 CO + 2 H₂",
                                                                         "C₂H₄ + 2 O₂ → 2 CO₂ + 2 H₂O", "C₂H₄ + 3 O₂ → 2 CO₂ + 4 H₂O"], 0,
   "Links 6 O-Atome, rechts 4 + 2 = 6. C und H stimmen auch: 2 C und 4 H auf beiden Seiten.", "Zähle die O-Atome auf beiden Seiten.")
cloze("Ethin verbrennt: 2 C₂H₂ + ___ O₂ → 4 CO₂ + 2 H₂O", [["5", "fünf"]], "Rechts: 4 · 2 + 2 = 10 O-Atome, also 5 O₂.", "Zähle die O-Atome rechts.")
mc("Wofür nutzt man Ethin (Acetylen) mit reinem Sauerstoff?", ["zum Schweißen und Schneiden von Metall", "als Kühlmittel", "zum Füllen von Ballons",
                                                              "als Lebensmittelzusatz"], 0,
   "Die Ethin-Sauerstoff-Flamme wird über 3000 °C heiß. Damit kann man Stahl schmelzen.", "Eine sehr heiße Flamme")
tf("Ethin verbrennt an der Luft mit stark rußender Flamme.", True,
   "Richtig. Ethin hat einen hohen Kohlenstoffanteil. An der Luft reicht der Sauerstoff nicht für eine vollständige Verbrennung.",
   "Vergleiche den Kohlenstoffanteil mit Methan.")
mc("Warum legt man eine unreife Banane zu reifen Äpfeln?", ["Äpfel geben Ethen ab, das die Reifung beschleunigt.", "Äpfel geben Wärme ab.",
                                                           "Äpfel entziehen der Banane Wasser.", "Äpfel geben Kohlenstoffdioxid ab, das süß macht."], 0,
   "Ethen ist ein Pflanzenhormon. Reife Früchte bilden es und lassen andere Früchte schneller reifen.", "Ein gasförmiges Pflanzenhormon")
mc("Was ist ein Monomer?", ["ein kleines Molekül, aus dem durch Verknüpfung ein Polymer entsteht", "ein sehr großes Kettenmolekül",
                            "ein einzelnes Atom", "ein Kunststoffabfall"], 0,
   "Ethen ist zum Beispiel das Monomer von Polyethen (Polyethylen, PE).", "mono = eins, poly = viele")
mc("Was ist ein Polymer?", ["ein Riesenmolekül aus vielen verknüpften Monomeren", "ein Gemisch aus Monomeren", "ein Isomer",
                            "ein Edelgas"], 0, "Polymere heißen auch Makromoleküle. Kunststoffe bestehen aus ihnen.", "poly = viele")
mc("Wie heißt die Reaktion, bei der sich viele Ethen-Moleküle zu einem langen Kettenmolekül verbinden?", ["Polymerisation", "Substitution",
                                                                                                      "Verbrennung", "Destillation"], 0,
   "Die Doppelbindungen öffnen sich, und die Moleküle verknüpfen sich zu Polyethen: n H₂C=CH₂ → (–CH₂–CH₂–)ₙ.", "Viele Monomere werden zu einem ...")
tf("Für eine Polymerisation wie bei Polyethen braucht das Monomer eine C-C-Doppelbindung.", True,
   "Richtig. Die Doppelbindung öffnet sich, und die frei werdenden Bindungen verknüpfen die Moleküle.", "Was öffnet sich?")
match("Ordne jedem Kunststoff sein Monomer zu.", [["Polyethen (PE)", "Ethen"], ["Polypropen (PP)", "Propen"], ["Polyvinylchlorid (PVC)", "Chlorethen"],
                                                  ["Polystyrol (PS)", "Styrol"]],
      "Der Name des Polymers ist meist „Poly“ plus der Name des Monomers.", "Poly + Monomer")
match("Ordne jedem Kunststoff eine typische Verwendung zu.", [["Polyethen (PE)", "Tragetaschen und Folien"], ["Polypropen (PP)", "Flaschenverschlüsse und Autoteile"],
                                                              ["PVC", "Rohre und Fensterrahmen"], ["Polystyrol (PS)", "Styropor-Verpackungen"]],
      "Kunststoffe lassen sich gut formen und sind leicht, beständig und billig.", "Styropor ist aufgeschäumtes Polystyrol.")
mc("Woraus werden die meisten Kunststoffe hergestellt?", ["aus Erdöl", "aus Eisenerz", "aus Kalkstein", "aus Kochsalz"], 0,
   "Aus Erdöl gewinnt man zum Beispiel Ethen und Propen. Es gibt auch Kunststoffe aus nachwachsenden Rohstoffen.", "fossiler Rohstoff")
match("Ordne die Recyclingarten zu.", [["werkstoffliches Recycling", "Kunststoff einschmelzen und neu formen"],
                                       ["rohstoffliches Recycling", "Kunststoff in kleine Moleküle zerlegen"],
                                       ["energetische Verwertung", "Kunststoff verbrennen und Wärme nutzen"]],
      "Werkstoffliches Recycling spart am meisten Rohstoffe. Verbrennen setzt CO₂ frei.", "Werkstoff, Rohstoff, Energie")
mc("Was sind Thermoplaste?", ["Kunststoffe, die beim Erwärmen weich werden und sich neu formen lassen", "Kunststoffe, die beim Erwärmen hart werden",
                              "Metalle, die Wärme leiten", "Kunststoffe, die nicht brennen"], 0,
   "PE und PP sind Thermoplaste. Deshalb kann man sie einschmelzen und recyceln.", "thermo = Wärme, plastisch = formbar")
mc("Welche Recyclingnummer im Dreieckspfeil steht für Polypropen (PP)?", ["05", "01", "03", "07"], 0,
   "01 PET, 02 PE-HD, 03 PVC, 04 PE-LD, 05 PP, 06 PS, 07 andere. So lassen sich Kunststoffe sortenrein trennen.", "Es ist die Fünf.")
mc("Was ist Mikroplastik?", ["Kunststoffteilchen, die kleiner als 5 mm sind", "besonders leichter Kunststoff", "Kunststoff aus Pflanzen",
                             "Kunststoff, der in der Mikrowelle schmilzt"], 0,
   "Mikroplastik entsteht zum Beispiel durch Abrieb von Reifen oder den Zerfall von Plastikmüll. Es gelangt in Gewässer und Böden.",
   "mikro = klein")
tf("Polyethen wird in der Natur innerhalb weniger Wochen vollständig abgebaut.", False,
   "Falsch. Polyethen zerfällt nur sehr langsam in immer kleinere Stücke, das kann Jahrzehnte bis Jahrhunderte dauern.", "Plastik im Meer")
multi("Was hilft, Kunststoffabfall zu verringern?", ["Mehrwegflaschen und Stoffbeutel nutzen", "Verpackungen richtig in die Wertstoffsammlung geben",
                                                    "Dinge reparieren statt wegwerfen", "Plastik im Wald vergraben"], [0, 1, 2],
      "Vermeiden kommt vor Wiederverwenden und Recyceln. Vergrabener Kunststoff bleibt sehr lange im Boden.", "Vermeiden, wiederverwenden, recyceln")
mc("Mia leitet ein Gas in Bromwasser. Die braune Farbe bleibt. Welches Gas könnte es sein?", ["Methan", "Ethen", "Ethin", "Propen"], 0,
   "Methan ist ein Alkan ohne Mehrfachbindung und entfärbt Bromwasser nicht schnell. Ethen, Ethin und Propen sind ungesättigt.",
   "Welches Gas ist gesättigt?")
mc("Wie viele Isomere gibt es bei den unverzweigten Butenen?", ["2: But-1-en und But-2-en", "1: nur Buten", "3", "4"], 0,
   "Die Doppelbindung kann am Anfang der Kette (C1) oder in der Mitte (C2) liegen.", "Wo kann die Doppelbindung liegen?")
mc("Welcher Stoff ist ein Alkin?", ["Propin (C₃H₄)", "Propen (C₃H₆)", "Propan (C₃H₈)", "Ethen (C₂H₄)"], 0,
   "Alkine haben die Endung -in und die allgemeine Formel CₙH₂ₙ₋₂: Für n = 3 ist das C₃H₄.", "Endung -in")
mc("Was macht ein Katalysator bei der Hydrierung von Ethen?", ["Er beschleunigt die Reaktion und wird nicht verbraucht.",
                                                              "Er liefert den Wasserstoff.", "Er wird zu Ethan.", "Er färbt das Produkt."], 0,
   "Katalysatoren wie Nickel oder Platin senken die Aktivierungsenergie.", "Er wird nicht verbraucht.")
order("Ordne nach der Anzahl der Wasserstoff-Atome, die wenigsten zuerst.", ["Ethin", "Ethen", "Ethan"],
      "Ethin C₂H₂, Ethen C₂H₄, Ethan C₂H₆.", "Dreifach-, Doppel-, Einfachbindung")
mc("Wie gewinnt man in der Industrie Ethen aus langkettigen Alkanen?", ["durch Cracken: lange Moleküle werden in kürzere gespalten",
                                                                       "durch Destillation von Luft", "aus Kalkstein", "durch Elektrolyse von Wasser"], 0,
   "Beim Cracken werden große Alkan-Moleküle mit Hitze und Katalysator zerlegt. Dabei entstehen kürzere Alkane und Alkene wie Ethen.",
   "englisch to crack = spalten")
mc("Welche Form hat das Ethen-Molekül?", ["flach (eben), mit Bindungswinkeln von etwa 120°", "gestreckt (linear) mit 180°",
                                          "räumlich wie ein Tetraeder", "ringförmig"], 0,
   "Alle sechs Atome des Ethens liegen in einer Ebene. Ethin ist linear, Ethan ist räumlich gebaut.", "Die Doppelbindung hält das Molekül flach.")
tf("Ethen und Propen gehören zur selben homologen Reihe.", True,
   "Richtig. Beide sind Alkene mit einer Doppelbindung und unterscheiden sich um eine CH₂-Gruppe.", "Unterschied: CH₂")
calc("Wie groß ist die molare Masse von Ethen (C₂H₄)? C = 12 g/mol, H = 1 g/mol.", "28 g/mol", "M = 2 · 12 + 4 · 1 = 28 g/mol.",
     "Zwei C und vier H")
mc("Welche Aussage über Kunststoff-Tragetaschen aus Polyethen stimmt?", ["Sie bestehen aus sehr langen Kettenmolekülen aus Kohlenstoff und Wasserstoff.",
                                                                         "Sie bestehen aus Ionen.", "Sie enthalten viele Doppelbindungen.",
                                                                         "Sie lösen sich in Wasser auf."], 0,
   "Bei der Polymerisation öffnen sich die Doppelbindungen. Polyethen ist gesättigt und ähnelt einem sehr langen Alkan.",
   "Was passiert mit der Doppelbindung bei der Polymerisation?")
word("Wie heißt das Fachwort für die Anlagerung von Atomen an eine Mehrfachbindung?", ["Addition"],
     "Bei der Addition wird die Doppelbindung zur Einfachbindung.", "Es beginnt mit A.")
word("Wie heißt das Fachwort für die Reaktion, bei der aus vielen Monomeren ein Polymer entsteht?", ["Polymerisation"],
     "Polymerisation: Viele Monomere mit Doppelbindung verknüpfen sich zu einer langen Kette.", "poly = viele")
free("Beschreibe, wie man mit Bromwasser ein Alkan von einem Alken unterscheiden kann, und erkläre die Beobachtung.",
     "Man gibt beide Stoffe getrennt zu Bromwasser und schüttelt. Das Alken entfärbt das braune Bromwasser rasch, weil sich die Brom-Moleküle "
     "an die C-C-Doppelbindung anlagern (Addition). Beim Alkan bleibt die Farbe zunächst erhalten, weil es keine Mehrfachbindung hat "
     "und nur langsam im Licht substituiert wird.",
     ["Durchführung beschrieben", "Alken entfärbt, Alkan nicht", "Addition an die Doppelbindung als Erklärung"])


# ------------------------------------------------------------------ Alkohole (Kl. 10)
new_topic("alkohole", "Alkohole: Ethanol und Alkanole", "10")
mc("Welche funktionelle Gruppe kennzeichnet die Alkohole?", ["die Hydroxygruppe –OH", "die Carboxygruppe –COOH", "die C-C-Doppelbindung",
                                                             "das Hydroxid-Ion OH⁻"], 0,
   "Die Hydroxygruppe ist fest (über eine Elektronenpaarbindung) an ein C-Atom gebunden. Sie ist kein Ion.", "Sie enthält O und H.")
mc("Welche Halbstrukturformel hat Ethanol?", ["CH₃–CH₂–OH", "CH₃–OH", "CH₃–COOH", "CH₂=CH–OH"], 0,
   "Ethanol leitet sich vom Ethan ab: Ein H-Atom ist durch eine Hydroxygruppe ersetzt.", "Zwei C-Atome und eine OH-Gruppe")
formel("Gib die Summenformel von Ethanol an (Schreibweise mit OH-Gruppe).", "C₂H₅OH",
       "Ethanol: C₂H₅OH. Als reine Summenformel schreibt man auch C₂H₆O.", "Ethylgruppe plus Hydroxygruppe", extra=("C2H6O", "C₂H₆O", "CH3CH2OH"))
cloze("Bei der alkoholischen Gärung wandeln ___ Traubenzucker in Ethanol und ___ um.", [["Hefen", "Hefe", "Hefepilze"],
                                                                                         ["Kohlenstoffdioxid", "CO2", "CO₂"]],
      "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂. Das Gas lässt den Brotteig aufgehen und sorgt für Bläschen im Sekt.", "Kleine Pilze, die auch im Brotteig sind")
mc("Welche Gleichung beschreibt die alkoholische Gärung?", ["C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂", "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O",
                                                            "C₂H₄ + H₂O → C₂H₅OH", "C₂H₅OH + O₂ → CH₃COOH + H₂O"], 0,
   "Die zweite Gleichung ist die Zellatmung, die dritte die Addition von Wasser an Ethen, die vierte die Essigsäuregärung.",
   "Aus Zucker entstehen Alkohol und ein Gas.")
tf("Die alkoholische Gärung läuft ohne Sauerstoff ab.", True,
   "Richtig. Hefen gewinnen ohne Sauerstoff Energie, indem sie Zucker zu Ethanol und CO₂ abbauen. Mit Sauerstoff atmen sie.", "anaerob")
mc("Warum enthalten durch Gärung hergestellte Getränke höchstens etwa 15 % Ethanol?", ["Ab dieser Konzentration sterben die Hefen ab.",
                                                                                      "Dann ist der Zucker immer schon verbraucht.",
                                                                                      "Ethanol verdunstet sofort.", "Das ist gesetzlich so festgelegt."], 0,
   "Ethanol ist ein Zellgift, auch für die Hefen. Höhere Gehalte erreicht man nur durch Destillation.", "Ethanol ist ein Zellgift.")
mc("Mit welchem Trennverfahren erhöht man den Ethanolgehalt einer vergorenen Lösung?", ["Destillation", "Filtration", "Dekantieren", "Sieben"], 0,
   "Ethanol siedet bei 78 °C, Wasser bei 100 °C. Beim Destillieren verdampft zuerst vor allem Ethanol.", "Unterschiedliche Siedetemperaturen")
mc("Wie stellt man Ethanol in der Industrie aus Erdöl-Produkten her?", ["durch Addition von Wasser an Ethen", "durch Substitution von Ethan mit Brom",
                                                                       "durch Verbrennen von Methan", "durch Eliminierung von Wasser aus Ethan"], 0,
   "H₂C=CH₂ + H₂O → CH₃–CH₂OH. Die Reaktion braucht einen Katalysator.", "Ethen hat eine Doppelbindung.")
mc("Welches Atom im Ethanol-Molekül trägt eine negative Teilladung (δ−)?", ["das Sauerstoff-Atom", "das H-Atom der Hydroxygruppe",
                                                                           "das C-Atom der Methylgruppe", "keines"], 0,
   "Sauerstoff ist stark elektronegativ. Er zieht die Elektronen der O–H- und der C–O-Bindung an. Das H-Atom der OH-Gruppe ist δ+.",
   "Welches Element ist am elektronegativsten?")
mc("Warum mischt sich Ethanol sowohl mit Wasser als auch mit Benzin?", ["Das Molekül hat einen polaren Teil (OH) und einen unpolaren Teil (C₂H₅).",
                                                                       "Ethanol ist ein Salz.", "Ethanol ist völlig unpolar.", "Ethanol reagiert mit beiden."], 0,
   "Die Hydroxygruppe ist hydrophil, die kurze Ethylgruppe lipophil. Deshalb ist Ethanol ein gutes Lösemittel, etwa für Parfüm.",
   "Schau dir beide Enden des Moleküls an.")
mc("Warum siedet Ethanol (78 °C) viel höher als Ethan (−89 °C)?", ["Zwischen Ethanol-Molekülen bilden sich Wasserstoffbrücken.",
                                                                  "Ethanol-Moleküle sind viel größer als Ethan-Moleküle.", "Ethanol ist ein Ionengitter.",
                                                                  "Ethan hat eine Doppelbindung."], 0,
   "Die OH-Gruppen benachbarter Moleküle ziehen sich stark an. Die Moleküle sind dagegen fast gleich groß.", "Die OH-Gruppe macht den Unterschied.")
tf("Eine Ethanol-Lösung ist basisch, weil Ethanol eine OH-Gruppe enthält.", False,
   "Falsch. Ethanol-Lösung ist neutral. Die Hydroxygruppe ist fest gebunden und bildet keine Hydroxid-Ionen.", "Gruppe oder Ion?")
mc("Wie lautet die allgemeine Formel der Alkanole?", ["CₙH₂ₙ₊₁OH", "CₙH₂ₙ₊₂", "CₙH₂ₙ₊₁COOH", "CₙH₂ₙOH₂"], 0,
   "Ein H-Atom des Alkans CₙH₂ₙ₊₂ wird durch OH ersetzt: CₙH₂ₙ₊₁OH.", "Vom Alkan ein H weg, OH dazu")
match("Ordne jeder Formel den Namen zu.", [["CH₃OH", "Methanol"], ["C₂H₅OH", "Ethanol"], ["C₃H₇OH (OH am Kettenende)", "Propan-1-ol"],
                                          ["C₄H₉OH (OH am Kettenende)", "Butan-1-ol"]],
      "Alkanole heißen wie das Alkan mit der Endung -ol. Die Zahl gibt die Stellung der OH-Gruppe an.", "Alkan + ol")
mc("Wie heißt CH₃–CH(OH)–CH₃ nach IUPAC?", ["Propan-2-ol", "Propan-1-ol", "Propanol-3", "2-Propen"], 0,
   "Die OH-Gruppe sitzt am mittleren, also zweiten C-Atom der Propankette.", "Am wievielten C-Atom sitzt die OH-Gruppe?")
mc("Wie heißt CH₃–CH₂–CH₂–OH nach IUPAC?", ["Propan-1-ol", "Propan-3-ol", "Propan-2-ol", "Propanal"], 0,
   "Man nummeriert so, dass die OH-Gruppe die kleinste Nummer bekommt: 1, nicht 3.", "kleinste Nummer")
mc("Wie heißt CH₃–CH₂–CH(OH)–CH₃ nach IUPAC?", ["Butan-2-ol", "Butan-3-ol", "Butan-1-ol", "Propan-2-ol"], 0,
   "Vier C-Atome: Butan. Von der näheren Seite gezählt sitzt die OH-Gruppe am C2.", "Von welcher Seite zählst du?")
tf("Propan-1-ol und Propan-2-ol sind Isomere.", True,
   "Richtig. Beide haben die Summenformel C₃H₇OH (C₃H₈O), aber die OH-Gruppe sitzt an verschiedenen Stellen.", "gleiche Summenformel?")
short("Wie heißt das Alkanol mit nur einem Kohlenstoff-Atom?", ["Methanol"], "Methanol (CH₃OH) leitet sich vom Methan ab. Es ist sehr giftig.",
      "Vom einfachsten Alkan abgeleitet")
mc("Warum ist Methanol besonders gefährlich?", ["Schon kleine Mengen können zu Erblindung und Tod führen.", "Es ist radioaktiv.",
                                                 "Es explodiert an der Luft.", "Es ist eine starke Säure."], 0,
   "Methanol wird im Körper zu giftigen Stoffen abgebaut. Es riecht und schmeckt ähnlich wie Ethanol und ist deshalb tückisch.",
   "Es greift die Sehnerven an.")
order("Ordne die Alkanole nach steigender Siedetemperatur.", ["Methanol", "Ethanol", "Propan-1-ol", "Butan-1-ol"],
      "Methanol 65 °C, Ethanol 78 °C, Propan-1-ol 97 °C, Butan-1-ol 117 °C. Längere Ketten verstärken die van-der-Waals-Kräfte.",
      "Längere Kette, höhere Siedetemperatur")
mc("Wie ändert sich die Wasserlöslichkeit der Alkanole mit zunehmender Kettenlänge?", ["Sie nimmt ab.", "Sie nimmt zu.", "Sie bleibt gleich.",
                                                                                     "Sie wird unendlich."], 0,
   "Der unpolare Alkylrest wird größer, die eine OH-Gruppe fällt weniger ins Gewicht. Methanol bis Propanol mischen sich unbegrenzt mit Wasser, "
   "Pentanol kaum noch.", "Der unpolare Teil wird größer.")
mc("Was ist ein mehrwertiger Alkohol?", ["ein Alkohol mit mehreren Hydroxygruppen im Molekül", "ein besonders teurer Alkohol",
                                         "ein Alkohol mit langer Kohlenstoffkette", "ein Gemisch aus mehreren Alkoholen"], 0,
   "Glycerin (Propan-1,2,3-triol) hat drei OH-Gruppen, Sorbit sechs.", "Die Zahl der OH-Gruppen")
match("Ordne jedem Alkohol seine Verwendung zu.", [["Glycerin (Propan-1,2,3-triol)", "Feuchthaltemittel in Cremes"],
                                                    ["Sorbit (Hexan-1,2,3,4,5,6-hexol)", "Zuckeraustauschstoff in zuckerfreiem Kaugummi"],
                                                    ["Glykol (Ethan-1,2-diol)", "Frostschutzmittel im Kühlwasser"],
                                                    ["Ethanol", "Lösemittel in Parfüm"]],
      "Mehrwertige Alkohole schmecken oft süß und halten Feuchtigkeit gut fest.", "Zuckerfrei, Frostschutz, Creme, Parfüm")
cloze("Glycerin heißt nach IUPAC Propan-1,2,3-___.", [["triol"]], "Drei OH-Gruppen an den C-Atomen 1, 2 und 3: tri-ol.", "drei OH-Gruppen")
multi("Wofür wird Ethanol verwendet?", ["Desinfektionsmittel", "Lösemittel", "Zusatz im Ottokraftstoff (E10)", "Frostschutz im Trinkwasser"], [0, 1, 2],
      "Ethanol tötet Keime ab, löst viele Stoffe und ist Biokraftstoff. Ins Trinkwasser gehört es nicht.", "Drei Verwendungen stimmen.")
mc("Was bedeutet die Angabe E10 an der Tankstelle?", ["Das Benzin enthält bis zu 10 % Ethanol.", "Das Benzin hat 10 Oktan.",
                                                     "Das Benzin ist zu 10 % Wasser.", "Das Benzin reicht 10 km."], 0,
   "Das Ethanol stammt aus vergorenen Pflanzen wie Getreide oder Zuckerrüben (Bioethanol).", "E steht für Ethanol.")
cloze("Ethanol verbrennt vollständig: C₂H₅OH + 3 O₂ → 2 CO₂ + ___ H₂O", [["3", "drei"]],
      "Ethanol hat 6 H-Atome. Daraus entstehen 3 Wasser-Moleküle.", "Zähle die H-Atome im Ethanol.")
calc("Wie groß ist die molare Masse von Ethanol (C₂H₅OH)? C = 12 g/mol, H = 1 g/mol, O = 16 g/mol.", "46 g/mol",
     "M = 2 · 12 + 6 · 1 + 16 = 46 g/mol.", "Zwei C, sechs H, ein O")
mc("Was ist Brennspiritus?", ["vergälltes Ethanol, das durch Zusätze ungenießbar gemacht wurde", "reines Methanol", "ein Alkan", "Benzin"], 0,
   "Vergällungsmittel schmecken bitter und verhindern, dass man Brennspiritus trinkt.", "Er ist ungenießbar gemacht.")
tf("Ethanol ist ein Zellgift, das besonders das Gehirn von Jugendlichen schädigen kann.", True,
   "Richtig. Das Gehirn entwickelt sich bis ins junge Erwachsenenalter. Darum schützt das Jugendschutzgesetz Kinder und Jugendliche.",
   "Hefen sterben bei etwa 15 % Ethanol.")
mc("Welches Organ baut Ethanol im Körper vor allem ab?", ["die Leber", "die Lunge", "das Herz", "die Haut"], 0,
   "Die Leber baut Ethanol über Zwischenstufen bis zu CO₂ und Wasser ab. Das dauert Stunden.", "Das große Entgiftungsorgan")
word("Wie heißt die funktionelle Gruppe –OH in Alkoholen?", ["Hydroxygruppe", "Hydroxylgruppe", "Hydroxy-Gruppe", "Hydroxyl-Gruppe"],
     "Hydroxy kommt von hydro (Wasserstoff) und oxy (Sauerstoff).", "Es beginnt mit Hydroxy.")
word("Wie lautet die Endung im Namen der Alkanole?", ["-ol", "ol"], "Methanol, Ethanol, Propanol: Die Endung -ol zeigt die Hydroxygruppe an.",
     "Sie steckt in Ethanol.")
mc("Welcher Stoff hat die höchste Siedetemperatur?", ["Glycerin (drei OH-Gruppen)", "Ethanol (eine OH-Gruppe)", "Propan", "Methan"], 0,
   "Glycerin siedet erst bei etwa 290 °C. Drei OH-Gruppen bilden viele Wasserstoffbrücken.", "Mehr OH-Gruppen, mehr Wasserstoffbrücken")
mc("Woran erkennt man im Namen „Ethan-1,2-diol“, wie viele OH-Gruppen das Molekül hat?", ["an der Vorsilbe di vor -ol", "an der Zahl 1",
                                                                                           "am Wortstamm Ethan", "gar nicht"], 0,
   "di-ol bedeutet zwei OH-Gruppen. Die Zahlen 1,2 geben an, an welchen C-Atomen sie sitzen.", "di = zwei")
tf("Alkohole haben eine größere Wasserlöslichkeit als die Alkane mit gleicher Kettenlänge.", True,
   "Richtig. Die polare Hydroxygruppe kann Wasserstoffbrücken zu Wasser-Molekülen bilden.", "Die OH-Gruppe ist hydrophil.")
mc("Jonas gibt einige Tropfen Ethanol und einige Tropfen Hexan jeweils zu Wasser. Was beobachtet er?",
   ["Ethanol mischt sich mit Wasser, Hexan bildet eine eigene Schicht.", "Beide mischen sich mit Wasser.", "Beide bilden eine Schicht.",
    "Hexan mischt sich, Ethanol nicht."], 0,
   "Ethanol ist durch die OH-Gruppe polar genug. Hexan ist unpolar und schwimmt oben.", "Welcher Stoff hat eine OH-Gruppe?")
mc("Welche Beobachtung zeigt, dass beim Verbrennen von Ethanol Wasser entsteht?", ["Ein kaltes Glas über der Flamme beschlägt.",
                                                                                 "Die Flamme ist blau.", "Kalkwasser trübt sich.", "Es riecht nach Essig."], 0,
   "Der Wasserdampf kondensiert am kalten Glas. Kalkwasser würde CO₂ nachweisen, nicht Wasser.", "Kondensation")
match("Ordne die Herstellungswege von Ethanol zu.", [["Hefe und Zuckerlösung", "alkoholische Gärung"], ["Ethen und Wasser mit Katalysator", "Addition"]],
      "Gärung nutzt nachwachsende Rohstoffe, die Addition nutzt Ethen aus dem Erdöl.", "biologisch oder industriell")
mc("Wie viele Kohlenstoff-Atome hat Hexan-1,2,3,4,5,6-hexol (Sorbit)?", ["6", "1", "3", "12"], 0,
   "Hexan: sechs C-Atome. An jedem sitzt eine OH-Gruppe (hexol: sechs OH).", "hex = sechs")
mc("Welche Aussage über die Hydroxygruppe stimmt?", ["Sie ist über eine Elektronenpaarbindung an ein C-Atom gebunden.",
                                                    "Sie ist ein negativ geladenes Ion.", "Sie macht Lösungen basisch.", "Sie enthält Stickstoff."], 0,
   "Hydroxid-Ionen (OH⁻) in Laugen und die Hydroxygruppe (–OH) in Alkoholen sind verschiedene Dinge.", "Ion oder Molekülteil?")
mc("Wie heißt die Stoffklasse, die entsteht, wenn man in einem Alkan-Molekül ein H-Atom durch eine OH-Gruppe ersetzt?",
   ["Alkanole", "Alkene", "Alkansäuren", "Alkine"], 0,
   "Alkanole sind einwertige Alkohole, die sich von den Alkanen ableiten: Methanol, Ethanol, Propanol ...", "Alkan + ol")
tf("Reines Ethanol leitet den elektrischen Strom gut.", False,
   "Falsch. Ethanol besteht aus Molekülen und bildet keine Ionen. Ohne frei bewegliche Ladungsträger gibt es keinen Strom.",
   "Gibt es Ionen im Ethanol?")
mc("Warum wirken Lösungen mit etwa 70 % Ethanol desinfizierend?", ["Ethanol zerstört Hüllen und Eiweiße von Bakterien.",
                                                                  "Ethanol kühlt die Bakterien ein.", "Ethanol färbt die Bakterien.",
                                                                  "Ethanol macht die Hände basisch."], 0,
   "Ethanol dringt in die Zellen ein und verändert deren Eiweiße. Die Keime sterben ab.", "Ethanol ist ein Zellgift.")
num("Welche Stoffmenge sind 92 g Ethanol? M(C₂H₅OH) = 46 g/mol.", ["2 mol"], "n = m : M = 92 g : 46 g/mol = 2 mol.", "n = m : M")
mc("Warum geht ein Hefeteig in der Wärme auf?", ["Hefen vergären Zucker, das entstehende Kohlenstoffdioxid bildet Bläschen.",
                                                "Die Wärme dehnt das Mehl aus.", "Das Wasser verdampft sofort.", "Hefen bilden Sauerstoff."], 0,
   "Die Gasbläschen lockern den Teig. Das wenige Ethanol verdampft später beim Backen.", "Ein Gas entsteht bei der Gärung.")
mc("Welche Halbstrukturformel gehört zu Glycerin (Propan-1,2,3-triol)?", ["CH₂OH–CHOH–CH₂OH", "CH₃–CHOH–CH₃", "CH₂OH–CH₂OH",
                                                                         "CH₃–CH₂–CH₂OH"], 0,
   "An jedem der drei C-Atome sitzt eine OH-Gruppe. CH₂OH–CH₂OH ist Glykol, die anderen sind Propanole.", "Drei C-Atome, drei OH-Gruppen")
free("Erkläre am Bau des Ethanol-Moleküls, warum Ethanol sich mit Wasser mischt und trotzdem Fett lösen kann. Verwende die Begriffe "
     "Hydroxygruppe, polar, unpolar, Teilladung.",
     "Ethanol (CH₃–CH₂–OH) besteht aus einer unpolaren Ethylgruppe und einer polaren Hydroxygruppe. Am Sauerstoff-Atom liegt eine negative, "
     "am H-Atom der OH-Gruppe eine positive Teilladung. Die Hydroxygruppe kann Wasserstoffbrücken zu Wasser-Molekülen bilden, darum mischt "
     "sich Ethanol mit Wasser. Die unpolare Ethylgruppe zieht über van-der-Waals-Kräfte unpolare Stoffe wie Fett an.",
     ["polare Hydroxygruppe mit Teilladungen", "unpolarer Alkylrest", "Wasserstoffbrücken zu Wasser", "Fettlöslichkeit durch unpolaren Teil"])


# ------------------------------------------------------------------ Carbonsäuren (Kl. 10)
new_topic("carbonsaeuren", "Carbonsäuren: Ethansäure und ihre Verwandten", "10")
mc("Welche funktionelle Gruppe kennzeichnet die Carbonsäuren?", ["die Carboxygruppe –COOH", "die Hydroxygruppe –OH", "die C-C-Dreifachbindung",
                                                                  "die Aminogruppe –NH₂"], 0,
   "Die Carboxygruppe besteht aus einem C-Atom mit einer C=O-Doppelbindung und einer OH-Gruppe.", "carbo + oxy")
mc("Welche Halbstrukturformel hat Ethansäure (Essigsäure)?", ["CH₃–COOH", "CH₃–CH₂–OH", "H–COOH", "CH₃–CH₂–COOH"], 0,
   "Ethansäure hat zwei C-Atome. Das zweite gehört zur Carboxygruppe.", "Zwei C-Atome insgesamt")
formel("Gib die Formel von Ethansäure in der Schreibweise mit Carboxygruppe an.", "CH₃COOH",
       "CH₃COOH. Als Summenformel schreibt man auch C₂H₄O₂.", "Methylgruppe plus Carboxygruppe", extra=("C2H4O2", "C₂H₄O₂", "CH3-COOH"))
mc("Wie heißt Ethansäure im Alltag?", ["Essigsäure", "Ameisensäure", "Zitronensäure", "Milchsäure"], 0,
   "Speiseessig ist eine verdünnte Ethansäure-Lösung mit mindestens 5 % Essigsäure.", "Sie steckt im Salatdressing.")
cloze("Bei der Essigsäuregärung oxidieren Essigsäurebakterien ___ mit Sauerstoff zu Ethansäure und Wasser.", [["Ethanol", "Alkohol"]],
      "C₂H₅OH + O₂ → CH₃COOH + H₂O. Darum wird offener Wein mit der Zeit sauer.", "Woraus wird Weinessig gemacht?")
mc("Welche Gleichung beschreibt die Essigsäuregärung?", ["C₂H₅OH + O₂ → CH₃COOH + H₂O", "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂",
                                                         "CH₃COOH + NaOH → CH₃COONa + H₂O", "C₂H₄ + H₂O → C₂H₅OH"], 0,
   "Die zweite Gleichung ist die alkoholische Gärung, die dritte eine Neutralisation, die vierte eine Addition.", "Ausgangsstoff ist Ethanol.")
tf("Die Essigsäuregärung braucht Sauerstoff.", True,
   "Richtig. Anders als die alkoholische Gärung läuft sie nur mit Sauerstoff aus der Luft (aerob).", "Offener oder verschlossener Wein?")
mc("Warum wird eine offene Weinflasche nach einigen Tagen sauer?", ["Bakterien wandeln Ethanol mit Luftsauerstoff in Essigsäure um.",
                                                                  "Der Zucker wird zu Salz.", "Das Wasser verdunstet und wird sauer.",
                                                                  "Das Glas gibt Säure ab."], 0,
   "Essigsäurebakterien sind überall in der Luft. Sie brauchen Ethanol und Sauerstoff.", "Essigsäuregärung")
mc("Welches Atom der Carboxygruppe trägt eine positive Teilladung und kann als Proton abgegeben werden?", ["das H-Atom der OH-Gruppe",
                                                                                                          "ein H-Atom der Methylgruppe",
                                                                                                          "das C-Atom der Methylgruppe",
                                                                                                          "das O-Atom der C=O-Gruppe"], 0,
   "Die beiden O-Atome ziehen Elektronen an. Das H-Atom der OH-Gruppe ist stark positiv teilgeladen und wird als H⁺ abgegeben.",
   "Nur ein H-Atom ist sauer.")
mc("Welchen pH-Wert hat Speiseessig ungefähr?", ["etwa 2,5 bis 3", "etwa 7", "etwa 10", "etwa 13"], 0,
   "Speiseessig ist sauer, Universalindikator färbt sich orange bis rot.", "Essig ist sauer.")
mc("Welche Teilchen sind in einer Ethansäure-Lösung für die saure Wirkung verantwortlich?", ["Oxonium-Ionen (H₃O⁺)", "Hydroxid-Ionen (OH⁻)",
                                                                                            "Natrium-Ionen", "Ethanol-Moleküle"], 0,
   "CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺. Die Oxonium-Ionen machen die Lösung sauer.", "Sauer wird es durch H⁺ bzw. H₃O⁺.")
mc("Warum nennt man Ethansäure eine schwache Säure?", ["Nur ein kleiner Teil der Moleküle gibt in Wasser Protonen ab.",
                                                       "Sie riecht nur schwach.", "Sie ist immer stark verdünnt.", "Sie hat nur ein C-Atom."], 0,
   "In Essig liegt der größte Teil als CH₃COOH-Moleküle vor. Salzsäure gibt dagegen fast alle Protonen ab.", "Wie viele Moleküle reagieren?")
tf("Ethansäure-Lösung leitet den elektrischen Strom, reine Ethansäure dagegen kaum.", True,
   "Richtig. Erst in Wasser entstehen Ionen (Acetat- und Oxonium-Ionen), die den Strom leiten.", "Wo entstehen Ionen?")
cloze("Die Salze der Ethansäure heißen Ethanoate oder ___.", [["Acetate", "Acetat", "Azetate"]],
      "Zum Beispiel Natriumacetat (CH₃COONa) oder Calciumacetat.", "von lateinisch acetum = Essig")
mc("Was entsteht, wenn Ethansäure-Lösung mit Magnesium reagiert?", ["Magnesiumacetat und Wasserstoff", "Magnesiumoxid und Wasser",
                                                                     "Magnesiumcarbonat und Sauerstoff", "nur Wasser"], 0,
   "2 CH₃COOH + Mg → (CH₃COO)₂Mg + H₂. Wie bei anderen sauren Lösungen bilden unedle Metalle ein Salz und Wasserstoff.",
   "Säure + unedles Metall")
mc("Wie weist man das Gas nach, das bei der Reaktion von Essig mit Magnesium entsteht?", ["Knallgasprobe", "Kalkwasserprobe", "Glimmspanprobe",
                                                                                        "Bromwasser"], 0,
   "Es entsteht Wasserstoff. Hält man das Reagenzglas an eine Flamme, gibt es einen pfeifenden Knall.", "Welches Gas entsteht mit unedlen Metallen?")
mc("Was beobachtet man, wenn man Essig auf Kalk (Calciumcarbonat) tropft?", ["Es schäumt, weil Kohlenstoffdioxid entsteht.",
                                                                            "Es entsteht ein brennbares Gas.", "Der Kalk wird blau.", "Nichts."], 0,
   "2 CH₃COOH + CaCO₃ → (CH₃COO)₂Ca + H₂O + CO₂. Das Calciumacetat ist löslich, der Kalk verschwindet.", "Säure und Carbonat")
mc("Warum kann man mit Essig einen Wasserkocher entkalken?", ["Die Säure wandelt den unlöslichen Kalk in ein lösliches Salz um.",
                                                             "Essig schmilzt den Kalk.", "Essig verdünnt den Kalk.", "Essig färbt den Kalk unsichtbar."], 0,
   "Aus Calciumcarbonat wird lösliches Calciumacetat, dazu entstehen Wasser und CO₂.", "Was passiert mit Kalk in Säure?")
cloze("Ethansäure + Natronlauge → Natriumacetat + ___", [["Wasser"]],
      "CH₃COOH + NaOH → CH₃COONa + H₂O. Das ist eine Neutralisation.", "Säure + Lauge → Salz + ...")
mc("Was steckt in vielen wiederverwendbaren Wärmekissen?", ["eine übersättigte Natriumacetat-Lösung", "Essigsäure", "Ethanol", "Kochsalz"], 0,
   "Beim Knicken des Metallplättchens kristallisiert das Natriumacetat schlagartig aus und gibt dabei Wärme ab. Im heißen Wasser löst es sich wieder.",
   "Ein Salz der Essigsäure")
mc("Wie lautet die allgemeine Formel der Alkansäuren?", ["CₙH₂ₙ₊₁COOH", "CₙH₂ₙ₊₁OH", "CₙH₂ₙ₊₂", "CₙH₂ₙ"], 0,
   "Zum Beispiel Ethansäure: n = 1, CH₃COOH. Bei Methansäure ist n = 0: HCOOH.", "Alkylrest plus Carboxygruppe")
match("Ordne jeder Formel den IUPAC-Namen zu.", [["HCOOH", "Methansäure"], ["CH₃COOH", "Ethansäure"], ["C₂H₅COOH", "Propansäure"],
                                                 ["C₃H₇COOH", "Butansäure"]],
      "Das C-Atom der Carboxygruppe zählt mit. C₂H₅COOH hat also drei C-Atome: Propansäure.", "Zähle alle C-Atome.")
match("Ordne jeder Säure ihren Trivialnamen zu.", [["Methansäure", "Ameisensäure"], ["Ethansäure", "Essigsäure"], ["Butansäure", "Buttersäure"]],
      "Trivialnamen sind alte Alltagsnamen. Sie verraten oft, wo die Säure vorkommt.", "Ameisen, Essig, Butter")
mc("Wo kommt Methansäure (Ameisensäure) natürlich vor?", ["in Ameisen und Brennnesseln", "in Zitronen", "im Magensaft", "in Sprudelwasser"], 0,
   "Ameisen versprühen sie zur Abwehr, Brennnesselhaare spritzen sie in die Haut. Sie wird auch als Entkalker verwendet.", "Der Name hilft.")
mc("Nach welcher Säure riecht ranzige Butter?", ["Butansäure", "Ethansäure", "Methansäure", "Citronensäure"], 0,
   "Butansäure (Buttersäure) entsteht, wenn Butterfett zersetzt wird. Sie riecht auch in Schweiß unangenehm.", "Der Trivialname verrät es.")
match("Ordne jeder Carbonsäure ihr natürliches Vorkommen zu.", [["Citronensäure", "Zitrusfrüchte"], ["Milchsäure", "Joghurt und Sauerkraut"],
                                              ["Oxalsäure", "Rhabarber"], ["Weinsäure", "Weintrauben"]],
      "Diese Säuren enthalten alle Carboxygruppen und kommen in Lebensmitteln vor.", "Der Name hilft oft.")
mc("Welche Aufgabe hat Propansäure (E 280) in Brot?", ["Sie hemmt Schimmelpilze und macht Brot länger haltbar.", "Sie färbt das Brot.",
                                                      "Sie macht das Brot süß.", "Sie lässt den Teig aufgehen."], 0,
   "Einige Carbonsäuren und ihre Salze sind zugelassene Konservierungsstoffe, etwa Propansäure, Sorbinsäure und Benzoesäure.",
   "E-Nummern zwischen 200 und 299")
mc("Was sind Fettsäuren?", ["langkettige Carbonsäuren, die in Fetten gebunden sind", "Säuren aus Fett und Salz", "kurzkettige Alkohole",
                            "anorganische Säuren"], 0,
   "Beispiele sind Palmitinsäure (16 C-Atome) und Stearinsäure (18 C-Atome). Ölsäure hat zusätzlich eine Doppelbindung.", "lange Ketten")
tf("Langkettige Fettsäuren wie Stearinsäure lösen sich sehr gut in Wasser.", False,
   "Falsch. Der lange unpolare Rest überwiegt. Nur kurzkettige Carbonsäuren wie Ethansäure mischen sich gut mit Wasser.", "polare und unpolare Anteile")
mc("Warum siedet Ethansäure (118 °C) höher als Ethanol (78 °C)?", ["Ethansäure-Moleküle bilden mehr und stärkere Wasserstoffbrücken.",
                                                                  "Ethansäure ist ein Salz.", "Ethansäure ist ein Alkan.", "Ethansäure ist leichter."], 0,
   "Die Carboxygruppe hat zwei O-Atome und eine stark polare OH-Gruppe. Je zwei Moleküle können sich doppelt verbinden.", "Zwei O-Atome in der Carboxygruppe")
mc("Was ist Eisessig?", ["reine, wasserfreie Ethansäure, die schon bei 17 °C erstarrt", "gefrorener Speiseessig", "Essig mit Eiswürfeln",
                         "eine Lösung von Essig in Ethanol"], 0,
   "Reine Ethansäure erstarrt bei 17 °C zu eisartigen Kristallen. Sie ist stark ätzend.", "Name nach dem Aussehen")
mc("Welche Gefahr geht von Essigessenz (etwa 25 % Ethansäure) aus?", ["Sie verursacht Verätzungen an Haut und Augen.", "Sie ist explosiv.",
                                                                    "Sie ist radioaktiv.", "Sie hat keine Gefahren."], 0,
   "Konzentrierte Säuren sind ätzend. Essigessenz verdünnt man vor dem Gebrauch und bewahrt sie außer Reichweite von Kindern auf.",
   "Konzentration zählt.")
multi("Welche Eigenschaften hat eine Ethansäure-Lösung?", ["Sie färbt Universalindikator rot bis orange.", "Sie reagiert mit Magnesium unter Gasentwicklung.",
                                                          "Sie leitet den elektrischen Strom.", "Sie färbt Universalindikator blau."], [0, 1, 2],
      "Das sind typische Eigenschaften saurer Lösungen. Blau zeigt basische Lösungen an.", "Typische Eigenschaften saurer Lösungen")
order("Ordne nach steigendem Sauerstoffanteil im Molekül.", ["Ethan", "Ethanol", "Ethansäure"],
      "Ethan (C₂H₆) hat kein O-Atom, Ethanol (C₂H₅OH) eines in der Hydroxygruppe, Ethansäure (CH₃COOH) zwei in der Carboxygruppe.", "Zähle die O-Atome.")
calc("Wie groß ist die molare Masse von Ethansäure (CH₃COOH)? C = 12 g/mol, H = 1 g/mol, O = 16 g/mol.", "60 g/mol",
     "M = 2 · 12 + 4 · 1 + 2 · 16 = 60 g/mol.", "Zwei C, vier H, zwei O")
num("Wie viel Gramm Ethansäure sind in 1 kg Speiseessig mit 5 % Ethansäure enthalten?", G("50"),
    "5 % von 1000 g sind 50 g.", "5 % von 1000 g")
num("Welche Stoffmenge sind 30 g Ethansäure? M(CH₃COOH) = 60 g/mol.", ["0,5 mol"], "n = m : M = 30 g : 60 g/mol = 0,5 mol.", "n = m : M")
word("Wie heißt die funktionelle Gruppe –COOH?", ["Carboxygruppe", "Carboxylgruppe", "Carboxy-Gruppe", "Carboxyl-Gruppe"],
     "Carboxy setzt sich aus carbonyl (C=O) und hydroxy (–OH) zusammen.", "Es beginnt mit Carboxy.")
short("Wie heißt das Salz aus Ethansäure und Natronlauge?", ["Natriumacetat", "Natriumethanoat", "Natriumazetat"],
      "CH₃COOH + NaOH → CH₃COONa + H₂O. Das Salz heißt Natriumacetat oder Natriumethanoat.", "Natrium + Salzname der Essigsäure")
mc("Lea gibt einige Tropfen Essig in Rotkohlsaft. Welche Farbe erwartet sie?", ["rot bis rosa", "blau", "grün", "gelb"], 0,
   "Rotkohlsaft ist ein Indikator: sauer rot, neutral violett, basisch blau bis grün.", "Essig ist sauer.")
tf("Carbonsäuren gehören zu den organischen Verbindungen.", True,
   "Richtig. Sie enthalten Kohlenstoff-Ketten mit einer Carboxygruppe.", "Kohlenstoffketten")
mc("Wie viele Kohlenstoff-Atome hat Butansäure?", ["4", "3", "5", "2"], 0, "But- steht für vier C-Atome, das Carboxy-C zählt mit: C₃H₇COOH.",
   "But- wie bei Butan")
mc("Welche Aussage über Methansäure stimmt?", ["Sie ist die einfachste Carbonsäure, HCOOH.", "Sie hat zwei C-Atome.", "Sie ist ein Alkohol.",
                                              "Sie ist basisch."], 0,
   "An der Carboxygruppe hängt nur ein H-Atom. Sie ist etwas stärker sauer als Ethansäure.", "Meth- heißt ein C-Atom.")
match("Ordne zu: Alkohol oder Carbonsäure?", [["Propan-1-ol", "Alkohol"], ["Propansäure", "Carbonsäure"]],
      "-ol zeigt die Hydroxygruppe, -säure die Carboxygruppe.", "Endung -ol oder -säure")
mc("Was passiert mit dem pH-Wert, wenn man Essig mit viel Wasser verdünnt?", ["Er steigt in Richtung 7.", "Er sinkt unter 0.",
                                                                             "Er bleibt genau gleich.", "Er steigt über 7."], 0,
   "Verdünnen senkt die Konzentration der Oxonium-Ionen. Die Lösung wird weniger sauer, aber nie basisch.", "weniger sauer")
mc("Welcher Stoff ist der Ausgangsstoff für Weinessig?", ["Wein (Ethanol)", "Ameisen", "Kalk", "Erdgas"], 0,
   "Essigsäurebakterien wandeln das Ethanol im Wein zu Essigsäure um.", "Der Name verrät es.")
tf("Die Carboxygruppe enthält eine C=O-Doppelbindung und eine OH-Gruppe.", True,
   "Richtig. Beide sitzen am selben C-Atom: –C(=O)–OH, kurz –COOH.", "Carbonyl + Hydroxy")
mc("Welche Carbonsäure versteckt sich hinter der Angabe E 330 auf vielen Lebensmitteln?", ["Citronensäure", "Ameisensäure", "Buttersäure",
                                                                                           "Stearinsäure"], 0,
   "Citronensäure wird als Säuerungsmittel verwendet. Sie ist auch in vielen Entkalkern enthalten.", "Sie kommt in Zitronen vor.")
free("Beschreibe zwei Versuche, mit denen du zeigen kannst, dass eine Ethansäure-Lösung typische Eigenschaften einer sauren Lösung hat. "
     "Gib jeweils Beobachtung und Wortgleichung an.",
     "1. Magnesiumband in Ethansäure-Lösung: Es bilden sich Gasbläschen, die Knallgasprobe ist positiv. Ethansäure + Magnesium → "
     "Magnesiumacetat + Wasserstoff. 2. Kalk (Calciumcarbonat) in Ethansäure-Lösung: Es schäumt, das Gas trübt Kalkwasser. "
     "Ethansäure + Calciumcarbonat → Calciumacetat + Wasser + Kohlenstoffdioxid. Auch möglich: Universalindikator wird rot.",
     ["zwei passende Versuche", "Beobachtungen", "Nachweis der Gase", "Wortgleichungen"])


# ------------------------------------------------------------------ Ammoniak und Säure-Base-Theorie nach Brønsted (Kl. 10)
new_topic("bronsted", "Ammoniak und Säure-Base-Reaktionen nach Brønsted", "10")
formel("Gib die Formel von Ammoniak an.", "NH₃", "Ein Stickstoff-Atom ist mit drei Wasserstoff-Atomen verbunden.", "Stickstoff und drei H")
multi("Welche Eigenschaften hat Ammoniak?", ["farbloses Gas", "stechender Geruch", "sehr gut wasserlöslich", "dichter als Luft"], [0, 1, 2],
      "Ammoniak (M = 17 g/mol) ist leichter als Luft (etwa 29 g/mol). Es ist giftig und reizt Augen und Atemwege.", "Drei Aussagen stimmen.")
mc("Wo riecht man Ammoniak im Alltag?", ["im Stall und bei Gülle", "an frischen Zitronen", "an einer Kerzenflamme", "an frischem Brot"], 0,
   "Ammoniak entsteht, wenn Bakterien Eiweiße und Harnstoff abbauen.", "Tierhaltung")
mc("Wofür wird der größte Teil des Ammoniaks verwendet?", ["zur Herstellung von Düngemitteln", "als Treibstoff für Autos",
                                                           "als Speisewürze", "zum Löschen von Bränden"], 0,
   "Aus Ammoniak stellt man Stickstoffdünger wie Ammoniumnitrat und Harnstoff her. Er sichert die Ernährung vieler Menschen.", "Landwirtschaft")
mc("Wie heißt das großtechnische Verfahren zur Herstellung von Ammoniak aus Stickstoff und Wasserstoff?", ["Haber-Bosch-Verfahren", "Hochofenprozess",
                                                                                                         "Destillation", "Elektrolyse"], 0,
   "N₂ + 3 H₂ ⇌ 2 NH₃. Das Verfahren arbeitet bei hohem Druck, etwa 450 °C und mit einem Eisenkatalysator.", "Zwei Chemiker gaben ihm den Namen.")
cloze("Ammoniak-Synthese: N₂ + ___ H₂ ⇌ 2 NH₃", [["3", "drei"]], "Rechts stehen 2 · 3 = 6 H-Atome, also braucht man links 3 H₂.", "Zähle die H-Atome rechts.")
mc("Wie ist das Ammoniak-Molekül gebaut?", ["pyramidenförmig mit einem freien Elektronenpaar am Stickstoff-Atom",
                                            "flach und dreieckig ohne freies Elektronenpaar", "linear wie CO₂", "ringförmig"], 0,
   "Die drei N–H-Bindungen und das freie Elektronenpaar stoßen sich ab. Das Molekül hat die Form einer dreiseitigen Pyramide.",
   "Stickstoff hat fünf Valenzelektronen, drei sind in Bindungen.")
mc("Welches Atom im Ammoniak-Molekül trägt die negative Teilladung?", ["das Stickstoff-Atom", "ein Wasserstoff-Atom", "alle gleichmäßig", "keines"], 0,
   "Stickstoff ist elektronegativer als Wasserstoff. Die H-Atome sind δ+, das N-Atom ist δ−.", "Vergleiche die Elektronegativität.")
tf("Das Ammoniak-Molekül ist ein Dipol.", True,
   "Richtig. Die Bindungen sind polar, und wegen der Pyramidenform heben sich die Ladungsverschiebungen nicht auf.", "Pyramide, nicht linear")
mc("Was zeigt der Springbrunnenversuch mit Ammoniak?", ["Ammoniak löst sich extrem gut in Wasser.", "Ammoniak ist brennbar.",
                                                        "Ammoniak ist schwerer als Luft.", "Ammoniak ist unlöslich."], 0,
   "Ein paar Tropfen Wasser lösen so viel Ammoniak, dass im Kolben ein Unterdruck entsteht. Das Wasser schießt als Springbrunnen hinein.",
   "Unterdruck im Kolben")
mc("Welche Farbe zeigt Phenolphthalein im Springbrunnenversuch mit Ammoniak?", ["pink (rotviolett)", "farblos", "gelb", "grün"], 0,
   "Ammoniak-Lösung ist basisch. Phenolphthalein ist in sauren und neutralen Lösungen farblos, in basischen pink.", "Ammoniak-Lösung ist basisch.")
mc("Was ist nach Brønsted eine Säure?", ["ein Teilchen, das Protonen abgibt (Protonendonator)", "ein Teilchen, das Protonen aufnimmt",
                                         "ein Stoff, der Hydroxid-Ionen bildet", "ein Stoff, der sauer schmeckt"], 0,
   "Brønsted betrachtet Teilchen. Eine Säure gibt ein Proton (H⁺) an ein anderes Teilchen ab.", "Donator = Spender")
mc("Was ist nach Brønsted eine Base?", ["ein Teilchen, das Protonen aufnimmt (Protonenakzeptor)", "ein Teilchen, das Protonen abgibt",
                                        "ein Stoff, der sauer ist", "ein Metall-Atom"], 0,
   "Eine Base braucht ein freies Elektronenpaar, an das sie das Proton binden kann, zum Beispiel NH₃ oder OH⁻.", "Akzeptor = Empfänger")
match("Ordne die Begriffe der Säure-Base-Theorie nach Brønsted zu.", [["Protonendonator", "Brønsted-Säure"], ["Protonenakzeptor", "Brønsted-Base"],
                                 ["Protonenübertragung", "Säure-Base-Reaktion (Protolyse)"]],
      "Bei jeder Säure-Base-Reaktion nach Brønsted wandert ein Proton von der Säure zur Base.", "Donator gibt, Akzeptor nimmt.")
tf("Eine Brønsted-Säure kann nur reagieren, wenn gleichzeitig eine Base das Proton aufnimmt.", True,
   "Richtig. Protonen liegen nie frei vor. Säure und Base reagieren immer gemeinsam (Donator-Akzeptor-Prinzip).", "Donator und Akzeptor")
cloze("Chlorwasserstoff reagiert mit Wasser: HCl + H₂O → ___ + Cl⁻", [["H3O+", "H₃O⁺", "H3O⁺", "Oxonium-Ion", "Oxoniumion"]],
      "Das HCl-Molekül gibt ein Proton an ein Wasser-Molekül ab. Es entsteht ein Oxonium-Ion.", "Wasser nimmt ein Proton auf.")
mc("Welches Teilchen ist bei HCl + H₂O → H₃O⁺ + Cl⁻ die Brønsted-Base?", ["das Wasser-Molekül", "das HCl-Molekül", "das Chlorid-Ion",
                                                                        "das Oxonium-Ion"], 0,
   "Das Wasser-Molekül nimmt das Proton auf und wird zum Oxonium-Ion.", "Wer nimmt das Proton auf?")
mc("Welches Teilchen ist bei NH₃ + H₂O ⇌ NH₄⁺ + OH⁻ die Brønsted-Säure?", ["das Wasser-Molekül", "das Ammoniak-Molekül", "das Ammonium-Ion",
                                                                          "das Hydroxid-Ion"], 0,
   "Hier gibt das Wasser-Molekül ein Proton an das Ammoniak-Molekül ab. Wasser wirkt also als Säure.", "Wer gibt das Proton ab?")
cloze("Ammoniak reagiert mit Wasser: NH₃ + H₂O ⇌ NH₄⁺ + ___", [["OH-", "OH⁻", "Hydroxid-Ion", "Hydroxidion"]],
      "Es entstehen Ammonium-Ionen und Hydroxid-Ionen. Deshalb ist Ammoniak-Lösung basisch.", "Was bleibt vom Wasser übrig?")
formel("Gib die Formel des Ammonium-Ions an.", "NH₄⁺", "Ammoniak nimmt ein Proton auf: NH₃ + H⁺ → NH₄⁺.", "Ammoniak plus ein Proton",
       extra=("NH4+",))
formel("Gib die Formel des Oxonium-Ions an.", "H₃O⁺", "Ein Wasser-Molekül hat ein Proton aufgenommen: H₂O + H⁺ → H₃O⁺.", "Wasser plus ein Proton",
       extra=("H3O+",))
mc("Was beobachtet man, wenn sich Chlorwasserstoff-Gas und Ammoniak-Gas treffen?", ["Es bildet sich weißer Rauch.", "Es entsteht eine blaue Flamme.",
                                                                                     "Es entsteht ein brauner Niederschlag.", "Es passiert nichts."], 0,
   "HCl + NH₃ → NH₄Cl. Der weiße Rauch besteht aus feinen Ammoniumchlorid-Kristallen.", "Es entsteht ein festes Salz.")
short("Wie heißt das Salz, das aus Ammoniak und Chlorwasserstoff entsteht?", ["Ammoniumchlorid", "Salmiak", "NH4Cl"],
      "NH₃ + HCl → NH₄Cl. Ammoniumchlorid heißt auch Salmiak.", "Ammonium + Chlorid")
mc("Welche Teilchen bilden die korrespondierenden Säure-Base-Paare bei HCl + NH₃ → NH₄⁺ + Cl⁻?", ["HCl/Cl⁻ und NH₄⁺/NH₃",
                                                                                                "HCl/NH₃ und NH₄⁺/Cl⁻", "HCl/NH₄⁺ und NH₃/Cl⁻",
                                                                                                "es gibt keine Paare"], 0,
   "Ein korrespondierendes Paar unterscheidet sich genau um ein Proton: HCl gibt ein Proton ab und wird zu Cl⁻, NH₃ nimmt eines auf und wird NH₄⁺.",
   "Paarpartner unterscheiden sich um ein H⁺.")
match("Ordne jeder Brønsted-Säure ihre korrespondierende Base zu.", [["HCl", "Cl⁻"], ["H₃O⁺", "H₂O"], ["NH₄⁺", "NH₃"], ["H₂O", "OH⁻"]],
      "Die korrespondierende Base ist das, was nach Abgabe eines Protons übrig bleibt.", "Ein H⁺ weniger")
mc("Was ist ein Ampholyt?", ["ein Teilchen, das je nach Partner als Säure oder als Base reagieren kann", "ein besonders starkes Salz",
                             "ein Teilchen ohne Elektronen", "ein Indikator"], 0,
   "Das Wasser-Molekül ist ein Ampholyt: Mit HCl ist es Base, mit NH₃ ist es Säure.", "griechisch amphoteros = beides")
tf("Das Wasser-Molekül kann sowohl Protonen abgeben als auch aufnehmen.", True,
   "Richtig. Wasser ist ein Ampholyt. Es kann zu H₃O⁺ oder zu OH⁻ werden.", "Ampholyt")
mc("Wie unterscheidet sich das Säurekonzept von Arrhenius von dem nach Brønsted?",
   ["Arrhenius beschreibt Stoffe, die in Wasser H⁺- bzw. OH⁻-Ionen bilden, Brønsted beschreibt Teilchen als Protonendonatoren und -akzeptoren.",
    "Beide sind genau gleich.", "Brønsted kennt keine Basen.", "Arrhenius betrachtet nur Gase."], 0,
   "Nach Brønsted kann auch Ammoniak ohne OH-Gruppe eine Base sein, weil es Protonen aufnimmt.", "Stoffebene und Teilchenebene")
tf("Nach Brønsted ist das Ammoniak-Molekül eine Base, obwohl es keine Hydroxid-Ionen enthält.", True,
   "Richtig. Es nimmt mit seinem freien Elektronenpaar ein Proton auf.", "Protonenakzeptor")
mc("Wie weist man Ammonium-Ionen in einem Salz nach?", ["Mit Natronlauge erwärmen: Entweichendes Ammoniak färbt feuchtes Indikatorpapier blau.",
                                                        "Mit Kalkwasser: Die Lösung wird trüb.", "Mit einem glimmenden Span: Er flammt auf.",
                                                        "Mit Bromwasser: Es wird entfärbt."], 0,
   "NH₄⁺ + OH⁻ → NH₃ + H₂O. Das Ammoniak-Gas ist am Geruch und am Farbumschlag des feuchten Indikatorpapiers zu erkennen.",
   "Eine Lauge setzt Ammoniak frei.")
order("Bringe die Schritte des Ammonium-Nachweises in die richtige Reihenfolge.",
      ["Probe in ein Reagenzglas geben", "Natronlauge zugeben", "vorsichtig erwärmen", "feuchtes Indikatorpapier über die Öffnung halten",
       "Blaufärbung zeigt Ammonium-Ionen an"],
      "Die Lauge entreißt den Ammonium-Ionen ein Proton. Das Ammoniak entweicht beim Erwärmen.", "Lauge vor dem Erwärmen")
mc("Was beobachtet man beim Erhitzen von Ammoniumchlorid im Reagenzglas?", ["Es verschwindet unten und setzt sich weiter oben als weißer Belag wieder ab.",
                                                                            "Es wird schwarz.", "Es schmilzt zu einer blauen Flüssigkeit.",
                                                                            "Es bleibt unverändert."], 0,
   "NH₄Cl zerfällt beim Erhitzen in NH₃ und HCl. Im kühleren Teil des Glases verbinden sich beide wieder zu NH₄Cl.", "Zerfall und Rückbildung")
tf("Der Zerfall von Ammoniumchlorid beim Erhitzen ist umkehrbar.", True,
   "Richtig. NH₄Cl ⇌ NH₃ + HCl. Beim Abkühlen bildet sich wieder Ammoniumchlorid.", "Was passiert im kühleren Teil des Glases?")
mc("Welche Reaktion läuft nach Brønsted bei jeder Neutralisation einer sauren mit einer basischen Lösung ab?", ["H₃O⁺ + OH⁻ → 2 H₂O",
                                                                                                             "Na⁺ + Cl⁻ → NaCl", "H₂ + O₂ → H₂O₂",
                                                                                                             "NH₃ + H₂O → NH₄⁺ + OH⁻"], 0,
   "Das Oxonium-Ion gibt ein Proton an das Hydroxid-Ion ab. Es entstehen zwei Wasser-Moleküle.", "Oxonium- und Hydroxid-Ionen")
mc("Welche Teilchen verursachen die basische Reaktion einer Ammoniak-Lösung?", ["Hydroxid-Ionen", "Ammonium-Ionen", "Chlorid-Ionen", "Oxonium-Ionen"], 0,
   "NH₃ + H₂O ⇌ NH₄⁺ + OH⁻. Die Hydroxid-Ionen machen die Lösung basisch.", "Was macht Lösungen basisch?")
match("Ordne jedem Teilchen seinen Namen zu.", [["H₃O⁺", "Oxonium-Ion"], ["OH⁻", "Hydroxid-Ion"], ["NH₄⁺", "Ammonium-Ion"], ["Cl⁻", "Chlorid-Ion"]],
      "Positive Ionen aus Molekülen heißen oft -onium: Oxonium, Ammonium.", "-onium für positive Ionen")
mc("Wie viele Valenzelektronen hat ein Stickstoff-Atom?", ["5", "3", "7", "4"], 0,
   "Stickstoff steht in der V. Hauptgruppe. Drei Elektronen bilden Bindungen zu H, zwei bilden das freie Elektronenpaar.", "Hauptgruppe V")
mc("Wo hat das Ammoniak-Molekül sein freies Elektronenpaar?", ["am Stickstoff-Atom", "an einem Wasserstoff-Atom", "zwischen zwei H-Atomen", "es hat keines"], 0,
   "Mit diesem Elektronenpaar bindet Ammoniak ein Proton und wird zum Ammonium-Ion.", "Am Atom mit fünf Valenzelektronen")
num("Welche Stoffmenge sind 34 g Ammoniak? M(NH₃) = 17 g/mol.", ["2 mol"], "n = m : M = 34 g : 17 g/mol = 2 mol.", "n = m : M")
mc("Warum kann man Ammoniak-Gas in einem umgedrehten Gefäß (Öffnung nach unten) auffangen?", ["Es ist leichter als Luft.", "Es ist schwerer als Luft.",
                                                                                            "Es löst sich in Luft.", "Es ist flüssig."], 0,
   "Ammoniak (17 g/mol) ist leichter als Luft (etwa 29 g/mol) und steigt nach oben.", "Vergleiche die molaren Massen.")
mc("Welche Aussage über die Säure-Base-Reaktion HCl + H₂O → H₃O⁺ + Cl⁻ stimmt?", ["Chlorwasserstoff ist Protonendonator, Wasser Protonenakzeptor.",
                                                                                 "Wasser ist Protonendonator.", "Chlorid-Ionen geben Protonen ab.",
                                                                                 "Es werden Elektronen übertragen."], 0,
   "Bei Säure-Base-Reaktionen werden Protonen übertragen, bei Redoxreaktionen Elektronen.", "Wer gibt das H⁺ ab?")
match("Was wird übertragen?", [["Säure-Base-Reaktion", "Protonen"], ["Redoxreaktion", "Elektronen"]],
      "Beide folgen dem Donator-Akzeptor-Prinzip: Ein Teilchen gibt ab, ein anderes nimmt auf.", "H⁺ oder e⁻")
word("Wie heißt das Fachwort für einen Protonenspender?", ["Protonendonator", "Donator"], "Donator kommt vom lateinischen donare = schenken.",
     "Es beginnt mit Protonen.")
word("Wie heißt ein Teilchen, das je nach Reaktionspartner Säure oder Base sein kann?", ["Ampholyt", "Ampholyte"],
     "Wasser ist das wichtigste Beispiel für einen Ampholyten.", "Es beginnt mit Amph.")
mc("Welches Teilchen kann nach Brønsted KEINE Base sein?", ["NH₄⁺", "NH₃", "OH⁻", "H₂O"], 0,
   "Das Ammonium-Ion hat kein freies Elektronenpaar mehr am Stickstoff und kann kein weiteres Proton aufnehmen. Es ist eine Säure.",
   "Eine Base braucht ein freies Elektronenpaar.")
mc("Ben hält einen Glasstab mit konzentrierter Salzsäure über eine offene Ammoniak-Flasche. Was sieht er?", ["weißen Rauch",
                                                                                                            "eine grüne Flamme", "Eisbildung", "nichts"], 0,
   "Aus beiden Flüssigkeiten entweichen Gase (HCl und NH₃). Sie reagieren in der Luft zu festem Ammoniumchlorid.", "Zwei Gase bilden ein Salz.")
multi("Welche Teilchen sind Brønsted-Säuren?", ["HCl", "H₃O⁺", "NH₄⁺", "Cl⁻"], [0, 1, 2],
      "Alle drei können ein Proton abgeben. Das Chlorid-Ion ist die korrespondierende Base von HCl.", "Wer hat ein abspaltbares H⁺?")
mc("Welcher Dünger enthält Ammonium-Ionen?", ["Ammoniumnitrat", "Kaliumchlorid", "Calciumcarbonat", "Natriumchlorid"], 0,
   "Ammoniumnitrat (NH₄NO₃) liefert den Pflanzen Stickstoff gleich zweimal: im Ammonium und im Nitrat.", "Der Name verrät es.")
tf("Ammoniak-Lösung färbt Universalindikator rot.", False,
   "Falsch. Ammoniak-Lösung ist basisch und färbt Universalindikator blau.", "Ammoniak ist eine Base.")
free("Formuliere die Reaktionsgleichung von Ammoniak mit Wasser. Kennzeichne Säure und Base, den Protonenübergang und die beiden "
     "korrespondierenden Säure-Base-Paare.",
     "NH₃ + H₂O ⇌ NH₄⁺ + OH⁻. Wasser gibt ein Proton ab und ist die Säure (Protonendonator). Ammoniak nimmt das Proton auf und ist die "
     "Base (Protonenakzeptor). Korrespondierende Paare: NH₄⁺/NH₃ und H₂O/OH⁻.",
     ["richtige Gleichung", "Wasser als Säure, Ammoniak als Base", "Protonenübergang gekennzeichnet", "beide Paare"])


# ------------------------------------------------------------------ Redoxreaktionen und galvanische Zelle (Kl. 10)
new_topic("redox", "Redoxreaktionen, Oxidationszahlen und Daniell-Element", "10")
mc("Was ist eine Oxidation im erweiterten Sinn?", ["eine Elektronenabgabe", "eine Elektronenaufnahme", "eine Protonenabgabe",
                                                   "immer eine Reaktion mit Sauerstoff"], 0,
   "Früher hieß Oxidation nur „Reaktion mit Sauerstoff“. Heute gilt: Ein Teilchen, das Elektronen abgibt, wird oxidiert.", "OIL: Oxidation is loss")
mc("Was ist eine Reduktion im erweiterten Sinn?", ["eine Elektronenaufnahme", "eine Elektronenabgabe", "eine Protonenaufnahme",
                                                   "eine Abgabe von Wärme"], 0,
   "Ein Teilchen, das Elektronen aufnimmt, wird reduziert. Seine Oxidationszahl wird kleiner.", "RIG: Reduction is gain")
match("Ordne die Begriffe zu Redoxreaktionen zu.", [["Oxidationsmittel", "Elektronenakzeptor, wird selbst reduziert"],
                                 ["Reduktionsmittel", "Elektronendonator, wird selbst oxidiert"],
                                 ["Redoxreaktion", "Elektronenübertragung zwischen zwei Teilchen"]],
      "Oxidation und Reduktion laufen immer gleichzeitig ab: Was einer abgibt, nimmt der andere auf.", "Donator gibt, Akzeptor nimmt.")
tf("Bei einer Redoxreaktion laufen Oxidation und Reduktion immer gleichzeitig ab.", True,
   "Richtig. Elektronen verschwinden nicht. Die abgegebenen Elektronen werden vom Reaktionspartner aufgenommen.", "Donator-Akzeptor-Prinzip")
mc("Natrium reagiert mit Chlor: 2 Na + Cl₂ → 2 NaCl. Welcher Stoff wird oxidiert?", ["Natrium", "Chlor", "Natriumchlorid", "keiner"], 0,
   "Jedes Natrium-Atom gibt ein Elektron ab (Na → Na⁺ + e⁻). Chlor nimmt die Elektronen auf und wird reduziert. Auch ohne Sauerstoff ist das eine Redoxreaktion.",
   "Wer gibt Elektronen ab?")
cloze("Teilgleichung der Oxidation: Mg → Mg²⁺ + ___ e⁻", [["2", "zwei"]],
      "Ein Magnesium-Atom gibt zwei Valenzelektronen ab und wird zum zweifach positiv geladenen Ion.", "Ladung des Ions")
cloze("Teilgleichung der Reduktion: Cu²⁺ + 2 e⁻ → ___", [["Cu", "Kupfer", "Kupfer-Atom", "Kupferatom"]],
      "Das Kupfer-Ion nimmt zwei Elektronen auf und wird zum neutralen Kupfer-Atom.", "Aus dem Ion wird das Metall.")
mc("Welche Oxidationszahl haben Atome in einem Element wie O₂, Fe oder Cl₂?", ["0", "+I", "−II", "+II"], 0,
   "In Elementen sind die Elektronen gleichmäßig verteilt. Deshalb ist die Oxidationszahl immer null.", "Elemente sind ungeladen.")
mc("Welche Oxidationszahl hat Sauerstoff in den meisten Verbindungen?", ["−II", "+II", "0", "−I"], 0,
   "Sauerstoff ist sehr elektronegativ und zieht zwei Elektronen an sich. Ausnahme: In Peroxiden wie H₂O₂ hat er −I.", "Er braucht zwei Elektronen zum Oktett.")
mc("Welche Oxidationszahl hat Wasserstoff in den meisten Verbindungen?", ["+I", "−I", "0", "+II"], 0,
   "Wasserstoff ist meist der weniger elektronegative Partner und gibt sein Elektron formal ab.", "In H₂O hat O −II.")
cloze("Die Summe aller Oxidationszahlen in einem neutralen Molekül ist ___.", [["0", "null"]],
      "Beispiel H₂O: 2 · (+I) + (−II) = 0. Bei Ionen ist die Summe gleich der Ladung.", "Moleküle sind nach außen neutral.")
mc("Welche Oxidationszahl hat Kohlenstoff in CO₂?", ["+IV", "+II", "−IV", "0"], 0, "x + 2 · (−II) = 0, also x = +IV.", "Jedes O hat −II.")
mc("Welche Oxidationszahl hat Kohlenstoff in CO?", ["+II", "+IV", "−II", "0"], 0, "x + (−II) = 0, also x = +II.", "Ein O mit −II")
mc("Welche Oxidationszahl hat Kohlenstoff in Methan (CH₄)?", ["−IV", "+IV", "0", "−I"], 0, "x + 4 · (+I) = 0, also x = −IV.", "Vier H mit je +I")
mc("Welche Oxidationszahl hat Eisen in Fe₂O₃?", ["+III", "+II", "+VI", "−III"], 0, "2x + 3 · (−II) = 0, also 2x = 6 und x = +III.", "Drei O mit je −II")
mc("Welche Oxidationszahl hat Schwefel in SO₂?", ["+IV", "+II", "−II", "+VI"], 0, "x + 2 · (−II) = 0, also x = +IV.", "Zwei O")
mc("Welche Oxidationszahl hat Schwefel in Schwefelsäure (H₂SO₄)?", ["+VI", "+IV", "−II", "+II"], 0,
   "2 · (+I) + x + 4 · (−II) = 0, also x = +VI.", "Zwei H und vier O")
mc("Welche Oxidationszahl hat Stickstoff in Ammoniak (NH₃)?", ["−III", "+III", "0", "+V"], 0, "x + 3 · (+I) = 0, also x = −III.", "Drei H mit +I")
mc("Welche Oxidationszahl hat Kupfer in Cu₂O?", ["+I", "+II", "−II", "0"], 0, "2x + (−II) = 0, also x = +I. In CuO hat Kupfer dagegen +II.",
   "Zwei Cu teilen sich −II.")
mc("Welche Oxidationszahl hat Mangan in Kaliumpermanganat (KMnO₄)?", ["+VII", "+IV", "+II", "−I"], 0,
   "(+I) + x + 4 · (−II) = 0, also x = +VII. Kalium als Alkalimetall hat immer +I.", "K hat +I, vier O")
match("Ordne jedem Teilchen die Oxidationszahl des Metalls zu.", [["Na⁺", "+I"], ["Mg²⁺", "+II"], ["Al³⁺", "+III"], ["Fe", "0"]],
      "Bei einatomigen Ionen ist die Oxidationszahl gleich der Ladung. Elemente haben 0.", "Ladung = Oxidationszahl")
tf("Wenn die Oxidationszahl eines Atoms steigt, wird es oxidiert.", True,
   "Richtig. Elektronenabgabe macht die Oxidationszahl größer, zum Beispiel Fe (0) → Fe³⁺ (+III).", "Abgabe negativer Ladung")
mc("CuO + H₂ → Cu + H₂O. Welches Element wird reduziert?", ["Kupfer (von +II auf 0)", "Wasserstoff (von 0 auf +I)", "Sauerstoff", "keines"], 0,
   "Kupfer nimmt Elektronen auf. Wasserstoff wird oxidiert und ist das Reduktionsmittel.", "Wessen Oxidationszahl sinkt?")
mc("Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂. Welcher Stoff ist das Reduktionsmittel?", ["Kohlenstoffmonooxid", "Eisenoxid", "Eisen", "Kohlenstoffdioxid"], 0,
   "Der Kohlenstoff im CO wird von +II auf +IV oxidiert. CO gibt dabei Elektronen ab und reduziert das Eisen von +III auf 0.",
   "Wer wird oxidiert?")
mc("Was beobachtet man, wenn man einen Zinkstab in blaue Kupfersulfat-Lösung stellt?", ["Am Zink scheidet sich rotbraunes Kupfer ab, die Lösung wird heller.",
                                                                                        "Es passiert nichts.", "Die Lösung wird rot.", "Das Zink wird blau."], 0,
   "Zn + Cu²⁺ → Zn²⁺ + Cu. Das unedlere Zink gibt Elektronen an die Kupfer-Ionen ab.", "Das unedlere Metall gibt Elektronen ab.")
tf("Ein Kupferblech in Zinksulfat-Lösung überzieht sich mit Zink.", False,
   "Falsch. Kupfer ist edler als Zink und gibt keine Elektronen an Zink-Ionen ab. Es findet keine Reaktion statt.", "Wer ist edler?")
mc("Ein Eisennagel liegt in Kupfersulfat-Lösung. Was passiert?", ["Er überzieht sich mit Kupfer.", "Er löst sich sofort ganz auf.",
                                                                  "Er wird zu Gold.", "Nichts."], 0,
   "Fe + Cu²⁺ → Fe²⁺ + Cu. Eisen ist unedler als Kupfer und reduziert die Kupfer-Ionen.", "Eisen ist unedler als Kupfer.")
mc("Ein Kupferdraht hängt in Silbernitrat-Lösung. Was beobachtet man?", ["Es bilden sich glänzende Silberkristalle, die Lösung wird bläulich.",
                                                                        "Das Kupfer wird weiß.", "Es entsteht ein Gas.", "Nichts."], 0,
   "Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag. Kupfer ist unedler als Silber. Die entstehenden Kupfer-Ionen färben die Lösung blau.", "Kupfer ist unedler als Silber.")
order("Ordne die Metalle nach abnehmender Neigung, Elektronen abzugeben (unedelstes zuerst).", ["Magnesium", "Zink", "Eisen", "Kupfer", "Silber", "Gold"],
      "Das ist ein Ausschnitt aus der Redoxreihe der Metalle. Unedle Metalle sind starke Reduktionsmittel.", "Gold gibt Elektronen am schwersten ab.")
mc("Welches Metall ist das stärkste Reduktionsmittel?", ["Magnesium", "Kupfer", "Silber", "Gold"], 0,
   "Je unedler ein Metall, desto leichter gibt es Elektronen ab und desto stärker wirkt es als Reduktionsmittel.", "das unedelste")
mc("Welches Metall-Ion nimmt am leichtesten Elektronen auf?", ["Ag⁺", "Mg²⁺", "Zn²⁺", "Fe²⁺"], 0,
   "Ionen edler Metalle sind starke Oxidationsmittel. Silber-Ionen werden leicht zu Silber reduziert.", "Ionen edler Metalle")
mc("Welche Regel gilt für Redoxreaktionen zwischen Metallen und Metall-Ionen?", ["Ein Metall reduziert die Ionen aller edleren Metalle.",
                                                                                  "Ein Metall reduziert die Ionen aller unedleren Metalle.",
                                                                                  "Metalle reagieren nie mit Metall-Ionen.", "Nur Gold reagiert."], 0,
   "Zink reduziert Kupfer-Ionen, aber Kupfer reduziert keine Zink-Ionen.", "Das unedlere gibt ab.")
mc("Was ist ein korrespondierendes Redoxpaar?", ["die reduzierte und die oxidierte Form eines Teilchens, z. B. Zn/Zn²⁺", "zwei gleiche Metalle",
                                                 "ein Säure-Base-Paar", "zwei Elektronen"], 0,
   "Zn und Zn²⁺ unterscheiden sich um zwei Elektronen. Bei jeder Redoxreaktion sind zwei Redoxpaare beteiligt.", "Unterschied: Elektronen")
mc("Was ist das Grundprinzip einer galvanischen Zelle?", ["Oxidation und Reduktion laufen räumlich getrennt ab, die Elektronen fließen durch einen Draht.",
                                                         "Strom zerlegt einen Stoff in Elemente.", "Ein Metall wird geschmolzen.",
                                                         "Wärme wird in Licht umgewandelt."], 0,
   "Durch die Trennung fließen die Elektronen über den äußeren Stromkreis und können ein Gerät antreiben.", "Getrennte Halbzellen")
mc("Welche Energieumwandlung findet in einer galvanischen Zelle statt?", ["chemische Energie → elektrische Energie", "elektrische Energie → chemische Energie",
                                                                        "Lichtenergie → chemische Energie", "Wärme → Lichtenergie"], 0,
   "Die Redoxreaktion liefert die Energie. Bei der Elektrolyse ist es umgekehrt.", "Batterie")
mc("Welche Halbzellen bilden das Daniell-Element?", ["Zink in Zinksulfat-Lösung und Kupfer in Kupfersulfat-Lösung",
                                                    "Eisen in Wasser und Kupfer in Luft", "Silber in Salzsäure und Gold in Wasser",
                                                    "Zink in Kupfersulfat-Lösung"], 0,
   "Jedes Metall taucht in die Lösung seiner eigenen Ionen. Die Lösungen sind durch ein Diaphragma oder eine Salzbrücke verbunden.",
   "Jedes Metall in der Lösung seiner Ionen")
mc("Welche Elektrode ist im Daniell-Element der Minuspol?", ["die Zink-Elektrode", "die Kupfer-Elektrode", "das Diaphragma", "keine"], 0,
   "Zink gibt Elektronen ab (Zn → Zn²⁺ + 2 e⁻). Dort entsteht ein Elektronenüberschuss, das ist der Minuspol.", "Wo werden Elektronen abgegeben?")
match("Was passiert im Daniell-Element?", [["Zink-Halbzelle", "Oxidation: Zn → Zn²⁺ + 2 e⁻"], ["Kupfer-Halbzelle", "Reduktion: Cu²⁺ + 2 e⁻ → Cu"],
                                           ["Draht", "Elektronen fließen vom Zink zum Kupfer"], ["Diaphragma", "Ionen wandern und schließen den Stromkreis"]],
      "Ohne Diaphragma oder Salzbrücke würde der Stromkreis nicht geschlossen und kein Strom fließen.", "Elektronen im Draht, Ionen in der Lösung")
mc("In welche Richtung fließen die Elektronen im äußeren Stromkreis des Daniell-Elements?", ["vom Zink zum Kupfer", "vom Kupfer zum Zink",
                                                                                            "durch das Diaphragma", "gar nicht"], 0,
   "Elektronen fließen vom Minuspol (Zink) zum Pluspol (Kupfer).", "Vom Minus- zum Pluspol")
tf("Im Daniell-Element wird die Zink-Elektrode mit der Zeit leichter.", True,
   "Richtig. Zink-Atome gehen als Zink-Ionen in Lösung. Die Kupfer-Elektrode wird schwerer, weil sich Kupfer abscheidet.", "Zink wird oxidiert.")
mc("Welche Spannung liefert ein Daniell-Element ungefähr?", ["1,1 V", "230 V", "12 V", "0,001 V"], 0,
   "Mit einer Lösung von 1 mol/l in beiden Halbzellen sind es etwa 1,1 Volt. Das reicht, um mit mehreren Zellen eine LED zu betreiben.",
   "Etwas mehr als ein Volt")
mc("Warum braucht das Daniell-Element ein Diaphragma oder eine Salzbrücke?", ["Damit Ionen wandern können und der Stromkreis geschlossen ist.",
                                                                             "Damit die Lösungen sich vollständig mischen.", "Damit die Spannung auf 230 V steigt.",
                                                                             "Damit Elektronen durch die Lösung fließen."], 0,
   "Die Lösungen dürfen sich nicht mischen, sonst reagiert Zink direkt mit Kupfer-Ionen und es entsteht nur Wärme. Ionen müssen aber wandern können.",
   "Es trennt, lässt aber Ionen durch.")
tf("Taucht man einen Zinkstab direkt in Kupfersulfat-Lösung, entsteht nutzbarer elektrischer Strom.", False,
   "Falsch. Die Elektronen gehen direkt vom Zink auf die Kupfer-Ionen über. Die Energie wird nur als Wärme frei.", "Räumliche Trennung fehlt.")
multi("Was braucht man, um eine galvanische Zelle zu bauen?", ["zwei verschiedene Metalle als Elektroden", "Elektrolyt-Lösungen",
                                                              "einen geschlossenen Stromkreis", "einen Magneten"], [0, 1, 2],
      "Unterschiedlich edle Metalle, Ionen-Lösungen und ein geschlossener Stromkreis sind nötig. Ein Magnet nicht.", "Drei Dinge sind nötig.")
mc("Was ist ein Akkumulator (Akku)?", ["eine galvanische Zelle, die man wieder aufladen kann", "eine Batterie, die nur einmal benutzt werden kann",
                                       "ein Kraftwerk", "ein Elektromotor"], 0,
   "Beim Laden läuft die Redoxreaktion durch zugeführten Strom rückwärts. Beispiele: Lithium-Ionen-Akku im Handy, Bleiakku im Auto.",
   "Er kann wieder geladen werden.")
word("Wie heißt das Fachwort für einen Elektronenempfänger?", ["Elektronenakzeptor", "Akzeptor"], "Das Oxidationsmittel ist ein Elektronenakzeptor.",
     "Akzeptor kommt von accipere (annehmen).")
word("Wie heißt der Forscher, nach dem das Zink-Kupfer-Element benannt ist?", ["Daniell", "John Frederic Daniell", "John Daniell"],
     "John Frederic Daniell baute diese Zelle 1836. Sie lieferte eine viel gleichmäßigere Spannung als frühere Batterien.", "Es beginnt mit D.")
num("2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu. Wie viele Elektronen werden bei dieser Gleichung insgesamt übertragen?", ["6", "sechs"],
     "Jedes Al-Atom gibt 3 Elektronen ab: 2 · 3 = 6. Jedes Cu²⁺ nimmt 2 auf: 3 · 2 = 6.", "Elektronenabgabe = Elektronenaufnahme")
mc("Welche Aussage zu 2 Mg + O₂ → 2 MgO stimmt?", ["Magnesium wird von 0 auf +II oxidiert, Sauerstoff von 0 auf −II reduziert.",
                                                  "Magnesium wird reduziert.", "Sauerstoff wird oxidiert.", "Es ist keine Redoxreaktion."], 0,
   "Jedes Mg-Atom gibt zwei Elektronen an ein O-Atom ab.", "Wer gibt ab, wer nimmt auf?")
mc("Jonas baut eine Zelle aus Magnesium und Kupfer in ihren Salzlösungen. Welches Metall wird zum Minuspol?", ["Magnesium", "Kupfer", "beide", "keines"], 0,
   "Das unedlere Metall gibt Elektronen ab und wird zum Minuspol. Magnesium ist unedler als Kupfer.", "Das unedlere Metall")
free("Beschreibe den Aufbau und die Vorgänge im Daniell-Element. Gib die Teilgleichungen an und erkläre, warum Strom fließt.",
     "Eine Zinkelektrode taucht in Zinksulfat-Lösung, eine Kupferelektrode in Kupfersulfat-Lösung. Beide Halbzellen sind durch ein "
     "Diaphragma oder eine Salzbrücke getrennt und über einen Draht mit Verbraucher verbunden. Minuspol: Zn → Zn²⁺ + 2 e⁻ (Oxidation). "
     "Pluspol: Cu²⁺ + 2 e⁻ → Cu (Reduktion). Zink ist unedler und gibt Elektronen ab; sie fließen durch den Draht zum Kupfer. "
     "Im Diaphragma wandern Ionen und schließen den Stromkreis. Chemische Energie wird in elektrische Energie umgewandelt.",
     ["Aufbau mit zwei Halbzellen und Trennung", "beide Teilgleichungen", "Minus- und Pluspol", "Elektronenfluss und Ionenwanderung"])


# ------------------------------------------------------------------ Reaktionsgeschwindigkeit (Kl. 10)
new_topic("reaktionsgeschwindigkeit", "Verlauf chemischer Reaktionen: Reaktionsgeschwindigkeit", "10")
mc("Was gibt die Reaktionsgeschwindigkeit an?", ["wie schnell sich die Menge eines Stoffes während der Reaktion ändert",
                                                 "wie schnell sich die Teilchen im Gas bewegen", "wie viel Energie frei wird",
                                                 "wie groß die Ausbeute am Ende ist"], 0,
   "Man misst zum Beispiel, wie viel Gas pro Sekunde entsteht oder wie schnell die Konzentration eines Stoffes abnimmt.",
   "Änderung pro Zeit")
match("Ordne die Faktoren zu: Was erhöht die Reaktionsgeschwindigkeit?", [["Konzentration", "höhere Konzentration der Ausgangsstoffe"],
                                                                          ["Temperatur", "höhere Temperatur"],
                                                                          ["Zerteilungsgrad", "feiner zerteilte Feststoffe"],
                                                                          ["Katalysator", "Zugabe eines passenden Katalysators"]],
      "Diese vier Faktoren nennt der Lehrplan. Alle erhöhen die Zahl der wirksamen Zusammenstöße pro Sekunde.", "Mehr, wärmer, feiner, mit Helfer")
mc("Was besagt die Stoßtheorie?", ["Teilchen reagieren nur, wenn sie mit genug Energie und passender Ausrichtung zusammenstoßen.",
                                   "Jeder Zusammenstoß führt zur Reaktion.", "Teilchen reagieren nur, wenn sie ruhen.",
                                   "Reaktionen laufen ohne Berührung ab."], 0,
   "Nur ein kleiner Teil der Zusammenstöße ist wirksam. Alles, was diesen Anteil oder die Zahl der Stöße erhöht, beschleunigt die Reaktion.",
   "Stöße müssen wirksam sein.")
mc("Warum reagiert Magnesium mit konzentrierter Salzsäure schneller als mit verdünnter?", ["In konzentrierter Säure treffen mehr Säureteilchen pro Sekunde auf das Metall.",
                                                                                         "Konzentrierte Säure ist kälter.", "Verdünnte Säure enthält keine Säureteilchen.",
                                                                                         "Magnesium wird in verdünnter Säure edler."], 0,
   "Höhere Konzentration heißt: mehr Teilchen im gleichen Volumen, also mehr Zusammenstöße pro Zeit.", "Mehr Teilchen, mehr Stöße")
mc("Warum laufen Reaktionen bei höherer Temperatur schneller ab?", ["Die Teilchen bewegen sich schneller, stoßen häufiger und öfter mit genug Energie zusammen.",
                                                                    "Die Teilchen werden größer.", "Die Aktivierungsenergie verschwindet.",
                                                                    "Es entstehen mehr Teilchen."], 0,
   "Bei höherer Temperatur haben mehr Teilchen mindestens die nötige Aktivierungsenergie.", "Teilchenbewegung")
mc("Was besagt die RGT-Regel (Reaktionsgeschwindigkeit-Temperatur-Regel)?", ["Bei 10 K Temperaturerhöhung steigt die Geschwindigkeit etwa auf das Doppelte bis Vierfache.",
                                                                            "Bei 10 K Temperaturerhöhung halbiert sich die Geschwindigkeit.",
                                                                            "Die Temperatur hat keinen Einfluss.", "Die Geschwindigkeit steigt um genau 10 %."], 0,
   "Das ist eine Faustregel. Sie erklärt, warum Lebensmittel im Kühlschrank viel länger halten.", "Faustregel mit dem Faktor 2 bis 4")
num("Eine Reaktion dauert bei 20 °C 80 Minuten. Wie lange dauert sie bei 30 °C, wenn sich die Geschwindigkeit pro 10 K verdoppelt?",
    ["40 min", "40 Minuten", "40 Min"], "Doppelte Geschwindigkeit bedeutet halbe Zeit: 80 min : 2 = 40 min.", "Doppelt so schnell, halb so lange")
num("Eine Reaktion dauert bei 20 °C 80 Minuten. Wie lange dauert sie bei 40 °C, wenn sich die Geschwindigkeit pro 10 K verdoppelt?",
    ["20 min", "20 Minuten", "20 Min"], "Zweimal 10 K: Die Geschwindigkeit vervierfacht sich, die Zeit wird geviertelt: 80 min : 4 = 20 min.",
    "Zweimal verdoppeln")
mc("Warum verderben Lebensmittel im Kühlschrank langsamer?", ["Bei niedriger Temperatur laufen die Zersetzungsreaktionen langsamer ab.",
                                                             "Im Kühlschrank gibt es keinen Sauerstoff.", "Kälte tötet alle Bakterien sofort.",
                                                             "Das Licht im Kühlschrank konserviert."], 0,
   "Auch die Stoffwechselreaktionen von Bakterien und Schimmelpilzen werden langsamer. Abgetötet werden sie durch Kälte aber nicht.",
   "RGT-Regel")
mc("Warum reagiert Kalkpulver schneller mit Salzsäure als ein gleich schweres Stück Marmor?", ["Das Pulver hat eine viel größere Oberfläche.",
                                                                                              "Pulver ist ein anderer Stoff.", "Pulver ist wärmer.",
                                                                                              "Marmor enthält kein Calciumcarbonat."], 0,
   "Reaktionen zwischen Feststoff und Lösung laufen an der Oberfläche ab. Je feiner zerteilt, desto mehr Teilchen können getroffen werden.",
   "Zerteilungsgrad")
mc("Warum ist Mehlstaub in der Luft explosionsgefährlich, ein Sack Mehl aber kaum brennbar?", ["Der feine Staub hat eine riesige Oberfläche und ist mit Luft gemischt.",
                                                                                              "Mehlstaub enthält Sprengstoff.", "Mehl im Sack ist nass.",
                                                                                              "Staub ist wärmer als Mehl."], 0,
   "Fein verteilte brennbare Stäube reagieren schlagartig mit Sauerstoff. Deshalb gelten in Mühlen und Schreinereien strenge Regeln.",
   "Zerteilungsgrad und Kontakt zum Sauerstoff")
tf("Eisenwolle verbrennt in der Brennerflamme, ein Eisennagel dagegen kaum.", True,
   "Richtig. Die dünnen Fasern der Eisenwolle haben eine große Oberfläche und kommen gut mit Sauerstoff in Kontakt.", "Oberfläche")
mc("Was bewirkt ein Katalysator?", ["Er senkt die Aktivierungsenergie und beschleunigt so die Reaktion, ohne verbraucht zu werden.",
                                    "Er erhöht die Aktivierungsenergie.", "Er wird bei der Reaktion verbraucht.", "Er ändert, welche Produkte entstehen sollen."], 0,
   "Der Katalysator ermöglicht einen anderen Reaktionsweg mit niedrigerem Energieberg. Nach der Reaktion liegt er unverändert vor.",
   "Er ist ein Helfer, der übrig bleibt.")
mc("Was zeigt im Energiediagramm, dass ein Katalysator gewirkt hat?", ["Der Energieberg (Aktivierungsenergie) ist niedriger.",
                                                                      "Die Produkte liegen höher.", "Die Ausgangsstoffe liegen tiefer.",
                                                                      "Es gibt gar keinen Berg mehr."], 0,
   "Die Energie von Ausgangsstoffen und Produkten bleibt gleich. Nur der Weg dazwischen wird leichter.", "Nur der Berg ändert sich.",
   img="chem_energie")
tf("Ein Katalysator ändert die Energie, die bei einer exothermen Reaktion insgesamt frei wird.", False,
   "Falsch. Die Reaktionsenergie hängt nur von Ausgangsstoffen und Produkten ab. Der Katalysator senkt nur die Aktivierungsenergie.",
   "Anfang und Ende bleiben gleich.")
cloze("Wasserstoffperoxid zerfällt mit Braunstein als Katalysator: 2 H₂O₂ → 2 H₂O + ___", [["O2", "O₂", "Sauerstoff"]],
      "Das entstehende Gas lässt einen glimmenden Holzspan aufflammen. Der Braunstein (MnO₂) liegt danach unverändert vor.", "Glimmspanprobe")
mc("Mit welcher Probe weist man das Gas nach, das beim katalytischen Zerfall von Wasserstoffperoxid entsteht?", ["Glimmspanprobe", "Knallgasprobe",
                                                                                                                "Kalkwasserprobe", "Bromwasserprobe"], 0,
   "Es entsteht Sauerstoff. Ein glimmender Span flammt darin hell auf.", "Sauerstoff")
mc("Wie kann man zeigen, dass Braunstein beim Zerfall von Wasserstoffperoxid nicht verbraucht wird?", ["Man wiegt ihn vor und nach der Reaktion.",
                                                                                                       "Man riecht daran.", "Man färbt ihn.",
                                                                                                       "Man erhitzt das Wasserstoffperoxid."], 0,
   "Nach dem Abfiltrieren und Trocknen hat der Braunstein dieselbe Masse und wirkt erneut.", "Masse vorher und nachher")
mc("Was sind Enzyme?", ["Biokatalysatoren, die Reaktionen in Lebewesen beschleunigen", "Gifte in Pflanzen", "Vitamine", "Salze im Blut"], 0,
   "Zum Beispiel zerlegt das Enzym Katalase in Kartoffeln und Leber Wasserstoffperoxid. Amylase im Speichel spaltet Stärke.",
   "Katalysatoren in Lebewesen")
mc("Lea gibt ein Stück rohe Kartoffel in Wasserstoffperoxid-Lösung. Was beobachtet sie?", ["Es bilden sich Gasbläschen.", "Die Kartoffel wird blau.",
                                                                                           "Die Lösung wird fest.", "Nichts."], 0,
   "Das Enzym Katalase in der Kartoffel beschleunigt den Zerfall von H₂O₂ in Wasser und Sauerstoff.", "Die Kartoffel enthält ein Enzym.")
multi("Welche Stoffe wandelt der Abgaskatalysator im Auto um?", ["Kohlenstoffmonooxid", "Stickstoffoxide", "unverbrannte Kohlenwasserstoffe", "Wasser"],
      [0, 1, 2], "Sie werden zu Kohlenstoffdioxid, Stickstoff und Wasser umgesetzt. Als Katalysator dienen Edelmetalle wie Platin.",
      "Schadstoffe im Abgas")
mc("Welche Metalle wirken im Abgaskatalysator eines Autos?", ["Platin, Rhodium und Palladium", "Eisen und Kupfer", "Natrium und Kalium",
                                                            "Blei und Zinn"], 0,
   "Diese Edelmetalle sind auf einer großen Oberfläche aus Keramik fein verteilt.", "teure Edelmetalle")
mc("Was ist ein Inhibitor?", ["ein Stoff, der eine Reaktion verlangsamt", "ein besonders starker Katalysator", "ein Reaktionsprodukt",
                              "ein Messgerät"], 0,
   "Inhibitoren hemmen Reaktionen. Antioxidantien in Lebensmitteln bremsen zum Beispiel das Ranzigwerden von Fett.", "lateinisch inhibere = hemmen")
mc("Wie kann man die Geschwindigkeit der Reaktion von Magnesium mit Salzsäure messen?", ["Man misst das entstehende Gasvolumen in bestimmten Zeitabständen.",
                                                                                        "Man misst die Farbe des Magnesiums.", "Man zählt die Atome.",
                                                                                        "Man misst den Luftdruck im Raum."], 0,
   "Mit einem Kolbenprober oder einem Messzylinder über Wasser liest man zum Beispiel alle 10 Sekunden das Wasserstoffvolumen ab.",
   "Es entsteht ein Gas.")
mc("Wie kann man die Reaktion von Marmor mit Salzsäure auf einer Waage verfolgen?", ["Die Masse nimmt ab, weil Kohlenstoffdioxid entweicht.",
                                                                                      "Die Masse nimmt zu, weil Gas entsteht.", "Die Masse bleibt immer gleich.",
                                                                                      "Die Waage zeigt die Temperatur."], 0,
   "Im offenen Gefäß entweicht das CO₂. Je schneller die Masse sinkt, desto schneller läuft die Reaktion.", "Was verlässt das offene Gefäß?")
num("In den ersten 20 Sekunden entstehen 40 ml Wasserstoff. Wie groß ist die mittlere Reaktionsgeschwindigkeit in ml/s?", ["2 ml/s"],
    "v = ΔV : Δt = 40 ml : 20 s = 2 ml/s.", "Volumen geteilt durch Zeit")
num("Zwischen der 60. und der 80. Sekunde entstehen nur noch 10 ml Gas. Wie groß ist die mittlere Reaktionsgeschwindigkeit in diesem Abschnitt in ml/s?",
    ["0,5 ml/s"], "v = 10 ml : 20 s = 0,5 ml/s. Die Reaktion ist langsamer geworden.", "Volumen geteilt durch Zeit")
mc("Warum wird die Reaktion von Magnesium mit Salzsäure mit der Zeit langsamer?", ["Die Ausgangsstoffe werden verbraucht, ihre Konzentration sinkt.",
                                                                                  "Der Katalysator ist verbraucht.", "Die Temperatur steigt.",
                                                                                  "Es entsteht mehr Säure."], 0,
   "Weniger Säureteilchen bedeuten weniger Zusammenstöße. Die Kurve im Volumen-Zeit-Diagramm wird flacher.", "Konzentration")
mc("Wie sieht die Kurve im Volumen-Zeit-Diagramm einer Gasentwicklung typischerweise aus?", ["Erst steil, dann immer flacher, bis sie waagerecht wird.",
                                                                                            "Eine waagerechte Linie.", "Erst flach, dann immer steiler.",
                                                                                            "Eine senkrechte Linie."], 0,
   "Am Anfang ist die Reaktion am schnellsten. Ist ein Ausgangsstoff verbraucht, entsteht kein Gas mehr.", "Am Anfang am schnellsten")
mc("Warum reagiert Zinkpulver schneller mit Salzsäure als ein Zinkblech gleicher Masse?", ["Das Pulver hat eine viel größere Oberfläche.",
                                                                                         "Pulver ist ein anderer Stoff.", "Das Blech ist kälter.",
                                                                                         "Das Pulver enthält einen Katalysator."], 0,
   "Je feiner ein Feststoff zerteilt ist, desto mehr Teilchen liegen an der Oberfläche und können mit der Säure zusammenstoßen.", "Zerteilungsgrad")
tf("Eine Erhöhung der Temperatur um 10 °C verdoppelt die Reaktionsgeschwindigkeit vieler Reaktionen ungefähr.", True,
   "Richtig. Das besagt die RGT-Regel (Reaktionsgeschwindigkeit-Temperatur-Regel). Mehr Teilchen haben genug Energie für wirksame Zusammenstöße.", "RGT-Regel")
mc("Warum bewahrt man Lebensmittel im Kühlschrank auf?", ["Bei niedriger Temperatur laufen Zersetzungsreaktionen langsamer ab.",
                                                          "Kälte tötet alle Bakterien sofort.", "Kälte ist ein Katalysator.",
                                                          "Im Kühlschrank fehlt der Sauerstoff."], 0,
   "Niedrige Temperatur senkt die Reaktionsgeschwindigkeit, auch die der Stoffwechselvorgänge von Mikroorganismen.", "Temperatur und Geschwindigkeit")
mc("Was passiert mit der Aktivierungsenergie, wenn ein Katalysator eingesetzt wird?", ["Sie wird kleiner.", "Sie wird größer.",
                                                                                        "Sie bleibt gleich.", "Sie wird zur Reaktionsenergie addiert."], 0,
   "Der Katalysator ermöglicht einen anderen Reaktionsweg mit niedrigerer Aktivierungsenergie. Die Reaktionsenergie selbst ändert sich nicht.", "anderer Reaktionsweg")
mc("Welche Änderung macht die Reaktion von Marmor mit Salzsäure NICHT schneller?", ["eine verdünntere Säure verwenden", "die Säure erwärmen",
                                                                                     "den Marmor zerkleinern", "eine konzentriertere Säure verwenden"], 0,
   "Verdünnte Säure enthält weniger Säureteilchen pro Volumen. Es kommt seltener zu Zusammenstößen, die Reaktion wird langsamer.", "Konzentration")
tf("Mit einem Katalysator entsteht am Ende mehr Produkt.", False,
   "Falsch. Der Katalysator beschleunigt nur. Wie viel Produkt entsteht, hängt von der Menge der Ausgangsstoffe ab.", "Schneller oder mehr?")
order("Ordne die Versuche nach der Geschwindigkeit der Gasentwicklung, den schnellsten zuerst.",
      ["Magnesiumpulver in warmer, konzentrierter Salzsäure", "Magnesiumband in warmer, konzentrierter Salzsäure",
       "Magnesiumband in kalter, konzentrierter Salzsäure", "Magnesiumband in kalter, verdünnter Salzsäure"],
      "Feiner zerteilt, wärmer und konzentrierter bedeuten jeweils mehr wirksame Zusammenstöße.", "Vergleiche jeweils nur einen Unterschied.")
mc("Warum kaut man Essen gründlich, bevor man es schluckt?", ["Kleinere Stücke haben eine größere Oberfläche, Enzyme können schneller wirken.",
                                                              "Damit es wärmer wird.", "Damit es mehr Kalorien hat.", "Damit es saurer wird."], 0,
   "Zerkleinern erhöht den Zerteilungsgrad. Die Verdauungsenzyme finden mehr Angriffsfläche.", "Zerteilungsgrad im Alltag")
mc("Warum löst sich eine zerbröselte Brausetablette schneller auf als eine ganze?", ["Die Oberfläche ist größer.", "Die Tablette wird leichter.",
                                                                                     "Das Wasser wird wärmer.", "Die Krümel enthalten mehr Säure."], 0,
   "In der Tablette reagieren eine feste Säure und Natron mit Wasser. Je mehr Oberfläche, desto schneller.", "Zerteilungsgrad")
mc("Ben will zeigen, dass die Temperatur die Reaktionsgeschwindigkeit beeinflusst. Was muss er bei seinen Versuchen gleich lassen?",
   ["Konzentration, Menge und Zerteilungsgrad der Stoffe", "nur die Temperatur", "gar nichts", "nur die Uhrzeit"], 0,
   "Bei einem fairen Versuch ändert man nur eine Größe. Alle anderen Bedingungen bleiben gleich (Variablenkontrolle).", "Nur eine Größe ändern")
mc("Wie heißt die Mindestenergie, die Teilchen für eine wirksame Reaktion brauchen?", ["Aktivierungsenergie", "Reaktionsenergie",
                                                                                     "Bindungsenergie", "Bewegungsenergie"], 0,
   "Sie entspricht der Höhe des Energiebergs im Energiediagramm.", "Sie aktiviert die Reaktion.")
tf("Auch eine exotherme Reaktion braucht meist eine Aktivierungsenergie.", True,
   "Richtig. Ein Streichholz muss zum Beispiel erst angerieben werden, bevor es von selbst weiterbrennt.", "Streichholz")
match("Welcher Faktor wird hier genutzt?", [["Holz wird zum Anzünden in dünne Späne gespalten.", "Zerteilungsgrad"],
                                            ["Milch kommt in den Kühlschrank.", "Temperatur"],
                                            ["Im Auto wandelt ein Edelmetall Abgase um.", "Katalysator"],
                                            ["Statt verdünntem nimmt man konzentrierten Essig zum Entkalken.", "Konzentration"]],
      "Alle vier Faktoren begegnen uns im Alltag.", "Feiner, kälter, Helfer, stärker")
mc("Was passiert mit der Reaktionsgeschwindigkeit, wenn man die Konzentration der Salzsäure verdoppelt?", ["Sie nimmt zu.", "Sie nimmt ab.",
                                                                                                          "Sie bleibt gleich.", "Die Reaktion stoppt."], 0,
   "Mehr Säureteilchen pro Volumen bedeuten mehr Zusammenstöße pro Sekunde.", "Mehr Teilchen")
word("Wie heißt das Fachwort für einen Stoff, der eine Reaktion beschleunigt und dabei nicht verbraucht wird?", ["Katalysator"],
     "Katalysatoren gibt es in der Industrie, im Auto und als Enzyme in Lebewesen.", "Es beginnt mit K.")
word("Wie heißt das Enzym in Kartoffeln und Leber, das Wasserstoffperoxid zerlegt?", ["Katalase"],
     "Katalase schützt Zellen vor dem giftigen Wasserstoffperoxid, das beim Stoffwechsel entsteht.", "Es klingt ähnlich wie Katalysator.")
mc("Welche Einheit passt zu einer Reaktionsgeschwindigkeit, die man über das Gasvolumen misst?", ["ml/s", "ml", "s", "g/mol"], 0,
   "Geschwindigkeit ist immer eine Änderung pro Zeit, hier Milliliter pro Sekunde.", "pro Zeit")
mc("Warum verwendet man im Labor oft Magnesiumband statt eines Magnesiumklotzes?", ["Das dünne Band hat eine größere Oberfläche und reagiert schneller.",
                                                                                  "Das Band ist edler.", "Der Klotz enthält kein Magnesium.",
                                                                                  "Das Band ist ein Katalysator."], 0,
   "Bei gleicher Masse hat ein dünnes Band viel mehr Oberfläche als ein kompakter Klotz.", "Zerteilungsgrad")
tf("Eine höhere Temperatur erhöht die Reaktionsgeschwindigkeit nur, weil die Teilchen häufiger zusammenstoßen.", False,
   "Falsch. Wichtiger ist: Bei höherer Temperatur haben viel mehr Teilchen genug Energie, um die Aktivierungsenergie zu überwinden.",
   "Es geht auch um die Energie der Stöße.")
free("Plane einen Versuch, mit dem du zeigst, wie der Zerteilungsgrad die Reaktionsgeschwindigkeit beeinflusst. Nenne Geräte, Chemikalien, "
     "die Durchführung, die erwartete Beobachtung und eine Erklärung mit der Stoßtheorie.",
     "Zwei Reagenzgläser mit gleich viel Salzsäure gleicher Konzentration und Temperatur. In eines kommt ein Stück Marmor, in das andere gleich "
     "viel Marmorpulver (gleiche Masse). Beobachtung: Mit Pulver schäumt es viel heftiger, das Gas entsteht schneller (ggf. Gasvolumen pro Zeit "
     "messen). Erklärung: Das Pulver hat eine größere Oberfläche, mehr Säureteilchen treffen pro Sekunde auf Calciumcarbonat, also gibt es mehr "
     "wirksame Zusammenstöße. Schutzbrille tragen.",
     ["nur der Zerteilungsgrad wird verändert", "Durchführung und Beobachtung", "Erklärung mit Oberfläche und Zusammenstößen", "Sicherheit erwähnt"])


# ================================================================== Erweiterung: Qualifikationsphase (Klasse 11/12)
# Grundlage: Lehrplan Chemie Gymnasium Thüringen, Qualifikationsphase (gA und eA). Fachlich anspruchsvollere Teile (eA) sind
# in den Erklärungen kenntlich gemacht.


def mc1(q, right, wrong, explain, hint=""):
    """Multiple Choice: die richtige Antwort steht zuerst, die App mischt die Reihenfolge."""
    mc(q, [right, *wrong], 0, explain, hint)


def z(x, d=2):
    """Zahl mit deutschem Komma, überflüssige Nullen weg."""
    s = f"{x:.{d}f}".rstrip("0").rstrip(".") if d else f"{round(x)}"
    return s.replace(".", ",")


# ------------------------------------------------------------------ Atombau, Bindung, Wechselwirkungen (Kl. 11/12)
new_topic("atombau_bindung", "Orbitale, Bindungen und zwischenmolekulare Kräfte", "11/12")
mc1("Wie viele Elektronen passen höchstens in ein einzelnes Orbital?", "2", ["1", "4", "6"],
    "Nach dem Pauli-Prinzip dürfen zwei Elektronen eines Orbitals nicht in allen Quantenzahlen übereinstimmen. Sie haben entgegengesetzten Spin.",
    "Pauli-Prinzip")
match("Wie viele Elektronen fasst das jeweilige Unterniveau höchstens?",
      [["s-Unterniveau", "2 Elektronen"], ["p-Unterniveau", "6 Elektronen"], ["d-Unterniveau", "10 Elektronen"], ["f-Unterniveau", "14 Elektronen"]],
      "Ein s-Unterniveau hat 1 Orbital, p hat 3, d hat 5 und f hat 7 Orbitale. Jedes Orbital fasst zwei Elektronen.",
      "Anzahl der Orbitale mal 2")
mc1("Wie viele Elektronen fasst die dritte Schale (n = 3) insgesamt höchstens?", "18", ["8", "9", "32"],
    "Es gilt 2n². Für n = 3 ergibt das 2 · 9 = 18 Elektronen (3s: 2, 3p: 6, 3d: 10).", "2n²")
mc1("Welche Aussage beschreibt die Hundsche Regel?",
    "Energiegleiche Orbitale werden zuerst einzeln mit parallelem Spin besetzt, erst dann paaren sich die Elektronen.",
    ["Jedes Orbital wird zuerst mit zwei Elektronen gefüllt.", "Elektronen besetzen immer zuerst die äußerste Schale.",
     "Kein Orbital darf mehr als zwei Elektronen enthalten."],
    "Das Elektronen-Abstoßungsprinzip erklärt das: Einzeln besetzte Orbitale sind energetisch günstiger. Die Aussage über zwei Elektronen pro Orbital ist das Pauli-Prinzip.",
    "Wie sitzen Fahrgäste in einem leeren Bus?")
mc1("Welche Aussage beschreibt das Energieprinzip (Aufbauprinzip)?", "Orbitale werden in der Reihenfolge steigender Energie besetzt.",
    ["Alle Orbitale einer Schale werden gleichzeitig besetzt.", "Zuerst wird das Orbital mit der höchsten Energie besetzt.",
     "Elektronen verteilen sich zufällig auf alle Orbitale."],
    "Der Grundzustand eines Atoms ist der energieärmste Zustand. Deshalb werden zuerst die energieärmsten Orbitale besetzt.")
order("Bringe die Unterniveaus in die Reihenfolge, in der sie im Grundzustand besetzt werden.", ["1s", "2s", "2p", "3s", "3p", "4s", "3d"],
      "Das 4s-Niveau liegt energetisch unter 3d und wird daher zuerst besetzt. Erst danach folgt 3d.", "4s kommt vor 3d")
mc1("Welche Elektronenkonfiguration hat ein Stickstoff-Atom (Z = 7) im Grundzustand?", "1s² 2s² 2p³", ["1s² 2s² 2p⁵", "1s² 2s³ 2p²", "1s² 2s² 2p⁶"],
    "7 Elektronen: 2 + 2 + 3. Die drei 2p-Elektronen besetzen nach der Hundschen Regel einzeln je ein p-Orbital.", "7 Elektronen verteilen")
mc1("Welche Elektronenkonfiguration hat ein Chlor-Atom (Z = 17)?", "1s² 2s² 2p⁶ 3s² 3p⁵", ["1s² 2s² 2p⁶ 3s² 3p⁶", "1s² 2s² 2p⁶ 3s² 3p³", "1s² 2s² 2p⁶ 3s³ 3p⁴"],
    "2 + 2 + 6 + 2 + 5 = 17. Chlor hat sieben Valenzelektronen (3s² 3p⁵) und steht in der 7. Hauptgruppe.", "7 Valenzelektronen")
mc1("Welches Atom hat die Elektronenkonfiguration 1s² 2s² 2p⁶ 3s² 3p⁶ 4s²?", "Calcium", ["Kalium", "Argon", "Scandium"],
    "Die Summe ist 20 Elektronen, also Ordnungszahl 20 (Calcium). Kalium hätte 19, Scandium 21 Elektronen.", "Zähle die Elektronen.")
mc1("Welche Konfiguration hat ein Eisen-Atom (Z = 26) im Grundzustand?", "[Ar] 3d⁶ 4s²", ["[Ar] 3d⁸", "[Ar] 3d⁴ 4s⁴", "[Ar] 4s² 4p⁶"],
    "Argon hat 18 Elektronen. Es folgen 4s² und dann 3d⁶ (2 + 6 = 8 weitere Elektronen, zusammen 26).", "[Ar] steht für 18 Elektronen.")
mc1("Welche Konfiguration hat das Fe³⁺-Ion?", "[Ar] 3d⁵", ["[Ar] 3d⁶ 4s¹", "[Ar] 3d³ 4s²", "[Ar] 3d⁸"],
    "Beim Bilden von Kationen verlassen zuerst die 4s-Elektronen das Atom, dann ein 3d-Elektron. Fe³⁺ hat 23 Elektronen: [Ar] 3d⁵ (halb besetzt, besonders stabil).",
    "Zuerst geht 4s.")
mc1("Welche Konfiguration hat ein Zn²⁺-Ion?", "[Ar] 3d¹⁰", ["[Ar] 3d⁸ 4s²", "[Ar] 3d¹⁰ 4s²", "[Ar] 3d⁹"],
    "Zink ([Ar] 3d¹⁰ 4s²) gibt die beiden 4s-Elektronen ab. Die vollbesetzte 3d-Unterschale bleibt.", "Das Ion hat zwei Elektronen weniger.")
tf("Beim Chrom-Atom ist die Konfiguration [Ar] 3d⁵ 4s¹ energetisch günstiger als [Ar] 3d⁴ 4s².", True,
   "Richtig. Halb besetzte d-Unterschalen sind besonders stabil. Chrom (und ebenso Kupfer mit 3d¹⁰ 4s¹) ist deshalb eine bekannte Ausnahme vom einfachen Schema.")
mc1("Wie viele ungepaarte Elektronen hat ein Sauerstoff-Atom im Grundzustand (1s² 2s² 2p⁴)?", "2", ["0", "4", "1"],
    "Die vier 2p-Elektronen verteilen sich nach Hund: ein Orbital ist doppelt besetzt, zwei Orbitale haben je ein einzelnes Elektron.", "p-Orbitale: 3 Stück")
calc("Wie viele ungepaarte Elektronen hat ein Kohlenstoff-Atom im Grundzustand (1s² 2s² 2p²)?", "2",
     "Die beiden 2p-Elektronen besetzen nach der Hundschen Regel zwei verschiedene p-Orbitale mit parallelem Spin.", "Hundsche Regel")
mc1("Was folgt aus der Elektronenkonfiguration 3s² 3p¹ für die Stellung im PSE?", "3. Periode, 3. Hauptgruppe (Aluminium)",
    ["3. Periode, 1. Hauptgruppe", "1. Periode, 3. Hauptgruppe", "3. Periode, Nebengruppe"],
    "Die höchste Schale (n = 3) gibt die Periode, die Zahl der Valenzelektronen (2 + 1 = 3) die Hauptgruppe.", "n gibt die Periode.")
cloze("Bei den Hauptgruppenelementen werden ___- und ___-Orbitale der äußeren Schale besetzt.", [["s", "s-"], ["p", "p-"]],
      "Der s-Block (1. und 2. Hauptgruppe) und der p-Block (13. bis 18. Gruppe) bilden die Hauptgruppen. Die Nebengruppen gehören zum d-Block.")
cloze("Bei den Nebengruppenelementen wird die ___-Unterschale der zweitäußersten Schale aufgefüllt.", [["d", "d-"]],
      "Auf 4s folgt 3d, auf 5s folgt 4d usw. Deshalb haben Nebengruppenelemente meist zwei s-Valenzelektronen und variable d-Elektronen.")
mc1("Warum zeigen Nebengruppenelemente wie Eisen oft mehrere Oxidationsstufen?",
    "Neben den s-Elektronen können auch d-Elektronen abgegeben werden, da 4s und 3d energetisch nahe beieinander liegen.",
    ["Sie haben mehr Protonen als Hauptgruppenelemente.", "Sie besitzen keine Valenzelektronen.", "Ihre Atome sind größer als alle anderen."],
    "Fe kann 2 Elektronen (Fe²⁺) oder 3 Elektronen (Fe³⁺) abgeben. Fe³⁺ mit halb besetzter d-Schale ist besonders stabil.")
mc1("Wodurch entsteht die Flammenfärbung eines Salzes?",
    "Elektronen werden angeregt und senden beim Zurückfallen auf ein tieferes Niveau Licht bestimmter Wellenlänge aus.",
    ["Das Salz verbrennt zu farbigen Oxiden.", "Die Atomkerne senden Strahlung aus.", "Die Ionen schmelzen und leuchten wie glühendes Metall."],
    "Die Wärme der Flamme hebt Elektronen auf höhere Energieniveaus. Beim Rückfall wird die Energiedifferenz als Licht abgegeben, dessen Farbe vom Element abhängt.")
match("Ordne dem Metallion die typische Flammenfarbe zu.",
      [["Natrium", "intensiv gelb"], ["Kalium", "violett"], ["Lithium", "karminrot"], ["Kupfer", "grün bis blaugrün"]],
      "Die Flammenfärbung dient zum Nachweis von Elementen in Salzen, etwa zur Unterscheidung von Natrium- und Kaliumsalzen.", "Feuerwerk")
tf("Ein Emissionsspektrum eines Elements besteht aus einzelnen Linien, weil nur bestimmte Energiesprünge der Elektronen möglich sind.", True,
   "Richtig. Die Energieniveaus im Atom sind gequantelt. Jede Linie entspricht einem Übergang zwischen zwei Niveaus mit ΔE = h · f.",
   "Quantelung")
mc1("Welche Aussage zu Orbitalen ist richtig?", "Ein Orbital beschreibt den Raum, in dem ein Elektron mit hoher Wahrscheinlichkeit anzutreffen ist.",
    ["Ein Orbital ist eine feste Kreisbahn des Elektrons.", "Ein Orbital ist ein Bereich im Atomkern.", "Ein Orbital kann beliebig viele Elektronen aufnehmen."],
    "Das Orbitalmodell ersetzt die Kreisbahnen des Bohrschen Modells durch Aufenthaltswahrscheinlichkeiten.", "Wahrscheinlichkeit")
match("Ordne die Bindungsart dem Beispiel zu.",
      [["Ionenbindung", "Natriumchlorid NaCl"], ["unpolare Elektronenpaarbindung", "Chlor Cl₂"], ["polare Elektronenpaarbindung", "Chlorwasserstoff HCl"],
       ["Metallbindung", "Kupfer Cu"]],
      "Der Unterschied der Elektronegativität (ΔEN) entscheidet: Bei NaCl ist er sehr groß, bei HCl mittel, bei Cl₂ null. Metalle haben ein Elektronengas.",
      "Berechne ΔEN.")
calc("Berechne die Elektronegativitätsdifferenz der Bindung H–Cl (EN: H 2,2; Cl 3,0).", "0,8",
     "ΔEN = 3,0 − 2,2 = 0,8. Die Bindung ist polar. Das Cl-Atom trägt eine negative Teilladung (δ−).", "Größere minus kleinere EN")
mc1("Welche Bindung ist am stärksten polar? (EN: H 2,2; C 2,5; N 3,0; O 3,5)", "O–H", ["C–H", "N–H", "C–C"],
    "ΔEN beträgt bei O–H 1,3, bei N–H 0,8, bei C–H 0,3 und bei C–C null.", "Größte Differenz")
mc1("Warum leitet festes Natriumchlorid den Strom nicht, die Schmelze aber schon?", "Im Feststoff sind die Ionen im Gitter fixiert, in der Schmelze beweglich.",
    ["Im Feststoff fehlen die Elektronen, in der Schmelze sind sie vorhanden.", "Natriumchlorid ist nur flüssig ein Salz.", "In der Schmelze bilden sich Metallatome."],
    "Ladungsträger sind beim Salz die Ionen. Sie müssen sich frei bewegen können, was in Schmelze und Lösung gilt.")
mc1("Warum sind Metalle gut verformbar?", "Die Atomrümpfe lassen sich im Elektronengas verschieben, ohne dass die Bindung bricht.",
    ["Metalle bestehen aus einzelnen Molekülen, die aneinander vorbeigleiten.", "Metallbindungen sind gerichtet wie bei Diamant.", "Metalle enthalten Ionen mit gleicher Ladung."],
    "Das Elektronengas hält die positiven Atomrümpfe zusammen, egal wie sie angeordnet sind. Ein Ionengitter dagegen bricht, wenn sich gleichnamige Ionen gegenüberstehen.")
mc1("Warum sind Ionenkristalle spröde?", "Beim Verschieben des Gitters stehen sich gleichnamige Ionen gegenüber und stoßen sich ab.",
    ["Die Ionen sind sehr klein.", "Die Elektronen im Gitter sind frei beweglich.", "Zwischen den Ionen wirken nur Wasserstoffbrücken."],
    "Schon eine kleine Verschiebung um eine halbe Gitterposition lässt das Gitter zerspringen.")
mc1("Welche Valenzstrichformel gehört zu Ammoniak NH₃?", "Das N-Atom hat drei Bindungen zu H und ein freies Elektronenpaar.",
    ["Das N-Atom hat vier Bindungen zu H.", "Das N-Atom hat drei Bindungen und kein freies Elektronenpaar.", "Das N-Atom hat zwei Bindungen und zwei freie Elektronenpaare."],
    "Stickstoff hat 5 Valenzelektronen. Drei bilden Bindungen, zwei bleiben als freies Paar. So entsteht das Oktett.", "5 Valenzelektronen")
match("Ordne dem Molekül die Geometrie nach dem EPA-Modell zu.",
      [["Kohlenstoffdioxid CO₂", "linear"], ["Wasser H₂O", "gewinkelt"], ["Methan CH₄", "tetraedrisch"], ["Ammoniak NH₃", "trigonal-pyramidal"]],
      "Bindende und freie Elektronenpaare stoßen sich ab und gehen sich möglichst aus dem Weg. Freie Paare verengen den Bindungswinkel.", "Zähle freie Elektronenpaare.")
mc1("Wie groß ist der Bindungswinkel im Methan-Molekül?", "etwa 109,5°", ["90°", "120°", "180°"],
    "Vier bindende Elektronenpaare ordnen sich tetraedrisch an. Das gibt 109,5° zwischen den Bindungen.", "Tetraeder")
mc1("Warum ist der H–O–H-Winkel im Wasser-Molekül kleiner als der Tetraederwinkel?", "Die beiden freien Elektronenpaare brauchen mehr Platz und drücken die Bindungen zusammen.",
    ["Sauerstoff ist kleiner als Kohlenstoff.", "Wasserstoff-Atome ziehen einander an.", "Wasser ist ein Salz."],
    "Der Winkel beträgt etwa 104,5°. Freie Paare stoßen die bindenden Paare stärker ab als bindende Paare einander.")
mc1("Welche Form hat das Ammonium-Ion NH₄⁺?", "tetraedrisch", ["trigonal-pyramidal", "quadratisch-planar", "linear"],
    "Das N-Atom hat vier bindende Elektronenpaare und kein freies Paar, also wie Methan ein Tetraeder.", "Wie viele freie Paare?")
mc1("Warum ist das H₂O-Molekül ein Dipol, das CO₂-Molekül aber nicht?", "H₂O ist gewinkelt, die Teilladungen fallen nicht zusammen. CO₂ ist linear, die Wirkungen heben sich auf.",
    ["CO₂ enthält keine polaren Bindungen.", "Wasser besitzt Ionenbindungen.", "Sauerstoff ist in CO₂ weniger elektronegativ."],
    "Beide Moleküle haben polare Bindungen. Entscheidend ist die Geometrie.", "Geometrie")
match("Ordne die zwischenmolekulare Kraft dem Beispiel zu.",
      [["London-Kräfte (van-der-Waals)", "Methan CH₄"], ["Dipol-Dipol-Wechselwirkung", "Chlorwasserstoff HCl (flüssig)"],
       ["Wasserstoffbrücken", "Wasser H₂O"], ["Ionen-Dipol-Wechselwirkung", "Natrium-Ionen in Wasser"]],
      "Unpolare Moleküle haben nur van-der-Waals-Kräfte. Wasserstoffbrücken brauchen ein H-Atom an N, O oder F.", "Polar oder unpolar?")
mc1("Welche Voraussetzung ist für Wasserstoffbrücken nötig?", "Ein H-Atom ist an N, O oder F gebunden und trifft auf ein freies Elektronenpaar eines solchen Atoms.",
    ["Beide Moleküle müssen ein Metall enthalten.", "Die Moleküle müssen unpolar sein.", "Die Moleküle müssen Ionen sein."],
    "Die stark polare X–H-Bindung macht H positiv. Es wird vom freien Elektronenpaar eines Nachbarmoleküls angezogen.")
mc1("Warum siedet Wasser (100 °C) viel höher als Schwefelwasserstoff H₂S (−60 °C)?", "Zwischen Wassermolekülen wirken Wasserstoffbrücken.",
    ["Wasser hat die größere Molekülmasse.", "Wasser ist ein Salz.", "H₂S bildet stärkere London-Kräfte."],
    "Schwefel ist weniger elektronegativ als Sauerstoff. Zwischen H₂S-Molekülen bilden sich praktisch keine Wasserstoffbrücken.")
mc1("Welcher Stoff hat die höchste Siedetemperatur?", "Ethanol C₂H₅OH (78 °C)", ["Ethan C₂H₆ (−89 °C)", "Methan CH₄ (−162 °C)", "Propan C₃H₈ (−42 °C)"],
    "Ethanol hat eine OH-Gruppe und bildet Wasserstoffbrücken. Die Alkane haben nur schwache London-Kräfte.", "OH-Gruppe")
mc1("Warum steigt die Siedetemperatur der unverzweigten Alkane mit der Kettenlänge?", "Mit der Molekülgröße nehmen die London-Kräfte zu.",
    ["Die Bindungen zwischen C-Atomen werden polarer.", "Es bilden sich Wasserstoffbrücken.", "Die Moleküle werden zu Ionen."],
    "Größere Moleküle haben mehr Elektronen und eine größere Kontaktfläche. Das verstärkt die Anziehung.")
tf("Zwischen unpolaren Molekülen wirken keinerlei anziehende Kräfte.", False,
   "Falsch. Kurzzeitige Ladungsverschiebungen erzeugen temporäre Dipole und damit London-Kräfte. Sonst könnten Gase wie Methan nicht verflüssigt werden.")
mc1("Warum löst sich Natriumchlorid gut in Wasser?", "Wassermoleküle umgeben die Ionen (Hydratation) und lösen sie aus dem Gitter.",
    ["Wasser ist unpolar wie das Salz.", "Natriumchlorid reagiert mit Wasser zu Wasserstoff.", "Natrium und Chlor bilden mit Wasser Metallbindungen."],
    "Die Ionen-Dipol-Wechselwirkung und die frei werdende Hydratationsenthalpie gleichen die Gitterenergie aus.", "Ionen-Dipol")
mc1("Warum löst sich Öl nicht in Wasser?", "Unpolare Ölmoleküle können keine Wasserstoffbrücken ausbilden. Wasser bleibt lieber unter sich.",
    ["Öl hat eine höhere Elektronegativität.", "Öl ist ein Salz.", "Öl reagiert mit Wasser zu Säure."],
    "Gleiches löst sich in Gleichem: polar in polar, unpolar in unpolar.", "Gleiches in Gleichem")
mc1("Welcher Stoff löst sich am besten in Hexan (unpolar)?", "Heptan", ["Natriumchlorid", "Wasser", "Glucose"],
    "Heptan ist ein unpolarer Kohlenwasserstoff und wird von Hexan über London-Kräfte gelöst.")
mc1("Warum ist Diamant so hart?", "Jedes C-Atom ist über vier Elektronenpaarbindungen im Atomgitter verbunden.",
    ["Zwischen den C-Atomen wirken starke Wasserstoffbrücken.", "Diamant besteht aus Ionen.", "Diamant ist ein Metall mit Elektronengas."],
    "Das Atomgitter ist ein riesiges Molekül. Zum Schmelzen müssten viele Atombindungen gebrochen werden.")
mc1("Welche Stoffeigenschaft ist typisch für Ionenverbindungen?", "hohe Schmelztemperatur", ["gute Leitfähigkeit im festen Zustand", "gute Verformbarkeit", "niedriger Siedepunkt"],
    "Die starken Coulomb-Kräfte im Gitter erfordern viel Energie zum Auflösen. Fest leiten sie nicht, und sie sind spröde.")
mc1("Welcher Satz zum Komplex [Cu(H₂O)₆]²⁺ stimmt?", "Das Cu²⁺-Ion ist Zentralteilchen, die Wassermoleküle sind Liganden mit freiem Elektronenpaar.",
    ["Die Wassermoleküle sind das Zentralteilchen.", "Zwischen Cu²⁺ und Wasser liegt eine Ionenbindung.", "Der Komplex ist ungeladen."],
    "Die koordinative Bindung entsteht, weil der Ligand beide Bindungselektronen liefert. Die Koordinationszahl ist hier 6.", "Ligand = Elektronenpaar-Spender")
mc1("Wie lautet die Formel des tiefblauen Kupfer-Ammin-Komplexes?", "[Cu(NH₃)₄]²⁺", ["[Cu(H₂O)₆]²⁺", "[CuCl₄]²⁻", "[Fe(SCN)]²⁺"],
    "Gibt man Ammoniak zu einer Kupfersalzlösung, tauschen vier Wassermoleküle gegen NH₃ aus (Ligandenaustausch). Die Lösung färbt sich tiefblau. Der Nachweis von Cu²⁺ ist damit möglich.",
    "Ligandenaustausch")
mc1("Womit weist man Fe³⁺-Ionen nach?", "mit Thiocyanat-Ionen (SCN⁻): blutrote Färbung", ["mit Silbernitrat: weißer Niederschlag", "mit Kalkwasser: Trübung", "mit Flammenprobe: violett"],
    "Es bildet sich ein blutroter Eisen-Thiocyanato-Komplex, zum Beispiel [Fe(SCN)(H₂O)₅]²⁺.", "Blutrot")
tf("In einer koordinativen Bindung stammen beide Bindungselektronen vom Liganden.", True,
   "Richtig. Der Ligand stellt ein freies Elektronenpaar zur Verfügung, das Metall-Kation nimmt es auf.")
order("Ordne die Teilchen nach zunehmender Stärke der zwischenmolekularen Kräfte (Siedetemperatur steigt).", ["Methan CH₄", "Chlorwasserstoff HCl", "Ethanol C₂H₅OH", "Wasser H₂O"],
      "Methan hat nur schwache London-Kräfte, HCl ist ein Dipol, Ethanol und Wasser bilden Wasserstoffbrücken. Wasser bildet pro Molekül die meisten.",
      "Von unpolar bis H-Brücken")
cloze("Der Atomradius nimmt innerhalb einer Periode von links nach rechts ___, weil die Kernladung ___.", [["ab", "ab."], ["zunimmt", "steigt", "wächst"]],
      "Die Elektronen werden stärker vom Kern angezogen, obwohl die Schale gleich bleibt.")
mc1("Welches Teilchen hat die gleiche Elektronenkonfiguration wie Neon?", "Na⁺", ["Na", "Cl⁻", "Li⁺"],
    "Na⁺ hat 10 Elektronen (1s² 2s² 2p⁶) wie Neon. Auch O²⁻, F⁻ und Mg²⁺ haben diese Edelgaskonfiguration.", "10 Elektronen")
tf("Eine Doppelbindung besteht aus zwei gleichartigen σ-Bindungen.", False,
   "Falsch. Eine Doppelbindung besteht aus einer σ- und einer π-Bindung. Die π-Bindung entsteht durch Überlappung seitlicher p-Orbitale (eA).")
mc1("Was ist eine Nanostruktur?", "Ein Material, dessen Bausteine in mindestens einer Dimension etwa 1 bis 100 Nanometer groß sind.",
    ["Ein Material, das nur aus einem einzigen Atom besteht.", "Ein Stoff mit Siedetemperatur unter 1 °C.", "Ein Stoff aus 100 000 Atomen pro Mikrometer."],
    "Nanomaterialien wie Titandioxid-Teilchen in Sonnencreme haben wegen ihrer großen Oberfläche besondere Eigenschaften (eA).")


# ------------------------------------------------------------------ Energetik chemischer Reaktionen (Kl. 11/12)
def werte(v, einheit, *weitere):
    """Erlaubte Schreibweisen für einen Zahlenwert mit Einheit (Zahl allein, Plus-Zeichen, Dezimalkomma oder -punkt)."""
    s = str(v).replace(".", ",")
    out = [f"{s} {einheit}", s]
    if not str(v).startswith("-"):
        out += [f"+{s} {einheit}", f"+{s}"]
    for e in weitere:
        out += [f"{s} {e}"]
    return out + [x.replace(",", ".") for x in out if "," in x]


HESS = ("Bildungsenthalpien ΔfH° in kJ/mol: CO₂(g) −394; H₂O(l) −286; H₂O(g) −242; CH₄(g) −75; C₃H₈(g) −104; "
        "C₂H₅OH(l) −278; CaCO₃(s) −1207; CaO(s) −635; NH₃(g) −46; NO(g) +91; Fe₂O₃(s) −824; Al₂O₃(s) −1676.")
new_topic("energetik", "Energetik: Enthalpie, Kalorimetrie und Satz von Hess", "11/12")
mc1("Was ist ein abgeschlossenes (isoliertes) System?", "ein System, das weder Stoff noch Energie mit der Umgebung austauscht",
    ["ein System, das nur Energie austauscht", "ein System, das nur Stoffe austauscht", "ein System, das beides frei austauscht"],
    "Ein offenes System tauscht Stoff und Energie aus, ein geschlossenes nur Energie. Das ideale Thermosgefäß kommt dem abgeschlossenen System nahe.")
match("Ordne das Systembeispiel der Systemart zu.",
      [["offenes Becherglas mit Wasser", "offenes System"], ["verschlossener Kolben im Wasserbad", "geschlossenes System"],
       ["ideale, verschlossene Thermosflasche", "abgeschlossenes System"]],
      "Entscheidend ist, was die Systemgrenze passieren darf: Stoff, Energie oder beides.", "Stoff und Energie")
cloze("Der erste Hauptsatz der Thermodynamik lautet: ΔU = ___ + ___ (Wärme plus Volumenarbeit).", [["Q"], ["W"]],
      "Die Innere Energie U ändert sich nur, wenn das System Wärme Q oder Arbeit W mit der Umgebung austauscht. Energie geht nicht verloren.", "Energieerhaltung")
mc1("Was gilt bei einer isochoren Reaktionsführung (konstantes Volumen)?", "Es wird keine Volumenarbeit verrichtet, deshalb ist ΔU gleich der ausgetauschten Wärme.",
    ["Der Druck ändert sich nie.", "Die Temperatur bleibt immer konstant.", "ΔH ist immer gleich null."],
    "Bei konstantem Volumen ist W = −p · ΔV = 0. Deshalb gilt ΔU = Q_V.")
mc1("Was gilt bei einer isobaren Reaktionsführung (konstanter Druck, offenes Gefäß)?", "Die ausgetauschte Wärme entspricht der Enthalpieänderung ΔH.",
    ["Die ausgetauschte Wärme entspricht der Entropie.", "Es wird keine Energie ausgetauscht.", "Das Volumen bleibt konstant."],
    "Mit H = U + p · V gilt bei konstantem Druck ΔH = Q_p. Die meisten Laborversuche laufen isobar.", "Offenes Becherglas")
mc1("Welches Vorzeichen hat ΔH bei einer exothermen Reaktion?", "negativ (Energie wird abgegeben)", ["positiv (Energie wird aufgenommen)", "null", "es hängt nur von der Temperatur ab"],
    "Das System gibt Wärme an die Umgebung ab. Seine Enthalpie sinkt, also ist ΔH < 0.", "Das System verliert Energie.")
tf("Bei einer endothermen Reaktion kühlt sich die Umgebung ab.", True,
   "Richtig. Das System nimmt Wärme aus der Umgebung auf (ΔH > 0). Beispiel: Lösen von Ammoniumnitrat im Kältepack.")
match("Ordne den Vorgang zu.", [["Verbrennung von Methan", "exotherm"], ["Zersetzung von Calciumcarbonat zu Branntkalk", "endotherm"],
                                ["Neutralisation von Salzsäure mit Natronlauge", "exotherm, ΔH ≈ −57 kJ/mol"], ["Verdampfen von Wasser", "endotherm, ΔH > 0"]],
      "Bindungsbildung setzt Energie frei, Bindungsspaltung und Verdampfen brauchen Energie.", "Wärme frei oder gebraucht?")
mc1("Was bedeutet die Standardbildungsenthalpie ΔfH°?", "die Reaktionswärme bei der Bildung von 1 mol einer Verbindung aus den Elementen unter Standardbedingungen",
    ["die Wärme beim Verbrennen von 1 g eines Stoffes", "die Wärme beim Lösen von 1 mol Salz", "die Energie zum Spalten aller Bindungen"],
    "Standardbedingungen sind 25 °C (298 K) und 1013 hPa. Die Elemente liegen in ihrer stabilsten Form vor.")
mc1("Welchen Wert hat ΔfH° für Sauerstoff O₂(g) bei Standardbedingungen?", "0 kJ/mol", ["−286 kJ/mol", "+249 kJ/mol", "−394 kJ/mol"],
    "Elemente in ihrer stabilsten Form haben per Definition ΔfH° = 0. Das gilt auch für N₂, H₂, Fe und Graphit.", "Bildung aus sich selbst")
mc1("Welche Reaktionsgleichung gehört zur Standardbildungsenthalpie von Wasser?", "H₂(g) + ½ O₂(g) → H₂O(l)", ["2 H₂(g) + O₂(g) → 2 H₂O(l)", "H₂O(l) → H₂(g) + ½ O₂(g)", "H(g) + OH(g) → H₂O(l)"],
    "Es wird genau 1 mol Wasser aus den Elementen gebildet, daher der Bruch ½ als Koeffizient.", "Genau 1 mol des Produkts")
mc1("Die Einheit der Reaktionsenthalpie ΔrH ist …", "kJ/mol", ["kJ/(mol·K)", "J/K", "kg/mol"], "ΔrH gibt die Reaktionswärme je mol Formelumsatz an.", "Energie pro Stoffmenge")
mc1("Wie lautet die kalorimetrische Grundgleichung?", "Q = c · m · ΔT", ["Q = m / (c · ΔT)", "Q = c · ΔT / m", "Q = m · ΔT / c"],
    "Die aufgenommene oder abgegebene Wärme hängt von der spezifischen Wärmekapazität, der Masse und der Temperaturänderung ab.")
calc("Welche Wärme nehmen 250 g Wasser auf, wenn sie um 8,0 K erwärmt werden? (c = 4,18 J/(g·K); Ergebnis in J)", "8360 J",
     "Q = 4,18 J/(g·K) · 250 g · 8,0 K = 8360 J (also 8,36 kJ).", "Q = c · m · ΔT")
num("Wie viel Wärme (in kJ) wird frei, wenn sich 100 g Wasser von 90 °C auf 20 °C abkühlen? (c = 4,18 J/(g·K))", ["29,26 kJ", "29,26", "29,3 kJ"],
     "ΔT = 70 K. Q = 4,18 · 100 · 70 = 29 260 J, also 29,26 kJ.", "Temperaturdifferenz zuerst berechnen")
num("Im Kalorimeter lösen sich 4,0 g Natriumhydroxid in 100 g Wasser. Die Temperatur steigt um 10,0 K. Welche Wärme (in J) wurde an das Wasser abgegeben? (c = 4,18 J/(g·K))",
    ["4180 J", "4180", "4,18 kJ"], "Q = 4,18 · 100 · 10,0 = 4180 J. Das Lösen von NaOH ist exotherm.", "Die Masse der Lösung ist hier vereinfacht 100 g.")
num("Für 0,10 mol Natronlauge und Salzsäure in 100 g Lösung steigt die Temperatur um 13,6 K. Wie groß ist die Neutralisationsenthalpie je mol (in kJ/mol)? (c = 4,18 J/(g·K))",
    ["-56,8 kJ/mol", "-56,8", "-56,85 kJ/mol", "-56,9 kJ/mol", "-57 kJ/mol", "-57"],
    "Q = 4,18 · 100 · 13,6 = 5685 J = 5,685 kJ. Je mol: 5,685 kJ : 0,10 mol ≈ 56,9 kJ/mol. Die Reaktion ist exotherm, also ΔrH ≈ −57 kJ/mol.", "Q durch n teilen und Vorzeichen beachten")
num("Bei der Neutralisation werden je mol 57 kJ frei. Wie viel Wärme (in kJ) entsteht, wenn 0,050 mol H⁺ mit 0,050 mol OH⁻ reagieren?", ["2,85 kJ", "2,85", "2,9 kJ"],
    "Q = 57 kJ/mol · 0,050 mol = 2,85 kJ.", "Q = n · |ΔrH|")
mc1("Was ist ein Nachteil eines einfachen Kalorimeters aus einem Becherglas?", "Ein Teil der Wärme geht an Gefäß und Umgebung verloren, der Messwert fällt zu klein aus.",
    ["Die Reaktion läuft dann nicht ab.", "Die Temperatur kann nicht gemessen werden.", "Es kann nur Wasser benutzt werden."],
    "Man bestimmt deshalb die Wärmekapazität des Kalorimeters oder isoliert es besser.")
tf("Der Satz von Hess besagt, dass die Reaktionsenthalpie vom Reaktionsweg unabhängig ist.", True,
   "Richtig. Die Enthalpie ist eine Zustandsgröße. Es zählen nur Anfangs- und Endzustand, nicht die Zwischenstufen.")
mc1("Wie berechnet man die Reaktionsenthalpie aus Bildungsenthalpien?", "ΔrH = Σ ΔfH(Produkte) − Σ ΔfH(Edukte), jeweils mit den Koeffizienten multipliziert",
    ["ΔrH = Σ ΔfH(Edukte) − Σ ΔfH(Produkte)", "ΔrH = Σ ΔfH(Produkte) + Σ ΔfH(Edukte)", "ΔrH = ΔfH(Produkt) · ΔfH(Edukt)"],
    "Man „baut“ gedanklich erst die Edukte ab (umgekehrte Bildung) und dann die Produkte auf.", "Produkte minus Edukte")
num(f"Berechne ΔrH für CH₄(g) + 2 O₂(g) → CO₂(g) + 2 H₂O(l). {HESS}", werte(-891, "kJ/mol"),
    "ΔrH = [−394 + 2 · (−286)] − [−75 + 2 · 0] = −966 + 75 = −891 kJ/mol. O₂ ist ein Element, ΔfH = 0.", "Koeffizienten beachten")
num(f"Berechne ΔrH für C₃H₈(g) + 5 O₂(g) → 3 CO₂(g) + 4 H₂O(l). {HESS}", werte(-2222, "kJ/mol"),
    "ΔrH = [3 · (−394) + 4 · (−286)] − [−104] = (−1182 − 1144) + 104 = −2222 kJ/mol.", "Produkte mit Koeffizienten")
num(f"Berechne ΔrH für C₂H₅OH(l) + 3 O₂(g) → 2 CO₂(g) + 3 H₂O(l). {HESS}", werte(-1368, "kJ/mol"),
    "ΔrH = [2 · (−394) + 3 · (−286)] − (−278) = −1646 + 278 = −1368 kJ/mol.", "Elemente haben 0")
num(f"Berechne ΔrH für CaCO₃(s) → CaO(s) + CO₂(g). {HESS}", werte(178, "kJ/mol"),
    "ΔrH = (−635 − 394) − (−1207) = −1029 + 1207 = +178 kJ/mol. Die Reaktion ist endotherm (Kalkbrennen).", "Vorzeichen: endotherm?")
num(f"Berechne ΔrH für N₂(g) + O₂(g) → 2 NO(g). {HESS}", werte(182, "kJ/mol"),
    "ΔrH = 2 · (+91) − 0 = +182 kJ/mol. Die Reaktion läuft nur bei sehr hohen Temperaturen, zum Beispiel im Motor oder im Blitz.", "Elemente: 0")
num(f"Berechne ΔrH für Fe₂O₃(s) + 2 Al(s) → Al₂O₃(s) + 2 Fe(s) (Thermit-Reaktion). {HESS}", werte(-852, "kJ/mol"),
    "ΔrH = (−1676 + 0) − (−824 + 0) = −852 kJ/mol. Die Reaktion ist stark exotherm und erzeugt flüssiges Eisen.", "Elemente Al und Fe: 0")
num(f"Wie groß ist ΔrH für N₂(g) + 3 H₂(g) → 2 NH₃(g)? {HESS}", werte(-92, "kJ/mol"),
    "ΔrH = 2 · (−46) − 0 = −92 kJ/mol. Das ist die exotherme Ammoniaksynthese nach Haber-Bosch.", "2 mol Ammoniak entstehen")
num("Aus ΔfH°(CO₂) = −394 kJ/mol und der Reaktion CO + ½ O₂ → CO₂ mit ΔrH = −283 kJ/mol soll ΔfH° für CO berechnet werden. Wie groß ist ΔfH°(CO) in kJ/mol?",
    werte(-111, "kJ/mol"),
    "Die Reaktionsenthalpie ist −283 = (−394) − ΔfH(CO). Auflösen: ΔfH(CO) = −394 + 283 = −111 kJ/mol. Mit dem Satz von Hess lässt sich so ein Wert bestimmen, den man nicht direkt messen kann.",
    "Zwei Reaktionen addieren")
num("Bei der Verbrennung von Ethanol werden je mol 1368 kJ frei (M = 46 g/mol). Wie viel Energie wird beim Verbrennen von 23 g frei (in kJ)?", ["684 kJ", "684"],
    "23 g sind 0,5 mol. 0,5 mol · 1368 kJ/mol = 684 kJ.", "n = m / M")
num("Bei der Verbrennung von Methan werden je mol 891 kJ frei (M = 16 g/mol). Wie viel Energie wird beim Verbrennen von 32 g frei (in kJ)?", ["1782 kJ", "1782"],
    "32 g sind 2 mol. 2 · 891 kJ = 1782 kJ.", "n = m / M")
mc1("Welcher Brennstoff liefert je Gramm mehr Energie? (CH₄: 891 kJ/mol, M = 16 g/mol; C₂H₅OH: 1368 kJ/mol, M = 46 g/mol)", "Methan (≈ 56 kJ/g)",
    ["Ethanol (≈ 30 kJ/g)", "beide gleich viel", "Man kann es nicht berechnen."],
    "Methan: 891 : 16 ≈ 55,7 kJ/g. Ethanol: 1368 : 46 ≈ 29,7 kJ/g. Je Gramm ist Methan wirksamer.", "Durch M teilen")
mc1("Warum ist die Verbrennungsenthalpie von Wasserstoff beim Bilden von flüssigem Wasser (−286 kJ/mol) größer im Betrag als beim Bilden von Wasserdampf (−242 kJ/mol)?",
    "Beim Kondensieren des Dampfes wird zusätzlich Verdampfungswärme frei.", ["Wasserdampf enthält mehr Wasserstoff.", "Flüssiges Wasser hat eine höhere Dichte, deshalb mehr Masse.", "Die Reaktion verläuft bei anderem Druck."],
    "286 − 242 = 44 kJ/mol. Das ist die Kondensationsenthalpie von Wasser. Daher unterscheidet man Brennwert und Heizwert.")
mc1("Wie lässt sich der exotherme Lösevorgang von Natriumhydroxid erklären?", "Die frei werdende Hydratationsenthalpie ist größer als die für das Aufbrechen des Gitters nötige Gitterenthalpie.",
    ["Die Gitterenthalpie ist größer als die Hydratationsenthalpie.", "Beim Lösen wird nur Gitterenergie frei.", "NaOH reagiert dabei mit der Luft."],
    "ΔLH = Gitterenthalpie (aufwenden) + Hydratationsenthalpie (frei). Überwiegt die Hydratation, ist der Vorgang exotherm.", "Gitter brechen kostet, Hydratation setzt frei")
tf("Beim Lösen von Ammoniumnitrat in Wasser überwiegt die Gitterenthalpie über die Hydratationsenthalpie.", True,
   "Richtig. Der Lösevorgang ist endotherm (ΔLH > 0). Die Lösung kühlt sich ab, was in Kühlpacks genutzt wird.")
mc1("Was beschreibt die Entropie S?", "ein Maß für die Unordnung (Zahl der Mikrozustände) eines Systems", ["die in einem Stoff gespeicherte Wärme", "die Energie, die zum Starten einer Reaktion nötig ist", "die Temperatur eines Stoffes"],
    "Je mehr Möglichkeiten es gibt, die Teilchen und ihre Energie zu verteilen, desto größer ist S. Einheit: J/(mol·K).")
order("Ordne die Aggregatzustände nach zunehmender molarer Entropie von Wasser.", ["Eis", "flüssiges Wasser", "Wasserdampf"],
      "Im Gas sind die Teilchen am freiesten beweglich, im Feststoff am geordnetsten.", "Je freier, desto mehr Entropie")
mc1("Bei welcher Reaktion nimmt die Entropie deutlich ab?", "N₂(g) + 3 H₂(g) → 2 NH₃(g)", ["CaCO₃(s) → CaO(s) + CO₂(g)", "2 H₂O(l) → 2 H₂(g) + O₂(g)", "H₂(g) + Cl₂(g) → 2 HCl(g)"],
    "Aus 4 mol Gas werden 2 mol Gas, die Unordnung sinkt. Bei den anderen Reaktionen entsteht mehr Gas.", "Gasmoleküle zählen")
num("Berechne ΔrS für N₂ + 3 H₂ → 2 NH₃. S°: N₂ 192, H₂ 131, NH₃ 193 (jeweils in J/(mol·K)). Ergebnis in J/(mol·K).",
    werte(-199, "J/(mol·K)", "J/(mol K)", "J/mol/K"), "ΔrS = 2 · 193 − (192 + 3 · 131) = 386 − 585 = −199 J/(mol·K).", "Produkte minus Edukte")
num("Berechne ΔrS für CaCO₃(s) → CaO(s) + CO₂(g). S°: CaCO₃ 93, CaO 38, CO₂ 214 (in J/(mol·K)).", werte(159, "J/(mol·K)", "J/(mol K)", "J/mol/K"),
    "ΔrS = (38 + 214) − 93 = +159 J/(mol·K). Es entsteht ein Gas, die Entropie nimmt stark zu.", "Gasbildung")
mc1("Wie lautet die Gibbs-Helmholtz-Gleichung?", "ΔG = ΔH − T · ΔS", ["ΔG = ΔH + T · ΔS", "ΔG = ΔS − T · ΔH", "ΔG = T / (ΔH · ΔS)"],
    "Die freie Enthalpie ΔG verbindet Energieänderung und Unordnungsänderung. T muss in Kelvin angegeben werden.")
mc1("Was bedeutet ΔG < 0 für eine Reaktion?", "Die Reaktion läuft freiwillig ab (exergonisch).", ["Die Reaktion läuft nie ab.", "Die Reaktion ist immer endotherm.", "Die Reaktion steht im Gleichgewicht."],
    "ΔG = 0 bedeutet Gleichgewicht, ΔG > 0 eine endergonische Reaktion, die nicht freiwillig abläuft.")
num("Berechne ΔG bei 298 K: ΔH = −92 kJ/mol, ΔS = −199 J/(mol·K). Ergebnis in kJ/mol (T · ΔS zuerst in kJ umrechnen).",
    ["-32,7 kJ/mol", "-32,7", "-33 kJ/mol", "-33"], "ΔG = −92 − 298 · (−0,199) = −92 + 59,3 = −32,7 kJ/mol. Die Reaktion ist bei 298 K exergonisch.",
    "J in kJ umrechnen")
num("Berechne ΔG bei 298 K für CaCO₃ → CaO + CO₂: ΔH = +178 kJ/mol, ΔS = +159 J/(mol·K). Ergebnis in kJ/mol.",
    ["130,6 kJ/mol", "130,6", "131 kJ/mol", "131", "+130,6 kJ/mol"], "ΔG = 178 − 298 · 0,159 = 178 − 47,4 = 130,6 kJ/mol. Bei Raumtemperatur läuft die Zersetzung nicht freiwillig ab.", "ΔS in kJ/(mol·K)")
num("Ab welcher Temperatur (in K) läuft eine Reaktion mit ΔH = +180 kJ/mol und ΔS = +150 J/(mol·K) freiwillig ab?", ["1200 K", "1200"],
    "Grenzfall ΔG = 0, also T = ΔH / ΔS = 180 000 J/mol : 150 J/(mol·K) = 1200 K. Oberhalb davon überwiegt der Entropiebeitrag.", "ΔG = 0 setzen")
mc1("Eine Reaktion hat ΔH < 0 und ΔS > 0. Wann läuft sie freiwillig ab?", "bei jeder Temperatur", ["nur bei hoher Temperatur", "nur bei niedriger Temperatur", "nie"],
    "Beide Beiträge machen ΔG = ΔH − T · ΔS negativ. Beispiel: Zerfall von Wasserstoffperoxid in Wasser und Sauerstoff.", "Beide Terme günstig")
mc1("Eine Reaktion hat ΔH > 0 und ΔS < 0. Was gilt?", "Sie läuft bei keiner Temperatur freiwillig ab.", ["Sie läuft bei hohen Temperaturen ab.", "Sie läuft bei tiefen Temperaturen ab.", "Sie ist immer im Gleichgewicht."],
    "ΔG = ΔH − T · ΔS ist stets positiv, weil −T · ΔS auch positiv ist.")
mc1("Warum läuft die Ammoniaksynthese (ΔH < 0, ΔS < 0) bei tiefen Temperaturen thermodynamisch günstiger?", "Bei niedriger Temperatur ist der ungünstige Term −T · ΔS klein.",
    ["Tiefe Temperatur senkt ΔH auf null.", "ΔS wird bei Kälte positiv.", "Der Druck sinkt von selbst."],
    "Technisch wählt man trotzdem etwa 450 °C, weil die Reaktion bei niedriger Temperatur viel zu langsam abläuft.")
tf("Die Entropie eines abgeschlossenen Systems kann bei einem freiwilligen Vorgang nicht abnehmen.", True,
   "Richtig. Das ist der zweite Hauptsatz der Thermodynamik. Reaktionen können das System nur dann ordnen, wenn die Umgebung mehr Unordnung bekommt.")
free("Erkläre, warum das Auflösen von Ammoniumnitrat in Wasser freiwillig abläuft, obwohl es endotherm ist. Gehe auf Enthalpie und Entropie ein.",
     "Der Lösevorgang ist endotherm (ΔH > 0), weil die Gitterenthalpie größer ist als die Hydratationsenthalpie. Beim Lösen werden aber die geordneten Ionen im Kristall in der Lösung "
     "frei beweglich, die Entropie nimmt stark zu (ΔS > 0). Bei Raumtemperatur ist der Term T·ΔS größer als ΔH, daher ist ΔG = ΔH − T·ΔS negativ und der Vorgang läuft freiwillig ab. "
     "Die Lösung kühlt sich dabei ab.",
     ["ΔH > 0 begründet", "ΔS > 0 begründet", "ΔG = ΔH − T·ΔS verwendet", "Schluss ΔG < 0"])


# ------------------------------------------------------------------ Kinetik und chemisches Gleichgewicht (Kl. 11/12)
new_topic("gleichgewicht", "Kinetik, chemisches Gleichgewicht und Löslichkeit", "11/12")
mc1("Wie ist die Stoffmengenkonzentration c eines gelösten Stoffes definiert?", "c = n / V (Stoffmenge je Volumen der Lösung)", ["c = m / V", "c = n / m", "c = V / n"],
    "Die Einheit ist mol/L. Die Massenkonzentration β = m / V (g/L) ist etwas anderes.", "Einheit mol/L")
num("0,50 mol Natriumchlorid sind in 250 mL Lösung gelöst. Wie groß ist c in mol/L?", ["2 mol/L", "2", "2,0 mol/L", "2,0"],
    "c = 0,50 mol : 0,250 L = 2,0 mol/L.", "250 mL = 0,250 L")
num("5,85 g Natriumchlorid (M = 58,5 g/mol) werden zu 500 mL Lösung aufgefüllt. Berechne c in mol/L.", ["0,2 mol/L", "0,2", "0,20 mol/L", "0,20"],
    "n = 5,85 g : 58,5 g/mol = 0,100 mol. c = 0,100 mol : 0,500 L = 0,20 mol/L.", "Erst n berechnen")
num("Wie viel Natriumhydroxid (M = 40 g/mol) in g braucht man für 250 mL Natronlauge mit c = 0,40 mol/L?", ["4 g", "4", "4,0 g", "4,0"],
    "n = c · V = 0,40 mol/L · 0,250 L = 0,10 mol. m = n · M = 0,10 mol · 40 g/mol = 4,0 g.", "n = c · V")
num("Welche Stoffmenge (in mol) steckt in 200 mL Salzsäure mit c = 0,25 mol/L?", ["0,05 mol", "0,05", "0,050 mol", "0,050"], "n = c · V = 0,25 mol/L · 0,200 L = 0,050 mol.", "n = c · V")
num("In 1,0 L Lösung sind 2,24 L Chlorwasserstoff-Gas (Normbedingungen, Vm = 22,4 L/mol) gelöst. Wie groß ist c(HCl) in mol/L?", ["0,1 mol/L", "0,1", "0,10 mol/L", "0,10"],
    "n = V : Vm = 2,24 L : 22,4 L/mol = 0,10 mol. c = 0,10 mol : 1,0 L = 0,10 mol/L.", "n = V / Vm")
mc1("Wie ist die Reaktionsgeschwindigkeit definiert?", "v = Änderung der Konzentration pro Zeit (Δc / Δt)", ["v = Änderung der Masse eines Gefäßes", "v = Δt / Δc", "v = Aktivierungsenergie / Zeit"],
    "Für ein Produkt ist Δc positiv, für ein Edukt wird ein Minuszeichen gesetzt, damit v positiv bleibt.", "Konzentration pro Zeit")
num("Die Konzentration eines Eduktes sinkt in 30 s von 0,80 mol/L auf 0,50 mol/L. Wie groß ist die mittlere Reaktionsgeschwindigkeit in mol/(L·s)?",
    ["0,01 mol/(L·s)", "0,01", "0,010 mol/(L·s)", "0,010", "0,01 mol/L/s"], "v = −Δc / Δt = 0,30 mol/L : 30 s = 0,010 mol/(L·s).", "Δc geteilt durch Δt")
mc1("Welche Methode eignet sich, die Geschwindigkeit der Reaktion Mg + 2 HCl → MgCl₂ + H₂ zu bestimmen?", "das entstehende Gasvolumen pro Zeit messen",
    ["die Farbe der Lösung beobachten", "die Dichte von Magnesium bestimmen", "den Siedepunkt der Salzsäure messen"],
    "Das Gas wird im Kolbenprober aufgefangen. Auch Massenabnahme, Leitfähigkeit oder Druck lassen sich verfolgen.")
match("Welche Messgröße eignet sich für welche Reaktion?",
      [["Magnesium + Salzsäure", "Volumen des entstehenden Wasserstoffs"], ["Marmor + Salzsäure im offenen Gefäß", "Masseabnahme durch CO₂"],
       ["Iod wird verbraucht (braune Lösung)", "Lichtabsorption (Farbintensität)"], ["Ionen werden verbraucht", "elektrische Leitfähigkeit"]],
      "Man wählt die Größe, die sich im Verlauf der Reaktion messbar ändert.", "Was ändert sich?")
mc1("Wie erklärt die Stoßtheorie, dass eine höhere Konzentration die Reaktion beschleunigt?", "Es gibt mehr Zusammenstöße pro Zeit, also mehr wirksame Stöße.",
    ["Die Aktivierungsenergie sinkt.", "Die Teilchen werden schneller.", "Die Teilchen verändern ihre Ladung."],
    "Nur Stöße mit genügend Energie und richtiger Orientierung führen zur Reaktion. Mehr Stöße bedeuten mehr wirksame Stöße.")
mc1("Wie erklärt die Stoßtheorie die RGT-Regel (+10 K ≈ doppelte Geschwindigkeit)?", "Bei höherer Temperatur haben deutlich mehr Teilchen die nötige Aktivierungsenergie.",
    ["Die Teilchen stoßen nur häufiger, die Energie ist egal.", "Die Aktivierungsenergie sinkt um die Hälfte.", "Der Druck steigt um 10 %."],
    "Der Anteil der Teilchen oberhalb der Aktivierungsenergie steigt stark. Auch die Stoßhäufigkeit wächst etwas.", "Teilchen mit genug Energie")
num("Nach der RGT-Regel verdoppelt sich die Geschwindigkeit je 10 K Temperaturerhöhung. Um welchen Faktor ist die Reaktion bei +30 K schneller?", ["8", "achtfach", "8-fach"],
    "Je 10 K Faktor 2, also 2 · 2 · 2 = 2³ = 8.", "Dreimal verdoppeln")
mc1("Was ist die Aktivierungsenergie?", "die Mindestenergie, die Teilchen beim Stoß für eine Reaktion benötigen", ["die bei der Reaktion frei werdende Wärme", "die Energie des Produkts", "die Wärmekapazität des Gefäßes"],
    "Sie entspricht dem Energieberg zwischen Edukten und Übergangszustand im Energiediagramm.", "Energieberg")
mc1("Wie wirkt ein Katalysator?", "Er senkt die Aktivierungsenergie über einen anderen Reaktionsweg mit anderem Übergangszustand.", ["Er erhöht die Reaktionsenthalpie.", "Er verschiebt das Gleichgewicht auf die Produktseite.", "Er wird dabei verbraucht."],
    "Der Katalysator wird zurückgebildet, verändert aber weder ΔH noch die Lage des Gleichgewichts.")
mc1("Was unterscheidet die homogene von der heterogenen Katalyse?", "Bei der homogenen Katalyse liegen Katalysator und Reaktanden in derselben Phase vor.",
    ["Bei der heterogenen Katalyse wird der Katalysator verbraucht.", "Die homogene Katalyse braucht immer Metalle.", "Bei der heterogenen Katalyse gibt es keinen Übergangszustand."],
    "Der Abgaskatalysator im Auto ist heterogen: festes Platin/Rhodium, gasförmige Reaktanden.")
match("Homogen oder heterogen?", [["Edelmetall-Katalysator im Auto (fest) mit Abgasen (Gas)", "heterogene Katalyse"],
                                  ["Iod-Ionen in wässriger Lösung zerlegen H₂O₂", "homogene Katalyse"]],
      "Maßgeblich ist, ob alle Stoffe in einer Phase vorliegen.", "Phasen vergleichen")
tf("Ein Katalysator verändert die Gleichgewichtskonstante Kc einer Reaktion nicht.", True,
   "Richtig. Er beschleunigt Hin- und Rückreaktion gleichermaßen. Das Gleichgewicht stellt sich nur schneller ein.")
tf("Enzyme sind Katalysatoren, die meist nur ein bestimmtes Substrat umsetzen (selektive Wirkung).", True,
   "Richtig. Enzyme sind Biokatalysatoren. Ihre Wirkung ist hoch selektiv und passt zum Schlüssel-Schloss-Prinzip.")
mc1("Was kennzeichnet ein chemisches Gleichgewicht auf Teilchenebene?", "Hin- und Rückreaktion laufen mit gleicher Geschwindigkeit weiter (dynamisches Gleichgewicht).", ["Alle Reaktionen sind zum Stillstand gekommen.", "Es gibt keine Edukte mehr.", "Die Rückreaktion läuft nie ab."],
    "Auf Stoffebene bleiben die Konzentrationen konstant, aber auf Teilchenebene wandeln sich ständig Edukte in Produkte um und umgekehrt.", "dynamisch")
mc1("Welche Aussage über Gleichgewichtsreaktionen stimmt?", "Man kann das Gleichgewicht von beiden Seiten aus erreichen.", ["Der Stoffumsatz ist stets vollständig.", "Es läuft nur die Hinreaktion ab.", "Die Konzentrationen aller Stoffe sind gleich."],
    "Startet man mit reinen Edukten oder mit reinen Produkten, stellt sich dasselbe Gleichgewicht ein (bei gleicher Temperatur und Gesamtmenge).")
mc1("Welches Diagramm gehört zu einem Gleichgewicht, wenn man mit reinen Edukten startet?", "Die Geschwindigkeit der Hinreaktion sinkt, die der Rückreaktion steigt, bis beide gleich sind.",
    ["Beide Geschwindigkeiten steigen dauerhaft.", "Die Hinreaktion wird null.", "Die Rückreaktion ist von Anfang an am schnellsten."],
    "Am Anfang ist die Rückreaktion noch null. Mit steigender Produktkonzentration wird sie schneller, bis v(hin) = v(rück) gilt.")
mc1("Wie lautet das Massenwirkungsgesetz für N₂ + 3 H₂ ⇌ 2 NH₃?", "Kc = c²(NH₃) / (c(N₂) · c³(H₂))", ["Kc = c(NH₃) / (c(N₂) · c(H₂))", "Kc = c(N₂) · c³(H₂) / c²(NH₃)", "Kc = 2 · c(NH₃) / (c(N₂) + 3 · c(H₂))"],
    "Produkte im Zähler, Edukte im Nenner, jede Konzentration mit dem Koeffizienten als Exponent.", "Koeffizienten werden Exponenten")
mc1("Wie lautet Kc für H₂ + I₂ ⇌ 2 HI?", "Kc = c²(HI) / (c(H₂) · c(I₂))", ["Kc = c(HI) / (c(H₂) · c(I₂))", "Kc = c(H₂) · c(I₂) / c²(HI)", "Kc = c²(HI) · c(H₂) · c(I₂)"],
    "Hier gilt Δν = 0, die Einheit von Kc fällt weg.")
mc1("Wie lautet Kc für CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O?", "Kc = c(Ester) · c(Wasser) / (c(Säure) · c(Alkohol))", ["Kc = c(Säure) · c(Alkohol) / (c(Ester) · c(Wasser))", "Kc = c(Ester) / c(Säure)", "Kc = c(Wasser) / c(Alkohol)"],
    "Kc der Veresterung beträgt bei Raumtemperatur etwa 4.")
num("Im Gleichgewicht H₂ + I₂ ⇌ 2 HI gilt: c(H₂) = 0,20 mol/L, c(I₂) = 0,20 mol/L, c(HI) = 0,80 mol/L. Berechne Kc.", ["16"],
    "Kc = 0,80² : (0,20 · 0,20) = 0,64 : 0,04 = 16. Kc hat hier keine Einheit.", "Zähler: c(HI) zum Quadrat")
num("Im Gleichgewicht N₂ + 3 H₂ ⇌ 2 NH₃ gilt: c(N₂) = 0,10 mol/L, c(H₂) = 0,20 mol/L, c(NH₃) = 0,40 mol/L. Berechne Kc (in L²/mol²).",
    ["200 L²/mol²", "200", "200 l²/mol²"], "Kc = 0,40² : (0,10 · 0,20³) = 0,16 : 0,0008 = 200 L²/mol².", "c(H₂) wird mit 3 potenziert")
mc1("Was sagt ein sehr großer Wert von Kc (z. B. 10¹⁰) aus?", "Das Gleichgewicht liegt weit auf der Seite der Produkte.", ["Das Gleichgewicht liegt weit auf der Seite der Edukte.", "Die Reaktion läuft sehr langsam.", "Die Reaktion ist endotherm."],
    "Kc ist ein Maß für die Lage des Gleichgewichts, sagt aber nichts über die Geschwindigkeit.", "Produkte im Zähler")
mc1("Was gilt, wenn Kc deutlich kleiner als 1 ist (z. B. 10⁻⁵)?", "Im Gleichgewicht überwiegen die Edukte.", ["Im Gleichgewicht überwiegen die Produkte.", "Es gibt keine Hinreaktion.", "Die Reaktion ist exotherm."],
    "Kleine Kc-Werte bedeuten einen kleinen Zähler, also wenig Produkt.")
mc1("Warum hängt Kc von der Temperatur ab?", "Die Temperatur beschleunigt Hin- und Rückreaktion unterschiedlich stark, die endotherme Richtung profitiert mehr.", ["Kc hängt nur vom Druck ab.", "Kc hängt vom Katalysator ab.", "Kc ändert sich nicht, wenn man erwärmt."],
    "Bei exothermen Reaktionen sinkt Kc mit steigender Temperatur, bei endothermen steigt es.")
num("Je 1,0 mol Ethansäure und Ethanol werden gemischt. Im Gleichgewicht gilt Kc = 4 (Veresterung). Wie viel mol Ester sind im Gleichgewicht entstanden?",
    ["0,67 mol", "0,67", "2/3", "0,666", "0,667", "0,667 mol"],
    "Sei x die Stoffmenge des Esters. Kc = x² / (1 − x)² = 4, also x / (1 − x) = 2 und x = 2/3 ≈ 0,67 mol. Das Volumen kürzt sich, weil Δν = 0 ist.", "x / (1 − x) = 2")
mc1("Wie wirkt sich eine Druckerhöhung auf N₂ + 3 H₂ ⇌ 2 NH₃ aus?", "Das Gleichgewicht verschiebt sich zur Seite mit weniger Gasteilchen (zum Ammoniak).", ["Es verschiebt sich zu den Edukten.", "Es verschiebt sich nicht.", "Es verschiebt sich nach dem Katalysator."],
    "Nach Le Chatelier weicht das System dem Zwang aus. Links stehen 4 mol Gas, rechts 2 mol.", "Gasmol links und rechts zählen")
mc1("Wie wirkt sich eine Temperaturerhöhung auf die exotherme Ammoniaksynthese aus?", "Das Gleichgewicht verschiebt sich zu den Edukten.", ["Das Gleichgewicht verschiebt sich zum Ammoniak.", "Es ändert sich nichts.", "Der Druck sinkt auf null."],
    "Das System weicht der Erwärmung aus, indem es die endotherme Rückreaktion begünstigt.", "Endotherme Richtung")
mc1("Was geschieht, wenn man bei der Ammoniaksynthese laufend Ammoniak entfernt?", "Das Gleichgewicht verschiebt sich zum Ammoniak.", ["Das Gleichgewicht verschiebt sich zu N₂ und H₂.", "Kc sinkt.", "Der Katalysator wird zerstört."],
    "Weil c(NH₃) im Zähler sinkt, wird Ammoniak nachgebildet. Technisch wird NH₃ auskondensiert.", "Zähler wird kleiner")
mc1("Wie verändert ein Katalysator die Lage des Gleichgewichts?", "gar nicht", ["Er verschiebt es zu den Produkten.", "Er verschiebt es zu den Edukten.", "Er verdoppelt Kc."],
    "Er verkürzt nur die Zeit bis zur Gleichgewichtseinstellung.")
match("Wohin verschiebt sich das Gleichgewicht der Reaktion 2 NO₂ (braun) ⇌ N₂O₄ (farblos), ΔH < 0?",
      [["Gemisch wird stark erwärmt", "zum braunen NO₂"], ["Gemisch wird gekühlt", "zum farblosen N₂O₄"], ["Druck wird erhöht", "zum farblosen N₂O₄ (weniger Gasteilchen)"]],
      "Erwärmen begünstigt die endotherme Rückreaktion, Kühlen und Druck begünstigen die Dimerisierung (weniger Teilchen).", "Prinzip von Le Chatelier")
mc1("Wie lässt sich die Ausbeute der Veresterung erhöhen?", "Das entstehende Wasser fortlaufend entfernen.", ["Einen Katalysator zusetzen.", "Den Druck erhöhen.", "Kc vergrößern, indem man abkühlt."],
    "Wasser steht im Zähler. Wenn man es entfernt, wird mehr Ester nachgebildet. Der Katalysator beschleunigt nur.")
mc1("Warum arbeitet man bei der technischen Ammoniaksynthese bei etwa 450 °C, obwohl die Reaktion exotherm ist?", "Bei niedrigeren Temperaturen wäre die Reaktion trotz Katalysator viel zu langsam. 450 °C ist ein Kompromiss.", ["Weil die Ausbeute dann am höchsten ist.", "Weil Ammoniak erst bei 450 °C stabil ist.", "Weil der Katalysator bei Kälte explodiert."],
    "Hohe Temperaturen beschleunigen die Einstellung, vermindern aber die Ausbeute im Gleichgewicht.")
cloze("Bei der Haber-Bosch-Synthese verwendet man einen ___-Katalysator und einen Druck von etwa 200 bar. Das gebildete Ammoniak wird durch ___ aus dem Gemisch entfernt.", [["Eisen", "Fe"], ["Kondensation", "Abkühlen", "Kühlen", "Verflüssigen", "Auskondensieren"]],
      "Nicht umgesetztes Gas wird im Kreislauf zurückgeführt. So erreicht man insgesamt einen fast vollständigen Umsatz.")
mc1("Wie lässt sich die Löslichkeit von CO₂ in einer Sprudelflasche mit Le Chatelier erklären?", "Beim Öffnen sinkt der Druck, das Gleichgewicht verschiebt sich zu gasförmigem CO₂, die Flüssigkeit sprudelt.",
    ["Beim Öffnen steigt der CO₂-Druck.", "Beim Öffnen reagiert CO₂ mit Sauerstoff.", "Die Kohlensäure wird zu Wasserstoff."],
    "Das System weicht dem Druckabfall aus, indem es mehr Gas bildet.")
mc1("Was beschreibt das Löslichkeitsprodukt KL?", "das Produkt der Ionenkonzentrationen in einer gesättigten Lösung eines schwer löslichen Salzes",
    ["die Masse des Salzes in 100 g Wasser", "die Löslichkeit in g/L bei 20 °C", "die Summe der Ionenkonzentrationen in einer ungesättigten Lösung"],
    "Für AgCl gilt KL = c(Ag⁺) · c(Cl⁻). Es gilt nur für gesättigte Lösungen mit Bodensatz.")
mc1("Wie lautet der Ausdruck für KL von Calciumfluorid CaF₂?", "KL = c(Ca²⁺) · c²(F⁻)", ["KL = c(Ca²⁺) · c(F⁻)", "KL = c(Ca²⁺) / c²(F⁻)", "KL = 2 · c(Ca²⁺) · c(F⁻)"],
    "Die Koeffizienten im Lösungsgleichgewicht CaF₂ ⇌ Ca²⁺ + 2 F⁻ erscheinen als Exponenten.")
mc1("Für Bariumsulfat gilt KL ≈ 1 · 10⁻¹⁰ mol²/L². Wie groß ist die Löslichkeit (Sättigungskonzentration)?", "1 · 10⁻⁵ mol/L", ["1 · 10⁻¹⁰ mol/L", "5 · 10⁻¹¹ mol/L", "1 · 10⁻²⁰ mol/L"],
    "BaSO₄ ⇌ Ba²⁺ + SO₄²⁻, daher c(Ba²⁺) = c(SO₄²⁻) = l. KL = l², also l = √(1 · 10⁻¹⁰) = 1 · 10⁻⁵ mol/L.", "Wurzel ziehen")
mc1("Warum nimmt die Löslichkeit von AgCl ab, wenn man Natriumchlorid-Lösung zugibt?", "Zusätzliche Cl⁻-Ionen verschieben das Gleichgewicht zum festen AgCl (gleichioniger Zusatz).", ["Natrium-Ionen reagieren mit Silber.", "Die Temperatur steigt.", "Chlorid ist ein Katalysator."],
    "Da c(Ag⁺) · c(Cl⁻) = KL konstant bleibt, muss c(Ag⁺) sinken, wenn c(Cl⁻) steigt.")
match("Ordne dem Silberhalogenid die Farbe des Niederschlags zu.", [["AgCl", "weiß"], ["AgBr", "cremefarben"], ["AgI", "gelb"]],
      "Mit Silbernitrat-Lösung lassen sich Chlorid, Bromid und Iodid nachweisen. Die Löslichkeit sinkt von AgCl zu AgI.", "Je größer das Halogenid, desto dunkler")
formel("Welche Formel hat der weiße Niederschlag beim Nachweis von Chlorid mit Silbernitrat-Lösung?", "AgCl", "Ag⁺ + Cl⁻ → AgCl↓. Der Niederschlag löst sich in verdünnter Ammoniak-Lösung wieder auf.", "Silberchlorid")
tf("Ein Niederschlag fällt aus, wenn das Ionenprodukt größer als KL ist.", True,
   "Richtig. Ist c(Ag⁺) · c(Cl⁻) > KL, ist die Lösung übersättigt und der Überschuss fällt als Feststoff aus.")
tf("Bei Salzen desselben Formeltyps ist die Löslichkeit umso größer, je kleiner KL ist.", False,
   "Falsch. Ein kleiner KL-Wert bedeutet geringe Löslichkeit. Salze mit gleichem Formeltyp (z. B. AgCl, AgBr, AgI) lassen sich direkt nach KL vergleichen.")
mc1("Warum löst sich Silberchlorid in verdünnter Ammoniak-Lösung?", "Ag⁺ bildet mit NH₃ den Komplex [Ag(NH₃)₂]⁺ und c(Ag⁺) wird so klein, dass KL unterschritten wird.", ["NH₃ ist ein starkes Oxidationsmittel.", "NH₃ fällt Chlorid als NH₄Cl aus.", "Silber reagiert mit Wasser."],
    "Komplexbildung entzieht Ag⁺-Ionen aus dem Gleichgewicht, das Salz löst sich weiter.", "Ligandenaustausch")
order("Ordne die Abläufe bei der Einstellung eines Gleichgewichts (Start mit reinen Edukten).", ["Hinreaktion läuft schnell, Produkte entstehen", "Rückreaktion beginnt langsam", "Die Geschwindigkeit der Hinreaktion nimmt ab, die der Rückreaktion zu",
                                                                                           "v(hin) = v(rück), die Konzentrationen bleiben konstant"],
      "Im Gleichgewicht laufen beide Reaktionen weiter. Die Netto-Konzentrationen ändern sich nicht mehr.")
free("Begründe, welche Bedingungen für Temperatur und Druck die Ausbeute der Reaktion 2 SO₂ + O₂ ⇌ 2 SO₃ (ΔH < 0) verbessern, und warum man trotzdem einen Kompromiss wählt.",
     "Weil die Reaktion exotherm ist, begünstigt eine niedrige Temperatur die Produktseite. Wegen der Verringerung der Gasteilchenzahl (3 mol auf 2 mol) begünstigt hoher Druck SO₃. "
     "Bei zu niedriger Temperatur ist die Reaktion zu langsam, deshalb wählt man zusätzlich einen Katalysator (V₂O₅) und eine mittlere Temperatur (ca. 400 bis 450 °C). "
     "Der Druck wird meist nur gering erhöht, da die Ausbeute schon hoch ist und hoher Druck teuer ist.",
     ["Temperatur: exotherm, niedrig günstig", "Druck: weniger Gasteilchen rechts", "Kompromiss wegen Geschwindigkeit/Katalysator"])


# ------------------------------------------------------------------ Säure-Base-Gleichgewichte, pH-Wert und Puffer (Kl. 11/12)
new_topic("saeure_base_gg", "Säure-Base-Gleichgewichte, pH-Wert und Puffer", "11/12")
mc1("Was ist nach Brønsted eine Säure?", "ein Teilchen, das Protonen abgeben kann (Protonendonator)", ["ein Teilchen, das Protonen aufnimmt", "ein Teilchen, das Elektronen abgibt", "ein Teilchen, das OH⁻-Ionen abgibt"],
    "Eine Base ist der Protonenakzeptor. Die Protonenübertragung (Protolyse) ist eine Donator-Akzeptor-Reaktion.", "Donator")
formel("Wie lautet die korrespondierende Base zur Säure NH₄⁺?", "NH₃", "NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺. Die Base ist die Säure ohne Proton.", "Ein Proton weniger")
formel("Wie lautet die korrespondierende Säure zur Base HCO₃⁻ (nimmt ein Proton auf)?", "H₂CO₃", "HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O. Die Säure ist die Base plus ein Proton.", "Ein Proton mehr")
formel("Wie lautet die korrespondierende Base zur Säure H₂SO₄ (erste Stufe)?", "HSO₄⁻", "Schwefelsäure gibt zuerst ein Proton ab. Es entsteht das Hydrogensulfat-Ion.", "Ein H⁺ weniger, Ladung −1")
match("Ordne dem Teilchen sein korrespondierendes Paar zu.", [["H₂O (als Base)", "H₃O⁺"], ["CH₃COOH", "CH₃COO⁻"], ["NH₃", "NH₄⁺"], ["H₂CO₃", "HCO₃⁻"]],
      "Korrespondierende Paare unterscheiden sich um ein Proton. Wasser kann als Base (zu H₃O⁺) oder als Säure (zu OH⁻) reagieren.", "Ein Proton Unterschied")
mc1("Was ist ein Ampholyt?", "ein Teilchen, das sowohl als Säure als auch als Base reagieren kann", ["ein Teilchen, das nur Protonen abgibt", "ein Stoff, der Elektronen aufnimmt", "eine Lösung mit pH 7"],
    "Beispiele: H₂O, HCO₃⁻, H₂PO₄⁻. Sie besitzen sowohl ein abgebbares H als auch ein freies Elektronenpaar.")
multi("Welche Teilchen sind Ampholyte?", ["H₂O", "HCO₃⁻", "H₂PO₄⁻", "Cl⁻"], [0, 1, 2],
      "Cl⁻ kann ein Proton aufnehmen, aber praktisch nie als Säure reagieren (HCl ist eine sehr starke Säure). Es ist daher eine sehr schwache Base und kein Ampholyt.", "Gibt es abspaltbares H und freies Paar?")
mc1("Was beschreibt die Autoprotolyse des Wassers?", "2 H₂O ⇌ H₃O⁺ + OH⁻", ["H₂O → H₂ + O₂", "H₂O + H⁺ → H₃O", "2 H₂O → 2 H₂ + O₂"],
    "Ein Wassermolekül gibt ein Proton an ein anderes ab. Reines Wasser enthält daher geringe Mengen H₃O⁺ und OH⁻.")
mc1("Wie groß ist das Ionenprodukt des Wassers bei 25 °C?", "Kw = c(H₃O⁺) · c(OH⁻) = 10⁻¹⁴ mol²/L²", ["Kw = 10⁻⁷ mol²/L²", "Kw = 14", "Kw = 10⁷ mol²/L²"],
    "In reinem Wasser ist c(H₃O⁺) = c(OH⁻) = 10⁻⁷ mol/L. Daher gilt pKw = 14 und pH = 7.")
mc1("Wie hängen pH und pOH bei 25 °C zusammen?", "pH + pOH = 14", ["pH − pOH = 14", "pH · pOH = 14", "pH + pOH = 7"], "Aus Kw = 10⁻¹⁴ folgt durch Logarithmieren pKw = pH + pOH = 14.", "pKw")
cloze("pH = −lg c(___) und pOH = −lg c(___).", [["H₃O⁺", "H3O+", "H₃O"], ["OH⁻", "OH-", "OH"]], "Beide sind dekadische Logarithmen. Ein pH-Sprung um 1 bedeutet das Zehnfache der Konzentration.", "Die Konzentrationen in mol/L")
calc("Wie groß ist der pH-Wert einer Salzsäure mit c(HCl) = 0,01 mol/L?", "2", "HCl ist eine starke Säure und dissoziiert vollständig: c(H₃O⁺) = 0,01 = 10⁻² mol/L. pH = −lg 10⁻² = 2.", "vollständige Protolyse")
calc("Wie groß ist der pH-Wert einer Salzsäure mit c(HCl) = 0,001 mol/L?", "3", "c(H₃O⁺) = 10⁻³ mol/L, also pH = 3.")
num("Wie groß ist der pH-Wert von Salzsäure mit c(HCl) = 0,05 mol/L? (Auf zwei Stellen runden.)", ["1,3", "1,30"], "pH = −lg 0,05 = 1,30.", "lg 5 ≈ 0,70")
num("Wie groß ist der pH-Wert von Natronlauge mit c(NaOH) = 0,01 mol/L?", ["12"], "Starke Base: c(OH⁻) = 10⁻² mol/L, pOH = 2, pH = 14 − 2 = 12.", "Erst pOH")
num("Wie groß ist der pH-Wert von Natronlauge mit c(NaOH) = 0,02 mol/L? (Auf zwei Stellen runden.)", ["12,3", "12,30"], "pOH = −lg 0,02 = 1,70, pH = 14 − 1,70 = 12,30.", "pOH berechnen")
num("Wie groß ist der pH-Wert von Calciumhydroxid-Lösung mit c(Ca(OH)₂) = 0,005 mol/L (vollständig dissoziiert)?", ["12"],
    "Je Formeleinheit entstehen 2 OH⁻. c(OH⁻) = 0,010 mol/L, pOH = 2, pH = 12.", "2 OH⁻ pro Formeleinheit")
num("Eine Lösung hat pH = 4. Wie groß ist c(H₃O⁺) in mol/L?", ["0,0001 mol/L", "0,0001", "1e-4", "10^-4", "10⁻⁴ mol/L", "1 · 10⁻⁴ mol/L", "1*10^-4 mol/L", "1·10⁻⁴ mol/L"], "c(H₃O⁺) = 10^(−pH) = 10⁻⁴ mol/L.", "c = 10^(−pH)")
num("Eine Lösung hat pH = 9. Wie groß ist pOH?", ["5"], "pOH = 14 − 9 = 5. Also ist c(OH⁻) = 10⁻⁵ mol/L.")
mc1("Um welchen Faktor unterscheidet sich c(H₃O⁺) bei pH 3 und pH 5?", "um den Faktor 100", ["um den Faktor 2", "um den Faktor 10", "um den Faktor 1000"], "Zwei pH-Einheiten bedeuten 10² = 100-fache Konzentration. Bei pH 3 ist sie höher.", "Logarithmische Skala")
mc1("Wie lautet das Massenwirkungsgesetz für die Reaktion einer Säure HA mit Wasser?", "KS = c(H₃O⁺) · c(A⁻) / c(HA)", ["KS = c(HA) / (c(H₃O⁺) · c(A⁻))", "KS = c(H₃O⁺) + c(A⁻)", "KS = c(HA) · c(H₂O)"],
    "Die konstante Wasserkonzentration ist in KS eingerechnet. Je größer KS, desto stärker die Säure.")
mc1("Wie lautet der Zusammenhang für pKS?", "pKS = −lg KS", ["pKS = lg(1/pH)", "pKS = KS − 14", "pKS = 14 · KS"], "Je kleiner pKS, desto stärker die Säure. Ethansäure hat pKS = 4,76.")
order("Ordne die Säuren nach zunehmender Säurestärke (pKS-Werte: HF 3,14; CH₃COOH 4,76; HCN 9,21; HCl −6).", ["HCN", "CH₃COOH", "HF", "HCl"],
      "Kleiner pKS-Wert bedeutet stärkere Säure.", "Der kleinste pKS ist am stärksten.")
num("Für Ethansäure gilt KS = 1,74 · 10⁻⁵ mol/L. Berechne pKS (auf zwei Stellen runden).", ["4,76", "4,8"], "pKS = −lg(1,74 · 10⁻⁵) ≈ 4,76.", "lg 1,74 ≈ 0,24")
num("Ammoniak hat pKB = 4,75. Wie groß ist pKS des Ammonium-Ions NH₄⁺?", ["9,25"], "Für ein korrespondierendes Paar gilt pKS + pKB = 14, also pKS = 14 − 4,75 = 9,25.", "pKS + pKB = 14")
mc1("Was folgt aus pKS(CH₃COOH) = 4,76 für die korrespondierende Base CH₃COO⁻?", "pKB = 9,24", ["pKB = 4,76", "pKB = 18,76", "pKB = −4,76"], "pKB = 14 − 4,76 = 9,24. Die Base ist schwach, weil die Säure nur mittelstark ist.")
mc1("Warum reagiert eine Lösung von Natriumethanoat (Natriumacetat) basisch?", "Ethanoat-Ionen sind Basen: CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻", ["Natrium-Ionen sind Basen.", "Ethanoat-Ionen sind Säuren.", "Das Salz reagiert mit Luft."],
    "Na⁺ ist neutral. Das Anion der schwachen Säure Ethansäure nimmt ein Proton vom Wasser auf, dabei entstehen OH⁻-Ionen.")
mc1("Warum reagiert eine Ammoniumchlorid-Lösung sauer?", "NH₄⁺ gibt Protonen an Wasser ab: NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺", ["Chlorid-Ionen sind Säuren.", "Ammonium-Ionen sind Basen.", "Das Salz zerfällt zu Salzsäure und Wasserstoff."],
    "Das Kation einer schwachen Base ist eine Säure. Cl⁻ ist eine sehr schwache Base und reagiert nicht mit Wasser.")
match("Wie reagiert die wässrige Lösung des Salzes?", [["Natriumchlorid NaCl", "neutral"], ["Ammoniumchlorid NH₄Cl", "sauer"], ["Natriumcarbonat Na₂CO₃", "basisch"], ["Natriumethanoat CH₃COONa", "basisch (schwächer als Carbonat)"]],
      "Entscheidend ist, ob das Kation oder das Anion eines Salzes Protonen abgeben bzw. aufnehmen kann.", "Starke oder schwache Säure/Base?")
mc1("Warum reagiert eine Lösung von Aluminiumchlorid AlCl₃ sauer?", "Hydratisierte Al³⁺-Ionen [Al(H₂O)₆]³⁺ geben Protonen von den Wasserliganden ab.", ["Chlorid-Ionen sind starke Basen.", "Al³⁺ nimmt Protonen auf.", "AlCl₃ ist eine Base."],
    "Das hochgeladene Kation polarisiert die O–H-Bindungen der Liganden. Dadurch geben diese leicht H⁺ ab (eA).")
num("Berechne den pH-Wert einer Ethansäure-Lösung mit c = 0,10 mol/L (pKS = 4,76) mit der Näherung pH = ½ · (pKS − lg c).", ["2,88", "2,9"], "pH = ½ · (4,76 − lg 0,10) = ½ · (4,76 + 1) = 2,88. Ethansäure ist nur zu etwa 1 % protolysiert (eA).", "lg 0,1 = −1")
num("Berechne den pH-Wert einer Ammoniak-Lösung mit c = 0,10 mol/L (pKB = 4,76) mit pOH = ½ · (pKB − lg c).", ["11,12", "11,1", "11,12"], "pOH = ½ · (4,76 + 1) = 2,88. pH = 14 − 2,88 = 11,12 (eA).", "Zuerst pOH")
mc1("Zwei Säuren haben gleiche Konzentration 0,1 mol/L, HA hat pKS = 2, HB hat pKS = 5. Welche Lösung hat den kleineren pH-Wert?", "HA", ["HB", "beide gleich", "Das lässt sich nicht sagen."], "Je kleiner pKS, desto weiter ist die Protolyse fortgeschritten und desto mehr H₃O⁺ liegt vor.")
tf("Salzsäure und Ethansäure mit gleicher Konzentration haben denselben pH-Wert.", False, "Falsch. HCl protolysiert vollständig, Ethansäure nur zu wenigen Prozent. Daher ist der pH der Ethansäure höher.")
tf("Ein pH-Wert kann auch negativ oder größer als 14 sein.", True, "Richtig. Bei sehr konzentrierten starken Säuren (z. B. 10 mol/L HCl) ist der pH negativ. Üblich ist der Bereich 0 bis 14 aber nicht zwingend.")
mc1("Was ist ein Puffer?", "eine Lösung aus einer schwachen Säure und ihrer korrespondierenden Base, die den pH-Wert weitgehend konstant hält", ["eine Lösung aus einer starken Säure und einer starken Base", "reines Wasser", "eine Lösung ohne Ionen"],
    "Zugesetzte Säure wird von der Pufferbase, zugesetzte Base von der Puffersäure abgefangen.")
multi("Welche Stoffpaare bilden ein Puffersystem?", ["CH₃COOH und CH₃COONa", "NH₃ und NH₄Cl", "H₂CO₃ und HCO₃⁻", "HCl und NaCl"], [0, 1, 2],
      "HCl ist eine starke Säure, Cl⁻ ist eine zu schwache Base. Es entsteht kein Puffer.", "Schwache Säure und ihre Base")
mc1("Wie lautet die Henderson-Hasselbalch-Gleichung?", "pH = pKS + lg( c(A⁻) / c(HA) )", ["pH = pKS − lg(c(A⁻) · c(HA))", "pH = 14 − pKS", "pH = pKS + c(A⁻) / c(HA)"], "Sie gilt für Puffer. Sind Säure und Base gleich konzentriert, ist pH = pKS.")
num("Ein Ethansäure-Ethanoat-Puffer enthält beide Komponenten mit je 0,10 mol/L (pKS = 4,76). Wie groß ist der pH-Wert?", ["4,76"], "lg(1) = 0, also pH = pKS = 4,76.", "Verhältnis 1:1")
num("Ein Puffer enthält 0,20 mol/L Ethanoat und 0,10 mol/L Ethansäure (pKS = 4,76). Berechne den pH-Wert (auf zwei Stellen).", ["5,06", "5,1"], "pH = 4,76 + lg 2 = 4,76 + 0,30 = 5,06.", "lg 2 ≈ 0,30")
num("Ein Puffer enthält 0,10 mol/L Ethanoat und 0,20 mol/L Ethansäure (pKS = 4,76). Berechne den pH-Wert (auf zwei Stellen).", ["4,46", "4,5"], "pH = 4,76 + lg 0,5 = 4,76 − 0,30 = 4,46.", "Verhältnis kleiner 1")
num("Ein Puffer hat pKS = 4,76 und das Verhältnis c(Base) : c(Säure) = 10 : 1. Wie groß ist der pH-Wert?", ["5,76"], "pH = 4,76 + lg 10 = 5,76. Ein Puffer wirkt etwa im Bereich pKS ± 1.", "lg 10 = 1")
num("Ein Puffer enthält je 0,010 mol Ethansäure und Ethanoat. Es werden 0,002 mol HCl zugesetzt. Wie groß ist danach der pH-Wert (pKS = 4,76; auf zwei Stellen)?", ["4,58"],
    "Die Base wird verbraucht: Ethanoat 0,008 mol, Ethansäure 0,012 mol. pH = 4,76 + lg(0,008 : 0,012) = 4,76 − 0,18 = 4,58. Der pH sinkt nur gering.", "n(Base) sinkt, n(Säure) steigt")
mc1("Wovon hängt die Pufferkapazität ab?", "von den Stoffmengen der Puffersäure und der Pufferbase", ["nur vom pH-Wert", "nur von der Temperatur", "nur vom Volumen des Wassers"], "Je mehr Puffersäure und -base vorhanden sind, desto mehr H₃O⁺ oder OH⁻ kann abgefangen werden. Am größten ist sie bei gleichen Anteilen.")
mc1("Welches Puffersystem hält den pH-Wert im menschlichen Blut bei etwa 7,4?", "Kohlensäure-Hydrogencarbonat-System", ["Salzsäure-Chlorid-System", "Ethanol-Wasser-System", "Schwefelsäure-Sulfat-System"], "H₂CO₃/HCO₃⁻ hält mit weiteren Puffern den Blut-pH sehr eng zwischen 7,35 und 7,45.")
mc1("Wie erklärt man die Pufferwirkung bei Zugabe von Säure mit Le Chatelier?", "H₃O⁺ verschiebt CH₃COO⁻ + H₃O⁺ ⇌ CH₃COOH + H₂O nach rechts und wird so abgefangen.", ["H₃O⁺ verändert Kw.", "H₃O⁺ zerstört den Puffer sofort.", "H₃O⁺ wird zu Sauerstoff."], "Die zugesetzten Protonen werden von der Base gebunden, der pH ändert sich nur wenig.")
free("Mia möchte einen Ethansäure-Ethanoat-Puffer mit pH 4,76 herstellen. Beschreibe, wie sie vorgehen kann, und erkläre, was bei Zugabe von etwas Natronlauge im Puffer geschieht.",
     "Mia mischt gleiche Stoffmengen Ethansäure und Natriumethanoat (gleiche Konzentration, gleiches Volumen), denn für c(Säure) = c(Base) gilt pH = pKS = 4,76. Alternativ kann sie "
     "Ethansäure vorlegen und halb mit Natronlauge neutralisieren. Gibt man etwas Natronlauge zu, reagieren die OH⁻-Ionen mit der Puffersäure: CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O. Die Stoffmenge der Säure sinkt, "
     "die der Base steigt etwas, das Verhältnis ändert sich nur wenig, und der pH-Wert bleibt fast konstant.",
     ["gleiche Stoffmengen Säure und Base", "pH = pKS begründet", "Reaktion der Puffersäure mit OH⁻", "pH ändert sich kaum"])


calc("Wie groß ist der pH-Wert einer Salpetersäure mit c(HNO₃) = 0,1 mol/L? (HNO₃ ist eine starke Säure.)", "1", "Vollständige Protolyse: c(H₃O⁺) = 0,1 mol/L = 10⁻¹ mol/L, also pH = 1.", "Starke Säure")
mc1("Welche der folgenden Säuren ist eine starke Säure (vollständige Protolyse in Wasser)?", "Salpetersäure HNO₃ (pKS ≈ −1,4)", ["Ethansäure CH₃COOH (pKS = 4,76)", "Kohlensäure H₂CO₃ (pKS = 6,35)", "Blausäure HCN (pKS = 9,21)"],
    "Starke Säuren haben pKS-Werte unter etwa 0. Alle anderen genannten Säuren protolysieren nur zu einem kleinen Teil.", "pKS < 0")
tf("Ein Puffer wirkt am besten, wenn sein pH-Wert nahe dem pKS-Wert der Puffersäure liegt.", True, "Richtig. Bei pH = pKS liegen Säure und Base in gleicher Menge vor. Dann kann der Puffer Säure und Base gleich gut abfangen.")
mc1("Wie verändert sich der pH-Wert, wenn man 1 mL Salzsäure (c = 0,1 mol/L) zu 1 L reinem Wasser gibt, im Vergleich zu 1 L Puffer pH 7,0?", "Im reinen Wasser sinkt der pH-Wert stark (auf etwa 4), im Puffer nur minimal.", ["In beiden Fällen sinkt er um denselben Betrag.", "Im Puffer sinkt er stärker.", "Im Wasser bleibt er konstant."],
    "In Wasser: c(H₃O⁺) ≈ 10⁻⁴ mol/L, also pH ≈ 4. Puffer fangen H₃O⁺ ab und halten den pH nahezu konstant.", "Das Wasser hat keine Pufferkapazität.")


# ------------------------------------------------------------------ Titration und Analytik (Kl. 11/12)
new_topic("titration", "Säure-Base-Titration und Konzentrationsbestimmung", "11/12")
mc1("Was versteht man unter einer Titration?", "Eine Maßlösung bekannter Konzentration wird zugetropft, bis die Probe vollständig umgesetzt ist (Äquivalenzpunkt).", ["Eine Probe wird über einem Brenner eingedampft.", "Eine Lösung wird mit Wasser verdünnt.", "Ein Gas wird in Kalkwasser eingeleitet."],
    "Aus dem Verbrauch der Maßlösung berechnet man die unbekannte Konzentration der Analysenlösung.")
match("Ordne das Gerät seiner Aufgabe bei der Titration zu.", [["Bürette", "gibt die Maßlösung genau dosiert ab"], ["Vollpipette", "misst ein genaues Volumen der Probe ab"],
                                                           ["Erlenmeyerkolben", "enthält die Probe mit Indikator"], ["Messkolben", "bereitet Lösungen mit genau bekanntem Volumen"]],
      "Die Genauigkeit der Titration hängt vor allem von Bürette und Pipette ab.", "Wer misst was?")
mc1("Was ist der Äquivalenzpunkt?", "der Zeitpunkt, an dem Stoffmenge von Säure und Base nach der Reaktionsgleichung genau übereinstimmen", ["der Moment, in dem die Farbe zuerst aufblitzt", "der Punkt, an dem die Maßlösung aufgebraucht ist", "der pH-Wert 7"],
    "Der Äquivalenzpunkt muss nicht pH 7 haben (z. B. bei schwachen Säuren). Der Farbumschlag des Indikators ist der Endpunkt.", "Stoffmengen")
mc1("Warum muss die Maßlösung genau bekannt sein?", "Nur mit bekannter Konzentration lässt sich aus dem Verbrauch die Stoffmenge berechnen.", ["Weil sie das Gleichgewicht verschiebt.", "Weil die Probe sonst gefriert.", "Damit die Bürette nicht tropft."], "n(Maßlösung) = c · V, daraus folgt n(Probe) über die Reaktionsgleichung.")
cloze("Bei der Titration von HCl mit NaOH gilt am Äquivalenzpunkt: n(H₃O⁺) = n(___).", [["OH⁻", "OH-", "OH"]], "Die Neutralisation H₃O⁺ + OH⁻ → 2 H₂O verläuft im Verhältnis 1 : 1.")
num("25,0 mL Salzsäure unbekannter Konzentration werden mit Natronlauge c = 0,100 mol/L titriert. Verbrauch: 20,0 mL. Berechne c(HCl) in mol/L.", ["0,08 mol/L", "0,08", "0,0800 mol/L", "0,0800", "0,080 mol/L", "0,080"],
    "n(NaOH) = 0,100 · 0,0200 = 2,00 mmol = n(HCl). c(HCl) = 2,00 mmol : 25,0 mL = 0,0800 mol/L.", "n(NaOH) = c · V")
num("20,0 mL Salzsäure verbrauchen bis zum Umschlag 15,0 mL Natronlauge (c = 0,100 mol/L). Wie groß ist c(HCl) in mol/L?", ["0,075 mol/L", "0,075", "0,0750"], "n = 0,100 · 0,0150 = 1,50 mmol. c(HCl) = 1,50 mmol : 20,0 mL = 0,0750 mol/L.", "1 : 1")
num("10,0 mL Natronlauge unbekannter Konzentration verbrauchen 12,5 mL Salzsäure (c = 0,100 mol/L). Berechne c(NaOH).", ["0,125 mol/L", "0,125", "0,1250"], "n(HCl) = 0,100 · 0,0125 = 1,25 mmol. c(NaOH) = 1,25 mmol : 10,0 mL = 0,125 mol/L.", "Maßlösung ist die Säure")
num("25,0 mL Schwefelsäure werden mit Natronlauge (c = 0,200 mol/L) titriert. Verbrauch 20,0 mL. Berechne c(H₂SO₄). Beide Protonen werden neutralisiert.", ["0,08 mol/L", "0,08", "0,0800 mol/L", "0,0800", "0,080 mol/L", "0,080"],
    "n(NaOH) = 0,200 · 0,0200 = 4,00 mmol. H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O, also n(H₂SO₄) = 2,00 mmol. c = 2,00 : 25,0 = 0,0800 mol/L.", "Verhältnis 1 : 2")
num("Bei der Titration von 20,0 mL Phosphorsäure bis zum Umschlag von Phenolphthalein werden (zwei Protonen erfasst) 20,0 mL Natronlauge (0,100 mol/L) verbraucht. Wie viel mmol H₃PO₄ waren in der Probe?",
    ["1 mmol", "1", "1,0 mmol", "1,00 mmol"], "n(NaOH) = 2,00 mmol, zwei OH⁻ je H₃PO₄ bis zum Umschlag bei pH ≈ 9,5. Also n(H₃PO₄) = 1,00 mmol.", "Stufen zählen")
num("Die Analysenlösung enthält c(HCl) = 0,080 mol/L (M = 36,5 g/mol). Berechne die Massenkonzentration β in g/L.", ["2,92 g/L", "2,92", "2,9 g/L"], "β = c · M = 0,080 mol/L · 36,5 g/mol = 2,92 g/L.", "β = c · M")
num("Eine Essigprobe (10,0 mL) verbraucht 16,7 mL Natronlauge (c = 0,500 mol/L). Wie groß ist c(CH₃COOH) in mol/L?", ["0,835 mol/L", "0,835", "0,84 mol/L", "0,84"], "n = 0,500 · 0,0167 = 8,35 mmol. c = 8,35 mmol : 10,0 mL = 0,835 mol/L.", "1 : 1")
num("Wie groß ist die Massenkonzentration der Ethansäure im Essig aus der vorigen Aufgabe (c = 0,835 mol/L, M = 60 g/mol) in g/L?", ["50,1 g/L", "50,1", "50 g/L", "50"], "β = 0,835 · 60 = 50,1 g/L. Bei einer Dichte von etwa 1,0 g/mL entspricht das einem Massenanteil von etwa 5 %.", "β = c · M")
num("Die Massenkonzentration von Ethansäure in einem Essig beträgt 50 g/L, die Dichte der Lösung 1,00 g/mL. Wie groß ist der Massenanteil in %?", ["5 %", "5", "5%", "5,0 %", "5,0"], "In 1 L (1000 g) Lösung sind 50 g Ethansäure: 50 : 1000 = 0,05 = 5 %.", "w = m(Stoff) / m(Lösung)")
num("Drei Titrationen ergaben Verbräuche von 19,8 mL, 20,0 mL und 20,2 mL. Welches Volumen setzt man für die Berechnung an (Mittelwert)?", ["20,0 mL", "20,0", "20 mL", "20"], "Mittelwert: (19,8 + 20,0 + 20,2) : 3 = 20,0 mL. Man wiederholt die Titration, bis die Werte nahe beieinanderliegen.", "Mittelwert")
mc1("Warum führt man eine Titration mehrfach durch?", "Um zufällige Fehler zu mindern und die Messwerte zu überprüfen.", ["Weil die Maßlösung beim ersten Mal verbraucht wird.", "Damit sich das Gleichgewicht einstellt.", "Weil der Indikator beim ersten Mal nicht wirkt."], "Meist beginnt man mit einer Vortitration und wiederholt dann genau bis zur Übereinstimmung der Werte (±0,1 mL).")
match("Ordne dem Indikator den Umschlagsbereich und die Farbänderung zu.",
      [["Methylorange", "pH 3,1 bis 4,4: rot nach gelb"], ["Bromthymolblau", "pH 6,0 bis 7,6: gelb nach blau"], ["Phenolphthalein", "pH 8,2 bis 10: farblos nach pink"]],
      "Indikatoren sind selbst schwache Säuren oder Basen, deren korrespondierende Formen unterschiedlich gefärbt sind.", "Methylorange ist sauer, Phenolphthalein basisch.")
mc1("Warum ändert ein Indikator seine Farbe mit dem pH-Wert?", "HInd und Ind⁻ besitzen unterschiedliche Farben, und das Gleichgewicht HInd + H₂O ⇌ Ind⁻ + H₃O⁺ verschiebt sich.", ["Der Indikator reagiert mit der Maßlösung zu einem Niederschlag.", "Der Indikator zerfällt in Atome.", "Der Indikator ändert seine Masse."], "Mit Le Chatelier: Viel H₃O⁺ begünstigt HInd, wenig H₃O⁺ begünstigt Ind⁻.", "Säure-Base-Paar")
mc1("Wann liegt ein Indikator-Umschlag etwa vor?", "bei pH ≈ pKS(HInd), wenn beide Formen gleich konzentriert sind", ["bei pH 7 immer", "bei pH 0", "bei pH 14"], "Umschlagsbereich ist ungefähr pKS(HInd) ± 1.")
mc1("Welcher Indikator eignet sich für die Titration einer starken Säure mit einer starken Base?", "praktisch jeder, weil der pH-Sprung groß ist (z. B. Bromthymolblau)", ["nur Methylorange", "nur Phenolphthalein", "keiner"], "Der Sprung reicht von etwa pH 3 bis pH 11, alle gängigen Indikatoren (Methylorange, BTB, Phenolphthalein) schlagen innerhalb des Sprungs um.")
mc1("Welcher Indikator ist bei der Titration von Ethansäure mit Natronlauge geeignet?", "Phenolphthalein", ["Methylorange", "Kongorot", "Universalindikatorpapier"], "Am Äquivalenzpunkt liegt eine Natriumethanoat-Lösung mit pH ≈ 8,7 vor. Phenolphthalein (pH 8,2–10) schlägt dort um.", "Äquivalenzpunkt basisch")
mc1("Welcher Indikator ist bei der Titration von Ammoniak mit Salzsäure geeignet?", "Methylorange", ["Phenolphthalein", "Thymolphthalein", "kein Indikator"], "Am Äquivalenzpunkt liegt eine NH₄Cl-Lösung mit pH ≈ 5 vor. Methylorange (3,1–4,4) liegt am nächsten.", "Äquivalenzpunkt sauer")
num("Welchen pH-Wert hat eine Salzsäure mit 0,100 mol/L zu Beginn der Titration?", ["1"], "c(H₃O⁺) = 0,100 mol/L, pH = 1.", "Starke Säure")
num("20,0 mL Salzsäure (0,100 mol/L) werden mit 10,0 mL Natronlauge (0,100 mol/L) versetzt. Wie groß ist der pH-Wert (auf zwei Stellen)?", ["1,48", "1,5"], "Rest-n(H₃O⁺) = 2,00 − 1,00 = 1,00 mmol in 30,0 mL: c = 0,0333 mol/L, pH = 1,48.", "Rest-Stoffmenge")
num("20,0 mL Salzsäure (0,100 mol/L) werden mit 30,0 mL Natronlauge (0,100 mol/L) versetzt. Wie groß ist der pH-Wert (auf zwei Stellen)?", ["12,3", "12,30"], "Überschuss an OH⁻: 3,00 − 2,00 = 1,00 mmol in 50,0 mL: c = 0,0200 mol/L. pOH = 1,70, pH = 12,30.", "NaOH im Überschuss")
mc1("Welchen pH-Wert hat die Lösung am Äquivalenzpunkt der Titration einer starken Säure mit einer starken Base (25 °C)?", "7", ["1", "10", "14"], "Es liegt nur das neutrale Salz (z. B. NaCl) vor.")
mc1("Welchen pH-Wert hat die Lösung am Äquivalenzpunkt der Titration von Ethansäure mit Natronlauge?", "größer als 7", ["genau 7", "kleiner als 7", "genau 14"], "Es liegt Natriumethanoat vor. Das Anion der schwachen Säure ist eine Base und erzeugt eine alkalische Lösung.")
num("Berechne den pH-Wert einer Natriumethanoat-Lösung mit c = 0,050 mol/L (pKS(CH₃COOH) = 4,76) mit pH = 7 + ½ · (pKS + lg c).", ["8,73", "8,7"], "pH = 7 + ½ · (4,76 + lg 0,050) = 7 + ½ · (4,76 − 1,30) = 7 + 1,73 = 8,73 (eA).", "lg 0,05 = −1,30")
mc1("Was gilt am Halbäquivalenzpunkt der Titration einer schwachen Säure HA mit starker Base?", "c(HA) = c(A⁻), daher pH = pKS", ["pH = 7", "pH = 14 − pKS", "c(HA) = 0"], "Nach der Hälfte des Verbrauchs ist die Hälfte der Säure in Base umgewandelt. Nach Henderson-Hasselbalch ist lg 1 = 0 und pH = pKS.", "Henderson-Hasselbalch")
num("Bei der Titration einer schwachen Säure liest man am Halbäquivalenzpunkt pH = 4,76 ab. Wie groß ist pKS?", ["4,76"], "Am Halbäquivalenzpunkt gilt pH = pKS.")
mc1("Wie sieht die Titrationskurve einer starken Säure mit einer starken Base aus?", "Der pH-Wert steigt zunächst langsam, springt am Äquivalenzpunkt von etwa 3 auf 11 und steigt dann wieder langsam.", ["Der pH-Wert sinkt gleichmäßig.", "Der pH-Wert bleibt konstant.", "Der pH-Wert springt bei 14."], "Wegen der logarithmischen Skala ändert sich der pH-Wert nahe dem Äquivalenzpunkt sprunghaft.")
mc1("Wodurch unterscheidet sich die Titrationskurve einer schwachen Säure von der einer starken Säure?", "Es gibt einen flachen Pufferbereich um den Halbäquivalenzpunkt, der Äquivalenzpunkt liegt oberhalb von pH 7, der Sprung ist kleiner.", ["Es gibt gar keinen Äquivalenzpunkt.", "Die Kurve ist identisch.", "Der Äquivalenzpunkt liegt bei pH 0."], "Der Pufferbereich entsteht, weil Säure und korrespondierende Base nebeneinander vorliegen.")
mc1("Was misst man bei der konduktometrischen Titration?", "die elektrische Leitfähigkeit der Lösung", ["die Masse der Lösung", "die Dichte der Lösung", "die Farbe des Indikators"], "Die Leitfähigkeit ändert sich, weil bei der Reaktion Ionen verbraucht oder zugegeben werden.")
mc1("Wie verläuft die Leitfähigkeit bei der Titration von Salzsäure mit Natronlauge bis zum Äquivalenzpunkt?", "Sie sinkt, weil sehr gut leitende H₃O⁺-Ionen durch weniger gut leitende Na⁺-Ionen ersetzt werden.", ["Sie steigt stark an.", "Sie bleibt konstant.", "Sie sinkt auf null."], "Am Äquivalenzpunkt ist die Leitfähigkeit am geringsten. Danach steigt sie durch überschüssige OH⁻-Ionen wieder an.", "Ionenbeweglichkeit")
mc1("Warum haben H₃O⁺- und OH⁻-Ionen eine besonders große Ionenbeweglichkeit?", "Protonen werden zwischen Wassermolekülen weitergereicht (Grotthuß-Mechanismus), statt dass sich ein Ion durch die Lösung bewegt.", ["Sie sind die kleinsten Ionen.", "Sie tragen keine Ladung.", "Sie sind schwerer als alle anderen Ionen."], "Das ist die Sonderstellung der Ionen H₃O⁺ und OH⁻ (eA).")
mc1("Wie viele mL Natronlauge (c = 0,100 mol/L) werden für 25,0 mL Salzsäure (c = 0,100 mol/L) benötigt?", "25,0 mL", ["12,5 mL", "50,0 mL", "100 mL"], "Gleiche Konzentration und 1 : 1 Reaktion bedeuten gleiches Volumen.")
num("Wie viele mL Natronlauge (c = 0,200 mol/L) braucht man für 40,0 mL Salzsäure (c = 0,100 mol/L)?", ["20,0 mL", "20", "20,0", "20 mL"], "n(HCl) = 4,00 mmol. V(NaOH) = 4,00 mmol : 0,200 mol/L = 20,0 mL.", "n = c · V")
mc1("Welche Bedingung muss eine Reaktion für die Titration erfüllen?", "Sie muss schnell, vollständig und eindeutig nach einer Reaktionsgleichung verlaufen.", ["Sie muss langsam und unvollständig sein.", "Sie muss ein Gas freisetzen.", "Sie muss endotherm sein."], "Nur dann liefert der Verbrauch der Maßlösung eine verlässliche Stoffmenge.")
tf("Beim Titrieren darf man die Bürette mit Wasser gespült benutzen, ohne sie vorher mit Maßlösung zu spülen.", False, "Falsch. Restwasser würde die Maßlösung verdünnen. Man spült die Bürette deshalb mit etwas Maßlösung (konditionieren).")
tf("Der Erlenmeyerkolben muss vor dem Titrieren nicht trocken sein, wenn die Probe mit der Pipette genau abgemessen wurde.", True, "Richtig. Zusätzliches Wasser verdünnt die Probe im Kolben, ihre Stoffmenge bleibt aber gleich, und nur die Stoffmenge zählt.")
order("Bringe die Schritte einer Säure-Base-Titration in eine sinnvolle Reihenfolge.", ["Bürette mit Maßlösung spülen und füllen", "Probe mit der Pipette in den Erlenmeyerkolben geben", "Indikator zugeben", "Maßlösung zutropfen bis zum Farbumschlag", "Verbrauch ablesen und c berechnen"],
      "Erst Vorbereitung, dann Titrieren und zuletzt die Auswertung.")
mc1("Was geschieht, wenn man zu viel Indikator verwendet?", "Der Indikator selbst reagiert als Säure oder Base und verfälscht das Ergebnis.", ["Die Titration gelingt besser.", "Die Maßlösung wird stärker.", "Der Äquivalenzpunkt verschiebt sich auf pH 7."], "Man verwendet deshalb nur wenige Tropfen.")
mc1("Was passiert, wenn man den Farbumschlag um einen Tropfen überschreitet?", "Der gemessene Verbrauch ist etwas zu groß, die berechnete Konzentration fällt etwas zu hoch aus.", ["Der Verbrauch ist zu klein.", "Es ändert sich nichts.", "Die Probe wird zerstört."], "Ein Tropfen entspricht etwa 0,05 mL. Gute Titrationen enden mit einem ganz schwachen, bleibenden Farbumschlag.")
mc1("Warum eignet sich Salzsäure schlecht als Urtitersubstanz zur Einstellung einer Natronlauge?", "Salzsäure ist nicht in einer genau definierten Konzentration verfügbar (HCl entweicht, Konzentration ändert sich).", ["Salzsäure ist eine schwache Säure.", "Salzsäure reagiert nicht mit Natronlauge.", "Salzsäure ist bei 25 °C ein Feststoff."], "Urtitersubstanzen wie Oxalsäure oder Kaliumhydrogenphthalat sind rein, stabil und genau einwägbar.")
mc1("Welche Aussage über potentiometrische Titration stimmt?", "Der pH-Wert wird mit einer Elektrode gemessen, der Äquivalenzpunkt liegt im Wendepunkt der Kurve.", ["Die Farbe der Lösung wird gemessen.", "Die Masse der Lösung wird gemessen.", "Die Temperatur der Lösung wird gemessen."], "Die Messwerte lassen sich digital erfassen und grafisch auswerten.")
match("Welche Aussage gehört zu welcher Titration?", [["starke Säure + starke Base", "Äquivalenzpunkt bei pH 7"], ["schwache Säure + starke Base", "Äquivalenzpunkt bei pH > 7"], ["schwache Base + starke Säure", "Äquivalenzpunkt bei pH < 7"]],
      "Am Äquivalenzpunkt liegt jeweils das Salz vor, dessen Ionen den pH-Wert bestimmen.", "Welches Ion reagiert mit Wasser?")
free("Beschreibe, wie du die Konzentration einer unbekannten Salzsäure durch Titration mit Natronlauge (c = 0,100 mol/L) bestimmst. Nenne Geräte, Ablauf und Auswertung mit Formel.",
     "Mit der Vollpipette 25,0 mL Salzsäure in einen Erlenmeyerkolben geben, 2 bis 3 Tropfen Indikator (z. B. Bromthymolblau) zufügen. Eine Bürette wird mit Natronlauge gefüllt. "
     "Unter Schwenken wird die Lauge zugetropft, bis der Indikator umschlägt (gelb nach blau). Verbrauch ablesen, Titration mindestens dreimal wiederholen und den Mittelwert bilden. "
     "Auswertung: n(NaOH) = c(NaOH) · V(NaOH); wegen HCl + NaOH → NaCl + H₂O gilt n(HCl) = n(NaOH), und c(HCl) = n(HCl) / V(Probe).",
     ["Geräte genannt (Pipette, Bürette, Erlenmeyerkolben, Indikator)", "Durchführung bis zum Umschlag und Wiederholung", "n(NaOH) = c · V", "Verhältnis 1 : 1 und c(HCl) berechnet"])


num("50,0 mL Kalkwasser (Ca(OH)₂-Lösung) verbrauchen bis zum Umschlag 10,0 mL Salzsäure (c = 0,100 mol/L). Berechne c(Ca(OH)₂) in mol/L.", ["0,01 mol/L", "0,01", "0,010 mol/L", "0,010"],
    "n(HCl) = 1,00 mmol = n(OH⁻). Ca(OH)₂ liefert 2 OH⁻, also n(Ca(OH)₂) = 0,50 mmol. c = 0,50 mmol : 50,0 mL = 0,010 mol/L.", "Verhältnis 1 : 2")
tf("Äquivalenzpunkt und Endpunkt (Farbumschlag) einer Titration fallen bei geeigneter Indikatorwahl nahezu zusammen.", True, "Richtig. Man wählt einen Indikator, dessen Umschlagsbereich im pH-Sprung am Äquivalenzpunkt liegt. Dann ist der Titrationsfehler klein.")
mc1("In der Bürettenspitze steckt zu Beginn eine Luftblase, die während der Titration herausgedrückt wird. Wie wirkt sich das aus?", "Der abgelesene Verbrauch ist zu groß, die berechnete Konzentration der Probe fällt zu hoch aus.", ["Der Verbrauch ist zu klein.", "Die Konzentration ist korrekt.", "Der Äquivalenzpunkt verschiebt sich."], "Ein Teil des abgelesenen Volumens besteht aus Luft statt aus Maßlösung. Deshalb wirkt es, als wäre mehr Lösung verbraucht worden.", "Messfehler")


# ------------------------------------------------------------------ Redoxgleichgewichte, galvanische Elemente und Elektrolyse (Kl. 11/12)
POT = "Standardpotenziale E° in V: Zn²⁺/Zn −0,76; Fe²⁺/Fe −0,44; H⁺/H₂ 0,00; Cu²⁺/Cu +0,34; Ag⁺/Ag +0,80; Cl₂/Cl⁻ +1,36."
new_topic("redox_elektro", "Redoxgleichgewichte, galvanische Elemente und Elektrolyse", "11/12")
mc1("Was ist eine Oxidation nach dem Donator-Akzeptor-Prinzip?", "Abgabe von Elektronen (Erhöhung der Oxidationszahl)", ["Aufnahme von Elektronen", "Abgabe von Protonen", "Aufnahme von Sauerstoff-Atomen immer ohne Elektronenübergang"],
    "Das Reduktionsmittel gibt Elektronen ab und wird dabei oxidiert. Das Oxidationsmittel nimmt sie auf und wird reduziert.", "OIL RIG")
match("Bestimme die Oxidationszahl des genannten Atoms.", [["Mn in KMnO₄", "+VII"], ["S in H₂SO₄", "+VI"], ["N in NH₃", "−III"], ["Cl in HClO₃", "+V"]],
      "Summe aller Oxidationszahlen = Ladung des Teilchens. Sauerstoff hat meist −II, Wasserstoff +I.", "Summenregel")
calc("Welche Oxidationszahl hat Chrom in K₂Cr₂O₇? (Antwort als Zahl, z. B. 6)", "6", "2 · (+I) + 2 · x + 7 · (−II) = 0, also 2x = 12 und x = +VI.", "Summe = 0")
mc1("Welche Oxidationszahl hat Schwefel in SO₂?", "+IV", ["+II", "+VI", "−II"], "x + 2 · (−II) = 0, also x = +IV. In H₂S ist sie −II, in SO₃ und H₂SO₄ +VI.")
mc1("Welche Oxidationszahl hat Kohlenstoff in Methan CH₄?", "−IV", ["+IV", "0", "−II"], "Kohlenstoff ist elektronegativer als Wasserstoff: x + 4 · (+I) = 0, also x = −IV.", "H hat +I")
mc1("Welche Oxidationszahl hat Kohlenstoff in Kohlenstoffdioxid CO₂?", "+IV", ["−IV", "+II", "0"], "x + 2 · (−II) = 0, also x = +IV. Vergleich: Bei der Verbrennung von Methan steigt die OZ von −IV auf +IV, das C-Atom wird oxidiert.")
mc1("Welche Oxidationszahl hat Sauerstoff in Wasserstoffperoxid H₂O₂?", "−I", ["−II", "0", "+I"], "In Peroxiden gilt −I. Deshalb kann H₂O₂ sowohl oxidieren (zu −II) als auch reduzieren (zu 0, O₂).")
tf("Elemente im elementaren Zustand (z. B. O₂, Fe, Cl₂) haben die Oxidationszahl 0.", True, "Richtig. Es gibt keine Elektronenverschiebung zwischen gleichen Atomen.")
mc1("Was geschieht bei der Reaktion Zn + Cu²⁺ → Zn²⁺ + Cu?", "Zn wird oxidiert, Cu²⁺ wird reduziert.", ["Zn wird reduziert, Cu²⁺ wird oxidiert.", "Beide werden oxidiert.", "Es ändert sich keine Oxidationszahl."], "Zn gibt zwei Elektronen ab (0 → +II), Cu²⁺ nimmt zwei auf (+II → 0). Zink ist das Reduktionsmittel.")
match("Ordne den Teilgleichungen zu.", [["Zn → Zn²⁺ + 2 e⁻", "Oxidation von Zink"], ["Cu²⁺ + 2 e⁻ → Cu", "Reduktion von Kupfer-Ionen"], ["Cl₂ + 2 e⁻ → 2 Cl⁻", "Reduktion von Chlor"], ["Fe²⁺ → Fe³⁺ + e⁻", "Oxidation von Eisen(II)"]],
      "Bei der Oxidation stehen die Elektronen auf der Produktseite, bei der Reduktion auf der Eduktseite.", "Wo stehen die Elektronen?")
mc1("Welche Teilgleichung beschreibt die Reduktion von Permanganat im sauren Milieu?", "MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O", ["MnO₄⁻ + 8 H⁺ → Mn²⁺ + 4 H₂O", "Mn²⁺ + 4 H₂O → MnO₄⁻ + 8 H⁺ + 5 e⁻", "MnO₄⁻ + e⁻ → MnO₂"],
    "Mn wechselt von +VII zu +II: 5 Elektronen. Die Ladungsbilanz −1 + 8 − 5 = +2 stimmt.", "5 Elektronen")
mc1("Wie lautet die Gesamtgleichung von MnO₄⁻ mit Fe²⁺ im Sauren?", "MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O", ["MnO₄⁻ + Fe²⁺ + 8 H⁺ → Mn²⁺ + Fe³⁺ + 4 H₂O", "MnO₄⁻ + 5 Fe²⁺ → Mn²⁺ + 5 Fe³⁺", "2 MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → 2 Mn²⁺ + 5 Fe³⁺ + 4 H₂O"],
    "Fe²⁺ → Fe³⁺ + e⁻ muss mit 5 multipliziert werden, damit die 5 Elektronen der Mn-Reduktion abgegeben werden.", "Elektronenzahl angleichen")
match("Welches Produkt entsteht aus Permanganat-Ionen MnO₄⁻ (violett) je nach Milieu?", [["sauer", "Mn²⁺ (nahezu farblos)"], ["neutral", "MnO₂ (braun, Braunstein)"], ["stark alkalisch", "MnO₄²⁻ (grün)"]],
      "Das Oxidationsvermögen von Permanganat ist im Sauren am größten, weil H⁺-Ionen an der Reaktion beteiligt sind (eA).", "pH-Abhängigkeit")
num("20,0 mL einer Eisen(II)-Lösung verbrauchen bei der Titration mit Kaliumpermanganat (c = 0,0200 mol/L) 12,0 mL. Berechne c(Fe²⁺) in mol/L (n(Fe²⁺) : n(MnO₄⁻) = 5 : 1).", ["0,06 mol/L", "0,06", "0,060 mol/L", "0,060"],
    "n(MnO₄⁻) = 0,0200 · 0,0120 = 0,240 mmol. n(Fe²⁺) = 5 · 0,240 = 1,20 mmol. c(Fe²⁺) = 1,20 mmol : 20,0 mL = 0,060 mol/L (eA).", "Faktor 5")
mc1("Warum benötigt man bei der manganometrischen Titration keinen zusätzlichen Indikator?", "Permanganat ist violett, der erste Tropfen Überschuss färbt die Lösung bleibend rosa.", ["Mn²⁺ ist ein Indikator.", "Eisen ist farblos.", "Die Reaktion erzeugt eine Flamme."], "Mn²⁺ ist fast farblos, daher zeigt die erste bleibende Violettfärbung den Endpunkt an.")
mc1("Was ist die elektrochemische Spannungsreihe?", "die Anordnung von Redoxpaaren nach ihren Standardpotenzialen", ["die Reihenfolge der Elemente nach der Atommasse", "eine Liste aller Salze nach Löslichkeit", "die Anordnung der Edelgase"], "Je negativer E°, desto stärker reduzierend wirkt das Metall. Je positiver E°, desto stärker oxidierend wirkt das Kation.")
mc1("Wie wird das Standardpotenzial E° einer Halbzelle gemessen?", "gegen die Standardwasserstoffelektrode, deren Potenzial als 0,00 V festgelegt ist", ["gegen ein Voltmeter ohne zweite Elektrode", "gegen reines Wasser bei 100 °C", "gegen Kupfer, das als 1,00 V festgelegt ist"], "Die Standardwasserstoffelektrode besteht aus einem von H₂ (1013 hPa) umspülten Platinblech in Säure mit c(H₃O⁺) = 1 mol/L, 25 °C.")
cloze("Eine Standardwasserstoffelektrode taucht in Lösung mit c(H₃O⁺) = ___ mol/L und wird von ___ umspült.", [["1", "1,0"], ["Wasserstoff", "H₂", "H2", "Wasserstoffgas"]], "Das Platinblech ist dabei Elektronenleiter und Katalysator (eA).")
num(f"Berechne die Zellspannung ΔE° des Daniell-Elements (Zn/Zn²⁺ und Cu/Cu²⁺). {POT}", ["1,10 V", "1,1 V", "1,10", "1,1"], "ΔE° = E°(Pluspol) − E°(Minuspol) = 0,34 V − (−0,76 V) = 1,10 V.", "Positiv minus negativ")
num(f"Berechne ΔE° der Zelle Cu/Cu²⁺ und Ag/Ag⁺. {POT}", ["0,46 V", "0,46"], "Silber ist edler (E° = +0,80 V), also Pluspol. ΔE° = 0,80 − 0,34 = 0,46 V.", "Edleres Metall = Pluspol")
num(f"Berechne ΔE° der Zelle Zn/Zn²⁺ und Fe/Fe²⁺. {POT}", ["0,32 V", "0,32"], "Eisen hat das höhere Potenzial: ΔE° = −0,44 − (−0,76) = 0,32 V. Zink ist der Minuspol.", "−0,44 minus −0,76")
mc1("Was geschieht bei der Reaktion eines Eisenblechs in Kupfersulfat-Lösung?", "Eisen löst sich auf und Kupfer scheidet sich ab (Fe + Cu²⁺ → Fe²⁺ + Cu).", ["Nichts, weil Eisen edler ist als Kupfer.", "Kupfer löst sich auf und Eisen scheidet sich ab.", "Es entsteht Wasserstoff."], "E°(Fe²⁺/Fe) = −0,44 V < E°(Cu²⁺/Cu) = +0,34 V, Eisen ist unedler und gibt Elektronen ab (Zementation).")
mc1("Reagiert Kupfer mit verdünnter Salzsäure unter Wasserstoffentwicklung?", "Nein, denn Kupfer ist edler als Wasserstoff (E° = +0,34 V > 0).", ["Ja, jedes Metall löst sich in Säure.", "Ja, weil Kupfer ein starkes Reduktionsmittel ist.", "Nur mit konzentrierter Salzsäure."], "Nur unedle Metalle (E° < 0 V) wie Zn oder Fe lösen sich in Säuren unter H₂-Bildung.", "Spannungsreihe")
order("Ordne die Metalle nach zunehmender Edelmetall-Eigenschaft (Standardpotenzial steigt).", ["Magnesium", "Zink", "Eisen", "Kupfer", "Silber"], "Mg (−2,37 V) < Zn (−0,76 V) < Fe (−0,44 V) < Cu (+0,34 V) < Ag (+0,80 V).", "Je höher E°, desto edler")
mc1("Welche Aussage über das Daniell-Element stimmt?", "Zn ist der Minuspol (Oxidation), Cu der Pluspol (Reduktion). Die Salzbrücke schließt den Stromkreis.", ["Zn ist der Pluspol, an dem Elektronen aufgenommen werden.", "Es gibt keine Salzbrücke.", "Cu wird an der Kupferelektrode aufgelöst."], "Elektronen fließen im äußeren Leiter vom Zink zum Kupfer. Die Salzbrücke wandert Ionen und gleicht die Ladungen aus.", "Zink ist unedler")
mc1("Welche Funktion hat die Salzbrücke (Diaphragma) in einem galvanischen Element?", "Sie ermöglicht den Ionentransport und hält beide Halbzellen elektrisch neutral.", ["Sie liefert die Elektronen.", "Sie verhindert jede Reaktion.", "Sie erhöht die Spannung."], "Ohne Ionenwanderung würde sich die Zelle sofort aufladen und der Strom stoppen.")
num("Berechne das Potenzial einer Kupferelektrode in Cu²⁺-Lösung mit c = 0,010 mol/L mit E = E° + (0,059 V / z) · lg c (E°= +0,34 V, z = 2; auf drei Stellen).", ["0,281 V", "0,28 V", "0,281", "0,28"], "E = 0,34 + (0,059 / 2) · lg 0,010 = 0,34 + 0,0295 · (−2) = 0,281 V (eA, Nernst-Gleichung).", "lg 0,01 = −2")
num("Zwei Cu-Halbzellen haben c(Cu²⁺) = 1,0 mol/L und 0,010 mol/L. Welche Spannung hat dieses Konzentrationselement (Nernst, z = 2; in V, auf drei Stellen)?", ["0,059 V", "0,059", "0,06 V", "0,06"], "ΔE = (0,059 / 2) · lg(1,0 / 0,010) = 0,0295 · 2 = 0,059 V (eA).", "Verhältnis 100")
mc1("Was ist ein Primärelement?", "eine nicht wiederaufladbare Batterie", ["ein wiederaufladbarer Akku", "eine Brennstoffzelle", "ein Kondensator"], "Beispiele: Zink-Kohle-Batterie, Alkali-Mangan-Batterie. Sekundärelemente sind Akkus, Tertiärelemente Brennstoffzellen.")
match("Ordne den Spannungsquellen den Typ zu.", [["Alkali-Mangan-Batterie", "Primärelement"], ["Bleiakku im Auto", "Sekundärelement"], ["Wasserstoff-Brennstoffzelle", "Tertiärelement"], ["Lithium-Ionen-Akku", "Sekundärelement (anderer Typ)"]],
      "Bei der Brennstoffzelle werden die Reaktanden laufend von außen zugeführt.", "Aufladbar? Zufuhr von außen?")
mc1("Welche Reaktion läuft in einer Wasserstoff-Sauerstoff-Brennstoffzelle insgesamt ab?", "2 H₂ + O₂ → 2 H₂O", ["2 H₂O → 2 H₂ + O₂", "H₂ + O₂ → H₂O₂", "CH₄ + 2 O₂ → CO₂ + 2 H₂O"], "Wasserstoff wird an der Anode oxidiert, Sauerstoff an der Kathode reduziert. Dabei fließt elektrischer Strom und es entsteht nur Wasser.")
mc1("Welche Gesamtreaktion läuft beim Entladen eines Bleiakkus ab?", "Pb + PbO₂ + 2 H₂SO₄ → 2 PbSO₄ + 2 H₂O", ["Pb + 2 H₂O → Pb(OH)₂ + H₂", "PbSO₄ → Pb + SO₄", "2 PbO → 2 Pb + O₂"], "Beide Elektroden werden zu Blei(II)-sulfat. Dabei sinkt die Schwefelsäure-Konzentration. Eine Zelle liefert etwa 2 V.")
mc1("Warum sollte man Batterien und Akkus recyceln?", "Sie enthalten wertvolle und teils giftige Metalle (z. B. Cobalt, Nickel, Cadmium, Blei).", ["Sie enthalten kein Metall und sind harmlos.", "Sie bestehen aus reinem Kohlenstoff.", "Sie lösen sich im Hausmüll vollständig auf."], "Recycling schont Rohstoffe und verhindert Schadstoffeinträge. Es ist aber aufwendig und energieintensiv.")
mc1("Wie läuft die Sauerstoffkorrosion von Eisen in feuchter Umgebung ab?", "Anode: Fe → Fe²⁺ + 2 e⁻; Kathode: O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻", ["Anode: O₂ → 2 O²⁻; Kathode: Fe → Fe²⁺", "Anode: 2 H⁺ + 2 e⁻ → H₂; Kathode: Fe → Fe²⁺", "Es läuft keine Redoxreaktion ab."], "Fe²⁺ und OH⁻ bilden Fe(OH)₂, das mit Sauerstoff zu Rost (Eisen(III)-oxid-hydroxid) weiter oxidiert wird.")
mc1("Wie läuft die Säurekorrosion von Eisen ab?", "Fe + 2 H₃O⁺ → Fe²⁺ + H₂ + 2 H₂O", ["Fe + O₂ → FeO", "Fe + 2 OH⁻ → Fe(OH)₂", "Fe + 2 H₂O → Fe(OH)₂ + H₂ bei pH 7"], "Wasserstoff-Ionen werden zu H₂ reduziert. Das ist möglich, weil Fe unedler ist als Wasserstoff.")
mc1("Warum schützt eine Zinkschicht (Verzinken) Eisen auch dann, wenn sie beschädigt ist?", "Zink ist unedler als Eisen und löst sich bevorzugt auf (Opferanode).", ["Zink ist edler als Eisen.", "Zink bildet eine Flamme.", "Zink entzieht dem Eisen den Sauerstoff nicht."], "Das Zink wird oxidiert, das Eisen bleibt geschützt (kathodischer Korrosionsschutz). Bei Weißblech (Zinn) ist es umgekehrt: Das Eisen rostet verstärkt, wenn die Schicht verletzt ist.")
multi("Welche Maßnahmen schützen Eisen vor Korrosion?", ["Lackieren", "Verzinken", "Opferanode aus Magnesium", "Dauerhaft in Salzwasser lagern"], [0, 1, 2], "Salzwasser erhöht die Leitfähigkeit und beschleunigt die Korrosion. Alle anderen Maßnahmen schirmen ab oder bieten ein unedleres Opfermetall.")
mc1("Was unterscheidet eine Elektrolyse von einem galvanischen Element?", "Bei der Elektrolyse wird durch eine äußere Spannung eine nicht freiwillig ablaufende Redoxreaktion erzwungen.", ["Es gibt keine Elektroden.", "Es läuft keine Redoxreaktion ab.", "Es werden keine Ionen benötigt."], "Beim galvanischen Element liefert eine freiwillige Reaktion Strom, bei der Elektrolyse wird Strom zugeführt.")
match("Ordne den Elektroden Vorzeichen und Vorgang zu.", [["Anode im galvanischen Element", "Minuspol, Oxidation"], ["Kathode im galvanischen Element", "Pluspol, Reduktion"], ["Anode bei der Elektrolyse", "Pluspol, Oxidation"], ["Kathode bei der Elektrolyse", "Minuspol, Reduktion"]],
      "An der Anode läuft immer die Oxidation, an der Kathode immer die Reduktion ab. Die Polung dreht sich um.", "Anode = Oxidation")
mc1("Was passiert bei der Elektrolyse einer Kupferchlorid-Lösung CuCl₂?", "An der Kathode scheidet sich Kupfer ab, an der Anode entsteht Chlor.", ["An der Kathode entsteht Chlor, an der Anode Kupfer.", "An beiden Elektroden entsteht Wasserstoff.", "Es passiert nichts, weil CuCl₂ ein Salz ist."], "Kathode: Cu²⁺ + 2 e⁻ → Cu. Anode: 2 Cl⁻ → Cl₂ + 2 e⁻. Chlor erkennt man am stechenden Geruch.", "Kationen wandern zur Kathode")
num(f"Welche Mindestspannung (Zersetzungsspannung ohne Überspannung) braucht man für die Elektrolyse von CuCl₂-Lösung? {POT}", ["1,02 V", "1,02", "1 V", "1"], "UZ = E°(Cl₂/Cl⁻) − E°(Cu²⁺/Cu) = 1,36 − 0,34 = 1,02 V.", "Differenz der Potenziale")
mc1("Was entsteht bei der Elektrolyse einer Natriumchlorid-Lösung an der Kathode?", "Wasserstoff und Hydroxid-Ionen", ["Natrium", "Chlor", "Sauerstoff"], "Wasser wird leichter reduziert als Na⁺: 2 H₂O + 2 e⁻ → H₂ + 2 OH⁻. Die Lösung wird alkalisch.")
mc1("Warum entsteht bei der Elektrolyse konzentrierter NaCl-Lösung an der Anode Chlor und nicht Sauerstoff, obwohl E°(O₂/H₂O) kleiner ist?", "Die Überspannung für die Sauerstoffbildung ist so groß, dass Chlor bevorzugt entsteht.", ["Chlorid ist ein Metall.", "Sauerstoff ist ein Edelgas.", "Natrium verhindert die Sauerstoffbildung."], "Das ist die Grundlage der Chlor-Alkali-Elektrolyse. Überspannung ist ein kinetischer Effekt an der Elektrodenoberfläche (eA).")
mc1("Was geschieht bei der Kupferraffination?", "Rohkupfer ist die Anode und löst sich auf, reines Kupfer scheidet sich an der Kathode ab.", ["Rohkupfer ist die Kathode.", "Kupfer wird verbrannt.", "Man verwendet Salzsäure statt Kupfersulfat."], "Edlere Begleitmetalle wie Silber und Gold fallen als Anodenschlamm ab, unedlere bleiben gelöst.")
num("Wie viel Ladung (in C) fließt bei 2,0 A in 4825 s? (Q = I · t)", ["9650 C", "9650", "9650 As"], "Q = 2,0 A · 4825 s = 9650 C.", "Q = I · t")
num("Mit F = 96 500 C/mol: Welche Stoffmenge an Elektronen (in mol) entspricht einer Ladung von 9650 C?", ["0,1 mol", "0,1", "0,10 mol", "0,10"], "n(e⁻) = Q : F = 9650 : 96 500 = 0,10 mol.", "n = Q / F")
num("Wie viel Kupfer (in g) scheidet sich bei einer Ladung von 9650 C aus Cu²⁺-Lösung ab? (F = 96 500 C/mol, M = 63,5 g/mol)", ["3,175 g", "3,18 g", "3,2 g", "3,175", "3,18"], "n(e⁻) = 0,10 mol, n(Cu) = 0,050 mol (z = 2), m = 0,050 · 63,5 = 3,175 g (eA, Faraday).", "z = 2")
num("Bei der Elektrolyse von angesäuertem Wasser fließen 19 300 C. Welches Volumen Wasserstoff (in L, Vm = 22,4 L/mol) entsteht an der Kathode?", ["2,24 L", "2,24", "2,24 Liter"], "n(e⁻) = 19 300 : 96 500 = 0,20 mol. 2 H₃O⁺ + 2 e⁻ → H₂ + 2 H₂O, also n(H₂) = 0,10 mol, V = 0,10 · 22,4 = 2,24 L.", "2 e⁻ je H₂")
mc1("Wie wird Aluminium großtechnisch hergestellt?", "durch Schmelzflusselektrolyse von Aluminiumoxid in Kryolith-Schmelze", ["durch Reduktion mit Kohlenstoff im Hochofen", "durch Elektrolyse einer wässrigen Aluminiumsulfat-Lösung", "durch Verbrennen von Bauxit"], "Aluminium ist so unedel (E° = −1,66 V), dass in wässriger Lösung Wasserstoff statt Aluminium entstünde. Kryolith senkt die Schmelztemperatur auf etwa 960 °C. Der Prozess braucht viel Strom.")
mc1("Welche Reaktion läuft bei der Aluminium-Schmelzflusselektrolyse an der Kathode ab?", "Al³⁺ + 3 e⁻ → Al", ["2 O²⁻ → O₂ + 4 e⁻", "Al → Al³⁺ + 3 e⁻", "2 H⁺ + 2 e⁻ → H₂"], "An der Graphitanode reagiert Sauerstoff mit dem Kohlenstoff zu CO₂, die Anoden verbrauchen sich.")
mc1("Ein Elektrolysevorgang hat einen Wirkungsgrad η = 80 %. Was bedeutet das?", "Nur 80 % der eingesetzten Ladung führen zur gewünschten Stoffumwandlung, der Rest geht in Nebenreaktionen und Verluste.", ["80 % der Stoffe lösen sich.", "Die Spannung beträgt 80 V.", "80 % des Wassers verdampfen."], "Man rechnet die theoretische Masse nach Faraday und multipliziert mit η (eA).")
free("Erkläre, warum eine verzinkte Regenrinne auch an einer Kratzstelle lange nicht rostet. Verwende die Begriffe Spannungsreihe, Anode und Kathode.",
     "Zink (E° = −0,76 V) ist unedler als Eisen (E° = −0,44 V). An der Kratzstelle bildet sich bei Feuchtigkeit ein Lokalelement: Zink ist die Anode und wird oxidiert (Zn → Zn²⁺ + 2 e⁻), "
     "das Eisen ist die Kathode, an der Sauerstoff reduziert wird (O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻). Das Zink opfert sich, deshalb wird Eisen nicht oxidiert und rostet nicht (kathodischer Korrosionsschutz).",
     ["Zink unedler als Eisen (Spannungsreihe)", "Zink = Anode, Oxidation", "Eisen = Kathode, Sauerstoffreduktion", "Opferanode / Schutzwirkung"])


# ------------------------------------------------------------------ Organische Chemie: Stoffklassen und Reaktionsmechanismen (Kl. 11/12)
new_topic("organik_q", "Organische Chemie: Stoffklassen, Nomenklatur und Reaktionstypen", "11/12")
match("Ordne der funktionellen Gruppe die Stoffklasse zu.", [["–OH (Hydroxygruppe)", "Alkohole (Alkanole)"], ["–CHO (Aldehydgruppe)", "Aldehyde (Alkanale)"], ["–COOH (Carboxygruppe)", "Carbonsäuren"], ["–NH₂ (Aminogruppe)", "Amine"]],
      "Funktionelle Gruppen bestimmen die typischen Eigenschaften und Reaktionen einer Stoffklasse.", "Gruppe lesen")
match("Ordne die allgemeine Formel der Stoffklasse zu.", [["CₙH₂ₙ₊₂", "Alkane"], ["CₙH₂ₙ", "Alkene (und Cycloalkane)"], ["CₙH₂ₙ₋₂", "Alkine"], ["CₙH₂ₙ₊₁OH", "Alkanole"]],
      "Jede Doppelbindung oder jeder Ring verringert die Zahl der Wasserstoff-Atome um 2.", "Doppelbindung = −2 H")
calc("Wie viele Wasserstoff-Atome hat ein Alken mit 5 Kohlenstoff-Atomen?", "10", "Alkene haben die Summenformel CₙH₂ₙ. Für n = 5 ergibt das C₅H₁₀.", "CₙH₂ₙ")
calc("Wie viele Wasserstoff-Atome hat ein Alkin mit 4 Kohlenstoff-Atomen?", "6", "Alkine haben die Summenformel CₙH₂ₙ₋₂. Für n = 4 ergibt das C₄H₆.", "CₙH₂ₙ₋₂")
mc1("Wie heißt die Verbindung CH₃–CH(CH₃)–CH₂–CH₃ nach IUPAC?", "2-Methylbutan", ["3-Methylbutan", "Pentan", "2-Ethylpropan"], "Die längste Kette hat 4 C-Atome (Butan). Die Methylgruppe sitzt am zweiten C-Atom, die Kette wird so nummeriert, dass die Zahl möglichst klein ist.", "Längste Kette")
mc1("Wie heißt CH₃–CH=CH–CH₂–CH₃ nach IUPAC?", "Pent-2-en", ["Pent-3-en", "Penten-1", "Pentan"], "Die Doppelbindung beginnt am zweiten C-Atom. Die Nummerierung beginnt auf der Seite, die der Doppelbindung näher ist.", "Doppelbindung bekommt die kleinste Zahl")
mc1("Wie heißt CH₃–CH(OH)–CH₂–CH₃ nach IUPAC?", "Butan-2-ol", ["Butan-1-ol", "Butanal", "Butansäure"], "Die OH-Gruppe sitzt am zweiten C-Atom einer Kette mit vier C-Atomen. Endung -ol für Alkohole.", "Endung -ol")
mc1("Wie heißt CH₃–CH₂–CHO nach IUPAC?", "Propanal", ["Propanon", "Propan-1-ol", "Propansäure"], "Das C-Atom der Aldehydgruppe gehört zur Kette (3 C-Atome). Endung -al.", "Endung -al")
mc1("Wie heißt CH₃–CO–CH₃ nach IUPAC?", "Propanon (Aceton)", ["Propanal", "Propansäure", "Propan-2-ol"], "Die Carbonylgruppe sitzt in der Kettenmitte, also ein Keton (Endung -on).", "Endung -on")
mc1("Wie heißt CH₃–CH₂–COOH nach IUPAC?", "Propansäure", ["Propanal", "Propanol", "Essigsäure"], "Das Kohlenstoff-Atom der Carboxygruppe gehört zur Kette. Endung -säure. Ethansäure heißt umgangssprachlich Essigsäure.", "Endung -säure")
mc1("Wie heißt CH₃–COO–CH₂–CH₃ nach IUPAC?", "Ethylethanoat (Essigsäureethylester)", ["Ethanoylethan", "Diethylether", "Ethansäureethanol"], "Der Ester besteht aus dem Säurerest (Ethanoat) und dem Alkoholrest (Ethyl). Der Name nennt zuerst den Alkylrest.", "Ester = Alkoholrest + Säurerest")
mc1("Wie heißt CH₃–CH₂–NH₂?", "Ethanamin (Ethylamin)", ["Ethanamid", "Ethanol", "Ethansäure"], "Die Endung -amin steht für die Aminogruppe.", "Endung -amin")
calc("Wie viele Strukturisomere hat Butan (C₄H₁₀)?", "2", "Butan (unverzweigt) und 2-Methylpropan (verzweigt).", "Kette oder verzweigt")
calc("Wie viele Strukturisomere hat Pentan (C₅H₁₂)?", "3", "Pentan, 2-Methylbutan und 2,2-Dimethylpropan.", "Verzweigungen")
tf("Ethanol (C₂H₆O) und Dimethylether (CH₃–O–CH₃) sind Strukturisomere.", True, "Richtig. Beide haben die Summenformel C₂H₆O, aber verschiedene funktionelle Gruppen (Hydroxy- und Ethergruppe). Ethanol siedet viel höher, weil Wasserstoffbrücken möglich sind.")
mc1("Warum siedet Ethanol (78 °C) viel höher als Dimethylether (−24 °C)?", "Ethanol bildet Wasserstoffbrücken, Dimethylether nicht.", ["Ethanol hat eine größere Molekülmasse.", "Dimethylether ist ein Salz.", "Ethanol enthält Metalle."], "Beide haben gleiche Molekülmasse. Nur Ethanol besitzt ein H-Atom an einem O-Atom.")
order("Ordne nach steigender Siedetemperatur: Propan, Propanal, Propan-1-ol, Propansäure.", ["Propan", "Propanal", "Propan-1-ol", "Propansäure"], "Propan (−42 °C) hat nur London-Kräfte, Propanal (49 °C) Dipol-Dipol-Kräfte, Propan-1-ol (97 °C) Wasserstoffbrücken, Propansäure (141 °C) sehr stabile Doppel-Wasserstoffbrücken.", "Polarität und H-Brücken")
mc1("Warum nimmt die Wasserlöslichkeit der Alkanole mit wachsender Kettenlänge ab?", "Der unpolare, wasserabweisende Alkylrest wird größer, die polare OH-Gruppe fällt weniger ins Gewicht.", ["Die OH-Gruppe verschwindet.", "Die Moleküle werden zu Ionen.", "Wasser reagiert mit dem Alkohol."], "Methanol und Ethanol sind mit Wasser unbegrenzt mischbar, Hexan-1-ol nur noch sehr wenig.", "hydrophil und hydrophob")
mc1("Womit weist man eine Aldehydgruppe nach?", "mit Fehling-Lösung (roter Niederschlag) oder Tollens-Reagenz (Silberspiegel)", ["mit Bromwasser", "mit Kalkwasser", "mit Eisen(III)-chlorid"], "Aldehyde werden dabei zu Carbonsäuren oxidiert und wirken reduzierend. Ketone zeigen diese Reaktionen nicht.", "Aldehyde sind Reduktionsmittel")
mc1("Womit weist man eine C=C-Doppelbindung nach?", "mit Bromwasser (Entfärbung)", ["mit Fehling-Lösung", "mit Universalindikator", "mit Silbernitrat"], "Brom addiert sich an die Doppelbindung. Die braune Farbe verschwindet.", "Addition")
mc1("Womit weist man eine Carboxygruppe nach?", "mit Indikator (sauer) oder Natriumhydrogencarbonat (CO₂-Entwicklung)", ["mit Bromwasser", "mit Tollens-Reagenz", "mit Flammenprobe"], "Carbonsäuren sind Säuren und setzen aus Carbonaten Kohlenstoffdioxid frei.", "Säure")
match("Ordne das Reaktionsprodukt der Oxidation zu.", [["primärer Alkohol (Ethanol), vollständig oxidiert", "Carbonsäure"], ["primärer Alkohol, bei Teiloxidation", "Aldehyd"], ["sekundärer Alkohol (Propan-2-ol)", "Keton"], ["tertiärer Alkohol (2-Methylpropan-2-ol)", "keine Oxidation unter diesen Bedingungen"]],
      "Entscheidend ist die Zahl der H-Atome am C-Atom der Hydroxygruppe: Ein tertiäres C-Atom hat keines mehr.", "Wie viele H am C–OH?")
formel("Welche Formel hat der Aldehyd, der bei der Oxidation von Ethanol entsteht? (Summenformel)", "C₂H₄O", "Ethanal CH₃CHO hat die Summenformel C₂H₄O. Weiteroxidation führt zu Ethansäure C₂H₄O₂.", "Zwei H weniger als Ethanol")
mc1("Wie lautet die Gleichung für die Oxidation von Propan-1-ol mit Kupferoxid?", "CH₃CH₂CH₂OH + CuO → CH₃CH₂CHO + Cu + H₂O", ["CH₃CH₂CH₂OH + CuO → CH₃CH₂COOH + Cu", "CH₃CH₂CH₂OH + Cu → CH₃CH₂CHO + CuO", "CH₃CH₂CH₂OH → CH₃CH=CH₂ + H₂O + Cu"], "Der Alkohol gibt zwei H-Atome ab und wird zu Propanal oxidiert, CuO wird zu Cu reduziert (schwarz nach rot).", "Das Kupferoxid wird reduziert")
mc1("Welche drei Reaktionstypen kennt man bei organischen Stoffen grundlegend?", "Substitution, Addition, Eliminierung", ["Oxidation, Reduktion, Neutralisation", "Synthese, Analyse, Destillation", "Fällung, Lösung, Verdampfung"], "Substitution tauscht Atome aus, Addition lagert an Mehrfachbindungen an, Eliminierung spaltet kleine Moleküle (z. B. H₂O) ab und erzeugt eine Mehrfachbindung.")
match("Ordne die Reaktion dem Typ zu.", [["CH₄ + Cl₂ → CH₃Cl + HCl", "Substitution"], ["CH₂=CH₂ + Br₂ → CH₂Br–CH₂Br", "Addition"], ["CH₃CH₂OH → CH₂=CH₂ + H₂O", "Eliminierung"], ["Veresterung: Säure + Alkohol → Ester + Wasser", "Kondensation (Substitution am C der Carboxygruppe)"]],
      "Ein Atom ersetzt ein anderes (S), zwei Teilchen verbinden sich zu einem (A), ein kleines Molekül wird abgespalten (E).", "Was passiert mit der Mehrfachbindung?")
mc1("An welcher Stoffklasse läuft die radikalische Substitution (SR) typischerweise ab?", "an Alkanen", ["an Alkenen", "an Carbonsäuren", "an Salzen"], "Alkane haben nur unpolare σ-Bindungen. Mit Halogenen reagieren sie unter Lichteinwirkung über Radikale.")
order("Ordne die Schritte der radikalischen Substitution von Methan mit Brom.", ["Br₂ → 2 Br· (Kettenstart durch Licht)", "Br· + CH₄ → HBr + ·CH₃", "·CH₃ + Br₂ → CH₃Br + Br·", "Br· + ·CH₃ → CH₃Br (Kettenabbruch)"],
      "Kettenstart, zwei Schritte der Kettenfortpflanzung, dann Abbruch durch Rekombination zweier Radikale.", "Start – Fortpflanzung – Abbruch")
mc1("Was ist ein Radikal?", "ein Teilchen mit mindestens einem ungepaarten Elektron", ["ein negativ geladenes Ion", "ein Molekül ohne Elektronen", "ein Atomkern"], "Radikale entstehen durch homolytische Spaltung einer Bindung und sind sehr reaktiv.")
tf("Bei der homolytischen Bindungsspaltung erhält jedes Atom ein Elektron des Bindungselektronenpaares.", True, "Richtig. Es entstehen zwei Radikale. Bei der heterolytischen Spaltung bekommt ein Atom beide Elektronen, es entstehen Ionen.")
mc1("Wie verläuft die elektrophile Addition (AE) von Brom an Ethen?", "Das polarisierte Brom-Molekül wird von der Doppelbindung angegriffen, es entsteht ein Bromonium-/Carbenium-Ion, dann greift Br⁻ an.", ["Brom ersetzt ein H-Atom und HBr wird frei.", "Zuerst entstehen zwei Radikale.", "Das Ethen zerfällt in zwei Methylradikale."], "Die π-Elektronen der Doppelbindung sind nucleophil. Das Bromid-Ion greift im zweiten Schritt von der Rückseite an. Es entsteht 1,2-Dibromethan.", "π-Elektronen")
mc1("Warum addiert sich Brom leicht an Ethen, reagiert aber nicht mit Ethan ohne Licht?", "Die π-Bindung des Ethens ist elektronenreich und leicht angreifbar, Ethan hat nur feste, unpolare σ-Bindungen.", ["Ethan ist zu groß.", "Ethen ist ein Salz.", "Ethan reagiert nur mit Säuren."], "Elektrophile greifen die π-Elektronen an.")
mc1("Wie verläuft die nucleophile Substitution (SN1) bei tert-Butylbromid in Wasser?", "Zuerst spaltet sich Br⁻ ab (stabiles tertiäres Carbenium-Ion), dann greift Wasser als Nucleophil an.", ["Wasser und Br⁻ tauschen gleichzeitig ihren Platz.", "Zuerst bilden sich zwei Radikale.", "Es bildet sich eine Doppelbindung zu Brom."], "Der geschwindigkeitsbestimmende erste Schritt ist die Abspaltung des Bromid-Ions. Er hängt nur von der Konzentration des Halogenalkans ab (eA).", "2 Schritte")
mc1("Was ist ein Nucleophil?", "ein Teilchen mit freiem Elektronenpaar, das ein positiv polarisiertes Zentrum angreift", ["ein positives Teilchen, das Elektronen aufnimmt", "ein Teilchen mit ungepaartem Elektron", "ein Katalysator"], "Beispiele: OH⁻, H₂O, NH₃, Br⁻. Das Gegenstück ist das Elektrophil.", "Kernliebend")
mc1("Welche Gleichung beschreibt die Bildung eines Esters?", "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O", ["CH₃COOH + C₂H₅OH → CH₃COOC₂H₅ + H₂ (vollständig)", "CH₃COOH + C₂H₅OH ⇌ CH₃CH₂COOCH₃ + H₂O", "2 CH₃COOH ⇌ (CH₃CO)₂O + H₂O"], "Die Veresterung ist eine Gleichgewichtsreaktion. Schwefelsäure dient als Katalysator und bindet zusätzlich Wasser.")
mc1("Wie kann man die Ausbeute einer Estersynthese erhöhen?", "Alkohol im Überschuss einsetzen und Wasser entfernen.", ["Die Temperatur auf −20 °C senken.", "Den Katalysator weglassen.", "Mehr Wasser zugeben."], "Nach Le Chatelier verschiebt sich das Gleichgewicht zu den Produkten, wenn man Edukte zugibt oder Produkte entfernt.", "Le Chatelier")
mc1("Wie nennt man die Rückreaktion der Estersynthese?", "Esterhydrolyse (Verseifung bei Zugabe von Basen)", ["Veresterung", "Neutralisation", "Eliminierung"], "Mit Wasser (und Säure als Katalysator) entstehen Alkohol und Carbonsäure zurück. Mit Natronlauge spricht man von Verseifung.")
mc1("Wie sind natürliche Fette aufgebaut?", "als Triester aus Propan-1,2,3-triol (Glycerin) und drei Fettsäuren", ["als Salze der Fettsäuren mit Natrium", "als Alkane mit 100 C-Atomen", "als Polysaccharide"], "Gesättigte Fettsäuren haben keine C=C-Doppelbindungen (feste Fette), ungesättigte schon (flüssige Öle).")
mc1("Warum sind Öle bei Raumtemperatur flüssig, viele tierische Fette aber fest?", "Ungesättigte Fettsäuren sind geknickt und können sich schlechter packen. London-Kräfte sind schwächer.", ["Öle enthalten kein Kohlenstoff.", "Öle sind Salze.", "Fette enthalten keinen Sauerstoff."], "Die cis-Doppelbindung bewirkt einen Knick in der Kette.", "Packung der Moleküle")
mc1("Was ist die Besonderheit des Benzen-Moleküls C₆H₆?", "Es besitzt ein delokalisiertes π-Elektronensystem, alle C–C-Bindungen sind gleich lang.", ["Es hat drei isolierte Doppelbindungen.", "Es ist ein Alkan.", "Es besteht aus Ionen."], "Dargestellt wird das Molekül mit mesomeren Grenzstrukturen (Kekulé). Die reale Struktur liegt dazwischen (eA).", "Mesomerie")
mc1("Warum reagiert Benzen mit Brom bevorzugt durch Substitution und nicht durch Addition?", "Bei der Substitution bleibt das stabile aromatische System erhalten.", ["Brom kann nicht addieren.", "Benzen hat keine π-Elektronen.", "Addition ist nur mit Licht möglich."], "Die Mesomerieenergie macht das aromatische System besonders stabil. Die elektrophile Substitution (SE) benötigt einen Katalysator wie FeBr₃ (eA).")
mc1("Welche Valenzstrichformel passt zur Aminogruppe in Methylamin CH₃–NH₂?", "Das N-Atom bindet drei Atome und besitzt ein freies Elektronenpaar.", ["Das N-Atom bindet vier Atome.", "Das N-Atom bindet nur ein Atom.", "Das N-Atom hat kein freies Elektronenpaar."], "Das freie Elektronenpaar macht Amine zu Basen: CH₃NH₂ + H₂O ⇌ CH₃NH₃⁺ + OH⁻.")
mc1("Wie reagiert eine wässrige Lösung von Methylamin?", "basisch", ["sauer", "neutral", "stark sauer"], "Amine nehmen Protonen auf, ähnlich wie Ammoniak, und bilden Alkylammonium-Ionen.")
formel("Welche Summenformel hat das Alkan mit 7 Kohlenstoff-Atomen (Heptan)?", "C₇H₁₆", "CₙH₂ₙ₊₂ mit n = 7 ergibt C₇H₁₆.", "2n + 2")
word("Wie heißt die Stoffklasse mit der funktionellen Gruppe C=O in der Kettenmitte?", ["Ketone", "Keton"], "Die Carbonylgruppe zwischen zwei C-Atomen kennzeichnet Ketone, am Kettenende Aldehyde.", "Beginnt mit K.")
mc1("Welche Aussage über Skelettformeln ist richtig?", "Jeder Knick und jedes Ende steht für ein C-Atom, H-Atome an C werden nicht gezeichnet.", ["Jedes Eck steht für ein O-Atom.", "H-Atome müssen immer eingezeichnet werden.", "Jede Linie steht für ein Elektron."], "Skelettformeln sind eine kurze Schreibweise für größere organische Moleküle.", "Ecken = C")
mc1("Welche Form hat ein C-Atom mit vier Einfachbindungen?", "tetraedrisch (109,5°)", ["linear (180°)", "trigonal-planar (120°)", "quadratisch-planar (90°)"], "Das gilt zum Beispiel für das C-Atom in Methan oder in der CH₃-Gruppe. Bei einer Doppelbindung ist die Umgebung trigonal-planar.", "EPA-Modell")
mc1("Welche Form hat das Ethen-Molekül C₂H₄?", "Alle sechs Atome liegen in einer Ebene, die H–C–H-Winkel betragen etwa 120°.", ["Die C-Atome sind tetraedrisch umgeben.", "Das Molekül ist linear.", "Die H-Atome liegen alle auf einer Seite."], "Jedes C-Atom hat drei Bindungspartner (trigonal-planar). Die Doppelbindung verhindert eine freie Drehbarkeit.", "Doppelbindung")
free("Erkläre am Beispiel der Reaktion von Methan mit Chlor unter Lichteinwirkung den Ablauf der radikalischen Substitution. Nenne Kettenstart, Kettenfortpflanzung und Kettenabbruch mit Gleichungen.",
     "Kettenstart: Cl₂ → 2 Cl· (Licht spaltet die Bindung homolytisch). Kettenfortpflanzung: Cl· + CH₄ → HCl + ·CH₃ und ·CH₃ + Cl₂ → CH₃Cl + Cl·. Das Chlor-Radikal wird dabei zurückgebildet, die Kette läuft weiter. "
     "Kettenabbruch: zwei Radikale reagieren miteinander, z. B. Cl· + Cl· → Cl₂, ·CH₃ + Cl· → CH₃Cl oder ·CH₃ + ·CH₃ → C₂H₆. Bei weiterem Angriff entstehen auch CH₂Cl₂ usw.",
     ["Kettenstart mit Radikalbildung", "zwei Fortpflanzungsschritte", "Kettenabbruch durch Rekombination"])


# ------------------------------------------------------------------ Proteine, Kohlenhydrate und Kunststoffe (Kl. 11/12)
new_topic("biomolekuele", "Proteine, Kohlenhydrate und Kunststoffe", "11/12")
mc1("Was kennzeichnet eine α-Aminosäure?", "Am selben C-Atom (Cα) sitzen eine Aminogruppe, eine Carboxygruppe, ein H-Atom und ein Rest R.", ["Sie besitzt zwei Carboxygruppen und keinen Rest.", "Sie besitzt keine Stickstoff-Atome.", "Sie besteht nur aus C und H."], "Allgemeine Formel: H₂N–CH(R)–COOH. Der Rest R unterscheidet die 20 proteinogenen Aminosäuren.", "Amino + Carboxy")
mc1("Welche Aminosäure ist die einfachste (R = H)?", "Glycin", ["Alanin", "Cystein", "Serin"], "Glycin H₂N–CH₂–COOH hat als einzige proteinogene Aminosäure kein Chiralitätszentrum, weil zwei H-Atome am Cα sitzen.")
mc1("Was ist ein Chiralitätszentrum?", "ein C-Atom mit vier verschiedenen Substituenten", ["ein C-Atom mit einer Doppelbindung", "ein C-Atom mit zwei H-Atomen", "ein C-Atom im Benzenring"], "Dann gibt es zwei spiegelbildliche Formen (Enantiomere), die sich nicht zur Deckung bringen lassen (eA).", "wie linke und rechte Hand")
tf("Das Cα-Atom von Alanin (R = CH₃) ist ein Chiralitätszentrum.", True, "Richtig. Es trägt vier verschiedene Gruppen: NH₂, COOH, H und CH₃. Es gibt daher D- und L-Alanin. In Proteinen kommen nur L-Aminosäuren vor.")
mc1("Warum liegen Aminosäuren in Wasser meist als Zwitter-Ionen vor?", "Die Carboxygruppe gibt ein Proton an die Aminogruppe ab: ⁺H₃N–CHR–COO⁻.", ["Sie zerfallen in Atome.", "Sie reagieren mit Wasser zu Alkohol.", "Sie sind Salze mit Natrium."], "Aminosäuren sind Ampholyte. Das Zwitter-Ion ist insgesamt ungeladen.")
mc1("Was ist der isoelektrische Punkt (pI) einer Aminosäure?", "der pH-Wert, bei dem die Aminosäure als Zwitter-Ion vorliegt und insgesamt ungeladen ist", ["der pH-Wert 7", "der Siedepunkt", "der Schmelzpunkt"], "Bei pH < pI überwiegt das Kation, bei pH > pI das Anion. Am isoelektrischen Punkt wandern die Moleküle im elektrischen Feld nicht (eA).")
mc1("Wie liegt Glycin bei sehr niedrigem pH-Wert (stark sauer) vor?", "als Kation ⁺H₃N–CH₂–COOH", ["als Anion H₂N–CH₂–COO⁻", "als Zwitter-Ion", "als Radikal"], "Im stark sauren Milieu wird auch die Carboxygruppe protoniert. Bei hohem pH ist die Aminosäure ein Anion.", "viel H⁺")
mc1("Wie entsteht eine Peptidbindung?", "Aus der Carboxygruppe einer und der Aminogruppe einer anderen Aminosäure entsteht unter Wasserabspaltung eine Amidgruppe –CO–NH–.", ["Aus zwei Aminogruppen unter Abspaltung von Wasserstoff.", "Aus zwei Carboxygruppen und Wasser.", "Durch Anlagerung von Sauerstoff."], "Es handelt sich um eine Kondensationsreaktion. Die Peptidgruppe ist eben gebaut und kaum drehbar.", "Wasser entsteht")
num("Glycin (M = 75 g/mol) und Alanin (M = 89 g/mol) bilden ein Dipeptid. Wie groß ist die molare Masse des Dipeptids in g/mol?", ["146 g/mol", "146"], "M = 75 + 89 − 18 = 146 g/mol. Bei der Kondensation wird ein Molekül Wasser abgespalten.", "M(Wasser) = 18 g/mol")
num("Wie groß ist die molare Masse von Triglycin (drei Glycin-Moleküle, je 75 g/mol, bilden ein Tripeptid)?", ["189 g/mol", "189"], "Zwei Peptidbindungen, also zwei Wassermoleküle: M = 3 · 75 − 2 · 18 = 189 g/mol.", "Zwei Bindungen")
calc("Wie viele Peptidbindungen enthält ein Tripeptid?", "2", "Bei n Aminosäuren gibt es n − 1 Peptidbindungen.", "n − 1")
mc1("Was geschieht bei der Hydrolyse eines Peptids?", "Peptidbindungen werden unter Wasseraufnahme gespalten, es entstehen Aminosäuren.", ["Es entstehen Fette.", "Es entstehen Zucker.", "Es entsteht ein größeres Protein."], "Die Hydrolyse ist die Umkehrung der Kondensation und verläuft im Körper durch Enzyme (Proteasen).")
match("Ordne die Proteinstruktur ihrer Beschreibung zu.", [["Primärstruktur", "Reihenfolge der Aminosäuren (Sequenz)"], ["Sekundärstruktur", "α-Helix und β-Faltblatt durch Wasserstoffbrücken im Rückgrat"], ["Tertiärstruktur", "räumliche Faltung einer Kette durch Wechselwirkungen der Reste"], ["Quartärstruktur", "Zusammenlagerung mehrerer Peptidketten"]],
      "Jede Ebene baut auf der vorherigen auf. Die Primärstruktur legt letztlich alle höheren Strukturen fest.", "Von der Kette zum Komplex")
multi("Welche Wechselwirkungen stabilisieren die Tertiärstruktur?", ["Disulfidbrücken zwischen Cystein-Resten", "Ionenbindungen zwischen geladenen Resten", "Wasserstoffbrücken", "Kernspaltung"], [0, 1, 2], "Dazu kommen hydrophobe Wechselwirkungen unpolarer Reste im Inneren des Proteins.", "Kräfte zwischen Resten")
mc1("Was passiert bei der Denaturierung eines Proteins?", "Die räumliche Struktur wird zerstört, die Primärstruktur bleibt erhalten.", ["Die Peptidbindungen werden gespalten.", "Das Protein wird zu Fett.", "Es entstehen neue Aminosäuren."], "Hitze, starke Säuren, Schwermetall-Ionen oder Ethanol brechen die schwachen Wechselwirkungen. Gekochtes Eiklar bleibt fest.", "Primär bleibt")
multi("Was kann ein Protein denaturieren?", ["Erhitzen auf 90 °C", "starke Säure", "Schwermetallsalze wie Blei-Ionen", "Abkühlen auf 5 °C"], [0, 1, 2], "Kälte schädigt die Struktur normalerweise nicht, höchstens bei starkem Gefrieren.", "Strukturbruch")
mc1("Womit weist man Proteine allgemein nach?", "mit der Biuret-Reaktion (Violettfärbung mit Kupfer(II)-Ionen in alkalischer Lösung)", ["mit Iod-Kaliumiodid-Lösung", "mit Fehling-Lösung", "mit Kalkwasser"], "Kupfer-Ionen bilden mit mindestens zwei Peptidbindungen einen violetten Komplex.", "Violett")
mc1("Womit kann man Aminosäuren nachweisen?", "mit Ninhydrin (blauviolette Färbung)", ["mit Bromwasser", "mit Silbernitrat", "mit Phenolphthalein"], "Ninhydrin reagiert mit der Aminogruppe. Man nutzt es zum Anfärben von Chromatogrammen (eA).")
num("Bei einer Dünnschichtchromatographie wandert die Laufmittelfront 8,0 cm, ein Fleck 4,0 cm. Berechne den Rf-Wert.", ["0,5", "0,50"], "Rf = Strecke der Substanz : Strecke der Laufmittelfront = 4,0 : 8,0 = 0,50.", "Fleck durch Front")
num("Die Laufmittelfront hat 6,0 cm zurückgelegt, ein Fleck 2,4 cm. Wie groß ist der Rf-Wert?", ["0,4", "0,40"], "Rf = 2,4 : 6,0 = 0,40. Der Rf-Wert liegt immer zwischen 0 und 1.", "Keine Einheit")
mc1("Wie sind Kohlenhydrate zusammengesetzt?", "als Zucker mit mehreren OH-Gruppen und einer Carbonyl-Gruppe, oft mit der Formel Cₙ(H₂O)ₙ", ["als Ester aus Fettsäuren", "als lange Ketten aus Aminosäuren", "als Salze der Phosphorsäure"], "Name: „Hydrate des Kohlenstoffs“. Glucose hat die Summenformel C₆H₁₂O₆.")
match("Ordne die Zucker der Klasse zu.", [["Glucose", "Monosaccharid"], ["Saccharose", "Disaccharid"], ["Stärke", "Polysaccharid"], ["Raffinose (3 Einheiten)", "Oligosaccharid"]],
      "Mono = ein Zucker, Di = zwei Zucker, Oligo = wenige (3–10), Poly = viele Einheiten.", "Zahl der Zuckereinheiten")
mc1("Woraus besteht Saccharose (Haushaltszucker)?", "aus Glucose und Fructose", ["aus zwei Glucose-Molekülen", "aus Glucose und Galactose", "aus Fructose und Ribose"], "Die beiden Zucker sind über eine glycosidische Bindung verknüpft.")
mc1("Woraus besteht Maltose?", "aus zwei Glucose-Einheiten (α-1,4-glycosidisch)", ["aus Glucose und Fructose", "aus Fructose und Galactose", "aus Aminosäuren"], "Maltose entsteht beim Abbau von Stärke und besitzt noch eine freie Halbacetalgruppe, wirkt also reduzierend.")
mc1("Wie bildet sich ein Disaccharid aus zwei Monosacchariden?", "durch Kondensation unter Wasserabspaltung, es entsteht eine glycosidische Bindung", ["durch Addition von Sauerstoff", "durch Zerlegen in Atome", "durch Neutralisation"], "Zwei OH-Gruppen reagieren unter Bildung einer C–O–C-Brücke. Die Hydrolyse (z. B. mit Säure oder Enzymen) spaltet sie wieder.")
mc1("Was ist die Cyclisierung der D-Glucose?", "Die OH-Gruppe an C5 greift die Aldehydgruppe an C1 an, es entsteht ein cyclisches Halbacetal.", ["Zwei Glucose-Moleküle verbinden sich zu einem Ring.", "Die Glucose verbrennt zu CO₂.", "Die Aldehydgruppe wird zur Carboxygruppe."], "Dabei entsteht ein neues Chiralitätszentrum (C1) mit den Anomeren α und β (eA, nucleophiler Angriff).", "Halbacetal")
mc1("Was unterscheidet α- von β-D-Glucopyranose?", "die Stellung der OH-Gruppe am anomeren C1-Atom", ["die Zahl der C-Atome", "das Fehlen einer OH-Gruppe", "die Ringgröße"], "In der Haworth-Projektion zeigt die OH-Gruppe bei der α-Form nach unten, bei der β-Form nach oben.", "C1")
mc1("Wie viele Atome besitzt der Pyranose-Ring der Glucose?", "6 (fünf C-Atome und ein O-Atom)", ["5", "4", "7"], "Furanose-Ringe haben dagegen 5 Atome (vier C und ein O), z. B. bei Fructose.", "Pyran = Sechsring")
mc1("Womit weist man reduzierende Zucker nach?", "mit Fehling-Reagenz (roter Niederschlag von Cu₂O) oder Tollens-Reagenz", ["mit Iod-Lösung", "mit Bromwasser", "mit Kalkwasser"], "Glucose, Fructose (in alkalischer Lösung) und Maltose reduzieren. Saccharose reduziert nicht.", "Aldehyd-ähnlich")
tf("Saccharose wirkt reduzierend, weil sie eine freie Aldehydgruppe besitzt.", False, "Falsch. Bei Saccharose sind beide anomeren C-Atome an der glycosidischen Bindung beteiligt. Es gibt keine freie Halbacetalgruppe, deshalb fällt der Fehling-Test negativ aus.")
mc1("Warum zeigt auch Fructose die Fehling-Reaktion?", "Im alkalischen Milieu wandelt sich Fructose über die Keto-Enol-Tautomerie in Glucose um.", ["Fructose enthält eine Aldehydgruppe von Natur aus.", "Fructose ist ein Salz.", "Fructose bildet Wasser."], "Die Ketogruppe selbst reduziert nicht. Über das Endiol-Zwischenprodukt entsteht aber ein Aldehyd (eA).")
mc1("Wie weist man Stärke nach?", "mit Iod-Kaliumiodid-Lösung: blauviolette Färbung", ["mit Fehling-Lösung: roter Niederschlag", "mit Bromwasser: Entfärbung", "mit Kalkwasser: Trübung"], "Iod-Moleküle lagern sich in die Helix der Amylose ein (Iod-Stärke-Komplex).", "Iod-Einlagerung")
match("Ordne die Stärkebestandteile bzw. Cellulose zu.", [["Amylose", "unverzweigt, α-1,4-verknüpft, schraubenförmig"], ["Amylopektin", "verzweigt (α-1,4 und α-1,6)"], ["Cellulose", "β-1,4-verknüpfte Glucose, gestreckte Ketten"], ["Glykogen", "stark verzweigt, Speicher in Leber und Muskel"]],
      "Die Art der Verknüpfung entscheidet über die Eigenschaften: Stärke ist verdaulich, Cellulose nicht.", "α oder β?")
mc1("Warum kann der Mensch Cellulose nicht verdauen?", "Es fehlen Enzyme, die β-1,4-glycosidische Bindungen spalten.", ["Cellulose enthält kein Kohlenstoff.", "Cellulose ist ein Fett.", "Cellulose ist zu kalt."], "Wiederkäuer nutzen Mikroorganismen mit Cellulase.")
mc1("Was kennzeichnet Thermoplaste?", "Sie erweichen beim Erwärmen und sind formbar, weil die Ketten nicht vernetzt sind.", ["Sie sind stark vernetzt und nicht schmelzbar.", "Sie sind gummielastisch und schwach vernetzt.", "Sie bestehen aus Metall."], "Beispiele: Polyethylen, PVC, Polystyrol, PET.", "Ketten gleiten")
match("Ordne den Kunststofftyp der Struktur zu.", [["Thermoplast", "unvernetzte oder verzweigte Ketten"], ["Elastomer", "weitmaschig vernetzt, gummielastisch"], ["Duroplast", "engmaschig vernetzt, hart, nicht schmelzbar"]],
      "Je dichter die Vernetzung, desto härter und unlöslicher ist der Kunststoff.", "Vernetzungsgrad")
mc1("Wie lautet das Monomer von Polyethylen?", "Ethen (CH₂=CH₂)", ["Ethan", "Ethin", "Propen"], "Bei der Polymerisation öffnen sich die Doppelbindungen und verbinden sich zu langen Ketten: n CH₂=CH₂ → (–CH₂–CH₂–)ₙ.")
mc1("Wie lautet das Monomer von PVC?", "Chlorethen (Vinylchlorid)", ["Chlormethan", "Dichlorethan", "Ethen"], "PVC = Polyvinylchlorid, die Wiederholeinheit ist –CH₂–CHCl–.")
mc1("Was geschieht beim Kettenstart der radikalischen Polymerisation?", "Ein Initiator zerfällt in Radikale, die an ein Monomer addieren.", ["Zwei Monomere kondensieren zu Wasser.", "Die Polymerkette wird hydrolysiert.", "Das Monomer wird oxidiert."], "Danach folgt das Kettenwachstum und schließlich der Kettenabbruch durch Rekombination oder Disproportionierung (eA).", "Radikal")
order("Bringe die Schritte der radikalischen Polymerisation in die richtige Reihenfolge.", ["Initiator zerfällt in Radikale", "Radikal addiert ein Monomer und bildet ein neues Radikal", "Kette wächst durch Addition weiterer Monomere", "Zwei Kettenradikale reagieren miteinander (Abbruch)"],
      "Start, Wachstum und Abbruch, wie bei jeder Radikalkettenreaktion.", "Start – Wachstum – Abbruch")
num("Ein Polyethylen hat eine mittlere molare Masse von 28 000 g/mol. Wie viele Ethen-Einheiten (M = 28 g/mol) sind im Mittel enthalten?", ["1000", "1000 Einheiten"], "Polymerisationsgrad = 28 000 : 28 = 1000.", "M(Polymer) durch M(Monomer)")
mc1("Was kennzeichnet eine Polykondensation?", "Monomere verknüpfen sich unter Abspaltung kleiner Moleküle (z. B. Wasser).", ["Monomere addieren ohne Nebenprodukt.", "Nur Radikale sind beteiligt.", "Es entstehen nur Gase."], "Beispiele: Polyester (PET) aus Terephthalsäure und Ethan-1,2-diol, Polyamide (Nylon) aus Dicarbonsäure und Diamin. Beide Monomere haben zwei funktionelle Gruppen.", "Nebenprodukt")
match("Ordne den Kunststoff dem Herstellungsverfahren zu.", [["Polyethylen (PE)", "radikalische Polymerisation"], ["Polyethylenterephthalat (PET)", "Polykondensation (Polyester)"], ["Nylon 6,6", "Polykondensation (Polyamid)"], ["Polystyrol (PS)", "Polymerisation von Styrol"]],
      "Bei Polymerisation entstehen keine Nebenprodukte, bei Polykondensation entsteht z. B. Wasser.", "Doppelbindung oder zwei Gruppen")
mc1("Welche Bindung verknüpft die Bausteine bei Polyamiden wie Nylon?", "Amidbindung (wie die Peptidbindung)", ["Esterbindung", "Etherbindung", "Ionenbindung"], "Polyamide sind synthetische Verwandte der Proteine. Sie entstehen aus Dicarbonsäure und Diamin.")
mc1("Welche Bindung verknüpft die Bausteine bei PET?", "Esterbindung", ["Amidbindung", "Glycosidische Bindung", "Disulfidbrücke"], "PET entsteht aus Terephthalsäure und Ethan-1,2-diol unter Wasserabspaltung.", "Säure + Alkohol")
match("Ordne das Recyclingverfahren zu.", [["werkstoffliches Recycling", "Einschmelzen und Neuformen des Kunststoffs"], ["rohstoffliches Recycling", "Aufspalten in Monomere oder Erdölprodukte (z. B. Pyrolyse)"], ["energetisches Recycling", "Verbrennen zur Energiegewinnung"]],
      "Das werkstoffliche Recycling ist ökologisch meist am günstigsten, setzt aber sortenreine Abfälle voraus.", "Stoff, Rohstoff oder Energie?")
mc1("Warum ist das Sortieren von Kunststoffabfällen für das Recycling wichtig?", "Verschiedene Kunststoffe schmelzen bei unterschiedlichen Temperaturen und sind nicht gut mischbar, Gemische liefern minderwertige Produkte.", ["Alle Kunststoffe sind chemisch gleich.", "Sortieren verhindert jede Verbrennung.", "Kunststoffe leiten Strom."], "Pfandflaschen aus PET lassen sich dank sortenreiner Sammlung gut recyceln.")
mc1("Was ist Polymilchsäure (PLA)?", "ein Polyester aus Milchsäure, die aus nachwachsenden Rohstoffen wie Stärke gewonnen wird", ["ein Polyamid aus Erdöl", "ein Duroplast aus Phenol", "ein Silikon"], "PLA ist biologisch abbaubar unter industriellen Kompostbedingungen. Anbau der Rohstoffe konkurriert aber mit Nahrungsmitteln und erfordert Flächen und Dünger (BNE).", "Milchsäure = Hydroxycarbonsäure")
free("Bewerte Vor- und Nachteile von Kunststoffen auf Basis nachwachsender Rohstoffe (z. B. PLA aus Maisstärke) gegenüber Kunststoffen aus Erdöl.",
     "Vorteile: Rohstoffe wachsen nach, bei Verbrennung und Abbau wird nur das zuvor gebundene CO₂ frei, teilweise biologisch abbaubar, geringere Abhängigkeit von Erdöl. "
     "Nachteile: Flächenbedarf und Konkurrenz zur Nahrungsmittelproduktion, Dünger- und Pestizideinsatz, Wasserverbrauch, oft nur industriell kompostierbar, Recycling-Stoffströme werden gestört, wenn PLA in PET-Abfall gerät. "
     "Fazit: Der ökologische Vorteil hängt von Anbau, Energieeinsatz und Entsorgung ab. Am besten sind Vermeidung, Wiederverwendung und werkstoffliches Recycling.",
     ["mindestens ein Vorteil genannt", "mindestens ein Nachteil genannt", "Begründung oder Abwägung/Fazit"])


def main(out):
    pack = {"subject": "chemie", "version": 1, "title": "Chemie Klasse 7 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Chemie Gymnasium Thüringen, Erprobungsfassung 2026/27; Vorwissen aus Mensch-Natur-Technik",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
