"""Erzeugt mathewelt/backend/mathewelt/packs/geografie.json (Geografie Gymnasium Thüringen, Klasse 5 bis 10).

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
    {"id": "usa_naturraum", "name": "USA: Naturraum und Naturgefahren", "grade": "9/10"},
    {"id": "amerika_bevoelkerung", "name": "Amerika: Bevölkerung, Migration und Städte", "grade": "9/10"},
    {"id": "amerika_wirtschaft", "name": "Amerika: Wirtschaft und Handel (BIP, BNE, Export, Import)", "grade": "9/10"},
    {"id": "ressourcen_konflikte", "name": "Nord- und Zentralasien, Australien: Ressourcen und Konflikte", "grade": "9/10"},
    {"id": "aralsee", "name": "Aralsee-Syndrom und Wassernutzung", "grade": "9/10"},
    {"id": "boden", "name": "Böden: Bodenbildung und Bodentypen", "grade": "9/10"},
    {"id": "wetter", "name": "Wetter und Wetterkarten", "grade": "9/10"},
    {"id": "landschaft", "name": "Landschaft, Geoökosysteme und Naturschutz in Thüringen", "grade": "9/10"},
    {"id": "demografie", "name": "Demografischer Wandel, Raumplanung und Mobilität", "grade": "9/10"},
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


# ================================================================== Klassenstufe 9/10 (Lehrplan 2012, Kap. 2.3)


def calcs(q, answers, explain, hint=""):
    """Rechenaufgabe mit mehreren erlaubten Schreibweisen (z. B. „4 000“ und „4000“), ohne Tippfehler-Toleranz."""
    add("short", q, explain, hint, answers=answers, strict=True)

# ------------------------------------------------------------------ 9/10: USA – Naturraum und Naturgefahren
topic("usa_naturraum")
mc("Welches Gebirge zieht sich im Westen der USA von Nord nach Süd?", ["Rocky Mountains", "Appalachen", "Ural", "Anden"], 0,
   "Die Rocky Mountains gehören zu den Kordilleren, die sich an der ganzen Westseite Amerikas entlangziehen.",
   "Es ist ein junges Hochgebirge im Westen.")
mc("Welches Gebirge liegt im Osten der USA?", ["Appalachen", "Rocky Mountains", "Sierra Nevada", "Kaskadengebirge"], 0,
   "Die Appalachen sind ein altes, stark abgetragenes Mittelgebirge. Ihre Gipfel sind kaum über 2000 m hoch.",
   "Es ist ein altes Mittelgebirge nahe der Atlantikküste.")
order("Ordne die Großlandschaften der USA von West nach Ost.",
      ["Küstengebirge am Pazifik", "Rocky Mountains", "Great Plains", "Zentrales Tiefland am Mississippi", "Appalachen",
       "Atlantische Küstenebene"],
      "Im Westen liegen die jungen Kordilleren, in der Mitte weite Ebenen und im Osten das alte Gebirge der Appalachen und die Küstenebene.",
      "Beginne am Pazifik und denke an die Kordilleren.")
tf("Die großen Gebirge der USA verlaufen vor allem von Norden nach Süden.", True,
   "Richtig. Rocky Mountains und Appalachen verlaufen meridional (Nord–Süd). Dazwischen liegen offene Ebenen.",
   "Schau auf eine physische Karte Nordamerikas.")
mc("Welcher Fluss bildet mit seinen Nebenflüssen das größte Flusssystem Nordamerikas?", ["Mississippi", "Colorado", "Hudson", "Rio Grande"], 0,
   "Mississippi und Missouri entwässern fast die ganze Mitte der USA und münden bei New Orleans in den Golf von Mexiko.",
   "Der Name kommt aus einer Sprache der Ureinwohner und bedeutet „großer Fluss“.")
mc("In welches Meer mündet der Mississippi?", ["Golf von Mexiko", "Pazifischer Ozean", "Hudsonbucht", "Karibisches Meer"], 0,
   "Der Mississippi bildet bei New Orleans ein großes Delta im Golf von Mexiko.", "Das Meer liegt südlich der USA.")
short("Wie heißen die fünf großen Seen an der Grenze zwischen den USA und Kanada zusammen? (deutscher Name)",
      ["Große Seen", "die Großen Seen", "Great Lakes"],
      "Die Großen Seen (Oberer See, Michigansee, Huronsee, Eriesee, Ontariosee) entstanden in der Eiszeit durch Gletscher.",
      "Englisch: Great Lakes.")
mc("Wie sind die Großen Seen entstanden?", ["Eiszeitliche Gletscher haben die Becken ausgeschürft.", "durch einen Meteoriteneinschlag",
   "durch Vulkanausbrüche", "Menschen haben sie gebaut."], 0,
   "Riesige Gletscher schürften in der Eiszeit tiefe Becken aus, die sich danach mit Schmelzwasser füllten.",
   "Denke an die Eiszeit, die auch Norddeutschland geformt hat.")
mc("Welcher Fluss hat den Grand Canyon geschaffen?", ["Colorado", "Mississippi", "Ohio", "Missouri"], 0,
   "Der Colorado hat sich über Millionen Jahre bis zu etwa 1800 m tief in das Hochland eingeschnitten.",
   "Ein Bundesstaat hat den gleichen Namen.")
match("Ordne jeder Landschaft der USA ihr Merkmal zu.",
      [["Great Plains", "weite, trockene Grasebenen östlich der Rocky Mountains"],
       ["Death Valley", "heißester und trockenster Ort Nordamerikas"],
       ["Florida", "subtropische Halbinsel mit Sümpfen (Everglades)"],
       ["Alaska", "Bundesstaat im hohen Norden mit Dauerfrostboden"]],
      "Die USA reichen von der Arktis (Alaska) bis in die Subtropen (Florida) und sind deshalb naturräumlich sehr vielfältig.")
mc("Wie groß sind die USA ungefähr?", ["etwa 9,8 Millionen km²", "etwa 357 000 km²", "etwa 1 Million km²", "etwa 50 Millionen km²"], 0,
   "Die USA sind etwa 27-mal so groß wie Deutschland (rund 357 000 km²).", "Sie gehören zu den vier größten Staaten der Erde.")
calcs("Die USA sind rund 9 800 000 km² groß, Deutschland rund 357 000 km². Wie oft passt Deutschland ungefähr in die USA? Runde auf eine ganze Zahl.",
      ["27", "27-mal", "27 mal", "27-fach", "etwa 27", "ungefähr 27"], "9 800 000 : 357 000 ≈ 27,45. Gerundet passt Deutschland etwa 27-mal in die USA.", "Teile die Fläche der USA durch die Fläche Deutschlands.")
mc("In welcher Klimazone liegt der größte Teil der USA?", ["gemäßigte Zone", "Tropen", "Polarzone", "nur Subtropen"], 0,
   "Der größte Teil liegt in der gemäßigten Zone. Florida und der Süden sind subtropisch, Alaska reicht bis in die Polarzone.",
   "Die USA liegen ungefähr zwischen 25° N und 49° N (ohne Alaska und Hawaii).")
tf("Weil keine Gebirge von West nach Ost verlaufen, kann kalte Polarluft weit nach Süden und warme Golfluft weit nach Norden strömen.", True,
   "Richtig. Die Nord-Süd-Gebirge bilden keine Barriere. Deshalb gibt es starke Wetterwechsel, Kälteeinbrüche (Northers) und Tornados.",
   "Vergleiche mit Europa: Dort liegen die Alpen quer.")
mc("Wie heißen kalte Luftmassen, die im Winter aus dem Norden bis weit in den Süden der USA vorstoßen?", ["Northers (Blizzards im Norden)",
   "Passate", "Monsune", "Föhn"], 0,
   "Northers bringen plötzlichen Frost bis nach Texas und Florida und schaden dort Zitrusplantagen.",
   "Der Name sagt, woher sie kommen.")
mc("Wo entstehen in den USA die meisten Tornados?", ["in den Great Plains (Tornado Alley)", "an der Pazifikküste", "in Alaska",
   "in den Rocky Mountains"], 0,
   "In der „Tornado Alley“ von Texas bis Nebraska treffen kalte, trockene Luft aus Norden und feuchtwarme Luft vom Golf von Mexiko aufeinander.")
mc("Was ist ein Tornado?", ["ein kleiner, sehr heftiger Wirbelsturm über Land", "ein tropischer Wirbelsturm über dem Meer",
   "eine Flutwelle", "ein Erdbeben"], 0,
   "Tornados haben nur einen Durchmesser von Metern bis wenigen hundert Metern, erreichen aber Windgeschwindigkeiten über 400 km/h.",
   "Er sieht aus wie ein Rüssel, der aus einer Gewitterwolke kommt.")
mc("Was ist ein Hurrikan?", ["ein tropischer Wirbelsturm im Atlantik und Ostpazifik", "ein Tornado in der Wüste",
   "ein kalter Wind aus Kanada", "ein Sandsturm"], 0,
   "Hurrikane entstehen über warmem Meerwasser und können Hunderte Kilometer Durchmesser haben.",
   "Im Westpazifik heißt derselbe Sturm Taifun.")
multi("Welche Bedingungen braucht ein Hurrikan, um zu entstehen?", ["Meerwasser von mindestens etwa 26 °C", "viel feuchte Luft",
      "Abstand zum Äquator (Corioliskraft)", "Eis auf dem Meer", "ein Gebirge über dem Meer"], [0, 1, 2],
      "Über warmem Meer verdunstet viel Wasser. Kondensiert es, wird Wärme frei, die den Sturm antreibt. Am Äquator selbst fehlt die Drehung.")
mc("In welchen Monaten ist die Hurrikansaison im Atlantik?", ["Juni bis November", "Dezember bis Februar", "nur im April", "das ganze Jahr gleich"], 0,
   "Am Ende des Sommers ist das Meer am wärmsten. Die meisten Hurrikane gibt es von August bis Oktober.",
   "Das Meer muss sich erst aufwärmen.")
tf("Ein Hurrikan verliert über Land schnell an Kraft.", True,
   "Richtig. Über Land fehlt der Nachschub an warmem, feuchtem Meerwasser. Starker Regen kann aber noch weit im Landesinneren Überschwemmungen auslösen.")
multi("Welche Gefahren bringt ein Hurrikan für die Küste?", ["Sturmflut", "Starkregen und Überschwemmungen", "Orkanböen",
      "Erdbeben", "Vulkanausbrüche"], [0, 1, 2],
      "Die Sturmflut drückt Meerwasser an Land. Dazu kommen extreme Winde und große Regenmengen.")
mc("Welche Stadt wurde 2005 durch Hurrikan Katrina stark überflutet?", ["New Orleans", "Chicago", "Denver", "Seattle"], 0,
   "New Orleans liegt teilweise unter dem Meeresspiegel. Dämme brachen, und große Teile der Stadt standen unter Wasser.",
   "Die Stadt liegt am Mississippi-Delta.")
mc("Welche Plattengrenze verläuft durch Kalifornien?", ["San-Andreas-Verwerfung", "Mittelatlantischer Rücken", "Ostafrikanischer Graben",
   "Himalaya"], 0,
   "Pazifische und Nordamerikanische Platte gleiten hier aneinander vorbei. Deshalb gibt es in San Francisco und Los Angeles Erdbeben.",
   "Du kennst sie aus Klasse 7/8 als Beispiel für eine Transformstörung.")
mc("Was liegt unter dem Yellowstone-Nationalpark?", ["ein Hotspot mit großer Magmakammer (Supervulkan)", "ein unterirdisches Meer",
   "ein Gletscher", "ein Kohleflöz"], 0,
   "Der Hotspot erhitzt das Grundwasser. Deshalb gibt es dort viele Geysire, zum Beispiel den Old Faithful.",
   "Woher kommt die Wärme für Geysire?")
mc("Was war der „Dust Bowl“ in den 1930er-Jahren?", ["Staubstürme in den Great Plains nach Dürre und Umpflügen der Prärie",
   "ein Football-Turnier", "ein Vulkanausbruch", "eine Hochwasserkatastrophe am Mississippi"], 0,
   "Die Grasnarbe der Prärie war umgepflügt worden. In der Dürre trug der Wind den trockenen Boden fort. Viele Farmer mussten fortziehen.",
   "Dust heißt Staub.")
multi("Wie schützen Farmer in den Great Plains heute ihren Boden vor Winderosion?", ["Windschutzstreifen aus Bäumen",
      "Streifenanbau (Strip Farming)", "Pflügen ohne Wenden oder Direktsaat", "den Boden im Herbst nackt liegen lassen"], [0, 1, 2],
      "Hecken, wechselnde Streifen und eine bedeckte Bodenoberfläche bremsen den Wind.")
mc("Was ist die Prärie?", ["natürliches Grasland in der Mitte Nordamerikas", "ein Regenwald", "ein Hochgebirge", "eine Eiswüste"], 0,
   "Die Prärie war früher Lebensraum großer Bisonherden. Heute wird sie fast ganz als Acker- und Weideland genutzt.")
mc("Warum wird es in den Great Plains nach Westen hin trockener?", ["Die Rocky Mountains halten feuchte Luft vom Pazifik ab.",
   "Weil dort mehr Menschen leben.", "Weil es dort höher ist als im Himalaya.", "Wegen des Golfstroms."], 0,
   "Im Regenschatten (Lee) der Rocky Mountains fällt wenig Niederschlag. Nach Osten bringt Luft vom Golf von Mexiko mehr Regen.",
   "Denke an Luv und Lee.")
short("Wie heißt die Seite eines Gebirges, die vom Wind abgewandt und deshalb oft trocken ist?", ["Lee", "Leeseite", "Regenschatten"],
      "Auf der Luvseite steigt die Luft auf und regnet sich ab. Auf der Leeseite sinkt sie ab und ist trocken.",
      "Das Gegenteil heißt Luv.")
cloze("Die Seite eines Gebirges, die dem Wind zugewandt ist, heißt ___. Dort fällt viel Regen. Die abgewandte Seite heißt ___.",
      [["Luv", "Luvseite"], ["Lee", "Leeseite"]],
      "Luv und Lee erklären, warum es westlich der Sierra Nevada feucht und östlich davon trocken ist.")
mc("Woher bekommt Kalifornien einen großen Teil seines Wassers für die Landwirtschaft?",
   ["aus Flüssen, Stauseen und Grundwasser, oft über lange Kanäle", "aus Gletschern in Alaska", "aus dem Pazifik ohne Aufbereitung",
    "aus Regen im Sommer"], 0,
   "Im Central Valley regnet es im Sommer kaum. Bewässert wird mit Wasser aus der Sierra Nevada und dem Colorado sowie mit Grundwasser.")
tf("Im Süden Kaliforniens herrscht Mittelmeerklima mit trockenen Sommern und milden, feuchteren Wintern.", True,
   "Richtig. Los Angeles hat ein ähnliches Klima wie Südspanien.")
mc("Welche Folge hat die starke Grundwasserentnahme in den Great Plains (Ogallala-Aquifer)?", ["Der Grundwasserspiegel sinkt.",
   "Es entstehen neue Seen.", "Die Böden werden nasser.", "Das Klima wird feuchter."], 0,
   "Das Grundwasser wird schneller abgepumpt, als es sich neu bildet. In manchen Gebieten wird es knapp.",
   "Kreisberegnung braucht sehr viel Wasser.")
mc("Woran erkennt man auf Luftbildern der Great Plains die Kreisberegnung (Center Pivot)?", ["an kreisrunden grünen Feldern",
   "an langen Kanälen", "an Reisterrassen", "an Gewächshäusern"], 0,
   "Ein langer Arm mit Düsen dreht sich um einen Brunnen in der Mitte. So entstehen kreisrunde Felder.", "Pivot heißt Drehpunkt.")
match("Ordne jedes Naturereignis dem Gebiet der USA zu, in dem es besonders häufig ist.",
      [["Hurrikan", "Golfküste und Florida"], ["Tornado", "Great Plains"], ["Erdbeben", "Kalifornien"],
       ["Blizzard", "Norden und Mittlerer Westen im Winter"]],
      "Die Lage zwischen Pazifik, Atlantik und Golf von Mexiko sowie die Nord-Süd-Gebirge erklären diese Gefahren.")
mc("Welche Stadt liegt am Michigansee?", ["Chicago", "Houston", "Phoenix", "Miami"], 0,
   "Chicago ist die drittgrößte Stadt der USA und ein wichtiger Verkehrsknoten im Mittleren Westen.", "Die Stadt heißt auch „Windy City“.")
mc("In welchem Bundesstaat liegt der Grand Canyon?", ["Arizona", "Florida", "Texas", "Maine"], 0,
   "Arizona liegt im trockenen Südwesten der USA.")
tf("Die USA grenzen nur an zwei Nachbarstaaten: Kanada und Mexiko.", True,
   "Richtig. Kanada liegt im Norden, Mexiko im Süden. Alaska grenzt ebenfalls an Kanada.")
image("Tippe auf Mexiko, den südlichen Nachbarn der USA.", "karte_suedamerika", "mx",
      "Mexiko grenzt mit über 3000 km Grenze an die USA. Ein Teil der Grenze verläuft am Rio Grande.")
mc("Welcher Fluss bildet einen Teil der Grenze zwischen den USA und Mexiko?", ["Rio Grande", "Mississippi", "St.-Lorenz-Strom", "Amazonas"], 0,
   "Der Rio Grande fließt zwischen Texas und Mexiko in den Golf von Mexiko.")
cloze("Tornados entstehen in den Great Plains, wenn kalte, trockene Luft aus dem ___ auf feuchtwarme Luft vom Golf von ___ trifft.",
      [["Norden", "Nord", "Norden Kanadas", "Kanada"], ["Mexiko"]],
      "Weil keine Gebirge quer liegen, können diese Luftmassen ungehindert aufeinandertreffen.")
mc("Mit welcher Skala stuft man die Stärke von Tornados ein?", ["Fujita-Skala (EF-Skala)", "Richterskala", "Celsius-Skala", "Mercalli-Skala"], 0,
   "Die (Enhanced) Fujita-Skala reicht von EF0 bis EF5 und richtet sich nach den Schäden.",
   "Benannt nach einem japanisch-amerikanischen Forscher.")
mc("Mit welcher Skala stuft man Hurrikane ein?", ["Saffir-Simpson-Skala (Kategorie 1 bis 5)", "Richterskala", "Beaufort-Skala bis 30",
   "Fujita-Skala"], 0,
   "Kategorie 5 bedeutet Windgeschwindigkeiten über etwa 250 km/h.")
multi("Wie schützen sich Menschen in Tornado-Gebieten?", ["Schutzkeller (Storm Cellar)", "Warnsirenen und Warn-Apps",
      "in fensterlosen Innenräumen im Erdgeschoss Schutz suchen", "sich im Auto unter eine Brücke stellen"], [0, 1, 2],
      "Unter Brücken ist es gefährlich, weil der Wind dort noch stärker sein kann.")
tf("Der Mississippi tritt häufig über die Ufer. Deshalb hat man lange Deiche (Levees) gebaut.", True,
   "Richtig. Deiche schützen Städte und Felder, verhindern aber auch, dass die Aue bei Hochwasser Wasser aufnimmt.",
   "Auch an Elbe und Oder gibt es Deiche.")
mc("Was ist ein Nationalpark wie der Yellowstone?", ["ein großes Schutzgebiet, in dem die Natur weitgehend sich selbst überlassen bleibt",
   "ein Freizeitpark", "ein Industriegebiet", "ein Militärgelände"], 0,
   "Yellowstone wurde 1872 als erster Nationalpark der Welt gegründet.", "In Thüringen gibt es einen im Hainich.")
mc("Welche Vegetation prägte ursprünglich den Osten der USA?", ["Laub- und Mischwald", "Wüste", "Tundra", "tropischer Regenwald"], 0,
   "Im feuchten Osten wuchs Wald, in der Mitte Gras (Prärie), im trockenen Südwesten Wüsten- und Halbwüstenvegetation.",
   "Der Osten hat ein ähnliches Klima wie Mitteleuropa.")
short("Wie heißt das junge Faltengebirge, das sich auf dem ganzen Doppelkontinent Amerika im Westen entlangzieht (Oberbegriff)?",
      ["Kordilleren", "die Kordilleren", "Kordillere"],
      "Zu den Kordilleren gehören die Rocky Mountains in Nordamerika und die Anden in Südamerika.",
      "Das Wort beginnt mit K.")
free("Erkläre, warum in den Great Plains so viele Tornados entstehen. Nutze die Lage der Gebirge.",
     "Die Gebirge der USA verlaufen von Nord nach Süd. Dazwischen liegen offene Ebenen. Kalte, trockene Luft aus dem Norden und feuchtwarme Luft "
     "vom Golf von Mexiko treffen ungehindert aufeinander. Die warme Luft steigt rasch auf, es bilden sich Gewitterwolken, und in ihnen können Tornados entstehen.",
     ["Nord-Süd-Gebirge, keine Barriere", "Zusammentreffen kalter und feuchtwarmer Luft"])
# ------------------------------------------------------------------ 9/10: Amerika – Bevölkerung, Migration und Städte
topic("amerika_bevoelkerung")
mc("Was sind Push-Faktoren?", ["Gründe, die Menschen aus ihrer Heimat wegdrängen", "Gründe, die Menschen an einen neuen Ort ziehen",
   "Verkehrsmittel für Auswanderer", "Grenzkontrollen"], 0,
   "Push heißt drücken oder schieben. Beispiele: Armut, Arbeitslosigkeit, Gewalt, Dürre.", "Push = schieben.")
mc("Was sind Pull-Faktoren?", ["Gründe, die Menschen an einen neuen Ort ziehen", "Gründe, die Menschen wegdrängen",
   "Gesetze gegen Einwanderung", "Steuern im Herkunftsland"], 0,
   "Pull heißt ziehen. Beispiele: Arbeitsplätze, höhere Löhne, Sicherheit, Bildung, Familie am Zielort.", "Pull = ziehen.")
match("Ordne zu: Push- oder Pull-Faktor? (aus Sicht einer Familie, die von Mexiko in die USA zieht)",
      [["hohe Arbeitslosigkeit im Heimatdorf", "Push-Faktor"], ["höhere Löhne in Kalifornien", "Pull-Faktor"]],
      "Was am Herkunftsort schlecht ist, drängt weg (Push). Was am Zielort lockt, zieht an (Pull).",
      "Frage dich: Liegt der Grund im Herkunftsland oder im Zielland?")
multi("Welche davon sind Pull-Faktoren für Einwanderer in die USA?", ["Arbeitsplätze", "höhere Löhne", "Verwandte, die schon dort leben",
      "Dürre im Heimatland", "Gewalt im Heimatort"], [0, 1, 2],
      "Dürre und Gewalt im Heimatland sind Push-Faktoren. Arbeit, Lohn und Familie am Zielort ziehen an.",
      "Pull-Faktoren liegen am Zielort.")
multi("Welche davon sind Push-Faktoren?", ["Armut", "Bandenkriminalität", "Missernten", "gute Schulen am Zielort"], [0, 1, 2],
      "Gute Schulen am Zielort sind ein Pull-Faktor.", "Push-Faktoren liegen im Herkunftsgebiet.")
tf("Die USA sind ein klassisches Einwanderungsland.", True,
   "Richtig. Seit Jahrhunderten kamen Menschen aus Europa, Afrika (unfreiwillig als Versklavte), Asien und Lateinamerika. Fast alle Amerikaner haben Vorfahren, die eingewandert sind.",
   "Wer lebte dort vor der Ankunft der Europäer?")
mc("Wer lebte in Nordamerika, bevor Europäer kamen?", ["indigene Völker (Native Americans)", "niemand", "nur Europäer", "Australier"], 0,
   "Indigene Völker lebten dort seit Jahrtausenden. Viele wurden vertrieben oder starben an eingeschleppten Krankheiten.")
mc("Wie viele Menschen leben ungefähr in den USA (Mitte der 2020er-Jahre)?", ["rund 340 Millionen", "rund 84 Millionen", "rund 1,4 Milliarden",
   "rund 34 Millionen"], 0,
   "Die USA sind nach Indien und China das Land mit den drittmeisten Einwohnern.", "Etwa viermal so viele wie in Deutschland.")
mc("Aus welcher Region stammt heute die größte Einwanderergruppe in den USA?", ["Lateinamerika, vor allem Mexiko", "Australien",
   "Skandinavien", "Antarktis"], 0,
   "Menschen mit Wurzeln in Lateinamerika (Hispanics oder Latinos) sind die größte Minderheit, rund ein Fünftel der Bevölkerung.",
   "Denke an das Nachbarland im Süden.")
short("Wie nennt man in den USA Menschen mit Wurzeln in spanischsprachigen Ländern Lateinamerikas? (ein Begriff genügt)",
      ["Hispanics", "Hispanic", "Latinos", "Latino", "Latinas", "Latinx", "Latinos und Latinas"],
      "Beide Begriffe sind üblich. In Kalifornien, Texas und Florida leben besonders viele Hispanics.",
      "Der Begriff kommt von Hispania, dem lateinischen Namen Spaniens.")
mc("Was bedeutet „soziokulturelle Vielfalt“ in den USA?", ["Menschen verschiedener Herkunft, Sprachen, Religionen und Lebensweisen leben zusammen.",
   "Alle Menschen sprechen nur eine Sprache.", "Es gibt nur eine Religion.", "Alle wohnen auf dem Land."], 0,
   "Früher sprach man vom „Schmelztiegel“ (Melting Pot), heute eher von einer „Salatschüssel“: Gruppen behalten Teile ihrer Kultur.")
match("Ordne die Bilder für die Gesellschaft der USA ihrer Bedeutung zu.",
      [["Melting Pot (Schmelztiegel)", "Einwanderer verschmelzen zu einer gemeinsamen Kultur"],
       ["Salad Bowl (Salatschüssel)", "Gruppen leben zusammen und behalten ihre eigenen Kulturen"]],
      "Beide Bilder beschreiben die Vielfalt. Die Salatschüssel betont, dass Unterschiede erhalten bleiben.")
mc("Was versteht man unter Urbanisierung (Verstädterung)?", ["Der Anteil der Stadtbevölkerung an der Gesamtbevölkerung wächst.",
   "Städte werden abgerissen.", "Menschen ziehen aufs Land.", "Bauern bekommen mehr Land."], 0,
   "Urbanisierung meint das Wachstum der Städte und die Ausbreitung städtischer Lebensweisen.", "Lateinisch urbs = Stadt.")
mc("Was ist Suburbanisierung?", ["Menschen und Betriebe ziehen aus der Kernstadt ins Umland.", "Menschen ziehen in die Innenstadt.",
   "Dörfer werden zu Wäldern.", "Ein Land wird unabhängig."], 0,
   "In den USA entstanden riesige Vororte (Suburbs) mit Einfamilienhäusern. Das Auto machte das möglich.", "Sub = unter, vor; Suburb = Vorort.")
cloze("Ziehen Menschen aus der Kernstadt ins Umland, spricht man von ___. Wächst der Anteil der Stadtbewohner im ganzen Land, spricht man von ___.",
      [["Suburbanisierung"], ["Urbanisierung", "Verstädterung"]],
      "Beide Begriffe gehören zur Stadtentwicklung und stehen im Lehrplan.")
multi("Warum zogen viele Familien in den USA in die Suburbs?", ["Wunsch nach eigenem Haus mit Garten", "günstigeres Bauland",
      "Auto und Autobahnen machten Pendeln leicht", "weil es in den Vororten keine Straßen gab"], [0, 1, 2],
      "Ab den 1950er-Jahren förderten Autobahnen, Kredite und billiges Land das Wohnen im Grünen.")
multi("Welche Probleme bringt starke Suburbanisierung?", ["hoher Flächenverbrauch (Zersiedelung)", "viel Autoverkehr und lange Pendelwege",
      "Innenstädte verlieren Steuerzahler", "weniger Autos auf den Straßen"], [0, 1, 2],
      "Man nennt das ausufernde Wachstum der Vororte auch Urban Sprawl.")
short("Wie heißt der englische Begriff für das ungeplante Ausufern von Städten ins Umland? (zwei Wörter)", ["Urban Sprawl", "Sprawl"],
      "Urban Sprawl beschreibt endlose Vorstädte mit geringer Dichte, die nur mit dem Auto erreichbar sind.", "Sprawl = sich ausbreiten.")
mc("Was ist eine Gated Community?", ["ein abgeschlossenes Wohngebiet mit Zaun und Wachdienst", "ein Gefängnis", "ein Freizeitpark",
   "ein Bahnhof"], 0,
   "Gated Communities sind ein Zeichen von Segregation: Wohlhabende schotten sich ab.", "Gate heißt Tor.")
mc("Was bedeutet Segregation in einer Stadt?", ["räumliche Trennung von Bevölkerungsgruppen in verschiedene Viertel",
   "Zusammenlegen von Städten", "Bau von U-Bahnen", "Mülltrennung"], 0,
   "Gruppen mit unterschiedlichem Einkommen oder unterschiedlicher Herkunft wohnen getrennt voneinander.")
mc("Ab welcher Einwohnerzahl spricht man meist von einer Megastadt?", ["ab 10 Millionen Einwohnern", "ab 100 000 Einwohnern",
   "ab 1 Million Einwohnern", "ab 100 Millionen Einwohnern"], 0,
   "Megastädte in Amerika sind zum Beispiel New York, Mexiko-Stadt, São Paulo, Buenos Aires und Los Angeles.")
multi("Welche Städte Amerikas sind Megastädte (mit Umland über 10 Millionen Einwohner)?", ["Mexiko-Stadt", "São Paulo", "New York",
      "Denver", "Montevideo"], [0, 1, 2],
      "Denver und Montevideo haben jeweils deutlich weniger als 10 Millionen Einwohner.")
mc("Welche ist die größte Stadt der USA?", ["New York", "Washington", "Chicago", "Houston"], 0,
   "New York hat in der Kernstadt rund 8 Millionen, mit Umland rund 20 Millionen Einwohner. Hauptstadt ist aber Washington, D.C.",
   "Sie liegt an der Ostküste und ist nicht die Hauptstadt.")
tf("Washington, D.C. ist die größte Stadt der USA.", False,
   "Falsch. Washington ist die Hauptstadt. Die größte Stadt ist New York.")
mc("Was bedeutet Verstädterungsgrad?", ["Anteil der Bevölkerung, der in Städten lebt, in Prozent", "Zahl der Städte eines Landes",
   "Höhe der Hochhäuser", "Fläche einer Stadt"], 0,
   "In den USA leben über 80 % der Menschen in Städten, in Brasilien fast 90 %.", "Es ist ein Anteil.")
calc("In einem Land leben 50 Millionen Menschen, davon 40 Millionen in Städten. Wie hoch ist der Verstädterungsgrad in Prozent?", "80 %",
     "40 : 50 = 0,8 = 80 %.", "Stadtbevölkerung geteilt durch Gesamtbevölkerung, mal 100.")
calc("Ein Land hat 200 Millionen Einwohner und einen Verstädterungsgrad von 85 %. Wie viele Millionen Menschen leben in Städten?",
     "170 Millionen", "200 · 0,85 = 170 Millionen.", "85 % von 200.")
mc("Wie heißen informelle Siedlungen am Rand oder an den Hängen brasilianischer Großstädte?", ["Favelas", "Suburbs", "Downtowns", "Pueblos"], 0,
   "Favelas entstanden oft ohne Genehmigung. Heute haben viele Strom und Wasser, aber es fehlt an Sicherheit, Platz und Abwasserentsorgung.",
   "Bekannt aus Rio de Janeiro.")
multi("Warum ziehen viele Menschen in Lateinamerika vom Land in die großen Städte (Landflucht)?", ["Hoffnung auf Arbeit",
      "bessere Schulen und Krankenhäuser", "Land auf dem Dorf reicht nicht für alle", "weil es in Städten keine Mieten gibt"], [0, 1, 2],
      "Die Städte versprechen Arbeit und Versorgung. Auf dem Land fehlen Land, Einkommen und Dienstleistungen.")
mc("Was ist Landflucht?", ["Menschen ziehen vom Land in die Stadt.", "Menschen ziehen aus der Stadt aufs Land.",
   "Landwirte verlassen ihre Felder für den Urlaub.", "Das Land wird vom Meer überflutet."], 0,
   "Landflucht ist eine Form der Binnenwanderung und treibt die Verstädterung an.")
tf("In Lateinamerika leben anteilig mehr Menschen in Städten als in Afrika.", True,
   "Richtig. Lateinamerika ist mit rund 80 % Stadtbevölkerung eine der am stärksten verstädterten Regionen der Welt.",
   "Lateinamerika gilt als „Kontinent der Städte“.")
image("Tippe auf Brasilien, das Land mit der Megastadt São Paulo.", "karte_suedamerika", "br",
      "São Paulo ist mit Umland die größte Stadt Südamerikas (über 20 Millionen Einwohner).")
image("Tippe auf das Land, aus dem die meisten Hispanics in den USA stammen.", "karte_suedamerika", "mx",
      "Mexiko ist der südliche Nachbar der USA. Viele Familien in Kalifornien und Texas haben mexikanische Wurzeln.")
mc("Was beschreibt die „Hispanisierung“ des Südwestens der USA?", ["Der Anteil spanischsprachiger Menschen wächst, Spanisch wird Alltagssprache.",
   "Der Südwesten wird zu Spanien.", "Alle Menschen ziehen weg.", "Es wird nur noch Englisch gesprochen."], 0,
   "In Teilen von Texas und Kalifornien ist Spanisch im Alltag, in Läden und Medien weit verbreitet.")
mc("Wie heißt die Grenzregion, in der in Mexiko viele Fabriken für den Export in die USA stehen?", ["Maquiladora-Industrie an der Grenze",
   "Silicon Valley", "Corn Belt", "Manufacturing Belt"], 0,
   "In Maquiladoras werden Teile zollgünstig zusammengebaut und in die USA geliefert. Sie bieten Arbeit, zahlen aber niedrige Löhne.")
mc("Was sind Rücküberweisungen (Remittances)?", ["Geld, das Migranten an ihre Familien im Heimatland schicken", "Steuern für Einwanderer",
   "Rückflüge in die Heimat", "Zölle auf Waren"], 0,
   "Für Länder wie Mexiko, Guatemala oder Honduras sind diese Überweisungen eine wichtige Einnahmequelle.")
order("Bring die typischen Phasen der Stadtentwicklung in Industrieländern in die Reihenfolge.",
      ["Urbanisierung: die Kernstadt wächst stark", "Suburbanisierung: das Umland wächst, die Kernstadt verliert",
       "Desurbanisierung: die ganze Stadtregion verliert Einwohner", "Reurbanisierung: die Kernstadt gewinnt wieder Einwohner"],
      "Dieses Modell der Stadtentwicklung beschreibt viele Städte in den USA und in Europa.",
      "Re heißt wieder.")
mc("Was ist Reurbanisierung?", ["Menschen ziehen wieder verstärkt in die Kernstadt.", "Eine Stadt wird ganz neu gebaut.",
   "Städte werden zu Dörfern.", "Menschen ziehen ins Ausland."], 0,
   "Junge Berufstätige und Studierende ziehen heute oft zurück in die Innenstädte, zum Beispiel nach Brooklyn in New York.", "Re = wieder.")
mc("Was ist Gentrifizierung?", ["Ein Stadtviertel wird aufgewertet, Mieten steigen und ärmere Bewohner werden verdrängt.",
   "Ein Viertel verfällt.", "Ein Viertel wird abgerissen und zu Park.", "Ein Dorf wird eingemeindet."], 0,
   "Zuerst ziehen Studierende und Künstler zu, dann Wohlhabende. Die alten Bewohner können sich die Mieten oft nicht mehr leisten.")
mc("Was ist der Central Business District (CBD) einer US-Stadt?", ["die Innenstadt mit Hochhäusern, Banken und Büros",
   "ein Vorort mit Einfamilienhäusern", "ein Industriegebiet am Hafen", "ein Nationalpark"], 0,
   "Im CBD (Downtown) sind die Grundstücke am teuersten. Deshalb wird in die Höhe gebaut.", "Business heißt Geschäft.")
match("Ordne die Teile einer typischen US-amerikanischen Großstadt ihren Merkmalen zu.",
      [["Downtown (CBD)", "Wolkenkratzer, Büros, Banken"], ["Suburbs", "Einfamilienhäuser, Einkaufszentren an der Autobahn"],
       ["Edge City", "neues Büro- und Einkaufszentrum weit draußen am Stadtrand"]],
      "Viele Arbeitsplätze sind den Bewohnern in die Vororte gefolgt. So entstanden neue Zentren am Rand: Edge Cities.")
tf("Viele US-amerikanische Städte haben einen schachbrettartigen Grundriss.", True,
   "Richtig. Straßen kreuzen sich im rechten Winkel. Das Grundmuster wurde bei der Landvermessung im 19. Jahrhundert festgelegt.",
   "Denke an Manhattan mit seinen nummerierten Straßen.")
mc("Welche Region der USA hat in den letzten Jahrzehnten besonders viele Einwohner gewonnen?", ["der Sun Belt im Süden und Südwesten",
   "Alaska", "der Nordosten um Boston", "die Great Plains"], 0,
   "Warmes Klima, neue Industrien und günstigeres Bauland ließen Staaten wie Texas, Florida und Arizona stark wachsen.", "Sun = Sonne.")
calcs("Eine Stadt hat 1000 Tausend Einwohner (also 1 Million). Sie wächst um 3 % im Jahr. Wie viele Tausend Einwohner hat sie nach einem Jahr?",
      ["1030 Tausend", "1030000", "1030000 Einwohner"], "1000 Tausend · 1,03 = 1030 Tausend, also 1 030 000 Einwohner.", "3 % von 1000 sind 30.")
calcs("In einem Jahr ziehen 12 Tausend Menschen in eine Stadt, 8 Tausend ziehen weg. Wie groß ist der Wanderungssaldo in Tausend?",
      ["4 Tausend", "+4 Tausend", "plus 4 Tausend"],
     "12 − 8 = +4 Tausend (4 000 Menschen). Der Saldo ist positiv: Die Stadt gewinnt durch Wanderung Einwohner.", "Zuzüge minus Fortzüge.")
mc("Was beschreibt der Begriff „Binnenmigration“?", ["Wanderung innerhalb eines Landes", "Wanderung über Kontinente",
   "Urlaub im Inland", "Schifffahrt auf Flüssen"], 0,
   "Ein Beispiel ist der Umzug aus dem Mittleren Westen nach Texas oder vom Land in die Stadt.", "Binnen = innen.")
mc("Welche Sprache wird in Brasilien gesprochen?", ["Portugiesisch", "Spanisch", "Englisch", "Französisch"], 0,
   "Brasilien war eine Kolonie Portugals. Fast alle anderen Länder Südamerikas sprechen Spanisch.",
   "Brasilien ist eine Ausnahme in Südamerika.")
cloze("Arbeitslosigkeit im Heimatland ist ein ___-Faktor, gute Löhne im Zielland sind ein ___-Faktor.",
      [["Push"], ["Pull"]], "Push-Faktoren drängen weg, Pull-Faktoren ziehen an.")
free("Mia sagt: „Ohne Pull-Faktoren gäbe es keine Migration.“ Nimm Stellung mit einem Beispiel für Push- und Pull-Faktoren.",
     "Migration entsteht meist aus beidem: Push-Faktoren wie Armut, Gewalt oder Dürre drängen weg, Pull-Faktoren wie Arbeit, Sicherheit oder "
     "Familie am Zielort ziehen an. Bei Flucht vor Krieg sind Push-Faktoren so stark, dass Menschen auch ohne attraktives Ziel gehen. Mias Aussage stimmt also nicht ganz.",
     ["Push- und Pull-Faktor mit Beispiel", "begründete Stellungnahme (z. B. Flucht trotz fehlender Pull-Faktoren)"])
# ------------------------------------------------------------------ 9/10: Amerika – Wirtschaft
topic("amerika_wirtschaft")
mc("Was gibt das Bruttoinlandsprodukt (BIP) an?", ["den Wert aller Waren und Dienstleistungen, die in einem Jahr in einem Land erzeugt werden",
   "die Zahl der Einwohner", "das Geld, das der Staat ausgibt", "den Wert aller Importe"], 0,
   "Das BIP misst die Wirtschaftsleistung innerhalb der Landesgrenzen, egal wem die Betriebe gehören.", "Inland = innerhalb des Landes.")
mc("Was gibt das Bruttonationaleinkommen (BNE) an?", ["alle Einkommen, die die Bewohner eines Landes im In- und Ausland in einem Jahr erzielen",
   "nur die Einkommen von Beamten", "den Wert aller Exporte", "die Schulden eines Landes"], 0,
   "Beim BNE zählt, wer das Einkommen erhält (Inländer), nicht wo es erwirtschaftet wird. Früher hieß es Bruttosozialprodukt.",
   "National = auf die Bewohner bezogen.")
match("Ordne jedem Begriff seine Bedeutung zu.",
      [["Export", "Ausfuhr von Waren und Dienstleistungen ins Ausland"], ["Import", "Einfuhr von Waren und Dienstleistungen aus dem Ausland"],
       ["BIP", "Wirtschaftsleistung innerhalb der Landesgrenzen"], ["BNE", "Einkommen aller Bewohner im In- und Ausland"]],
      "Diese vier Begriffe nennt der Lehrplan für Klasse 10 ausdrücklich.", "Ex = hinaus, Im = hinein.")
cloze("Waren, die ein Land ins Ausland verkauft, heißen ___. Waren, die es aus dem Ausland kauft, heißen ___.",
      [["Export", "Exporte", "Ausfuhr", "Ausfuhren"], ["Import", "Importe", "Einfuhr", "Einfuhren"]],
      "Der Unterschied zwischen beiden ist der Saldo der Handelsbilanz.", "Ex = hinaus, Im = hinein.")
mc("Was bedeutet ein Handelsbilanzdefizit?", ["Ein Land importiert mehr Waren, als es exportiert.", "Ein Land exportiert mehr, als es importiert.",
   "Ein Land handelt gar nicht.", "Ein Land hat keine Schulden."], 0,
   "Die USA haben seit Jahrzehnten ein Handelsbilanzdefizit. Deutschland hat meist einen Überschuss.", "Defizit = Fehlbetrag.")
calcs("Ein Land exportiert Waren für 120 Milliarden US-Dollar und importiert Waren für 150 Milliarden US-Dollar. Wie groß ist der Saldo der Handelsbilanz in Milliarden US-Dollar?",
      ["-30", "-30 Mrd", "-30 Milliarden", "minus 30", "minus 30 Milliarden"],
      "Export − Import = 120 − 150 = −30 Milliarden US-Dollar. Das ist ein Defizit.", "Export minus Import. Achte auf das Vorzeichen.")
calcs("Ein Land exportiert für 1600 Milliarden Euro und importiert für 1400 Milliarden Euro. Wie groß ist der Handelsbilanzsaldo in Milliarden Euro?",
      ["200", "+200", "200 Mrd", "+200 Mrd", "200 Milliarden", "plus 200"],
      "1600 − 1400 = +200 Milliarden Euro. Das ist ein Überschuss, ähnlich wie bei Deutschland.", "Export minus Import.")
calcs("Ein Land hat ein BIP von 400 Milliarden US-Dollar und 20 Millionen Einwohner. Wie hoch ist das BIP pro Kopf in Tausend US-Dollar?",
      ["20 Tausend", "20000", "20000 US-Dollar", "20000 Dollar"], "400 000 Millionen : 20 Millionen = 20 000 US-Dollar, also 20 Tausend US-Dollar pro Kopf.",
     "Teile das BIP durch die Einwohnerzahl. 400 Milliarden = 400 000 Millionen.")
mc("Warum vergleicht man Länder besser mit dem BIP pro Kopf als mit dem gesamten BIP?", ["Weil große Länder sonst automatisch vorn liegen.",
   "Weil das BIP pro Kopf immer größer ist.", "Weil man so die Fläche berücksichtigt.", "Weil es einfacher zu schreiben ist."], 0,
   "Indien hat ein großes BIP, aber sehr viele Einwohner. Pro Kopf ist das Einkommen viel kleiner als in den USA.", "Vergleiche ein Land mit 10 und eins mit 1000 Millionen Einwohnern.")
tf("Das BIP pro Kopf zeigt, wie gleichmäßig das Einkommen in einem Land verteilt ist.", False,
   "Falsch. Es ist ein Durchschnitt. Auch bei hohem BIP pro Kopf können viele Menschen arm und wenige sehr reich sein.",
   "Ein Durchschnitt sagt nichts über die Verteilung.")
mc("Welches Land hat (gemessen am BIP in US-Dollar) die größte Volkswirtschaft der Welt?", ["USA", "Brasilien", "Mexiko", "Kanada"], 0,
   "Die USA erwirtschaften rund ein Viertel der weltweiten Wirtschaftsleistung. Danach folgt China.", "Es ist das Land mit Silicon Valley und Wall Street.")
match("Ordne die Wirtschaftssektoren zu.",
      [["primärer Sektor", "Landwirtschaft, Forstwirtschaft, Fischerei, Bergbau"], ["sekundärer Sektor", "Industrie und Handwerk"],
       ["tertiärer Sektor", "Dienstleistungen wie Handel, Banken, Tourismus, Bildung"]],
      "Je weiter entwickelt ein Land ist, desto mehr Menschen arbeiten meist im tertiären Sektor.", "Primär = zuerst: Rohstoffe gewinnen.")
mc("In welchem Sektor arbeiten in den USA die meisten Beschäftigten?", ["tertiärer Sektor (Dienstleistungen)", "primärer Sektor",
   "sekundärer Sektor", "Es gibt keine Sektoren."], 0,
   "In den USA arbeiten rund vier von fünf Beschäftigten im Dienstleistungssektor, nur etwa 1 bis 2 % in der Landwirtschaft.", "Handel, Banken, Gesundheit, Bildung …")
mc("Wie heißt das alte Industriegebiet im Nordosten der USA um die Großen Seen, dessen Fabriken teilweise verfallen sind?",
   ["Rust Belt", "Sun Belt", "Corn Belt", "Silicon Valley"], 0,
   "Früher hieß es Manufacturing Belt. Als Stahl- und Autoindustrie schrumpften, rosteten viele Werke: Rust Belt (Rostgürtel).",
   "Rust heißt Rost.")
mc("Welche Stadt war das Zentrum der US-Autoindustrie?", ["Detroit", "Miami", "Las Vegas", "San Diego"], 0,
   "Detroit („Motor City“) verlor mit dem Niedergang der Autoindustrie viele Einwohner und musste 2013 Insolvenz anmelden.", "Man nennt sie auch „Motor City“.")
mc("Welche Region im Süden und Südwesten der USA hat seit den 1970er-Jahren stark an Wirtschaft und Bevölkerung gewonnen?",
   ["Sun Belt", "Rust Belt", "Manufacturing Belt", "Snow Belt"], 0,
   "Warmes Klima, niedrige Steuern, günstiges Land, Öl, Luft- und Raumfahrt sowie Hightech zogen Betriebe in den Sun Belt.", "Sun = Sonne.")
multi("Welche Standortfaktoren begünstigten den Aufstieg des Sun Belt?", ["warmes Klima (Freizeitwert)", "günstiges Bauland und niedrigere Löhne",
      "Erdöl und Erdgas in Texas", "lange, schneereiche Winter"], [0, 1, 2],
      "Klimaanlagen machten das heiße Klima erträglich. Öl, Raumfahrt und neue Industrien folgten.", "Was macht den Süden für Firmen und Menschen attraktiv?")
mc("Was ist das Silicon Valley?", ["ein Zentrum der Computer- und Internetindustrie südlich von San Francisco",
   "ein Bergbaugebiet für Silizium", "ein Weinanbaugebiet in Frankreich", "ein Tal mit Gletschern"], 0,
   "Hier sitzen viele große Technologiefirmen. Nähe zu Universitäten wie Stanford und viel Risikokapital waren wichtig.",
   "Silizium (englisch silicon) ist der Grundstoff von Computerchips.")
multi("Warum entstand das Silicon Valley gerade dort?", ["Nähe zu forschungsstarken Universitäten", "gut ausgebildete Fachkräfte",
      "Kapital von Investoren", "große Kohlevorkommen"], [0, 1, 2],
      "Für Hightech zählen weiche Standortfaktoren und Wissen mehr als Rohstoffe.", "Für Computer braucht man vor allem Wissen.")
match("Ordne die Agrargebiete (Belts) der USA ihrem Hauptprodukt zu.",
      [["Corn Belt", "Mais und Sojabohnen"], ["Wheat Belt", "Weizen"], ["Cotton Belt", "Baumwolle"], ["Dairy Belt", "Milchwirtschaft"]],
      "Die Belts folgen Klima und Boden. Heute ist die Landwirtschaft vielfältiger, die Namen werden aber noch benutzt.",
      "Corn = Mais, Wheat = Weizen, Cotton = Baumwolle, Dairy = Milch.")
mc("Was ist Agrobusiness?", ["Landwirtschaft als großes Unternehmen, verbunden mit Saatgut, Verarbeitung und Handel",
   "ein kleiner Familienbetrieb", "Gärtnern auf dem Balkon", "Landwirtschaft ohne Maschinen"], 0,
   "Konzerne kontrollieren oft die ganze Kette vom Saatgut über den Anbau bis zum Supermarkt.", "Business = Geschäft, Agro = Landwirtschaft.")
mc("Was ist ein Feedlot?", ["eine Mastanlage, in der Tausende Rinder auf engem Raum gemästet werden", "eine Weide in den Bergen",
   "ein Getreidesilo", "ein Fischteich"], 0,
   "Feedlots erzeugen billiges Fleisch, brauchen aber viel Futter und Wasser und belasten Böden und Gewässer mit Gülle.", "Feed = füttern.")
tf("Die USA gehören zu den größten Exporteuren von Agrarprodukten wie Mais und Sojabohnen.", True,
   "Richtig. Die USA erzeugen große Überschüsse und verkaufen sie in alle Welt.")
mc("Welches Land ist der größte Exporteur von Sojabohnen?", ["Brasilien", "Deutschland", "Kanada", "Chile"], 0,
   "Brasilien baut vor allem im Cerrado und am Rand Amazoniens Soja an, meist als Tierfutter für den Export.", "Das Land ist auch der größte Kaffeeproduzent.")
multi("Welche Güter gehören zu den wichtigsten Exporten Brasiliens?", ["Sojabohnen", "Eisenerz", "Erdöl", "Kaffee", "Flugzeuge aus Island"],
      [0, 1, 2, 3], "Brasilien exportiert vor allem Rohstoffe und Agrarprodukte. Es hat aber auch Industrie, etwa den Flugzeugbauer Embraer.", "Brasilien hat viel Ackerland und Bodenschätze.")
mc("Welches Land ist der größte Kaffeeproduzent der Welt?", ["Brasilien", "USA", "Deutschland", "Argentinien"], 0,
   "Brasilien erzeugt rund ein Drittel des Kaffees der Welt.", "Das Land ist der größte Staat Südamerikas.")
mc("Warum gilt eine starke Abhängigkeit vom Export weniger Rohstoffe als Risiko?", ["Fallen die Weltmarktpreise, sinken die Einnahmen stark.",
   "Rohstoffe werden nie gebraucht.", "Rohstoffe kann man nicht transportieren.", "Weil Rohstoffe immer teurer werden."], 0,
   "Länder, die fast nur Öl oder Kupfer verkaufen, geraten bei Preisstürzen schnell in Krisen.", "Was passiert, wenn der Preis des einzigen Exportguts fällt?")
mc("Welches Land ist der größte Kupferproduzent der Welt?", ["Chile", "Mexiko", "Kuba", "Uruguay"], 0,
   "Kupfer ist Chiles wichtigstes Exportgut. Es wird oft in riesigen Tagebauen in der Atacama-Wüste abgebaut.", "Das Land ist sehr lang und schmal.")
mc("In welchen drei Ländern Südamerikas liegen große Lithiumvorkommen (Lithium-Dreieck)?", ["Chile, Argentinien und Bolivien",
   "Brasilien, Peru und Kolumbien", "Mexiko, Kuba und Panama", "Uruguay, Paraguay und Ecuador"], 0,
   "Lithium wird für Akkus gebraucht. Gewonnen wird es oft aus Salzseen, was dort viel Wasser verbraucht.", "Alle drei liegen in den Anden.")
image("Tippe auf Chile, den größten Kupferproduzenten der Welt.", "karte_suedamerika", "cl",
      "Chile ist ein sehr langes, schmales Land an der Westküste Südamerikas zwischen Anden und Pazifik.", "Das Land liegt an der Westküste zwischen Anden und Pazifik.")
mc("Welches Abkommen regelt seit 2020 den Handel zwischen den USA, Mexiko und Kanada?", ["USMCA (Nachfolger der NAFTA)", "Mercosur",
   "Europäische Union", "ASEAN"], 0,
   "Die NAFTA von 1994 wurde 2020 durch das USMCA ersetzt. Zölle zwischen den drei Ländern sind weitgehend abgeschafft.", "Die Buchstaben stehen für die drei Länder.")
mc("Was ist der Mercosur?", ["ein gemeinsamer Markt mehrerer Länder Südamerikas, z. B. Brasilien und Argentinien", "eine Fluggesellschaft",
   "ein Fluss in Brasilien", "ein Abkommen der USA mit Kanada"], 0,
   "Der Mercosur (Gemeinsamer Markt des Südens) wurde 1991 gegründet, unter anderem von Brasilien, Argentinien, Uruguay und Paraguay.")
mc("Warum verlagern Firmen aus den USA Produktion nach Mexiko?", ["niedrigere Lohnkosten und Nähe zum US-Markt",
   "weil es in Mexiko schneit", "weil es in den USA keine Straßen gibt", "weil Mexiko keine Gesetze hat"], 0,
   "Teile werden in Mexiko montiert und zollfrei in die USA zurückgeliefert.", "Denke an Löhne und Entfernung.")
mc("Welcher Kanal verbindet Atlantik und Pazifik und ist für den Welthandel sehr wichtig?", ["Panamakanal", "Suezkanal", "Nord-Ostsee-Kanal",
   "Mittellandkanal"], 0,
   "Der Panamakanal (eröffnet 1914) erspart Schiffen den langen Weg um Südamerika. Bei Dürre muss der Verkehr eingeschränkt werden.",
   "Er liegt in Mittelamerika.")
image("Tippe auf Panama, das Land mit dem Kanal zwischen Atlantik und Pazifik.", "karte_suedamerika", "pa",
      "Panama liegt an der schmalsten Stelle Mittelamerikas, zwischen Costa Rica und Kolumbien.", "Es liegt zwischen Costa Rica und Kolumbien.")
tf("Ein hohes BIP bedeutet automatisch, dass es der Umwelt eines Landes gut geht.", False,
   "Falsch. Das BIP misst nur Wirtschaftsleistung. Umweltschäden oder unbezahlte Arbeit kommen darin nicht vor.", "Was misst das BIP und was nicht?")
mc("Was misst der Human Development Index (HDI) zusätzlich zum Einkommen?", ["Lebenserwartung und Bildung", "nur die Exporte",
   "die Größe der Armee", "die Fläche des Landes"], 0,
   "Der HDI der Vereinten Nationen verbindet Einkommen, Gesundheit (Lebenserwartung) und Bildung (Schuljahre).", "Development = Entwicklung.")
mc("Welche Region Brasiliens ist am stärksten industrialisiert?", ["der Südosten um São Paulo", "Amazonien im Norden", "der trockene Nordosten",
   "die Pantanal-Sümpfe"], 0,
   "Um São Paulo, Rio de Janeiro und Belo Horizonte konzentrieren sich Industrie, Banken und Einkommen.", "Dort liegt die größte Stadt Brasiliens.")
tf("In Brasilien sind die Einkommensunterschiede zwischen Arm und Reich sehr groß.", True,
   "Richtig. Brasilien gehört zu den Ländern mit der ungleichsten Einkommensverteilung. Das zeigt sich etwa im Gegensatz von Favelas und reichen Vierteln.")
mc("Was ist eine Freihandelszone?", ["ein Gebiet, in dem zwischen den Mitgliedsländern keine Zölle erhoben werden", "ein Duty-free-Laden am Flughafen",
   "ein Gebiet ohne Handel", "ein Naturschutzgebiet"], 0, "Beispiele sind der Raum des USMCA in Nordamerika und der Mercosur in Südamerika.", "Frei = ohne Zölle.")
mc("Was ist ein Zoll?", ["eine Abgabe auf Waren, die über eine Grenze gebracht werden", "eine Längeneinheit für Straßen",
   "eine Steuer auf Einkommen", "ein Exportverbot"], 0,
   "Zölle verteuern Importe. Sie sollen die eigene Wirtschaft schützen, machen Waren für Verbraucher aber teurer.",
   "Es gibt auch die Längeneinheit Zoll, hier ist aber der Handel gemeint.")
order("Ordne die Schritte einer Wertschöpfungskette bei Kaffee in die richtige Reihenfolge.",
      ["Ernte der Kaffeekirschen in Brasilien", "Trocknen und Schälen", "Transport per Schiff nach Europa", "Rösten in Deutschland",
       "Verkauf im Supermarkt"],
      "Der größte Teil des Endpreises entsteht meist erst im Importland bei Röstung, Marke und Handel.",
      "Beginne auf der Plantage.")
mc("Warum verdienen Rohstoffländer oft wenig an ihren Produkten?", ["Die Weiterverarbeitung mit dem höchsten Gewinn findet oft im Ausland statt.",
   "Rohstoffe sind immer kostenlos.", "Sie verkaufen nichts.", "Sie haben keine Häfen."], 0,
   "Wer nur Rohkaffee oder Erz verkauft, erhält einen kleinen Teil der Wertschöpfung. Deshalb versuchen viele Länder, selbst zu verarbeiten.", "Wo entsteht der meiste Wert: beim Rohstoff oder beim Endprodukt?")
mc("Welcher Sektor wächst, wenn sich ein Land von der Industrie- zur Dienstleistungsgesellschaft entwickelt?", ["tertiärer Sektor",
   "primärer Sektor", "sekundärer Sektor", "keiner"], 0,
   "Das beschreibt die Drei-Sektoren-Hypothese (nach Fourastié): erst Landwirtschaft, dann Industrie, dann Dienstleistungen.", "Dienstleistungen gehören zu welchem Sektor?")
calc("In einem Land arbeiten 2 Millionen Menschen in der Landwirtschaft, 8 Millionen in der Industrie und 30 Millionen in Dienstleistungen. "
     "Wie viel Prozent arbeiten im tertiären Sektor?", "75 %", "Gesamt 40 Millionen. 30 : 40 = 0,75 = 75 %.",
     "Rechne zuerst alle Beschäftigten zusammen.")
cloze("Arbeiten in einem Land 75 % der Menschen in Dienstleistungen, ist der ___ Sektor der größte. Landwirtschaft gehört zum ___ Sektor.",
      [["tertiäre", "tertiär", "dritte"], ["primären", "primär", "ersten"]],
      "Primär = Rohstoffe, sekundär = Industrie, tertiär = Dienstleistungen.", "Primär = Rohstoffe, sekundär = Industrie, tertiär = Dienstleistungen.")
mc("Was ist ein Global Player?", ["ein Unternehmen, das weltweit produziert und verkauft", "ein Fußballspieler im Ausland",
   "ein Computerspiel", "eine Weltkarte"], 0,
   "Viele große US-Konzerne, etwa aus der Technologie- und Getränkebranche, sind auf allen Kontinenten tätig.", "Global = weltweit.")
short("Wie heißt die Abgabe, die ein Staat auf eingeführte Waren erhebt?", ["Zoll", "Zölle", "Einfuhrzoll", "Importzoll"],
      "Zölle machen Importe teurer und schützen heimische Hersteller vor Konkurrenz.", "Vier Buchstaben.")
free("Vergleiche den Rust Belt und den Sun Belt der USA: Nenne je ein Merkmal und einen Grund für ihre unterschiedliche Entwicklung.",
     "Der Rust Belt im Nordosten war das alte Zentrum der Schwerindustrie (Stahl, Autos). Durch Konkurrenz aus dem Ausland und veraltete Werke "
     "gingen viele Arbeitsplätze verloren. Der Sun Belt im Süden wuchs durch warmes Klima, günstiges Land, Öl und neue Branchen wie Luftfahrt und Hightech.",
     ["Merkmal Rust Belt (alte Industrie, Niedergang)", "Merkmal Sun Belt (Wachstum) mit Grund"])
# ------------------------------------------------------------------ 9/10: Nord- und Zentralasien, Australien – Ressourcen und Konflikte
topic("ressourcen_konflikte")
mc("Welches ist das flächengrößte Land der Erde?", ["Russland", "Kanada", "China", "Australien"], 0,
   "Russland ist rund 17 Millionen km² groß, fast doppelt so groß wie die USA. Der größte Teil, Sibirien, liegt in Asien.",
   "Es reicht von der Ostsee bis zum Pazifik.")
mc("Wie heißt der riesige asiatische Teil Russlands östlich des Urals?", ["Sibirien", "Kasachstan", "Mongolei", "Kaukasus"], 0,
   "Sibirien reicht vom Ural bis zum Pazifik. Dort leben nur wenige Menschen, aber es gibt riesige Rohstoffvorkommen.", "Der Name beginnt mit S.")
multi("Welche Rohstoffe werden in Sibirien in großen Mengen gewonnen?", ["Erdöl", "Erdgas", "Nickel und andere Metalle", "Diamanten",
      "Kakao"], [0, 1, 2, 3],
      "Westsibirien ist eines der größten Erdöl- und Erdgasgebiete der Welt. In Norilsk wird Nickel, in Jakutien werden Diamanten gewonnen.",
      "Kakao wächst nur in den Tropen.")
mc("Was erschwert den Abbau von Rohstoffen in Sibirien besonders?", ["Dauerfrostboden, extreme Kälte und große Entfernungen",
   "tropische Hitze", "zu viele Einwohner", "fehlende Rohstoffe"], 0,
   "Straßen, Pipelines und Häuser müssen auf gefrorenem Boden gebaut werden. Arbeitskräfte und Material müssen über Tausende Kilometer kommen.",
   "Denke an das Klimadiagramm von Jakutsk.")
mc("Warum stehen viele Häuser in Sibirien auf Stelzen oder Pfählen?", ["Damit die Wärme des Hauses den Dauerfrostboden nicht auftaut.",
   "wegen Hochwasser durch Ebbe und Flut", "damit Bären nicht hineinkommen", "weil es dort Erdbeben gibt"], 0,
   "Taut der Boden unter einem Haus, wird er matschig und das Haus sackt ab. Luft unter dem Haus hält den Boden gefroren.", "Was passiert, wenn ein warmes Haus direkt auf gefrorenem Boden steht?")
tf("Wenn der Dauerfrostboden durch den Klimawandel auftaut, können Häuser, Straßen und Pipelines beschädigt werden.", True,
   "Richtig. Außerdem wird beim Auftauen Methan und CO₂ frei, was den Klimawandel weiter verstärkt.",
   "Was passiert mit gefrorenem Boden, wenn er auftaut?")
mc("Welche Bahnstrecke verbindet Moskau mit Wladiwostok am Pazifik?", ["Transsibirische Eisenbahn", "Orient-Express", "Baikal-Amur-Magistrale nach Berlin",
   "Seidenstraße"], 0,
   "Die Transsib ist rund 9300 km lang, die längste durchgehende Bahnstrecke der Welt. Eine Fahrt dauert etwa eine Woche.",
   "Trans = hindurch, durch Sibirien.")
mc("Welcher See in Sibirien ist der tiefste und älteste See der Erde?", ["Baikalsee", "Aralsee", "Kaspisches Meer", "Ladogasee"], 0,
   "Der Baikalsee ist über 1600 m tief und rund 25 Millionen Jahre alt. Er enthält etwa ein Fünftel des flüssigen Süßwassers an der Erdoberfläche.", "Er liegt im Süden Sibiriens nahe Irkutsk.")
mc("Welche Vegetationszone bedeckt große Teile Sibiriens?", ["Taiga (borealer Nadelwald)", "tropischer Regenwald", "Savanne", "Hartlaubwald"], 0,
   "Die Taiga ist der größte Waldgürtel der Erde. Holz ist eine wichtige Ressource Russlands.", "Es ist ein Nadelwald.")
mc("Welche Stadt in Nordsibirien ist für Nickelabbau und starke Luftverschmutzung bekannt?", ["Norilsk", "Sankt Petersburg", "Sotschi", "Kaliningrad"], 0,
   "Norilsk liegt nördlich des Polarkreises. Die Hütten stoßen viel Schwefeldioxid aus, rings um die Stadt sind Wälder abgestorben.", "Die Stadt liegt nördlich des Polarkreises.")
mc("Welches ist das größte Binnenland der Erde (ohne Zugang zum offenen Meer)?", ["Kasachstan", "Mongolei", "Schweiz", "Bolivien"], 0,
   "Kasachstan ist über 2,7 Millionen km² groß. Es liegt am Kaspischen Meer, das aber keinen Zugang zum Ozean hat.",
   "Es liegt in Zentralasien südlich von Russland.")
match("Ordne die Länder Zentralasiens einem typischen Merkmal zu.",
      [["Kasachstan", "größtes Binnenland der Erde, viel Erdöl und Uran"], ["Usbekistan", "Baumwollanbau mit Bewässerung am Amu Darja"],
       ["Turkmenistan", "große Erdgasvorkommen, viel Wüste (Karakum)"], ["Kirgisistan", "Hochgebirgsland im Tian Shan"]],
      "Alle fünf zentralasiatischen Staaten (mit Tadschikistan) waren bis 1991 Teil der Sowjetunion.", "Usbekistan liegt am Amu Darja.")
mc("Welches Gewässer ist der flächengrößte See der Erde?", ["Kaspisches Meer", "Baikalsee", "Bodensee", "Aralsee"], 0,
   "Das Kaspische Meer ist ein abflussloser Salzsee. Unter ihm und an seinen Ufern lagern Erdöl und Erdgas.",
   "Er heißt zwar Meer, ist aber ein See.")
mc("Worum geht es oft bei Wasserkonflikten in Zentralasien?", ["Oberlieger wollen Wasser im Winter für Strom, Unterlieger brauchen es im Sommer für die Felder.",
   "Alle Länder haben zu viel Wasser.", "Um Fischrechte im Pazifik.", "Um Schnee für Skigebiete."], 0,
   "Kirgisistan und Tadschikistan liegen im Gebirge am Oberlauf, Usbekistan und Kasachstan am Unterlauf mit großen Bewässerungsflächen.",
   "Oberlieger = Staat am Oberlauf eines Flusses.")
cloze("Ein Staat am Oberlauf eines Flusses heißt ___, ein Staat am Unterlauf heißt ___.",
      [["Oberlieger", "Oberanlieger"], ["Unterlieger", "Unteranlieger"]],
      "Der Oberlieger kann durch Staudämme bestimmen, wie viel Wasser beim Unterlieger ankommt. Das führt oft zu Konflikten.", "Ober- und Unterlauf eines Flusses.")
mc("Was ist eine Ethnie?", ["eine Gruppe mit gemeinsamer Sprache, Kultur, Geschichte und einem Zusammengehörigkeitsgefühl",
   "ein Staat mit Grenzen", "eine Religion", "eine Stadt"], 0,
   "In vielen Staaten leben mehrere Ethnien. In Russland gibt es zum Beispiel über 100 Volksgruppen.", "Griechisch éthnos = Volk.")
mc("Was versteht man unter „raumbezogener Identität“?", ["das Gefühl, mit einem Ort oder einer Region verbunden zu sein (Heimatgefühl)",
   "der Personalausweis", "die Postleitzahl", "die Größe eines Landes"], 0,
   "Menschen fühlen sich zum Beispiel als Thüringer, Erfurter oder Europäer. Bei indigenen Völkern ist das Land oft Teil ihrer Kultur und Religion.", "Denke an das Wort Heimat.")
mc("Was ist ein Konflikt im geografischen Sinn?", ["ein Gegensatz von Interessen verschiedener Gruppen, oft um Raum oder Ressourcen",
   "ein Unwetter", "eine Landkarte", "ein Erdbeben"], 0,
   "Konflikte können friedlich gelöst werden, z. B. durch Verhandlungen oder Verträge.")
order("Bring die Schritte einer Konfliktanalyse in eine sinnvolle Reihenfolge.",
      ["Konfliktgegenstand benennen", "beteiligte Akteure und ihre Interessen ermitteln", "Ursachen und Hintergründe klären",
       "Lösungsmöglichkeiten entwickeln und bewerten"],
      "Erst wenn klar ist, worum es geht und wer was will, kann man Lösungen sinnvoll bewerten.",
      "Beginne mit der Frage: Worum geht es?")
mc("Wie viele Menschen leben ungefähr in Australien?", ["rund 27 Millionen", "rund 270 Millionen", "rund 2,7 Millionen", "rund 1 Milliarde"], 0,
   "Australien ist etwa 21-mal so groß wie Deutschland, hat aber nur ein Drittel seiner Einwohner.", "Weniger als Deutschland.")
mc("Wo leben die meisten Menschen in Australien?", ["in Städten an der Küste, vor allem im Südosten", "im Outback", "in der Mitte am Uluru",
   "auf dem Great Barrier Reef"], 0,
   "Sydney, Melbourne und Brisbane liegen an der feuchteren Ostküste. Das trockene Innere (Outback) ist fast menschenleer.", "Im Inneren ist es sehr trocken.")
mc("Wie heißt die Hauptstadt Australiens?", ["Canberra", "Sydney", "Melbourne", "Perth"], 0,
   "Canberra wurde als Kompromiss zwischen Sydney und Melbourne geplant und gebaut.", "Es ist nicht die größte Stadt.")
mc("Wie nennt man das trockene, dünn besiedelte Innere Australiens?", ["Outback", "Downtown", "Prärie", "Tundra"], 0,
   "Das Outback besteht aus Wüsten, Halbwüsten und Trockensavannen. Australien ist der trockenste bewohnte Kontinent.", "Back = hinten, out = draußen.")
mc("Was ist das Great Artesian Basin?", ["ein riesiges Grundwasserbecken, aus dem Wasser durch eigenen Druck nach oben steigt",
   "ein Korallenriff", "ein Gebirge", "eine Bucht bei Sydney"], 0,
   "Artesisches Wasser steigt in Brunnen von selbst auf. Es ermöglicht im trockenen Inland Viehzucht.",
   "Artesisch heißt: Das Wasser steht unter Druck.")
multi("Welche Bodenschätze baut Australien in großen Mengen ab?", ["Eisenerz", "Kohle", "Bauxit", "Lithium", "Kaffee"], [0, 1, 2, 3],
      "Australien ist einer der größten Rohstoffexporteure der Welt. Kaffee ist kein Bodenschatz.", "Kaffee ist kein Bodenschatz.")
mc("Welches Land ist der wichtigste Abnehmer australischer Rohstoffe wie Eisenerz?", ["China", "Island", "Portugal", "Chile"], 0,
   "Chinas Stahlindustrie braucht riesige Mengen Eisenerz, vor allem aus Westaustralien (Pilbara).", "Das Land hat die größte Stahlproduktion der Welt.")
mc("Was bedeutet „Fly-in-fly-out“ im australischen Bergbau?", ["Arbeitskräfte fliegen für mehrere Wochen zur Mine und dann wieder nach Hause.",
   "Erz wird mit Flugzeugen exportiert.", "Minen werden aus der Luft gesprengt.", "Touristen fliegen über die Minen."], 0,
   "Die Minen liegen weit von den Städten entfernt. Statt neuer Städte gibt es Wohncamps, in denen die Arbeiter schichtweise leben.", "Fly = fliegen.")
mc("Wer sind die Aborigines?", ["Ureinwohner Australiens, die seit mindestens 50 000 Jahren dort leben", "Einwanderer aus England",
   "Bergleute aus China", "Touristen"], 0,
   "Aborigines und Torres-Strait-Insulaner sind die indigene Bevölkerung Australiens. Heute machen sie nur wenige Prozent der Bevölkerung aus.",
   "Lateinisch ab origine = von Anfang an.")
mc("Was ist der Uluru für die Aborigines der Region (Anangu)?", ["ein heiliger Ort", "ein Bergwerk", "ein Hafen", "eine Hauptstadt"], 0,
   "Seit 2019 ist das Besteigen des Uluru verboten, aus Respekt vor seiner Bedeutung für die Anangu.", "Klettern auf den Berg ist seit 2019 verboten.")
tf("Australien galt nach der Besiedlung durch Briten lange rechtlich als „Niemandsland“ (terra nullius), obwohl dort Menschen lebten.", True,
   "Richtig. Erst 1992 entschied das Oberste Gericht im Fall Mabo, dass Ureinwohner Rechte an ihrem Land haben können.")
mc("Worum geht es bei Landrechtskonflikten zwischen Bergbaufirmen und Aborigines?", ["Rohstoffe liegen oft unter Land, das für Aborigines heilig oder Lebensgrundlage ist.",
   "Um die Höhe von Hochhäusern in Sydney.", "Um Fischfang im Atlantik.", "Um Fußballstadien."], 0,
   "2020 wurden bei einer Minenerweiterung jahrtausendealte Felsunterkünfte in der Juukan-Schlucht gesprengt. Das löste große Empörung aus.", "Wo liegen die Rohstoffe?")
mc("Was bedroht das Great Barrier Reef besonders?", ["Korallenbleiche durch zu warmes Meerwasser", "zu viel Schnee", "Vulkanausbrüche",
   "zu kaltes Wasser im Sommer"], 0,
   "Bei zu warmem Wasser stoßen Korallen die Algen ab, die ihnen Farbe und Nahrung geben. Das Riff ist das größte der Welt.",
   "Denke an den Klimawandel.")
mc("Welches Gebirge liegt an der Ostküste Australiens und hält feuchte Luft vom Pazifik ab?", ["Great Dividing Range", "Ural", "Rocky Mountains",
   "Atlas"], 0, "Östlich davon ist es feucht (Luv), westlich trocken (Lee). Deshalb leben die meisten Menschen an der Ostküste.", "Divide = teilen. Das Gebirge trennt Küste und Inland.")
mc("Wo wird in Australien besonders um Wasser gestritten?", ["im Murray-Darling-Becken zwischen Bewässerungslandwirtschaft und Natur",
   "am Südpol", "auf Tasmanien um Schnee", "in Sydney um Meerwasser"], 0,
   "Bauern, Städte und Feuchtgebiete brauchen das Wasser der Flüsse. In Dürrejahren reicht es nicht für alle.", "Es ist das größte Flusssystem Australiens.")
tf("Australien liegt auf der Südhalbkugel. Deshalb ist dort im Dezember Sommer.", True,
   "Richtig. Weihnachten feiert man in Australien oft bei über 30 °C.", "Denke an die Jahreszeiten auf der Südhalbkugel.")
short("Wie heißt der gefrorene Boden, der in Sibirien auch im Sommer in der Tiefe nicht auftaut?",
      ["Dauerfrostboden", "Permafrost", "Permafrostboden"],
      "Im Sommer taut nur eine dünne Schicht oben auf. Darunter bleibt der Boden das ganze Jahr gefroren.", "Er ist „dauernd“ gefroren.")
short("Wie heißt der heilige Berg der Anangu in der Mitte Australiens?", ["Uluru", "Ayers Rock"],
      "Der Uluru (englisch früher Ayers Rock) ist ein Inselberg aus Sandstein, der rot leuchtet.", "Der Name beginnt mit U.")
image("Tippe auf China, den größten Abnehmer australischer Rohstoffe.", "karte_suedostasien", "cn",
      "China ist das Land mit der größten Stahlproduktion der Welt und braucht dafür viel Eisenerz und Kohle.", "Es ist das Land mit der größten Stahlproduktion.")
match("Ordne den Rohstoff dem Gebiet zu, in dem er in großen Mengen gewonnen wird.",
      [["Erdgas", "Jamal-Halbinsel in Westsibirien"], ["Eisenerz", "Pilbara in Westaustralien"], ["Diamanten", "Jakutien in Ostsibirien"],
       ["Uran", "Kasachstan"]],
      "Russland, Kasachstan und Australien gehören zu den wichtigsten Rohstofflieferanten der Welt.")
multi("Welche Probleme kann Rohstoffabbau in entlegenen Gebieten verursachen?", ["Zerstörung von Natur und Landschaft",
      "Verschmutzung von Boden, Wasser und Luft", "Konflikte mit indigenen Bewohnern", "Abkühlung des Weltklimas"], [0, 1, 2],
      "Abbau bringt Geld und Arbeitsplätze, aber auch ökologische und soziale Folgen. Man muss beides abwägen.", "Denke an Natur, Umwelt und Menschen.")
mc("Wie nennt man das Potenzial einer Region an nutzbaren Rohstoffen, Wasser, Boden und Energie?", ["Ressourcenpotenzial",
   "Bevölkerungspyramide", "Klimadiagramm", "Maßstab"], 0,
   "Der Lehrplan verlangt, das Ressourcenpotenzial einzuschätzen und die Eingriffe ökonomisch und ökologisch zu bewerten.")
cloze("Wenn eine Bergbaufirma Arbeitsplätze schafft, ist das ein ___ Vorteil. Wenn dabei Wälder zerstört werden, ist das ein ___ Nachteil.",
      [["ökonomischer", "wirtschaftlicher", "ökonomisch"], ["ökologischer", "ökologisch"]],
      "Ökonomisch = wirtschaftlich, ökologisch = die Umwelt betreffend. Gute Bewertungen betrachten beide Seiten und auch soziale Folgen.", "Ökonomisch = wirtschaftlich, ökologisch = die Umwelt betreffend.")
tf("Die meisten Menschen in Sibirien leben entlang der Transsibirischen Eisenbahn im Süden.", True,
   "Richtig. Im Süden ist das Klima etwas milder, und die Bahn verbindet die Städte wie Nowosibirsk und Irkutsk.")
mc("Welches Tier wurde in Australien eingeschleppt und wurde zur Plage?", ["Kaninchen", "Känguru", "Koala", "Schnabeltier"], 0,
   "Im 19. Jahrhundert wurden Kaninchen ausgesetzt. Ohne natürliche Feinde vermehrten sie sich explosionsartig und fraßen Weideland kahl.",
   "Die anderen drei Tiere sind in Australien heimisch.")
mc("Was sind die Kasachische Steppe und die Karakum in Zentralasien?", ["Steppe ist Grasland, die Karakum ist eine Wüste.",
   "Beides sind Gebirge.", "Beides sind Seen.", "Beides sind Regenwälder."], 0,
   "Zentralasien liegt weit vom Meer entfernt. Das kontinentale, trockene Klima lässt nur Steppen, Halbwüsten und Wüsten zu.", "Kum heißt Sand.")
calcs("Australien ist rund 7 700 000 km² groß und hat rund 27 Millionen Einwohner. Wie viele Einwohner leben dort durchschnittlich auf einem km²? Runde auf eine Stelle nach dem Komma.",
      ["3,5", "3,5 Einwohner je km²", "3,5 Einwohner pro km²", "3,5 Einwohner/km²", "3,5 EW/km²", "3,5 Einwohner"], "27 000 000 : 7 700 000 ≈ 3,5 Einwohner je km². In Deutschland sind es rund 235.",
     "Bevölkerungsdichte = Einwohner geteilt durch Fläche.")
mc("Was sagt die Bevölkerungsdichte aus?", ["wie viele Menschen im Durchschnitt auf einem Quadratkilometer leben", "wie alt die Menschen sind",
   "wie viele Kinder geboren werden", "wie groß die Städte sind"], 0,
   "Sie ist ein Durchschnitt. In Australien leben auf manchen Küstenflächen sehr viele, im Outback fast keine Menschen.",
   "Einwohner pro Fläche.")
tf("Russland liegt teils in Europa und teils in Asien.", True,
   "Richtig. Die Grenze bildet vor allem das Uralgebirge. Die meisten Russen leben im europäischen Teil.", "Denke an den Ural.")
mc("Warum ist Erdgas aus Sibirien für viele Länder wichtig, aber umstritten?", ["Es ist ein großer Energielieferant, macht Abnehmer aber abhängig.",
   "Es ist erneuerbar.", "Es setzt beim Verbrennen kein CO₂ frei.", "Es wird nur in Sibirien verbraucht."], 0,
   "Abhängigkeit von wenigen Lieferländern kann wirtschaftlich und politisch riskant sein. Deshalb streben viele Länder nach breiter gestreuten Bezugsquellen und erneuerbaren Energien.",
   "Erdgas ist ein fossiler Energieträger.")
free("Bewerte den Eisenerzabbau in Westaustralien aus ökonomischer, ökologischer und sozialer Sicht. Nenne je einen Gesichtspunkt.",
     "Ökonomisch bringt er Australien hohe Exporteinnahmen und gut bezahlte Arbeitsplätze. Ökologisch zerstören riesige Tagebaue Landschaft "
     "und Lebensräume und verbrauchen viel Wasser. Sozial kann er heilige Stätten der Aborigines bedrohen. Fly-in-fly-out-Arbeit belastet Familien.",
     ["ökonomischer Gesichtspunkt", "ökologischer und sozialer Gesichtspunkt"])
# ------------------------------------------------------------------ 9/10: Aralsee-Syndrom und Wassernutzung
topic("aralsee")
mc("Wo liegt der Aralsee?", ["in Zentralasien zwischen Kasachstan und Usbekistan", "in Sibirien am Polarkreis", "in Australien", "in Südamerika"], 0,
   "Der Aralsee liegt in einem abflusslosen Becken in den Wüsten Zentralasiens. Der Norden gehört zu Kasachstan, der Süden zu Usbekistan.",
   "Er liegt östlich des Kaspischen Meeres.")
mc("Welche zwei Flüsse speisen den Aralsee?", ["Amu Darja und Syr Darja", "Wolga und Ural", "Ob und Jenissei", "Euphrat und Tigris"], 0,
   "Beide Flüsse kommen aus den Hochgebirgen Pamir und Tian Shan und werden von Schnee- und Gletscherschmelze gespeist.",
   "Beide Namen enden auf „Darja“ (Fluss).")
tf("Der Aralsee hat keinen Abfluss zum Meer.", True,
   "Richtig. Er ist ein Endsee. Sein Wasserstand hängt nur davon ab, wie viel zufließt und wie viel verdunstet.",
   "Wohin kann das Wasser in einer Wüste ohne Abfluss nur verschwinden?")
mc("Welchen Rang hatte der Aralsee um 1960 unter den größten Seen der Erde (nach Fläche)?", ["etwa Platz 4", "Platz 1", "Platz 50", "Platz 100"], 0,
   "Mit rund 68 000 km² war er fast so groß wie Bayern. Heute ist nur noch ein kleiner Teil davon übrig.")
mc("Was war die Hauptursache für das Austrocknen des Aralsees?", ["Den Zuflüssen wurde für die Bewässerung von Baumwollfeldern viel Wasser entnommen.",
   "Ein Erdbeben hat den See auslaufen lassen.", "Der Meeresspiegel ist gesunken.", "Es hat mehr geregnet."], 0,
   "Ab etwa 1960 baute die Sowjetunion riesige Bewässerungsflächen für Baumwolle und Reis. Kaum noch Wasser erreichte den See.",
   "Welche Pflanze nannte man dort „weißes Gold“?")
short("Welche Nutzpflanze wurde am Amu Darja und Syr Darja vor allem angebaut und als „weißes Gold“ bezeichnet?", ["Baumwolle"],
      "Baumwolle braucht in der Wüste sehr viel Bewässerungswasser.", "Daraus macht man T-Shirts und Jeans.")
mc("Wie heißt der lange Kanal, der Wasser vom Amu Darja nach Turkmenistan ableitet?", ["Karakum-Kanal", "Panamakanal", "Suezkanal",
   "Mittellandkanal"], 0,
   "Der Karakum-Kanal ist über 1000 km lang und weitgehend unbefestigt. Viel Wasser versickert oder verdunstet unterwegs.",
   "Er ist nach der Wüste benannt, durch die er fließt.")
multi("Warum geht in den Bewässerungskanälen am Aralsee viel Wasser verloren?", ["Die Kanäle sind oft nicht abgedichtet, Wasser versickert.",
      "In der Hitze verdunstet viel Wasser.", "Es wird oft mit Überflutung statt sparsam bewässert.", "Die Fische trinken das Wasser."], [0, 1, 2],
      "Nur ein Teil des entnommenen Wassers erreicht die Pflanzen. Moderne Techniken könnten viel Wasser sparen.", "Denke an Hitze und Boden.")
mc("Was geschah mit dem Salzgehalt des Restsees?", ["Er stieg stark an.", "Er sank auf null.", "Er blieb gleich.", "Der See wurde zu Süßwasser."], 0,
   "Wenn Wasser verdunstet, bleibt das Salz zurück. Im Südteil ist das Wasser heute salziger als das Meer.", "Was bleibt zurück, wenn Wasser verdunstet?")
mc("Welche Folge hatte das Austrocknen für die Fischerei?", ["Die meisten Fischarten starben aus, die Fischerei brach zusammen.",
   "Es gab viel mehr Fische.", "Man fing nur noch Wale.", "Die Fischerei wurde wichtiger."], 0,
   "Früher lebten Zehntausende Menschen vom Fischfang. Die Häfen liegen heute weit vom Wasser entfernt.", "Fische brauchen Wasser mit wenig Salz.")
mc("Wofür ist der ehemalige Hafenort Muynak (Moʻynoq) in Usbekistan bekannt?", ["für einen Schiffsfriedhof in der Wüste",
   "für Skigebiete", "für einen Tiefseehafen", "für Regenwald"], 0,
   "Verrostete Fischerboote liegen dort im Sand, viele Kilometer vom heutigen Ufer entfernt.", "Schiffe liegen dort auf dem Trockenen.")
multi("Welche Folgen hat das Austrocknen für die Gesundheit der Menschen in der Region?", ["Atemwegserkrankungen durch Salz- und Staubstürme",
      "belastetes Trinkwasser", "Krankheiten durch Rückstände von Pflanzenschutzmitteln im Staub", "bessere Luft durch mehr Wind"], [0, 1, 2],
      "Vom trockenen Seeboden weht der Wind Salz, Staub und Pestizidreste. Besonders betroffen ist die Region Karakalpakstan.", "Was weht vom trockenen Seeboden herüber?")
mc("Wie hat sich das Klima rund um den Aralsee verändert?", ["Es ist kontinentaler geworden: heißere Sommer, kältere Winter.",
   "Es ist tropisch geworden.", "Es regnet jetzt jeden Tag.", "Es hat sich nichts verändert."], 0,
   "Der große See hatte die Temperaturen ausgeglichen wie ein kleines Meer. Diese Wirkung ist weitgehend verloren.",
   "Denke an See- und Landklima.")
short("Wie heißt die neue Wüste, die auf dem ausgetrockneten Seeboden des Aralsees entstanden ist?", ["Aralkum", "Aralkum-Wüste"],
      "Aralkum heißt etwa „Aral-Sand“. Sie gilt als jüngste Wüste der Erde.", "Vergleiche mit Karakum und Kysylkum.")
mc("Was bewirkte der Kok-Aral-Damm (fertig 2005)?", ["Der nördliche Teil des Sees (Kleiner Aral) füllt sich wieder, die Fischerei erholt sich.",
   "Der ganze See trocknete sofort aus.", "Der See wurde zum Meer.", "Er leitet Wasser nach China."], 0,
   "Kasachstan baute mit Unterstützung der Weltbank einen Damm. Das Wasser des Syr Darja bleibt jetzt im Kleinen Aral. Der Südteil profitiert davon aber nicht.",
   "Kok-Aral liegt im kasachischen Norden.")
tf("Der Kok-Aral-Damm hat den ganzen Aralsee gerettet.", False,
   "Falsch. Er stabilisiert nur den nördlichen Kleinen Aral. Der südliche Große Aral schrumpft weiter, sein Ostbecken war 2014 völlig trocken.", "Der Damm liegt im Norden.")
mc("Was ist ein Syndrom in der Geografie?", ["ein typisches Muster von Umweltproblemen, die durch menschliches Handeln entstehen und sich gegenseitig verstärken",
   "eine Krankheit von Pflanzen", "ein Klimadiagramm", "eine Landkarte"], 0,
   "Der Begriff kommt aus der Medizin: ein Krankheitsbild mit mehreren Symptomen. Hier sind es „Krankheitsbilder der Erde“.",
   "Denke an die Medizin.")
mc("Wofür steht das „Aralsee-Syndrom“ allgemein?", ["Umweltschäden durch große, geplante Eingriffe in die Natur, z. B. Staudämme und Bewässerungsprojekte",
   "Übernutzung von Weideland durch arme Bauern", "ungeplantes Wachstum von Städten", "Massentourismus an Küsten"], 0,
   "Großprojekte werden von oben geplant. Ihre Nebenwirkungen auf Natur und Menschen wurden oft nicht bedacht.", "Großprojekte, die von oben geplant werden.")
match("Ordne jedes Syndrom seinem typischen Kernproblem zu.",
      [["Aralsee-Syndrom", "Umweltschäden durch Großprojekte wie Staudämme und Bewässerung"],
       ["Sahel-Syndrom", "Übernutzung von Böden durch arme Bevölkerung in Trockengebieten"],
       ["Favela-Syndrom", "ungeregelte Verstädterung mit Elendsvierteln"],
       ["Dust-Bowl-Syndrom", "industrielle Landwirtschaft, die Böden zerstört"]],
      "Syndrome sind nach typischen Beispielregionen benannt, treten aber weltweit auf.",
      "Denke an die Namen: Sahelzone, Favelas, Dust Bowl in den USA.")
mc("Was zeigt ein Syndromgeflecht (Beziehungsgeflecht)?", ["Ursachen und Folgen als Pfeile zwischen den Bereichen von Natur und Gesellschaft",
   "nur eine Karte mit Ländern", "nur Klimawerte", "die Bevölkerungspyramide"], 0,
   "Pfeile verbinden zum Beispiel „Bewässerung“, „Wasserstand“, „Salzgehalt“ und „Fischerei“. So werden Wechselwirkungen sichtbar.", "Ein Geflecht besteht aus vielen Verbindungen.")
order("Bring die Wirkungskette am Aralsee in die richtige Reihenfolge.",
      ["Wasser wird für Baumwollfelder aus den Flüssen entnommen", "weniger Wasser fließt in den See", "der Seespiegel sinkt und der Salzgehalt steigt",
       "Fische sterben, die Fischerei bricht zusammen"],
      "Ein Eingriff löst eine Kette von Folgen aus. Das ist typisch für ein Syndrom.", "Beginne bei der Ursache auf den Feldern.")
order("Bring eine zweite Wirkungskette in die richtige Reihenfolge.",
      ["Der Seeboden fällt trocken", "Salz und Pestizidreste liegen offen", "Stürme tragen Staub über das Land",
       "Böden versalzen und Menschen erkranken"],
      "Der Staub kann Hunderte Kilometer weit getragen werden und belastet Felder und Gesundheit.", "Beginne mit dem trockenen Seeboden.")
mc("Warum versalzen viele Bewässerungsfelder am Amu Darja?", ["In der Hitze verdunstet das Wasser, die gelösten Salze bleiben im Boden.",
   "Man düngt mit Meersalz.", "Es regnet Salzwasser.", "Die Felder liegen unter dem Meer."], 0,
   "Ohne ausreichende Entwässerung steigt Grundwasser auf, verdunstet und hinterlässt Salzkrusten. Die Erträge sinken.")
multi("Welche Maßnahmen könnten den Wasserverbrauch in der Region senken?", ["Tröpfchenbewässerung", "Kanäle abdichten",
      "weniger wasserintensive Pflanzen anbauen", "noch mehr Baumwolle in der Wüste anbauen"], [0, 1, 2],
      "Tröpfchenbewässerung bringt das Wasser direkt an die Wurzeln und spart viel Wasser.", "Weniger Verlust und weniger Bedarf.")
mc("Was ist Tröpfchenbewässerung?", ["Wasser wird über Schläuche tropfenweise direkt an die Pflanzenwurzeln gebracht.",
   "Man wartet auf Regen.", "Felder werden komplett überflutet.", "Man sprüht Wasser in die Luft."], 0,
   "So verdunstet und versickert viel weniger Wasser als bei der Überflutung ganzer Felder.", "Der Name verrät die Methode.")
mc("Warum ist eine Lösung für den Aralsee nur gemeinsam möglich?", ["Die Flüsse fließen durch mehrere Staaten, die alle Wasser nutzen.",
   "Weil der See in Europa liegt.", "Weil nur ein Land Wasser braucht.", "Weil es keine Grenzen gibt."], 0,
   "Amu Darja und Syr Darja durchfließen Tadschikistan, Kirgisistan, Afghanistan (am Oberlauf), Turkmenistan, Usbekistan und Kasachstan.",
   "Denke an Ober- und Unterlieger.")
tf("Die Baumwolle vom Aralsee wurde auch für Kleidung exportiert. Verbraucher in anderen Ländern nutzen also indirekt Wasser aus der Region.", True,
   "Richtig. Das nennt man virtuelles Wasser: Das Wasser, das zur Herstellung verbraucht wurde, steckt unsichtbar im Produkt.")
mc("Was versteht man unter virtuellem Wasser?", ["das Wasser, das zur Herstellung eines Produktes verbraucht wurde", "Wasser in Computerspielen",
   "Grundwasser unter Wüsten", "Wasser in Wolken"], 0,
   "Für ein Baumwoll-T-Shirt werden je nach Anbaugebiet rund 2000 bis 3000 Liter Wasser veranschlagt.", "Virtuell = nicht sichtbar.")
calcs("Für ein Baumwoll-T-Shirt werden etwa 2,5 Tausend Liter Wasser veranschlagt. Wie viele Tausend Liter sind das für 4 T-Shirts?",
      ["10 Tausend", "10 Tausend Liter", "10000", "10000 Liter", "10000 l"],
     "4 · 2,5 Tausend Liter = 10 Tausend Liter, also 10 000 Liter.", "Multipliziere.")
calcs("Ein Kanal leitet 100 Kubikmeter Wasser pro Sekunde ab. 40 % davon versickern oder verdunsten unterwegs. Wie viele Kubikmeter pro Sekunde kommen auf den Feldern an?",
      ["60", "60 m³", "60 m³/s", "60 Kubikmeter"], "40 % von 100 sind 40. 100 − 40 = 60 m³ pro Sekunde.", "Ziehe den Verlust ab.")
calcs("Ein See hatte eine Fläche von 60 Tausend km². Er ist um drei Viertel geschrumpft. Wie viele Tausend km² sind übrig?",
      ["15 Tausend", "15 Tausend km²", "15000", "15000 km²"],
     "Ein Viertel bleibt übrig: 60 : 4 = 15 Tausend km².", "Wenn drei Viertel weg sind, bleibt ein Viertel.")
mc("Welche Pflanze wird auf dem trockenen Seeboden gepflanzt, um Staubstürme zu bremsen?", ["Saxaul, ein Wüstenstrauch", "Bananen",
   "Reis", "Kaffee"], 0,
   "Saxaul verträgt Trockenheit und Salz. Seine Wurzeln halten den Boden fest.", "Es muss eine sehr genügsame Wüstenpflanze sein.")
mc("Welche Hochgebirge sind die „Wasserschlösser“ für den Aralsee?", ["Pamir und Tian Shan", "Alpen und Pyrenäen", "Anden und Rocky Mountains",
   "Ural und Kaukasus"], 0,
   "Schnee und Gletscher dieser Gebirge speisen Amu Darja und Syr Darja. Durch den Klimawandel schrumpfen die Gletscher.", "Die beiden Gebirge liegen in Tadschikistan und Kirgisistan.")
mc("Welcher See ist ein weiteres Beispiel für einen stark geschrumpften See durch Wasserentnahme und Dürre?", ["Tschadsee in Afrika",
   "Bodensee", "Baikalsee", "Genfer See"], 0,
   "Auch der Tschadsee ist seit den 1960er-Jahren stark geschrumpft, durch Dürren und Bewässerung.", "Ein See in der Sahelzone.")
cloze("Am Aralsee wurde Wasser aus den Flüssen ___ und ___ für die Bewässerung von Baumwolle entnommen.",
      [["Amu Darja", "Amudarja", "Syr Darja", "Syrdarja"], ["Syr Darja", "Syrdarja", "Amu Darja", "Amudarja"]],
      "Beide Flüsse zusammen brachten früher jedes Jahr große Mengen Wasser in den See.", "Beide enden auf „Darja“.")
cloze("Verdunstet Wasser, bleibt das ___ zurück. Deshalb stieg der ___gehalt des Aralsees stark an.",
      [["Salz", "Salze"], ["Salz"]], "Das Salz konzentriert sich im immer kleineren Restsee.")
tf("Ein Syndrom beschreibt nur eine einzige Ursache und eine einzige Folge.", False,
   "Falsch. Ein Syndrom besteht aus vielen Symptomen, die sich gegenseitig beeinflussen und oft verstärken.", "Denke an ein Geflecht.")
mc("Welche Sphäre ist betroffen, wenn der Salzgehalt im Seewasser steigt?", ["Hydrosphäre", "Atmosphäre", "Lithosphäre", "Wirtschaft"], 0,
   "Die Hydrosphäre ist die Wasserhülle der Erde. In einem Syndromgeflecht ordnet man Symptome solchen Sphären zu.", "Hydro = Wasser.")
match("Ordne die Symptome am Aralsee der passenden Sphäre zu.",
      [["Salzgehalt im See steigt", "Hydrosphäre"], ["Staubstürme nehmen zu", "Atmosphäre"], ["Böden versalzen", "Pedosphäre"],
       ["Fischarten sterben aus", "Biosphäre"]],
      "Pedo = Boden, Bio = Leben, Atmo = Dampf, Luft, Hydro = Wasser.", "Pedosphäre = Bodenhülle.")
mc("Welche Folge hatte das Austrocknen für die Wirtschaft der Uferorte?", ["Arbeitslosigkeit und Abwanderung", "Wirtschaftsboom durch Fischerei",
   "Mehr Schiffbau", "Neue Häfen"], 0,
   "Ohne Fischfang und Fischverarbeitung verloren viele Menschen ihre Arbeit und zogen weg.")
tf("Die Probleme am Aralsee waren schon früh absehbar, wurden aber zugunsten der Baumwollproduktion in Kauf genommen.", True,
   "Richtig. Planer wussten, dass der See schrumpfen würde. Die Baumwolle war wirtschaftlich wichtiger. Das ist typisch für das Aralsee-Syndrom.")
mc("Was bedeutet „Monokultur“ beim Baumwollanbau?", ["auf großen Flächen wird jahrelang nur eine Pflanze angebaut", "jedes Jahr eine andere Pflanze",
   "Anbau im Wald", "Anbau nur für die eigene Familie"], 0,
   "Monokulturen laugen den Boden aus und brauchen viel Dünger und Pflanzenschutzmittel.", "Mono = eins.")
mc("Was ist ein Endsee?", ["ein See ohne Abfluss, aus dem Wasser nur verdunsten kann", "der letzte See eines Gebirges",
   "ein See am Ende einer Straße", "ein zugefrorener See"], 0,
   "Beispiele sind der Aralsee, das Kaspische Meer und das Tote Meer. Endseen sind meist salzig.", "End = Ende des Flusslaufs.")
multi("Welche Interessen stehen beim Wasser in der Aralsee-Region gegeneinander?", ["Bewässerung für Landwirtschaft", "Wasserkraft in den Gebirgsländern",
      "Erhalt des Sees und der Fischerei", "Schneeproduktion für Skigebiete in Europa"], [0, 1, 2],
      "Unterschiedliche Nutzer und Staaten konkurrieren um dasselbe Flusswasser.", "Landwirtschaft, Energie, Natur …")
mc("Was macht ein „Internationaler Fonds zur Rettung des Aralsees“?", ["Die Anrainerstaaten arbeiten zusammen und finanzieren Projekte gegen die Folgen.",
   "Er kauft den See.", "Er baut einen neuen See in Europa.", "Er verbietet jede Landwirtschaft."], 0,
   "Seit 1993 versuchen die zentralasiatischen Staaten, gemeinsam Lösungen zu finden. Die Umsetzung ist aber schwierig.")
mc("Welche Staaten teilen sich heute das Ufer des Aralsees?", ["Kasachstan und Usbekistan", "Russland und China", "Iran und Irak",
   "Mongolei und Kirgisistan"], 0,
   "Der Kleine Aral im Norden liegt in Kasachstan, der Große Aral im Süden zum großen Teil in Usbekistan.", "Beide Ländernamen enden auf -stan.")
tf("Seit dem Bau des Kok-Aral-Damms ist der Salzgehalt im Kleinen Aral wieder gesunken.", True,
   "Richtig. Mehr Süßwasser vom Syr Darja verdünnt das Salz. Einige Fischarten sind zurückgekehrt.", "Mehr Zufluss bedeutet mehr Süßwasser.")
mc("Welches Ziel hatte die Sowjetunion mit dem Ausbau der Bewässerung in Zentralasien?", ["unabhängig von Baumwollimporten zu werden und viel zu exportieren",
   "den Aralsee zu vergrößern", "Tourismus zu fördern", "Wälder zu pflanzen"], 0,
   "Die Planwirtschaft setzte feste Produktionsziele. Die Folgen für den See galten als hinnehmbar.", "Denke an das „weiße Gold“.")
order("Ordne die Ereignisse am Aralsee zeitlich.", ["Ausbau der Bewässerung in den 1960er-Jahren", "Teilung in Kleinen und Großen Aral um 1987",
      "Bau des Kok-Aral-Damms (fertig 2005)", "das Ostbecken des Großen Arals fällt ganz trocken (2014)"],
      "Der See schrumpfte über Jahrzehnte. Erst spät begannen Rettungsmaßnahmen für den Nordteil.", "Beginne mit der Ursache.")
free("Zeichne in Worten ein kleines Syndromgeflecht zum Aralsee: Nenne mindestens vier Elemente und beschreibe, wie sie verbunden sind.",
     "Ausbau der Bewässerung → weniger Zufluss → Seespiegel sinkt → Salzgehalt steigt → Fische sterben → Fischerei bricht zusammen → Arbeitslosigkeit "
     "und Abwanderung. Außerdem: Seespiegel sinkt → Seeboden fällt trocken → Staubstürme → Böden versalzen und Menschen erkranken.",
     ["mindestens vier sinnvolle Elemente", "richtige Ursache-Folge-Verbindungen"])
# ------------------------------------------------------------------ 9/10: Böden – Bodenbildung und Bodentypen
topic("boden")
mc("Was ist Boden im geografischen Sinn?", ["die oberste, belebte und verwitterte Schicht der Erdkruste", "nur das Gestein tief unter der Erde",
   "die Luft über dem Acker", "das Wasser im Meer"], 0,
   "Boden besteht aus Mineralen, Humus, Wasser, Luft und Lebewesen. Man nennt diese Hülle der Erde auch Pedosphäre.", "Pedosphäre = Bodenhülle.")
multi("Woraus besteht ein Boden?", ["mineralische Teilchen aus verwittertem Gestein", "Humus", "Wasser und Luft in den Poren", "Bodenlebewesen",
      "flüssiges Magma"], [0, 1, 2, 3],
      "Ein guter Ackerboden besteht etwa zur Hälfte aus festen Stoffen und zur Hälfte aus Poren mit Wasser und Luft.", "Feste Teile und Poren.")
match("Ordne die Arten der Verwitterung zu.",
      [["physikalische Verwitterung", "Frost sprengt das Gestein auseinander"], ["chemische Verwitterung", "Regenwasser mit Kohlensäure löst Kalkstein"],
       ["biologische Verwitterung", "Pflanzenwurzeln wachsen in Gesteinsspalten"]],
      "Verwitterung ist der erste Schritt der Bodenbildung: Aus festem Gestein wird lockeres Material.",
      "Physikalisch = mechanisch zerkleinern, chemisch = umwandeln oder lösen.")
mc("Was ist Frostsprengung?", ["Wasser gefriert in Gesteinsritzen, dehnt sich aus und sprengt das Gestein", "Sprengung im Steinbruch",
   "Schmelzen von Gletschern", "Lava kühlt ab"], 0,
   "Eis hat etwa 9 % mehr Volumen als Wasser. Häufiger Wechsel von Frost und Tauen zerlegt Gestein besonders schnell.", "Eis braucht mehr Platz als Wasser.")
multi("Welche Faktoren bestimmen, welcher Boden entsteht?", ["Ausgangsgestein", "Klima", "Relief (Hangneigung)", "Pflanzen und Tiere", "Zeit",
      "die Postleitzahl"], [0, 1, 2, 3, 4],
      "Auch Wasser und der Mensch beeinflussen die Bodenbildung. Zusammen heißen sie bodenbildende Faktoren.", "Gestein, Wetter über lange Zeit, Lebewesen …")
mc("Was ist Humus?", ["abgestorbene und umgewandelte organische Substanz im Boden", "ein Gestein", "ein Dünger aus Plastik",
   "Sand am Meeresstrand"], 0,
   "Humus entsteht aus Laub, Wurzeln und toten Tieren. Er färbt den Boden dunkel, speichert Wasser und Nährstoffe.", "Er macht Boden dunkel.")
mc("Was versteht man unter Humifizierung?", ["den Aufbau von Humusstoffen aus abgestorbenem Pflanzenmaterial",
   "den vollständigen Abbau zu Mineralstoffen", "das Austrocknen des Bodens", "die Bildung von Gestein"], 0,
   "Bei der Humifizierung entstehen dunkle, beständige Huminstoffe. Sie bleiben lange im Boden.", "Humifizierung = Humus bilden.")
mc("Was versteht man unter Mineralisierung?", ["den vollständigen Abbau organischer Stoffe zu Wasser, CO₂ und Mineralstoffen",
   "den Aufbau von Humus", "das Entstehen von Gestein aus Magma", "das Düngen mit Mist"], 0,
   "Bodenlebewesen zersetzen tote Pflanzen. Dabei werden Nährstoffe frei, die Pflanzen wieder aufnehmen können.", "Mineral = anorganischer Stoff.")
cloze("Werden abgestorbene Pflanzenreste zu dauerhaften Huminstoffen umgebaut, nennt man das ___. Werden sie ganz zu Wasser, CO₂ und Nährsalzen abgebaut, nennt man das ___.",
      [["Humifizierung", "Humifikation"], ["Mineralisierung", "Mineralisation"]],
      "Beide Vorgänge laufen gleichzeitig ab. Wärme und Feuchtigkeit beschleunigen vor allem die Mineralisierung.",
      "Humus aufbauen oder zu Mineralstoffen abbauen?")
multi("Welche Bodenlebewesen helfen bei der Zersetzung?", ["Regenwürmer", "Bakterien", "Pilze", "Asseln", "Forellen"], [0, 1, 2, 3],
      "In einer Handvoll Boden leben mehr Lebewesen als Menschen auf der Erde. Die Gesamtheit der Bodenlebewesen heißt Edaphon.", "Forellen leben im Wasser.")
tf("Regenwürmer lockern den Boden und mischen Humus und Mineralboden.", True,
   "Richtig. Ihre Gänge belüften den Boden, und ihr Kot ist besonders fruchtbar.")
mc("Was ist der Unterschied zwischen Bodenart und Bodentyp?", ["Die Bodenart beschreibt die Korngröße, der Bodentyp die typische Abfolge der Horizonte.",
   "Es gibt keinen Unterschied.", "Die Bodenart beschreibt die Farbe, der Bodentyp das Gewicht.", "Der Bodentyp misst die Temperatur."], 0,
   "Bodenart: Sand, Schluff, Ton, Lehm. Bodentyp: zum Beispiel Podsol, Braunerde oder Schwarzerde.", "Korngröße oder Profil?")
order("Ordne die Korngrößen von grob nach fein.", ["Kies", "Sand", "Schluff", "Ton"],
      "Sand ist 2 bis 0,063 mm groß, Schluff 0,063 bis 0,002 mm, Ton feiner als 0,002 mm.", "Ton ist so fein, dass man die Körner nicht sieht.")
match("Ordne die Bodenart dem Ergebnis der Fingerprobe zu.",
      [["Sand", "rau und körnig, lässt sich nicht formen"], ["Schluff", "mehlig und samtig, haftet in den Fingerrillen"],
       ["Ton", "klebrig, gut formbar, glänzende Schnittfläche"]],
      "Mit der Fingerprobe bestimmt man im Gelände schnell die Bodenart.", "Ton nutzt man zum Töpfern.")
mc("Was ist Lehm?", ["ein Gemisch aus Sand, Schluff und Ton", "reiner Sand", "reiner Kalk", "verwittertes Holz"], 0,
   "Lehmböden speichern Wasser und Nährstoffe gut und sind trotzdem durchlüftet. Sie sind oft gute Ackerböden.", "Ein Gemisch aus Korngrößen.")
tf("Sandböden speichern Wasser schlechter als Tonböden.", True,
   "Richtig. Zwischen den großen Sandkörnern versickert Wasser schnell. Ton hält Wasser in winzigen Poren fest.",
   "Denke an den Sandkasten nach dem Regen.")
mc("Wie nennt man die Schichten eines Bodenprofils?", ["Horizonte", "Etagen", "Stockwerke", "Jahresringe"], 0,
   "Bodenhorizonte unterscheiden sich in Farbe, Korngröße und Humusgehalt. Man kürzt sie mit Buchstaben ab.", "Wie die Linie, an der Himmel und Erde sich treffen.")
order("Ordne die Hauptbodenhorizonte von oben nach unten.", ["O: Auflage aus Streu", "A: humoser Oberboden", "B: Unterboden",
      "C: Ausgangsgestein"],
      "Die Buchstaben folgen dem Alphabet von oben nach unten (mit O für die organische Auflage obendrauf).", "Es geht fast alphabetisch.")
mc("Was ist ein Podsol?", ["ein nährstoffarmer Boden mit hellem Bleichhorizont unter Nadelwald", "ein schwarzer, sehr fruchtbarer Steppenboden",
   "ein roter Wüstenboden", "ein Boden aus Vulkanasche"], 0,
   "Podsol kommt aus dem Russischen und bedeutet etwa „Ascheboden“, wegen des aschgrauen Horizonts.", "Russisch zola = Asche.")
multi("Unter welchen Bedingungen entsteht ein Podsol?", ["kühl-feuchtes Klima", "saure Nadelstreu oder Heide", "sandiges, nährstoffarmes Ausgangsgestein",
      "heißes, trockenes Steppenklima"], [0, 1, 2],
      "Viel Niederschlag und Säuren aus der Streu waschen Eisen, Aluminium und Humus aus dem Oberboden nach unten.", "Denke an die Taiga.")
mc("Warum ist der Ae-Horizont (Bleichhorizont) eines Podsols hell?", ["Eisen, Aluminium und Humus wurden nach unten ausgewaschen.",
   "Er besteht aus Schnee.", "Er wurde gebleicht wie Wäsche.", "Er ist mit Kalk bemalt."], 0,
   "Zurück bleibt fast nur heller Quarzsand. Darunter reichern sich die ausgewaschenen Stoffe an (dunkler, rostbrauner B-Horizont).",
   "Was fehlt im Horizont?")
short("Wie heißt der Vorgang, bei dem Säuren Stoffe aus dem Oberboden in tiefere Schichten verlagern und ein Bleichhorizont entsteht?",
      ["Podsolierung", "Auswaschung", "Verlagerung"],
      "Podsolierung ist der typische bodenbildende Prozess in der Taiga.", "Der Name kommt vom Bodentyp.")
mc("In welcher Vegetationszone sind Podsole besonders verbreitet?", ["Taiga (borealer Nadelwald)", "Savanne", "tropischer Regenwald", "Wüste"], 0,
   "In der Taiga ist es kühl und feucht, die Nadelstreu ist sauer und wird nur langsam zersetzt.", "Kühl, feucht, Nadelbäume.")
mc("Was ist eine Schwarzerde (Tschernosem)?", ["ein sehr fruchtbarer Boden mit mächtigem, dunklem Humushorizont", "ein Boden aus Kohle",
   "ein ausgewaschener Nadelwaldboden", "ein Boden aus Vulkanasche"], 0,
   "Der dunkle A-Horizont kann über einen Meter dick sein. Schwarzerden gehören zu den besten Ackerböden der Welt.", "Tschernosem kommt aus dem Russischen: schwarze Erde.")
multi("Welche Bedingungen führen zur Bildung von Schwarzerde?", ["Steppenklima mit kalten Wintern und trockenen Sommern",
      "Grasvegetation mit viel Wurzelmasse", "Löss als Ausgangsgestein", "Wühltiere, die den Boden durchmischen", "ganzjährig nasses Tropenklima"],
      [0, 1, 2, 3],
      "In Kälte und Trockenheit wird das organische Material nur langsam abgebaut. So reichert sich viel Humus an.", "Denke an die Steppe.")
mc("Warum reichert sich in der Steppe so viel Humus an?", ["Im kalten Winter und im trockenen Sommer zersetzen Bodenlebewesen das Material nur langsam.",
   "Es regnet das ganze Jahr sehr viel.", "Bauern streuen schwarze Farbe.", "Es wächst gar nichts."], 0,
   "Die Gräser liefern viel organisches Material. Weil der Abbau gebremst ist, überwiegt die Humifizierung.", "Wann arbeiten Bodenlebewesen langsam?")
mc("Wo gibt es in Europa große Schwarzerdegebiete?", ["in der Ukraine und im Süden Russlands", "in Norwegen", "auf Island", "in den Alpen"], 0,
   "Die Ukraine gilt wegen ihrer Schwarzerden als „Kornkammer Europas“.", "Die „Kornkammer Europas“.")
tf("Auch im Thüringer Becken und in der Magdeburger Börde gibt es Schwarzerden auf Löss.", True,
   "Richtig. Sie entstanden nach der letzten Kaltzeit, als dort ein trockenes, steppenartiges Klima herrschte.")
mc("Was ist Löss?", ["feiner, vom Wind in den Kaltzeiten abgelagerter Staub", "ein Gestein aus Lava", "ein Sumpf",
   "ein Gletscher"], 0,
   "Der Wind wehte feinen Staub aus den vegetationsarmen Gletschervorfeldern heraus. Löss besteht vor allem aus Schluff und ist sehr fruchtbar.",
   "Denke an Eiszeit und Wind.")
mc("Welcher Bodentyp ist in Deutschland am weitesten verbreitet?", ["Braunerde", "Podsol", "Schwarzerde", "Laterit"], 0,
   "Braunerden entstehen unter Laub- und Mischwald im gemäßigten Klima. Eisenverbindungen färben den B-Horizont braun (Verbraunung).", "Der Name nennt eine Farbe.")
match("Ordne den Bodentyp der Vegetationszone zu, in der er typisch ist.",
      [["Podsol", "Taiga"], ["Schwarzerde", "Steppe"], ["Braunerde", "sommergrüner Laub- und Mischwald"],
       ["rote, nährstoffarme Tropenböden (Ferralsole)", "tropischer Regenwald"]],
      "Böden spiegeln Klima und Vegetation wider. Man spricht von Bodenzonen.", "Podsol und Taiga kommen beide aus dem Norden.")
mc("Warum sind Böden im tropischen Regenwald trotz üppiger Vegetation meist nährstoffarm?", ["Sie sind sehr alt und tief verwittert, und Regen wäscht Nährstoffe aus.",
   "Dort wachsen keine Pflanzen.", "Es ist zu kalt für Bodenlebewesen.", "Sie bestehen aus Eis."], 0,
   "In Hitze und Feuchtigkeit wird Laub sehr schnell mineralisiert. Die Nährstoffe stecken in den Pflanzen, kaum im Boden.", "Hitze und viel Regen.")
mc("Was gibt die Ackerzahl (Bodenzahl) an?", ["wie fruchtbar ein Boden ist, auf einer Skala bis etwa 100", "wie viele Äcker ein Bauer hat",
   "die Tiefe des Grundwassers", "die Zahl der Regenwürmer"], 0,
   "Die besten Schwarzerden in der Magdeburger Börde erreichen Werte bis 100. Sandböden liegen oft unter 30.", "Je höher, desto besser.")
mc("Was ist Bodenerosion?", ["Abtragung von Boden durch Wasser oder Wind", "Entstehung von neuem Boden", "Düngen des Bodens",
   "Bewässerung eines Feldes"], 0,
   "Besonders gefährdet sind Hänge ohne Pflanzendecke und große, kahle Felder.", "Erodere = abnagen.")
multi("Wie kann man Bodenerosion auf Äckern verringern?", ["Hecken und Windschutzstreifen", "Pflügen quer zum Hang", "Zwischenfrüchte, damit der Boden bedeckt ist",
      "große, kahle Felder im Winter"], [0, 1, 2],
      "Ein bedeckter Boden und gebremster Wind oder Abfluss schützen die fruchtbare Krume.")
mc("Was ist Bodenversiegelung?", ["Der Boden wird mit Asphalt, Beton oder Gebäuden bedeckt.", "Der Boden wird gedüngt.",
   "Ein Feld wird gepflügt.", "Ein Boden friert im Winter."], 0,
   "Versiegelter Boden kann kein Wasser aufnehmen und keine Pflanzen tragen. Das erhöht die Hochwassergefahr.", "Versiegelt = abgedichtet.")
tf("In Deutschland werden jeden Tag mehrere Dutzend Hektar Fläche neu für Siedlungen und Verkehr genutzt.", True,
   "Richtig. Zurzeit sind es ungefähr 50 Hektar am Tag. Ziel der Bundesregierung ist, diesen Flächenverbrauch auf unter 30 Hektar zu senken.")
mc("Was ist Bodenverdichtung?", ["Schwere Maschinen pressen den Boden zusammen, sodass Luft und Wasser schlechter eindringen.",
   "Der Boden wird lockerer.", "Ein Boden wird zu Gestein.", "Regenwürmer graben Gänge."], 0,
   "Verdichtete Böden vernässen leicht und Pflanzenwurzeln wachsen schlechter.", "Schwere Traktoren fahren darüber.")
tf("Boden ist eine Ressource, die sich sehr schnell erneuert.", False,
   "Falsch. Bis 1 cm Boden entsteht, vergehen in Mitteleuropa oft 100 Jahre und mehr. Zerstörter Boden ist für Menschen praktisch verloren.", "Wie lange dauert es, bis 1 cm Boden entsteht?")
calc("Auf einem Acker werden in einem Jahr 2 mm Boden abgetragen. Wie viele Zentimeter sind das in 50 Jahren?", "10 cm",
     "50 · 2 mm = 100 mm = 10 cm. Neu bilden würde sich in dieser Zeit weniger als 1 cm.", "Rechne erst in mm, dann um.")
calc("Ein Bodenprofil ist 120 cm tief. Der humose A-Horizont macht ein Viertel davon aus. Wie dick ist er?", "30 cm",
     "120 cm : 4 = 30 cm. Bei Schwarzerden kann der A-Horizont noch viel mächtiger sein.", "Ein Viertel = durch 4.")
mc("Welche Farbe hat der Oberboden einer Schwarzerde?", ["schwarz bis dunkelbraun", "weiß", "rot", "gelb"], 0,
   "Die dunkle Farbe kommt vom hohen Humusgehalt.", "Der Name sagt es.")
mc("Wie heißen mit Erde verfüllte Gänge von Wühltieren, die man in Schwarzerdeprofilen sieht?", ["Krotowinen", "Dolinen", "Moränen", "Dünen"], 0,
   "Hamster und Ziesel graben Gänge, die später mit Material aus anderen Horizonten gefüllt werden. Das mischt den Boden (Bioturbation).",
   "Das Wort kommt aus dem Russischen und bedeutet Maulwurfsgang.")
mc("Welche Eigenschaft macht einen Boden besonders fruchtbar?", ["viel Humus, gute Wasserspeicherung und viele Nährstoffe", "möglichst viel grober Kies",
   "sehr saurer pH-Wert", "möglichst wenig Bodenlebewesen"], 0,
   "Fruchtbare Böden speichern Wasser und Nährstoffe, sind gut durchlüftet und reich an Bodenleben.", "Was braucht eine Pflanze aus dem Boden?")
cloze("Ein Podsol entsteht vor allem unter ___wald im kühl-feuchten Klima. Eine Schwarzerde entsteht in der ___ auf Löss.",
      [["Nadel"], ["Steppe", "Grassteppe", "Waldsteppe"]],
      "Klima und Vegetation bestimmen, welcher Bodentyp entsteht.", "Taiga und Steppe.")
short("Wie heißt der Fachbegriff für die Bodenhülle der Erde?", ["Pedosphäre"],
      "Die Pedosphäre ist dort, wo Gesteinshülle, Wasserhülle, Lufthülle und Lebewesen zusammentreffen.", "Griechisch pédon = Boden.")
short("Wie heißt der feine Staub aus den Kaltzeiten, auf dem besonders fruchtbare Böden entstehen?", ["Löss", "Löß", "Loess"],
      "Löss bedeckt in Deutschland vor allem die Börden am Rand der Mittelgebirge.", "Vier Buchstaben, mit ö.")
mc("Wie verändert saurer Regen oder saure Nadelstreu den Boden?", ["Er versauert, Nährstoffe werden ausgewaschen.", "Er wird fruchtbarer.",
   "Er wird zu Kalkstein.", "Er wird wärmer."], 0,
   "In sauren Böden werden Nährstoffe wie Calcium und Magnesium ausgewaschen. Förster kalken deshalb manchmal Waldböden.",
   "Säure löst Stoffe.")
tf("Ein Boden mit viel Humus speichert mehr Wasser als ein humusarmer Boden gleicher Bodenart.", True,
   "Richtig. Humus wirkt wie ein Schwamm und kann ein Vielfaches seines Gewichts an Wasser halten.", "Denke an einen Schwamm.")
free("Vergleiche Podsol und Schwarzerde: Nenne je zwei Merkmale und erkläre, warum die Schwarzerde fruchtbarer ist.",
     "Der Podsol hat einen dünnen Humushorizont, darunter einen hellen, ausgewaschenen Bleichhorizont. Er ist sauer und nährstoffarm. "
     "Die Schwarzerde hat einen sehr mächtigen, dunklen Humushorizont auf Löss. Weil im Steppenklima Humus angereichert und nicht ausgewaschen wird, "
     "speichert sie viele Nährstoffe und Wasser.",
     ["je zwei richtige Merkmale", "Begründung über Humus, Nährstoffe oder Klima"])
# ------------------------------------------------------------------ 9/10: Wetter und Wetterkarten
topic("wetter")
multi("Welche sind Wetterelemente, die eine Wetterstation misst?", ["Lufttemperatur", "Luftdruck", "Wind (Richtung und Stärke)",
      "Niederschlag", "Einwohnerzahl"], [0, 1, 2, 3],
      "Dazu kommen Luftfeuchtigkeit, Bewölkung und Sonnenscheindauer.", "Was kann man mit Messgeräten in der Luft messen?")
match("Ordne jedem Messgerät das Wetterelement zu.",
      [["Thermometer", "Temperatur"], ["Barometer", "Luftdruck"], ["Anemometer (Windmesser)", "Windgeschwindigkeit"],
       ["Niederschlagsmesser", "Regenmenge"], ["Hygrometer", "Luftfeuchtigkeit"]],
      "Moderne Wetterstationen messen alles automatisch und senden die Werte an den Deutschen Wetterdienst.", "Baros = Schwere, Druck.")
mc("In welcher Einheit gibt man den Luftdruck an?", ["Hektopascal (hPa)", "Grad Celsius", "Millimeter", "Kilometer pro Stunde"], 0,
   "Der mittlere Luftdruck auf Meereshöhe beträgt etwa 1013 hPa.")
mc("Wie hoch ist der mittlere Luftdruck auf Meereshöhe ungefähr?", ["1013 hPa", "100 hPa", "500 hPa", "5000 hPa"], 0,
   "Werte deutlich darüber bedeuten meist Hochdruck, Werte darunter Tiefdruck.")
mc("Was sind Isobaren auf einer Wetterkarte?", ["Linien gleichen Luftdrucks", "Linien gleicher Temperatur", "Ländergrenzen", "Flüsse"], 0,
   "Liegen die Isobaren dicht beieinander, ändert sich der Druck auf kurzer Strecke stark: Es ist windig oder stürmisch.",
   "Griechisch isos = gleich, baros = Schwere.")
tf("Je enger die Isobaren auf der Wetterkarte liegen, desto stärker weht der Wind.", True,
   "Richtig. Großer Druckunterschied auf kurzer Strecke bedeutet starken Wind.", "Denke an ein steiles Gefälle.")
mc("Wohin weht der Wind grundsätzlich?", ["vom Hochdruckgebiet zum Tiefdruckgebiet", "vom Tief zum Hoch", "immer von Westen nach Osten",
   "immer zum Äquator"], 0,
   "Die Luft strömt vom höheren zum tieferen Druck, um den Unterschied auszugleichen. Die Erddrehung lenkt sie dabei ab.",
   "Wie bei einem Luftballon, aus dem Luft entweicht.")
mc("Welches Wetter bringt ein Hochdruckgebiet meist?", ["wenig Wolken, trocken, im Sommer warm, im Winter oft kalt", "Dauerregen und Sturm",
   "Gewitter jeden Tag", "Schneesturm im Sommer"], 0,
   "Im Hoch sinkt Luft ab und erwärmt sich. Wolken lösen sich auf.", "Absinkende Luft trocknet ab.")
mc("Was passiert mit der Luft in einem Tiefdruckgebiet?", ["Sie steigt auf, kühlt ab, Wolken und Niederschlag entstehen.", "Sie sinkt ab und wird trocken.",
   "Sie bleibt still stehen.", "Sie friert sofort."], 0,
   "Beim Aufsteigen kühlt Luft ab. Der Wasserdampf kondensiert zu Wolken, und es regnet.")
match("Ordne die Merkmale zu.",
      [["Hochdruckgebiet", "absinkende Luft, Wolkenauflösung"], ["Tiefdruckgebiet", "aufsteigende Luft, Wolken und Niederschlag"]],
      "Auf Wetterkarten steht H für Hoch und T für Tief (englisch L für Low).")
mc("In welche Richtung dreht sich die Luft um ein Tiefdruckgebiet auf der Nordhalbkugel?", ["gegen den Uhrzeigersinn", "im Uhrzeigersinn",
   "gar nicht", "immer nach Süden"], 0,
   "Die Corioliskraft lenkt die einströmende Luft nach rechts ab. So entsteht ein Wirbel gegen den Uhrzeigersinn. Um ein Hoch dreht sich die Luft im Uhrzeigersinn.",
   "Auf Satellitenbildern sieht man die Wolkenspirale.")
mc("Woher kommen die meisten Tiefdruckgebiete, die Deutschland erreichen?", ["vom Atlantik im Westen", "aus der Sahara", "aus Sibirien",
   "vom Mittelmeer im Süden"], 0,
   "Deutschland liegt in der Westwindzone. Tiefs ziehen meist von West nach Ost über Europa.")
mc("Wie heißt das Kartenzeichen für eine Warmfront?", ["Linie mit Halbkreisen (rot)", "Linie mit Dreiecken (blau)", "gestrichelte grüne Linie",
   "ein Stern"], 0, "Die Halbkreise zeigen in Zugrichtung der Front.", "Warm = rund und rot.")
mc("Wie heißt das Kartenzeichen für eine Kaltfront?", ["Linie mit Dreiecken (blau)", "Linie mit Halbkreisen (rot)", "Linie mit Kreuzen",
   "ein Kreis mit Punkt"], 0, "Die Dreiecke („Zacken“) zeigen in Zugrichtung.", "Kalt = spitz und blau.")
mc("Wie heißt eine Front, bei der die Kaltfront die Warmfront eingeholt hat?", ["Okklusion", "Isobare", "Inversion", "Passat"], 0,
   "Auf der Wetterkarte zeichnet man sie mit abwechselnden Halbkreisen und Dreiecken, oft violett.", "Lateinisch occludere = verschließen.")
match("Ordne das Wetter der Front zu.",
      [["Warmfront", "lang anhaltender, gleichmäßiger Landregen"], ["Kaltfront", "kurze, heftige Schauer und Gewitter, danach kühler"],
       ["Warmsektor", "milde Temperaturen, oft aufgelockert"]],
      "Warme Luft gleitet langsam auf kalte Luft auf. Kalte Luft schiebt sich dagegen keilartig unter die warme und hebt sie rasch an.")
order("Bring das Wetter beim Durchzug eines Tiefs in Mitteleuropa in die richtige Reihenfolge.",
      ["Federwolken (Cirren) kündigen das Tief an", "Landregen an der Warmfront", "mildes Wetter im Warmsektor",
       "Schauer und Böen an der Kaltfront", "kühle, klare Luft mit Schauern auf der Rückseite"],
      "So zieht ein typisches Westwindtief über uns hinweg. Erfahrene Beobachter erkennen es schon an hohen Schleierwolken.",
      "Zuerst kommt die Warmfront.")
tf("Nach dem Durchzug einer Kaltfront wird es meist kühler.", True,
   "Richtig. Hinter der Kaltfront strömt kühlere Luft ein. Oft wird es danach klarer.")
mc("Was ist eine Luftmasse?", ["ein großer Luftkörper mit ähnlicher Temperatur und Feuchte", "die Masse eines Luftballons",
   "Wind in einer Stadt", "eine Wolke"], 0,
   "Luftmassen werden nach Herkunft benannt, zum Beispiel maritime Polarluft oder kontinentale Subtropikluft.")
match("Ordne die Luftmasse dem typischen Wetter in Deutschland zu.",
      [["maritime Polarluft (vom Nordatlantik)", "kühl, feucht, Schauer"], ["kontinentale Polarluft (aus Osteuropa im Winter)", "sehr kalt und trocken"],
       ["Subtropikluft (aus Süden)", "heiß, im Sommer oft Gewitter"]],
      "Maritim = vom Meer, also feucht. Kontinental = vom Land, also trocken.", "maritim = Meer, kontinental = Land.")
mc("Was bedeutet „Westwetterlage“ für Deutschland?", ["wechselhaftes Wetter mit Wolken und Regen, im Winter mild", "lang anhaltend trocken und heiß",
   "strenger Frost", "Sandstürme"], 0,
   "Westwind bringt feuchte, im Winter milde Luft vom Atlantik.")
mc("Was ist Föhn?", ["ein warmer, trockener Fallwind auf der Leeseite eines Gebirges", "ein kalter Wind vom Meer", "ein Wirbelsturm",
   "ein Gerät im Bad"], 0,
   "Föhn gibt es zum Beispiel nördlich der Alpen in Bayern. Er bringt oft klare Fernsicht und warme Temperaturen.", "Luv und Lee.")
mc("Warum ist Föhnluft auf der Leeseite wärmer als auf der Luvseite in gleicher Höhe?", ["Beim Aufstieg kühlt feuchte Luft langsamer ab, als sie beim Abstieg trocken wieder erwärmt.",
   "Die Sonne scheint nur auf der Leeseite.", "Auf der Leeseite gibt es Vulkane.", "Die Luft wird von Städten geheizt."], 0,
   "Beim Aufstieg kondensiert Wasserdampf, dabei wird Wärme frei (etwa 0,5 °C Abkühlung je 100 m). Beim Abstieg erwärmt sich die trockene Luft um 1 °C je 100 m.")
calcs("Trockene Luft sinkt an einem Berghang von 2000 m auf 500 m ab. Sie erwärmt sich um 1 °C je 100 m. Um wie viel Grad wird sie wärmer?", ["15 °C", "15°C", "15 Grad", "15 Grad Celsius"],
     "1500 m Höhenunterschied, also 15 · 1 °C = 15 °C.", "Höhenunterschied durch 100.")
calcs("Feuchte Luft hat am Fuß eines Gebirges in 500 m Höhe 12 °C. Sie steigt bis 2500 m auf und kühlt dabei um 0,5 °C je 100 m ab. Wie warm ist sie oben?", ["2 °C", "2°C", "2 Grad", "2 Grad Celsius"],
     "2000 m Aufstieg: 20 · 0,5 °C = 10 °C Abkühlung. 12 °C − 10 °C = 2 °C.", "Rechne den Höhenunterschied in Hundertern.")
calcs("Föhn: Luft hat auf einem Gebirgskamm in 2500 m Höhe noch 2 °C. Sie sinkt auf der Leeseite trocken bis 500 m ab und erwärmt sich um 1 °C je 100 m. Wie warm ist sie unten?",
     ["22 °C", "22°C", "22 Grad", "22 Grad Celsius"], "2000 m Abstieg: 20 · 1 °C = 20 °C. 2 °C + 20 °C = 22 °C. Kam sie auf der Luvseite mit 12 °C in 500 m Höhe an, ist sie jetzt 10 °C wärmer: Föhneffekt.",
     "Trockene Luft erwärmt sich schneller.")
calcs("Am Fuß eines Berges (200 m) sind es 18 °C. Wie warm ist es ungefähr auf dem Gipfel in 1200 m Höhe, wenn die Temperatur um 0,6 °C je 100 m abnimmt?",
     ["12 °C", "12°C", "12 Grad", "12 Grad Celsius"], "1000 m Höhenunterschied: 10 · 0,6 °C = 6 °C. 18 °C − 6 °C = 12 °C.", "Mittlere Abnahme: 0,6 °C je 100 m.")
mc("Welche Wolke bringt Gewitter, Hagel und Starkregen?", ["Cumulonimbus (Gewitterwolke)", "Cirrus (Federwolke)", "Stratus (Schichtwolke) ohne Regen",
   "Nebel"], 0,
   "Cumulonimbus-Wolken können über 10 km hoch werden. Oben breiten sie sich oft wie ein Amboss aus.", "Nimbus heißt Regenwolke.")
match("Ordne die Wolkenart ihrem Aussehen zu.",
      [["Cirrus", "hohe, feine Federwolken aus Eiskristallen"], ["Cumulus", "Haufenwolken wie Watte"], ["Stratus", "graue, gleichmäßige Schichtwolke"]],
      "Die lateinischen Namen beschreiben die Form: cirrus = Locke, cumulus = Haufen, stratus = ausgebreitet.")
multi("Was braucht ein Gewitter zur Entstehung?", ["feuchte Luft", "warme Luft in Bodennähe, die rasch aufsteigt", "eine labile Schichtung (oben deutlich kälter)",
      "absinkende Luft im Hoch"], [0, 1, 2],
      "Im Sommer heizt die Sonne den Boden auf. Die warme, feuchte Luft steigt schnell auf und bildet hohe Gewitterwolken.")
tf("Bei einem Gewitter kann man die Entfernung schätzen: Sekunden zwischen Blitz und Donner geteilt durch drei ergibt etwa die Entfernung in Kilometern.", True,
   "Richtig. Schall legt etwa 340 m pro Sekunde zurück, also rund 1 km in 3 Sekunden.", "Licht ist fast sofort da, Schall braucht länger.")
calcs("Zwischen Blitz und Donner zählt Ben 9 Sekunden. Wie viele Kilometer ist das Gewitter ungefähr entfernt?", ["3 km", "3 Kilometer"],
     "9 : 3 = 3 km.", "Teile durch 3.")
mc("Was ist eine Inversionswetterlage?", ["Oben ist die Luft wärmer als unten, Schadstoffe und Nebel bleiben am Boden.", "Es ist überall gleich warm.",
   "Es regnet von unten nach oben.", "Der Wind dreht sich um."], 0,
   "Normalerweise wird es nach oben kälter. Bei Inversion ist es umgekehrt. In Tälern und Kesseln (z. B. Stuttgart) kann dann Smog entstehen.",
   "Lateinisch inversio = Umkehrung.")
mc("Welche Skala gibt die Windstärke von 0 (Windstille) bis 12 (Orkan) an?", ["Beaufort-Skala", "Richterskala", "Celsius-Skala", "Saffir-Simpson-Skala"], 0,
   "Sie wurde ursprünglich für die Seefahrt entwickelt.", "Benannt nach einem britischen Admiral.")
mc("Was gibt die relative Luftfeuchtigkeit an?", ["wie viel Prozent der maximal möglichen Wasserdampfmenge die Luft enthält", "wie viel es geregnet hat",
   "wie kalt die Luft ist", "wie schnell der Wind weht"], 0,
   "Bei 100 % ist die Luft gesättigt. Kühlt sie weiter ab, kondensiert Wasser: Es bilden sich Nebel, Tau oder Wolken.")
tf("Warme Luft kann mehr Wasserdampf aufnehmen als kalte Luft.", True,
   "Richtig. Deshalb bilden sich Wolken, wenn feuchte Luft aufsteigt und abkühlt.", "Denke an beschlagene Scheiben im Winter.")
mc("Wie heißt der Punkt, an dem abkühlende Luft gesättigt ist und Wasserdampf zu kondensieren beginnt?", ["Taupunkt", "Gefrierpunkt", "Siedepunkt",
   "Nullpunkt"], 0, "Unterhalb des Taupunkts entstehen Tau, Nebel oder Wolken.", "Morgens findest du ihn als Tropfen auf dem Gras.")
mc("Was ist der Unterschied zwischen Wetter und Witterung?", ["Wetter ist der Zustand in einem kurzen Moment, Witterung der Verlauf über einige Tage oder Wochen.",
   "Es gibt keinen.", "Witterung ist das Klima über 30 Jahre.", "Wetter dauert genau ein Jahr."], 0,
   "Wetter = jetzt, Witterung = mehrere Tage bis eine Jahreszeit, Klima = Durchschnitt über mindestens 30 Jahre.")
order("Ordne von der kürzesten zur längsten Zeitspanne.", ["Wetter", "Witterung", "Klima"],
      "Das Klima beschreibt den langjährigen Durchschnitt, meist über 30 Jahre.")
cloze("Auf einer deutschen Wetterkarte steht ___ für ein Hochdruckgebiet und ___ für ein Tiefdruckgebiet.", [["H"], ["T"]],
      "Auf englischsprachigen Karten steht L (Low) für Tief.", "Die Anfangsbuchstaben von Hoch und Tief.")
cloze("Linien gleichen Luftdrucks heißen ___. Der Wind weht vom ___ zum Tief.", [["Isobaren", "Isobare"], ["Hoch", "Hochdruckgebiet"]],
      "Je dichter die Isobaren, desto stärker der Wind.", "Iso = gleich.")
mc("Woran erkennt man auf einer Wetterkarte ein kräftiges Sturmtief?", ["an vielen eng liegenden Isobaren mit sehr niedrigem Kerndruck",
   "an einem großen H", "an weit auseinanderliegenden Isobaren", "an der Farbe Grün"], 0,
   "Ein Kerndruck unter etwa 970 hPa und dicht gedrängte Isobaren deuten auf Sturm hin.")
mc("Auf einer Wetterkarte liegt über Skandinavien ein Hoch und über Südeuropa ein Tief. Woher weht der Wind ungefähr in Deutschland?",
   ["aus Osten bis Nordosten", "aus Westen", "aus Süden", "es ist windstill"], 0,
   "Um das Hoch weht der Wind im Uhrzeigersinn, um das Tief gegen den Uhrzeigersinn. Dazwischen strömt Luft aus Osten. Im Winter bringt das oft Kälte.",
   "Zeichne die Drehrichtungen ein.")
mc("Welche Wetterlage bringt im Winter in Deutschland oft strengen Frost?", ["ein Hoch über Russland und Skandinavien mit Ostwind", "ein Tief über Irland",
   "eine Westwetterlage", "ein Hurrikan"], 0,
   "Ostwind führt sehr kalte, trockene Festlandsluft aus Osteuropa heran.")
mc("Was bedeutet „Schafskälte“ im Juni?", ["ein häufiger Kälterückfall durch kühle Meeresluft aus Nordwesten", "Schafe frieren im Winter",
   "der kälteste Tag des Jahres", "Frost im Hochsommer jedes Jahr"], 0,
   "Solche wiederkehrenden Witterungsabschnitte heißen Singularitäten. Die Schafskälte trifft oft frisch geschorene Schafe.")
multi("Welche Wetterextreme können in Thüringen vorkommen?", ["Starkregen und Hochwasser", "Hitze und Dürre im Sommer", "Sturm, z. B. bei Orkantiefs",
      "Hurrikane"], [0, 1, 2],
      "Hurrikane entstehen nur über warmen tropischen Meeren. Ihre Reste können als normale Sturmtiefs Europa erreichen.")
mc("Was ist ein Unwetter-Warnsystem wie das des Deutschen Wetterdienstes?", ["Es warnt per App und Medien vor Sturm, Gewitter, Glätte oder Hitze.",
   "Es verhindert Unwetter.", "Es macht das Wetter.", "Es misst nur Erdbeben."], 0,
   "Warnungen geben Menschen Zeit, sich zu schützen. Es gibt verschiedene Warnstufen.")
short("Wie heißt die Linie auf der Wetterkarte, an der kalte Luft warme Luft verdrängt?", ["Kaltfront"],
      "Kaltfronten ziehen meist schneller als Warmfronten und bringen kräftige Schauer.", "Es ist eine Front.")
free("Erkläre mithilfe von Luv und Lee, warum es in Garmisch bei Föhn warm und klar, auf der Südseite der Alpen aber regnerisch sein kann.",
     "Bei Südwind steigt feuchte Luft an der Alpensüdseite (Luv) auf, kühlt ab und regnet sich ab. Beim Aufstieg kühlt sie nur langsam ab, weil "
     "Kondensation Wärme freisetzt. Auf der Nordseite (Lee) sinkt die nun trockene Luft ab und erwärmt sich schnell (1 °C je 100 m). So kommt sie in Garmisch warm und klar an.",
     ["Luv: Aufstieg, Abkühlung, Niederschlag", "Lee: Absinken, Erwärmung, trocken und warm"])
# ------------------------------------------------------------------ 9/10: Landschaft, Geoökosysteme und Naturschutz in Thüringen
topic("landschaft")
mc("Was ist eine Naturlandschaft?", ["eine Landschaft, die vom Menschen nicht oder kaum verändert wurde", "ein Stadtpark", "ein Acker",
   "eine Landschaft mit vielen Straßen"], 0,
   "In Mitteleuropa gibt es fast keine echte Naturlandschaft mehr. Ohne den Menschen wäre Deutschland größtenteils mit Buchenwald bedeckt.",
   "Natur ohne Mensch.")
mc("Was ist eine Kulturlandschaft?", ["eine vom Menschen geprägte und genutzte Landschaft", "eine Landschaft nur mit Theatern",
   "eine Landschaft ohne Menschen", "eine Wüste"], 0,
   "Felder, Wiesen, Forste, Dörfer und Straßen prägen die Kulturlandschaft. Kultur kommt von lateinisch colere = bebauen, pflegen.", "Lateinisch colere = bebauen.")
tf("Die meisten Wälder in Thüringen sind Kulturlandschaft, weil sie vom Menschen gepflanzt und bewirtschaftet werden.", True,
   "Richtig. Viele Fichtenforste wurden gepflanzt. Echter Urwald existiert praktisch nicht mehr.", "Wer hat die Fichten gepflanzt?")
order("Ordne die Phasen des Landnutzungswandels in Mitteleuropa zeitlich.",
      ["erste Ackerbauern roden Wald (Jungsteinzeit)", "große Rodungen und neue Dörfer im Mittelalter",
       "Industrialisierung: Städte, Bahnen und Fabriken wachsen", "Großflächige, maschinelle Landwirtschaft im 20. Jahrhundert",
       "Flächenverbrauch durch Siedlungen, Verkehr und Energieanlagen heute"],
      "Die Landschaft hat sich über Jahrtausende immer wieder stark verändert.", "Beginne in der Steinzeit.")
mc("Worauf weisen Ortsnamen wie Stadtroda oder Wernigerode hin?", ["auf Rodung von Wald bei der Gründung des Ortes", "auf rote Häuser",
   "auf einen Fluss namens Roda", "auf Bergbau"], 0,
   "Endungen wie -roda, -rode oder -reuth zeigen, dass dort im Mittelalter Wald gerodet wurde.", "Roden = Bäume fällen und Wurzeln entfernen.")
mc("Was veränderte die Kollektivierung der Landwirtschaft in der DDR (LPG) im Landschaftsbild?", ["Es entstanden sehr große Felder, viele Hecken und Feldraine verschwanden.",
   "Es entstanden viele kleine Gärten.", "Alle Felder wurden zu Wald.", "Es gab keine Felder mehr."], 0,
   "Für große Maschinen wurden kleine Felder zu riesigen Schlägen zusammengelegt. Das prägt die Agrarlandschaft Thüringens bis heute.",
   "LPG = Landwirtschaftliche Produktionsgenossenschaft.")
mc("Was ist ein Geoökosystem?", ["das Zusammenwirken von Gestein, Relief, Klima, Wasser, Boden, Pflanzen und Tieren in einem Raum",
   "ein einzelner Baum", "eine Landkarte", "ein Industriegebiet"], 0,
   "Ändert sich ein Faktor, wirkt sich das auf die anderen aus. Deshalb spricht man von einem Wirkungsgefüge.", "Geo = Erde, Öko = Haushalt.")
multi("Welche Geofaktoren gehören zu einem Geoökosystem?", ["Gestein", "Klima", "Wasser", "Boden", "Vegetation", "Fußballvereine"],
      [0, 1, 2, 3, 4], "Alle natürlichen Faktoren eines Raumes beeinflussen sich gegenseitig.", "Natürliche Faktoren eines Raumes.")
mc("Was bedeutet Landschaftspflege?", ["Maßnahmen, die wertvolle Kulturlandschaften erhalten, z. B. Mähen, Beweiden und Hecken pflegen",
   "Müll in der Landschaft verteilen", "alle Wiesen bebauen", "Wälder abholzen"], 0,
   "Viele artenreiche Lebensräume, etwa Bergwiesen und Trockenrasen, gibt es nur, weil Menschen sie traditionell nutzen.", "Pflege = sich kümmern.")
mc("Warum verbuschen Kalk-Trockenrasen, wenn sie nicht mehr beweidet werden?", ["Ohne Schafe oder Ziegen wachsen Sträucher und Bäume auf.",
   "Weil es zu viel Schnee gibt.", "Weil die Sonne nicht mehr scheint.", "Weil dort gebaut wird."], 0,
   "Wanderschäfer halten in Thüringen viele Trockenrasen offen, zum Beispiel an den Hängen des Saaletals. Dort wachsen seltene Orchideen.",
   "Was frisst junge Sträucher?")
mc("Was ist eine Streuobstwiese?", ["eine Wiese mit hochstämmigen, verstreut stehenden Obstbäumen", "eine Plantage mit niedrigen Apfelbäumen in Reihen",
   "ein Wald aus Fichten", "eine Wiese ohne Bäume"], 0,
   "Streuobstwiesen gehören zu den artenreichsten Lebensräumen Mitteleuropas. Sie brauchen Pflege: Schnitt, Mahd oder Beweidung.", "Die Bäume stehen „verstreut“.")
match("Ordne die Schutzgebietskategorie ihrem Hauptziel zu.",
      [["Nationalpark", "Natur sich selbst überlassen (Natur Natur sein lassen)"], ["Biosphärenreservat", "Modellregion für das Zusammenleben von Mensch und Natur"],
       ["Naturpark", "Erholung und Tourismus in schöner Landschaft fördern"], ["Naturschutzgebiet", "einzelne seltene Lebensräume und Arten streng schützen"]],
      "Die Kategorien unterscheiden sich darin, wie stark der Mensch die Fläche nutzen darf.", "Bio = Leben, Sphäre = Bereich.")
mc("Welcher dieser Nationalparks ist der einzige in Thüringen?", ["Hainich", "Harz", "Sächsische Schweiz", "Eifel"], 0,
   "Der Nationalpark Hainich wurde 1997 gegründet. Er schützt einen der größten zusammenhängenden Laubwälder Deutschlands.",
   "Er liegt zwischen Eisenach und Mühlhausen.")
tf("Die alten Buchenwälder des Hainich gehören zum UNESCO-Weltnaturerbe.", True,
   "Richtig. Seit 2011 gehören sie zum Welterbe „Alte Buchenwälder und Buchenurwälder der Karpaten und anderer Regionen Europas“.")
mc("Welches Biosphärenreservat liegt im Grenzgebiet von Thüringen, Hessen und Bayern?", ["Rhön", "Spreewald", "Schorfheide-Chorin", "Wattenmeer"], 0,
   "Die Rhön heißt auch „Land der offenen Fernen“. Ihre Bergwiesen werden durch Beweidung, z. B. mit Rhönschafen, offen gehalten.", "Das „Land der offenen Fernen“.")
mc("Welches Biosphärenreservat liegt im Thüringer Wald und gehört zu den ältesten in Deutschland?", ["Biosphärenreservat Thüringer Wald (früher Vessertal)",
   "Biosphärenreservat Elbe", "Biosphärenreservat Bliesgau", "Biosphärenreservat Pfälzerwald"], 0,
   "Das Vessertal wurde 1979 anerkannt und 2018 zum Biosphärenreservat Thüringer Wald vergrößert.", "Es ist nach einem kleinen Tal benannt.")
order("Ordne die Zonen eines Biosphärenreservats von der am strengsten bis zur am wenigsten streng geschützten.",
      ["Kernzone", "Pflegezone", "Entwicklungszone"],
      "In der Kernzone darf sich die Natur frei entwickeln. In der Pflegezone wird die Kulturlandschaft gepflegt. In der Entwicklungszone leben und wirtschaften Menschen nachhaltig.",
      "Kern = innen.")
mc("Was ist das Grüne Band?", ["ein Biotopverbund entlang der ehemaligen innerdeutschen Grenze", "ein Radweg aus grünem Asphalt",
   "ein Fluss in Bayern", "eine Autobahn"], 0,
   "Im früheren Grenzstreifen konnte sich die Natur Jahrzehnte ungestört entwickeln. In Thüringen ist das Grüne Band seit 2018 Nationales Naturmonument.",
   "Denke an die deutsche Teilung bis 1990.")
tf("Ein Nationalpark und ein Naturpark sind dasselbe.", False,
   "Falsch. Im Nationalpark steht der Schutz natürlicher Abläufe im Vordergrund. Ein Naturpark ist eine Kulturlandschaft, in der Erholung und Tourismus gefördert werden.", "Was ist wichtiger: Natur pur oder Erholung?")
multi("Welche Naturparks liegen (ganz oder teilweise) in Thüringen?", ["Naturpark Thüringer Wald", "Naturpark Kyffhäuser", "Naturpark Eichsfeld-Hainich-Werratal",
      "Naturpark Bayerischer Wald"], [0, 1, 2],
      "Thüringen hat mehrere Naturparks. Der Bayerische Wald ist ein Nationalpark in Bayern.", "Der Bayerische Wald liegt nicht in Thüringen.")
mc("Welcher Eingriff in den Naturraum Thüringens dient vor allem der Trinkwasserversorgung?", ["die Talsperre Leibis-Lichte", "die Wartburg",
   "der Erfurter Dom", "die Saale-Unstrut-Weinstraße"], 0,
   "Die Talsperre an der Lichte im Thüringer Schiefergebirge versorgt große Teile Ostthüringens mit Trinkwasser. Für den Bau wurde ein Tal geflutet.", "Eine Talsperre im Schiefergebirge.")
mc("Welche Talsperren-Kette an der Saale dient Hochwasserschutz, Stromerzeugung und Freizeit?", ["Saalekaskade mit Bleiloch- und Hohenwartetalsperre",
   "Rheinfall", "Elbtalaue", "Müritz"], 0,
   "Die Bleilochtalsperre gehört zu den Talsperren mit dem größten Stauinhalt in Deutschland.", "Kaskade = Stufenfolge.")
mc("Was ist ein Pumpspeicherwerk wie in Goldisthal?", ["Es pumpt bei Stromüberschuss Wasser nach oben und erzeugt bei Bedarf Strom, wenn es herabfließt.",
   "Es pumpt Trinkwasser in Häuser.", "Es fördert Erdöl.", "Es reinigt Abwasser."], 0,
   "Pumpspeicherwerke speichern Energie. Goldisthal im Thüringer Schiefergebirge ist eines der größten in Deutschland.",
   "Es ist eine riesige Batterie aus Wasser.")
multi("Welche Auswirkungen kann der Bau einer Talsperre auf das Geoökosystem haben?", ["Ein Tal mit Lebensräumen wird überflutet.",
      "Fische können flussaufwärts schlechter wandern.", "Der Fluss unterhalb führt weniger Geröll und Hochwasser.", "Das Gestein wird zu Gold."],
      [0, 1, 2], "Talsperren nützen dem Menschen (Trinkwasser, Hochwasserschutz, Strom), verändern aber das ganze Flusssystem.", "Was passiert mit dem Tal und dem Fluss?")
mc("Welche Neubaustrecke führt seit 2017 mit vielen Tunneln und Brücken durch den Thüringer Wald?", ["ICE-Strecke Erfurt–Nürnberg",
   "Transsibirische Eisenbahn", "Rennsteigbahn nach Paris", "A1 nach Hamburg"], 0,
   "Große Verkehrsprojekte verkürzen Reisezeiten, zerschneiden aber auch Landschaft und Lebensräume.", "Sie verbindet Thüringen mit Franken.")
mc("Welches Umweltproblem verursacht der Kalibergbau im Werratal?", ["Salzabwässer gelangen in die Werra und große Abraumhalden entstehen.",
   "Die Werra wird zu warm.", "Es entsteht ein Vulkan.", "Es regnet weniger."], 0,
   "Bei der Gewinnung von Kalidünger fallen salzhaltige Reststoffe an. Der Salzgehalt der Werra ist deshalb stellenweise sehr hoch.", "Kali ist ein Salz.")
mc("Was ist eine Ausgleichsmaßnahme?", ["Wer Natur durch einen Bau beeinträchtigt, muss an anderer Stelle Natur aufwerten, z. B. Hecken pflanzen.",
   "ein Fußballspiel", "eine Steuer auf Autos", "ein Bauverbot für alle"], 0,
   "Das regelt die Eingriffs- und Ausgleichsregelung im Naturschutzrecht.", "Was ausgleichen?")
mc("Wozu dient eine Umweltverträglichkeitsprüfung vor großen Bauprojekten?", ["Sie untersucht vorher, welche Folgen das Projekt für Mensch und Umwelt hat.",
   "Sie misst das Wetter.", "Sie zählt die Einwohner.", "Sie legt Eintrittspreise fest."], 0,
   "Die Ergebnisse fließen in die Entscheidung ein, ob und wie gebaut wird.", "Verträglich = nicht schädlich.")
multi("Welche Argumente werden in Thüringen in der Diskussion um Windräder im Wald oft genannt?", ["Klimaschutz durch erneuerbaren Strom",
      "Eingriff in Wald und Landschaftsbild", "Schutz von Vögeln und Fledermäusen", "Windräder machen den Wald zur Wüste"], [0, 1, 2],
      "Bei solchen Konflikten muss man Vor- und Nachteile abwägen. Die letzte Aussage ist übertrieben und falsch.", "Denke an Klima, Landschaft und Tiere.")
mc("Welches Gebirge liegt im Norden Thüringens und ist für seine Karsterscheinungen und das Kyffhäuserdenkmal bekannt?", ["Kyffhäuser",
   "Rhön", "Erzgebirge", "Schwäbische Alb"], 0,
   "Im Kyffhäuser und am Südharz gibt es Gipskarst mit Höhlen, Erdfällen und seltenen Pflanzen.", "Dort steht ein großes Kaiserdenkmal.")
match("Ordne die Thüringer Landschaft ihrem Merkmal zu.",
      [["Thüringer Becken", "fruchtbares, trockenes Ackerland auf Löss"], ["Thüringer Wald", "Mittelgebirge mit Rennsteig und viel Wald"],
       ["Saaletal bei Jena", "Muschelkalkhänge mit Trockenrasen"], ["Hainich", "großer, alter Buchenwald"]],
      "Thüringen ist naturräumlich sehr vielfältig. Das prägt Landwirtschaft, Tourismus und Naturschutz.")
mc("Welcher Gesteinstyp prägt die steilen Hänge im mittleren Saaletal bei Jena?", ["Muschelkalk", "Granit", "Basalt", "Marmor"], 0,
   "Der Muschelkalk entstand in einem flachen Meer. Auf seinen sonnigen, trockenen Hängen wachsen Orchideen und Trockenrasen.",
   "Er enthält oft Fossilien von Meerestieren.")
tf("Wenn eine Bergwiese nicht mehr gemäht wird, wächst dort nach einigen Jahrzehnten Wald.", True,
   "Richtig. Das nennt man Sukzession. Ohne Pflege verschwinden die typischen Wiesenpflanzen.", "Was wäre die natürliche Vegetation?")
mc("Was bedeutet Sukzession?", ["die natürliche Abfolge von Pflanzengesellschaften, z. B. von Wiese über Gebüsch zu Wald", "die Ernte im Herbst",
   "das Mähen einer Wiese", "der Bau einer Straße"], 0,
   "Auf einer brachliegenden Fläche wachsen erst Kräuter, dann Sträucher und schließlich Bäume.", "Lateinisch succedere = nachfolgen.")
mc("Was ist eine Kartierung?", ["das genaue Erfassen und Eintragen von Merkmalen im Gelände in eine Karte", "das Kaufen einer Karte",
   "ein Kartenspiel", "das Falten einer Wanderkarte"], 0,
   "Bei einer Nutzungskartierung trägt man zum Beispiel ein, welche Flächen Acker, Wiese, Wald oder bebaut sind.", "Karte + Gelände.")
order("Bring die Schritte einer Nutzungskartierung in eine sinnvolle Reihenfolge.",
      ["Untersuchungsgebiet und Frage festlegen", "Legende mit Farben und Zeichen entwerfen", "im Gelände beobachten und eintragen",
       "Karte reinzeichnen und auswerten"],
      "Eine gute Kartierung beginnt mit einer klaren Frage und einer Legende.", "Was brauchst du, bevor du losgehst?")
mc("Warum gelten Hecken in der Agrarlandschaft als wertvoll?", ["Sie bremsen Wind, schützen vor Erosion und bieten Tieren Lebensraum.",
   "Sie stehen den Maschinen im Weg.", "Sie verbrauchen den Dünger.", "Sie machen Felder größer."], 0,
   "Hecken verbinden Lebensräume (Biotopverbund) und beherbergen Vögel, Insekten und Kleinsäuger.", "Wind, Boden, Tiere.")
mc("Was ist ein Biotopverbund?", ["ein Netz aus Lebensräumen, damit Tiere und Pflanzen zwischen ihnen wandern können", "ein Verein für Biologie",
   "eine Bioladen-Kette", "ein Zoo"], 0,
   "Hecken, Waldstreifen, Gewässer oder das Grüne Band verbinden isolierte Lebensräume.", "Verbund = Verbindung.")
cloze("Eine vom Menschen kaum veränderte Landschaft heißt ___landschaft. Eine vom Menschen geprägte Landschaft heißt ___landschaft.",
      [["Natur"], ["Kultur"]], "In Mitteleuropa überwiegt die Kulturlandschaft.")
cloze("Im ___ steht der Prozessschutz im Vordergrund. Im ___ sollen Mensch und Natur modellhaft nachhaltig zusammenleben.",
      [["Nationalpark"], ["Biosphärenreservat"]], "Der Hainich ist ein Nationalpark, die Rhön ein Biosphärenreservat.",
      "Hainich oder Rhön?")
short("Wie heißt der Nationalpark in Thüringen?", ["Hainich", "Nationalpark Hainich"],
      "Der Hainich liegt im Westen Thüringens. Bekannt ist dort der Baumkronenpfad.", "Er beginnt mit H.")
short("Wie nennt man den langen Biotopverbund auf dem früheren Grenzstreifen zwischen Ost- und Westdeutschland?", ["Grünes Band", "das Grüne Band"],
      "Das Grüne Band ist rund 1400 km lang, ein großer Teil davon liegt an der Grenze Thüringens.", "Eine Farbe und ein Streifen.")
mc("Warum ist der Hainich nach 1990 Nationalpark geworden?", ["Er war jahrzehntelang militärisches Sperrgebiet, der Wald konnte sich weitgehend ungestört entwickeln.",
   "Dort wurde Gold gefunden.", "Er war ein Freizeitpark.", "Dort gab es keine Bäume."], 0,
   "Als Truppenübungsplatz wurde ein großer Teil nicht forstwirtschaftlich genutzt. So blieb ein naturnaher Buchenwald erhalten.", "Wer nutzte das Gebiet vor 1990?")
tf("Landschaftspflege kann Arbeitsplätze schaffen, zum Beispiel für Schäfer und Landschaftspflegeverbände.", True,
   "Richtig. Naturschutz und regionale Wirtschaft können sich ergänzen, etwa durch Vermarktung von Lammfleisch aus der Rhön.")
mc("Wie heißt die Höhle im Kyffhäuser, die durch Auslaugung von Gips entstanden ist?", ["Barbarossahöhle", "Saalfelder Feengrotten",
   "Tropfsteinhöhle in Kenia", "Eisriesenwelt"], 0,
   "Wasser löst Gips und Anhydrit. So entstehen Höhlen und Erdfälle. Die Saalfelder Feengrotten sind dagegen ein ehemaliges Bergwerk.",
   "Benannt nach einem Kaiser der Sage.")
tf("In der Kernzone eines Biosphärenreservats darf intensiv Landwirtschaft betrieben werden.", False,
   "Falsch. Die Kernzone bleibt der Natur überlassen. Landwirtschaft findet in Pflege- und Entwicklungszone statt.", "Kern = streng geschützt.")
mc("Welche Nutzung prägt die Agrarlandschaft im Thüringer Becken heute besonders?", ["großflächiger Ackerbau mit Getreide und Raps",
   "Reisanbau", "Weinbau auf der ganzen Fläche", "Kakaoplantagen"], 0,
   "Fruchtbare Lössböden und große Schläge machen das Becken zu einer intensiv genutzten Agrarlandschaft.", "Denke an Löss und Schwarzerde.")
multi("Welche Folgen hat der hohe Flächenverbrauch durch neue Gewerbegebiete am Rand von Städten?", ["Verlust fruchtbarer Ackerböden",
      "mehr versiegelte Fläche und schnellerer Wasserabfluss", "Zerschneidung von Lebensräumen", "mehr Grundwasserneubildung"], [0, 1, 2],
      "Versiegelte Flächen lassen kaum Regen versickern. Deshalb sinkt die Grundwasserneubildung eher.", "Was passiert mit Regen auf Asphalt?")
free("Analysiere einen Eingriff in den Naturraum Thüringens (z. B. Talsperre, ICE-Strecke oder Windpark): Nenne den Nutzen und zwei Folgen für das Geoökosystem.",
     "Beispiel Talsperre Leibis-Lichte: Nutzen ist die sichere Trinkwasserversorgung für Ostthüringen. Folgen: Ein Tal mit Wald und Wiesen wurde überflutet, "
     "und die Lichte ist für wandernde Fische unterbrochen. Unterhalb ändern sich Wasserführung und Temperatur des Flusses.",
     ["Eingriff und Nutzen benannt", "zwei sinnvolle Folgen für Natur oder Geofaktoren"])
# ------------------------------------------------------------------ 9/10: Demografischer Wandel, Raumplanung und Mobilität
topic("demografie")
mc("Was versteht man unter demografischem Wandel?", ["die Veränderung von Größe und Altersaufbau einer Bevölkerung",
   "den Wechsel der Regierung", "die Veränderung des Wetters", "den Umbau von Straßen"], 0,
   "In Deutschland bedeutet das vor allem: weniger Geburten, mehr ältere Menschen und mehr Zuwanderung. Kurz: „weniger, älter, bunter“.",
   "Demos = Volk, graphein = beschreiben.")
multi("Welche Merkmale kennzeichnen den demografischen Wandel in Deutschland?", ["niedrige Geburtenzahlen", "steigende Lebenserwartung",
      "wachsender Anteil älterer Menschen", "Zuwanderung aus dem Ausland", "sehr viele Kinder pro Frau"], [0, 1, 2, 3],
      "Frauen in Deutschland bekommen im Durchschnitt nur knapp 1,4 Kinder. Für eine stabile Bevölkerung ohne Zuwanderung wären etwa 2,1 nötig.", "Kurz: weniger, älter, bunter.")
mc("Wie viele Kinder müsste eine Frau im Durchschnitt bekommen, damit eine Bevölkerung ohne Zuwanderung gleich groß bleibt?",
   ["etwa 2,1", "etwa 1,0", "etwa 4,5", "etwa 0,5"], 0,
   "Zwei Kinder ersetzen die Eltern. Das Zehntel gleicht aus, dass manche Kinder sterben, bevor sie selbst Eltern werden. Das nennt man Bestandserhaltungsniveau.",
   "Zwei Eltern brauchen zwei Nachfolger, plus ein kleiner Zuschlag.")
mc("Welche Form hat die Bevölkerungspyramide Deutschlands heute?", ["Urnenform: schmaler Fuß, breite Mitte", "Pyramidenform: breiter Fuß, schmale Spitze",
   "Glockenform", "ein Rechteck"], 0,
   "Wenige Kinder unten, viele Menschen im Alter von 50 bis 65 Jahren (geburtenstarke Jahrgänge der 1960er-Jahre) in der Mitte.",
   "Wie viele Kinder werden geboren?")
image("Tippe auf das Diagramm, das eine schrumpfende und alternde Bevölkerung zeigt.", "bevoelkerung_formen", "c",
      "Die Urnenform hat unten weniger Menschen als in der Mitte. Ohne Zuwanderung schrumpft die Bevölkerung.", "Schau auf den Fuß des Diagramms.")
mc("Was bedeutet Überalterung?", ["Der Anteil älterer Menschen an der Bevölkerung wächst stark, der Anteil junger sinkt.",
   "Alle Menschen werden über 100 Jahre alt.", "Häuser werden zu alt.", "Es gibt zu viele Kinder."], 0,
   "Überalterung ist ein Begriff aus dem Lehrplan. Fachlich spricht man auch von Alterung der Bevölkerung.", "Der Anteil der Älteren …")
order("Bring die Phasen des Modells des demografischen Übergangs in die richtige Reihenfolge.",
      ["hohe Geburten- und hohe Sterberate, kaum Wachstum", "Sterberate sinkt, Geburtenrate bleibt hoch: starkes Wachstum",
       "Geburtenrate sinkt deutlich, Wachstum lässt nach", "niedrige Geburten- und Sterberate, kaum Wachstum",
       "Sterberate höher als Geburtenrate: Bevölkerung schrumpft"],
      "Das Modell beschreibt, wie sich Bevölkerungen mit der wirtschaftlichen Entwicklung verändern. Deutschland ist in der letzten Phase.",
      "Zuerst sinkt die Sterberate, erst später die Geburtenrate.")
mc("Warum sinkt im demografischen Übergang zuerst die Sterberate?", ["bessere Ernährung, Hygiene und Medizin", "weil weniger Kinder geboren werden",
   "wegen Kriegen", "weil Menschen auswandern"], 0,
   "Sauberes Wasser, Impfungen und genug Essen senken vor allem die Kindersterblichkeit.", "Medizin und Hygiene wirken schneller als Gewohnheiten.")
multi("Warum bekommen Frauen in Industrieländern meist weniger Kinder?", ["Kinder sind nicht mehr Altersvorsorge der Eltern",
      "längere Ausbildung und Berufstätigkeit", "Verhütungsmittel sind verfügbar", "es gibt keine Krankenhäuser"], [0, 1, 2],
      "Die Rente ersetzt Kinder als Altersvorsorge. Ausbildung, Beruf und Familienplanung verschieben und verringern die Geburten.", "Denke an Rente, Beruf und Verhütung.")
cloze("Die Differenz aus Geburten und Sterbefällen heißt natürliche ___. Die Differenz aus Zuzügen und Fortzügen heißt ___saldo.",
      [["Bevölkerungsbewegung", "Bevölkerungsentwicklung", "Bevölkerungsbilanz"], ["Wanderungs", "Migrations"]],
      "Beide zusammen ergeben die Veränderung der Bevölkerungszahl.", "Zuzüge minus Fortzüge.")
calcs("In einer Stadt werden in einem Jahr 900 Kinder geboren, und 1300 Menschen sterben. Wie groß ist die natürliche Bevölkerungsbewegung?",
      ["-400", "-400 Menschen", "-400 Einwohner", "-400 Personen", "minus 400"],
      "900 − 1300 = −400. Es sterben mehr Menschen, als geboren werden: Die Bevölkerung schrumpft natürlicherweise.", "Geburten minus Sterbefälle.")
calcs("Eine Gemeinde hat 300 Geburten und 450 Sterbefälle. Es ziehen 800 Menschen zu und 500 weg. Um wie viele Einwohner verändert sich die Bevölkerung?",
      ["150", "+150", "plus 150", "150 Einwohner", "+150 Einwohner", "150 Menschen", "150 Personen"],
      "Natürlich: 300 − 450 = −150. Wanderung: 800 − 500 = +300. Zusammen: −150 + 300 = +150 Einwohner.",
      "Rechne natürliche Bevölkerungsbewegung und Wanderungssaldo getrennt und addiere.")
calcs("Eine Stadt hat 200 Tausend Einwohner. Im Jahr werden 1800 Kinder geboren. Wie hoch ist die Geburtenrate in Promille (Geburten je 1000 Einwohner)?",
      ["9 ‰", "9‰", "9 Promille"], "1800 : 200 = 9 Geburten je 1000 Einwohner, also 9 ‰.", "Teile die Geburten durch die Einwohnerzahl in Tausend.")
mc("Wie viele Menschen leben ungefähr in Thüringen?", ["rund 2,1 Millionen", "rund 21 Millionen", "rund 210 000", "rund 8 Millionen"], 0,
   "1990 waren es noch über 2,6 Millionen. Abwanderung und wenige Geburten haben die Zahl sinken lassen.", "Weniger als in Berlin.")
tf("Thüringen hat seit 1990 Einwohner verloren.", True,
   "Richtig. Nach 1990 zogen viele junge Menschen in den Westen. Es wurden wenige Kinder geboren. Seit einigen Jahren gleicht Zuwanderung einen Teil aus.", "Viele junge Menschen zogen nach 1990 in den Westen.")
mc("Welche Thüringer Städte wachsen eher, während viele ländliche Gemeinden schrumpfen?", ["Erfurt und Jena", "fast alle Dörfer im Thüringer Wald",
   "nur Orte ohne Bahnanschluss", "keine"], 0,
   "Universitäten, Arbeitsplätze und Angebote ziehen junge Menschen in die Städte. Das verstärkt den Gegensatz von Stadt und Land.", "Beide sind Universitätsstädte.")
multi("Welche Folgen hat Schrumpfung für ländliche Räume?", ["Schulen und Arztpraxen schließen", "Wohnungen und Häuser stehen leer",
      "Busse fahren seltener", "die Mieten in den Dörfern steigen stark"], [0, 1, 2],
      "Wenn weniger Menschen da sind, lohnen sich viele Angebote nicht mehr. Das macht das Leben dort weniger attraktiv: ein Teufelskreis.", "Weniger Menschen, weniger Angebote.")
multi("Welche Folgen hat die Alterung der Bevölkerung für ganz Deutschland?", ["mehr Bedarf an Pflege und Gesundheitsversorgung",
      "Fachkräftemangel in vielen Berufen", "weniger Beitragszahler pro Rentner", "mehr Kinder in den Schulen"], [0, 1, 2],
      "Die Rentenversicherung beruht auf dem Generationenvertrag: Die Arbeitenden zahlen die Renten der Älteren.", "Mehr Rentner, weniger Erwerbstätige.")
mc("Was ist der Generationenvertrag?", ["Die heute Erwerbstätigen bezahlen mit ihren Beiträgen die Renten der heutigen Rentner.",
   "Ein Vertrag beim Hauskauf.", "Großeltern vererben ihr Geld.", "Kinder müssen Miete zahlen."], 0,
   "Wenn es immer mehr Rentner und weniger Erwerbstätige gibt, gerät dieses System unter Druck.", "Generationen = Jung und Alt.")
mc("Was gibt der Altenquotient an?", ["wie viele Menschen ab 65 Jahren auf 100 Menschen im Erwerbsalter kommen", "das Durchschnittsalter",
   "die Zahl der Altenheime", "die Lebenserwartung von Männern"], 0,
   "Ein steigender Altenquotient zeigt, dass immer weniger Erwerbstätige für immer mehr Ältere aufkommen.", "Alte im Verhältnis zu Erwerbsfähigen.")
calc("In einer Gemeinde leben 3000 Menschen im Erwerbsalter (20 bis 64 Jahre) und 1200 Menschen ab 65 Jahren. Wie hoch ist der Altenquotient (Ältere je 100 Erwerbsfähige)?",
     "40", "1200 : 3000 · 100 = 40. Auf 100 Menschen im Erwerbsalter kommen 40 Ältere.", "Ältere geteilt durch Erwerbsfähige, mal 100.")
multi("Welche Maßnahmen können dem Fachkräftemangel entgegenwirken?", ["Zuwanderung von Fachkräften", "bessere Kinderbetreuung, damit Eltern arbeiten können",
      "Aus- und Weiterbildung", "Schulen schließen"], [0, 1, 2],
      "Mehrere Maßnahmen werden kombiniert, weil keine allein ausreicht.", "Mehr Menschen, die arbeiten können.")
mc("Was ist Raumordnung?", ["die übergeordnete Planung, wie Flächen in einem Land genutzt und entwickelt werden sollen", "das Aufräumen eines Zimmers",
   "die Sitzordnung in einer Schule", "die Reihenfolge von Ländern im Atlas"], 0,
   "Ziel ist, gleichwertige Lebensverhältnisse in allen Teilräumen zu schaffen und Nutzungen sinnvoll zu verteilen.", "Raum + Ordnung.")
order("Ordne die Planungsebenen von der größten zur kleinsten.",
      ["Raumordnung des Bundes", "Landesentwicklungsprogramm des Landes", "Regionalplan", "Flächennutzungsplan der Gemeinde",
       "Bebauungsplan für ein Baugebiet"],
      "Jede Ebene muss die Vorgaben der höheren Ebene beachten (Gegenstromprinzip: Die unteren Ebenen wirken aber auch nach oben mit).",
      "Von ganz Deutschland bis zu einem einzelnen Wohngebiet.")
mc("Was legt ein Flächennutzungsplan fest?", ["für das ganze Gemeindegebiet, welche Flächen künftig wofür genutzt werden sollen",
   "die genaue Höhe jedes einzelnen Hauses", "die Steuern der Gemeinde", "die Fahrpläne der Busse"], 0,
   "Der Flächennutzungsplan ist ein vorbereitender Plan: Er zeigt z. B. Wohnbauflächen, Gewerbe, Grünflächen und Landwirtschaft.",
   "Er betrifft die ganze Gemeinde.")
match("Ordne die Pläne ihrem Merkmal zu.",
      [["Flächennutzungsplan", "vorbereitender Plan für das ganze Gemeindegebiet"], ["Bebauungsplan", "verbindliche Regeln für ein einzelnes Baugebiet"],
       ["Landesentwicklungsprogramm", "Ziele für die Entwicklung des ganzen Bundeslandes"]],
      "Flächennutzungs- und Bebauungsplan heißen zusammen Bauleitplanung.", "Ganze Gemeinde, einzelnes Baugebiet, ganzes Land.")
multi("Wie können sich Bürgerinnen und Bürger an der Planung beteiligen?", ["Pläne einsehen, wenn sie öffentlich ausgelegt werden",
      "Stellungnahmen und Einwände einreichen", "an Bürgerversammlungen teilnehmen", "Pläne heimlich ändern"], [0, 1, 2],
      "Bürgerbeteiligung ist bei der Bauleitplanung gesetzlich vorgeschrieben.", "Öffentlich = für alle zugänglich.")
mc("Was ist eine Gebietsreform?", ["eine Neugliederung von Gemeinden oder Landkreisen, z. B. durch Zusammenschluss",
   "eine neue Landkarte im Atlas", "ein Umzug in ein anderes Land", "eine neue Schulreform"], 0,
   "Größere Einheiten sollen die Verwaltung leistungsfähiger machen. In Thüringen haben sich seit 2018 viele Gemeinden zusammengeschlossen.", "Gebiete werden neu geordnet.")
mc("Welches Argument wird oft für Gemeindezusammenschlüsse genannt?", ["Die Verwaltung wird leistungsfähiger und kostengünstiger.",
   "Die Orte werden schöner.", "Es regnet weniger.", "Es werden mehr Kinder geboren."], 0,
   "Gegenargumente sind oft weitere Wege zum Amt und die Sorge um die Identität des eigenen Dorfes.", "Größere Einheiten.")
mc("Welches Gegenargument nennen Bürger häufig gegen Gemeindezusammenschlüsse?", ["Verlust von Eigenständigkeit und Ortsidentität",
   "zu kurze Wege zur Verwaltung", "zu viele Arbeitsplätze", "zu niedrige Einwohnerzahl der neuen Gemeinde"], 0,
   "Hier zeigt sich raumbezogene Identität: Viele fühlen sich ihrem Dorf stark verbunden.", "Denke an raumbezogene Identität.")
mc("Was ist ein Oberzentrum im System der zentralen Orte?", ["eine Stadt mit hochspezialisierten Angeboten wie Universität, Theater und Fachkliniken",
   "ein Dorf mit Bäcker", "ein Gewerbegebiet", "ein Bahnhof"], 0,
   "In Thüringen sind zum Beispiel Erfurt, Jena und Gera Oberzentren. Sie versorgen auch das Umland.", "Die höchste Stufe der zentralen Orte.")
match("Ordne den zentralen Ort einem typischen Angebot zu.",
      [["Grundzentrum", "Grundschule, Hausarzt, Supermarkt"], ["Mittelzentrum", "Gymnasium, Krankenhaus, Kaufhaus"],
       ["Oberzentrum", "Universität, Theater, Spezialklinik"]],
      "Das Modell der zentralen Orte geht auf Walter Christaller (1933) zurück und wird in der Raumplanung bis heute genutzt.",
      "Je seltener ein Angebot gebraucht wird, desto höher die Stufe.")
mc("Was ist ein Pendler?", ["jemand, der regelmäßig zwischen Wohnort und Arbeits- oder Schulort hin- und herfährt", "jemand, der umzieht",
   "ein Tourist", "ein Busfahrer"], 0,
   "Pendeln ist eine Form räumlicher Mobilität ohne Wohnortwechsel.", "Denke an ein Uhrpendel.")
cloze("Wer in einen Ort zur Arbeit hineinfährt, ist dort ___pendler. Wer den Ort zur Arbeit verlässt, ist ___pendler.",
      [["Ein"], ["Aus"]], "Der Pendlersaldo ist Einpendler minus Auspendler.", "Hinein oder hinaus?")
calcs("In eine Stadt pendeln täglich 60 Tausend Menschen ein, 20 Tausend pendeln aus. Wie groß ist der Pendlersaldo in Tausend?",
      ["40 Tausend", "+40 Tausend", "40", "+40", "40000", "plus 40 Tausend"],
      "60 − 20 = +40 Tausend. Ein positiver Pendlersaldo zeigt, dass die Stadt viele Arbeitsplätze für das Umland bietet.", "Einpendler minus Auspendler.")
tf("Eine Stadt mit positivem Pendlersaldo hat mehr Einpendler als Auspendler.", True,
   "Richtig. Das ist typisch für Arbeitsmarktzentren wie Erfurt oder Jena.", "Positiv = mehr hinein als hinaus.")
match("Ordne die Formen räumlicher Mobilität zu.",
      [["Pendeln", "täglich zur Arbeit fahren, ohne umzuziehen"], ["Binnenwanderung", "Umzug von Thüringen nach Bayern"],
       ["internationale Migration", "Umzug aus einem anderen Staat nach Deutschland"]],
      "Bei Wanderung wird der Wohnsitz gewechselt, beim Pendeln nicht.", "Wohnsitz wechseln oder nicht?")
multi("Welche Gründe können jemanden dazu bringen, lieber zu pendeln statt umzuziehen?", ["eigenes Haus am Wohnort", "Familie und Freunde im Ort",
      "der Partner arbeitet am Wohnort", "es gibt am Wohnort keinerlei Straßen"], [0, 1, 2],
      "Individuelle Erwägungen wie Bindungen, Kosten und Lebensqualität bestimmen die Entscheidung.", "Was hält Menschen an ihrem Wohnort?")
mc("Welche Nachteile hat langes Pendeln?", ["Zeitverlust, Kosten, Stress und mehr Verkehr", "mehr Freizeit", "weniger CO₂", "kürzere Wege"], 0,
   "Homeoffice kann Pendeln verringern, ist aber nicht in allen Berufen möglich.", "Zeit, Geld, Umwelt.")
mc("Was ist mit „gleichwertigen Lebensverhältnissen“ als Ziel der Raumordnung gemeint?", ["Menschen sollen in Stadt und Land vergleichbar gute Chancen und Versorgung haben.",
   "Alle Orte sollen genau gleich aussehen.", "Alle müssen in Städten wohnen.", "Alle verdienen gleich viel."], 0,
   "Das heißt nicht „gleich“, sondern „gleichwertig“: Schule, Arzt, Internet und Arbeit sollen überall erreichbar sein.", "Gleichwertig heißt nicht gleich.")
multi("Wie können schrumpfende Dörfer die Versorgung sichern?", ["Bürgerbus oder Rufbus", "mobile Arztpraxis oder Telemedizin",
      "Dorfladen, der von Bürgern betrieben wird", "alle Straßen schließen"], [0, 1, 2],
      "Solche Ideen entstehen oft durch das Engagement der Bewohner selbst.", "Mobil und gemeinschaftlich.")
mc("Was versteht man unter Stadtumbau mit Rückbau, wie in manchen ostdeutschen Städten nach 2000?", ["leerstehende Wohnblöcke werden abgerissen oder verkleinert",
   "neue Hochhäuser werden gebaut", "Straßen werden verbreitert", "Dörfer werden eingemeindet"], 0,
   "Wegen Abwanderung standen viele Plattenbauwohnungen leer. Durch Rückbau wurden Wohnungsmarkt und Stadtbild stabilisiert.", "Rückbau = abreißen oder verkleinern.")
mc("Wie hoch ist die Lebenserwartung neugeborener Mädchen in Deutschland ungefähr?", ["etwa 83 Jahre", "etwa 60 Jahre", "etwa 100 Jahre",
   "etwa 45 Jahre"], 0, "Bei Jungen sind es etwa 78 Jahre. Um 1900 lag die Lebenserwartung noch unter 50 Jahren.", "Über 80.")
tf("Die Bevölkerung Deutschlands ist in den letzten Jahren vor allem durch Zuwanderung gewachsen.", True,
   "Richtig. Es sterben jedes Jahr mehr Menschen, als geboren werden. Ohne Zuwanderung würde die Bevölkerung schrumpfen.", "Es sterben mehr Menschen, als geboren werden.")
mc("Woran erkennt man in einer Bevölkerungspyramide die geburtenstarken Jahrgänge („Babyboomer“)?", ["an einer deutlichen Ausbuchtung bei den heute 55- bis 65-Jährigen",
   "an einer Einkerbung bei den Kindern", "an der Spitze", "gar nicht"], 0,
   "In den 1960er-Jahren wurden in Deutschland besonders viele Kinder geboren. Diese Jahrgänge gehen jetzt in Rente.", "Sie wurden um 1960 geboren.")
mc("Was sagt eine Einkerbung in der Bevölkerungspyramide oft aus?", ["In diesen Jahren wurden besonders wenige Kinder geboren, z. B. in Kriegs- oder Krisenzeiten.",
   "Diese Menschen sind besonders groß.", "Diese Jahrgänge sind alle ausgewandert.", "Es ist ein Druckfehler."], 0,
   "Die Pyramide ist wie ein Geschichtsbuch: Kriege, Geburtenknicke und Babybooms sind darin sichtbar.", "Kriege und Krisen.")
short("Wie nennt man den Plan, der für das ganze Gemeindegebiet die künftige Nutzung der Flächen darstellt?", ["Flächennutzungsplan", "FNP"],
      "Er wird vom Gemeinderat beschlossen und ist Grundlage für Bebauungspläne.", "Fläche + Nutzung + Plan.")
mc("Was ist Suburbanisierung im Umland von Erfurt oder Jena?", ["Familien ziehen aus der Stadt in neue Wohngebiete der Umlandgemeinden.",
   "Menschen ziehen aus Dörfern ins Ausland.", "Die Städte werden abgerissen.", "Firmen ziehen in die Innenstadt."], 0,
   "Viele Umlandgemeinden großer Städte wachsen, während entferntere Dörfer schrumpfen. Die neuen Bewohner pendeln dann oft in die Stadt.",
   "Sub = vor, Urbs = Stadt.")
tf("Ein Grundzentrum versorgt sein Umland mit Gütern des täglichen Bedarfs, ein Oberzentrum mit seltener gebrauchten, spezialisierten Angeboten.", True,
   "Richtig. Für eine Spezialklinik fährt man weiter als für den Supermarkt.", "Wie oft brauchst du eine Universität, wie oft einen Supermarkt?")
free("Jonas wohnt in einem kleinen Dorf in Ostthüringen. Seine Schule soll schließen. Nenne zwei Ursachen aus dem demografischen Wandel und schlage eine Maßnahme vor.",
     "Im Dorf werden weniger Kinder geboren, und junge Familien ziehen in Städte wie Jena oder Erfurt. Deshalb gibt es zu wenige Schüler. "
     "Eine Maßnahme wäre eine gemeinsame Schule mehrerer Dörfer mit gutem Schulbus oder eine Zuzugsförderung für Familien (Bauland, Kita).",
     ["zwei Ursachen (Geburten, Abwanderung, Alterung)", "eine sinnvolle Maßnahme"])


def main(out):
    pack = {"subject": "geografie", "version": 1, "title": "Geografie Klasse 5 bis 10 (Gymnasium Thüringen)",
            "source": "Lehrplan Geografie Gymnasium Thüringen 2012; Karten: Natural Earth (gemeinfrei)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
