"""Erzeugt mathewelt/backend/mathewelt/packs/geografie.json (Geografie Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_geografie.py mathewelt/backend/mathewelt/packs/geografie.json

Die Karten kommen aus tools/gen_karten.mjs (Namen der Staaten in tools/karten_regionen.json), die übrigen
Bilder aus tools/gen_geo_bilder.py. Klimawerte in den Fragen passen zu den Diagrammen dort.
"""
import json
import sys
from pathlib import Path

T = []
cur = {"topic": None, "n": 0}
KARTEN = json.loads((Path(__file__).parent / "karten_regionen.json").read_text(encoding="utf-8"))


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", img=None, **kw):
    cur["n"] += 1
    t = {"id": f"geo-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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
    "karte_kontinente": {"europa": "Europa", "asien": "Asien", "afrika": "Afrika", "nordamerika": "Nordamerika",
                         "suedamerika": "Südamerika", "australien": "Australien und Ozeanien", "antarktis": "Antarktis"},
    "karte_ozeane": {"pazifik": "Pazifischer Ozean (Pazifik)", "atlantik": "Atlantischer Ozean (Atlantik)",
                     "indischer_ozean": "Indischer Ozean", "nordpolarmeer": "Nordpolarmeer",
                     "suedpolarmeer": "Südpolarmeer"},
    "karte_linien": {"aequator": "Äquator", "nullmeridian": "Nullmeridian", "wendekreis_nord": "nördlicher Wendekreis",
                     "wendekreis_sued": "südlicher Wendekreis", "polarkreis_nord": "nördlicher Polarkreis",
                     "polarkreis_sued": "südlicher Polarkreis"},
    "karte_zonen": {"tropen": "Tropen (zwischen den Wendekreisen)", "gemaessigt_nord": "nördliche gemäßigte Zone",
                    "gemaessigt_sued": "südliche gemäßigte Zone", "polar_nord": "nördliche Polarzone",
                    "polar_sued": "südliche Polarzone"},
    "karte_punkte": {"a": "Punkt A (0°, 0°)", "b": "Punkt B (60° N, 30° O)", "c": "Punkt C (30° S, 60° W)",
                     "d": "Punkt D (30° N, 90° O)", "e": "Punkt E (30° N, 120° W)", "f": "Punkt F (30° S, 150° O)"},
    "erde_schalen": {"erdkruste": "Erdkruste (1)", "erdmantel": "Erdmantel (2)", "aeusserer_kern": "äußerer Kern (3)",
                     "innerer_kern": "innerer Kern (4)"},
    "plattengrenzen": {"a": "Bild A: Platten driften auseinander", "b": "Bild B: Platten bewegen sich aufeinander zu",
                       "c": "Bild C: Platten gleiten aneinander vorbei"},
    "bevoelkerung_formen": {"a": "Diagramm A (Pyramide)", "b": "Diagramm B (Glocke)", "c": "Diagramm C (Urne)"},
    "gesteinskreislauf": {"magma": "Feld 1: Magma", "magmatisch": "Feld 2: magmatisches Gestein",
                          "sediment": "Feld 3: Sedimentgestein", "metamorph": "Feld 4: metamorphes Gestein"},
    **KARTEN,
}

TOPICS = [
    {"id": "kontinente_ozeane", "name": "Kontinente und Ozeane (Wiederholung)", "grade": "5/6"},
    {"id": "europa", "name": "Staaten Europas (Wiederholung)", "grade": "5/6"},
    {"id": "gradnetz", "name": "Gradnetz der Erde und Lagebestimmung", "grade": "7/8"},
    {"id": "erdaufbau", "name": "Schalenbau der Erde und Plattentektonik", "grade": "7/8"},
    {"id": "vulkane_erdbeben", "name": "Vulkane, Erdbeben und Tsunamis", "grade": "7/8"},
    {"id": "klima", "name": "Beleuchtungszonen und Klimafaktoren", "grade": "7/8"},
    {"id": "klimadiagramme", "name": "Klimadiagramme lesen", "grade": "7/8"},
    {"id": "vegetation", "name": "Klima- und Vegetationszonen", "grade": "7/8"},
    {"id": "tourismus", "name": "Tourismus und Freizeit", "grade": "7/8"},
    {"id": "landwirtschaft", "name": "Landwirtschaft und Ernährung", "grade": "7/8"},
    {"id": "energie", "name": "Energierohstoffe", "grade": "7/8"},
    {"id": "bevoelkerung", "name": "Weltbevölkerung und Migration", "grade": "7/8"},
    {"id": "gesteine", "name": "Gesteine, Gesteinskreislauf und Erdgeschichte", "grade": "7/8"},
    {"id": "formung", "name": "Eis, Wasser und Wind formen die Erde", "grade": "7/8"},
    {"id": "regionen", "name": "Afrika, Lateinamerika und Asien auf der Karte", "grade": "7/8"},
]

# ------------------------------------------------------------------ Kontinente und Ozeane
topic("kontinente_ozeane")
image("Tippe auf Afrika.", "karte_kontinente", "afrika",
      "Afrika liegt südlich von Europa. Der Äquator läuft mitten durch Afrika.")
image("Tippe auf Südamerika.", "karte_kontinente", "suedamerika",
      "Südamerika liegt südöstlich von Nordamerika. Beide sind über Mittelamerika verbunden.")
image("Tippe auf den Kontinent, auf dem Deutschland liegt.", "karte_kontinente", "europa",
      "Deutschland liegt in Europa, genauer in Mitteleuropa.")
image("Tippe auf den größten Kontinent der Erde.", "karte_kontinente", "asien",
      "Asien ist mit rund 44 Millionen km² der größte Kontinent. Dort leben auch die meisten Menschen.",
      "Er ist mit Europa verbunden. Die Grenze bildet unter anderem das Uralgebirge.")
image("Tippe auf den Kontinent, der fast ganz von Eis bedeckt ist.", "karte_kontinente", "antarktis",
      "Die Antarktis liegt rund um den Südpol. Ihr Eispanzer ist an manchen Stellen über 4 km dick.")
image("Tippe auf Australien.", "karte_kontinente", "australien",
      "Australien liegt auf der Südhalbkugel zwischen dem Indischen Ozean und dem Pazifik.")
image("Tippe auf den Atlantischen Ozean.", "karte_ozeane", "atlantik",
      "Der Atlantik liegt zwischen Amerika im Westen sowie Europa und Afrika im Osten.")
image("Tippe auf den größten Ozean der Erde.", "karte_ozeane", "pazifik",
      "Der Pazifik ist der größte Ozean. Er ist größer als alle Landflächen der Erde zusammen.",
      "Er liegt zwischen Amerika auf der einen Seite und Asien und Australien auf der anderen.")
image("Tippe auf den Indischen Ozean.", "karte_ozeane", "indischer_ozean",
      "Der Indische Ozean liegt zwischen Afrika, Asien und Australien.")
image("Tippe auf das Nordpolarmeer.", "karte_ozeane", "nordpolarmeer",
      "Das Nordpolarmeer liegt rund um den Nordpol. Ein großer Teil ist das ganze Jahr mit Meereis bedeckt.")
mc("Wie viele Kontinente gibt es auf der Erde?", ["5", "6", "7", "8"], 2,
   "Es gibt sieben Kontinente: Europa, Asien, Afrika, Nordamerika, Südamerika, Australien und die Antarktis.")
