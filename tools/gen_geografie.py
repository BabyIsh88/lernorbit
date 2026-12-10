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


def calc(q, answer, explain, hint=""):
    """0.1.38: Rechenaufgabe wie in Physik: answer wie „50 t“, die Zahl allein gilt auch."""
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
    {"id": "nachhaltigkeit", "name": "Nachhaltigkeit, Wald und Klimaschutz", "grade": "7/8"},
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


def more(tid):
    """Setzt ein Thema fort, die Nummern laufen weiter (alte Kennungen bleiben gleich)."""
    cur["topic"], cur["n"] = tid, sum(t["topic"] == tid for t in T)


# ================================================================== Erweiterung 0.1.9: mindestens 24 Aufgaben je Thema

# ------------------------------------------------------------------ Kontinente und Ozeane (+12)
more("kontinente_ozeane")
image("Tippe auf Nordamerika.", "karte_kontinente", "nordamerika",
      "Nordamerika liegt zwischen Atlantik und Pazifik. Dazu gehören Kanada, die USA und Mexiko.")
image("Tippe auf Asien.", "karte_kontinente", "asien", "Asien ist der größte Kontinent und liegt östlich von Europa.")
image("Tippe auf den Kontinent, auf dem die Sahara liegt.", "karte_kontinente", "afrika",
      "Die Sahara ist die größte Trockenwüste der Erde. Sie liegt im Norden Afrikas.")
image("Tippe auf den Kontinent, auf dem der Amazonas fließt.", "karte_kontinente", "suedamerika",
      "Der Amazonas ist der wasserreichste Fluss der Erde und fließt durch Südamerika.")
image("Tippe auf das Südpolarmeer.", "karte_ozeane", "suedpolarmeer", "Das Südpolarmeer umgibt die Antarktis.")
image("Tippe auf den Ozean zwischen Afrika und Australien.", "karte_ozeane", "indischer_ozean",
      "Der Indische Ozean liegt zwischen Afrika im Westen, Asien im Norden und Australien im Osten.")
mc("Welcher Kontinent ist der kleinste?", ["Australien", "Europa", "Antarktis", "Südamerika"], 0,
   "Australien ist mit rund 8,6 Millionen km² (mit Ozeanien) der kleinste Kontinent. Europa ist der zweitkleinste.")
mc("Welcher Ozean liegt zwischen Europa und Nordamerika?", ["Atlantischer Ozean", "Pazifischer Ozean", "Indischer Ozean", "Nordpolarmeer"], 0,
   "Der Atlantik trennt Europa und Afrika von Amerika.")
tf("Die Erde ist zu etwa zwei Dritteln von Wasser bedeckt.", True,
   "Richtig. Rund 71 % der Erdoberfläche sind von Wasser bedeckt. Deshalb heißt die Erde auch „Blauer Planet“.")
match("Ordne jedem Kontinent ein bekanntes Gebirge zu.",
      [["Europa", "Alpen"], ["Asien", "Himalaya"], ["Südamerika", "Anden"], ["Nordamerika", "Rocky Mountains"]],
      "Der Himalaya hat die höchsten Berge der Erde, die Anden sind das längste Gebirge über Wasser.")
mc("Welches Gebirge bildet einen Teil der Grenze zwischen Europa und Asien?", ["Ural", "Alpen", "Pyrenäen", "Karpaten"], 0,
   "Der Ural in Russland gilt als Grenze zwischen Europa und Asien.")
mc("Auf welchem Kontinent liegt der höchste Berg der Erde, der Mount Everest?", ["Asien", "Europa", "Afrika", "Südamerika"], 0,
   "Der Mount Everest im Himalaya ist 8849 m hoch. Er liegt an der Grenze zwischen Nepal und China.")

# ------------------------------------------------------------------ Europa (+12)
more("europa")
image("Tippe auf Österreich.", "karte_europa", "at", "Österreich liegt südöstlich von Deutschland. Hauptstadt: Wien.")
image("Tippe auf die Schweiz.", "karte_europa", "ch", "Die Schweiz liegt südlich von Deutschland in den Alpen. Hauptstadt: Bern.")
image("Tippe auf die Niederlande.", "karte_europa", "nl", "Die Niederlande liegen nordwestlich von Deutschland an der Nordsee. Hauptstadt: Amsterdam.")
image("Tippe auf Dänemark.", "karte_europa", "dk", "Dänemark ist der einzige nördliche Nachbar Deutschlands. Hauptstadt: Kopenhagen.")
image("Tippe auf das Vereinigte Königreich.", "karte_europa", "gb", "Das Vereinigte Königreich liegt auf den Britischen Inseln. Hauptstadt: London.")
image("Tippe auf Norwegen.", "karte_europa", "no", "Norwegen liegt im Westen Skandinaviens und hat viele Fjorde. Hauptstadt: Oslo.")
image("Tippe auf Portugal.", "karte_europa", "pt", "Portugal liegt im Westen der Iberischen Halbinsel. Hauptstadt: Lissabon.")
image("Tippe auf Ungarn.", "karte_europa", "hu", "Ungarn liegt in Mitteleuropa an der Donau. Hauptstadt: Budapest.")
image("Tippe auf das Land, das wie ein Stiefel aussieht.", "karte_europa", "it", "Italien hat die Form eines Stiefels. Hauptstadt: Rom.")
match("Ordne jedem Land seine Hauptstadt zu.",
      [["Österreich", "Wien"], ["Tschechien", "Prag"], ["Belgien", "Brüssel"], ["Schweden", "Stockholm"], ["Portugal", "Lissabon"]],
      "Hauptstädte gehören zum Grundwissen über Europa.")
mc("Welcher Fluss fließt durch Wien, Budapest und Belgrad?", ["Donau", "Rhein", "Elbe", "Oder"], 0,
   "Die Donau ist der zweitlängste Fluss Europas und fließt durch zehn Länder.")
multi("Welche Länder sind Nachbarländer Deutschlands?", ["Polen", "Frankreich", "Luxemburg", "Italien", "Ungarn"], [0, 1, 2],
      "Deutschland hat neun Nachbarn: Dänemark, Polen, Tschechien, Österreich, die Schweiz, Frankreich, Luxemburg, Belgien und die Niederlande.")

# ------------------------------------------------------------------ Gradnetz (+10)
more("gradnetz")
image("Tippe auf den nördlichen Polarkreis.", "karte_linien", "polarkreis_nord",
      "Der nördliche Polarkreis liegt bei etwa 66,5° N. Nördlich davon gibt es Polartag und Polarnacht.")
image("Tippe auf den südlichen Wendekreis.", "karte_linien", "wendekreis_sued", "Der südliche Wendekreis liegt bei etwa 23,5° S.")
mc("Welcher Breitenkreis ist der längste?", ["der Äquator", "der nördliche Polarkreis", "der nördliche Wendekreis", "alle sind gleich lang"], 0,
   "Der Äquator ist mit rund 40 000 km der längste Breitenkreis. Zu den Polen hin werden die Breitenkreise immer kürzer.")
mc("Wie viele Längengrade gibt es insgesamt?", ["360", "180", "90", "24"], 0,
   "Es gibt 180 westliche und 180 östliche Längengrade, zusammen 360 (0° und 180° zählen nur einmal).")
mc("Durch welche Stadt verläuft der Nullmeridian?", ["Greenwich bei London", "Paris", "Berlin", "Rom"], 0,
   "Der Nullmeridian verläuft durch die Sternwarte in Greenwich bei London.")
mc("Wie heißt die Breite des Äquators?", ["0°", "90°", "180°", "23,5°"], 0, "Der Äquator ist der Breitenkreis 0°. Die Pole liegen bei 90° N und 90° S.")
tf("Alle Längenhalbkreise sind gleich lang.", True,
   "Richtig. Alle Meridiane verbinden Nord- und Südpol und sind gleich lang. Die Breitenkreise werden zu den Polen hin kürzer.")
mc("Auf welcher Halbkugel liegt ein Ort bei 30° S?", ["Südhalbkugel", "Nordhalbkugel", "Westhalbkugel", "auf dem Äquator"], 0,
   "S steht für südliche Breite. Der Ort liegt südlich des Äquators.")
mc("In welche Richtung zählt man östliche Länge?", ["vom Nullmeridian nach Osten", "vom Äquator nach Norden", "vom Nordpol nach Süden",
   "vom Nullmeridian nach Westen"], 0, "Länge zählt man vom Nullmeridian nach Osten oder Westen bis 180°.")
cloze("Die Lage eines Ortes gibt man mit der geographischen ___ und der geographischen ___ an.",
      [["Breite", "Länge"], ["Länge", "Breite"]],
      "Breite (Nord/Süd vom Äquator) und Länge (Ost/West vom Nullmeridian) bilden zusammen die Koordinaten.")

# ------------------------------------------------------------------ Erdaufbau (+11)
more("erdaufbau")
mc("Wie heißt die Theorie, dass sich die Kontinente bewegen?", ["Plattentektonik", "Gesteinskreislauf", "Treibhauseffekt", "Erosion"], 0,
   "Die Plattentektonik erklärt, dass die Erdkruste aus Platten besteht, die sich bewegen. Alfred Wegener hatte 1912 die Idee der Kontinentaldrift.")