order("Ordne die Ozeane nach ihrer Größe, den größten zuerst.",
      ["Pazifischer Ozean", "Atlantischer Ozean", "Indischer Ozean", "Nordpolarmeer"],
      "Der Pazifik ist etwa doppelt so groß wie der Atlantik. Danach kommen der Indische Ozean und das viel kleinere Nordpolarmeer.")

# ------------------------------------------------------------------ Europa
topic("europa")
image("Tippe auf Deutschland.", "karte_europa", "de", "Deutschland liegt in der Mitte Europas und hat neun Nachbarländer.")
image("Tippe auf Frankreich.", "karte_europa", "fr", "Frankreich liegt westlich von Deutschland, zwischen Atlantik und Mittelmeer.")
image("Tippe auf Italien.", "karte_europa", "it", "Italien ist der „Stiefel“, der ins Mittelmeer ragt.")
image("Tippe auf Polen.", "karte_europa", "pl", "Polen ist der östliche Nachbar Deutschlands. Die Grenze bilden die Flüsse Oder und Neiße.")
image("Tippe auf Spanien.", "karte_europa", "es", "Spanien nimmt den größten Teil der Iberischen Halbinsel im Südwesten Europas ein.")
image("Tippe auf das Nachbarland im Südosten Deutschlands, dessen Hauptstadt Wien ist.", "karte_europa", "at",
      "Österreich grenzt an Bayern. Auch dort spricht man Deutsch.")
image("Tippe auf das Land, das an Sachsen und Bayern grenzt und dessen Hauptstadt Prag ist.", "karte_europa", "cz",
      "Tschechien grenzt im Osten an Deutschland. Das Erzgebirge liegt an der Grenze zu Sachsen.")
image("Tippe auf Schweden.", "karte_europa", "se", "Schweden liegt auf der Skandinavischen Halbinsel zwischen Norwegen und Finnland.")
image("Tippe auf Griechenland.", "karte_europa", "gr", "Griechenland liegt im Südosten Europas und hat sehr viele Inseln.")
image("Tippe auf das größte Land, das ganz in Europa liegt.", "karte_europa", "ua",
      "Die Ukraine ist das größte Land, das ganz in Europa liegt. Russland ist größer, liegt aber zum größten Teil in Asien.",
      "Es liegt östlich von Polen und nördlich des Schwarzen Meeres.")
match("Ordne jedem Land seine Hauptstadt zu.",
      [["Frankreich", "Paris"], ["Polen", "Warschau"], ["Italien", "Rom"], ["Spanien", "Madrid"]],
      "Paris, Warschau, Rom und Madrid sind die Hauptstädte dieser Länder.")
mc("Wie viele Nachbarländer hat Deutschland?", ["6", "7", "9", "11"], 2,
   "Deutschland hat neun Nachbarn: Dänemark, Polen, Tschechien, Österreich, die Schweiz, Frankreich, Luxemburg, Belgien und die Niederlande.")

# ------------------------------------------------------------------ Gradnetz
topic("gradnetz")
image("Tippe auf den Punkt, der bei 0° Breite und 0° Länge liegt.", "karte_punkte", "a",
      "Bei 0° Breite und 0° Länge kreuzen sich Äquator und Nullmeridian. Der Punkt liegt im Golf von Guinea vor Afrika.")
image("Tippe auf den Punkt bei 60° N und 30° O.", "karte_punkte", "b",
      "60° nördlicher Breite und 30° östlicher Länge liegt in Russland, in der Nähe von Sankt Petersburg.",
      "Zuerst die Breite suchen: 60° N ist weit oben. Dann die Länge: 30° O liegt rechts vom Nullmeridian.")
image("Tippe auf den Punkt bei 30° S und 60° W.", "karte_punkte", "c",
      "30° südlicher Breite und 60° westlicher Länge liegt in Argentinien in Südamerika.",
      "S heißt Süden, also unterhalb des Äquators. W heißt Westen, also links vom Nullmeridian.")
image("Tippe auf den Punkt bei 30° N und 90° O.", "karte_punkte", "d",
      "30° N und 90° O liegt in Asien, im Hochland von Tibet in China.")
image("Tippe auf den Punkt bei 30° N und 120° W.", "karte_punkte", "e",
      "30° N und 120° W liegt im Pazifik vor der Westküste Nordamerikas.")
image("Tippe auf den Punkt bei 30° S und 150° O.", "karte_punkte", "f",
      "30° S und 150° O liegt im Osten Australiens.")
image("Tippe auf den Äquator.", "karte_linien", "aequator",
      "Der Äquator ist der längste Breitenkreis (0°). Er teilt die Erde in Nord- und Südhalbkugel.")
image("Tippe auf den Nullmeridian.", "karte_linien", "nullmeridian",
      "Der Nullmeridian (0° Länge) verläuft durch Greenwich in London. Er teilt die Erde in West- und Osthalbkugel.")
image("Tippe auf den nördlichen Wendekreis.", "karte_linien", "wendekreis_nord",
      "Der nördliche Wendekreis liegt bei etwa 23,5° N. Dort steht die Sonne am 21. Juni mittags senkrecht.")
image("Tippe auf den südlichen Polarkreis.", "karte_linien", "polarkreis_sued",
      "Der südliche Polarkreis liegt bei etwa 66,5° S. Südlich davon gibt es Polartag und Polarnacht.")
mc("Wie viele Breitengrade liegen zwischen dem Äquator und dem Nordpol?", ["45", "90", "180", "360"], 1,
   "Vom Äquator (0°) bis zum Nordpol sind es 90 Breitengrade. Der Nordpol liegt also bei 90° N.")
mc("Erfurt liegt ungefähr bei …", ["51° N, 11° O", "11° N, 51° O", "51° S, 11° W", "30° N, 10° O"], 0,
   "Erfurt liegt bei etwa 51° nördlicher Breite und 11° östlicher Länge. Man nennt zuerst die Breite, dann die Länge.")
tf("Breitenkreise verlaufen parallel zum Äquator.", True,
   "Richtig. Breitenkreise sind Kreise parallel zum Äquator. Sie werden zu den Polen hin immer kleiner.")
cloze("Längenhalbkreise (Meridiane) verbinden den ___ mit dem ___.", [["Nordpol"], ["Südpol"]],
      "Alle Meridiane laufen vom Nordpol zum Südpol und sind gleich lang.")

# ------------------------------------------------------------------ Schalenbau und Plattentektonik
topic("erdaufbau")
image("Tippe auf den Erdmantel.", "erde_schalen", "erdmantel",
      "Der Erdmantel ist die dickste Schale. Er reicht bis in etwa 2900 km Tiefe. Sein Gestein ist heiß und fließt sehr langsam.")
image("Tippe auf die Erdkruste.", "erde_schalen", "erdkruste",
      "Die Erdkruste ist die dünne äußerste Schale, auf der wir leben.")
image("Tippe auf den inneren Kern.", "erde_schalen", "innerer_kern",
      "Der innere Kern ist trotz über 5000 °C fest, weil der Druck dort riesig ist.")
image("Tippe auf die Schale aus flüssigem Metall (vor allem Eisen und Nickel).", "erde_schalen", "aeusserer_kern",
      "Der äußere Kern ist flüssig. Seine Strömungen erzeugen das Magnetfeld der Erde.")
order("Ordne die Schalen der Erde von außen nach innen.",
      ["Erdkruste", "Erdmantel", "äußerer Kern", "innerer Kern"],
      "Von außen nach innen: Kruste, Mantel, äußerer (flüssiger) Kern und innerer (fester) Kern.")
mc("Wie dick ist die Erdkruste unter den Kontinenten ungefähr?",
   ["etwa 5 bis 10 km", "etwa 30 bis 70 km", "etwa 500 km", "etwa 2900 km"], 1,
   "Unter den Kontinenten ist die Kruste etwa 30 bis 70 km dick, unter den Ozeanen nur etwa 5 bis 10 km.")
image("Tippe auf das Bild, auf dem zwei Platten auseinanderdriften.", "plattengrenzen", "a",
      "Wo Platten auseinanderdriften, steigt Magma auf und bildet neuen Meeresboden, zum Beispiel am Mittelatlantischen Rücken.")
image("Tippe auf das Bild, auf dem eine Platte unter die andere abtaucht.", "plattengrenzen", "b",
      "Die schwerere ozeanische Platte taucht unter die leichtere Kontinentalplatte ab (Subduktion). Dabei entstehen Tiefseegräben, Gebirge und Vulkane.")
image("Tippe auf das Bild, auf dem zwei Platten aneinander vorbeigleiten.", "plattengrenzen", "c",
      "Platten, die aneinander vorbeigleiten, verhaken sich. Lösen sie sich ruckartig, bebt die Erde, zum Beispiel am San-Andreas-Graben.")
mc("Was treibt die Bewegung der Erdplatten an?",
   ["Strömungen im heißen Erdmantel", "Ebbe und Flut", "der Wind", "die Drehung des Mondes"], 0,
   "Im Erdmantel steigt heißes Gestein langsam auf und kühleres sinkt ab. Diese Strömungen bewegen die Platten.")
match("Ordne jeder Plattenbewegung ein Beispiel zu.",
      [["Platten driften auseinander", "Mittelatlantischer Rücken"],
       ["Ozeanische Platte taucht unter Kontinent ab", "Anden in Südamerika"],
       ["Platten gleiten aneinander vorbei", "San-Andreas-Graben in Kalifornien"],
       ["Zwei Kontinente stoßen zusammen", "Himalaya"]],
      "Am Mittelatlantischen Rücken entsteht neuer Meeresboden. Die Anden und der Himalaya sind durch Gebirgsbildung an Plattengrenzen entstanden.")
tf("Die Kontinente bewegen sich jedes Jahr um wenige Zentimeter.", True,
   "Richtig. Die Platten bewegen sich etwa so schnell, wie deine Fingernägel wachsen, also wenige Zentimeter im Jahr.")
mc("Wie heißt der Urkontinent, in dem vor etwa 250 Millionen Jahren alle Kontinente vereint waren?",
   ["Pangäa", "Atlantis", "Eurasien", "Gondwana-Insel"], 0,
   "Pangäa war ein riesiger Urkontinent. Er zerbrach, und die Teile drifteten zu den heutigen Kontinenten auseinander.")

# ------------------------------------------------------------------ Vulkane, Erdbeben, Tsunamis
topic("vulkane_erdbeben")
mc("Was gibt die Richterskala an?",
   ["die Stärke eines Erdbebens", "die Höhe eines Vulkans", "die Windgeschwindigkeit", "die Tiefe des Meeres"], 0,
   "Mit der Richterskala misst man die Stärke (Magnitude) eines Erdbebens. Jede Stufe mehr bedeutet etwa 32-mal so viel freigesetzte Energie.")
mc("Was ist ein Tsunami?",
   ["eine Riesenwelle, meist durch ein Seebeben ausgelöst", "ein tropischer Wirbelsturm",
    "ein Vulkan unter Wasser", "eine Springflut bei Vollmond"], 0,
   "Ein Seebeben hebt oder senkt den Meeresboden. Das bewegt die ganze Wassersäule, und eine sehr schnelle Welle entsteht.")
mc("Wo gibt es besonders viele Vulkane und Erdbeben?",
   ["rund um den Pazifik", "mitten in Australien", "in Norddeutschland", "in der Sahara"], 0,
   "Rund um den Pazifik liegen viele Plattengrenzen. Man nennt diesen Gürtel den Pazifischen Feuerring.")
short("Wie heißt die Stelle an der Erdoberfläche, die direkt über dem Erdbebenherd liegt?", ["Epizentrum"],
      "Der Herd liegt in der Tiefe (Hypozentrum). Darüber an der Oberfläche liegt das Epizentrum, wo das Beben meist am stärksten ist.",
      "Das Wort beginnt mit „Epi…“.")
order("Bring die Entstehung eines Tsunamis in die richtige Reihenfolge.",
      ["Ein Seebeben verschiebt den Meeresboden.", "Das Wasser darüber wird angehoben.",
       "Wellen breiten sich sehr schnell über den Ozean aus.", "Vor der Küste werden die Wellen langsamer und viel höher.",
       "Die Welle überflutet die Küste."],
      "Auf dem offenen Meer ist ein Tsunami kaum zu sehen. Erst im flachen Wasser türmt er sich auf.")
multi("Welche dieser Vulkane liegen in Europa?", ["Ätna", "Vesuv", "Stromboli", "Fuji", "Kilimandscharo"], [0, 1, 2],
      "Ätna, Vesuv und Stromboli liegen in Italien. Der Fuji liegt in Japan, der Kilimandscharo in Tansania (Afrika).")
mc("Was ist der Unterschied zwischen Magma und Lava?",
   ["Magma ist geschmolzenes Gestein im Erdinneren, Lava ist es an der Oberfläche.",
    "Lava ist kälter als Eis.", "Magma ist Wasser, Lava ist Gestein.", "Es gibt keinen Unterschied."], 0,
   "Solange das geschmolzene Gestein unter der Erde ist, heißt es Magma. Tritt es aus dem Vulkan aus, heißt es Lava.")
tf("Auch in Deutschland gab es früher aktive Vulkane, zum Beispiel in der Eifel.", True,
   "Richtig. Die Maare in der Eifel sind Vulkankrater. Der letzte Ausbruch dort war vor etwa 11 000 Jahren.")
free("Erkläre, warum viele Menschen trotz der Gefahr in der Nähe von Vulkanen leben.",
     "Vulkanische Böden sind sehr fruchtbar, deshalb gibt es dort gute Ernten. Vulkane locken Touristen an, und man kann Erdwärme nutzen. Außerdem ist es für viele ihre Heimat, und Ausbrüche sind selten.",
     ["fruchtbare Böden", "mindestens ein weiterer Grund (Tourismus, Erdwärme, Heimat, Rohstoffe)"])

# ------------------------------------------------------------------ Beleuchtungszonen und Klimafaktoren
topic("klima")
image("Tippe auf die Tropen, die Zone zwischen den beiden Wendekreisen.", "karte_zonen", "tropen",
      "In den Tropen steht die Sonne mindestens einmal im Jahr mittags senkrecht (Zenitstand). Es ist das ganze Jahr warm.")
image("Tippe auf die nördliche gemäßigte Zone, in der auch Deutschland liegt.", "karte_zonen", "gemaessigt_nord",
      "Die gemäßigte Zone liegt zwischen Wendekreis und Polarkreis. Typisch sind vier Jahreszeiten.")
image("Tippe auf die südliche Polarzone.", "karte_zonen", "polar_sued",
      "Die Polarzonen liegen jenseits der Polarkreise. Dort gibt es Polartag und Polarnacht.")
mc("Was bedeutet „Zenitstand der Sonne“?",
   ["Die Sonne steht mittags senkrecht über einem Ort.", "Die Sonne geht nicht unter.",
    "Die Sonne steht am tiefsten.", "Es ist Sonnenfinsternis."], 0,
   "Beim Zenitstand fallen die Sonnenstrahlen im Winkel von 90° ein. Das ist nur zwischen den Wendekreisen möglich.")