mc("Wer entwickelte 1912 die Idee der Kontinentalverschiebung?", ["Alfred Wegener", "Alexander von Humboldt", "Isaac Newton", "Charles Darwin"], 0,
   "Alfred Wegener fiel auf, dass die Küsten von Südamerika und Afrika zusammenpassen wie Puzzleteile.")
multi("Welche Hinweise sprechen dafür, dass Afrika und Südamerika einmal verbunden waren?",
      ["Die Küstenlinien passen zusammen.", "Es gibt gleiche Fossilien auf beiden Kontinenten.", "Gleiche Gesteine liegen sich gegenüber.",
       "Beide Kontinente haben gleich viele Einwohner."], [0, 1, 2],
      "Küstenform, Fossilien und Gesteine passen zusammen. Die Einwohnerzahl hat damit nichts zu tun.")
mc("Wie heißt das Gebirge, das mitten im Atlantik am Meeresboden verläuft?", ["Mittelatlantischer Rücken", "Ural", "Anden", "Alpen"], 0,
   "Am Mittelatlantischen Rücken driften die Platten auseinander. Dort steigt Magma auf und bildet neuen Meeresboden.")
mc("Was entsteht, wenn zwei Kontinentalplatten zusammenstoßen?", ["ein Faltengebirge", "ein Ozean", "eine Wüste", "ein Fluss"], 0,
   "Die Gesteinsschichten werden gestaucht und gefaltet. So entstanden zum Beispiel der Himalaya und die Alpen.")
tf("Island liegt auf dem Mittelatlantischen Rücken und wird jedes Jahr ein kleines Stück breiter.", True,
   "Richtig. Auf Island driften die Nordamerikanische und die Eurasische Platte um etwa 2 cm pro Jahr auseinander.")
mc("Wie heiß ist es ungefähr im Erdkern?", ["etwa 5000 bis 6000 °C", "etwa 100 °C", "etwa 500 °C", "etwa 50 000 °C"], 0,
   "Im Erdkern herrschen Temperaturen von etwa 5000 bis 6000 °C, ähnlich wie an der Sonnenoberfläche.")
mc("Wie heißt die feste äußere Schicht aus Erdkruste und oberstem Mantel?", ["Lithosphäre", "Atmosphäre", "Hydrosphäre", "Biosphäre"], 0,
   "Die Lithosphäre (Gesteinshülle) ist in Platten zerbrochen, die auf dem zähflüssigen Mantel gleiten.")
order("Ordne die Schalen der Erde von innen nach außen.", ["innerer Kern", "äußerer Kern", "Erdmantel", "Erdkruste"],
      "Innen ist der feste innere Kern, dann der flüssige äußere Kern, der Mantel und außen die dünne Kruste.")
tf("Die ozeanische Kruste ist dünner als die kontinentale Kruste.", True,
   "Richtig. Unter den Ozeanen ist die Kruste nur etwa 5 bis 10 km dick, unter den Kontinenten 30 bis 60 km.")
mc("Was passiert, wenn eine ozeanische Platte unter eine kontinentale Platte abtaucht?", ["Es entstehen Tiefseegräben, Vulkane und Erdbeben.",
   "Es entsteht ein neuer Ozean.", "Nichts.", "Der Meeresspiegel sinkt."], 0,
   "An dieser Subduktionszone schmilzt Gestein. Es bilden sich Tiefseegräben, Vulkane und Erdbeben, wie an der Westküste Südamerikas.")

# ------------------------------------------------------------------ Vulkane und Erdbeben (+15)
more("vulkane_erdbeben")
mc("Wie heißt die Stelle im Erdinneren, an der ein Erdbeben entsteht?", ["Hypozentrum (Erdbebenherd)", "Epizentrum", "Krater", "Magmakammer"], 0,
   "Das Hypozentrum liegt in der Tiefe. Das Epizentrum liegt genau darüber an der Oberfläche.")
mc("Womit misst man Erdbeben?", ["mit einem Seismographen", "mit einem Thermometer", "mit einem Barometer", "mit einem Kompass"], 0,
   "Ein Seismograph zeichnet die Erschütterungen auf. Daraus berechnet man die Stärke (Magnitude).")
mc("Wie heißt der Ring aus Vulkanen und Erdbebengebieten rund um den Pazifik?", ["Pazifischer Feuerring", "Äquatorgürtel",
   "Mittelatlantischer Rücken", "Alpengürtel"], 0, "Rund um den Pazifik tauchen Platten ab. Dort liegen etwa drei Viertel aller aktiven Vulkane.")
multi("Was gehört zum Aufbau eines Vulkans?", ["Magmakammer", "Schlot", "Krater", "Gletscherzunge"], [0, 1, 2],
      "Aus der Magmakammer steigt Magma durch den Schlot zum Krater auf.")
mc("Was ist ein Schichtvulkan?", ["ein Vulkan aus abwechselnden Schichten von Lava und Asche", "ein flacher Vulkan nur aus dünnflüssiger Lava",
   "ein Vulkan unter Wasser", "ein erloschener Krater mit See"], 0,
   "Schichtvulkane wie der Vesuv oder der Ätna sind steil und brechen oft explosiv aus.")
mc("Was ist ein Schildvulkan?", ["ein flacher, breiter Vulkan aus dünnflüssiger Lava", "ein steiler Vulkan mit Ascheschichten",
   "ein Vulkan in der Antarktis", "ein Geysir"], 0,
   "Schildvulkane wie auf Hawaii haben flache Hänge, weil die dünnflüssige Lava weit fließt.")
mc("Welcher Vulkan zerstörte im Jahr 79 n. Chr. die Stadt Pompeji?", ["Vesuv", "Ätna", "Stromboli", "Hekla"], 0,
   "Der Vesuv bei Neapel begrub Pompeji unter Asche. Die Stadt wurde erst Jahrhunderte später ausgegraben.")
tf("Vulkanische Böden sind oft besonders fruchtbar.", True,
   "Richtig. Verwitterte Lava und Asche enthalten viele Mineralstoffe. Deshalb wird an Vulkanen viel Landwirtschaft betrieben.")
mc("Was ist ein Geysir?", ["eine heiße Quelle, die regelmäßig Wasser in die Höhe schleudert", "ein erloschener Vulkan",
   "eine Erdbebenwelle", "ein Gletscher"], 0, "Geysire gibt es zum Beispiel auf Island. Unterirdisch erhitztes Wasser schießt als Fontäne heraus.")
multi("Wie kann man sich in erdbebengefährdeten Gebieten schützen?", ["erdbebensicher bauen", "Frühwarnsysteme nutzen",
      "Notfallübungen machen", "nur Hochhäuser aus Glas bauen"], [0, 1, 2],
      "Bewegliche Fundamente, Warnsysteme und Übungen retten Leben.")
mc("Was sollte man bei einem Erdbeben in einem Gebäude tun?", ["unter einem stabilen Tisch Schutz suchen", "sofort mit dem Aufzug fahren",
   "sich ans Fenster stellen", "auf das Dach klettern"], 0, "Unter einem stabilen Tisch ist man vor herabfallenden Teilen geschützt. Aufzüge können stecken bleiben.")
mc("Wo kommt es in Deutschland gelegentlich zu leichten Erdbeben?", ["im Oberrheingraben und im Vogtland", "auf Rügen", "auf Helgoland",
   "in Berlin besonders oft"], 0,
   "Im Oberrheingraben, in der Niederrheinischen Bucht und im Vogtland an der Grenze zu Sachsen gibt es immer wieder leichte Beben.")
tf("Lava, die an der Luft schnell abkühlt, wird zu magmatischem Gestein.", True,
   "Richtig. Ein Beispiel ist Basalt. Er entsteht aus schnell erkalteter Lava.")
mc("Was ist ein Tsunami-Frühwarnsystem?", ["Messgeräte im Meer, die Wellen erkennen und Alarm geben", "eine Mauer am Strand",
   "eine Wettervorhersage", "ein Erdbebenmuseum"], 0,
   "Bojen und Drucksensoren am Meeresboden melden ungewöhnliche Wellen. So bleibt Zeit, Küsten zu räumen.")
order("Bring den Ausbruch eines Vulkans in die richtige Reihenfolge.",
      ["Magma sammelt sich in der Magmakammer", "der Druck steigt", "Magma steigt durch den Schlot auf", "Lava und Asche treten aus dem Krater aus"],
      "Steigt der Druck in der Magmakammer zu stark, bricht der Vulkan aus.")

# ------------------------------------------------------------------ Klima (+13)
more("klima")
image("Tippe auf die südliche gemäßigte Zone.", "karte_zonen", "gemaessigt_sued", "Sie liegt zwischen dem südlichen Wendekreis und dem südlichen Polarkreis.")
image("Tippe auf die nördliche Polarzone.", "karte_zonen", "polar_nord", "Die Polarzone liegt nördlich des Polarkreises. Dort ist es das ganze Jahr kalt.")
mc("Warum ist es am Äquator wärmer als an den Polen?", ["Die Sonnenstrahlen treffen steiler auf.", "Der Äquator ist näher an der Sonne.",
   "Am Äquator gibt es mehr Vulkane.", "Am Äquator ist die Luft dünner."], 0,
   "Steil einfallende Strahlen verteilen ihre Energie auf eine kleinere Fläche. An den Polen treffen sie flach auf.")