mc("Bei welcher Breite liegen die Wendekreise ungefähr?", ["0°", "23,5°", "45°", "66,5°"], 1,
   "Die Wendekreise liegen bei etwa 23,5° N und 23,5° S. Das kommt von der Schrägstellung der Erdachse.")
mc("Was sind Passate?",
   ["beständige Winde in den Tropen, die zum Äquator hin wehen", "kalte Winde am Nordpol",
    "Stürme über der Nordsee", "warme Meeresströmungen"], 0,
   "Passate wehen das ganze Jahr ziemlich gleichmäßig: auf der Nordhalbkugel aus Nordost, auf der Südhalbkugel aus Südost.")
mc("Was ist der Monsun?",
   ["ein Wind, der im Sommer und Winter seine Richtung wechselt",
    "ein Wind, der immer aus Westen weht", "ein Erdbeben in Asien", "eine Wüste in Indien"], 0,
   "Im Sommer bringt der Monsun feuchte Luft vom Meer und damit die Regenzeit. Im Winter weht er trocken vom Land aufs Meer.")
match("Ordne die Klimaart ihren Merkmalen zu.",
      [["Seeklima (maritim)", "milde Winter, kühle Sommer, Niederschlag das ganze Jahr"],
       ["Landklima (kontinental)", "kalte Winter, heiße Sommer, weniger Niederschlag"]],
      "Wasser speichert Wärme. Darum gleicht das Meer die Temperaturen aus. Je weiter weg vom Meer, desto größer die Unterschiede.")
multi("Welche Faktoren bestimmen das Klima eines Ortes?",
      ["Breitenlage", "Höhenlage", "Entfernung vom Meer", "Meeresströmungen", "Einwohnerzahl"], [0, 1, 2, 3],
      "Breitenlage, Höhe, Entfernung vom Meer und Meeresströmungen beeinflussen das Klima. Die Einwohnerzahl nicht.")
tf("Mit zunehmender Höhe wird es kälter, etwa um 0,6 °C je 100 Meter.", True,
   "Richtig. Deshalb liegt auf hohen Bergen auch in den Tropen Schnee, zum Beispiel auf dem Kilimandscharo.")
mc("Warum hat Nordwesteuropa mildere Winter als andere Gebiete auf gleicher Breite?",
   ["wegen des warmen Golfstroms", "wegen der vielen Berge", "weil dort mehr Menschen wohnen", "wegen der Polarnacht"], 0,
   "Der Golfstrom (Nordatlantikstrom) bringt warmes Wasser aus der Karibik nach Europa und wärmt die Luft.")

# ------------------------------------------------------------------ Klimadiagramme
topic("klimadiagramme")
mc("Wie hoch ist die Jahresmitteltemperatur in Erfurt?", ["0,9 °C", "8,6 °C", "17,7 °C", "544 °C"], 1,
   "Die Jahresmitteltemperatur steht oben im Kopf des Diagramms: 8,6 °C. 544 ist der Jahresniederschlag in mm.",
   img="klima_erfurt")
mc("In welchem Monat fällt in Erfurt am meisten Niederschlag?", ["Januar", "April", "Juni", "Oktober"], 2,
   "Die höchste blaue Säule steht beim Juni (72 mm). Im Sommer regnet es in Erfurt oft bei Gewittern.", img="klima_erfurt")
tf("In Erfurt ist kein Monat arid (trocken).", True,
   "Richtig. In jedem Monat liegt die Niederschlagssäule über der Temperaturkurve. Alle Monate sind humid.",
   "Ein Monat ist arid, wenn die blaue Säule unter der roten Kurve bleibt.", img="klima_erfurt")
mc("Wie liest man in diesem Klimadiagramm ab, ob ein Monat arid ist?",
   ["Die Niederschlagssäule bleibt unter der Temperaturkurve.", "Die Temperatur liegt unter 0 °C.",
    "Es fallen mehr als 100 mm.", "Die Säule ist rot."], 0,
   "Im Klimadiagramm entsprechen 10 °C genau 20 mm. Liegt die Säule unter der Kurve, verdunstet mehr Wasser als fällt.")
mc("Wie viele Monate sind in Kairo arid?", ["keiner", "3", "6", "alle 12"], 3,
   "In Kairo fällt im ganzen Jahr nur 24 mm Regen. In jedem Monat bleibt die Säule weit unter der Kurve: Wüstenklima.",
   img="klima_kairo")
mc("Welche Aussage passt zu Manaus?",
   ["Es ist das ganze Jahr heiß, und es regnet sehr viel.", "Es gibt einen kalten Winter mit Frost.",
    "Es regnet fast nie.", "Im Juli ist es am kältesten."], 0,
   "Manaus liegt fast am Äquator: Alle Monate haben 26 bis 28 °C, und es fallen über 2200 mm Regen.", img="klima_manaus")
mc("Wie groß ist in Jakutsk der Unterschied zwischen dem wärmsten und dem kältesten Monat?",
   ["etwa 8 °C", "etwa 20 °C", "etwa 58 °C", "etwa 100 °C"], 2,
   "Juli 19,5 °C, Januar −38,6 °C: Das sind etwa 58 °C Unterschied. So große Schwankungen zeigen extremes Landklima.",
   "Rechne vom kältesten Wert bis 0 und dann bis zum wärmsten Wert.", img="klima_jakutsk")
mc("Was zeigt das Klimadiagramm von Mumbai besonders deutlich?",
   ["sehr viel Regen von Juni bis September, sonst fast trocken", "Schnee im Winter",
    "gleich viel Regen in jedem Monat", "Temperaturen unter 10 °C"], 0,
   "Das ist der Sommermonsun: Feuchte Meeresluft bringt von Juni bis September riesige Regenmengen.", img="klima_mumbai")
mc("Wie viele humide Monate hat Kano?", ["2", "4", "7", "12"], 1,
   "Nur von Juni bis September liegt die Säule über der Kurve. Kano hat eine Regenzeit und eine lange Trockenzeit.",
   "Zähle die Monate, in denen die blaue Säule über die rote Kurve reicht.", img="klima_kano")
mc("Woran erkennt man, dass Brest am Atlantik Seeklima hat?",
   ["milde Winter und kühle Sommer, Niederschlag das ganze Jahr", "sehr kalte Winter",
    "kein Regen im Sommer", "Temperaturen über 30 °C"], 0,
   "Selbst im Januar hat Brest fast 7 °C, im August nur gut 16 °C. Das Meer gleicht die Temperaturen aus.", img="klima_brest")
mc("Wie kalt ist es in Moskau im kältesten Monat ungefähr?", ["etwa +7 °C", "etwa 0 °C", "etwa −7 °C", "etwa −38 °C"], 2,
   "Im Januar und Februar liegt die Kurve bei etwa −7 °C. Moskau hat Landklima mit kalten Wintern.", img="klima_moskau")

# ------------------------------------------------------------------ Klima- und Vegetationszonen
topic("vegetation")
match("Ordne jeder Vegetationszone ihr Merkmal zu.",
      [["Tropischer Regenwald", "immergrün, Stockwerkbau, sehr artenreich"],
       ["Savanne", "Gräser mit einzelnen Bäumen, Regen- und Trockenzeit"],
       ["Wüste", "kaum Pflanzen, sehr trocken"],
       ["Taiga", "Nadelwald, lange kalte Winter"],
       ["Tundra", "Moose, Flechten, Zwergsträucher"]],
      "Vom Äquator zu den Polen ändern sich Temperatur und Niederschlag, und damit auch die Pflanzenwelt.")
mc("Zu welcher Vegetationszone passt dieses Klimadiagramm?", ["Tropischer Regenwald", "Savanne", "Wüste", "Taiga"], 0,
   "Immer heiß und das ganze Jahr feucht: Das ist das Klima des tropischen Regenwalds am Amazonas.", img="klima_manaus")
mc("Zu welcher Vegetationszone passt dieses Klimadiagramm?", ["Tropischer Regenwald", "Savanne", "Wüste", "Tundra"], 1,
   "Heiß, mit einer Regenzeit im Sommer und einer langen Trockenzeit: typisch für die Savanne.", img="klima_kano")
mc("Zu welcher Vegetationszone passt dieses Klimadiagramm?", ["Laub- und Mischwald", "Savanne", "Wüste", "Taiga"], 2,
   "Fast kein Niederschlag und alle Monate arid: Das ist Wüste.", img="klima_kairo")
mc("Zu welcher Vegetationszone passt dieses Klimadiagramm?", ["Tropischer Regenwald", "Savanne", "Wüste", "Taiga"], 3,
   "Sehr kalte, lange Winter und ein kurzer warmer Sommer: Hier wächst borealer Nadelwald, die Taiga.", img="klima_jakutsk")
mc("Zu welcher Vegetationszone passt dieses Klimadiagramm?", ["Laub- und Mischwald", "Savanne", "Wüste", "Tundra"], 0,
   "Gemäßigte Temperaturen und Niederschlag in allen Monaten: In Deutschland wächst sommergrüner Laub- und Mischwald.",
   img="klima_erfurt")
tf("Im tropischen Regenwald gibt es einen Sommer und einen Winter.", False,
   "Falsch. Im Regenwald ist es jeden Tag ähnlich warm. Die Unterschiede zwischen Tag und Nacht sind größer als die im Jahr (Tageszeitenklima).")
mc("Warum ist der Boden im tropischen Regenwald nährstoffarm?",
   ["Die Nährstoffe stecken fast alle in den Pflanzen und werden schnell wieder aufgenommen.",
    "Es ist zu kalt für Pflanzen.", "Dort regnet es nie.", "Der Boden ist aus Eis."], 0,
   "Laub zersetzt sich in der Hitze sehr schnell, die Pflanzen nehmen die Nährstoffe sofort wieder auf. Der starke Regen wäscht den Rest aus.")
order("Ordne die Vegetationszonen vom Äquator nach Norden (über Afrika nach Europa).",
      ["Tropischer Regenwald", "Savanne", "Wüste", "Hartlaubvegetation am Mittelmeer", "Laub- und Mischwald", "Taiga", "Tundra"],
      "Vom Äquator nach Norden wird es erst trockener (bis zur Sahara), dann gemäßigt und schließlich immer kälter.")
short("Wie nennt man Boden, der auch im Sommer in der Tiefe gefroren bleibt?", ["Dauerfrostboden", "Permafrost", "Permafrostboden"],
      "Dauerfrostboden (Permafrost) gibt es in der Tundra und in Teilen der Taiga.", "Er bleibt „dauernd“ gefroren.")

# ------------------------------------------------------------------ Tourismus
topic("tourismus")
match("Ordne jeder Tourismusart ein Beispiel zu.",
      [["Event-Tourismus", "Reise zu einem großen Konzert oder Fußballturnier"],
       ["Ferntourismus", "Urlaub auf einer Insel in Südostasien"],
       ["Individualtourismus", "Rucksackreise, selbst geplant"],
       ["Massentourismus", "Pauschalurlaub in einer großen Hotelanlage"]],
      "Tourismusarten unterscheiden sich nach Ziel, Entfernung und danach, wie die Reise organisiert ist.")
mc("Was bedeutet nachhaltiger (sanfter) Tourismus?",
   ["Urlaub, der Natur und Einheimische möglichst wenig belastet", "möglichst viele Flugreisen",
    "Urlaub nur im Winter", "große Hotels direkt am Strand bauen"], 0,
   "Nachhaltiger Tourismus schont die Natur, nutzt Angebote der Einheimischen und lässt das Geld in der Region.")
multi("Welche negativen Folgen kann Massentourismus haben?",
      ["Wassermangel", "viel Müll und Abwasser", "zugebaute Küsten", "mehr Regenwald", "sauberere Strände"], [0, 1, 2],
      "Viele Gäste brauchen viel Wasser, erzeugen viel Müll, und für Hotels werden Küsten zugebaut.")
tf("Ein Freizeitpark ist ein Beispiel dafür, wie Erlebnisse künstlich inszeniert werden.", True,
   "Richtig. In Freizeitparks werden ganze Welten nachgebaut, etwa ein Dschungel oder eine Stadt.")
mc("Warum reisen heute viel mehr Menschen weit weg als vor 60 Jahren?",
   ["günstige Flüge, mehr Urlaub und höhere Einkommen", "weil es weniger Länder gibt",
    "weil Autos verboten wurden", "weil man nicht mehr arbeiten muss"], 0,
   "Flugzeuge, mehr bezahlter Urlaub und mehr Geld haben Fernreisen für viele möglich gemacht.")
image("Tippe auf Thailand, ein beliebtes Ziel für Fernreisen aus Europa.", "karte_suedostasien", "th",
      "Thailand liegt in Südostasien. Strände, Tempel und die warme Trockenzeit im europäischen Winter locken viele Gäste.")
image("Tippe auf Kenia, das für seine Safaris bekannt ist.", "karte_afrika", "ke",
      "Kenia liegt in Ostafrika am Äquator. In Nationalparks wie der Masai Mara beobachten Touristen Tiere der Savanne.")
image("Tippe auf Costa Rica, ein Vorbild für Ökotourismus. Du kannst die Karte vergrößern.", "karte_suedamerika", "cr",
      "Costa Rica liegt in Mittelamerika zwischen Nicaragua und Panama. Ein Viertel des Landes steht unter Naturschutz.")
mc("Was ist das Ziel von Ökotourismus, zum Beispiel in Costa Rica?",
   ["Natur schützen und Einheimischen ein Einkommen geben", "Regenwald für Hotels roden",
    "möglichst billige Pauschalreisen", "Tiere in Käfigen zeigen"], 0,
   "Touristen bezahlen dafür, die Natur zu erleben. Das Geld hilft, den Regenwald zu erhalten, und schafft Arbeitsplätze.")
free("Nenne je einen Vorteil und einen Nachteil, den Fernreisen für ein Urlaubsland haben können.",
     "Vorteil: Arbeitsplätze und Einnahmen für die Menschen im Land. Nachteil: Umweltbelastung, zum Beispiel Müll, Wasserverbrauch oder Abgase durch Flüge.",
     ["ein Vorteil (z. B. Arbeitsplätze, Geld)", "ein Nachteil (z. B. Umwelt, Wasser, Müll, Preise)"])

# ------------------------------------------------------------------ Landwirtschaft
topic("landwirtschaft")
mc("Was ist Brandrodung?",
   ["Wald wird abgebrannt, um Ackerland oder Weiden zu gewinnen", "ein Waldbrand durch Blitz",
    "Holz wird zum Heizen gesammelt", "Felder werden mit Feuer bewässert"], 0,
   "Die Asche düngt den Boden für kurze Zeit. Danach sind die Nährstoffe schnell aufgebraucht.")