mc("Was ist der Unterschied zwischen Wetter und Klima?", ["Wetter ist der aktuelle Zustand, Klima der Durchschnitt über viele Jahre.",
   "Es gibt keinen Unterschied.", "Klima ändert sich jede Stunde.", "Wetter gibt es nur im Sommer."], 0,
   "Das Klima beschreibt das typische Wetter eines Ortes über mindestens 30 Jahre.")
mc("Was ist Seeklima (ozeanisches Klima)?", ["milde Winter, kühle Sommer, Niederschlag das ganze Jahr", "heiße Sommer und sehr kalte Winter",
   "das ganze Jahr trocken", "nur Regen im Sommer"], 0, "Das Meer gleicht die Temperaturen aus. Brest in Frankreich ist ein Beispiel.")
mc("Was ist Landklima (kontinentales Klima)?", ["heiße Sommer, kalte Winter, eher wenig Niederschlag", "milde Winter und kühle Sommer",
   "das ganze Jahr gleich warm", "das ganze Jahr Regen"], 0,
   "Weit weg vom Meer schwanken die Temperaturen stark. Jakutsk in Sibirien ist ein Extrembeispiel.")
tf("Je weiter ein Ort vom Meer entfernt ist, desto größer sind meist die Temperaturunterschiede im Jahr.", True,
   "Richtig. Das Wasser speichert Wärme und gleicht aus. Im Landesinneren fehlt dieser Ausgleich.")
mc("Wie heißt der warme Meeresstrom, der Westeuropa mildes Klima bringt?", ["Golfstrom", "Humboldtstrom", "Kanarenstrom", "Labradorstrom"], 0,
   "Der Golfstrom und seine Fortsetzung, der Nordatlantikstrom, bringen warmes Wasser aus der Karibik nach Europa.")
mc("Wann steht die Sonne am nördlichen Wendekreis im Zenit?", ["am 21. Juni", "am 21. Dezember", "am 21. März", "nie"], 0,
   "Am 21. Juni (Sommeranfang auf der Nordhalbkugel) steht die Sonne mittags senkrecht über dem nördlichen Wendekreis.")
mc("Was ist der Polartag?", ["die Zeit, in der die Sonne 24 Stunden nicht untergeht", "der kälteste Tag des Jahres",
   "ein Feiertag in Norwegen", "die Zeit ohne Schnee"], 0, "Nördlich des Polarkreises geht die Sonne im Sommer zeitweise gar nicht unter.")
mc("Warum gibt es Jahreszeiten?", ["Die Erdachse ist geneigt.", "Die Erde ist im Sommer näher an der Sonne.", "Die Sonne wird im Sommer heißer.",
   "Der Mond verdeckt im Winter die Sonne."], 0,
   "Weil die Erdachse um 23,5° geneigt ist, bekommt im Lauf des Jahres mal die Nord-, mal die Südhalbkugel mehr Sonne.")
match("Ordne jede Beleuchtungszone ihrem Merkmal zu.", [["Tropen", "Sonne steht zweimal im Jahr im Zenit"],
      ["gemäßigte Zone", "deutliche Jahreszeiten"], ["Polarzone", "Polartag und Polarnacht"]],
      "Die Beleuchtungszonen ergeben sich aus dem Einfallswinkel der Sonnenstrahlen.")
tf("In Deutschland herrscht gemäßigtes Klima im Übergang vom See- zum Landklima.", True,
   "Richtig. Im Westen ist es eher ozeanisch, nach Osten wird es kontinentaler.")

# ------------------------------------------------------------------ Klimadiagramme (+13)
more("klimadiagramme")
mc("Wie viel Niederschlag fällt in Erfurt im Jahr?", ["544 mm", "8,6 mm", "72 mm", "2282 mm"], 0,
   "Die Jahressumme steht oben im Diagramm: 544 mm.", img="klima_erfurt")
mc("Wie hoch ist die Jahresmitteltemperatur in Manaus?", ["26,8 °C", "8,6 °C", "21,6 °C", "-8,8 °C"], 0,
   "Oben im Diagramm steht: Jahresmittel 26,8 °C. In Manaus ist es das ganze Jahr fast gleich warm.", img="klima_manaus")
mc("Wie viel Niederschlag fällt in Kairo im ganzen Jahr?", ["24 mm", "544 mm", "240 mm", "2400 mm"], 0,
   "Nur 24 mm im Jahr. Kairo liegt in der Wüste.", img="klima_kairo")
mc("In welchem Monat ist es in Kairo am wärmsten?", ["Juli und August", "Januar", "März", "Dezember"], 0,
   "Juli und August erreichen 27,6 °C. Kairo liegt auf der Nordhalbkugel.", img="klima_kairo")
mc("Wie viele Monate sind in Mumbai arid?", ["7", "0", "12", "3"], 0,
   "Von November bis Mai liegt die Niederschlagskurve unter der Temperaturkurve, das sind 7 aride Monate. Im Sommer bringt der Monsun sehr viel Regen.",
   img="klima_mumbai")
mc("Wie heiß ist es in Kano im wärmsten Monat?", ["31,0 °C", "21,6 °C", "26,5 °C", "40 °C"], 0,
   "Der April ist mit 31,0 °C am wärmsten, noch vor der Regenzeit.", img="klima_kano")
mc("Wie kalt ist es in Jakutsk im Januar?", ["-38,6 °C", "-6,5 °C", "0 °C", "-8,8 °C"], 0,
   "Jakutsk ist eine der kältesten Städte der Erde. -8,8 °C ist das Jahresmittel.", img="klima_jakutsk")
mc("Wann fällt in Brest am meisten Niederschlag?", ["im Winter", "im Sommer", "im Frühling", "das ganze Jahr gleich viel"], 0,
   "Im Dezember und Januar fallen 128 und 125 mm. Typisch für Seeklima: Niederschlagsmaximum im Winter.", img="klima_brest")
mc("Wie viele Monate liegen in Moskau unter 0 °C?", ["5", "2", "0", "8"], 0,
   "Januar, Februar, März, November und Dezember: fünf Monate mit Frost im Mittel.", img="klima_moskau")
tf("In Manaus gibt es einen kalten Winter.", False,
   "Falsch. Alle Monate liegen zwischen 26 und 28 °C. Es gibt keine thermischen Jahreszeiten.", img="klima_manaus")
mc("Was bedeutet humid?", ["feucht: mehr Niederschlag als Verdunstung", "trocken", "kalt", "windig"], 0,
   "Humid heißt feucht. Im Diagramm liegt die Niederschlagskurve über der Temperaturkurve.")
mc("Was zeigt die rote Linie in einem Klimadiagramm?", ["die Temperatur im Monatsmittel", "den Niederschlag", "die Sonnenstunden", "den Wind"], 0,
   "Die rote Kurve zeigt die Temperatur, die blauen Säulen oder die blaue Kurve den Niederschlag.")
mc("Welche Station hat den größten Jahresniederschlag?", ["Mumbai", "Erfurt", "Kairo", "Jakutsk"], 0,
   "Mumbai erhält durch den Monsun 2375 mm im Jahr, Erfurt nur 544 mm, Kairo 24 mm, Jakutsk 241 mm.")

# ------------------------------------------------------------------ Vegetationszonen (+14)
more("vegetation")
mc("In welcher Vegetationszone liegt Deutschland?", ["sommergrüner Laub- und Mischwald", "tropischer Regenwald", "Savanne", "Tundra"], 0,
   "In der gemäßigten Zone wächst von Natur aus Laub- und Mischwald, der im Herbst die Blätter abwirft.")
mc("Was wächst in der Tundra?", ["Moose, Flechten und Zwergsträucher", "hohe Laubbäume", "Palmen", "Kakteen"], 0,
   "In der Tundra ist der Sommer zu kurz und kalt für Bäume. Es wachsen nur niedrige Pflanzen.")
mc("Was ist die Taiga?", ["der Nadelwaldgürtel im Norden", "eine Wüste in Afrika", "ein Regenwald", "eine Graslandschaft in den Tropen"], 0,
   "Die Taiga (borealer Nadelwald) erstreckt sich über Skandinavien, Sibirien und Kanada.")
mc("Was ist typisch für die Savanne?", ["Grasland mit einzelnen Bäumen, Regen- und Trockenzeit", "dichter Wald das ganze Jahr",
   "Eis und Schnee", "Nadelwald"], 0, "Savannen liegen zwischen Regenwald und Wüste, zum Beispiel in Ostafrika.")
mc("Wie haben sich Kakteen an die Wüste angepasst?", ["Sie speichern Wasser und haben Dornen statt Blätter.", "Sie haben besonders große Blätter.",
   "Sie wachsen nur im Wasser.", "Sie werfen im Herbst die Blätter ab."], 0,
   "Dornen verringern die Verdunstung, der dicke Stamm speichert Wasser.")
mc("Wie viele Stockwerke hat der tropische Regenwald ungefähr?", ["etwa fünf", "eins", "zwei", "zwanzig"], 0,
   "Bodenschicht, Krautschicht, Strauchschicht, Baumschicht und die Urwaldriesen bilden die Stockwerke.")