mc("Was bedeutet „Shifting Cultivation“ (Wanderfeldbau)?",
   ["Eine Fläche wird wenige Jahre bebaut, dann zieht man weiter und der Wald wächst nach.",
    "Felder werden jedes Jahr mit dem Traktor umgegraben.", "Man pflanzt nur Bäume.", "Man baut auf Schiffen an."], 0,
   "Beim Wanderfeldbau bekommt der Boden lange Pausen. Das funktioniert nur, wenn wenige Menschen viel Fläche haben.")
mc("Was ist eine Plantage?",
   ["ein Großbetrieb mit nur einer Nutzpflanze, meist für den Export", "ein kleiner Gemüsegarten",
    "ein Wald ohne Menschen", "ein Markt für Obst"], 0,
   "Auf Plantagen wachsen zum Beispiel Bananen, Kaffee, Tee oder Ölpalmen in Monokultur.")
mc("Was versteht man unter Desertifikation?",
   ["die Ausbreitung wüstenähnlicher Gebiete, oft durch Übernutzung", "das Bewässern einer Wüste",
    "das Schmelzen von Gletschern", "der Bau von Städten in der Wüste"], 0,
   "Überweidung, Abholzung und Dürren zerstören die Pflanzendecke. Der Boden trocknet aus und verweht, wie in der Sahelzone.")
mc("Wie kommt es zur Versalzung von Böden?",
   ["Beim Bewässern verdunstet das Wasser in der Hitze, die Salze bleiben im Boden.",
    "Meerwasser regnet auf die Felder.", "Bauern streuen Salz als Dünger.", "Durch Frost im Winter."], 0,
   "In heißen, trockenen Gebieten verdunstet viel Wasser. Die gelösten Salze reichern sich an, bis kaum noch etwas wächst.")
mc("Was bedeutet Fair Trade?",
   ["Bauern bekommen faire Mindestpreise und bessere Arbeitsbedingungen", "Waren werden verschenkt",
    "nur Bio-Lebensmittel aus Deutschland", "Handel ohne Geld"], 0,
   "Fair gehandelte Produkte wie Kaffee, Kakao oder Bananen garantieren den Erzeugern einen Mindestpreis.")
mc("Was war die „Grüne Revolution“?",
   ["Ertragssteigerung ab den 1960er-Jahren durch neue Sorten, Dünger und Bewässerung",
    "ein Krieg um Wälder", "das Verbot von Traktoren", "eine Partei in Deutschland"], 0,
   "Mit Hochleistungssorten, Dünger, Pflanzenschutz und Bewässerung wuchsen die Ernten, vor allem in Asien. Nachteile: Kosten, Wasserverbrauch, Umweltschäden.")
match("Ordne die Begriffe richtig zu.",
      [["agronomische Trockengrenze", "zu wenig Niederschlag für Ackerbau ohne Bewässerung"],
       ["agronomische Kältegrenze", "zu kurze und zu kalte Wachstumszeit"],
       ["Bewässerungsfeldbau", "Ackerbau mit künstlicher Wasserzufuhr"]],
      "Jenseits der Trocken- oder Kältegrenze ist Ackerbau ohne Hilfsmittel nicht mehr möglich.")
image("Die Sahelzone liegt südlich der Sahara. Tippe auf Mali, ein Land in der Sahelzone.", "karte_afrika", "ml",
      "Mali liegt in Westafrika. Im Norden reicht es in die Sahara, im Süden liegt die Sahelzone.")
image("Tippe auf Brasilien, wo für Sojafelder und Rinderweiden viel Regenwald gerodet wird.", "karte_suedamerika", "br",
      "Brasilien ist das größte Land Südamerikas. Dort liegt der größte Teil des Amazonas-Regenwalds.")
image("Tippe auf Indonesien, wo für Ölpalmenplantagen viel Regenwald gerodet wird.", "karte_suedostasien", "id",
      "Indonesien besteht aus vielen Inseln, zum Beispiel Sumatra und Borneo. Es ist der größte Palmölproduzent der Welt.")
free("Erkläre, warum Brandrodung im Regenwald nur wenige Jahre gute Ernten bringt.",
     "Die Asche düngt den Boden nur kurz. Der Regenwaldboden ist nährstoffarm, und der starke Regen wäscht die Nährstoffe aus. Nach wenigen Jahren sinken die Erträge stark.",
     ["Asche düngt nur kurz", "Boden ist nährstoffarm oder wird ausgewaschen"])

# ------------------------------------------------------------------ Energie
topic("energie")
order("Bring die Entstehung von Kohle in die richtige Reihenfolge.",
      ["In Sumpfwäldern wachsen riesige Farne und Bäume.", "Abgestorbene Pflanzen versinken im Sumpf und werden zu Torf.",
       "Sand und Ton bedecken die Schichten, der Druck steigt.", "Aus Torf wird Braunkohle, später Steinkohle."],
      "Kohle entstand vor allem vor etwa 300 Millionen Jahren aus Pflanzen, unter Luftabschluss, Druck und Wärme.")
mc("Woraus ist Erdöl entstanden?",
   ["aus abgestorbenem Plankton am Meeresboden", "aus Vulkanlava", "aus Salzwasser", "aus Dinosaurierknochen"], 0,
   "Winzige Meereslebewesen sanken auf den Meeresboden. Unter Luftabschluss, Druck und Wärme wurde daraus über Millionen Jahre Erdöl.")
match("Ordne die Begriffe richtig zu.",
      [["Tagebau", "Abbau nahe der Oberfläche mit riesigen Baggern"],
       ["Untertagebau", "Abbau in Stollen tief unter der Erde"],
       ["Offshore-Förderung", "Förderung von Erdöl mit Bohrinseln im Meer"],
       ["Pipeline", "Rohrleitung für Öl oder Gas über weite Strecken"]],
      "Braunkohle wird in Deutschland im Tagebau gewonnen. Erdöl aus der Nordsee kommt von Bohrinseln.")
mc("Was bedeutet Rekultivierung?",
   ["Eine ehemalige Abbaufläche wird wieder nutzbar gemacht, zum Beispiel als See oder Wald.",
    "Man baut neue Kraftwerke.", "Man sucht nach neuer Kohle.", "Man pflanzt Getreide in der Wüste."], 0,
   "Aus alten Tagebauen südlich von Leipzig sind zum Beispiel Badeseen geworden.")
multi("Welche Energieträger sind erneuerbar?", ["Wind", "Sonne", "Wasserkraft", "Biomasse", "Erdgas", "Braunkohle"],
      [0, 1, 2, 3],
      "Wind, Sonne, Wasser und Biomasse wachsen nach oder sind immer wieder da. Erdgas und Kohle sind in Jahrmillionen entstanden und gehen zur Neige.")
tf("Seit einigen Jahren kommt in Deutschland mehr als die Hälfte des Stroms aus erneuerbaren Energien (Stand 2025).", True,
   "Richtig. Vor allem Wind und Sonne haben stark zugenommen. Im Jahr 2000 waren es noch weniger als ein Zehntel.")
mc("Was bedeutet Nachhaltigkeit?",
   ["nur so viel nutzen, dass auch spätere Generationen genug haben", "möglichst viel auf einmal verbrauchen",
    "nur teure Dinge kaufen", "alles aus dem Ausland holen"], 0,
   "Der Begriff kommt aus der Forstwirtschaft: Man fällt nur so viele Bäume, wie nachwachsen.")