tf("Der tropische Regenwald ist der artenreichste Lebensraum an Land.", True,
   "Richtig. Auf kleiner Fläche leben dort mehr Tier- und Pflanzenarten als irgendwo sonst an Land.")
mc("Warum werfen Laubbäume im Herbst die Blätter ab?", ["Damit sie im Winter nicht zu viel Wasser verlieren.", "Weil sie krank sind.",
   "Weil Tiere die Blätter fressen.", "Damit sie schneller wachsen."], 0,
   "Im Winter ist der Boden oft gefroren. Ohne Blätter verdunstet der Baum kaum Wasser.")
match("Ordne jeder Vegetationszone ein typisches Tier zu.", [["Tundra", "Rentier"], ["Taiga", "Elch"], ["Savanne", "Zebra"],
      ["tropischer Regenwald", "Faultier"]], "Tiere sind an ihre Vegetationszone angepasst.")
mc("Welche Vegetationszone liegt zwischen Savanne und Wüste?", ["Dornsavanne", "Taiga", "Tundra", "Laubwald"], 0,
   "Je weniger Regen fällt, desto spärlicher wird die Savanne: Feucht-, Trocken-, Dornsavanne, dann Halbwüste und Wüste.")
mc("Wie heißt die Vegetationszone rund um das Mittelmeer?", ["Hartlaubvegetation (Mittelmeervegetation)", "Taiga", "Tundra", "Regenwald"], 0,
   "Ölbaum und Korkeiche haben harte, ledrige Blätter, die im trockenen Sommer wenig Wasser verlieren.")
tf("Vegetationszonen hängen vor allem von Temperatur und Niederschlag ab.", True,
   "Richtig. Das Klima entscheidet, welche Pflanzen wachsen können.")
mc("Was bedeutet Höhenstufen der Vegetation?", ["Im Gebirge ändert sich die Vegetation mit der Höhe.", "Bäume wachsen immer höher.",
   "Pflanzen wachsen nur auf Bergen.", "In Tälern gibt es keine Pflanzen."], 0,
   "In den Alpen folgen von unten nach oben Laubwald, Nadelwald, Matten und Fels mit Eis, ähnlich wie vom Äquator zu den Polen.")
mc("Welche Vegetationszone passt zu einem Ort mit 9 Monaten Frost und kurzem, kühlem Sommer?", ["Tundra", "Savanne", "Regenwald", "Hartlaubwald"], 0,
   "Bei so kurzen, kühlen Sommern wachsen keine Bäume mehr. Das ist typisch für die Tundra.")

# ------------------------------------------------------------------ Tourismus (+14)
more("tourismus")
image("Tippe auf Spanien, eines der beliebtesten Urlaubsländer der Deutschen.", "karte_europa", "es",
      "Spanien mit den Balearen (Mallorca) und den Kanaren ist seit Jahrzehnten ein Ziel für Badeurlaub.")
image("Tippe auf Ägypten, das für Pyramiden und Badeurlaub am Roten Meer bekannt ist.", "karte_afrika", "eg",
      "Ägypten liegt im Nordosten Afrikas. Kulturreisen zu den Pyramiden verbinden viele mit Badeurlaub.")
image("Tippe auf die Malediven, eine Inselgruppe im Indischen Ozean.", "karte_suedostasien", "mv",
      "Die Malediven leben stark vom Tourismus. Durch den steigenden Meeresspiegel sind sie bedroht.")
mc("Was ist Massentourismus?", ["sehr viele Touristen am selben Ort zur selben Zeit", "eine Reise allein", "Urlaub auf dem Bauernhof",
   "eine Klassenfahrt"], 0, "Massentourismus bringt Geld, belastet aber Natur, Wasser und Einwohner.")
multi("Welche Vorteile kann Tourismus für ein Land haben?", ["Arbeitsplätze", "Einnahmen", "bessere Straßen und Flughäfen", "mehr Müll"], [0, 1, 2],
      "Tourismus schafft Arbeit und Einnahmen und verbessert die Infrastruktur. Mehr Müll ist ein Nachteil.")
mc("Warum ist eine Flugreise schlecht fürs Klima?", ["Flugzeuge stoßen viel Kohlenstoffdioxid aus.", "Flugzeuge sind zu laut.",
   "Flugzeuge machen Wolken.", "Flugzeuge sind teuer."], 0,
   "Pro Person und Kilometer verursacht ein Flug viel mehr CO₂ als eine Bahnreise.")
tf("Der Thüringer Wald ist ein Ziel für Wander- und Wintersporturlaub.", True,
   "Richtig. Der Rennsteig ist ein bekannter Wanderweg, Oberhof ein Wintersportort.")
mc("Welcher bekannte Wanderweg führt über den Kamm des Thüringer Waldes?", ["Rennsteig", "Jakobsweg", "Malerweg", "Harzer Hexenstieg"], 0,
   "Der Rennsteig ist etwa 170 km lang und einer der ältesten Fernwanderwege Deutschlands.")
mc("Was ist Städtetourismus?", ["Reisen, um Städte mit ihren Sehenswürdigkeiten zu erleben", "Urlaub nur am Strand",
   "Arbeit in einer Stadt", "Umzug in eine Stadt"], 0, "Beliebte Ziele sind Berlin, Paris, Rom oder in Thüringen Weimar und Erfurt.")
mc("Warum wird es in manchen Alpenorten schwieriger, Skitourismus anzubieten?", ["Durch den Klimawandel fällt weniger Schnee.",
   "Weil die Berge kleiner werden.", "Weil Skifahren verboten ist.", "Weil es zu viele Hotels gibt."], 0,
   "In tieferen Lagen fehlt zunehmend Schnee. Viele Orte nutzen Schneekanonen, die viel Wasser und Strom brauchen.")
match("Ordne jedem Urlaubsziel die passende Tourismusart zu.", [["Mallorca", "Badeurlaub"], ["Rom", "Städtereise"],
      ["Kenia-Safari", "Naturtourismus"], ["Alpen im Winter", "Wintersport"]], "Verschiedene Ziele ziehen verschiedene Touristen an.")
mc("Was kannst du selbst für nachhaltiges Reisen tun?", ["mit der Bahn statt mit dem Flugzeug reisen", "möglichst oft fliegen",
   "Müll am Strand lassen", "nur in großen Hotelketten wohnen"], 0,
   "Bahnfahren, regionale Angebote nutzen und Natur schonen macht Reisen nachhaltiger.")
tf("Tourismus kann auch zur Überlastung von Wasserreserven führen, zum Beispiel durch Pools und Golfplätze in trockenen Gebieten.", True,
   "Richtig. In Südspanien oder auf Inseln wird das Wasser im Sommer knapp.")
mc("Was bedeutet Saisonabhängigkeit im Tourismus?", ["Viele Gäste kommen nur zu bestimmten Jahreszeiten.", "Hotels sind immer voll.",
   "Touristen bleiben das ganze Jahr.", "Es gibt keine Ferien."], 0,
   "In der Nebensaison stehen Hotels oft leer, und viele Beschäftigte haben dann keine Arbeit.")

# ------------------------------------------------------------------ Landwirtschaft (+12)
more("landwirtschaft")
mc("Was ist Subsistenzwirtschaft?", ["Landwirtschaft vor allem für die eigene Familie", "Landwirtschaft nur für den Export",
   "Fischfang im Meer", "Anbau in Gewächshäusern"], 0,
   "Kleinbauern erzeugen, was sie selbst brauchen. Überschüsse verkaufen sie auf dem Markt.")
mc("Was ist Massentierhaltung?", ["sehr viele Tiere auf engem Raum", "Tiere, die frei auf der Weide leben", "ein Zoo", "ein Bio-Bauernhof"], 0,
   "Massentierhaltung erzeugt billiges Fleisch, steht aber wegen Tierwohl und Umweltbelastung in der Kritik.")
mc("Was ist ökologischer Landbau?", ["Anbau ohne chemische Pflanzenschutzmittel und Kunstdünger", "Anbau nur von Getreide",
   "Anbau mit besonders viel Dünger", "Landwirtschaft nur im Gebirge"], 0,
   "Bio-Landwirte setzen auf natürliche Dünger, Fruchtwechsel und artgerechte Tierhaltung.")
multi("Welche Produkte stammen oft von Plantagen in den Tropen?", ["Kaffee", "Kakao", "Bananen", "Kartoffeln"], [0, 1, 2],
      "Kaffee, Kakao, Bananen, Tee und Palmöl kommen oft von Plantagen. Kartoffeln wachsen auch bei uns.")
mc("Was ist Bewässerungsfeldbau?", ["Anbau in trockenen Gebieten mit künstlicher Wasserzufuhr", "Anbau im Regenwald ohne Wasser",
   "Fischzucht", "Anbau auf dem Wasser"], 0, "Am Nil in Ägypten wird schon seit Jahrtausenden bewässert.")
tf("Für ein Kilogramm Rindfleisch braucht man viel mehr Fläche und Wasser als für ein Kilogramm Getreide.", True,
   "Richtig. Rinder fressen Futter, das auch auf Feldern wächst. Deshalb belastet Fleisch die Umwelt stärker.")