mc("Wo wird in Mitteldeutschland noch Braunkohle im Tagebau gefördert?",
   ["südlich von Leipzig", "im Thüringer Wald", "auf Rügen", "im Harz"], 0,
   "Das Mitteldeutsche Braunkohlerevier liegt südlich von Leipzig, an der Grenze von Sachsen und Sachsen-Anhalt nahe Thüringen.")
mc("Welches Land gehört zu den größten Erdölförderern der Welt?", ["Saudi-Arabien", "Schweiz", "Island", "Österreich"], 0,
   "Zu den größten Förderländern gehören die USA, Saudi-Arabien und Russland.")
free("Nenne zwei Folgen, die die Erdölförderung für die Umwelt haben kann.",
     "Lecks an Pipelines und Bohrinseln verschmutzen Böden, Flüsse und Meere (z. B. im Nigerdelta). Beim Verbrennen entsteht CO₂, das den Klimawandel verstärkt. Für Förderanlagen werden Flächen zerstört.",
     ["Verschmutzung durch Öl (Boden, Wasser, Meer)", "eine weitere Folge (CO₂/Klima, Naturzerstörung)"])

# ------------------------------------------------------------------ Bevölkerung
topic("bevoelkerung")
image("Tippe auf das Diagramm eines Landes, dessen Bevölkerung schnell wächst.", "bevoelkerung_formen", "a",
      "Die Pyramide hat unten sehr viele Kinder und oben wenige alte Menschen. Die Bevölkerung wächst schnell.")
image("Tippe auf das Diagramm, das am besten zu Deutschland passt.", "bevoelkerung_formen", "c",
      "Deutschland hat die Urnenform: wenige Kinder, viele Menschen im mittleren und höheren Alter. Die Bevölkerung altert.",
      "In Deutschland werden weniger Kinder geboren, als Menschen sterben.")
image("Tippe auf das Diagramm einer Bevölkerung, die etwa gleich groß bleibt.", "bevoelkerung_formen", "b",
      "Die Glockenform zeigt etwa gleich viele Menschen in den jungen und mittleren Altersgruppen. Die Bevölkerung bleibt stabil.")
mc("Wie viele Menschen leben heute ungefähr auf der Erde?",
   ["etwa 800 Millionen", "etwa 2 Milliarden", "etwa 8 Milliarden", "etwa 80 Milliarden"], 2,
   "Seit 2022 leben über 8 Milliarden Menschen auf der Erde. Um 1950 waren es erst etwa 2,5 Milliarden.")
mc("Was gibt die Geburtenrate an?",
   ["die Zahl der Geburten je 1000 Einwohner in einem Jahr", "das Alter der Mütter",
    "die Zahl der Krankenhäuser", "wie viele Menschen ins Land ziehen"], 0,
   "Die Geburtenrate zählt die Lebendgeborenen je 1000 Einwohner und Jahr. Die Sterberate zählt die Todesfälle.")
cloze("Ist die Geburtenrate höher als die Sterberate, ___ die Bevölkerung. Ist sie niedriger, ___ die Bevölkerung.",
      [["wächst", "steigt", "nimmt zu"], ["schrumpft", "sinkt", "nimmt ab"]],
      "Der Unterschied zwischen Geburten und Sterbefällen heißt natürliche Bevölkerungsbewegung.")
multi("Welche Gründe können Menschen dazu bringen, ihre Heimat zu verlassen?",
      ["Krieg und Verfolgung", "keine Arbeit", "Dürre und Hunger", "gute Schulen in der Heimat"], [0, 1, 2],
      "Not, Gefahr und fehlende Zukunft treiben Menschen weg. Gute Schulen sind eher ein Grund zu bleiben oder irgendwo hinzuziehen.")
mc("Auf welchem Kontinent wächst die Bevölkerung zurzeit am schnellsten?", ["Europa", "Afrika", "Australien", "Nordamerika"], 1,
   "In vielen Ländern Afrikas bekommen Frauen im Durchschnitt noch vier oder mehr Kinder.")
image("Tippe auf das Land mit den meisten Einwohnern der Welt.", "karte_suedostasien", "in",
      "Seit 2023 hat Indien mehr Einwohner als China, über 1,4 Milliarden.")
mc("Welches Land hatte von 1980 bis 2015 eine Ein-Kind-Politik?", ["China", "Indien", "Brasilien", "Nigeria"], 0,
   "China wollte das Wachstum bremsen. Heute fehlen dort junge Menschen, und die Bevölkerung altert schnell.")
tf("In vielen Dörfern Thüringens schrumpft die Bevölkerung, weil junge Menschen wegziehen und wenige Kinder geboren werden.", True,
   "Richtig. Das nennt man Schrumpfung. Städte wie Erfurt, Jena oder Leipzig wachsen dagegen.")
mc("Was ist Migration?",
   ["Menschen ziehen dauerhaft an einen anderen Ort", "ein Urlaub am Meer", "die Zahl der Geburten", "eine Volkszählung"], 0,
   "Migration ist Wanderung, innerhalb eines Landes oder über Grenzen hinweg.")

# ------------------------------------------------------------------ Gesteine
topic("gesteine")
image("Tippe auf das Feld für Sedimentgestein.", "gesteinskreislauf", "sediment",
      "Sedimentgestein entsteht aus abgelagerten Teilchen (Verwitterung, Abtragung, Ablagerung), zum Beispiel Sandstein.",
      "Schau auf die Pfeile: Welches Feld entsteht durch Ablagerung?")
image("Tippe auf das Feld für Magma.", "gesteinskreislauf", "magma",
      "Magma ist geschmolzenes Gestein. Es entsteht, wenn Gestein in der Tiefe aufschmilzt.",
      "Welches Feld entsteht durch Aufschmelzen?")
image("Tippe auf das Feld für magmatisches Gestein.", "gesteinskreislauf", "magmatisch",
      "Magmatisches Gestein entsteht, wenn Magma abkühlt und erstarrt, zum Beispiel Granit oder Basalt.",
      "Welches Feld entsteht durch Abkühlung und Erstarrung?")
image("Tippe auf das Feld für metamorphes Gestein.", "gesteinskreislauf", "metamorph",
      "Metamorphes Gestein entsteht aus anderem Gestein durch hohen Druck und Hitze, zum Beispiel Marmor oder Schiefer.",
      "Welches Feld entsteht durch Druck und Hitze?")
match("Ordne jedes Gestein seiner Gruppe zu.",
      [["Granit", "magmatisches Gestein"], ["Sandstein", "Sedimentgestein"], ["Marmor", "metamorphes Gestein"]],
      "Granit ist erstarrtes Magma, Sandstein besteht aus verfestigtem Sand, Marmor ist umgewandelter Kalkstein.")
mc("Woraus entsteht Marmor?", ["aus Kalkstein", "aus Granit", "aus Sand", "aus Eis"], 0,
   "Wird Kalkstein großem Druck und Hitze ausgesetzt, wird er zu Marmor umgewandelt.")
mc("Was passiert bei der Frostsprengung?",
   ["Wasser gefriert in Rissen, dehnt sich aus und sprengt das Gestein", "Gestein schmilzt in der Sonne",
    "Wind schleift das Gestein glatt", "Säure löst das Gestein auf"], 0,
   "Eis braucht mehr Platz als Wasser. Das ist physikalische Verwitterung.")
mc("Was ist ein Beispiel für chemische Verwitterung?",
   ["Regenwasser mit Kohlensäure löst Kalkstein auf", "Frost sprengt Steine", "ein Fluss rollt Kiesel rund",
    "Wurzeln drücken Steine auseinander"], 0,
   "So entstehen Höhlen und Tropfsteine in Kalkgebieten. Frost und Wurzeln zählen zur physikalischen Verwitterung.")