mc("Welche Getreideart wird in Thüringen am häufigsten angebaut?", ["Weizen", "Reis", "Mais für Popcorn", "Hirse"], 0,
   "Auf den fruchtbaren Böden des Thüringer Beckens wird vor allem Weizen angebaut, außerdem Gerste und Raps.")
mc("Was ist das Thüringer Becken?", ["ein fruchtbares Ackerbaugebiet in der Mitte Thüringens", "ein See", "ein Gebirge", "ein Stausee"], 0,
   "Das Thüringer Becken ist trocken und warm, hat fruchtbare Böden und ist eine Kornkammer Thüringens.")
mc("Warum ist Palmöl umstritten?", ["Für Plantagen wird Regenwald gerodet.", "Es schmeckt nicht.", "Es ist zu teuer.", "Es ist giftig."], 0,
   "In Indonesien und Malaysia wurden große Regenwaldflächen für Ölpalmen gerodet. Dabei verschwinden Lebensräume, zum Beispiel des Orang-Utans.")
match("Ordne jedes Produkt seinem Herkunftsgebiet zu.", [["Kakao", "Westafrika"], ["Reis", "Süd- und Ostasien"], ["Soja", "Brasilien"]],
      "Viele unserer Lebensmittel kommen aus fernen Ländern.")
mc("Was ist Hunger im Sinne der Geographie?", ["Menschen haben dauerhaft nicht genug zu essen.", "ein kurzes Hungergefühl vor dem Mittag",
   "eine Diät", "ein Fasttag"], 0, "Weltweit hungern Hunderte Millionen Menschen, vor allem in Afrika und Südasien.")
multi("Was sind Ursachen für Hunger?", ["Dürren und Missernten", "Kriege", "Armut", "zu viele Supermärkte"], [0, 1, 2],
      "Hunger hat oft mehrere Ursachen gleichzeitig: Natur, Konflikte und Armut.")

# ------------------------------------------------------------------ Energie (+14)
more("energie")
multi("Welche Energieträger sind fossil?", ["Braunkohle", "Erdöl", "Erdgas", "Wind", "Sonne"], [0, 1, 2],
      "Fossile Energieträger sind vor Millionen Jahren aus Pflanzen und Kleinstlebewesen entstanden. Sie sind endlich.")
mc("Welches Gas entsteht beim Verbrennen von Kohle, Öl und Gas und verstärkt den Treibhauseffekt?", ["Kohlenstoffdioxid", "Sauerstoff",
   "Stickstoff", "Helium"], 0, "CO₂ ist das wichtigste Treibhausgas, das der Mensch freisetzt.")
mc("Was ist ein Tagebau?", ["Abbau von Rohstoffen direkt von der Oberfläche in einer großen Grube", "Abbau in Stollen unter der Erde",
   "ein Kraftwerk", "ein Windpark"], 0, "Braunkohle liegt nah an der Oberfläche und wird im Tagebau mit großen Baggern abgebaut.")
mc("Woraus gewinnt eine Photovoltaikanlage Strom?", ["aus Sonnenlicht", "aus Wind", "aus Wasser", "aus Kohle"], 0,
   "Solarzellen wandeln Sonnenlicht direkt in elektrischen Strom um.")
mc("Was ist ein Nachteil von Windkraft?", ["Sie liefert nur Strom, wenn der Wind weht.", "Sie stößt viel CO₂ aus.", "Sie verbraucht Kohle.",
   "Sie macht das Grundwasser giftig."], 0, "Wind und Sonne schwanken. Deshalb braucht man Speicher und gut ausgebaute Stromnetze.")
tf("Erdöl wird nicht nur als Treibstoff, sondern auch für Kunststoffe verwendet.", True,
   "Richtig. Aus Erdöl werden Plastik, Farben, Medikamente und vieles mehr hergestellt.")
mc("Was bedeutet Energiewende?", ["Umstieg von fossilen und atomaren Energieträgern auf erneuerbare Energien", "mehr Kohlekraftwerke bauen",
   "Strom nur nachts nutzen", "Benzin billiger machen"], 0, "Deutschland will die Stromversorgung auf Wind, Sonne, Wasser und Biomasse umstellen.")
mc("Was ist ein Pumpspeicherkraftwerk?", ["ein Kraftwerk, das Wasser nach oben pumpt und bei Bedarf wieder Strom erzeugt", "ein Kohlekraftwerk",
   "ein Solarpark", "eine Tankstelle"], 0,
   "Bei Stromüberschuss wird Wasser bergauf gepumpt. Wird Strom gebraucht, fließt es durch Turbinen zurück. In Goldisthal in Thüringen steht eines der größten Deutschlands.")
mc("Wo steht eines der größten Pumpspeicherkraftwerke Deutschlands?", ["in Goldisthal in Thüringen", "in Hamburg", "auf Sylt", "in Köln"], 0,
   "Das Pumpspeicherwerk Goldisthal im Thüringer Schiefergebirge ging 2003 in Betrieb.")
mc("Was ist Biomasse als Energieträger?", ["Pflanzen und Abfälle, aus denen Energie gewonnen wird", "ein Gestein", "ein Gas aus dem All", "Uran"], 0,
   "Holz, Mais, Gülle und Bioabfälle können verbrannt oder zu Biogas vergoren werden.")
tf("Die Vorräte an Erdöl und Kohle sind unbegrenzt.", False,
   "Falsch. Fossile Energieträger sind in Millionen Jahren entstanden und werden viel schneller verbraucht, als sie sich neu bilden.")
match("Ordne jedem Kraftwerk seinen Energieträger zu.", [["Windrad", "Wind"], ["Solarpark", "Sonne"], ["Talsperre mit Turbine", "Wasser"],
      ["Biogasanlage", "Biomasse"]], "Das sind alles erneuerbare Energieträger.")
multi("Wie kannst du Energie sparen?", ["Licht ausschalten, wenn du den Raum verlässt", "Geräte nicht im Stand-by lassen",
      "Stoßlüften statt Kipplüften", "die Heizung bei offenem Fenster laufen lassen"], [0, 1, 2],
      "Kleine Gewohnheiten sparen Energie und Geld.")
mc("Was passiert mit einem Tagebau, wenn die Kohle abgebaut ist?", ["Er wird rekultiviert, oft entstehen Seen.", "Er bleibt für immer ein Loch.",
   "Er wird zu einem Vulkan.", "Er wird mit Kohle wieder aufgefüllt."], 0,
   "Viele ehemalige Tagebaue in Mitteldeutschland wurden geflutet, zum Beispiel im Leipziger Neuseenland.")

# ------------------------------------------------------------------ Bevölkerung (+12)
more("bevoelkerung")
image("Tippe auf Indien, das Land mit den meisten Einwohnern.", "karte_suedostasien", "in",
      "Indien hat China 2023 als bevölkerungsreichstes Land abgelöst. Beide haben über 1,4 Milliarden Einwohner.")
image("Tippe auf Nigeria, das Land mit den meisten Einwohnern Afrikas.", "karte_afrika", "ng",
      "Nigeria hat über 200 Millionen Einwohner und wächst schnell.")
mc("Was ist eine Bevölkerungspyramide?", ["ein Diagramm, das den Altersaufbau einer Bevölkerung zeigt", "ein Bauwerk in Ägypten",
   "eine Karte der Städte", "eine Tabelle der Geburten"], 0,
   "Links stehen die Männer, rechts die Frauen, unten die jungen und oben die alten Jahrgänge.")
mc("Was bedeutet Verstädterung?", ["Immer mehr Menschen ziehen in Städte.", "Städte werden kleiner.", "Dörfer werden zu Wäldern.",
   "Menschen ziehen aufs Land."], 0, "Heute lebt mehr als die Hälfte der Menschheit in Städten.")
mc("Was ist eine Megastadt?", ["eine Stadt mit mehr als 10 Millionen Einwohnern", "eine Hauptstadt", "eine sehr alte Stadt", "eine Stadt am Meer"], 0,
   "Beispiele sind Tokio, Delhi, Shanghai, São Paulo oder Lagos.")
mc("Was sind Push-Faktoren der Migration?", ["Gründe, die Menschen aus ihrer Heimat wegdrängen", "Gründe, die ein Zielland anziehend machen",
   "Reisekosten", "Sprachkurse"], 0, "Krieg, Armut oder Dürre sind Push-Faktoren. Arbeit und Sicherheit im Zielland sind Pull-Faktoren.")
mc("Was sind Pull-Faktoren der Migration?", ["Gründe, die ein Zielland anziehend machen", "Gründe, die Menschen vertreiben",
   "Naturkatastrophen", "Kriege"], 0, "Arbeitsplätze, Sicherheit, Bildung oder Familie im Zielland ziehen Menschen an.")
tf("In Deutschland werden mehr Menschen alt als früher, und es gibt weniger Kinder.", True,
   "Richtig. Das nennt man demographischen Wandel. Die Bevölkerungspyramide sieht eher aus wie eine Urne.")
mc("Was sind Slums?", ["arme, oft ungeplante Wohnviertel am Rand großer Städte", "Villenviertel", "Industriegebiete", "Parks"], 0,
   "In vielen Megastädten leben Menschen in einfachen Hütten ohne sauberes Wasser und Strom.")
mc("Was bedeutet Bevölkerungsdichte?", ["Zahl der Einwohner pro Quadratkilometer", "Zahl aller Einwohner eines Landes",
   "Zahl der Geburten im Jahr", "Größe eines Landes"], 0, "Deutschland hat etwa 235 Einwohner pro km², Russland nur etwa 9.")
multi("Welche Folgen hat ein schnelles Bevölkerungswachstum für ein armes Land?", ["Es braucht mehr Schulen.", "Es braucht mehr Nahrung.",
      "Es braucht mehr Arbeitsplätze.", "Es wird automatisch reicher."], [0, 1, 2],
      "Viele junge Menschen brauchen Bildung, Nahrung und Arbeit. Das ist eine große Herausforderung.")
mc("Was ist Binnenmigration?", ["Wanderung innerhalb eines Landes", "Auswanderung über das Meer", "Urlaub im Ausland", "Wanderung von Tieren"], 0,
   "Zum Beispiel ziehen junge Menschen aus ländlichen Gebieten Thüringens nach Leipzig oder Berlin.")

# ------------------------------------------------------------------ Gesteine (+13)
more("gesteine")
mc("Wie entsteht Sedimentgestein?", ["durch Ablagerung und Verfestigung von Schichten", "durch Abkühlung von Magma",
   "durch Druck und Hitze tief in der Erde", "durch Blitzschlag"], 0,
   "Sand, Ton und Kalkreste lagern sich in Schichten ab und werden über lange Zeit zu Gestein, zum Beispiel Sandstein.")
mc("Wie entsteht metamorphes Gestein?", ["Bestehendes Gestein wird durch Druck und Hitze umgewandelt.", "Lava kühlt ab.",
   "Sand wird vom Wind verweht.", "Pflanzen wachsen auf Fels."], 0, "So wird aus Kalkstein Marmor, aus Tonstein Schiefer.")
match("Ordne jedem Gestein seine Entstehung zu.", [["Granit", "magmatisch"], ["Sandstein", "Sediment"], ["Marmor", "metamorph"]],
      "Granit entsteht aus langsam abgekühltem Magma in der Tiefe.")
mc("Welches Gestein findet man häufig im Thüringer Becken und bei Jena an den Hängen der Saale?", ["Muschelkalk", "Granit", "Basalt", "Marmor"], 0,
   "Der Muschelkalk ist ein Sedimentgestein aus einem flachen Meer vor etwa 240 Millionen Jahren. Darin findet man viele Fossilien.")
mc("Was sind Fossilien?", ["Überreste oder Abdrücke von Lebewesen im Gestein", "besonders harte Steine", "Kristalle", "Vulkangestein"], 0,
   "Fossilien zeigen, welche Lebewesen früher gelebt haben, zum Beispiel Muscheln, Ammoniten oder Dinosaurier.")
mc("Was ist Verwitterung?", ["die Zerkleinerung und Zersetzung von Gestein an Ort und Stelle", "der Transport von Sand durch Flüsse",
   "die Entstehung von Vulkanen", "das Schmelzen von Gletschern"], 0, "Verwitterung zerkleinert Gestein. Erosion transportiert es dann ab.")
tf("Granit ist ein Gestein, das tief in der Erde langsam aus Magma erstarrt ist.", True,
   "Richtig. Weil es langsam abkühlte, konnten sich große Kristalle bilden: Quarz, Feldspat und Glimmer.")
mc("Wie alt ist die Erde ungefähr?", ["4,6 Milliarden Jahre", "6000 Jahre", "460 Millionen Jahre", "46 Milliarden Jahre"], 0,
   "Die Erde ist etwa 4,6 Milliarden Jahre alt.")
mc("Woraus besteht Kalkstein hauptsächlich?", ["aus Schalen und Skeletten von Meerestieren", "aus Lava", "aus Holz", "aus Salz"], 0,
   "Kalkstein entsteht oft in Meeren aus den Kalkschalen abgestorbener Tiere.")
order("Ordne die Schritte des Gesteinskreislaufs, beginnend mit Magma.",
      ["Magma kühlt ab zu magmatischem Gestein", "Gestein verwittert", "Teilchen werden abgelagert und zu Sedimentgestein",
       "Druck und Hitze machen daraus metamorphes Gestein"],
      "Der Gesteinskreislauf dauert Millionen Jahre und beginnt immer wieder von vorn.")
mc("Was passiert bei der Wurzelsprengung?", ["Pflanzenwurzeln wachsen in Spalten und sprengen das Gestein.", "Wasser gefriert in Spalten.",
   "Säure löst Kalk auf.", "Wind schleift Steine."], 0, "Wurzelsprengung ist eine Form der biologischen Verwitterung.")
tf("Tropfsteinhöhlen entstehen, weil Wasser Kalk löst und an anderer Stelle wieder ablagert.", True,
   "Richtig. Kohlensäurehaltiges Wasser löst Kalk. Tropft es in der Höhle von der Decke, lagert sich der Kalk langsam wieder ab.")
mc("Welches Erdzeitalter nennt man auch Zeitalter der Dinosaurier?", ["Erdmittelalter (Mesozoikum)", "Erdneuzeit", "Erdaltertum", "Erdurzeit"], 0,
   "Im Erdmittelalter (Trias, Jura, Kreide) lebten die Dinosaurier.")

# ------------------------------------------------------------------ Formung der Erde (+14)
more("formung")
mc("Was ist ein Mäander?", ["eine Flussschlinge", "ein Berg", "ein Wasserfall", "ein Gletscher"], 0,
   "In flachen Gebieten windet sich ein Fluss in Schlingen. Am Prallhang trägt er ab, am Gleithang lagert er ab.")
mc("Wo lagert ein Fluss Sand und Kies ab?", ["am Gleithang (Innenseite der Kurve)", "am Prallhang (Außenseite)", "am Wasserfall", "an der Quelle"], 0,
   "Am Gleithang fließt das Wasser langsam, deshalb sinkt Material ab.")
mc("Was ist ein Delta?", ["eine Flussmündung, die sich in viele Arme aufteilt", "ein Gebirge", "eine Wüste", "eine Quelle"], 0,
   "Der Fluss lagert an der Mündung so viel ab, dass sich Inseln und Arme bilden. Ein Beispiel ist das Nildelta.")
mc("Welches Tal hat ein Gletscher geformt?", ["Trogtal (U-Tal)", "Kerbtal (V-Tal)", "Canyon", "Klamm"], 0,
   "Gletscher schürfen breite Täler mit steilen Wänden aus. Flüsse schneiden dagegen V-förmige Kerbtäler.")
tf("Ein Fluss gräbt im Gebirge eher in die Tiefe, im Flachland eher in die Breite.", True,
   "Richtig. Im Gebirge fließt er schnell und erodiert in die Tiefe. Im Flachland pendelt er hin und her.")
mc("Wie entstehen Kliffs an Steilküsten?", ["Die Brandung untergräbt die Küste, bis sie abbricht.", "Durch Vulkane.", "Durch Gletscher.", "Durch Wind allein."], 0,
   "Die Wellen schlagen gegen den Fuß der Küste. Oben bricht das Gestein nach. Ein Beispiel sind die Kreidefelsen auf Rügen.")
mc("Was ist eine Wanderdüne?", ["eine Düne, die der Wind langsam weiterschiebt", "ein Gebirge aus Fels", "ein Fluss in der Wüste", "eine Oase"], 0,
   "Der Wind trägt Sand auf der flachen Seite hinauf und lässt ihn auf der steilen Seite hinunterrieseln.")
mc("Was ist ein Wadi?", ["ein meist trockenes Flusstal in der Wüste", "ein Gletscher", "ein Vulkan", "eine Insel"], 0,
   "Wadis führen nur nach seltenen Regenfällen Wasser, dann aber oft gefährliche Fluten.")
match("Ordne jede Kraft ihrer Wirkung zu.", [["Fluss", "Kerbtal und Delta"], ["Gletscher", "Trogtal und Moränen"], ["Wind", "Dünen"],
      ["Meer", "Kliff und Strand"]], "Wasser, Eis, Wind und Meer formen die Erdoberfläche.")
mc("Was ist ein Urstromtal?", ["ein breites Tal, durch das in der Eiszeit Schmelzwasser floss", "ein Tal mit Urwald", "ein Gletscher", "ein Vulkantal"], 0,
   "In Norddeutschland flossen Schmelzwasser vor dem Eisrand nach Westen. Heute nutzen Flüsse wie Elbe oder Spree Teile dieser Täler.")
tf("Die Ostsee ist durch die Gletscher der Eiszeit geformt worden.", True,
   "Richtig. Die Gletscher schürften das Becken aus. Nach der Eiszeit füllte es sich mit Wasser.")
mc("Was ist Abtragung?", ["das Wegtragen von Gestein durch Wasser, Eis oder Wind", "das Anpflanzen von Bäumen", "das Bauen von Häusern",
   "das Ausbrechen eines Vulkans"], 0, "Abtragung (Erosion) und Ablagerung (Akkumulation) formen die Landschaft.")