tf("Schiefer aus dem Thüringer Schiefergebirge ist ein metamorphes Gestein.", True,
   "Richtig. Tonschiefer entstand aus Tonstein unter Druck. Er wurde früher viel für Dächer und Schiefertafeln abgebaut.")
mc("Vor wie vielen Jahren starben die Dinosaurier aus?",
   ["vor etwa 6600 Jahren", "vor etwa 66 Millionen Jahren", "vor etwa 4,6 Milliarden Jahren", "vor etwa 2000 Jahren"], 1,
   "Am Ende des Erdmittelalters vor etwa 66 Millionen Jahren starben die Dinosaurier aus, wahrscheinlich nach einem Meteoriteneinschlag.")
order("Ordne die Abschnitte der Erdgeschichte, den ältesten zuerst.",
      ["Erdfrühzeit (Präkambrium)", "Erdaltertum", "Erdmittelalter", "Erdneuzeit"],
      "Die geologische Zeittafel beginnt vor etwa 4,6 Milliarden Jahren. Wir leben in der Erdneuzeit.")

# ------------------------------------------------------------------ Eis, Wasser, Wind
topic("formung")
mc("Was ist eine Moräne?", ["von einem Gletscher abgelagerter Gesteinsschutt", "ein Gletschersee",
                             "ein Vulkankrater", "eine Sanddüne am Meer"], 0,
   "Gletscher schieben Schutt vor sich her und an den Seiten mit. Wenn das Eis schmilzt, bleibt der Schutt als Moräne liegen.")
mc("Was bedeutet Erosion?", ["Abtragung von Gestein und Boden durch Wasser, Eis oder Wind",
                              "Ablagerung von Sand", "Entstehung von Magma", "Bau eines Damms"], 0,
   "Erosion trägt Material ab. Wo es wieder liegen bleibt, spricht man von Ablagerung (Akkumulation).")
short("Wie heißt der Fachbegriff für Ablagerung?", ["Akkumulation"],
      "Akkumulation bedeutet Anhäufung, also Ablagerung von Material, zum Beispiel Sand im Flussdelta.", "Er beginnt mit „Akku…“.")
match("Ordne die Fachbegriffe zu.",
      [["glazial", "durch Gletscher und Eis"], ["fluvial", "durch fließendes Wasser"], ["äolisch", "durch Wind"]],
      "Glazial kommt von lateinisch glacies (Eis), fluvial von fluvius (Fluss), äolisch von Aiolos, dem Gott der Winde.")
multi("Welche Formen haben Gletscher geschaffen?", ["Moräne", "Trogtal (U-Tal)", "Findling", "Düne", "Kerbtal (V-Tal)"],
      [0, 1, 2],
      "Gletscher hobeln U-förmige Täler aus und hinterlassen Moränen und Findlinge. Dünen formt der Wind, V-Täler schneiden Flüsse ein.")
mc("Wodurch entstehen Dünen?", ["durch Wind", "durch Gletscher", "durch Vulkane", "durch Erdbeben"], 0,
   "Der Wind trägt Sand ab und häuft ihn wieder an. Das ist ein äolischer Vorgang, typisch für Wüsten und Küsten.")
tf("Im Eiszeitalter reichten Gletscher aus Skandinavien bis nach Norddeutschland.", True,
   "Richtig. Im Pleistozän bedeckte Eis aus Skandinavien weite Teile Norddeutschlands. Davon zeugen Findlinge und Seen.")
mc("Wo trägt ein Fluss in einer Kurve am stärksten ab?",
   ["an der Außenseite (Prallhang)", "an der Innenseite (Gleithang)", "genau in der Mitte", "nirgends"], 0,
   "An der Außenseite fließt das Wasser schneller und trägt ab. Innen ist es langsamer, dort lagert sich Sand ab.")
mc("Was ist ein Findling?", ["ein großer Stein, den Gletscher aus Skandinavien mitgebracht haben",
                             "ein verlorener Gegenstand", "ein Stein aus einem Vulkan", "ein Fossil"], 0,
   "Findlinge liegen oft einzeln in der Landschaft Norddeutschlands. Ihr Gestein stammt aus Skandinavien.")
mc("Was ist das Pleistozän?", ["das Eiszeitalter mit Kalt- und Warmzeiten", "ein Vulkan in Italien",
                                "die Zeit der Dinosaurier", "ein Gestein"], 0,
   "Das Pleistozän begann vor etwa 2,6 Millionen Jahren und endete vor etwa 11 700 Jahren.")

# ------------------------------------------------------------------ Regionen auf der Karte
topic("regionen")
image("Tippe auf Ägypten.", "karte_afrika", "eg", "Ägypten liegt im Nordosten Afrikas. Durch das Land fließt der Nil.")
image("Tippe auf das flächenmäßig größte Land Afrikas.", "karte_afrika", "dz",
      "Algerien ist das größte Land Afrikas. Der größte Teil gehört zur Sahara.", "Es liegt im Norden am Mittelmeer.")
image("Tippe auf das Land mit den meisten Einwohnern Afrikas.", "karte_afrika", "ng",
      "In Nigeria leben über 200 Millionen Menschen. Es liegt in Westafrika am Golf von Guinea.")
image("Tippe auf Madagaskar.", "karte_afrika", "mg", "Madagaskar ist die große Insel vor der Ostküste Afrikas.")
image("Tippe auf Südafrika.", "karte_afrika", "za", "Südafrika liegt an der Südspitze Afrikas zwischen Atlantik und Indischem Ozean.")
image("Tippe auf das Land im Kongobecken, in dem der zweitgrößte Regenwald der Erde liegt.", "karte_afrika", "cd",
      "Die Demokratische Republik Kongo liegt am Äquator in Zentralafrika. Der Fluss Kongo durchfließt den Regenwald.")
image("Tippe auf das lange, schmale Land an der Westküste Südamerikas.", "karte_suedamerika", "cl",
      "Chile ist über 4000 km lang, aber im Durchschnitt nur etwa 180 km breit. Im Norden liegt die Atacama-Wüste.")
image("Tippe auf Argentinien.", "karte_suedamerika", "ar", "Argentinien liegt im Süden Südamerikas östlich der Anden.")
image("Tippe auf Peru.", "karte_suedamerika", "pe", "Peru liegt an der Westküste Südamerikas. Durch das Land ziehen die Anden.")
image("Tippe auf Mexiko.", "karte_suedamerika", "mx", "Mexiko liegt südlich der USA und gehört zu Lateinamerika.")
image("Tippe auf Vietnam.", "karte_suedostasien", "vn", "Vietnam ist ein langes Land an der Ostküste Südostasiens. Dort wird viel Reis angebaut.")
image("Tippe auf den Inselstaat mit über 17 000 Inseln.", "karte_suedostasien", "id",
      "Indonesien ist der größte Inselstaat der Erde. Er liegt am Äquator zwischen Asien und Australien.")
image("Tippe auf die Philippinen.", "karte_suedostasien", "ph", "Die Philippinen sind ein Inselstaat im Westpazifik nördlich von Indonesien.")
image("Tippe auf China.", "karte_suedostasien", "cn", "China ist das größte Land Ostasiens und hat über 1,4 Milliarden Einwohner.")


def main(out):
    pack = {"subject": "geografie", "version": 1, "title": "Geografie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Geografie Gymnasium Thüringen 2012; Karten: Natural Earth (gemeinfrei)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