mc("Was ist ein Wasserfall?", ["eine Stelle, an der ein Fluss über eine Steilstufe fällt", "ein Regenschauer", "ein See", "eine Quelle"], 0,
   "Wasserfälle entstehen, wenn hartes Gestein auf weiches folgt und der Fluss das weiche schneller abträgt.")
order("Ordne die Abschnitte eines Flusses von der Quelle bis zur Mündung.", ["Oberlauf", "Mittellauf", "Unterlauf", "Mündung"],
      "Im Oberlauf ist der Fluss schnell und schmal, im Unterlauf langsam und breit.")

# ------------------------------------------------------------------ Regionen (+10)
more("regionen")
image("Tippe auf Kenia.", "karte_afrika", "ke", "Kenia liegt in Ostafrika am Äquator und am Indischen Ozean.")
image("Tippe auf Marokko.", "karte_afrika", "ma", "Marokko liegt im Nordwesten Afrikas, gegenüber von Spanien.")
image("Tippe auf Äthiopien.", "karte_afrika", "et", "Äthiopien liegt im Hochland Ostafrikas und hat über 120 Millionen Einwohner.")
image("Tippe auf Brasilien.", "karte_suedamerika", "br", "Brasilien ist das größte Land Südamerikas. Dort liegt der größte Teil des Amazonas-Regenwaldes.")
image("Tippe auf Kolumbien.", "karte_suedamerika", "co", "Kolumbien liegt im Nordwesten Südamerikas am Pazifik und an der Karibik.")
image("Tippe auf Kuba.", "karte_suedamerika", "cu", "Kuba ist die größte Insel der Karibik.")
image("Tippe auf Japan.", "karte_suedostasien", "jp", "Japan besteht aus vier Hauptinseln und vielen kleinen Inseln.")
image("Tippe auf Indien.", "karte_suedostasien", "in", "Indien liegt in Südasien zwischen Himalaya und Indischem Ozean.")
image("Tippe auf Thailand.", "karte_suedostasien", "th", "Thailand liegt in Südostasien. Hauptstadt ist Bangkok.")
image("Tippe auf Bolivien, ein Land ohne Zugang zum Meer.", "karte_suedamerika", "bo",
      "Bolivien liegt in den Anden und hat seit 1884 keinen Zugang zum Meer mehr.")

# ------------------------------------------------------------------ 0.1.38: Nachhaltigkeit, Wald und Klimaschutz (48)
topic("nachhaltigkeit")
mc("Was bedeutet „nachhaltig“?", ["so handeln, dass auch spätere Generationen noch gut leben können",
   "möglichst schnell möglichst viel verbrauchen", "nur an heute denken", "alles verbieten"], 0,
   "Nachhaltig heißt: heute nur so viel nutzen, dass für morgen genug bleibt.")
mc("Woher kommt der Begriff Nachhaltigkeit ursprünglich?", ["aus der Forstwirtschaft", "aus dem Fußball",
   "aus der Raumfahrt", "aus der Computertechnik"], 0,
   "Hans Carl von Carlowitz schrieb 1713: Man soll nur so viel Holz schlagen, wie nachwachsen kann.")
tf("Ein Wald wird nachhaltig genutzt, wenn nicht mehr Holz geschlagen wird, als nachwächst.", True,
   "Richtig. So bleibt der Wald dauerhaft erhalten.")
match("Ordne die drei Säulen der Nachhaltigkeit zu.", [["Ökologie", "Natur und Umwelt schützen"],
      ["Ökonomie", "wirtschaftlich gut auskommen"], ["Soziales", "gerecht und gut zusammenleben"]],
      "Nachhaltig ist etwas erst, wenn alle drei Bereiche beachtet werden.")
multi("Was leistet ein Wald für Mensch und Umwelt?", ["Er speichert Kohlenstoffdioxid (CO₂).", "Er bildet Sauerstoff.",
      "Er speichert Wasser und schützt vor Erosion.", "Er erhöht den Meeresspiegel."], [0, 1, 2],
      "Wälder sind Klimaschützer, Wasserspeicher und Lebensraum.")
mc("Wie nehmen Bäume CO₂ aus der Luft auf?", ["durch Fotosynthese in den Blättern", "über die Wurzeln aus dem Boden",
   "durch die Rinde nachts", "gar nicht"], 0, "Mit Licht, Wasser und CO₂ bauen sie Zucker und Holz auf und geben Sauerstoff ab.")
tf("Holz speichert Kohlenstoff, solange es nicht verbrannt wird oder verrottet.", True,
   "Richtig. Ein Holzhaus oder ein Holzmöbel hält den Kohlenstoff lange fest.")
mc("Was ist eine Monokultur im Wald?", ["ein Wald aus nur einer Baumart, oft gleich alt", "ein Wald mit vielen Baumarten",
   "ein einzelner Baum", "ein Wald ohne Tiere"], 0, "Viele Fichtenforste in Deutschland sind Monokulturen.")
mc("Warum sind Mischwälder widerstandsfähiger als Monokulturen?", ["Schädlinge und Stürme treffen nicht alle Bäume gleich stark.",
   "Mischwälder wachsen schneller.", "In Mischwäldern regnet es mehr.", "Mischwälder brauchen kein Wasser."], 0,
   "Fällt eine Baumart aus, bleiben die anderen stehen.")
mc("Welcher Schädling hat in den letzten Jahren in Thüringen und im Harz viele Fichten zerstört?", ["der Borkenkäfer",
   "der Maikäfer", "der Marienkäfer", "der Kartoffelkäfer"], 0,
   "Nach trockenen, heißen Sommern sind Fichten geschwächt, der Borkenkäfer vermehrt sich stark.")
mc("Warum leiden Fichten besonders unter heißen, trockenen Sommern?", ["Sie haben flache Wurzeln und brauchen viel Wasser.",
   "Sie mögen keine Sonne.", "Sie verlieren im Sommer die Nadeln.", "Sie wachsen nur im Wasser."], 0,
   "Flachwurzler kommen in Trockenzeiten nicht an tiefes Wasser.")
mc("Was bedeutet „Waldumbau“?", ["Fichtenforste nach und nach in klimastabile Mischwälder umwandeln",
   "Wälder abholzen und Häuser bauen", "Bäume anmalen", "Wälder einzäunen"], 0,
   "Man pflanzt z. B. Buchen, Eichen und Tannen dazu.")
mc("Was zeigt das FSC- oder PEFC-Siegel auf Holz und Papier?", ["dass das Holz aus nachhaltig bewirtschafteten Wäldern stammt",
   "dass das Holz besonders billig ist", "dass es aus dem Regenwald kommt", "dass es wasserfest ist"], 0,
   "Solche Siegel helfen beim nachhaltigen Einkaufen.")
mc("Woher stammen die meisten Weihnachtsbäume in Deutschland?", ["aus Plantagen (Weihnachtsbaumkulturen)",
   "aus dem Regenwald", "aus Naturschutzgebieten", "aus dem Meer"], 0,
   "Die meisten werden auf Feldern als Kultur angebaut, oft über 8 bis 12 Jahre.")
mc("Welche Baumart ist in Deutschland der beliebteste Weihnachtsbaum?", ["Nordmanntanne", "Eiche", "Birke", "Palme"], 0,
   "Die Nordmanntanne nadelt wenig und ist deshalb am beliebtesten.")
multi("Was macht einen Weihnachtsbaum nachhaltiger?", ["aus der Region statt mit langem Transport", "aus Bio-Anbau ohne Spritzmittel",
      "Bio-Siegel oder FSC-Siegel", "jedes Jahr ein Plastikbaum, der nach einem Jahr weggeworfen wird"], [0, 1, 2],
      "Kurze Wege und ohne Gift. Ein Plastikbaum lohnt sich erst nach vielen Jahren Nutzung.")
tf("Ein Plastik-Weihnachtsbaum ist immer umweltfreundlicher als ein echter Baum.", False,
   "Falsch. Ein Plastikbaum müsste viele Jahre (oft über 10) benutzt werden, damit er besser abschneidet.")
mc("Was passiert in vielen Orten nach Weihnachten mit den Bäumen?", ["Sie werden eingesammelt und kompostiert oder zu Energie verbrannt.",
   "Sie werden wieder eingepflanzt.", "Sie kommen in den Restmüll.", "Sie werden ins Meer geworfen."], 0,
   "So wird der Baum noch verwertet.")
mc("Was ist der ökologische Fußabdruck?", ["wie viel Fläche der Erde man für seinen Lebensstil braucht",
   "die Schuhgröße", "die Spur im Waldboden", "die Zahl der Bäume im Garten"], 0,
   "Er zeigt, wie viel Natur jemand verbraucht, z. B. für Essen, Wohnen und Verkehr.")
mc("Was bedeutet der „Erdüberlastungstag“?", ["den Tag, an dem die Menschheit alle Ressourcen verbraucht hat, die die Erde im Jahr erneuern kann",
   "einen Feiertag", "den kürzesten Tag des Jahres", "den Tag mit den meisten Erdbeben"], 0,
   "Er liegt inzwischen schon im Sommer. Danach leben wir auf Kosten der Zukunft.")
multi("Was ist im Alltag nachhaltig?", ["Fahrrad fahren oder Bus nehmen statt Auto", "regionale und saisonale Lebensmittel",
      "Dinge reparieren statt neu kaufen", "das Licht in leeren Räumen anlassen"], [0, 1, 2], "Kleine Dinge summieren sich.")
mc("Was bedeutet „saisonal“ beim Einkaufen?", ["Obst und Gemüse kaufen, das gerade bei uns geerntet wird",
   "nur im Sommer einkaufen", "nur Tiefkühlware kaufen", "nur exotische Früchte kaufen"], 0,
   "Erdbeeren im Juni statt im Dezember aus dem Flugzeug.")
mc("Welches Gas ist vor allem für den menschengemachten Klimawandel verantwortlich?", ["Kohlenstoffdioxid (CO₂)", "Sauerstoff",
   "Stickstoff", "Helium"], 0, "CO₂ entsteht vor allem beim Verbrennen von Kohle, Erdöl und Erdgas.")
mc("Was ist der Treibhauseffekt?", ["Gase in der Luft halten Wärme fest, die die Erde abstrahlt.", "Gewächshäuser heizen die Erde.",
   "Die Sonne wird heißer.", "Der Mond spiegelt Wärme zur Erde."], 0,
   "Ein natürlicher Treibhauseffekt ist lebenswichtig. Durch mehr CO₂ wird er verstärkt.")
tf("Ohne den natürlichen Treibhauseffekt wäre es auf der Erde viel kälter.", True,
   "Richtig. Die Durchschnittstemperatur läge bei etwa −18 °C statt etwa +15 °C.")
multi("Welche Folgen hat der Klimawandel?", ["mehr Hitze und Dürre", "Gletscher schmelzen", "der Meeresspiegel steigt",
      "die Erde dreht sich langsamer"], [0, 1, 2], "Auch Starkregen und Stürme werden häufiger.")
multi("Welche Energiequellen sind erneuerbar?", ["Windkraft", "Sonnenenergie", "Wasserkraft", "Erdöl", "Braunkohle"], [0, 1, 2],
      "Erneuerbare Energien stehen immer wieder zur Verfügung und setzen beim Betrieb kaum CO₂ frei. Erdöl und Kohle sind endlich.")
mc("Warum gilt Holz als nachwachsender Rohstoff?", ["Bäume wachsen wieder nach, wenn man nachpflanzt.", "Holz wächst im Lager weiter.",
   "Holz ist aus Plastik.", "Holz kommt aus Erdöl."], 0, "Wichtig ist, nicht mehr zu ernten, als nachwächst.")
mc("Was ist Abholzung des Regenwaldes vor allem eine Folge von?", ["Flächen für Rinderweiden, Soja- und Palmölplantagen",
   "zu viel Regen", "Vulkanausbrüchen", "Tourismus in der Antarktis"], 0,
   "Für Fleisch, Futter und Palmöl werden riesige Flächen gerodet.")
tf("Wenn Regenwald brennt, wird CO₂ freigesetzt.", True, "Richtig. Der gespeicherte Kohlenstoff geht dann in die Luft.")
mc("Was bedeutet „Recycling“?", ["Abfälle sammeln und daraus neue Rohstoffe oder Produkte machen", "Müll verbrennen",
   "Müll im Wald vergraben", "Fahrrad fahren"], 0, "Zum Beispiel wird aus Altpapier neues Papier.")
order("Ordne von „am nachhaltigsten“ bis „am wenigsten nachhaltig“.",
      ["Müll vermeiden", "wiederverwenden", "recyceln", "verbrennen", "deponieren"],
      "Am besten ist Abfall, der gar nicht erst entsteht.")
mc("Ein Baum braucht etwa 80 bis 100 Jahre, bis er als Bauholz geerntet wird. Was folgt daraus für die Forstwirtschaft?",
   ["Man muss sehr langfristig planen, über Generationen.", "Man kann jedes Jahr alles abholzen.", "Bäume sind unwichtig.",
    "Man pflanzt besser gar nicht nach."], 0, "Förster pflanzen heute für ihre Enkel.")
calc("Ein Hektar Wald bindet ungefähr 10 Tonnen CO₂ im Jahr. Wie viel CO₂ binden 5 Hektar in einem Jahr?", "50 t",
     "5 · 10 t = 50 t.", "Hektar mal Tonnen pro Hektar.")
calc("Ein Mensch in Deutschland verursacht etwa 10 Tonnen CO₂ im Jahr. Wie viel verursachen 4 Personen zusammen?", "40 t",
     "4 · 10 t = 40 t.")
calc("Ein Weihnachtsbaum wächst 10 Jahre auf der Plantage. Er wird mit 2 m Höhe geschlagen. Wie viele Zentimeter ist er im Durchschnitt pro Jahr gewachsen?", "20 cm",
     "2 m = 200 cm, 200 cm : 10 = 20 cm pro Jahr.")
mc("Was ist ein Naturschutzgebiet?", ["ein Gebiet, in dem Natur und seltene Arten besonders geschützt sind",
   "ein Gebiet für Industrie", "ein Freizeitpark", "ein Gebiet ohne Pflanzen"], 0,
   "Dort gelten strenge Regeln, z. B. Wege nicht verlassen.")
mc("Welcher Nationalpark liegt in Thüringen?", ["Nationalpark Hainich", "Nationalpark Wattenmeer", "Nationalpark Bayerischer Wald",
   "Nationalpark Jasmund"], 0, "Der Hainich ist bekannt für seine alten Buchenwälder und gehört zum UNESCO-Welterbe.")
tf("Im Nationalpark Hainich darf sich ein großer Teil des Waldes ohne Holzernte natürlich entwickeln.", True,
   "Richtig. „Natur Natur sein lassen“ ist dort das Ziel.")
mc("Was sind die „Ziele für nachhaltige Entwicklung“ (SDGs) der Vereinten Nationen?", ["17 weltweite Ziele, z. B. kein Hunger, Klimaschutz, Bildung",
   "17 Fußballregeln", "17 Länder der EU", "17 Naturschutzgebiete"], 0, "Alle Staaten haben sich 2015 darauf geeinigt.")
cloze("Wer nachhaltig handelt, verbraucht nur so viel, wie ___ kann. Wälder speichern ___, deshalb sind sie wichtig für den ___.",
      [["nachwachsen", "nachwächst", "sich erneuern"], ["CO2", "CO₂", "Kohlenstoffdioxid", "Kohlendioxid", "Kohlenstoff"],
       ["Klimaschutz", "Klima"]], "Nachhaltigkeit, CO₂-Speicher und Klimaschutz gehören zusammen.")
short("Wie heißt die Wirtschaft, die Wälder pflegt und Holz erntet?", ["Forstwirtschaft", "Forst"],
      "Förster und Försterinnen arbeiten in der Forstwirtschaft.")
short("Wie heißt das Gas, das Pflanzen bei der Fotosynthese abgeben?", ["Sauerstoff", "O2", "O₂"],
      "Pflanzen nehmen CO₂ auf und geben Sauerstoff ab.")
mc("Welche Verkehrsmittel verursachen pro Person und Kilometer am wenigsten CO₂?", ["Fahrrad und Zug", "Flugzeug",
   "Auto mit einer Person", "Kreuzfahrtschiff"], 0, "Zu Fuß und mit dem Rad entsteht gar kein CO₂ beim Fahren.")
mc("Was ist „virtuelles Wasser“?", ["das Wasser, das zur Herstellung eines Produkts verbraucht wurde", "Wasser im Computerspiel",
   "Regenwasser", "Wasser in Wolken"], 0, "Für ein Kilo Rindfleisch braucht man z. B. rund 15.000 Liter Wasser.")
mc("Was bedeutet „Kahlschlag“?", ["Alle Bäume einer Fläche werden auf einmal gefällt.", "Ein Baum verliert im Herbst die Blätter.",
   "Ein Förster schneidet einzelne Äste ab.", "Ein Wald wird neu gepflanzt."], 0,
   "Kahlschläge schaden Boden und Tieren. Nachhaltiger ist es, nur einzelne Bäume zu entnehmen.")
free("Nenne zwei Gründe, warum ein Mischwald besser mit dem Klimawandel zurechtkommt als ein Fichtenforst.",
     "Im Mischwald wachsen verschiedene Baumarten. Wenn Trockenheit oder Borkenkäfer eine Art schwächen, bleiben die anderen stehen. "
     "Laubbäume wie Buche und Eiche wurzeln tiefer und kommen besser an Wasser.",
     ["verschiedene Baumarten, Ausfall einer Art ist nicht so schlimm", "tiefere Wurzeln oder weniger Schädlinge genannt"])
free("Beschreibe in 2 bis 3 Sätzen, was deine Familie beim Weihnachtsbaum nachhaltig machen kann.",
     "Wir kaufen einen Baum aus der Region, am besten mit Bio-Siegel und ohne Spritzmittel. Nach Weihnachten geben wir ihn zur Sammlung, "
     "damit er kompostiert wird. Oder wir nehmen einen Baum im Topf, der danach wieder eingepflanzt wird.",
     ["regional oder Bio genannt", "Verwertung nach Weihnachten oder Topfbaum genannt"])


def main(out):
    pack = {"subject": "geografie", "version": 1, "title": "Geografie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Geografie Gymnasium Thüringen 2012; Karten: Natural Earth (gemeinfrei)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
