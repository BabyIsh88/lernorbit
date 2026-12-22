"""Erzeugt mathewelt/backend/mathewelt/packs/biologie.json (Biologie Gymnasium Thüringen, Klasse 7 bis 10).

Aufruf: python tools/gen_biologie.py mathewelt/backend/mathewelt/packs/biologie.json
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"bio-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


def short(q, answers, explain, hint="", exact=False):
    """exact=True: Groß-/Kleinschreibung zählt, keine Tippfehler-Toleranz (z. B. Basenfolgen, Fachbegriffe)."""
    add("short", q, explain, hint, answers=answers, **({"exact": True} if exact else {}))


def cloze(q, gaps, explain, hint="", exact=False):
    add("cloze", q, explain, hint, gaps=gaps, **({"exact": True} if exact else {}))


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def image(q, img, answer, explain, hint=""):
    add("image", q, explain, hint, image=img, regions=REGIONS[img], answer=answer)


def free(q, model, criteria):
    add("free", q, "", model=model, criteria=criteria)


REGIONS = {
    "tierzelle": {"zellkern": "Zellkern", "zellmembran": "Zellmembran", "zellplasma": "Zellplasma",
                  "mitochondrium": "Mitochondrium"},
    "pflanzenzelle": {"zellwand": "Zellwand", "zellmembran": "Zellmembran", "zellkern": "Zellkern",
                      "zellplasma": "Zellplasma", "chloroplast": "Chloroplast", "vakuole": "Vakuole"},
    "insekt": {"kopf": "Kopf", "brust": "Brust", "hinterleib": "Hinterleib", "fuehler": "Fühler",
               "bein": "Bein", "fluegel": "Flügel"},
}

TOPICS = [
    {"id": "kennzeichen", "name": "Kennzeichen des Lebens", "grade": "7/8"},
    {"id": "wirbellose", "name": "Wirbellose Tiere im Überblick", "grade": "7/8"},
    {"id": "weichtiere", "name": "Weichtiere (Schnecken, Muscheln)", "grade": "7/8"},
    {"id": "ringelwuermer", "name": "Ringelwürmer (Regenwurm)", "grade": "7/8"},
    {"id": "insekten", "name": "Insekten", "grade": "7/8"},
    {"id": "spinnen_krebse", "name": "Spinnentiere und Krebstiere", "grade": "7/8"},
    {"id": "zellen", "name": "Zellen: Pflanzen- und Tierzelle", "grade": "7/8"},
    {"id": "mikroskop", "name": "Mikroskopieren", "grade": "7/8"},
    {"id": "bakterien_viren", "name": "Bakterien und Viren", "grade": "7/8"},
    {"id": "sinne_nerven", "name": "Sinnesorgane und Nervensystem", "grade": "7/8"},
    {"id": "ernaehrung", "name": "Ernährung und Verdauung", "grade": "7/8"},
    {"id": "pubertaet", "name": "Pubertät, Sexualität und Verhütung", "grade": "7/8", "sensitive": True,
     "note": "Sensibles Thema. Erst einschalten, wenn es im Unterricht dran war oder ihr zu Hause darüber gesprochen habt."},
    {"id": "einzeller", "name": "Einzeller: Pantoffeltierchen, Amöbe, Euglena", "grade": "7/8"},
]

# ------------------------------------------------------------------ Wirbellose
topic("wirbellose")
mc("Was haben alle wirbellosen Tiere gemeinsam?",
   ["Sie haben keine Wirbelsäule.", "Sie haben sechs Beine.", "Sie leben alle im Wasser.", "Sie haben alle einen Panzer."], 0,
   "Wirbellose sind alle Tiere ohne Wirbelsäule. Dazu gehören zum Beispiel Schnecken, Würmer, Insekten, Spinnen und Krebse.")
multi("Welche dieser Tiere sind Wirbellose?",
      ["Regenwurm", "Weinbergschnecke", "Honigbiene", "Kreuzspinne", "Grasfrosch", "Amsel"], [0, 1, 2, 3],
      "Frosch und Amsel haben eine Wirbelsäule, sie sind Wirbeltiere (Lurch und Vogel). Die anderen vier sind Wirbellose.",
      "Zwei der Tiere haben ein Skelett mit Wirbelsäule.")
tf("Mehr als neun von zehn Tierarten auf der Erde sind Wirbellose.", True,
   "Richtig. Die allermeisten Tierarten sind Wirbellose, allein die Insekten stellen mehr als die Hälfte aller bekannten Tierarten.")
match("Ordne jedes Tier seiner Gruppe zu.",
      [["Weinbergschnecke", "Weichtiere"], ["Regenwurm", "Ringelwürmer"], ["Marienkäfer", "Insekten"],
       ["Kreuzspinne", "Spinnentiere"], ["Flusskrebs", "Krebstiere"]],
      "Schnecke: Weichtier. Regenwurm: Ringelwurm. Marienkäfer: Insekt (6 Beine). Kreuzspinne: Spinnentier (8 Beine). Flusskrebs: Krebstier.")
short("Insekten, Spinnen und Krebse haben gegliederte Beine und ein Außenskelett. Wie heißt diese große Tiergruppe?",
      ["Gliederfüßer", "Gliederfüsser", "Arthropoden"],
      "Sie heißen Gliederfüßer (Arthropoden), weil ihre Beine aus mehreren beweglichen Gliedern bestehen.",
      "Schau dir die Beine an: Sie bestehen aus mehreren Gliedern.")
mc("Woraus besteht das Außenskelett der Gliederfüßer hauptsächlich?",
   ["aus Chitin", "aus Knochen", "aus Horn", "aus Knorpel"], 0,
   "Das Außenskelett besteht hauptsächlich aus Chitin. Bei Krebsen ist zusätzlich Kalk eingelagert, deshalb ist ihr Panzer besonders hart.")
tf("Gliederfüßer müssen sich häuten, damit sie wachsen können.", True,
   "Richtig. Das feste Außenskelett wächst nicht mit. Das Tier streift es ab und bildet ein neues, größeres.")
cloze("Tiere ohne Wirbelsäule nennt man ___. Insekten, Spinnen und Krebse haben ein ___ aus Chitin.",
      [["Wirbellose", "wirbellose Tiere", "Wirbellosen"], ["Außenskelett", "Aussenskelett", "Exoskelett"]],
      "Wirbellose haben keine Wirbelsäule. Gliederfüßer werden von einem Außenskelett aus Chitin gestützt und geschützt.")
mc("Welches Tier ist KEIN Gliederfüßer?", ["Regenwurm", "Ameise", "Hummer", "Zecke"], 0,
   "Der Regenwurm hat keine Beine und kein Außenskelett, er ist ein Ringelwurm. Ameise (Insekt), Hummer (Krebs) und Zecke (Spinnentier) sind Gliederfüßer.")
tf("Die Zecke ist ein Insekt.", False,
   "Falsch. Die Zecke hat acht Beine und gehört zu den Spinnentieren, genauer zu den Milben.",
   "Zähl die Beine einer Zecke.")

# ------------------------------------------------------------------ Weichtiere
topic("weichtiere")
mc("Wie bewegt sich eine Weinbergschnecke fort?",
   ["Sie kriecht auf einer Schleimspur mit ihrem muskulösen Fuß.", "Sie läuft auf sechs kurzen Beinen.",
    "Sie zieht sich mit ihren Fühlern vorwärts.", "Sie rollt in ihrem Gehäuse."], 0,
   "Über den Kriechfuß laufen Muskelwellen. Der Schleim verringert die Reibung und schützt den Fuß.")
multi("Welche Körperteile hat eine Weinbergschnecke?",
      ["Kopf", "Fuß", "Eingeweidesack", "Mantel", "sechs Beine", "Facettenaugen"], [0, 1, 2, 3],
      "Weichtiere bestehen aus Kopf, Fuß, Eingeweidesack und Mantel. Der Mantel bildet bei der Schnecke das Gehäuse.")
tf("Die Weinbergschnecke ist ein Zwitter.", True,
   "Richtig. Jede Weinbergschnecke hat männliche und weibliche Geschlechtsorgane. Zur Paarung braucht sie trotzdem eine zweite Schnecke.")
mc("Wo sitzen die Augen der Weinbergschnecke?",
   ["an der Spitze der großen Fühler", "an der Spitze der kleinen Fühler", "unten am Fuß", "am Gehäuse"], 0,
   "Die Augen sitzen oben an den beiden großen Fühlern. Mit den kleinen Fühlern riecht und tastet die Schnecke.")
mc("Womit zerkleinert die Schnecke ihre Nahrung?",
   ["mit der Raspelzunge", "mit Zähnen im Kiefer", "mit ihren Fühlern", "mit ihrem Fuß"], 0,
   "Die Raspelzunge (Radula) ist mit vielen winzigen Zähnchen besetzt. Damit raspelt die Schnecke Blätter ab.")
multi("Welche Tiere gehören zu den Weichtieren?",
      ["Weinbergschnecke", "Miesmuschel", "Tintenfisch", "Nacktschnecke", "Seestern", "Regenwurm"], [0, 1, 2, 3],
      "Schnecken, Muscheln und Tintenfische sind Weichtiere. Der Seestern ist ein Stachelhäuter, der Regenwurm ein Ringelwurm.",
      "Auch der Tintenfisch hat einen weichen Körper ohne Knochen.")
tf("Muscheln filtern ihre Nahrung aus dem Wasser.", True,
   "Richtig. Muscheln strudeln Wasser durch ihren Körper und fangen darin schwebende Nahrungsteilchen mit den Kiemen ab.")
mc("Wie übersteht die Weinbergschnecke den Winter?",
   ["Sie gräbt sich ein, verschließt ihr Gehäuse mit einem Kalkdeckel und überwintert in Kältestarre.",
    "Sie wandert in wärmere Gegenden.", "Sie frisst den ganzen Winter weiter.", "Sie häutet sich und bekommt ein dickeres Gehäuse."], 0,
   "Im Herbst gräbt sie sich in den Boden ein und verschließt das Gehäuse mit einem Kalkdeckel. Ihr Stoffwechsel läuft dann ganz langsam.")

# ------------------------------------------------------------------ Ringelwürmer
topic("ringelwuermer")
mc("Warum gehört der Regenwurm zu den Ringelwürmern?",
   ["Sein Körper besteht aus vielen gleichartigen Ringen (Segmenten).", "Er rollt sich bei Gefahr zu einem Ring zusammen.",
    "Er hat einen Ring aus Borsten um den Kopf.", "Er bewegt sich im Kreis."], 0,
   "Der Körper des Regenwurms ist in über 100 fast gleich gebaute Abschnitte gegliedert, die Segmente.")
mc("Wie atmet der Regenwurm?", ["durch seine feuchte Haut", "mit Lungen", "mit Kiemen", "durch Atemlöcher an der Seite"], 0,
   "Der Regenwurm hat Hautatmung. Sauerstoff gelangt durch die feuchte Haut ins Blut. Trocknet die Haut aus, kann er nicht mehr atmen.")
tf("Wenn es stark regnet, kommen Regenwürmer unter anderem deshalb an die Oberfläche, weil ihre Gänge mit Wasser volllaufen.", True,
   "Richtig. In nassen Gängen kann der Wurm schlechter atmen. Außerdem nutzen Regenwürmer feuchte Nächte, um an der Oberfläche weite Strecken zu wandern.")
mc("Wie bewegt sich der Regenwurm im Boden vorwärts?",
   ["Ring- und Längsmuskeln ziehen sich abwechselnd zusammen, Borsten halten ihn fest.", "Er schlängelt sich wie eine Schlange.",
    "Er schiebt sich mit kleinen Beinen vorwärts.", "Er saugt sich mit dem Mund fest und zieht den Körper nach."], 0,
   "Ziehen sich die Ringmuskeln zusammen, wird der Wurm lang und dünn. Ziehen sich die Längsmuskeln zusammen, wird er kurz und dick. Die Borsten verhindern das Zurückrutschen.")
multi("Wie nützt der Regenwurm dem Boden?",
      ["Er lockert und belüftet den Boden.", "Er zersetzt Pflanzenreste zu Humus.", "Er durchmischt die Bodenschichten.",
       "Er bestäubt Blüten.", "Er frisst Blattläuse."], [0, 1, 2],
      "Mit seinen Gängen belüftet er den Boden und Wasser versickert besser. Aus Laub und Pflanzenresten entsteht in seinem Darm nährstoffreicher Humus.")
tf("Der Regenwurm hat Augen.", False,
   "Falsch. Er hat keine Augen, kann aber mit Lichtsinneszellen in der Haut hell und dunkel unterscheiden.")
short("Wie heißt der verdickte, hellere Abschnitt am Körper des Regenwurms, der bei der Fortpflanzung wichtig ist?",
      ["Gürtel", "Clitellum", "Gürtel (Clitellum)"],
      "Der Gürtel (Clitellum) bildet einen Schleimring, in dem die Eier abgelegt werden. Daraus entsteht ein Kokon.")
cloze("Der Regenwurm ist ein ___, er hat männliche und weibliche Geschlechtsorgane. Er atmet über die feuchte ___.",
      [["Zwitter"], ["Haut"]],
      "Regenwürmer sind Zwitter und atmen über die Haut.")

# ------------------------------------------------------------------ Insekten
topic("insekten")
image("Tippe auf die Brust (Bruststück) des Insekts.", "insekt", "brust",
      "Insekten haben drei Körperabschnitte: Kopf, Brust und Hinterleib. An der Brust sitzen Beine und Flügel.",
      "Die Brust ist der mittlere Körperabschnitt.")
image("Tippe auf den Hinterleib des Insekts.", "insekt", "hinterleib",
      "Der Hinterleib ist der hintere, meist größte Körperabschnitt. Darin liegen Verdauungs- und Fortpflanzungsorgane.")
image("Tippe auf einen Fühler.", "insekt", "fuehler",
      "Mit den Fühlern riechen und tasten Insekten. Sie sitzen am Kopf.")
mc("Wie viele Beine hat ein ausgewachsenes Insekt?", ["sechs", "acht", "vier", "zehn"], 0,
   "Alle Insekten haben sechs Beine, also drei Beinpaare. Spinnen haben acht.")
multi("Welche Merkmale haben alle ausgewachsenen Insekten?",
      ["drei Körperabschnitte", "sechs Beine", "ein Paar Fühler", "ein Außenskelett", "acht Beine", "zwei Körperabschnitte"],
      [0, 1, 2, 3],
      "Kopf, Brust und Hinterleib, sechs Beine, zwei Fühler und ein Außenskelett aus Chitin. Die meisten haben außerdem Flügel.")
mc("An welchem Körperabschnitt sitzen bei Insekten Beine und Flügel?", ["an der Brust", "am Kopf", "am Hinterleib", "verteilt auf alle drei"], 0,
   "Beine und Flügel sitzen an der Brust. Deshalb hat die Brust kräftige Muskeln.")
order("Bring die vollständige Verwandlung eines Schmetterlings in die richtige Reihenfolge.",
      ["Ei", "Raupe (Larve)", "Puppe", "Schmetterling"],
      "Bei der vollständigen Verwandlung gibt es ein Puppenstadium: Ei, Larve, Puppe, fertiges Insekt.")
mc("Welche Entwicklung gehört zur unvollständigen Verwandlung (zum Beispiel bei der Heuschrecke)?",
   ["Ei → Larve → Insekt, ohne Puppe", "Ei → Raupe → Puppe → Insekt", "Ei → Insekt, ohne Larve", "Larve → Ei → Insekt"], 0,
   "Bei der unvollständigen Verwandlung sehen die Larven dem fertigen Tier schon ähnlich. Sie häuten sich mehrmals, ein Puppenstadium fehlt.")
match("Ordne jedem Insekt seine Mundwerkzeuge zu.",
      [["Stechmücke", "stechend-saugend"], ["Schmetterling", "saugend (Saugrüssel)"], ["Heuschrecke", "beißend-kauend"],
       ["Stubenfliege", "leckend-saugend"]],
      "Die Mundwerkzeuge passen zur Nahrung: Blut stechen, Nektar saugen, Blätter kauen, flüssige Nahrung auftupfen.")
mc("Womit atmen Insekten?", ["mit Tracheen (Atemröhren)", "mit Lungen", "mit Kiemen", "nur durch die Haut"], 0,
   "Ein feines Röhrensystem, die Tracheen, bringt die Luft direkt zu den Organen. Es öffnet sich durch Atemlöcher am Körper.")
mc("Woraus bestehen die Facettenaugen von Insekten?", ["aus vielen kleinen Einzelaugen", "aus einer großen Linse",
                                                       "aus Lichtsinneszellen in der Haut", "aus zwei Augen mit Pupille"], 0,
   "Ein Facettenauge setzt sich aus vielen Einzelaugen zusammen. Jedes liefert einen Bildpunkt, zusammen entsteht ein Mosaikbild.")
tf("Bienen sind für die Bestäubung vieler Obstbäume wichtig.", True,
   "Richtig. Beim Nektarsammeln tragen Bienen Pollen von Blüte zu Blüte. Ohne Bestäubung entstehen keine Früchte.")
short("Wie heißt das Stadium zwischen Raupe und Schmetterling?", ["Puppe"],
      "Die Raupe verpuppt sich. In der Puppe wird der Körper zum Schmetterling umgebaut.")
tf("Spinnen sind Insekten.", False, "Falsch. Spinnen haben acht Beine, zwei Körperabschnitte und keine Fühler. Sie sind Spinnentiere.")
free("Erkläre in zwei bis drei Sätzen, warum Bienen für den Obstanbau wichtig sind.",
     "Bienen fliegen von Blüte zu Blüte, um Nektar und Pollen zu sammeln. Dabei bleibt Pollen an ihnen hängen und gelangt auf andere Blüten (Bestäubung). Nur bestäubte Blüten entwickeln Früchte wie Äpfel oder Kirschen.",
     ["Bestäubung erwähnt", "Pollen von Blüte zu Blüte", "ohne Bestäubung keine Früchte"])

# ------------------------------------------------------------------ Spinnen und Krebse
topic("spinnen_krebse")
mc("Wie viele Beine haben Spinnentiere?", ["acht", "sechs", "zehn", "vier"], 0,
   "Spinnentiere haben acht Beine, also vier Beinpaare.")
multi("Welche Merkmale hat die Kreuzspinne?",
      ["acht Beine", "zwei Körperabschnitte", "Spinnwarzen", "keine Fühler", "sechs Beine", "Facettenaugen"], [0, 1, 2, 3],
      "Spinnen haben Vorderkörper und Hinterleib, acht Beine, keine Fühler und Spinnwarzen am Hinterleib. Statt Facettenaugen haben sie Punktaugen.")
mc("Wozu dienen die Spinnwarzen?", ["Sie stellen die Spinnfäden her.", "Sie dienen zum Atmen.", "Sie sind Augen.", "Damit schmeckt die Spinne."], 0,
   "Aus den Spinnwarzen am Hinterleib kommt die Spinnseide. Damit baut die Kreuzspinne ihr Radnetz.")
mc("Wie frisst die Kreuzspinne ihre Beute?",
   ["Sie spritzt Verdauungssaft hinein und saugt die Beute dann aus.", "Sie kaut die Beute mit Zähnen.",
    "Sie schluckt die Beute im Ganzen.", "Sie filtert sie aus dem Wasser."], 0,
   "Das nennt man Außenverdauung. Die Beute wird außerhalb des Spinnenkörpers verflüssigt.")
tf("Zecken und Milben gehören zu den Spinnentieren.", True,
   "Richtig. Sie haben acht Beine und gehören zu den Spinnentieren, auch wenn sie keine Netze bauen.")
mc("Welches Tier ist ein Krebstier?", ["Kellerassel", "Tausendfüßer", "Weberknecht", "Silberfischchen"], 0,
   "Asseln sind Krebstiere, die an Land leben. Der Weberknecht ist ein Spinnentier, das Silberfischchen ein Insekt.")
mc("Womit atmen die meisten Krebstiere?", ["mit Kiemen", "mit Lungen", "mit Tracheen", "durch Spinnwarzen"], 0,
   "Die meisten Krebstiere leben im Wasser und atmen mit Kiemen. Auch die Kellerassel braucht deshalb feuchte Orte.")
match("Ordne die Anzahl der Laufbeine zu.",
      [["Insekt", "6 Beine"], ["Spinne", "8 Beine"], ["Flusskrebs", "10 Beine (davon 2 mit Scheren)"]],
      "Insekten haben 6, Spinnentiere 8 und Zehnfußkrebse wie der Flusskrebs 10 Beine. Das vordere Beinpaar trägt die Scheren.")

# ------------------------------------------------------------------ Zellen
topic("zellen")
image("Tippe auf den Zellkern.", "tierzelle", "zellkern",
      "Der Zellkern enthält die Erbinformation und steuert die Zelle.")
image("Tippe auf die Zellmembran.", "tierzelle", "zellmembran",
      "Die Zellmembran ist die dünne Hülle, die die Zelle begrenzt. Sie regelt, welche Stoffe hinein- und hinausgelangen.",
      "Sie ist ganz außen und sehr dünn.")
image("Tippe auf einen Chloroplasten.", "pflanzenzelle", "chloroplast",
      "Chloroplasten sind grün, weil sie Blattgrün (Chlorophyll) enthalten. In ihnen findet die Fotosynthese statt.",
      "Achte auf die Farbe.")
image("Tippe auf die Vakuole.", "pflanzenzelle", "vakuole",
      "Die große Vakuole ist mit Zellsaft gefüllt. Sie gibt der Pflanzenzelle zusammen mit der Zellwand Festigkeit.")
image("Tippe auf die Zellwand.", "pflanzenzelle", "zellwand",
      "Die Zellwand liegt außen um die Zellmembran. Nur Pflanzenzellen haben sie.",
      "Sie ist die dicke, äußerste Schicht.")
mc("Welcher Teil der Zelle enthält die Erbinformation?", ["Zellkern", "Vakuole", "Zellwand", "Chloroplast"], 0,
   "Im Zellkern liegt die Erbinformation (DNA). Er steuert alle Vorgänge in der Zelle.")
multi("Was haben nur Pflanzenzellen, aber keine Tierzellen?",
      ["Zellwand", "Chloroplasten", "große Vakuole", "Zellkern", "Zellmembran", "Zellplasma"], [0, 1, 2],
      "Zellkern, Zellmembran und Zellplasma haben beide. Zellwand, Chloroplasten und eine große Vakuole gibt es nur in Pflanzenzellen.")
mc("Wo findet die Fotosynthese statt?", ["in den Chloroplasten", "im Zellkern", "in der Vakuole", "in der Zellwand"], 0,
   "In den Chloroplasten stellt die Pflanze mithilfe von Licht aus Kohlenstoffdioxid und Wasser Traubenzucker her.")
match("Ordne jedem Zellbestandteil seine Aufgabe zu.",
      [["Zellkern", "steuert die Zelle und enthält die Erbinformation"],
       ["Zellmembran", "begrenzt die Zelle und regelt den Stoffaustausch"],
       ["Zellwand", "gibt der Pflanzenzelle Form und Festigkeit"],
       ["Chloroplast", "Ort der Fotosynthese"],
       ["Mitochondrium", "gewinnt Energie für die Zelle (Zellatmung)"]],
      "Jeder Zellbestandteil hat seine Aufgabe, wie Organe in unserem Körper. Man nennt sie deshalb Zellorganellen.")
tf("Alle Lebewesen bestehen aus Zellen.", True,
   "Richtig. Manche bestehen nur aus einer einzigen Zelle (Einzeller wie Bakterien), andere aus Billionen Zellen (wie wir).")
short("Wie heißt die kleinste lebende Baueinheit aller Lebewesen?", ["Zelle", "die Zelle"],
      "Die Zelle ist die kleinste Einheit, die alle Merkmale des Lebens zeigt: Stoffwechsel, Wachstum, Fortpflanzung, Reizbarkeit.")
cloze("Die Zelle wird von der ___ begrenzt. Im Inneren befindet sich das ___, in dem der Zellkern liegt.",
      [["Zellmembran", "Membran"], ["Zellplasma", "Cytoplasma", "Zytoplasma", "Plasma"]],
      "Zellmembran außen, Zellplasma innen, darin der Zellkern und die anderen Zellorganellen.")
tf("Tierzellen haben eine Zellwand.", False,
   "Falsch. Tierzellen werden nur von der Zellmembran begrenzt. Deshalb sind sie oft rundlich und nicht eckig wie Pflanzenzellen.")
mc("Was ist ein Gewebe?", ["ein Verband aus gleichartigen Zellen mit derselben Aufgabe", "eine einzelne große Zelle",
                           "ein Teil des Zellkerns", "eine Gruppe verschiedener Organe"], 0,
   "Viele gleichartige Zellen bilden ein Gewebe, zum Beispiel Muskelgewebe. Verschiedene Gewebe zusammen bilden ein Organ.")
order("Bring die Ebenen in die richtige Reihenfolge, vom Kleinsten zum Größten.",
      ["Zelle", "Gewebe", "Organ", "Organsystem", "Organismus"],
      "Zellen bilden Gewebe, Gewebe bilden Organe, Organe arbeiten in Organsystemen zusammen, alle zusammen ergeben den Organismus.")
free("Nenne zwei Unterschiede zwischen einer Pflanzenzelle und einer Tierzelle.",
     "Die Pflanzenzelle hat eine Zellwand, Chloroplasten und eine große Vakuole. Die Tierzelle hat das alles nicht und ist meist rundlich statt eckig.",
     ["zwei richtige Unterschiede (Zellwand, Chloroplasten, Vakuole, Form)"])

# ------------------------------------------------------------------ Mikroskop
topic("mikroskop")
mc("Wie berechnet man die Gesamtvergrößerung eines Mikroskops?",
   ["Vergrößerung des Okulars mal Vergrößerung des Objektivs", "Vergrößerung des Okulars plus Vergrößerung des Objektivs",
    "nur die Vergrößerung des Objektivs", "Vergrößerung des Objektivs geteilt durch die des Okulars"], 0,
   "Man multipliziert beide Werte. Beispiel: 10-fach mal 40-fach ergibt 400-fache Vergrößerung.")
short("Das Okular vergrößert 10-fach, das Objektiv 40-fach. Wie groß ist die Gesamtvergrößerung? (Nur die Zahl)",
      ["400", "400-fach", "400fach", "400 fach", "400x", "400-fache"],
      "10 · 40 = 400. Das Bild erscheint 400-fach vergrößert.", "Okular mal Objektiv.")
order("Bring die Schritte beim Mikroskopieren in die richtige Reihenfolge.",
      ["Präparat auf den Objekttisch legen und festklemmen", "mit dem kleinsten Objektiv beginnen und mit dem Grobtrieb scharf stellen",
       "mit dem Feintrieb nachschärfen", "zum nächstgrößeren Objektiv wechseln und mit dem Feintrieb scharf stellen"],
      "Man beginnt immer mit der kleinsten Vergrößerung. So findet man die Stelle leichter und das Objektiv stößt nicht gegen das Präparat.")
match("Ordne jedem Teil des Mikroskops seine Aufgabe zu.",
      [["Okular", "Linse, durch die man hineinschaut"], ["Objektiv", "Linse direkt über dem Präparat"],
       ["Objekttisch", "Auflage für den Objektträger"], ["Blende", "regelt, wie viel Licht durchkommt"],
       ["Feintrieb", "stellt das Bild ganz genau scharf"]],
      "Das Licht geht von unten durch das Präparat, dann durch Objektiv und Okular ins Auge.")
tf("Beim Mikroskopieren beginnt man immer mit der stärksten Vergrößerung.", False,
   "Falsch. Man beginnt mit der schwächsten Vergrößerung und wechselt erst dann zur stärkeren.")
mc("Was brauchst du für ein Frischpräparat von Zwiebelhaut?",
   ["Objektträger, einen Wassertropfen und ein Deckgläschen", "nur einen Objektträger", "einen Wassertropfen und ein Blatt Papier",
    "eine Lupe und Kleber"], 0,
   "Das Häutchen kommt in einen Wassertropfen auf den Objektträger und wird mit dem Deckgläschen abgedeckt.")
tf("Das Deckgläschen legt man schräg von der Seite auf, damit keine Luftblasen entstehen.", True,
   "Richtig. Man setzt es an einer Kante auf und senkt es langsam ab. So wird die Luft herausgedrückt.")
mc("Wer gab der Zelle ihren Namen, als er 1665 dünne Korkscheiben unter dem Mikroskop betrachtete?",
   ["Robert Hooke", "Charles Darwin", "Isaac Newton", "Albert Einstein"], 0,
   "Robert Hooke sah kleine Kammern im Kork und nannte sie „cells“, also Zellen.")

# ------------------------------------------------------------------ Bakterien und Viren
topic("bakterien_viren")
mc("Was unterscheidet eine Bakterienzelle von Pflanzen- und Tierzellen?",
   ["Sie hat keinen Zellkern, die Erbinformation liegt frei im Zellplasma.", "Sie hat zwei Zellkerne.",
    "Sie hat keine Zellmembran.", "Sie besteht aus vielen Zellen."], 0,
   "Bakterien sind Einzeller ohne echten Zellkern. Ihre Erbinformation liegt als ringförmiger Faden im Zellplasma.")
tf("Viren sind Lebewesen mit einem eigenen Stoffwechsel.", False,
   "Falsch. Viren haben keinen eigenen Stoffwechsel und können sich nicht allein vermehren. Deshalb zählen sie nicht zu den Lebewesen.")
mc("Wie vermehren sich Viren?",
   ["Sie dringen in Wirtszellen ein und lassen diese neue Viren herstellen.", "durch Zweiteilung", "durch Sporen", "durch Eier"], 0,
   "Viren bringen ihre Erbinformation in eine Wirtszelle. Die Zelle baut dann neue Viren und wird dabei oft zerstört.")
multi("Wobei sind Bakterien nützlich?",
      ["bei der Herstellung von Joghurt", "bei der Verdauung im Darm", "beim Reinigen von Abwasser in der Kläranlage",
       "bei der Herstellung von Sauerkraut", "beim Auslösen einer Grippe", "beim Auslösen von Masern"], [0, 1, 2, 3],
      "Viele Bakterien sind nützlich. Grippe und Masern werden dagegen von Viren ausgelöst.")
mc("Wogegen helfen Antibiotika?", ["gegen Bakterien", "gegen Viren", "gegen Bakterien und Viren", "gegen Allergien"], 0,
   "Antibiotika töten Bakterien oder hemmen ihr Wachstum. Gegen Viren wirken sie nicht.")
tf("Bei einer Erkältung durch Viren helfen Antibiotika.", False,
   "Falsch. Erkältungen werden meist von Viren ausgelöst, dagegen wirken Antibiotika nicht. Unnötige Antibiotika fördern sogar resistente Bakterien.")
mc("Wie vermehren sich Bakterien?", ["durch Zweiteilung", "nur in Wirtszellen", "durch Samen", "durch Knospen an der Zellwand"], 0,
   "Ein Bakterium teilt sich in zwei. Unter guten Bedingungen geht das alle 20 Minuten, deshalb vermehren sie sich sehr schnell.")
mc("Welche Krankheit wird durch Viren ausgelöst?", ["Grippe", "Wundstarrkrampf (Tetanus)", "Borreliose", "Salmonellenvergiftung"], 0,
   "Grippe wird von Influenza-Viren ausgelöst. Tetanus, Borreliose und Salmonellenvergiftung werden von Bakterien verursacht.")
mc("Was bewirkt eine Impfung?",
   ["Das Immunsystem lernt den Erreger kennen und kann ihn später schnell abwehren.", "Sie tötet alle Bakterien im Körper.",
    "Sie heilt eine Krankheit, die man schon hat.", "Sie ersetzt das Immunsystem."], 0,
   "Bei der Impfung bekommt der Körper abgeschwächte Erreger oder Teile davon. Er bildet Antikörper und Gedächtniszellen, die bei einer echten Ansteckung sofort helfen.")

# ------------------------------------------------------------------ Sinne und Nerven
topic("sinne_nerven")
match("Ordne jedem Sinnesorgan den Reiz zu, den es aufnimmt.",
      [["Auge", "Licht"], ["Ohr", "Schall"], ["Nase", "Duftstoffe"], ["Zunge", "Geschmacksstoffe"],
       ["Haut", "Berührung, Druck, Wärme und Kälte"]],
      "Jedes Sinnesorgan hat Sinneszellen für eine bestimmte Art von Reiz.")
mc("Wo im Auge liegen die Lichtsinneszellen?", ["in der Netzhaut", "in der Linse", "in der Hornhaut", "in der Iris"], 0,
   "Die Netzhaut kleidet das Auge innen aus. Ihre Sinneszellen (Stäbchen und Zapfen) wandeln Licht in Nervensignale um.")
mc("Was regelt die Pupille?", ["wie viel Licht ins Auge fällt", "die Farbe der Augen", "die Schärfe in der Ferne", "den Tränenfluss"], 0,
   "Die Iris verengt oder erweitert die Pupille. So kommt bei Helligkeit weniger und bei Dunkelheit mehr Licht ins Auge.")
tf("Im Dunkeln wird die Pupille kleiner.", False,
   "Falsch. Im Dunkeln wird die Pupille größer, damit mehr Licht ins Auge fällt. Im Hellen wird sie klein.")
order("In welcher Reihenfolge durchquert das Licht das Auge?",
      ["Hornhaut", "Pupille", "Linse", "Glaskörper", "Netzhaut"],
      "Das Licht geht durch die Hornhaut und die Pupille, wird von der Linse gebündelt, durchquert den Glaskörper und trifft auf die Netzhaut.")
mc("Wo liegt das Gleichgewichtsorgan?", ["im Innenohr", "in der Ohrmuschel", "im Kleinhirn", "in den Füßen"], 0,
   "Das Gleichgewichtsorgan liegt im Innenohr, gleich neben der Hörschnecke.")
order("In welcher Reihenfolge gelangt der Schall durch das Ohr?",
      ["Ohrmuschel", "Gehörgang", "Trommelfell", "Gehörknöchelchen", "Hörschnecke"],
      "Die Ohrmuschel fängt den Schall auf. Das Trommelfell schwingt, die Gehörknöchelchen übertragen die Schwingung auf die Hörschnecke mit den Sinneszellen.")
multi("Wie heißen die drei Gehörknöchelchen?", ["Hammer", "Amboss", "Steigbügel", "Sattel", "Trommel", "Hufeisen"], [0, 1, 2],
      "Hammer, Amboss und Steigbügel liegen im Mittelohr. Der Steigbügel ist der kleinste Knochen des Menschen.")
order("Bring den Ablauf von Reiz und Reaktion in die richtige Reihenfolge.",
      ["Ein Reiz trifft auf Sinneszellen", "Nerven leiten die Information zum Gehirn", "Das Gehirn verarbeitet sie und entscheidet",
       "Nerven leiten den Befehl zu den Muskeln", "Die Muskeln reagieren"],
      "Reiz → Sinnesorgan → Nerven → Gehirn → Nerven → Muskel → Reaktion.")
mc("Was ist ein Reflex?",
   ["eine sehr schnelle Reaktion, die ohne Nachdenken abläuft", "eine Bewegung, die man lange geübt hat",
    "eine Entscheidung nach gründlichem Überlegen", "ein Spiegelbild im Auge"], 0,
   "Reflexe wie der Lidschlussreflex schützen uns. Die Information läuft dabei oft nur bis zum Rückenmark und gleich zurück zum Muskel.")
multi("Was gehört zum Zentralnervensystem?", ["Gehirn", "Rückenmark", "Nerven in den Armen", "Netzhaut"], [0, 1],
      "Gehirn und Rückenmark bilden das Zentralnervensystem. Die Nerven im Körper verbinden es mit Sinnesorganen und Muskeln.")
tf("Sehr lauter Lärm kann das Gehör dauerhaft schädigen.", True,
   "Richtig. Zu laute Musik, besonders über Kopfhörer, kann die Sinneszellen in der Hörschnecke für immer zerstören.")
cloze("Die Linse erzeugt auf der ___ ein Bild. Der ___ leitet die Signale zum Gehirn.",
      [["Netzhaut"], ["Sehnerv"]],
      "Auf der Netzhaut entsteht ein kleines, umgedrehtes Bild. Über den Sehnerv gelangen die Signale ins Gehirn, wo wir es aufrecht sehen.")

# ------------------------------------------------------------------ Ernährung und Verdauung
topic("ernaehrung")
multi("Welche drei sind die Grundnährstoffe?", ["Kohlenhydrate", "Fette", "Eiweiße", "Vitamine", "Mineralstoffe", "Ballaststoffe"],
      [0, 1, 2],
      "Kohlenhydrate, Fette und Eiweiße liefern Energie und Baustoffe. Vitamine, Mineralstoffe und Ballaststoffe sind auch wichtig, liefern aber kaum Energie.")
match("Ordne jedem Stoff seine Hauptaufgabe im Körper zu.",
      [["Kohlenhydrate", "liefern schnell Energie"], ["Fette", "speichern Energie und schützen vor Kälte"],
       ["Eiweiße", "Baustoffe für Muskeln und Zellen"], ["Ballaststoffe", "fördern die Verdauung"],
       ["Vitamine", "steuern Vorgänge im Körper und schützen vor Mangelkrankheiten"]],
      "Eine ausgewogene Ernährung braucht alle diese Stoffe.")
order("Bring die Stationen der Nahrung in die richtige Reihenfolge.",
      ["Mund", "Speiseröhre", "Magen", "Dünndarm", "Dickdarm", "After"],
      "Im Mund wird zerkleinert, durch die Speiseröhre geht es in den Magen, im Dünndarm werden die Nährstoffe aufgenommen, im Dickdarm wird Wasser entzogen.")
mc("Wo beginnt die Verdauung von Stärke?", ["im Mund", "im Magen", "im Dickdarm", "in der Leber"], 0,
   "Der Speichel enthält ein Enzym, das Stärke in Zucker spaltet. Kaust du Brot lange, schmeckt es deshalb süßlich.")
mc("Wo werden die meisten Nährstoffe ins Blut aufgenommen?", ["im Dünndarm", "im Magen", "im Dickdarm", "in der Speiseröhre"], 0,
   "Der Dünndarm ist mehrere Meter lang. Seine Darmzotten nehmen die Bausteine der Nahrung ins Blut auf.")
mc("Welche Aufgabe hat die Magensäure?",
   ["Sie tötet Krankheitserreger ab und hilft bei der Eiweißverdauung.", "Sie nimmt Nährstoffe ins Blut auf.",
    "Sie entzieht der Nahrung Wasser.", "Sie zerkleinert die Nahrung mit Zähnen."], 0,
   "Die Säure macht viele Keime unschädlich und hilft zusammen mit Enzymen, Eiweiße zu zerlegen.")
tf("Im Dickdarm wird dem Nahrungsbrei vor allem Wasser entzogen.", True,
   "Richtig. Dadurch wird der Rest fester. Im Dickdarm leben außerdem viele nützliche Bakterien.")
mc("Wozu dienen die Darmzotten?", ["Sie vergrößern die Oberfläche des Dünndarms.", "Sie zerkleinern die Nahrung.",
                                    "Sie bilden Magensäure.", "Sie transportieren die Nahrung zurück in den Magen."], 0,
   "Durch die vielen Falten und Zotten hat der Dünndarm eine riesige Oberfläche. So können schnell viele Nährstoffe aufgenommen werden.")
short("Wie heißen die Stoffe, die die Nahrung in kleine Bausteine zerlegen, zum Beispiel im Speichel?",
      ["Enzyme", "Verdauungsenzyme"],
      "Enzyme spalten große Nährstoffe in kleine Bausteine, die ins Blut gelangen können.")
mc("Welches Organ bildet die Gallenflüssigkeit?", ["die Leber", "die Bauchspeicheldrüse", "der Magen", "die Niere"], 0,
   "Die Leber bildet die Galle, die Gallenblase speichert sie. Galle hilft bei der Verdauung von Fetten.")
tf("Ballaststoffe liefern dem Körper viel Energie.", False,
   "Falsch. Ballaststoffe liefern kaum Energie. Sie machen satt und halten die Verdauung in Schwung.")
mc("Wovon solltest du laut Ernährungspyramide täglich am meisten zu dir nehmen?",
   ["Wasser und ungesüßte Getränke", "Süßigkeiten", "Wurst und Fleisch", "Butter und Öl"], 0,
   "Die unterste und größte Stufe der Pyramide sind Getränke, danach folgen Gemüse und Obst sowie Getreideprodukte.")
free("Erkläre, warum ein Frühstück mit Vollkornbrot länger satt macht als Weißbrot mit Schokocreme.",
     "Vollkornbrot enthält viele Ballaststoffe und Stärke. Diese werden langsam verdaut, der Zucker gelangt nach und nach ins Blut und man bleibt länger satt. Weißbrot mit Schokocreme liefert viel Zucker, der schnell ins Blut geht. Danach bekommt man bald wieder Hunger.",
     ["Ballaststoffe oder Vollkorn genannt", "langsame Verdauung bzw. Blutzucker steigt langsamer", "Zucker wirkt nur kurz"])

# ------------------------------------------------------------------ Pubertät (sensibel)
topic("pubertaet")
mc("Was löst die körperlichen Veränderungen in der Pubertät aus?",
   ["Geschlechtshormone", "Vitamine", "Bakterien", "das Wetter"], 0,
   "Das Gehirn gibt das Startsignal. Daraufhin bilden Eierstöcke bzw. Hoden mehr Geschlechtshormone, die den Körper verändern.")
multi("Welche Veränderungen gibt es in der Pubertät bei Mädchen?",
      ["Die Brüste wachsen.", "Scham- und Achselhaare wachsen.", "Die erste Regelblutung setzt ein.", "Das Becken wird breiter.",
       "Der Stimmbruch setzt ein.", "Ein Bart wächst."], [0, 1, 2, 3],
      "Stimmbruch und Bartwuchs gehören zur Pubertät der Jungen.")
multi("Welche Veränderungen gibt es in der Pubertät bei Jungen?",
      ["Stimmbruch", "Bartwuchs", "erster Samenerguss", "breitere Schultern", "erste Regelblutung", "Eisprung"], [0, 1, 2, 3],
      "Regelblutung und Eisprung gibt es nur bei Mädchen und Frauen.")
mc("Was ist die Regelblutung (Menstruation)?",
   ["Die Gebärmutterschleimhaut wird abgestoßen, wenn keine Befruchtung stattgefunden hat.", "eine Verletzung, die behandelt werden muss",
    "der Eisprung", "eine Krankheit in der Pubertät"], 0,
   "Jeden Zyklus baut sich die Gebärmutterschleimhaut auf. Nistet sich kein befruchtetes Ei ein, wird sie mit etwas Blut ausgeschieden. Das ist ganz normal.")
mc("Wie lange dauert ein Menstruationszyklus ungefähr?",
   ["etwa 28 Tage, oft auch einige Tage kürzer oder länger", "genau 7 Tage", "etwa ein Jahr", "genau 100 Tage"], 0,
   "Im Durchschnitt etwa 28 Tage. Besonders am Anfang der Pubertät ist der Zyklus oft noch unregelmäßig.")
mc("Wo werden die Spermien gebildet?", ["in den Hoden", "in der Prostata", "in der Blase", "in den Nieren"], 0,
   "Spermien entstehen ab der Pubertät ständig in den Hoden.")
mc("Wo reifen die Eizellen heran?", ["in den Eierstöcken", "in der Gebärmutter", "im Eileiter", "in der Scheide"], 0,
   "In den Eierstöcken reift etwa einmal im Monat eine Eizelle heran. Beim Eisprung gelangt sie in den Eileiter.")
mc("Wo findet die Befruchtung meistens statt?", ["im Eileiter", "in der Gebärmutter", "im Eierstock", "in der Scheide"], 0,
   "Im Eileiter treffen Eizelle und Spermium aufeinander. Die befruchtete Eizelle wandert dann in die Gebärmutter.")
mc("Wo entwickelt sich das Kind während der Schwangerschaft?", ["in der Gebärmutter", "im Eileiter", "im Eierstock", "im Bauchnabel"], 0,
   "Die befruchtete Eizelle nistet sich in der Gebärmutterschleimhaut ein. Dort wächst das Kind etwa neun Monate heran.")
order("Bring die Schritte in die richtige Reihenfolge.",
      ["Eisprung", "Befruchtung im Eileiter", "Einnistung in der Gebärmutter", "Entwicklung des Kindes", "Geburt"],
      "Nach dem Eisprung kann die Eizelle im Eileiter befruchtet werden. Sie nistet sich in der Gebärmutter ein und entwickelt sich etwa neun Monate bis zur Geburt.")
multi("Welche davon sind Verhütungsmittel?", ["Kondom", "Antibabypille", "Spirale", "Tampon", "Binde"], [0, 1, 2],
      "Kondom, Pille und Spirale verhindern eine Schwangerschaft. Tampons und Binden fangen das Blut der Regelblutung auf.")
mc("Welches Verhütungsmittel schützt auch vor sexuell übertragbaren Infektionen wie HIV?",
   ["Kondom", "Antibabypille", "Spirale", "keines davon"], 0,
   "Nur das Kondom schützt sowohl vor einer Schwangerschaft als auch vor vielen sexuell übertragbaren Infektionen.")
tf("Jeder Mensch darf selbst bestimmen, wer ihn wie berühren darf.", True,
   "Richtig. Dein Körper gehört dir, ein Nein muss respektiert werden. Wenn dich etwas bedrückt, sprich mit einer Vertrauensperson oder ruf kostenlos die Nummer gegen Kummer an: 116 111.")
tf("In der Pubertät entwickeln sich alle Jugendlichen gleich schnell.", False,
   "Falsch. Bei manchen beginnt die Pubertät früher, bei anderen später. Das ist ganz normal.")


def more(tid):
    """Setzt ein Thema fort, die Nummern laufen weiter (alte Kennungen bleiben gleich)."""
    cur["topic"], cur["n"] = tid, sum(t["topic"] == tid for t in T)


# ================================================================== Erweiterung 0.1.9: mindestens 24 Aufgaben je Thema

# ------------------------------------------------------------------ Wirbellose (+14)
more("wirbellose")
mc("Welches dieser Tiere ist ein Wirbeltier?", ["Forelle", "Kreuzspinne", "Weinbergschnecke", "Maikäfer"], 0,
   "Die Forelle ist ein Fisch und hat eine Wirbelsäule. Spinne, Schnecke und Käfer sind Wirbellose.")
tf("Alle Wirbellosen sind kleiner als eine Maus.", False,
   "Falsch. Der Riesenkalmar, ein Tintenfisch, kann über zehn Meter lang werden. Er ist ein Wirbelloser.")
mc("Wie viele Beine hat ein Insekt, wie viele eine Spinne?", ["6 und 8", "8 und 6", "6 und 10", "4 und 8"], 0,
   "Insekten haben sechs Beine, Spinnentiere acht. Daran kannst du die beiden Gruppen gut unterscheiden.")
short("Wie heißt der Vorgang, bei dem ein Gliederfüßer sein zu klein gewordenes Außenskelett abstreift?",
      ["Häutung", "Haeutung", "häuten"],
      "Bei der Häutung wird das alte Außenskelett abgestreift. Bis das neue ausgehärtet ist, ist das Tier weich und verletzlich.")
tf("Ein Tier ohne Wirbelsäule hat überhaupt kein Skelett.", False,
   "Falsch. Viele Wirbellose haben ein Stützskelett, zum Beispiel das Außenskelett der Gliederfüßer oder die Kalkschale der Schnecken.")
multi("Welche Tiere sind Gliederfüßer?", ["Hummel", "Hummer", "Weberknecht", "Tausendfüßer", "Nacktschnecke", "Blutegel"],
      [0, 1, 2, 3],
      "Hummel (Insekt), Hummer (Krebstier), Weberknecht (Spinnentier) und Tausendfüßer haben gegliederte Beine. Nacktschnecke (Weichtier) und Blutegel (Ringelwurm) nicht.")
mc("Welche Gruppe der Wirbellosen hat die meisten Arten?", ["Insekten", "Weichtiere", "Ringelwürmer", "Krebstiere"], 0,
   "Die Insekten sind mit rund einer Million beschriebenen Arten die artenreichste Tiergruppe überhaupt.")
match("Ordne jedem Tier ein typisches Merkmal zu.",
      [["Weinbergschnecke", "Kalkgehäuse"], ["Regenwurm", "Körper aus vielen Ringen"], ["Honigbiene", "sechs Beine"],
       ["Kreuzspinne", "Spinnwarzen"]],
      "Schnecken tragen ein Kalkgehäuse, Ringelwürmer bestehen aus vielen Segmenten, Insekten haben sechs Beine, Spinnen Spinnwarzen.")
tf("Wirbellose kommen an Land, im Süßwasser und im Meer vor.", True,
   "Richtig. Wirbellose leben fast überall: Insekten an Land, Muscheln im Meer, Wasserflöhe im Teich.")
mc("Welchen Vorteil hat das Außenskelett der Gliederfüßer?", ["Es schützt den Körper und verhindert Austrocknung.",
   "Es wächst automatisch mit.", "Es macht die Tiere besonders schwer.", "Es ersetzt die Atmung."], 0,
   "Der Chitinpanzer schützt vor Verletzungen und vor dem Austrocknen. Nachteil: Er wächst nicht mit, deshalb die Häutung.")
cloze("Der Körper der Gliederfüßer ist in ___ gegliedert. Auch ihre ___ bestehen aus mehreren Gliedern.",
      [["Abschnitte", "Segmente", "Körperabschnitte"], ["Beine", "Gliedmaßen", "Gliedmassen"]],
      "Gliederfüßer haben einen gegliederten Körper (Segmente, Abschnitte) und gegliederte Beine.")
mc("Zu welcher Gruppe gehört die Assel, die oft unter Steinen lebt?", ["Krebstiere", "Insekten", "Spinnentiere", "Weichtiere"], 0,
   "Die Kellerassel ist ein Krebstier, das an Land lebt. Sie braucht trotzdem Feuchtigkeit und atmet mit kiemenähnlichen Organen.")
tf("Der Tausendfüßer hat genau tausend Beine.", False,
   "Falsch. Die meisten Tausendfüßer haben deutlich weniger Beine, oft zwischen 30 und 400. Der Name übertreibt.")
order("Ordne die Tiere nach der Anzahl ihrer Beine, von wenigen zu vielen.",
      ["Regenwurm", "Marienkäfer", "Kreuzspinne", "Flusskrebs"],
      "Der Regenwurm hat keine Beine, Insekten haben 6, Spinnentiere 8 und Zehnfußkrebse wie der Flusskrebs 10.")

# ------------------------------------------------------------------ Weichtiere (+16)
more("weichtiere")
mc("Welche Aufgabe hat das Gehäuse der Weinbergschnecke?", ["Schutz vor Feinden und Austrocknung", "Es dient zum Atmen",
   "Es speichert Wasser für die Verdauung", "Es hilft beim Schwimmen"], 0,
   "In ihr Gehäuse aus Kalk kann sich die Schnecke zurückziehen. Es schützt sie vor Feinden und vor dem Austrocknen.")
mc("Welches Körperteil bildet das Schneckengehäuse?", ["der Mantel", "der Fuß", "die Fühler", "die Raspelzunge"], 0,
   "Der Mantel scheidet Kalk ab und baut damit das Gehäuse immer weiter aus.")
mc("Wie atmet die Weinbergschnecke?", ["mit einer Lunge in der Mantelhöhle", "mit Kiemen", "nur über die Haut", "mit Tracheen"], 0,
   "Landschnecken sind Lungenschnecken. Am Atemloch gelangt Luft in die Mantelhöhle, die als Lunge dient.")
tf("Nacktschnecken haben kein äußeres Gehäuse.", True,
   "Richtig. Nacktschnecken haben kein Gehäuse oder nur einen kleinen Rest davon unter der Haut. Sie sind deshalb auf Feuchtigkeit angewiesen.")
mc("Warum sind Schnecken vor allem nachts und bei Regen unterwegs?", ["Sie würden sonst austrocknen.",
   "Sie sehen im Dunkeln besser.", "Tagsüber schlafen ihre Fühler.", "Bei Regen ist ihr Gehäuse leichter."], 0,
   "Schnecken verlieren über ihre feuchte Haut und den Schleim viel Wasser. Bei Feuchtigkeit und Kühle ist das Risiko geringer.")
mc("Wie viele Arme hat ein Krake (Oktopus)?", ["8", "6", "10", "12"], 0,
   "Der Krake hat acht Arme mit Saugnäpfen, daher der Name Oktopus (okto = acht).")
tf("Tintenfische gehören zu den Fischen.", False,
   "Falsch. Tintenfische sind Weichtiere (Kopffüßer). Sie haben keine Wirbelsäule und keine Flossen wie Fische.")
mc("Wie heißt die Gruppe der Weichtiere, zu der Kraken und Kalmare gehören?", ["Kopffüßer", "Schnecken", "Muscheln", "Ringelwürmer"], 0,
   "Kopffüßer heißen so, weil ihre Arme direkt am Kopf sitzen.")
mc("Wie atmen Muscheln?", ["mit Kiemen", "mit einer Lunge", "mit Tracheen", "über das Gehäuse"], 0,
   "Muscheln leben im Wasser und atmen mit Kiemen. Über die Kiemen filtern sie auch ihre Nahrung.")
mc("Wie viele Schalenhälften hat eine Muschel?", ["zwei", "eine", "drei", "vier"], 0,
   "Muscheln haben zwei Schalenhälften, die durch ein Schloss und ein Band zusammengehalten werden.")
short("Wie heißt das schimmernde Material, das Muscheln um einen Fremdkörper herum bilden?",
      ["Perlmutt", "Perlmutter", "Perle"],
      "Gelangt ein Fremdkörper zwischen Mantel und Schale, umhüllt ihn die Muschel mit Perlmutt. So entsteht eine Perle.")
tf("Muscheln können Gewässer sauberer machen.", True,
   "Richtig. Muscheln filtern große Mengen Wasser und holen dabei Schwebteilchen und Algen heraus.")
match("Ordne jedem Weichtier seine Gruppe zu.",
      [["Weinbergschnecke", "Schnecken"], ["Miesmuschel", "Muscheln"], ["Krake", "Kopffüßer"]],
      "Weinbergschnecke: Schnecke. Miesmuschel: Muschel. Krake: Kopffüßer.")
mc("Was machen viele Tintenfische bei Gefahr?", ["Sie stoßen eine dunkle Tintenwolke aus.", "Sie bauen ein Gehäuse.",
   "Sie graben sich in die Erde ein.", "Sie häuten sich."], 0,
   "Die Tintenwolke verwirrt den Angreifer. Der Tintenfisch schwimmt mit Rückstoß davon.")
cloze("Die Weinbergschnecke kriecht auf ihrem ___. Ihre Nahrung raspelt sie mit der ___ ab.",
      [["Fuß", "Kriechfuß", "Fuss", "Kriechfuss"], ["Raspelzunge", "Radula"]],
      "Der muskulöse Fuß dient zur Fortbewegung, die Raspelzunge mit vielen Zähnchen zum Fressen.")
tf("Schnecken legen Eier.", True,
   "Richtig. Die Weinbergschnecke legt ihre Eier in eine kleine Erdgrube. Daraus schlüpfen fertige kleine Schnecken mit dünnem Gehäuse.")

# ------------------------------------------------------------------ Ringelwürmer (+16)
more("ringelwuermer")
mc("Wozu dienen die kleinen Borsten am Körper des Regenwurms?", ["Er hält sich damit in der Erde fest.",
   "Er atmet damit.", "Er riecht damit.", "Er wehrt damit Feinde ab."], 0,
   "Mit den Borsten stemmt sich der Regenwurm gegen die Gangwände, damit er beim Kriechen nicht zurückrutscht.")
multi("Welche Muskeln braucht der Regenwurm zum Kriechen?", ["Ringmuskeln", "Längsmuskeln", "Flugmuskeln", "Kaumuskeln"], [0, 1],
      "Ziehen sich die Ringmuskeln zusammen, wird der Wurm lang und dünn. Ziehen sich die Längsmuskeln zusammen, wird er kurz und dick.")
mc("Was frisst der Regenwurm?", ["abgestorbene Pflanzenteile und Erde", "Insekten", "lebende Wurzeln", "Pilze an Bäumen"], 0,
   "Der Regenwurm zieht Laub in seine Gänge und frisst Erde mit Pflanzenresten. Seine Ausscheidungen sind wertvoller Humus.")
tf("Im Regenwurm fließt Blut in Blutgefäßen.", True,
   "Richtig. Der Regenwurm hat ein geschlossenes Blutgefäßsystem mit mehreren pumpenden Gefäßabschnitten, den Herzen.")
mc("Warum braucht der Regenwurm eine feuchte Haut?", ["Nur durch feuchte Haut gelangt Sauerstoff in den Körper.",
   "Damit er besser gleiten kann, sonst nichts.", "Damit Vögel ihn nicht sehen.", "Damit er Licht sieht."], 0,
   "Sauerstoff kann nur durch eine feuchte Haut ins Blut gelangen. Trocknet die Haut aus, erstickt der Regenwurm.")
mc("Wie nimmt der Regenwurm Licht wahr?", ["mit Lichtsinneszellen in der Haut", "mit Facettenaugen", "mit zwei Augen am Kopf", "gar nicht"], 0,
   "Der Regenwurm hat keine Augen, aber Lichtsinneszellen in der Haut. Er meidet helles Licht.")
tf("Wenn man einen Regenwurm in zwei Teile schneidet, entstehen immer zwei neue Würmer.", False,
   "Falsch. Meist überlebt höchstens das Vorderende, wenn genug Segmente erhalten sind. Zwei vollständige Würmer entstehen in der Regel nicht.")
mc("Wie heißen die Häufchen, die Regenwürmer an der Oberfläche hinterlassen?", ["Kothäufchen (Wurmlosung)", "Maulwurfshügel",
   "Ameisenhaufen", "Schleimspuren"], 0,
   "Die kleinen Erdhäufchen sind die Ausscheidungen des Regenwurms. Sie sind reich an Nährstoffen für Pflanzen.")
multi("Welche Tiere sind Fressfeinde des Regenwurms?", ["Amsel", "Maulwurf", "Igel", "Marienkäfer", "Kuh"], [0, 1, 2],
      "Amseln, Maulwürfe und Igel fressen Regenwürmer. Marienkäfer fressen Blattläuse, Kühe fressen Gras.")
mc("Welches Tier ist ebenfalls ein Ringelwurm?", ["Blutegel", "Schnecke", "Raupe", "Tausendfüßer"], 0,
   "Auch der Blutegel besteht aus vielen Ringen (Segmenten). Raupen sind Insektenlarven, Tausendfüßer Gliederfüßer.")
short("Wie heißen die vielen gleichartigen Abschnitte, aus denen der Körper des Regenwurms besteht?",
      ["Segmente", "Ringe", "Segment", "Körpersegmente"],
      "Der Regenwurm besteht aus über 100 gleichartigen Segmenten. Deshalb heißt die Gruppe Ringelwürmer.")
tf("Regenwurmgänge helfen, dass Regenwasser besser im Boden versickert.", True,
   "Richtig. Die Gänge lockern den Boden und lassen Luft und Wasser hinein. Das hilft den Pflanzenwurzeln.")
order("Bring die Kriechbewegung des Regenwurms in die richtige Reihenfolge.",
      ["Borsten hinten halten fest", "Ringmuskeln ziehen sich zusammen, der Vorderteil wird lang und schiebt sich vor",
       "Borsten vorne halten fest", "Längsmuskeln ziehen sich zusammen, der Hinterteil wird nachgezogen"],
      "Abwechselnd strecken Ringmuskeln den Körper nach vorn und Längsmuskeln ziehen das Hinterende nach. Die Borsten verhindern das Zurückrutschen.")
mc("Wie viele Regenwürmer können ungefähr unter einem Quadratmeter Wiese leben?", ["bis zu einige hundert", "höchstens zwei",
   "etwa zehn Millionen", "keiner, sie leben nur im Wald"], 0,
   "In gutem Wiesenboden leben oft 100 bis 400 Regenwürmer pro Quadratmeter.")
tf("Der Regenwurm ist ein Insekt.", False,
   "Falsch. Er hat keine Beine, keine Fühler und kein Außenskelett. Er ist ein Ringelwurm.")
cloze("Regenwürmer ziehen ___ in ihre Gänge und machen daraus fruchtbaren ___.",
      [["Laub", "Blätter", "Pflanzenreste"], ["Humus", "Boden", "Humusboden"]],
      "Aus Laub und Pflanzenresten entsteht im Darm des Regenwurms nährstoffreicher Humus.")

# ------------------------------------------------------------------ Insekten (+9)
more("insekten")
mc("Wie heißen die Atemöffnungen an der Seite des Insektenkörpers?", ["Stigmen (Atemlöcher)", "Kiemen", "Nasenlöcher", "Poren der Lunge"], 0,
   "Über die Stigmen gelangt Luft in ein verzweigtes Röhrensystem, die Tracheen. Insekten haben keine Lunge.")
match("Ordne jedem Insekt die Art seiner Entwicklung zu.",
      [["Schmetterling", "vollständige Verwandlung (mit Puppe)"], ["Heuschrecke", "unvollständige Verwandlung (ohne Puppe)"]],
      "Schmetterlinge, Käfer, Bienen und Fliegen machen eine vollständige Verwandlung mit Puppe. Heuschrecken und Libellen nicht.")
mc("Welches Insekt macht eine vollständige Verwandlung?", ["Marienkäfer", "Heuschrecke", "Libelle", "Grille"], 0,
   "Käfer entwickeln sich über Ei, Larve und Puppe zum Käfer. Heuschrecken, Libellen und Grillen haben kein Puppenstadium.")
tf("Bei der unvollständigen Verwandlung sieht die Larve dem erwachsenen Tier schon ähnlich.", True,
   "Richtig. Die Larven der Heuschrecke sehen aus wie kleine Heuschrecken ohne Flügel. Sie häuten sich mehrmals und werden größer.")
mc("Wie heißt die Larve der Stubenfliege?", ["Made", "Raupe", "Engerling", "Nymphe"], 0,
   "Fliegenlarven heißen Maden. Raupen sind Schmetterlingslarven, Engerlinge die Larven mancher Käfer wie des Maikäfers.")
multi("Was tun Honigbienen?", ["Sie sammeln Nektar und Pollen.", "Sie bestäuben Blüten.", "Sie stellen Honig und Wachs her.",
      "Sie fressen Blattläuse."], [0, 1, 2],
      "Bienen sammeln Nektar und Pollen, bestäuben dabei Blüten und stellen Honig und Wachs her. Blattläuse fressen zum Beispiel Marienkäfer.")
mc("Wie teilen Honigbienen anderen Bienen mit, wo Futter zu finden ist?", ["durch einen Tanz", "durch Summen eines Liedes",
   "durch Farbwechsel", "durch Klopfen auf Holz"], 0,
   "Mit dem Rundtanz und dem Schwänzeltanz zeigen Sammlerinnen Richtung und Entfernung der Futterquelle.")
mc("Welche Bienen gibt es in einem Bienenvolk?", ["Königin, Arbeiterinnen und Drohnen", "nur Arbeiterinnen",
   "König, Königin und Soldaten", "nur Drohnen"], 0,
   "Die Königin legt die Eier, die Arbeiterinnen erledigen fast alle Arbeiten, die Drohnen sind die männlichen Bienen.")
tf("Insekten haben ein Innenskelett aus Knochen.", False,
   "Falsch. Insekten haben ein Außenskelett aus Chitin und keine Knochen.")

# ------------------------------------------------------------------ Spinnen und Krebse (+16)
more("spinnen_krebse")
multi("Wie unterscheiden sich Spinnen von Insekten?", ["Spinnen haben acht Beine.", "Spinnen haben keine Fühler.",
      "Der Spinnenkörper hat zwei Abschnitte.", "Spinnen haben Flügel."], [0, 1, 2],
      "Spinnen haben 8 Beine, keine Fühler und nur zwei Körperabschnitte (Kopfbruststück und Hinterleib). Flügel haben sie nie.")
mc("In welche zwei Abschnitte ist der Körper einer Spinne gegliedert?", ["Kopfbruststück und Hinterleib",
   "Kopf und Brust", "Brust und Schwanz", "Kopf, Brust und Hinterleib"], 0,
   "Bei Spinnen sind Kopf und Brust zum Kopfbruststück verwachsen. Dahinter liegt der Hinterleib mit den Spinnwarzen.")
mc("Womit tötet die Kreuzspinne ihre Beute?", ["mit Giftklauen (Kieferklauen)", "mit dem Stachel am Hinterleib",
   "mit ihren Fühlern", "durch Erdrücken mit dem Netz"], 0,
   "Die Kreuzspinne beißt mit ihren Kieferklauen zu und spritzt Gift ein. Für Menschen ist das Gift harmlos.")
tf("Alle Spinnen bauen Netze.", False,
   "Falsch. Viele Spinnen jagen ohne Netz, zum Beispiel Springspinnen und Wolfsspinnen.")
mc("Wie heißt das Netz der Kreuzspinne?", ["Radnetz", "Trichternetz", "Baldachinnetz", "Fangschlauch"], 0,
   "Die Kreuzspinne baut ein Radnetz mit Speichen und einer klebrigen Fangspirale.")
mc("Welche Krankheit kann eine Zecke übertragen?", ["Borreliose", "Grippe", "Masern", "Windpocken"], 0,
   "Zecken können Borreliose (durch Bakterien) und FSME (durch Viren) übertragen. Deshalb nach dem Aufenthalt im Grünen absuchen.")
tf("Nach einem Spaziergang durch hohes Gras sollte man sich nach Zecken absuchen.", True,
   "Richtig. Je früher eine Zecke entfernt wird, desto geringer ist das Risiko einer Infektion.")
mc("Wie viele Laufbeine hat ein Flusskrebs?", ["10", "8", "6", "14"], 0,
   "Der Flusskrebs gehört zu den Zehnfußkrebsen: fünf Beinpaare, das vorderste mit großen Scheren.")
multi("Welche Tiere sind Krebstiere?", ["Garnele", "Hummer", "Wasserfloh", "Kellerassel", "Wasserläufer", "Skorpion"], [0, 1, 2, 3],
      "Garnele, Hummer, Wasserfloh und Kellerassel sind Krebstiere. Der Wasserläufer ist ein Insekt, der Skorpion ein Spinnentier.")
mc("Woran erkennt man Krebstiere gut?", ["an zwei Paar Fühlern", "an acht Beinen", "an Flügeln", "an einem Kalkgehäuse wie bei Schnecken"], 0,
   "Krebstiere haben zwei Fühlerpaare. Insekten haben eins, Spinnen gar keins.")
tf("Ein Skorpion ist ein Spinnentier.", True,
   "Richtig. Der Skorpion hat acht Laufbeine und gehört zu den Spinnentieren. Die Scheren sind umgewandelte Mundwerkzeuge.")
mc("Warum ist der Panzer eines Krebses besonders hart?", ["Im Chitin ist Kalk eingelagert.", "Er besteht aus Knochen.",
   "Er ist aus Holz.", "Er ist mit Sand gefüllt."], 0,
   "Bei Krebsen ist in das Chitin des Außenskeletts Kalk eingelagert. Das macht den Panzer hart.")
match("Ordne jedem Tier seine Gruppe zu.",
      [["Wolfsspinne", "Spinnentiere"], ["Krabbe", "Krebstiere"], ["Libelle", "Insekten"], ["Nacktschnecke", "Weichtiere"]],
      "Die Wolfsspinne ist ein Spinnentier, die Krabbe ein Krebstier, die Libelle ein Insekt und die Nacktschnecke ein Weichtier.")
short("Wie heißt das Organ am Hinterleib der Spinne, aus dem die Spinnfäden kommen?",
      ["Spinnwarzen", "Spinnwarze", "Spinndrüsen"],
      "Aus den Spinnwarzen tritt flüssige Spinnseide aus, die an der Luft zu Fäden erhärtet.")
tf("Krebstiere leben ausschließlich im Meer.", False,
   "Falsch. Es gibt Krebstiere im Süßwasser (Flusskrebs, Wasserfloh) und sogar an Land (Kellerassel).")
mc("Wie atmen Spinnen?", ["mit Fächerlungen und Tracheen", "mit Kiemen", "nur durch die Haut", "mit einer Lunge wie Menschen"], 0,
   "Spinnen haben Fächerlungen (Buchlungen) und oft zusätzlich Tracheen.")

# ------------------------------------------------------------------ Zellen (+8)
more("zellen")
mc("Welcher Zellbestandteil ist das Kraftwerk der Zelle?", ["Mitochondrium", "Vakuole", "Zellwand", "Zellkern"], 0,
   "In den Mitochondrien wird aus Nährstoffen Energie für die Zelle freigesetzt (Zellatmung).")
tf("Pflanzenzellen haben auch Mitochondrien.", True,
   "Richtig. Pflanzenzellen haben Chloroplasten für die Fotosynthese und zusätzlich Mitochondrien für die Zellatmung.")
mc("Wozu dient die große Vakuole in der Pflanzenzelle?", ["Sie speichert Zellsaft und hält die Zelle prall.",
   "Sie steuert die Zelle.", "Sie betreibt Fotosynthese.", "Sie ist die äußere Hülle."], 0,
   "Die Vakuole ist mit Zellsaft gefüllt. Sie drückt von innen gegen die Zellwand und gibt der Pflanze Festigkeit.")
mc("Welcher grüne Farbstoff steckt in den Chloroplasten?", ["Chlorophyll", "Hämoglobin", "Melanin", "Karotin"], 0,
   "Chlorophyll fängt das Sonnenlicht ein, das die Pflanze für die Fotosynthese braucht.")
tf("Die Zellmembran lässt alle Stoffe ungehindert hindurch.", False,
   "Falsch. Die Zellmembran kontrolliert, welche Stoffe in die Zelle hinein- und wieder hinausgelangen.")
match("Ordne die Beispiele richtig zu.", [["Muskelzelle", "Zelle"], ["Muskelgewebe", "Gewebe"], ["Herz", "Organ"],
      ["Blutkreislauf", "Organsystem"]],
      "Viele gleichartige Zellen bilden ein Gewebe, Gewebe bilden Organe, mehrere Organe arbeiten in einem Organsystem zusammen.")
mc("Warum fehlen Chloroplasten in den Zellen einer Zwiebel?", ["Die Zwiebel wächst unter der Erde ohne Licht.",
   "Zwiebeln sind Tiere.", "Zwiebelzellen haben keine Zellwand.", "Chloroplasten gibt es nur in Wurzeln."], 0,
   "Die Zwiebel ist ein Speicherorgan, das im Dunkeln liegt. Ohne Licht ist keine Fotosynthese möglich, Chloroplasten wären nutzlos.")
cloze("Pflanzenzellen werden von einer festen ___ umgeben. Grüne Pflanzenzellen enthalten ___.",
      [["Zellwand"], ["Chloroplasten", "Chloroplasten (Blattgrünkörner)", "Blattgrünkörner"]],
      "Zellwand und Chloroplasten (dazu die große Vakuole) unterscheiden Pflanzenzellen von Tierzellen.")

# ------------------------------------------------------------------ Mikroskop (+16)
more("mikroskop")
short("Das Okular vergrößert 10-fach, das Objektiv 10-fach. Wie groß ist die Gesamtvergrößerung? (Nur die Zahl)",
      ["100", "100-fach", "100fach"], "Gesamtvergrößerung = Okular mal Objektiv: 10 · 10 = 100.")
short("Das Okular vergrößert 15-fach, das Objektiv 40-fach. Wie groß ist die Gesamtvergrößerung? (Nur die Zahl)",
      ["600", "600-fach", "600fach"], "15 · 40 = 600. Das Präparat erscheint 600-mal größer.")
short("Die Gesamtvergrößerung beträgt 400, das Okular vergrößert 10-fach. Wie stark vergrößert das Objektiv? (Nur die Zahl)",
      ["40", "40-fach", "40fach"], "400 : 10 = 40. Das Objektiv vergrößert 40-fach.")
mc("Wozu dient der Grobtrieb?", ["zum groben Scharfstellen bei kleiner Vergrößerung", "zum Wechseln des Objektivs",
   "zum Einschalten der Lampe", "zum Festklemmen des Objektträgers"], 0,
   "Mit dem Grobtrieb stellst du bei kleiner Vergrößerung grob scharf. Mit dem Feintrieb stellst du genau scharf.")
mc("Was regelt die Blende am Mikroskop?", ["die Helligkeit und den Kontrast", "die Vergrößerung", "die Schärfe", "die Größe des Präparats"], 0,
   "Mit der Blende stellst du ein, wie viel Licht durch das Präparat fällt. Weniger Licht kann den Kontrast verbessern.")
tf("Beim Scharfstellen mit dem Grobtrieb schaut man zuerst von der Seite, damit das Objektiv das Präparat nicht berührt.", True,
   "Richtig. So verhinderst du, dass Objektiv oder Deckglas beschädigt werden.")
mc("Warum gibt man einen Tropfen Wasser auf den Objektträger?", ["Damit das Präparat nicht austrocknet und flach liegt.",
   "Damit es glänzt.", "Damit es größer wirkt.", "Damit Bakterien sterben."], 0,
   "Das Wasser verhindert das Austrocknen und sorgt dafür, dass das dünne Präparat unter dem Deckglas glatt liegt.")
mc("Wozu färbt man Präparate, zum Beispiel mit Methylenblau oder Jodlösung?", ["damit Zellbestandteile wie der Zellkern besser sichtbar werden",
   "damit die Zellen wachsen", "damit das Mikroskop heller leuchtet", "damit das Präparat länger hält"], 0,
   "Viele Zellbestandteile sind fast durchsichtig. Durch Färben treten zum Beispiel Zellkerne deutlich hervor.")
tf("Unter dem Mikroskop erscheint das Bild meist seitenverkehrt und auf dem Kopf.", True,
   "Richtig. Schiebst du den Objektträger nach links, wandert das Bild nach rechts. Das ist anfangs ungewohnt.")
mc("Was ist ein Präparat?", ["das Objekt, das unter dem Mikroskop betrachtet wird", "eine Linse im Mikroskop",
   "der Lichtschalter", "ein Teil des Stativs"], 0,
   "Ein Präparat ist das vorbereitete Untersuchungsobjekt, zum Beispiel ein Stück Zwiebelhaut auf dem Objektträger.")
mc("Welche Linse befindet sich nahe am Auge?", ["das Okular", "das Objektiv", "der Kondensor", "die Blende"], 0,
   "Das Okular ist die Linse am oberen Ende des Tubus, durch die du schaust. Das Objektiv ist nahe am Objekt.")
order("Bring die Schritte zum Herstellen eines Zwiebelhaut-Präparats in die richtige Reihenfolge.",
      ["Wassertropfen auf den Objektträger geben", "dünnes Häutchen von der Zwiebel abziehen",
       "Häutchen flach in den Tropfen legen", "Deckgläschen schräg auflegen"],
      "Erst der Wassertropfen, dann das Häutchen hinein, zum Schluss das Deckgläschen schräg auflegen, damit keine Luftblasen entstehen.")
tf("Nach dem Mikroskopieren stellt man wieder das kleinste Objektiv ein.", True,
   "Richtig. So ist das Mikroskop für den Nächsten bereit und das empfindliche große Objektiv geschützt.")
mc("Wie trägt man ein Mikroskop richtig?", ["mit einer Hand am Stativ und der anderen unter dem Fuß",
   "nur am Okular", "am Objekttisch mit einer Hand", "am Kabel"], 0,
   "Ein Mikroskop ist schwer und empfindlich. Mit einer Hand am Stativ (Arm) und einer unter dem Fuß ist es sicher.")
mc("Welches Gerät nutzt man, um Insekten oder Blüten 10- bis 40-fach räumlich zu betrachten?", ["Stereolupe (Binokular)", "Fernrohr",
   "Lichtmikroskop mit 1000-facher Vergrößerung", "Brille"], 0,
   "Die Stereolupe vergrößert schwächer, zeigt aber ein räumliches Bild. Dafür muss das Objekt nicht durchsichtig sein.")
cloze("Die Linse, durch die du hineinschaust, heißt ___. Die Linse dicht über dem Präparat heißt ___.",
      [["Okular"], ["Objektiv"]],
      "Okular = Augenlinse (oculus: Auge). Objektiv = Linse am Objekt. Gesamtvergrößerung = Okular mal Objektiv.")

# ------------------------------------------------------------------ Bakterien und Viren (+15)
more("bakterien_viren")
mc("Wie groß sind Bakterien ungefähr?", ["etwa ein bis wenige Tausendstel Millimeter", "etwa einen Millimeter",
   "etwa einen Zentimeter", "so groß wie ein Sandkorn"], 0,
   "Bakterien sind etwa 1 bis 5 Mikrometer groß. Man sieht sie nur mit dem Mikroskop.")
tf("Viren sind viel kleiner als Bakterien.", True,
   "Richtig. Viren sind meist 10- bis 100-mal kleiner als Bakterien. Man sieht sie nur mit dem Elektronenmikroskop.")
mc("Wie lange braucht ein Bakterium unter guten Bedingungen ungefähr, um sich zu teilen?", ["etwa 20 Minuten", "etwa einen Tag",
   "etwa eine Woche", "etwa ein Jahr"], 0,
   "Manche Bakterien teilen sich alle 20 Minuten. Aus einem Bakterium können so in wenigen Stunden Millionen werden.")
short("Aus einem Bakterium entstehen bei jeder Teilung zwei. Wie viele Bakterien sind es nach drei Teilungen? (Nur die Zahl)",
      ["8", "acht"], "1 → 2 → 4 → 8. Nach drei Teilungen sind es 8 Bakterien.")
multi("Welche Lebensmittel werden mit Hilfe von Bakterien hergestellt?", ["Joghurt", "Sauerkraut", "Käse", "Zucker", "Salz"], [0, 1, 2],
      "Milchsäurebakterien machen aus Milch Joghurt und Käse und aus Kohl Sauerkraut. Zucker und Salz entstehen ohne Bakterien.")
mc("Welche Krankheit wird durch Bakterien verursacht?", ["Scharlach", "Grippe", "Masern", "Windpocken"], 0,
   "Scharlach wird durch Bakterien (Streptokokken) ausgelöst und kann mit Antibiotika behandelt werden. Die anderen sind Viruskrankheiten.")
multi("Wie kannst du dich vor Ansteckung schützen?", ["Hände gründlich mit Seife waschen", "in die Armbeuge niesen",
      "Abstand zu Kranken halten", "Antibiotika vorbeugend schlucken"], [0, 1, 2],
      "Händewaschen, Niesen in die Armbeuge und Abstand helfen. Antibiotika nimmt man nur auf ärztliche Anweisung, nie vorbeugend.")
tf("Ein Antibiotikum nimmt man so lange, wie die Ärztin es sagt, auch wenn es einem schon besser geht.", True,
   "Richtig. Bricht man zu früh ab, können widerstandsfähige Bakterien überleben und sich vermehren.")
mc("Was sind Antikörper?", ["Abwehrstoffe des Körpers gegen bestimmte Erreger", "Bakterien im Darm",
   "Medikamente aus der Apotheke", "Viren, die Bakterien fressen"], 0,
   "Antikörper werden vom Immunsystem gebildet. Sie erkennen bestimmte Erreger und helfen, sie unschädlich zu machen.")
mc("Was ist der Unterschied zwischen aktiver und passiver Impfung?", ["Bei der aktiven bildet der Körper selbst Antikörper, bei der passiven bekommt er fertige.",
   "Die aktive wirkt nur im Sommer.", "Die passive Impfung bekommt man beim Sport.", "Es gibt keinen Unterschied."], 0,
   "Aktive Impfung: abgeschwächte oder tote Erreger regen den Körper an, selbst Antikörper zu bilden (lange Schutz). Passive: fertige Antikörper, schneller, aber kurzer Schutz.")
tf("Fieber kann ein Zeichen dafür sein, dass der Körper Krankheitserreger bekämpft.", True,
   "Richtig. Die höhere Körpertemperatur hilft der Abwehr und bremst viele Erreger.")
mc("Woraus besteht ein Virus im Wesentlichen?", ["aus Erbinformation in einer Eiweißhülle", "aus einer Zelle mit Zellkern",
   "aus Zellwand und Chloroplasten", "aus Mitochondrien"], 0,
   "Ein Virus ist keine Zelle. Es besteht aus Erbinformation, umhüllt von einer Eiweißhülle.")
multi("Welche Krankheiten werden durch Viren ausgelöst?", ["Grippe", "Masern", "Windpocken", "Scharlach", "Borreliose"], [0, 1, 2],
      "Grippe, Masern und Windpocken sind Viruskrankheiten. Scharlach und Borreliose werden durch Bakterien ausgelöst.")
mc("Wo leben die meisten Bakterien in deinem Körper?", ["im Darm", "im Gehirn", "in den Knochen", "im Blut"], 0,
   "Im Darm leben Billionen nützlicher Bakterien. Sie helfen bei der Verdauung und schützen vor Krankheitserregern.")
cloze("Bakterien vermehren sich durch ___. Gegen Bakterien helfen ___, gegen Viren nicht.",
      [["Teilung", "Zweiteilung", "Zellteilung"], ["Antibiotika", "Antibiotikum"]],
      "Bakterien teilen sich. Antibiotika wirken gegen Bakterien, aber nicht gegen Viren.")

# ------------------------------------------------------------------ Sinne und Nerven (+11)
more("sinne_nerven")
mc("Welche Aufgabe hat die Linse im Auge?", ["Sie bündelt das Licht, damit auf der Netzhaut ein scharfes Bild entsteht.",
   "Sie färbt das Auge.", "Sie regelt die Lichtmenge.", "Sie leitet Signale zum Gehirn."], 0,
   "Die Linse bricht das Licht so, dass auf der Netzhaut ein scharfes Bild entsteht. Die Lichtmenge regelt die Pupille.")
tf("Das Bild auf der Netzhaut steht auf dem Kopf.", True,
   "Richtig. Die Linse erzeugt ein umgekehrtes Bild. Erst das Gehirn verarbeitet es so, dass wir die Welt richtig herum sehen.")
mc("Was ist der blinde Fleck?", ["die Stelle, an der der Sehnerv das Auge verlässt", "ein Fleck auf der Linse",
   "eine Augenkrankheit", "die Mitte der Pupille"], 0,
   "Am blinden Fleck gibt es keine Lichtsinneszellen, weil dort der Sehnerv das Auge verlässt.")
mc("Welche Sinneszellen in der Netzhaut sind für das Farbensehen zuständig?", ["Zapfen", "Stäbchen", "Haarzellen", "Riechzellen"], 0,
   "Zapfen ermöglichen das Farbensehen bei Helligkeit. Stäbchen sind sehr lichtempfindlich und für das Sehen in der Dämmerung zuständig.")
mc("Wie heißt die Fähigkeit, mit der Linse nah und fern scharf zu sehen?", ["Akkommodation", "Adaptation", "Reflex", "Kontrast"], 0,
   "Bei der Akkommodation verändert die Linse ihre Wölbung. Die Anpassung an Helligkeit heißt Adaptation.")
mc("Was ist eine Kurzsichtigkeit?", ["Man sieht in der Nähe scharf, in der Ferne unscharf.", "Man sieht in der Ferne scharf, in der Nähe unscharf.",
   "Man kann keine Farben sehen.", "Man sieht nur kurze Zeit."], 0,
   "Bei Kurzsichtigkeit entsteht das Bild ferner Gegenstände vor der Netzhaut. Eine Brille mit Zerstreuungslinsen hilft.")
mc("Wo liegen die Sinneszellen für das Hören?", ["in der Schnecke im Innenohr", "im Trommelfell", "in der Ohrmuschel", "im Gehörgang"], 0,
   "In der Hörschnecke des Innenohrs wandeln Haarsinneszellen die Schwingungen in elektrische Signale um.")
match("Ordne jedem Teil des Nervensystems seine Aufgabe zu.",
      [["Sinnesnerv", "leitet Signale von den Sinneszellen zum Gehirn"], ["Gehirn", "verarbeitet Signale und entscheidet"],
       ["Bewegungsnerv", "leitet Befehle zu den Muskeln"]],
      "Sinnesnerven melden dem Zentralnervensystem, was passiert. Das Gehirn verarbeitet es. Bewegungsnerven geben Befehle an die Muskeln.")
tf("Beim Lidschlussreflex denkt man erst nach, bevor man das Auge schließt.", False,
   "Falsch. Ein Reflex läuft blitzschnell und ohne Nachdenken ab. Er schützt den Körper.")
mc("Welche Grundgeschmacksrichtung gehört NICHT zu den Geschmäckern der Zunge?", ["scharf", "süß", "sauer", "bitter"], 0,
   "Die Grundgeschmäcker sind süß, sauer, salzig, bitter und umami. Scharf ist ein Schmerzreiz, kein Geschmack.")
multi("Wie schützt du deine Augen und Ohren?", ["Sonnenbrille bei starker Sonne", "Gehörschutz bei sehr lautem Lärm",
      "Musik über Kopfhörer nicht zu laut", "Lange in die Sonne schauen, um die Augen zu trainieren"], [0, 1, 2],
      "Starkes Licht und Lärm schaden. Niemals direkt in die Sonne schauen.")

# ------------------------------------------------------------------ Ernährung (+11)
more("ernaehrung")
mc("Welcher Nährstoff ist vor allem ein Baustoff für Muskeln?", ["Eiweiß", "Kohlenhydrate", "Ballaststoffe", "Wasser"], 0,
   "Eiweiße (Proteine) braucht der Körper für den Aufbau von Muskeln, Haut und vielen anderen Geweben.")
mc("Welches Lebensmittel enthält besonders viele Kohlenhydrate?", ["Nudeln", "Butter", "Quark", "Gurke"], 0,
   "Nudeln enthalten viel Stärke, ein Kohlenhydrat. Butter ist vor allem Fett, Quark enthält viel Eiweiß.")
mc("Welches Lebensmittel enthält viel Eiweiß?", ["Linsen", "Apfelsaft", "Zucker", "Salatgurke"], 0,
   "Hülsenfrüchte wie Linsen, aber auch Fleisch, Fisch, Eier und Milchprodukte liefern viel Eiweiß.")
tf("Fett ist der Nährstoff mit dem höchsten Energiegehalt pro Gramm.", True,
   "Richtig. Ein Gramm Fett liefert etwa doppelt so viel Energie wie ein Gramm Kohlenhydrate oder Eiweiß.")
mc("Wie viel sollte ein Jugendlicher ungefähr am Tag trinken?", ["etwa 1,5 Liter", "etwa 0,2 Liter", "etwa 5 Liter", "nur bei Durst einen Schluck"], 0,
   "Empfohlen sind etwa 1,5 Liter am Tag, am besten Wasser oder ungesüßter Tee. Bei Sport und Hitze mehr.")
mc("Welche Aufgabe hat die Speiseröhre?", ["Sie transportiert den Nahrungsbrei in den Magen.", "Sie verdaut Eiweiß.",
   "Sie nimmt Nährstoffe ins Blut auf.", "Sie bildet Galle."], 0,
   "Durch wellenförmige Muskelbewegungen wird der Bissen von der Speiseröhre in den Magen geschoben, sogar im Handstand.")
tf("Im Mund beginnt die Verdauung schon durch Kauen und Speichel.", True,
   "Richtig. Die Zähne zerkleinern die Nahrung, der Speichel macht sie gleitfähig und beginnt die Stärke zu zerlegen.")
mc("Wozu braucht der Körper Ballaststoffe?", ["für eine gute Verdauung und lange Sättigung", "als wichtigste Energiequelle",
   "zum Aufbau von Muskeln", "für starke Knochen"], 0,
   "Ballaststoffe werden kaum verdaut. Sie regen die Darmtätigkeit an und machen lange satt.")
match("Ordne jedem Abschnitt des Verdauungssystems eine Aufgabe zu.",
      [["Mund", "Zerkleinern und Einspeicheln"], ["Magen", "Eiweißverdauung mit Magensaft"],
       ["Dünndarm", "Aufnahme der Nährstoffe ins Blut"], ["Dickdarm", "Entzug von Wasser"]],
      "Jeder Abschnitt hat seine Aufgabe: zerkleinern, verdauen, aufnehmen, Wasser entziehen.")
mc("Welcher Vitaminmangel führte früher bei Seefahrern zur Krankheit Skorbut?", ["Vitamin C", "Vitamin D", "Vitamin A", "Vitamin K"], 0,
   "Ohne frisches Obst und Gemüse fehlte Vitamin C. Zahnfleischbluten und Schwäche waren die Folge.")
tf("Ein Glas Cola (250 ml) enthält ungefähr so viel Zucker wie acht Stück Würfelzucker.", True,
   "Richtig. 250 ml Cola enthalten etwa 26 g Zucker. Ein Stück Würfelzucker wiegt rund 3 g, das sind etwa acht bis neun Stück.")

# ------------------------------------------------------------------ Pubertät (+10)
more("pubertaet")
mc("Ungefähr in welchem Alter beginnt die Pubertät meistens?", ["zwischen 8 und 14 Jahren", "mit 3 Jahren", "mit 20 Jahren", "mit 30 Jahren"], 0,
   "Bei Mädchen beginnt die Pubertät oft etwas früher als bei Jungen. Ein Beginn zwischen 8 und 14 Jahren ist normal.")
mc("Wie heißen die Botenstoffe, die die Pubertät steuern?", ["Hormone", "Vitamine", "Enzyme", "Antikörper"], 0,
   "Geschlechtshormone wie Östrogen und Testosteron lösen die körperlichen Veränderungen aus.")
tf("Stimmungsschwankungen in der Pubertät sind ganz normal.", True,
   "Richtig. Die Hormone verändern auch Gefühle. Darüber zu reden hilft oft.")
multi("Welche Veränderungen gibt es bei Mädchen UND Jungen in der Pubertät?", ["Wachstumsschub", "Achsel- und Schambehaarung",
      "stärkere Schweißbildung", "Bartwuchs bei allen"], [0, 1, 2],
      "Wachstumsschub, Körperbehaarung und mehr Schweiß betreffen alle. Bartwuchs betrifft vor allem Jungen.")
mc("Warum ist Körperpflege in der Pubertät besonders wichtig?", ["Die Schweiß- und Talgdrüsen arbeiten stärker.",
   "Die Haut wird dünner.", "Man wächst nicht mehr.", "Die Haare fallen aus."], 0,
   "Mehr Schweiß und Talg können zu Körpergeruch und Pickeln führen. Regelmäßiges Waschen hilft.")
mc("Was ist der Stimmbruch?", ["Die Stimme wird tiefer, weil der Kehlkopf wächst.", "Man verliert die Stimme für immer.",
   "Die Stimme wird höher.", "Eine Erkältung."], 0,
   "Bei Jungen wächst der Kehlkopf stark, die Stimmbänder werden länger. Die Stimme wird tiefer und kann eine Zeit lang kippen.")
tf("Die erste Regelblutung kann bei Mädchen schon mit 10 oder erst mit 15 Jahren kommen. Beides ist normal.", True,
   "Richtig. Der Zeitpunkt ist bei jedem Mädchen verschieden.")
mc("Wie lange dauert eine Schwangerschaft ungefähr?", ["etwa 9 Monate", "etwa 3 Monate", "etwa 1 Jahr", "etwa 6 Wochen"], 0,
   "Eine Schwangerschaft dauert etwa 40 Wochen, also ungefähr neun Monate.")
mc("Was ist die Nabelschnur?", ["die Verbindung zwischen Kind und Mutterkuchen, über die das Kind versorgt wird",
   "ein Band im Knie", "ein Teil der Gebärmutter", "ein Verhütungsmittel"], 0,
   "Über die Nabelschnur bekommt das ungeborene Kind Sauerstoff und Nährstoffe aus dem Blut der Mutter.")
tf("Wenn dich jemand gegen deinen Willen anfasst, darfst du laut Nein sagen und dir Hilfe holen.", True,
   "Richtig. Du darfst dich immer wehren und Hilfe holen, zum Beispiel bei Eltern, Lehrkräften oder der Nummer gegen Kummer (116 111).")


# ================================================================== Lernorbit 0.1.13: Kennzeichen des Lebens
topic("kennzeichen")
multi("Welche Merkmale haben alle Lebewesen?", ["Stoffwechsel", "Wachstum", "Fortpflanzung", "Fell"], [0, 1, 2],
      "Fell haben nur manche Säugetiere. Stoffwechsel, Wachstum und Fortpflanzung gehören zu allen Lebewesen.")
mc("Was versteht man unter Stoffwechsel?", ["Ein Lebewesen nimmt Stoffe auf, verwandelt sie und gibt andere Stoffe ab.",
   "Ein Lebewesen wechselt seine Kleidung.", "Ein Tier wechselt seinen Wohnort.", "Ein Stein verwittert."], 0,
   "Zum Stoffwechsel gehören Nahrung aufnehmen, verdauen, atmen und Abfallstoffe ausscheiden.")
mc("Was bedeutet Reizbarkeit?", ["Ein Lebewesen nimmt Reize aus der Umwelt wahr und reagiert darauf.", "Ein Lebewesen ist oft schlecht gelaunt.",
   "Ein Lebewesen kann nicht schlafen.", "Ein Lebewesen juckt es."], 0,
   "Beispiel: Die Pupille wird bei hellem Licht kleiner, eine Pflanze wächst zum Licht hin.")
tf("Auch Pflanzen bewegen sich, wenn auch meist langsam.", True,
   "Richtig. Sonnenblumen drehen ihre Blüten zur Sonne, Mimosen klappen bei Berührung die Blätter zusammen.")
tf("Ein Auto ist ein Lebewesen, weil es sich bewegt, Benzin verbraucht und Abgase ausstößt.", False,
   "Falsch. Ein Auto wächst nicht, pflanzt sich nicht fort, besteht nicht aus Zellen und reagiert nicht selbst auf Reize.")
mc("Woraus bestehen alle Lebewesen?", ["aus Zellen", "aus Kristallen", "aus Metall", "nur aus Wasser"], 0,
   "Die Zelle ist die kleinste Einheit des Lebens. Manche Lebewesen bestehen aus nur einer Zelle.")
match("Ordne jedem Kennzeichen ein Beispiel zu.",
      [["Wachstum", "Aus einem Samen wird ein Baum."], ["Fortpflanzung", "Eine Katze bekommt Junge."],
       ["Reizbarkeit", "Die Hand zuckt von der heißen Herdplatte zurück."], ["Stoffwechsel", "Ein Hase frisst Gras und scheidet Kot aus."]],
      "Erst wenn alle Kennzeichen zutreffen, spricht man von einem Lebewesen.")
mc("Warum ist eine Kerzenflamme kein Lebewesen, obwohl sie „wächst“ und sich bewegt?",
   ["Sie besteht nicht aus Zellen und pflanzt sich nicht selbst fort.", "Weil sie heiß ist.", "Weil sie gelb ist.",
    "Doch, eine Flamme ist ein Lebewesen."], 0,
   "Einzelne Merkmale reichen nicht. Ein Lebewesen muss alle Kennzeichen des Lebens zeigen.")
mc("Was gehört zur Entwicklung eines Lebewesens?", ["Es verändert sich im Laufe seines Lebens, z. B. Raupe, Puppe, Schmetterling.",
   "Es bleibt immer genau gleich.", "Es wird von Menschen gebaut.", "Es zerfällt sofort."], 0,
   "Entwicklung heißt: Ein Lebewesen durchläuft verschiedene Lebensabschnitte.")
short("Wie heißt die kleinste lebende Einheit, aus der alle Lebewesen aufgebaut sind?", ["Zelle", "die Zelle"],
      "Robert Hooke sah 1665 als Erster Zellen im Mikroskop, in Kork.")
mc("Was ist die Biologie?", ["die Lehre vom Leben und von den Lebewesen", "die Lehre von den Gesteinen", "die Lehre von den Sternen",
   "die Lehre von den Zahlen"], 0, "„Bios“ heißt Leben, „logos“ heißt Lehre.")
multi("Welche dieser Dinge sind Lebewesen?", ["Pilz", "Bakterium", "Moos", "Kristall"], [0, 1, 2],
      "Pilze, Bakterien und Moose zeigen alle Kennzeichen des Lebens. Ein Kristall wächst zwar, lebt aber nicht.")
tf("Ein Kristall, der in einer Salzlösung größer wird, ist ein Lebewesen.", False,
   "Falsch. Er lagert nur außen Salz an. Er hat keinen Stoffwechsel, keine Zellen und pflanzt sich nicht fort.")
mc("Welches Kennzeichen des Lebens zeigt sich, wenn wir beim Laufen schneller atmen?", ["Stoffwechsel", "Fortpflanzung",
   "Wachstum", "Entwicklung"], 0, "Die Muskeln brauchen mehr Sauerstoff und Energie. Atmung gehört zum Stoffwechsel.")
mc("Eine Pflanze am Fenster wächst schief zum Licht. Welches Kennzeichen zeigt das?", ["Reizbarkeit und Bewegung",
   "Fortpflanzung", "Ausscheidung", "Gar keines"], 0, "Die Pflanze reagiert auf den Reiz Licht, indem sie in seine Richtung wächst.")
cloze("Alle Lebewesen bestehen aus ___. Sie nehmen Stoffe auf und geben andere ab, das nennt man ___.",
      [["Zellen"], ["Stoffwechsel"]], "Zellen und Stoffwechsel sind zwei der wichtigsten Kennzeichen des Lebens.")
mc("Was ist bei der Fortpflanzung wichtig?", ["Lebewesen bringen Nachkommen hervor, die ihnen ähnlich sind.",
   "Lebewesen ziehen an einen anderen Ort.", "Lebewesen werden größer.", "Lebewesen fressen mehr."], 0,
   "Ohne Fortpflanzung würde eine Art aussterben.")
tf("Ein Same, der jahrelang trocken in der Tüte liegt, ist tot.", False,
   "Falsch. Er lebt in einer Ruhephase mit ganz wenig Stoffwechsel. Mit Wasser und Wärme keimt er.")
match("Ordne die Begriffe zu.", [["belebt", "Regenwurm"], ["unbelebt", "Stein"], ["abgestorben, einst belebt", "trockenes Herbstlaub"]],
      "Laub stammt von einem Lebewesen, lebt aber selbst nicht mehr.")
mc("Woran erkennt man im Biologieunterricht, dass ein Gegenstand einmal gelebt hat?",
   ["Man findet unter dem Mikroskop Zellen.", "Er ist grün.", "Er ist schwer.", "Er riecht."], 0,
   "Holz, Kork oder Laub zeigen unter dem Mikroskop noch Zellwände.")
order("Ordne die Entwicklung eines Frosches.", ["Laich (Ei)", "Kaulquappe", "Kaulquappe mit Beinen", "junger Frosch"],
      "Auch Entwicklung ist ein Kennzeichen des Lebens.")
mc("Was gehört NICHT zum Stoffwechsel?", ["sich fortpflanzen", "atmen", "Nahrung verdauen", "Abfallstoffe ausscheiden"], 0,
   "Fortpflanzung ist ein eigenes Kennzeichen des Lebens.")
mc("Wie viele Zellen hat ein Bakterium?", ["eine", "zwei", "tausende", "keine"], 0,
   "Bakterien sind Einzeller. Diese eine Zelle erledigt alle Lebensvorgänge.")
free("Begründe, ob ein Smartphone ein Lebewesen ist. Prüfe dazu mindestens drei Kennzeichen des Lebens.",
     "Ein Smartphone ist kein Lebewesen. Es besteht nicht aus Zellen, es wächst nicht und es kann sich nicht fortpflanzen. "
     "Es reagiert zwar auf Berührung, aber nur weil Menschen es so gebaut haben.",
     ["mindestens drei Kennzeichen geprüft", "richtige Schlussfolgerung: kein Lebewesen"])


# ---- 0.1.13: je Thema 48 Aufgaben (Fabi)
more("kennzeichen")
mc("Wie viele Kennzeichen des Lebens unterscheidet man meist im Biologieunterricht?", ["etwa sieben", "zwei", "zwanzig", "nur eines"], 0,
   "Meist zählt man auf: Zellen, Stoffwechsel, Wachstum, Entwicklung, Fortpflanzung, Reizbarkeit und Bewegung.")
mc("Ein Hund zieht bei Gewitter den Schwanz ein und verkriecht sich. Welches Kennzeichen zeigt das?",
   ["Reizbarkeit", "Wachstum", "Fortpflanzung", "Zellaufbau"], 0, "Er nimmt den Reiz Donner wahr und reagiert darauf.")
mc("Ein Kind ist mit 12 Jahren größer als mit 6 Jahren. Welches Kennzeichen zeigt das?", ["Wachstum", "Reizbarkeit", "Fortpflanzung",
   "Ausscheidung"], 0, "Beim Wachstum vermehren und vergrößern sich die Zellen.")
mc("Eine Erdbeerpflanze bildet Ausläufer, an denen neue Pflänzchen wachsen. Welches Kennzeichen zeigt das?",
   ["Fortpflanzung", "Reizbarkeit", "Stoffwechsel", "Bewegung"], 0,
   "Das ist ungeschlechtliche Fortpflanzung: Aus der Mutterpflanze entstehen neue Pflanzen.")
tf("Ein Lebewesen muss alle Kennzeichen des Lebens zeigen, nicht nur eines.", True,
   "Richtig. Auch Feuer, Kristalle oder Roboter zeigen einzelne Merkmale, sind aber keine Lebewesen.")
tf("Wolken sind Lebewesen, weil sie wachsen und sich bewegen.", False,
   "Falsch. Wolken bestehen aus Wassertröpfchen, nicht aus Zellen. Sie haben keinen Stoffwechsel und pflanzen sich nicht fort.")
tf("Auch ein Baum hat einen Stoffwechsel.", True,
   "Richtig. Er nimmt Wasser, Mineralstoffe und Kohlenstoffdioxid auf und gibt Sauerstoff ab.")
multi("Welche Vorgänge gehören zum Stoffwechsel?", ["Atmung", "Verdauung", "Ausscheidung", "Haare schneiden"], [0, 1, 2],
      "Beim Stoffwechsel werden Stoffe aufgenommen, umgewandelt und abgegeben. Haare schneiden ist kein Lebensvorgang.")
multi("Welche Beispiele zeigen Bewegung bei Lebewesen?", ["Ein Vogel fliegt.", "Eine Tulpe schließt abends ihre Blüte.",
      "Ein Regenwurm kriecht.", "Ein Stein rollt den Berg hinunter."], [0, 1, 2],
      "Der Stein bewegt sich nicht aus eigener Kraft, er wird von der Schwerkraft gezogen.")
match("Ordne das Beispiel dem Kennzeichen zu.", [["Ein Huhn legt ein Ei.", "Fortpflanzung"],
      ["Eine Kaulquappe wird zum Frosch.", "Entwicklung"], ["Eine Katze spitzt bei einem Geräusch die Ohren.", "Reizbarkeit"],
      ["Ein Pferd atmet ein und aus.", "Stoffwechsel"]], "Jedes Beispiel zeigt ein anderes Kennzeichen des Lebens.")
match("Ordne zu: Was ist es?", [["Sonnenblume", "Pflanze, belebt"], ["Wasser", "Flüssigkeit, unbelebt"],
      ["Schimmelpilz", "Pilz, belebt"], ["Sand", "Gestein, unbelebt"]],
      "Pflanzen und Pilze sind Lebewesen. Wasser und Sand gehören zur unbelebten Natur.")
order("Ordne die Entwicklung eines Schmetterlings.", ["Ei", "Raupe", "Puppe", "Schmetterling"],
      "Schmetterlinge machen eine vollständige Verwandlung durch.")
order("Ordne die Entwicklung einer Bohnenpflanze.", ["trockener Same", "Same quillt im Wasser", "Keimwurzel wächst",
      "Keimblätter erscheinen", "Pflanze blüht"], "Auch Pflanzen durchlaufen eine Entwicklung.")
cloze("Wenn ein Lebewesen auf einen Reiz reagiert, nennt man das ___. Wenn es Nachkommen bekommt, nennt man das ___.",
      [["Reizbarkeit"], ["Fortpflanzung"]], "Reizbarkeit und Fortpflanzung sind zwei der Kennzeichen des Lebens.")
cloze("Bakterien bestehen nur aus einer ___. Man nennt sie deshalb ___.", [["Zelle"], ["Einzeller"]],
      "Einzeller erledigen alle Lebensvorgänge in einer einzigen Zelle.")
short("Wie nennt man Lebewesen, die nur aus einer einzigen Zelle bestehen?", ["Einzeller", "die Einzeller"],
      "Beispiele sind Bakterien, das Pantoffeltierchen oder die Amöbe.")
short("Welches Gerät braucht man, um Zellen zu sehen?", ["Mikroskop", "ein Mikroskop", "das Mikroskop"],
      "Die meisten Zellen sind so klein, dass man sie nur unter dem Mikroskop sieht.")
mc("Ein Mensch scheidet Schweiß und Urin aus. Wozu gehört das?", ["zum Stoffwechsel", "zur Fortpflanzung", "zum Wachstum",
   "zur Entwicklung"], 0, "Ausscheidung ist der letzte Schritt im Stoffwechsel: Abfallstoffe verlassen den Körper.")
mc("Warum ist ein Roboter kein Lebewesen, obwohl er auf Geräusche reagiert?", ["Er besteht nicht aus Zellen, wächst nicht und pflanzt sich nicht fort.",
   "Weil er aus Plastik ist.", "Weil er Strom braucht.", "Doch, ein Roboter ist ein Lebewesen."], 0,
   "Er zeigt nur ein Merkmal, und das auch nur, weil Menschen ihn so programmiert haben.")
mc("Eine Venusfliegenfalle klappt zu, wenn eine Fliege die Fühlhaare berührt. Welche Kennzeichen zeigt das?",
   ["Reizbarkeit und Bewegung", "Fortpflanzung und Wachstum", "nur Wachstum", "gar keines"], 0,
   "Die Pflanze nimmt die Berührung als Reiz wahr und bewegt ihre Blätter.")
mc("Was brauchen alle Lebewesen für ihren Stoffwechsel?", ["Energie aus Nahrung oder Sonnenlicht", "Strom aus der Steckdose",
   "Benzin", "gar nichts"], 0, "Tiere bekommen Energie aus der Nahrung, Pflanzen nutzen das Sonnenlicht.")
tf("Ein Virus zeigt nicht alle Kennzeichen des Lebens, weil es keinen eigenen Stoffwechsel hat.", True,
   "Richtig. Viren können sich nur in fremden Zellen vermehren. Deshalb zählen viele Fachleute sie nicht zu den Lebewesen.")
multi("Welche dieser Dinge waren einmal Teil eines Lebewesens?", ["Holz", "Wolle", "Kork", "Glas"], [0, 1, 2],
      "Holz und Kork stammen von Bäumen, Wolle vom Schaf. Glas wird aus Sand hergestellt.")
free("Erkläre am Beispiel einer Katze drei Kennzeichen des Lebens.",
     "Die Katze hat einen Stoffwechsel: Sie frisst, atmet und scheidet aus. Sie ist reizbar: Wenn es raschelt, spitzt sie die Ohren. "
     "Sie pflanzt sich fort: Sie bekommt Junge. Außerdem wächst sie und besteht aus Zellen.",
     ["drei Kennzeichen genannt", "zu jedem ein passendes Beispiel an der Katze"])


# ================================================================== Klassenstufe 9 und 10 (Lehrplan 2026)
def hints(tid, d):
    """Ergänzt Tipps für Aufgaben eines Themas (Schlüssel: laufende Nummer)."""
    for t in T:
        if t["topic"] == tid and int(t["id"].rsplit("-", 1)[1]) in d:
            t["hint"] = d[int(t["id"].rsplit("-", 1)[1])]


TOPICS.append({"id": "pflanze_transport", "name": "Sprosspflanze: Bau und Stofftransport", "grade": "9"})

# ------------------------------------------------------------------ Kl. 9: Sprosspflanze und Stofftransport
topic("pflanze_transport")
match("Ordne jedem Organ der Sprosspflanze seine Hauptaufgabe zu.",
      [["Wurzel", "Verankerung im Boden, Aufnahme von Wasser und Mineralsalzen"],
       ["Sprossachse", "Stütze und Transport von Stoffen zwischen Wurzel und Blättern"],
       ["Laubblatt", "Fotosynthese und Gasaustausch"],
       ["Blüte", "geschlechtliche Fortpflanzung"]],
      "Wurzel, Sprossachse und Laubblatt sind die Grundorgane der Sprosspflanze. Die Blüte ist ein umgewandelter Spross für die Fortpflanzung.")
mc("Welche drei Grundorgane hat jede Sprosspflanze?", ["Wurzel, Sprossachse und Laubblatt", "Wurzel, Blüte und Frucht",
   "Stängel, Samen und Frucht", "Blatt, Blüte und Knospe"], 0,
   "Wurzel, Sprossachse und Laubblatt bilden den Grundbauplan. Blüten, Früchte und Samen kommen bei Samenpflanzen hinzu.")
mc("Wo nimmt eine Sprosspflanze den größten Teil ihres Wassers auf?", ["über die Wurzelhaare", "über die Spaltöffnungen der Blätter",
   "über die Blüten", "über die Rinde des Stammes"], 0,
   "Die feinen Wurzelhaare vergrößern die Oberfläche der Wurzel enorm. Über sie gelangen Wasser und Mineralsalz-Ionen in die Pflanze.",
   "Denk an die feinsten Teile der Wurzel.")
tf("Wurzelhaare vergrößern die Oberfläche der Wurzel und damit die Aufnahmefläche für Wasser.", True,
   "Richtig. Eine einzige Roggenpflanze kann Milliarden Wurzelhaare bilden. Große Oberfläche heißt: viel Wasser kann aufgenommen werden.")
mc("Was versteht man unter Diffusion?", ["die selbstständige Verteilung von Teilchen bis zum Konzentrationsausgleich",
   "den Transport von Wasser nur durch Pumpen", "das Verdunsten von Wasser an den Blättern", "das Aufsteigen von Wasser in einem Haarröhrchen"], 0,
   "Teilchen bewegen sich ständig ungeordnet. Dadurch wandern sie insgesamt vom Ort hoher zum Ort niedriger Konzentration, bis sie gleichmäßig verteilt sind.",
   "Denk an einen Tropfen Tinte in einem Glas Wasser.")
mc("Was ist Osmose?", ["die Diffusion von Wasser durch eine selektiv permeable (halbdurchlässige) Membran",
   "die Aufnahme fester Nahrung durch die Zelle", "das Verdunsten von Wasser aus den Spaltöffnungen", "der Transport von Zucker im Phloem"], 0,
   "Bei der Osmose wandert Wasser durch eine Membran, die für Wasser durchlässig ist, für gelöste Stoffe aber kaum. Es strömt zur Seite mit der höheren Konzentration gelöster Teilchen.")
mc("Eine Pflanzenzelle liegt in reinem Wasser. Was passiert?", ["Wasser strömt in die Zelle, die Vakuole wird prall.",
   "Wasser strömt aus der Zelle, die Zelle schrumpft.", "Nichts, Wasser kann die Zellmembran nicht passieren.", "Die Zellwand löst sich auf."], 0,
   "Im Zellsaft sind viele Stoffe gelöst. Deshalb strömt Wasser durch Osmose hinein. Die feste Zellwand verhindert, dass die Zelle platzt.",
   "Wo ist die Konzentration gelöster Teilchen höher?")
mc("Rotkohlzellen werden in eine konzentrierte Salzlösung gelegt. Was beobachtet man unter dem Mikroskop?",
   ["Der Zellinhalt schrumpft und löst sich von der Zellwand ab.", "Die Zellen platzen.", "Die Zellen werden grün.",
    "Die Zellwände lösen sich auf."], 0,
   "Wasser strömt durch Osmose aus der Vakuole in die Salzlösung. Der Protoplast schrumpft und löst sich von der Zellwand. Das nennt man Plasmolyse.")
short("Wie nennt man das Ablösen des Zellinhalts von der Zellwand, wenn eine Pflanzenzelle in einer konzentrierten Lösung Wasser verliert?",
      ["Plasmolyse"],
      "Bei der Plasmolyse gibt die Vakuole Wasser ab und der Protoplast zieht sich von der Zellwand zurück. In reinem Wasser kehrt sich der Vorgang um (Deplasmolyse).")
tf("Salzt man Gurkenscheiben, werden sie nach einiger Zeit schlaff und es sammelt sich Wasser auf dem Teller.", True,
   "Richtig. Das Salz außen erzeugt eine hohe Konzentration. Durch Osmose strömt Wasser aus den Gurkenzellen heraus.")
tf("Die Zellwand verhindert, dass eine Pflanzenzelle in reinem Wasser platzt.", True,
   "Richtig. Die feste Zellwand hält dem Innendruck (Turgor) stand. Tierzellen ohne Zellwand, zum Beispiel rote Blutzellen, können in reinem Wasser platzen.")
short("Wie nennt man den Innendruck, den die mit Wasser gefüllte Vakuole gegen die Zellwand ausübt?", ["Turgor", "Turgordruck"],
      "Der Turgor macht krautige Pflanzen fest. Fehlt Wasser, sinkt der Turgor und die Pflanze welkt.")
mc("Warum welkt eine Topfpflanze, wenn man sie lange nicht gießt?", ["Die Zellen verlieren Wasser, der Turgor sinkt.",
   "Die Zellwände werden dicker.", "Die Chloroplasten wandern in die Wurzel.", "Die Pflanze bildet zu viel Zucker."], 0,
   "Ohne Wasser erschlaffen die Vakuolen. Der Druck auf die Zellwände nimmt ab und Blätter und Stängel hängen herunter.")
mc("Was beschreibt die Kapillarität?", ["das Aufsteigen von Wasser in sehr engen Röhren", "das Verdunsten von Wasser an der Blattoberfläche",
   "die Diffusion von Gasen", "das Absinken von Zucker in die Wurzel"], 0,
   "In sehr dünnen Röhren steigt Wasser von selbst ein Stück nach oben, weil es an den Wänden haftet. Das hilft beim Wassertransport in den Gefäßen.",
   "Denk an ein Stück Würfelzucker, das man in Kaffee tunkt.")
mc("Welcher Vorgang ist die wichtigste Antriebskraft dafür, dass Wasser in einem hohen Baum bis in die Krone steigt?",
   ["der Transpirationssog", "die Schwerkraft", "die Fotosynthese in den Wurzeln", "die Kapillarität allein"], 0,
   "Verdunstet an den Blättern Wasser, wird Wasser aus den Leitungsbahnen nachgezogen. Weil die Wassermoleküle zusammenhalten, entsteht eine durchgehende Wassersäule, die von oben gezogen wird.")
short("Wie heißt die Abgabe von Wasserdampf über die Spaltöffnungen der Blätter?", ["Transpiration"],
      "Bei der Transpiration verdunstet Wasser aus dem Blatt. Sie erzeugt den Sog, der Wasser von der Wurzel nach oben zieht, und kühlt das Blatt.")
order("Bring den Weg des Wassers durch die Pflanze in die richtige Reihenfolge.",
      ["Wurzelhaare nehmen Wasser aus dem Boden auf", "Wasser gelangt durch die Wurzelrinde in die Leitungsbahnen",
       "Wasser steigt in den Gefäßen der Sprossachse nach oben", "Wasser erreicht die Zellen des Blattes",
       "Wasser verdunstet über die Spaltöffnungen"],
      "Boden, Wurzelhaar, Wurzelrinde, Leitungsbahnen in Wurzel und Spross, Blatt und schließlich Abgabe als Wasserdampf.")
match("Ordne die Transportvorgänge ihrer Beschreibung zu.",
      [["Diffusion", "Teilchen verteilen sich selbstständig gleichmäßig"],
       ["Osmose", "Wasser wandert durch eine halbdurchlässige Membran"],
       ["Kapillarität", "Wasser steigt in engen Röhren auf"],
       ["Transpirationssog", "Verdunstung an den Blättern zieht Wasser nach"]],
      "Diese vier Vorgänge wirken beim Wassertransport in der Pflanze zusammen.")
mc("In welchen Leitungsbahnen wird vor allem Wasser mit Mineralsalzen von der Wurzel nach oben transportiert?",
   ["im Xylem (Gefäße, Holzteil)", "im Phloem (Siebröhren, Bastteil)", "in den Spaltöffnungen", "in der Epidermis"], 0,
   "Das Xylem leitet Wasser und Mineralsalze nach oben. Im Phloem werden in den Siebröhren gelöste Zucker in alle Richtungen transportiert.")
mc("Wo werden die bei der Fotosynthese gebildeten Zucker in der Pflanze transportiert?", ["im Phloem (Siebröhren)", "im Xylem (Gefäße)",
   "in den Wurzelhaaren", "in den Interzellularen"], 0,
   "Zucker wandert gelöst in den Siebröhren des Phloems vom Blatt zu Wurzeln, Früchten und Speicherorganen.")
cloze("Wasser und Mineralsalze steigen im ___ nach oben, gelöste Zucker werden im ___ transportiert.",
      [["Xylem", "Holzteil", "Gefäßteil"], ["Phloem", "Bastteil", "Siebteil", "Siebröhren"]],
      "Xylem und Phloem liegen gemeinsam in den Leitbündeln. Xylem: Wasser nach oben. Phloem: Zucker zu den Orten des Verbrauchs.")
tf("Pflanzen nehmen Mineralsalze vor allem in Form gelöster Ionen mit dem Wasser auf.", True,
   "Richtig. Mineralsalze wie Nitrat, Phosphat oder Kalium liegen im Bodenwasser gelöst als Ionen vor und werden über die Wurzel aufgenommen.")
order("Ordne die Schichten eines Laubblattquerschnitts von oben nach unten.",
      ["obere Epidermis", "Palisadengewebe", "Schwammgewebe", "untere Epidermis mit Spaltöffnungen"],
      "Oben schützt die Epidermis mit Wachsschicht, darunter liegt das chloroplastenreiche Palisadengewebe, dann das lockere Schwammgewebe, unten die Epidermis mit den meisten Spaltöffnungen.",
      "Die Spaltöffnungen liegen bei den meisten Laubblättern unten.")
mc("In welchem Gewebe des Laubblattes findet die meiste Fotosynthese statt?", ["im Palisadengewebe", "in der oberen Epidermis",
   "im Schwammgewebe", "in der Cuticula"], 0,
   "Die Zellen des Palisadengewebes sind lang gestreckt, dicht gepackt und enthalten besonders viele Chloroplasten.")
mc("Welche Aufgabe haben die großen Lufträume (Interzellularen) im Schwammgewebe?", ["Sie ermöglichen den Gasaustausch im Blatt.",
   "Sie speichern Stärke.", "Sie transportieren Zucker.", "Sie schützen vor Fraß."], 0,
   "Über die Interzellularen verteilen sich Kohlenstoffdioxid, Sauerstoff und Wasserdampf im Blatt. Sie sind mit den Spaltöffnungen verbunden.")
mc("Wozu dient die wachsartige Schicht (Cuticula) auf der Blattoberseite?", ["Sie schützt vor Wasserverlust.", "Sie betreibt Fotosynthese.",
   "Sie nimmt Kohlenstoffdioxid auf.", "Sie leitet Wasser zur Wurzel."], 0,
   "Die Cuticula ist fast wasserundurchlässig. So verdunstet über die Blattfläche nur wenig Wasser.")
short("Wie heißen die verschließbaren Öffnungen in der Blattunterseite, über die der Gasaustausch stattfindet?",
      ["Spaltöffnungen", "Spaltöffnung", "Stomata", "Stoma"],
      "Jede Spaltöffnung wird von zwei Schließzellen gebildet. Sie regeln die Aufnahme von CO₂ und die Abgabe von Wasserdampf und Sauerstoff.")
mc("Wodurch wird eine Spaltöffnung geöffnet und geschlossen?", ["durch zwei bohnenförmige Schließzellen", "durch Muskeln im Blatt",
   "durch die Leitbündel", "durch Wind"], 0,
   "Nehmen die Schließzellen Wasser auf, krümmen sie sich und der Spalt öffnet sich. Verlieren sie Wasser, schließt er sich.")
tf("Bei großer Hitze und Trockenheit schließen viele Pflanzen ihre Spaltöffnungen.", True,
   "Richtig. So verlieren sie weniger Wasser. Allerdings nehmen sie dann auch weniger Kohlenstoffdioxid auf und die Fotosynthese wird gebremst.")
tf("Die meisten Spaltöffnungen eines Laubblattes liegen auf der Blattoberseite.", False,
   "Falsch. Bei den meisten Laubblättern liegen sie auf der Unterseite. Dort ist es schattiger und es verdunstet weniger Wasser.")
multi("Welche Stoffe gelangen durch die Spaltöffnungen in das Blatt oder aus ihm heraus?",
      ["Kohlenstoffdioxid", "Sauerstoff", "Wasserdampf", "Stärke", "Mineralsalze"], [0, 1, 2],
      "Über die Spaltöffnungen werden Gase ausgetauscht: CO₂ hinein, Sauerstoff und Wasserdampf hinaus. Stärke und Mineralsalze sind keine Gase.")
mc("Welche Aufgabe haben die Leitbündel (Blattadern) im Blatt?", ["Sie versorgen das Blatt mit Wasser und leiten Zucker ab.",
   "Sie betreiben die meiste Fotosynthese.", "Sie bilden die Spaltöffnungen.", "Sie speichern Luft."], 0,
   "In den Blattadern liegen Xylem und Phloem. Außerdem stützen sie das Blatt wie ein Gerüst.")
match("Ordne jedem Teil des Laubblattes seine Funktion zu.",
      [["obere Epidermis", "Schutz, lässt Licht hindurch"], ["Palisadengewebe", "Hauptort der Fotosynthese"],
       ["Schwammgewebe", "Gasverteilung in den Interzellularen"], ["Schließzellen", "regeln die Spaltöffnung"],
       ["Leitbündel", "Transport von Wasser und Zucker"]],
      "Der Bau des Laubblattes ist ein Beispiel für das Prinzip Struktur und Funktion.")
tf("Die Zellen der Epidermis enthalten bei den meisten Pflanzen keine Chloroplasten, die Schließzellen dagegen schon.", True,
   "Richtig. Die Epidermis ist durchsichtig, damit Licht ins Blattinnere gelangt. Schließzellen besitzen dagegen Chloroplasten.")
mc("Warum ist ein Laubblatt meist flach und breit gebaut?", ["Große Oberfläche fängt viel Licht ein.", "Damit es leichter abfällt.",
   "Damit es mehr Wasser speichert.", "Damit Insekten darauf landen können."], 0,
   "Eine große, dünne Fläche fängt viel Licht ein und hat kurze Wege für den Gasaustausch. Das ist ein Beispiel für Struktur und Funktion.")
cloze("Wasser gelangt durch ___ in die Wurzelzellen. Die Verdunstung an den Blättern heißt ___.",
      [["Osmose"], ["Transpiration"]],
      "Osmose bringt Wasser in die Wurzel, die Transpiration erzeugt den Sog für den Transport nach oben.")
cloze("Eine Spaltöffnung wird von zwei ___ gebildet. Der Zwischenraum zwischen den Zellen im Schwammgewebe heißt ___.",
      [["Schließzellen", "Schliesszellen"], ["Interzellulare", "Interzellularen", "Interzellularraum", "Zellzwischenraum", "Zellzwischenräume"]],
      "Schließzellen öffnen und schließen den Spalt. Über die Interzellularen verteilen sich die Gase im Blatt.")
cloze("Der Wasserdruck in der Vakuole gegen die Zellwand heißt ___. Verliert die Zelle in Salzlösung Wasser, kommt es zur ___.",
      [["Turgor"], ["Plasmolyse"]],
      "Turgor sorgt für Festigkeit. Bei der Plasmolyse löst sich der Zellinhalt von der Zellwand.")
mc("Ein Stängel weißer Tulpen wird in Wasser mit blauer Tinte gestellt. Nach einem Tag sind die Blüten bläulich. Was zeigt der Versuch?",
   ["Wasser wird in Leitungsbahnen bis in die Blüte transportiert.", "Die Blüte betreibt Fotosynthese.",
    "Die Tinte wird von der Pflanze hergestellt.", "Tulpen haben keine Leitungsbahnen."], 0,
   "Die Farbe wandert mit dem Wasser im Xylem nach oben. Schneidet man den Stängel quer, sieht man die gefärbten Leitbündel.")
mc("Lea stülpt eine Plastiktüte über eine Topfpflanze und stellt sie in die Sonne. Nach einigen Stunden ist die Tüte innen beschlagen. Was zeigt das?",
   ["Die Pflanze gibt Wasserdampf ab (Transpiration).", "Die Pflanze nimmt Wasser aus der Luft auf.", "Die Erde ist zu trocken.",
    "Die Pflanze bildet Stärke."], 0,
   "Der Wasserdampf aus den Spaltöffnungen kondensiert an der kühleren Tüte zu Tröpfchen.")
multi("Welche Bedingungen erhöhen die Transpiration einer Pflanze?", ["hohe Temperatur", "Wind", "trockene Luft",
      "hohe Luftfeuchtigkeit", "geschlossene Spaltöffnungen"], [0, 1, 2],
      "Wärme, Wind und trockene Luft fördern die Verdunstung. Feuchte Luft und geschlossene Spaltöffnungen verringern sie.")
tf("Bei hoher Luftfeuchtigkeit transpiriert eine Pflanze stärker als bei trockener Luft.", False,
   "Falsch. Je feuchter die Luft, desto geringer ist der Unterschied zum Blattinneren und desto weniger Wasser verdunstet.")
mc("Welchen Nutzen hat die Transpiration für die Pflanze außer dem Wassertransport?", ["Sie kühlt die Blätter.",
   "Sie erzeugt Zucker.", "Sie lockt Bestäuber an.", "Sie färbt die Blätter grün."], 0,
   "Verdunstendes Wasser entzieht dem Blatt Wärme, ähnlich wie Schwitzen beim Menschen.")
multi("Welche Stoffe nimmt eine Landpflanze über die Wurzel auf?", ["Wasser", "Mineralsalze (z. B. Nitrat)", "Kohlenstoffdioxid aus der Luft",
      "Glucose aus dem Boden"], [0, 1],
      "Über die Wurzel kommen Wasser und gelöste Mineralsalze hinein. CO₂ nimmt die Pflanze über die Spaltöffnungen auf, Glucose stellt sie selbst her.")
mc("Welcher Mineralstoff wird zum Aufbau von Eiweißen (Proteinen) besonders gebraucht?", ["Stickstoff (als Nitrat)", "Natrium",
   "Chlor", "Silicium"], 0,
   "Proteine enthalten Stickstoff. Fehlt Nitrat im Boden, wachsen Pflanzen schlecht und ihre Blätter werden gelblich. Deshalb enthalten Dünger viel Stickstoff.")
tf("Magnesium wird zum Aufbau des Chlorophylls gebraucht.", True,
   "Richtig. Im Zentrum des Chlorophyllmoleküls sitzt ein Magnesium-Ion. Bei Magnesiummangel werden die Blätter gelb.")
order("Ordne die Vorgänge bei einer Plasmolyse in der richtigen Reihenfolge.",
      ["Zelle wird in konzentrierte Salzlösung gelegt", "Wasser strömt durch Osmose aus der Vakuole",
       "Vakuole schrumpft", "Zellinhalt löst sich von der Zellwand"],
      "Je mehr Wasser die Zelle verliert, desto stärker schrumpft die Vakuole, bis sich der Protoplast von der Zellwand ablöst.")
short("Wie heißt die äußerste Zellschicht eines Laubblattes?", ["Epidermis", "Oberhaut"],
      "Die Epidermis ist das Abschlussgewebe. Sie ist meist einschichtig und von der Cuticula überzogen.")
mc("Jonas schneidet frische Blumen schräg an und stellt sie sofort ins Wasser. Warum ist das sinnvoll?",
   ["Die Leitungsbahnen bleiben offen und die Schnittfläche ist größer.", "Damit die Blumen schneller blühen.",
    "Damit die Spaltöffnungen schließen.", "Damit sich keine Chloroplasten bilden."], 0,
   "Gelangt Luft in die Gefäße, kann die Wassersäule abreißen. Ein frischer, schräger Schnitt öffnet viele Gefäße.")
match("Ordne die Begriffe zu: Wo findet man sie?",
      [["Wurzelhaare", "Wurzel"], ["Palisadengewebe", "Laubblatt"], ["Jahresringe", "Holz der Sprossachse eines Baumes"],
       ["Narbe", "Blüte"]],
      "Jedes Organ hat typische Gewebe und Strukturen, die zu seiner Funktion passen.")
free("Erkläre, wie Wasser aus dem Boden bis in die Blätter eines Baumes gelangt. Verwende mindestens drei Fachbegriffe.",
     "Die Wurzelhaare nehmen Wasser aus dem Boden durch Osmose auf. Über die Wurzelrinde gelangt es in das Xylem der Leitbündel. "
     "An den Blättern verdunstet Wasser über die Spaltöffnungen (Transpiration). Dadurch entsteht ein Sog, der die zusammenhängende "
     "Wassersäule in den Gefäßen nach oben zieht. Die Kapillarität in den engen Gefäßen unterstützt das.",
     ["Aufnahme über Wurzelhaare/Osmose", "Transport im Xylem/Leitungsbahnen", "Transpirationssog erklärt", "mindestens drei Fachbegriffe"])
free("Erläutere am Bau des Laubblattes das Prinzip „Struktur und Funktion“ an zwei Beispielen.",
     "Das Palisadengewebe besteht aus dicht gepackten Zellen mit vielen Chloroplasten direkt unter der lichtdurchlässigen Epidermis, "
     "so wird viel Licht für die Fotosynthese genutzt. Das Schwammgewebe hat große Interzellularen, die mit den Spaltöffnungen "
     "verbunden sind, so können Gase gut ausgetauscht werden. Die Cuticula schützt vor Wasserverlust.",
     ["zwei Strukturen genannt", "jeweils passende Funktion erklärt"])


hints("pflanze_transport", {
    1: "Überlege, wo die Pflanze Licht einfängt und wo sie Wasser findet.",
    2: "Die Blüte gehört nicht zum Grundbauplan.",
    6: "Es geht um Wasser und eine besondere Membran.",
    8: "Wohin strömt Wasser bei Osmose: zur höheren oder zur niedrigeren Salzkonzentration?",
    9: "Das Wort beginnt mit „Plasmo…“.",
    10: "Salz außen, Zellsaft innen: Wohin strömt das Wasser?",
    12: "Ein Fachwort mit fünf Buchstaben, es beginnt mit T.",
    13: "Denk an den Druck in der Vakuole.",
    15: "Die Kraft wirkt von oben, nicht von unten.",
    17: "Start ist der Boden, Ende die Luft.",
    19: "Holzteil oder Bastteil?",
    21: "Holzteil und Bastteil haben auch griechische Namen.",
    24: "Diese Zellen stehen dicht wie Zaunlatten.",
    27: "Sie bestehen aus zwei Schließzellen.",
    29: "Was ist für die Pflanze bei Hitze die größte Gefahr?",
    30: "Auf welcher Seite ist es kühler und schattiger?",
    33: "Gehe den Blattquerschnitt von oben nach unten durch.",
    36: "Erst Wasseraufnahme, dann Wasserabgabe.",
    39: "Woher kommt die Farbe in der Blüte?",
    40: "Woher stammt das Wasser an der Innenseite der Tüte?",
    41: "Denk daran, wann Wäsche am schnellsten trocknet.",
    42: "Wann trocknet Wäsche schneller: bei feuchter oder trockener Luft?",
    44: "Gase nimmt die Pflanze über die Blätter auf.",
    45: "Dieses Element steckt in jeder Aminosäure.",
    47: "Am Anfang steht die Salzlösung.",
    49: "Luft in den Gefäßen ist schlecht für den Wassertransport.",
})


# ------------------------------------------------------------------ Kl. 9: Fotosynthese
TOPICS.append({"id": "fotosynthese", "name": "Fotosynthese", "grade": "9"})
topic("fotosynthese")
mc("In welchem Zellorganell findet die Fotosynthese statt?", ["im Chloroplasten", "im Mitochondrium", "im Zellkern", "in der Vakuole"], 0,
   "Chloroplasten enthalten den grünen Farbstoff Chlorophyll, der Lichtenergie einfängt.", "Das Organell ist grün.")
mc("Welche Ausgangsstoffe braucht eine Pflanze für die Fotosynthese?", ["Kohlenstoffdioxid und Wasser", "Sauerstoff und Glucose",
   "Stärke und Sauerstoff", "Stickstoff und Wasser"], 0,
   "Aus Kohlenstoffdioxid aus der Luft und Wasser aus dem Boden baut die Pflanze mithilfe von Lichtenergie Glucose auf.",
   "Ein Stoff kommt aus der Luft, einer aus dem Boden.")
mc("Welche Produkte entstehen bei der Fotosynthese?", ["Glucose und Sauerstoff", "Kohlenstoffdioxid und Wasser",
   "Stärke und Kohlenstoffdioxid", "Alkohol und Kohlenstoffdioxid"], 0,
   "Glucose (Traubenzucker) ist das Hauptprodukt, Sauerstoff entsteht als Nebenprodukt und wird abgegeben.", "Was atmen wir ein?")
cloze("Wortgleichung der Fotosynthese: Kohlenstoffdioxid + ___ → ___ + Sauerstoff (mit Lichtenergie und Chlorophyll).",
      [["Wasser"], ["Glucose", "Traubenzucker", "Glukose"]],
      "Kohlenstoffdioxid + Wasser → Glucose + Sauerstoff. Lichtenergie und Chlorophyll sind dafür nötig.",
      "Der fehlende Ausgangsstoff kommt aus dem Boden.")
cloze("Summengleichung: 6 CO₂ + 6 H₂O → C₆H₁₂O₆ + ___ O₂. Wie viele Sauerstoffmoleküle entstehen? Und wie heißt der Stoff C₆H₁₂O₆? ___",
      [["6", "sechs"], ["Glucose", "Traubenzucker", "Glukose"]],
      "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂. Links und rechts stehen je 6 C-, 12 H- und 18 O-Atome.",
      "Zähle die Sauerstoffatome auf beiden Seiten.")
short("Wie viele Moleküle Kohlenstoffdioxid braucht die Pflanze, um ein Molekül Glucose (C₆H₁₂O₆) herzustellen?", ["6", "sechs"],
      "Jedes CO₂ liefert ein Kohlenstoffatom. Glucose hat sechs Kohlenstoffatome, also braucht man 6 CO₂.",
      "Zähle die C-Atome in der Glucose.")
short("Wie heißt der grüne Farbstoff, der bei der Fotosynthese das Licht absorbiert?", ["Chlorophyll", "Blattgrün", "Chlorophyl"],
      "Chlorophyll (Blattgrün) sitzt in den Chloroplasten. Es absorbiert vor allem rotes und blaues Licht.", "Das Wort steckt in „Chloroplast“.")
mc("Welche Energieumwandlung findet bei der Fotosynthese statt?", ["Lichtenergie wird in chemische Energie umgewandelt.",
   "Chemische Energie wird in Lichtenergie umgewandelt.", "Wärme wird in elektrische Energie umgewandelt.",
   "Bewegungsenergie wird in Lichtenergie umgewandelt."], 0,
   "Die Energie des Lichts wird in der Glucose als chemische Energie gespeichert. Pflanzen und Tiere können sie später nutzen.",
   "Was geht hinein, was ist am Ende in der Glucose gespeichert?")
tf("Bei der Fotosynthese werden aus anorganischen Stoffen organische Stoffe aufgebaut.", True,
   "Richtig. CO₂ und Wasser sind anorganisch, Glucose ist ein organischer Stoff. Diesen Aufbau körpereigener Stoffe nennt man Assimilation.",
   "Ist Glucose ein organischer Stoff?")
tf("Der bei der Fotosynthese gebildete Sauerstoff stammt aus dem Kohlenstoffdioxid.", False,
   "Falsch. Versuche mit markiertem Sauerstoff haben gezeigt: Der freigesetzte Sauerstoff stammt aus dem Wasser, das bei der Fotosynthese gespalten wird.",
   "Welcher Ausgangsstoff wird mit Lichtenergie gespalten?")
mc("Wie nennt man Lebewesen, die ihre organischen Stoffe selbst aus anorganischen Stoffen herstellen können?", ["autotroph", "heterotroph",
   "parasitisch", "symbiotisch"], 0,
   "Grüne Pflanzen sind autotroph (selbsternährend). Tiere, Pilze und die meisten Bakterien sind heterotroph, sie brauchen organische Nahrung.",
   "„auto“ bedeutet selbst.")
short("Wie heißt der Fachbegriff für den Aufbau körpereigener organischer Stoffe aus aufgenommenen Stoffen?", ["Assimilation", "assimilation", "die Assimilation"],
      "Assimilation heißt Angleichung: Aufgenommene Stoffe werden in körpereigene Stoffe umgewandelt. Die Fotosynthese ist die wichtigste Form.",
      "Das Gegenteil heißt Dissimilation.", exact=True)
multi("Welche Stoffe kann eine Pflanze aus der Glucose der Fotosynthese herstellen?", ["Stärke", "Cellulose", "Fette",
      "Eiweiße (zusammen mit Stickstoff aus Mineralsalzen)", "Kochsalz"], [0, 1, 2, 3],
      "Glucose ist der Ausgangsstoff für viele Stoffe. Für Eiweiße braucht die Pflanze zusätzlich Stickstoff aus Nitrat-Ionen. Kochsalz ist ein anorganischer Stoff.",
      "Ein Stoff ist anorganisch und kann nicht aus Glucose entstehen.")
mc("In welcher Form speichern viele Pflanzen Glucose, zum Beispiel in Kartoffelknollen?", ["als Stärke", "als Cellulose", "als Chlorophyll",
   "als Kohlenstoffdioxid"], 0,
   "Viele Glucosemoleküle werden zu Stärke verknüpft. Stärke ist wasserunlöslich und eignet sich gut als Speicherstoff.",
   "Diesen Stoff weist man mit Iod nach.")
match("Ordne jedem Stoff aus der Glucose seine Bedeutung für die Pflanze zu.",
      [["Stärke", "Speicherstoff in Knollen und Samen"], ["Cellulose", "Baustoff der Zellwand"],
       ["Fette und Öle", "energiereicher Speicherstoff, z. B. in Sonnenblumenkernen"],
       ["Proteine", "Struktur- und Funktionsproteine, z. B. Enzyme"]],
      "Aus Glucose baut die Pflanze Speicherstoffe, Baustoffe und mit Mineralsalzen auch Proteine auf.",
      "Wo steckt viel Öl? In welchen Teilen steckt Stärke?")
match("Ordne jedem Nachweis das richtige Ergebnis zu.",
      [["Stärke mit Iod-Kaliumiodid-Lösung", "Blauschwarzfärbung"], ["Glucose mit Fehling-Probe", "ziegelroter Niederschlag"],
       ["Eiweiß mit Biuret-Probe", "Violettfärbung"], ["Fett mit Fettfleckprobe", "durchscheinender Fleck auf Papier"]],
      "Das sind die Standardnachweise für Inhaltsstoffe von Pflanzen.", "Die Iodprobe kennst du vielleicht von der Kartoffel.")
mc("Mia tropft Iod-Kaliumiodid-Lösung auf eine Kartoffelscheibe. Die Stelle färbt sich blauschwarz. Was weist sie nach?", ["Stärke",
   "Glucose", "Eiweiß", "Fett"], 0,
   "Iod-Kaliumiodid-Lösung färbt Stärke blauschwarz. Kartoffeln enthalten viel Stärke.", "Kartoffeln sind ein Speicherorgan.")
mc("Ein Blatt einer Pflanze, die zwei Tage im Dunkeln stand, wird entfärbt und mit Iodlösung getestet. Es färbt sich nicht blau. Warum?",
   ["Ohne Licht fand keine Fotosynthese statt, die Stärke wurde verbraucht.", "Iodlösung wirkt nur bei Tageslicht.",
    "Im Dunkeln bildet das Blatt mehr Stärke.", "Das Blatt enthält zu viel Chlorophyll."], 0,
   "Im Dunkeln bildet die Pflanze keine neue Glucose. Die gespeicherte Stärke wird für die Zellatmung abgebaut.", "Was braucht die Fotosynthese?")
tf("Teilweise abgedeckte Blätter zeigen nach dem Iodtest nur an den belichteten Stellen Stärke.", True,
   "Richtig. Nur wo Licht hinkam, lief Fotosynthese ab und es wurde Stärke gebildet. Der Versuch zeigt: Licht ist nötig.",
   "Wo konnte Fotosynthese ablaufen?")
mc("Ben beleuchtet einen Zweig der Wasserpest im Wasser und zählt die aufsteigenden Gasbläschen. Welches Gas steigt vor allem auf?",
   ["Sauerstoff", "Kohlenstoffdioxid", "Stickstoff", "Wasserstoff"], 0,
   "Die Wasserpest gibt bei der Fotosynthese Sauerstoff ab. Je mehr Bläschen pro Minute, desto stärker ist die Fotosynthese.",
   "Welches Gas ist ein Produkt der Fotosynthese?")
mc("Womit weist man Sauerstoff nach?", ["mit der Glimmspanprobe", "mit Kalkwasser", "mit Iodlösung", "mit der Fehling-Probe"], 0,
   "Ein glimmender Holzspan flammt in reinem oder stark angereichertem Sauerstoff wieder auf.", "Ein Holzspan spielt eine Rolle.")
mc("Die Wasserpest wird unterschiedlich weit von einer Lampe entfernt aufgestellt. Was beobachtet man, wenn die Lampe näher rückt?",
   ["Es steigen mehr Gasbläschen auf.", "Es steigen weniger Gasbläschen auf.", "Die Bläschenzahl bleibt immer gleich.",
    "Die Pflanze nimmt Sauerstoff auf."], 0,
   "Näher an der Lampe ist die Lichtintensität höher. Bis zu einer Sättigung steigt dann die Fotosyntheserate.",
   "Mehr Licht bedeutet …")
mc("Wie verläuft die Fotosyntheserate, wenn man die Lichtintensität immer weiter erhöht (bei gleicher Temperatur und CO₂-Menge)?",
   ["Sie steigt zuerst an und erreicht dann eine Sättigung.", "Sie steigt immer weiter gleichmäßig an.",
    "Sie fällt von Anfang an ab.", "Sie bleibt von Anfang an konstant."], 0,
   "Ab einer bestimmten Lichtintensität begrenzt ein anderer Faktor, zum Beispiel der CO₂-Gehalt. Die Kurve flacht ab (Sättigung).",
   "Irgendwann begrenzt ein anderer Faktor.")
mc("Wie verläuft die Fotosyntheserate in Abhängigkeit von der Temperatur?", ["Sie hat ein Optimum, darüber fällt sie stark ab.",
   "Sie steigt mit der Temperatur unbegrenzt an.", "Sie ist von der Temperatur unabhängig.", "Sie ist bei 0 °C am höchsten."], 0,
   "Die Fotosynthese wird von Enzymen gesteuert. Bis zum Optimum steigt die Rate, bei zu hoher Temperatur werden die Enzyme geschädigt.",
   "Enzyme vertragen keine große Hitze.")
tf("Bei sehr hohen Temperaturen, zum Beispiel 50 °C, ist die Fotosynthese der meisten heimischen Pflanzen am stärksten.", False,
   "Falsch. Das Optimum liegt bei vielen heimischen Pflanzen etwa zwischen 20 und 30 °C. Bei großer Hitze werden die Enzyme geschädigt.",
   "Denk an die Optimumkurve.")
mc("Der Kohlenstoffdioxidgehalt der Luft liegt bei etwa 0,04 %. Was passiert mit der Fotosyntheserate, wenn man ihn bei viel Licht etwas erhöht?",
   ["Sie steigt an.", "Sie sinkt auf null.", "Sie ändert sich nie.", "Die Pflanze stirbt sofort."], 0,
   "Bei viel Licht ist CO₂ oft der begrenzende Faktor. Mehr CO₂ steigert dann die Fotosynthese, bis eine Sättigung erreicht ist.",
   "CO₂ ist ein Ausgangsstoff.")
multi("Welche Maßnahmen steigern im Gewächshaus den Ertrag durch eine höhere Fotosyntheserate?",
      ["zusätzliche Beleuchtung", "Erhöhung des CO₂-Gehalts der Luft", "optimale Temperatur", "möglichst viel Sauerstoff einleiten",
       "Pflanzen dauerhaft abdunkeln"], [0, 1, 2],
      "Licht, CO₂ und Temperatur beeinflussen die Fotosynthese. Mehr Sauerstoff fördert sie nicht, Dunkelheit verhindert sie.",
      "Welche Faktoren beeinflussen die Fotosynthese?")
mc("Warum leiten manche Gärtner Kohlenstoffdioxid in ihr Gewächshaus?", ["Mehr CO₂ steigert die Fotosynthese und damit das Wachstum.",
   "CO₂ vertreibt Schädlinge zuverlässig.", "CO₂ ersetzt das Gießen.", "CO₂ macht die Früchte süßer, ohne dass die Pflanze wächst."], 0,
   "CO₂ ist ein Ausgangsstoff der Fotosynthese. Ist es der begrenzende Faktor, wachsen die Pflanzen mit mehr CO₂ besser.",
   "Welcher Ausgangsstoff ist in der Luft knapp?")
short("Wie nennt man den Faktor, der in einer Situation die Fotosyntheserate am stärksten begrenzt?",
      ["begrenzender Faktor", "limitierender Faktor", "Minimumfaktor", "der begrenzende Faktor", "der limitierende Faktor"],
      "Der Faktor, der am knappsten ist, bestimmt die Rate. Erhöht man einen anderen Faktor, ändert sich nichts.",
      "Er begrenzt (limitiert) die Rate.")
tf("Ist Licht der begrenzende Faktor, steigt die Fotosyntheserate nicht, wenn man nur den CO₂-Gehalt erhöht.", True,
   "Richtig. Dann muss zuerst das Licht verstärkt werden. Erst der knappste Faktor bestimmt die Rate.",
   "Welcher Faktor ist der knappste?")
multi("Warum ist die Fotosynthese auch für Tiere und Menschen lebenswichtig?", ["Sie liefert den Sauerstoff zum Atmen.",
      "Sie ist die Grundlage fast aller Nahrungsketten.", "Sie entzieht der Luft Kohlenstoffdioxid.", "Sie erzeugt Mineralsalze im Boden."],
      [0, 1, 2],
      "Pflanzen liefern Sauerstoff und Nahrung und binden CO₂. Mineralsalze entstehen bei der Zersetzung durch Destruenten.",
      "Ein Punkt hat mit Destruenten zu tun.")
tf("Nur die grünen Teile einer Pflanze können Fotosynthese betreiben.", True,
   "Richtig. Fotosynthese braucht Chloroplasten mit Chlorophyll. Wurzeln oder weiße Blattteile panaschierter Blätter betreiben keine Fotosynthese.",
   "Was brauchen Zellen für die Fotosynthese?")
mc("Ein panaschiertes Blatt hat grüne und weiße Bereiche. Nach dem Iodtest werden nur die grünen Bereiche blauschwarz. Was zeigt das?",
   ["Für die Fotosynthese ist Chlorophyll nötig.", "Weiße Bereiche speichern mehr Stärke.", "Iod färbt nur grüne Farbe.",
    "Licht ist für die Fotosynthese nicht nötig."], 0,
   "In den weißen Bereichen fehlt Chlorophyll. Dort wird keine Glucose und damit keine Stärke gebildet.", "Was fehlt in den weißen Bereichen?")
order("Ordne die Schritte des Stärkenachweises in einem Laubblatt.",
      ["Blatt kurz in kochendes Wasser tauchen", "Blatt in heißem Ethanol entfärben", "Blatt mit Wasser abspülen",
       "Iod-Kaliumiodid-Lösung auftropfen", "Färbung beobachten"],
      "Das Chlorophyll muss erst mit Ethanol entfernt werden, sonst sieht man die Blaufärbung nicht. Ethanol wird dabei im Wasserbad erhitzt, nie über offener Flamme.",
      "Erst muss das Grün weg.")
order("Ordne den Weg des Kohlenstoffs vom CO₂ bis in die Kartoffelknolle.",
      ["CO₂ gelangt durch die Spaltöffnungen ins Blatt", "In den Chloroplasten entsteht Glucose",
       "Glucose wird als gelöster Zucker im Phloem transportiert", "In der Knolle wird Stärke aufgebaut und gespeichert"],
      "Kohlenstoff aus der Luft wird in der Fotosynthese gebunden, als Zucker transportiert und als Stärke gespeichert.",
      "Start ist die Luft.")
mc("Welche Lichtfarben nutzt Chlorophyll besonders gut für die Fotosynthese?", ["Rot und Blau", "Grün und Gelb", "nur Grün",
   "nur Infrarot"], 0,
   "Chlorophyll absorbiert vor allem rotes und blaues Licht. Grünes Licht wird stärker reflektiert, deshalb sehen Blätter grün aus.",
   "Die Farbe, die wir sehen, wird zurückgeworfen.")
tf("Blätter sehen grün aus, weil Chlorophyll grünes Licht besonders stark absorbiert.", False,
   "Falsch. Grünes Licht wird weniger absorbiert und stärker reflektiert. Deshalb erscheinen Blätter grün.",
   "Was wir sehen, gelangt in unser Auge.")
mc("Was geschieht nachts mit einer Pflanze, wenn kein Licht vorhanden ist?", ["Sie betreibt nur Zellatmung und gibt CO₂ ab.",
   "Sie betreibt nur Fotosynthese.", "Sie hat keinerlei Stoffwechsel.", "Sie gibt besonders viel Sauerstoff ab."], 0,
   "Zellatmung läuft Tag und Nacht. Nachts fehlt das Licht für die Fotosynthese, die Pflanze nimmt dann Sauerstoff auf und gibt CO₂ ab.",
   "Welcher Vorgang braucht kein Licht?")
mc("Wer zeigte im 17. Jahrhundert mit einem Weidenbaum, dass die Masse der Pflanze kaum aus der Erde stammt?",
   ["Jan Baptist van Helmont", "Gregor Mendel", "Charles Darwin", "Robert Hooke"], 0,
   "Van Helmont pflanzte eine Weide in gewogene Erde. Nach fünf Jahren hatte die Weide stark zugenommen, die Erde kaum abgenommen. Er vermutete, das Wasser sei die Ursache. Heute wissen wir: Ein Großteil der Masse stammt aus dem CO₂ der Luft.",
   "Mendel und Darwin waren später.")
tf("Ein großer Teil der Trockenmasse eines Baumes stammt aus dem Kohlenstoffdioxid der Luft.", True,
   "Richtig. Der Kohlenstoff im Holz wurde bei der Fotosynthese aus CO₂ gebunden.", "Woher stammt der Kohlenstoff der Glucose?")
cloze("Fotosynthese findet in den ___ statt. Dabei wird ___energie in chemische Energie umgewandelt.",
      [["Chloroplasten", "Chloroplasten der Blattzellen"], ["Licht"]],
      "Chloroplasten fangen mit Chlorophyll Lichtenergie ein und speichern sie chemisch in der Glucose.", "Das Organell ist grün.")
cloze("Grüne Pflanzen ernähren sich ___, Tiere ernähren sich ___.",
      [["autotroph"], ["heterotroph"]],
      "Autotrophe Lebewesen bauen organische Stoffe selbst auf. Heterotrophe müssen organische Stoffe mit der Nahrung aufnehmen.",
      "auto = selbst, hetero = anders, fremd.")
cloze("Mit Kalkwasser weist man ___ nach, mit der Glimmspanprobe ___.",
      [["Kohlenstoffdioxid", "CO2", "CO₂", "Kohlendioxid"], ["Sauerstoff", "O2", "O₂"]],
      "Kalkwasser trübt sich mit CO₂. Ein glimmender Span flammt in Sauerstoff auf.", "Zwei Gase spielen bei der Fotosynthese eine Rolle.")
match("Ordne den Messergebnissen die passende Deutung zu.",
      [["Mehr Bläschen bei stärkerem Licht", "Licht ist begrenzender Faktor"],
       ["Keine Zunahme trotz mehr Licht", "Lichtsättigung erreicht"],
       ["Weniger Bläschen bei 45 °C als bei 25 °C", "Enzyme werden durch Hitze geschädigt"],
       ["Keine Bläschen im Dunkeln", "ohne Licht keine Fotosynthese"]],
      "So deutet man Ergebnisse aus Versuchen mit der Wasserpest.", "Überlege, welcher Faktor jeweils verändert wurde.")
mc("Lea untersucht, ob Licht die Fotosynthese beeinflusst. Welche Größe muss sie in ihrem Versuch verändern, während alle anderen gleich bleiben?",
   ["die Lichtintensität", "die Temperatur und das Licht gleichzeitig", "die Pflanzenart", "die Wassermenge und das Licht gleichzeitig"], 0,
   "In einem fairen Versuch verändert man nur einen Faktor. Alle anderen Bedingungen bleiben gleich, sonst weiß man nicht, was die Ursache ist.",
   "Nur eine Variable wird verändert.")
mc("Wozu braucht man bei einem Versuch einen Kontrollansatz?", ["Zum Vergleich, um zu zeigen, dass nur der untersuchte Faktor die Wirkung hat.",
   "Damit man mehr Pflanzen hat.", "Weil man immer zwei Versuche macht.", "Um die Ergebnisse schöner aussehen zu lassen."], 0,
   "Der Kontrollansatz unterscheidet sich nur im untersuchten Faktor. So lässt sich eine Ursache eindeutig belegen.",
   "Man braucht etwas zum Vergleichen.")
tf("Auch Algen und Cyanobakterien betreiben Fotosynthese.", True,
   "Richtig. Algen in Meeren und Seen liefern sogar einen großen Teil des Sauerstoffs auf der Erde.", "Was ist im Meer grün?")
short("Welches Gas ist ein Ausgangsstoff der Fotosynthese und wird zugleich als Treibhausgas bezeichnet?",
      ["Kohlenstoffdioxid", "CO2", "CO₂", "Kohlendioxid"],
      "Pflanzen binden CO₂. Wälder und Meere sind deshalb wichtig für das Klima.", "Es entsteht bei Verbrennung.")
free("Werte aus: Bei 5 cm Abstand zur Lampe steigen 40 Bläschen pro Minute aus der Wasserpest auf, bei 20 cm nur 12. Erkläre das Ergebnis.",
     "Je näher die Lampe, desto stärker ist die Beleuchtung. Bei mehr Licht läuft die Fotosynthese schneller ab, deshalb wird mehr Sauerstoff "
     "gebildet und es steigen mehr Bläschen auf. Licht ist hier der begrenzende Faktor.",
     ["Zusammenhang Abstand und Lichtintensität", "mehr Licht → mehr Fotosynthese → mehr Sauerstoff", "Bläschen = Sauerstoff"])
free("Begründe zwei Maßnahmen, mit denen ein Gärtner im Winter den Ertrag von Tomaten im Gewächshaus steigern kann.",
     "Zusätzliche Beleuchtung gleicht die kurzen Tage aus, so steigt die Fotosyntheserate. Heizen auf eine optimale Temperatur hält die Enzyme "
     "im Optimum. Zusätzlich kann CO₂ eingeleitet werden, da es bei viel Licht oft begrenzend ist.",
     ["zwei Maßnahmen", "jeweils Bezug zur Fotosynthese begründet"])



# ------------------------------------------------------------------ Kl. 9: Zellatmung, Gärung und Pilze
TOPICS.append({"id": "zellatmung_pilze", "name": "Zellatmung, Gärung und Pilze", "grade": "9"})
topic("zellatmung_pilze")
mc("In welchem Zellorganell läuft die Zellatmung hauptsächlich ab?", ["im Mitochondrium", "im Chloroplasten", "im Zellkern", "in der Vakuole"], 0,
   "Mitochondrien werden oft als „Kraftwerke der Zelle“ bezeichnet. In ihnen wird Glucose mit Sauerstoff abgebaut.",
   "Man nennt es das Kraftwerk der Zelle.")
cloze("Wortgleichung der Zellatmung: Glucose + ___ → Kohlenstoffdioxid + ___ (Energie wird frei).",
      [["Sauerstoff"], ["Wasser"]],
      "Glucose + Sauerstoff → Kohlenstoffdioxid + Wasser. Die Energie wird in ATP gespeichert, ein Teil wird als Wärme frei.",
      "Es ist die Umkehrung der Fotosynthese-Gleichung.")
mc("Welche Summengleichung beschreibt die Zellatmung?", ["C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O", "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂",
   "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂", "C₆H₁₂O₆ + 6 CO₂ → 6 O₂ + 6 H₂O"], 0,
   "Bei der Zellatmung wird Glucose mit Sauerstoff vollständig zu CO₂ und Wasser abgebaut. Die zweite Gleichung ist die Fotosynthese, die dritte die alkoholische Gärung.",
   "Glucose und Sauerstoff stehen links.")
short("Wie heißt der universelle Energieträger der Zelle, in dem die Energie aus der Zellatmung gespeichert wird?",
      ["ATP", "Adenosintriphosphat"],
      "ATP (Adenosintriphosphat) liefert Energie für fast alle Vorgänge in der Zelle, zum Beispiel Muskelbewegung oder den Aufbau von Stoffen.",
      "Eine Abkürzung aus drei Buchstaben.")
mc("Welche Energieumwandlung findet bei der Zellatmung statt?", ["chemische Energie der Glucose → chemische Energie im ATP und Wärme",
   "Lichtenergie → chemische Energie", "Wärme → Lichtenergie", "elektrische Energie → chemische Energie"], 0,
   "Die in der Glucose gespeicherte Energie wird teilweise in ATP überführt. Der Rest wird als Wärme frei.",
   "Licht spielt bei der Zellatmung keine Rolle.")
tf("Auch Pflanzen betreiben Zellatmung, und zwar Tag und Nacht.", True,
   "Richtig. Jede lebende Pflanzenzelle braucht Energie aus ATP. Am Tag überwiegt allerdings meist die Fotosynthese.",
   "Brauchen Wurzelzellen Energie?")
tf("Bei der Zellatmung wird Sauerstoff gebildet.", False,
   "Falsch. Bei der Zellatmung wird Sauerstoff verbraucht. Gebildet werden Kohlenstoffdioxid und Wasser.", "Was atmen wir aus?")
match("Vergleiche Fotosynthese und Zellatmung: Ordne zu.",
      [["Ort der Fotosynthese", "Chloroplast"], ["Ort der Zellatmung", "Mitochondrium"],
       ["Ausgangsstoffe der Zellatmung", "Glucose und Sauerstoff"], ["Ausgangsstoffe der Fotosynthese", "Kohlenstoffdioxid und Wasser"]],
      "Die Zellatmung ist in ihrer Summengleichung die Umkehrung der Fotosynthese.", "Die Produkte des einen Vorgangs sind die Ausgangsstoffe des anderen.")
mc("Wie wirkt sich eine niedrige Temperatur auf die Zellatmung von gelagertem Obst aus?", ["Sie verlangsamt die Zellatmung.",
   "Sie beschleunigt die Zellatmung.", "Sie hat keinen Einfluss.", "Sie stoppt die Fotosynthese, aber nicht die Zellatmung."], 0,
   "Die Zellatmung wird von Enzymen gesteuert, die bei Kälte langsamer arbeiten. So verliert das Obst weniger Zucker und bleibt länger frisch.",
   "Warum legt man Obst in den Kühlschrank?")
multi("Mit welchen Maßnahmen lagert man Äpfel möglichst verlustarm über den Winter?", ["niedrige Temperatur",
      "wenig Sauerstoff in der Lagerluft", "erhöhter CO₂-Gehalt der Lagerluft", "Lagerung in warmer, sauerstoffreicher Luft",
      "starke Beleuchtung"], [0, 1, 2],
      "Kühle, sauerstoffarme Luft mit etwas mehr CO₂ bremst die Zellatmung. So bleiben Zucker und Aroma länger erhalten.",
      "Was bremst die Zellatmung?")
mc("Warum verlieren gelagerte Kartoffeln mit der Zeit an Masse?", ["Sie bauen bei der Zellatmung Stärke ab und geben Wasser ab.",
   "Sie betreiben im Keller Fotosynthese.", "Bakterien fressen sie sofort auf.", "Sie nehmen Sauerstoff als Masse auf."], 0,
   "Auch gelagerte Knollen leben. Sie veratmen gespeicherte Stärke zu CO₂ und Wasser und verdunsten Wasser.", "Knollen sind lebendig.")
tf("Im Zellatmungsversuch lassen keimende Erbsen in einem geschlossenen Gefäß das Kalkwasser trüb werden.", True,
   "Richtig. Keimende Samen betreiben starke Zellatmung und geben CO₂ ab. CO₂ trübt Kalkwasser.",
   "Welches Gas trübt Kalkwasser?")
mc("Wie lässt sich Kohlenstoffdioxid als Produkt der Zellatmung nachweisen?", ["Kalkwasser wird trüb.", "Iodlösung wird blau.",
   "Ein Glimmspan flammt auf.", "Fehling-Lösung wird ziegelrot."], 0,
   "CO₂ reagiert mit Kalkwasser zu Kalk, der als weiße Trübung ausfällt.", "Das Nachweismittel heißt wie ein Baustoff.")
order("Ordne die Begriffe vom Aufbau zum Abbau: Was geschieht mit der Energie aus dem Sonnenlicht?",
      ["Lichtenergie wird absorbiert", "Fotosynthese bildet Glucose", "Glucose wird gespeichert oder transportiert",
       "Zellatmung baut Glucose ab", "ATP liefert Energie für Lebensvorgänge"],
      "Die Energie des Sonnenlichts wird in der Glucose gespeichert und bei der Zellatmung als ATP nutzbar gemacht.",
      "Am Anfang steht das Licht.")
short("Wie heißt der Fachbegriff für den Abbau körpereigener organischer Stoffe zur Energiegewinnung?", ["Dissimilation", "dissimilation", "die Dissimilation"],
      "Zur Dissimilation gehören Zellatmung und Gärung. Das Gegenteil ist die Assimilation.", "Das Gegenteil von Assimilation.", exact=True)
match("Ordne die Vorgänge in das Begriffssystem ein.",
      [["Fotosynthese", "Assimilation (autotroph)"], ["Zellatmung", "Dissimilation mit Sauerstoff"],
       ["alkoholische Gärung", "Dissimilation ohne Sauerstoff"], ["Aufbau körpereigener Stoffe aus Nahrung bei Tieren", "Assimilation (heterotroph)"]],
      "Assimilation baut Stoffe auf, Dissimilation baut sie ab. Pflanzen assimilieren autotroph, Tiere heterotroph.",
      "Aufbau oder Abbau? Mit oder ohne Sauerstoff?")
tf("Assimilation und Dissimilation hängen zusammen: Die bei der Assimilation gespeicherte Energie wird bei der Dissimilation genutzt.", True,
   "Richtig. Ohne Assimilation gäbe es nichts abzubauen, ohne Dissimilation könnten Lebewesen die gespeicherte Energie nicht nutzen.",
   "Aufbau speichert, Abbau …")
mc("Was versteht man unter einer Gärung?", ["Abbau von Glucose ohne Sauerstoff mit geringer Energieausbeute",
   "Abbau von Glucose mit Sauerstoff zu CO₂ und Wasser", "Aufbau von Glucose mit Licht", "Aufbau von Stärke im Dunkeln"], 0,
   "Bei der Gärung wird Glucose ohne Sauerstoff nur unvollständig abgebaut. Es entstehen energiereiche Endprodukte wie Ethanol oder Milchsäure.",
   "Gärung läuft ohne einen bestimmten Stoff ab.")
mc("Welche Summengleichung beschreibt die alkoholische Gärung?", ["C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂", "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O",
   "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂", "C₂H₅OH + O₂ → C₆H₁₂O₆"], 0,
   "Ein Glucosemolekül wird zu zwei Molekülen Ethanol und zwei Molekülen CO₂ abgebaut. Sauerstoff wird nicht gebraucht.",
   "Ethanol hat die Formel C₂H₅OH.")
cloze("Bei der alkoholischen Gärung wird Glucose ohne Sauerstoff zu einem Alkohol, dem ___, und zu dem Gas ___ abgebaut.",
      [["Ethanol", "Äthanol", "Ethylalkohol"], ["Kohlenstoffdioxid", "CO2", "CO₂", "Kohlendioxid"]],
      "Die Produkte sind Ethanol (Trinkalkohol) und Kohlenstoffdioxid.",
      "Ein Produkt lässt den Hefeteig aufgehen.")
tf("Die Gärung liefert pro Glucosemolekül viel weniger nutzbare Energie als die Zellatmung.", True,
   "Richtig. Im Ethanol steckt noch viel Energie. Bei der Zellatmung wird Glucose vollständig abgebaut und es entsteht viel mehr ATP.",
   "Ethanol kann man noch verbrennen.")
mc("Warum geht ein Hefeteig auf?", ["Hefezellen bilden bei der Gärung CO₂, das Bläschen im Teig bildet.", "Die Hefe bildet Sauerstoff.",
   "Das Mehl quillt durch Wasser stark auf.", "Der Zucker verdampft."], 0,
   "Das CO₂ wird im Teig festgehalten und lockert ihn. Beim Backen verdampft das wenige Ethanol.", "Welches Gas entsteht bei der Gärung?")
mc("Warum stellt man Hefeteig zum Gehen an einen warmen Ort?", ["Die Enzyme der Hefe arbeiten bei Wärme schneller.",
   "Damit die Hefe abstirbt.", "Damit das Wasser verdunstet.", "Wärme ersetzt den Zucker."], 0,
   "Bei etwa 30 °C sind Hefen besonders aktiv. Zu große Hitze tötet sie jedoch.", "Temperatur beeinflusst Enzyme.")
tf("Hefen können sowohl Zellatmung als auch alkoholische Gärung betreiben.", True,
   "Richtig. Mit Sauerstoff betreiben Hefen Zellatmung, ohne Sauerstoff Gärung. Sie sind fakultativ anaerob.",
   "Hängt vom Sauerstoff ab.")
mc("Welche Gärung läuft in unseren Muskeln ab, wenn sie bei großer Anstrengung zu wenig Sauerstoff bekommen?",
   ["Milchsäuregärung", "alkoholische Gärung", "Fotosynthese", "Essigsäuregärung"], 0,
   "Bei Sauerstoffmangel bauen Muskelzellen Glucose zu Milchsäure (Lactat) ab. Das liefert schnell, aber wenig Energie.",
   "Dieselbe Gärung macht Milch zu Joghurt.")
match("Ordne jedem Lebensmittel die Gärung oder den Pilz zu, der bei der Herstellung hilft.",
      [["Brot", "Bäckerhefe (alkoholische Gärung)"], ["Joghurt", "Milchsäurebakterien"], ["Bier", "Bierhefe"],
       ["Blauschimmelkäse", "Schimmelpilz"]],
      "Viele Lebensmittel entstehen mithilfe von Mikroorganismen und Pilzen.", "Bei Joghurt sind Bakterien beteiligt.")
order("Ordne die Schritte eines Gärversuchs mit Hefe.",
      ["Hefe in Zuckerlösung geben", "Gefäß luftdicht mit Gärröhrchen verschließen", "an einen warmen Ort stellen",
       "aufsteigendes Gas in Kalkwasser leiten", "Trübung des Kalkwassers beobachten"],
      "Das Gas aus der Gärung trübt Kalkwasser, es handelt sich also um CO₂.", "Erst ansetzen, dann verschließen, dann nachweisen.")
mc("Wie ernähren sich Pilze?", ["heterotroph, sie nehmen organische Stoffe auf", "autotroph durch Fotosynthese",
   "nur von Sonnenlicht", "nur von Mineralsalzen"], 0,
   "Pilze haben kein Chlorophyll. Sie zersetzen totes Material, leben als Parasiten oder in Symbiose mit Pflanzen.", "Haben Pilze Chloroplasten?")
multi("In welche Gruppen kann man Pilze einteilen?", ["Hutpilze", "Schimmelpilze", "Hefepilze", "Moospilze", "Farnpilze"], [0, 1, 2],
      "Im Unterricht unterscheidet man Hutpilze wie den Champignon, Schimmelpilze wie den Pinselschimmel und Hefepilze wie die Bäckerhefe.",
      "Zwei Begriffe sind erfunden.")
mc("Woraus besteht der eigentliche Pilzkörper eines Hutpilzes, der im Boden wächst?", ["aus einem Geflecht feiner Pilzfäden (Myzel)",
   "aus Wurzeln", "aus dem Hut und dem Stiel", "aus Blättern"], 0,
   "Das Myzel aus feinen Fäden (Hyphen) durchzieht den Boden. Was wir sammeln, ist nur der Fruchtkörper.", "Was wir sammeln, ist nur ein kleiner Teil.")
short("Wie heißen die einzelnen feinen Fäden, aus denen das Pilzgeflecht besteht?", ["Hyphen", "Hyphe", "Pilzfäden"],
      "Viele Hyphen bilden zusammen das Myzel.", "Das Wort beginnt mit H.")
short("Wie nennt man das Pilzgeflecht im Boden?", ["Myzel", "Mycel", "Pilzgeflecht"],
      "Das Myzel kann riesig sein und über viele Jahre wachsen. Daraus wachsen die Fruchtkörper.", "Das Wort beginnt mit M.")
mc("Wozu dient der Fruchtkörper eines Hutpilzes?", ["zur Bildung und Verbreitung von Sporen", "zur Fotosynthese",
   "zur Wasseraufnahme aus dem Boden", "zur Speicherung von Stärke"], 0,
   "An den Lamellen oder Röhren unter dem Hut entstehen Millionen Sporen. Sie werden vom Wind verbreitet.", "Pilze bilden keine Samen.")
tf("Pilze vermehren sich mit Samen.", False,
   "Falsch. Pilze vermehren sich vor allem über Sporen. Samen bilden nur Samenpflanzen.", "Was bildet der Fruchtkörper?")
multi("Welche Merkmale hat eine Hefezelle?", ["Zellkern", "Zellwand", "Mitochondrien", "Vakuole", "Chloroplasten"], [0, 1, 2, 3],
      "Hefezellen sind eukaryotische Zellen mit Zellkern, Zellwand, Mitochondrien und Vakuole. Chloroplasten fehlen, sie sind heterotroph.",
      "Hefen können keine Fotosynthese betreiben.")
mc("Woraus besteht die Zellwand der Pilze hauptsächlich?", ["aus Chitin", "aus Cellulose", "aus Kalk", "aus Knochen"], 0,
   "Pilzzellwände bestehen vor allem aus Chitin, demselben Stoff wie das Außenskelett der Insekten. Pflanzenzellwände bestehen aus Cellulose.",
   "Den Stoff kennst du von Insekten.")
match("Vergleiche die Zellen: Was besitzt welche Zelle zusätzlich?",
      [["Pflanzenzelle", "Zellwand aus Cellulose und Chloroplasten"], ["Hefezelle", "Zellwand aus Chitin, keine Chloroplasten"],
       ["Tierzelle", "keine Zellwand"]],
      "Pilzzellen ähneln in manchen Merkmalen Pflanzenzellen (Zellwand, Vakuole), in anderen Tierzellen (heterotroph, kein Chlorophyll).",
      "Achte auf Zellwand und Chloroplasten.")
mc("Wie vermehren sich Hefezellen meistens?", ["durch Sprossung (Knospung)", "durch Samen", "durch Fruchtkörper",
   "durch Blüten"], 0,
   "Bei der Sprossung bildet die Hefezelle eine Ausstülpung, die sich zu einer Tochterzelle entwickelt und abschnürt.",
   "Eine kleine Knospe wächst aus der Zelle.")
mc("Welches Medikament wurde 1928 von Alexander Fleming aus einem Schimmelpilz entdeckt?", ["Penicillin", "Insulin", "Aspirin",
   "Vitamin C"], 0,
   "Fleming bemerkte, dass um den Pinselschimmel (Penicillium) herum keine Bakterien wuchsen. Daraus entwickelte man das erste Antibiotikum.",
   "Der Pilz heißt Penicillium.")
tf("Verschimmeltes Brot kann man bedenkenlos essen, wenn man den sichtbaren Schimmel abschneidet.", False,
   "Falsch. Das Myzel durchzieht das ganze Brot unsichtbar und kann Giftstoffe bilden. Verschimmeltes Brot gehört in den Müll.",
   "Denk an das Myzel.")
multi("Welche Bedeutung haben Pilze in der Natur und für den Menschen?", ["Sie zersetzen Laub und totes Holz.",
      "Viele leben in Symbiose mit Baumwurzeln (Mykorrhiza).", "Sie werden zur Herstellung von Brot und Antibiotika genutzt.",
      "Sie produzieren den meisten Sauerstoff der Erde."], [0, 1, 2],
      "Pilze sind wichtige Destruenten, Symbiosepartner und Helfer in der Lebensmittel- und Arzneiherstellung. Sauerstoff produzieren sie nicht.",
      "Pilze betreiben keine Fotosynthese.")
short("Wie heißt die Lebensgemeinschaft zwischen Pilzen und Baumwurzeln, von der beide profitieren?", ["Mykorrhiza", "Mycorrhiza"],
      "Der Pilz liefert dem Baum Wasser und Mineralsalze, der Baum gibt dem Pilz Zucker aus der Fotosynthese.",
      "Das Wort bedeutet Pilzwurzel.")
tf("Unbekannte Pilze aus dem Wald sollte man nur essen, wenn eine Fachperson sie sicher bestimmt hat.", True,
   "Richtig. Manche Giftpilze wie der Grüne Knollenblätterpilz sehen essbaren Pilzen ähnlich und sind tödlich giftig.",
   "Es gibt tödliche Verwechslungen.")
mc("Welcher dieser Pilze ist ein gefährlicher Giftpilz?", ["Grüner Knollenblätterpilz", "Zuchtchampignon", "Pfifferling", "Steinpilz"], 0,
   "Der Grüne Knollenblätterpilz verursacht die meisten tödlichen Pilzvergiftungen in Mitteleuropa.", "Er hat eine Knolle am Stiel.")
cloze("Die Zellatmung findet in den ___ statt. Dabei entsteht der Energieträger ___.",
      [["Mitochondrien", "Mitochondrium"], ["ATP", "Adenosintriphosphat"]],
      "Mitochondrien bauen Glucose ab und speichern die Energie im ATP.", "Kraftwerke der Zelle, Energieträger mit drei Buchstaben.")
cloze("Pilze sind ___, weil sie kein Chlorophyll besitzen. Sie verbreiten sich über ___.",
      [["heterotroph"], ["Sporen"]],
      "Ohne Chlorophyll keine Fotosynthese: Pilze sind auf organische Stoffe angewiesen. Sie vermehren sich über Sporen.",
      "Sie brauchen fremde organische Stoffe.")
mc("Eine Hefesuspension wird einmal mit und einmal ohne Sauerstoff gehalten. Wo vermehren sich die Hefen stärker?",
   ["mit Sauerstoff, weil die Zellatmung mehr Energie liefert", "ohne Sauerstoff, weil die Gärung mehr Energie liefert",
    "in beiden Ansätzen genau gleich", "in keinem der Ansätze"], 0,
   "Mit Sauerstoff gewinnen Hefen über die Zellatmung viel mehr ATP und können schneller wachsen.", "Welcher Abbau liefert mehr Energie?")
match("Ordne die Begriffe ihrer Erklärung zu.",
      [["aerob", "mit Sauerstoff"], ["anaerob", "ohne Sauerstoff"], ["heterotroph", "ernährt sich von organischen Stoffen"],
       ["autotroph", "stellt organische Stoffe selbst her"]],
      "Diese Fachbegriffe beschreiben Stoffwechselwege.", "„an“ bedeutet nicht oder ohne.")
order("Ordne die Stoffe nach ihrem Energiegehalt, vom energiereichsten zum energieärmsten.",
      ["Glucose", "Ethanol", "Kohlenstoffdioxid"],
      "Glucose enthält am meisten Energie. Ethanol enthält noch viel Energie (es brennt). CO₂ ist energiearm, es ist vollständig abgebaut.",
      "Was brennt noch, was nicht?")
free("Vergleiche Zellatmung und alkoholische Gärung in drei Punkten.",
     "Zellatmung braucht Sauerstoff, Gärung nicht. Bei der Zellatmung entstehen CO₂ und Wasser, bei der Gärung Ethanol und CO₂. "
     "Die Zellatmung liefert viel mehr nutzbare Energie (ATP), weil die Glucose vollständig abgebaut wird.",
     ["Sauerstoff ja/nein", "Produkte richtig", "Energieausbeute verglichen"])
free("Erkläre, warum man Äpfel in einem kühlen Lager mit wenig Sauerstoff lagert.",
     "Kühle und Sauerstoffmangel verlangsamen die Zellatmung der Äpfel. So bauen sie weniger Zucker ab, verlieren weniger Masse und Geschmack "
     "und bleiben länger frisch.",
     ["Zellatmung genannt", "Wirkung von Temperatur bzw. Sauerstoff", "Folge: weniger Abbau, länger haltbar"])



# ------------------------------------------------------------------ Kl. 9: Umweltfaktoren und Wechselbeziehungen
TOPICS.append({"id": "umweltfaktoren", "name": "Umweltfaktoren und Wechselbeziehungen", "grade": "9"})
topic("umweltfaktoren")
mc("Was sind abiotische Umweltfaktoren?", ["Einflüsse der unbelebten Umwelt wie Licht, Temperatur und Wasser",
   "Einflüsse anderer Lebewesen", "nur Fressfeinde", "nur Krankheitserreger"], 0,
   "Abiotisch bedeutet „nicht lebend“. Dazu gehören Licht, Temperatur, Wasser, Wind, Boden und der pH-Wert.",
   "„a“ bedeutet nicht, „bios“ Leben.")
mc("Was sind biotische Umweltfaktoren?", ["Einflüsse, die von anderen Lebewesen ausgehen", "Temperatur und Licht",
   "der Mineralsalzgehalt des Bodens", "Niederschlag und Wind"], 0,
   "Biotische Faktoren sind zum Beispiel Fressfeinde, Beute, Parasiten, Konkurrenten und Symbiosepartner.", "„bios“ heißt Leben.")
match("Ordne die Umweltfaktoren zu.",
      [["Lichtintensität", "abiotisch"], ["Fressfeind", "biotisch"]],
      "Licht gehört zur unbelebten Umwelt, ein Fressfeind ist ein Lebewesen.", "Ist es ein Lebewesen?")
multi("Welche dieser Faktoren sind abiotisch?", ["Temperatur", "pH-Wert des Bodens", "Niederschlag", "Konkurrenz um Nahrung",
      "Parasiten"], [0, 1, 2],
      "Konkurrenz und Parasiten gehen von Lebewesen aus und sind biotisch.", "Zwei Faktoren hängen mit anderen Lebewesen zusammen.")
multi("Welche dieser Faktoren sind biotisch?", ["Beutetiere", "Bestäuber", "Krankheitserreger", "Windstärke", "Bodenfeuchte"], [0, 1, 2],
      "Windstärke und Bodenfeuchte gehören zur unbelebten Umwelt.", "Was davon lebt?")
mc("Was beschreibt der Toleranzbereich einer Art für einen Umweltfaktor?", ["den Bereich, in dem die Art überleben kann",
   "nur den Wert, bei dem sie am besten gedeiht", "den Bereich, in dem sie sicher stirbt", "die Anzahl ihrer Fressfeinde"], 0,
   "Der Toleranzbereich reicht vom Minimum bis zum Maximum eines Faktors. Außerhalb davon kann die Art nicht überleben.",
   "Zwischen Minimum und Maximum.")
short("Wie heißt der Bereich eines Umweltfaktors, in dem ein Lebewesen am besten gedeiht?", ["Optimum", "das Optimum"],
      "Im Optimum sind Wachstum und Fortpflanzung am besten. Zu den Rändern hin wird es ungünstiger (Pessimum).", "Lateinisch für das Beste.")
order("Ordne die Begriffe einer Toleranzkurve von niedrigen zu hohen Temperaturen.",
      ["Minimum", "Pessimum (kalt)", "Optimum", "Pessimum (warm)", "Maximum"],
      "Zwischen Minimum und Maximum liegt der Toleranzbereich. In der Mitte liegt das Optimum, an den Rändern die Pessima.",
      "Das Optimum liegt in der Mitte.")
mc("Was versteht man unter der ökologischen Potenz einer Art?", ["ihre Fähigkeit, Schwankungen eines Umweltfaktors unter natürlichen Bedingungen (mit Konkurrenz) zu ertragen",
   "die Zahl ihrer Nachkommen", "ihre Körpergröße", "ihre Stärke im Kampf"], 0,
   "Die ökologische Potenz ist der Toleranzbereich unter natürlichen Bedingungen, also auch mit Konkurrenten. Er ist meist kleiner als im Labor.",
   "Es geht um den Bereich in der Natur, nicht im Labor.")
match("Ordne die Fachbegriffe ihrer Bedeutung zu.",
      [["euryök", "großer Toleranzbereich"], ["stenök", "kleiner Toleranzbereich"], ["Zeigerorganismus", "zeigt bestimmte Umweltbedingungen an"]],
      "Stenöke Arten sind gute Zeigerorganismen, weil sie nur unter ganz bestimmten Bedingungen vorkommen.",
      "eury = breit, steno = eng.")
tf("Stenöke Arten eignen sich gut als Zeigerorganismen (Bioindikatoren).", True,
   "Richtig. Weil sie nur einen engen Toleranzbereich haben, zeigt ihr Vorkommen bestimmte Bedingungen an, zum Beispiel sauberes Wasser.",
   "Wer verträgt nur wenig Schwankung?")
mc("Die Brennnessel wächst vor allem auf stickstoffreichen Böden. Wofür ist sie deshalb ein Zeiger?", ["für stickstoffreichen Boden",
   "für sehr trockenen Sandboden", "für salzhaltigen Boden", "für sauren Moorboden"], 0,
   "Brennnesseln wachsen oft an Wegrändern, Misthaufen und gedüngten Flächen. Dort gibt es viel Stickstoff.", "Sie wachsen gern an Misthaufen.")
mc("Welche Aussage über Licht- und Schattenblätter einer Buche ist richtig?", ["Lichtblätter sind dicker und haben ein mehrschichtiges Palisadengewebe.",
   "Schattenblätter sind dicker als Lichtblätter.", "Lichtblätter haben keine Spaltöffnungen.", "Schattenblätter haben kein Chlorophyll."], 0,
   "Lichtblätter an der sonnigen Außenseite der Krone sind kleiner und dicker. Schattenblätter im Inneren sind größer und dünner, um wenig Licht gut auszunutzen.",
   "Viel Licht kann tief ins Blatt eindringen.")
match("Ordne die Merkmale dem Licht- oder Schattenblatt zu.",
      [["mehrschichtiges Palisadengewebe", "Lichtblatt"], ["große, dünne Blattfläche", "Schattenblatt"]],
      "Beide Blatttypen wachsen am selben Baum. Sie zeigen die Angepasstheit an den Faktor Licht.", "Wo braucht das Blatt eine große Fläche?")
tf("Licht- und Schattenblätter können am selben Baum vorkommen.", True,
   "Richtig. Außen in der Krone bilden sich Lichtblätter, innen und unten Schattenblätter. Die Erbinformation ist dieselbe.",
   "Denk an eine große Buchenkrone.")
mc("Warum haben Schattenblätter eine größere Blattfläche als Lichtblätter?", ["Damit sie das wenige Licht möglichst gut einfangen.",
   "Damit sie mehr Wasser verdunsten.", "Damit sie schneller abfallen.", "Weil sie mehr Palisadenschichten haben."], 0,
   "Im Schatten ist Licht knapp. Eine große Fläche fängt mehr davon ein.", "Licht ist im Schatten knapp.")
mc("Welche Angepasstheit zeigt ein Kaktus an trockene Standorte?", ["Blätter zu Dornen umgebildet und Wasserspeicher im Spross",
   "besonders große, dünne Blätter", "keine Wurzeln", "Spaltöffnungen, die immer offen sind"], 0,
   "Dornen verringern die verdunstende Oberfläche. Der dicke Spross speichert Wasser und betreibt Fotosynthese.", "Kakteen müssen Wasser sparen.")
mc("Der Wüstenfuchs (Fennek) hat sehr große Ohren, der Polarfuchs kleine. Welche Erklärung passt?",
   ["Große Ohren geben viel Wärme ab, kleine Ohren verringern den Wärmeverlust.", "Große Ohren schützen vor Sand.",
    "Kleine Ohren hören besser im Schnee.", "Die Ohrgröße hat keine Bedeutung."], 0,
   "Über die gut durchbluteten Ohren gibt der Fennek Wärme ab. Der Polarfuchs verliert mit kleinen Ohren wenig Wärme.",
   "Ohren sind gut durchblutet.")
mc("Was versteht man unter einer Räuber-Beute-Beziehung?", ["Ein Lebewesen frisst ein anderes und beeinflusst so dessen Bestand.",
   "Zwei Arten helfen sich gegenseitig.", "Ein Lebewesen lebt auf einem anderen, ohne es zu töten.", "Zwei Arten konkurrieren um Licht."], 0,
   "Beispiele: Luchs und Schneehase, Marienkäfer und Blattlaus. Die Bestände beider Arten beeinflussen sich gegenseitig.",
   "Denk an Fuchs und Hase.")
mc("Wie verändern sich typischerweise die Bestände von Räuber und Beute im Lauf der Zeit?",
   ["Sie schwanken, wobei die Räuberkurve der Beutekurve zeitlich etwas folgt.", "Beide bleiben immer gleich groß.",
    "Der Räuber nimmt immer zu, die Beute immer ab.", "Die Beute folgt der Räuberkurve mit Verzögerung."], 0,
   "Gibt es viel Beute, vermehren sich die Räuber. Dann nimmt die Beute ab, später auch der Räuber. Die Kurven schwanken phasenverschoben.",
   "Zuerst braucht der Räuber viel Futter.")
order("Ordne die Phasen einer Räuber-Beute-Beziehung.",
      ["Viele Beutetiere sind vorhanden", "Die Räuber finden viel Nahrung und vermehren sich",
       "Die vielen Räuber fressen viele Beutetiere, die Beute nimmt ab", "Die Räuber finden wenig Nahrung und nehmen ab",
       "Die Beute kann sich wieder erholen"],
      "So entsteht ein Kreislauf mit schwankenden Beständen.", "Start: viel Beute.")
tf("In der Natur wird die Zahl der Beutetiere nur durch den Räuber bestimmt.", False,
   "Falsch. Auch Nahrungsangebot, Wetter, Krankheiten und andere Räuber wirken auf den Bestand ein. Das Räuber-Beute-Modell ist eine Vereinfachung.",
   "Modelle vereinfachen.")
mc("Was versteht man unter Symbiose?", ["ein Zusammenleben zweier Arten zum gegenseitigen Vorteil", "ein Lebewesen schadet einem anderen",
   "zwei Arten kämpfen um Nahrung", "ein Räuber frisst seine Beute"], 0,
   "Bei der Symbiose profitieren beide Partner. Beispiele: Flechten, Mykorrhiza, Knöllchenbakterien bei Hülsenfrüchtlern.",
   "„sym“ heißt zusammen.")
match("Ordne jedem Beispiel die Art der Wechselbeziehung zu.",
      [["Flechte aus Pilz und Alge", "Symbiose"], ["Bandwurm im Darm", "Parasitismus"], ["Fuchs frisst Maus", "Räuber-Beute-Beziehung"],
       ["zwei Buchen kämpfen um Licht", "Konkurrenz"]],
      "Symbiose: beide profitieren. Parasitismus: einer profitiert, einer wird geschädigt. Räuber-Beute: einer frisst den anderen. Konkurrenz: beide nutzen dieselbe knappe Ressource.",
      "Wer hat jeweils einen Vorteil?")
mc("Was bekommt der Pilz in einer Flechte von der Alge?", ["organische Stoffe aus der Fotosynthese", "Wasser aus dem Boden",
   "Schutz vor Licht", "Sporen"], 0,
   "Die Alge betreibt Fotosynthese und versorgt den Pilz mit Zucker. Der Pilz gibt Halt, speichert Wasser und schützt vor Austrocknung.",
   "Was kann nur die Alge?")
mc("Welchen Vorteil haben Hülsenfrüchtler wie Erbse oder Klee von den Knöllchenbakterien an ihren Wurzeln?",
   ["Die Bakterien binden Stickstoff aus der Luft und stellen ihn der Pflanze zur Verfügung.", "Die Bakterien betreiben Fotosynthese für die Pflanze.",
    "Die Bakterien schützen die Pflanze vor Frost.", "Die Bakterien verbreiten die Samen."], 0,
   "Knöllchenbakterien können Luftstickstoff binden. Die Pflanze liefert ihnen dafür Zucker. Deshalb wachsen Hülsenfrüchtler auch auf stickstoffarmen Böden.",
   "Es geht um einen wichtigen Mineralstoff.")
mc("Was versteht man unter Parasitismus?", ["Ein Lebewesen lebt auf Kosten eines anderen und schädigt es, meist ohne es sofort zu töten.",
   "Zwei Lebewesen helfen sich gegenseitig.", "Ein Räuber tötet seine Beute sofort.", "Zwei Arten nutzen dieselbe Nahrung."], 0,
   "Der Parasit entzieht seinem Wirt Nährstoffe. Stirbt der Wirt schnell, verliert der Parasit seine Lebensgrundlage.",
   "Der Parasit braucht seinen Wirt lebend.")
match("Ordne die Parasiten zu.",
      [["Zecke", "Ektoparasit (außen am Wirt)"], ["Bandwurm", "Endoparasit (im Wirt)"], ["Mistel", "Halbparasit (betreibt selbst Fotosynthese)"]],
      "Ektoparasiten leben außen, Endoparasiten im Körper. Die Mistel zapft Wasser und Mineralsalze an, betreibt aber selbst Fotosynthese.",
      "ekto = außen, endo = innen.")
short("Wie nennt man das Lebewesen, auf oder in dem ein Parasit lebt?", ["Wirt", "Wirtsorganismus", "der Wirt"],
      "Der Wirt wird vom Parasiten geschädigt. Manche Parasiten wechseln im Lauf ihres Lebens den Wirt.", "Das Wort kennst du auch aus der Gastronomie.")
tf("Die Mistel ist ein Halbparasit: Sie entzieht ihrem Wirtsbaum Wasser und Mineralsalze, betreibt aber selbst Fotosynthese.", True,
   "Richtig. Ihre grünen Blätter enthalten Chlorophyll. Wasser und Mineralsalze holt sie sich aus den Leitungsbahnen des Baumes.",
   "Misteln sind grün.")
mc("Was versteht man unter Konkurrenz?", ["Lebewesen nutzen dieselbe knappe Ressource und behindern sich dabei gegenseitig.",
   "Ein Lebewesen frisst ein anderes.", "Zwei Arten leben zum gegenseitigen Vorteil zusammen.", "Ein Lebewesen lebt in einem anderen."], 0,
   "Konkurrenz entsteht um Nahrung, Licht, Wasser, Nistplätze oder Partner.", "Es geht um knappe Güter.")
match("Ordne die Konkurrenzformen zu.",
      [["intraspezifische Konkurrenz", "zwischen Individuen derselben Art"], ["interspezifische Konkurrenz", "zwischen Individuen verschiedener Arten"]],
      "intra = innerhalb, inter = zwischen.", "intra = innerhalb.")
tf("Zwei Arten mit genau denselben Ansprüchen können auf Dauer nicht im selben Lebensraum nebeneinander bestehen.", True,
   "Richtig. Das ist das Konkurrenzausschlussprinzip. Eine Art wird die andere verdrängen, wenn sie sich nicht in ihren Ansprüchen unterscheiden.",
   "Wer gewinnt den Wettbewerb?")
mc("Wie können Arten mit ähnlichen Ansprüchen trotzdem im selben Lebensraum leben?", ["Sie nutzen verschiedene Nahrung, Zeiten oder Orte.",
   "Sie kämpfen ständig miteinander.", "Sie werden zu einer Art.", "Das ist unmöglich."], 0,
   "Zum Beispiel jagen Mäusebussard am Tag und Waldkauz in der Nacht. So wird Konkurrenz vermieden.", "Denk an Tag und Nacht.")
short("Wie heißt die Gesamtheit aller Ansprüche einer Art an ihre Umwelt, also ihre „Rolle“ im Ökosystem?",
      ["ökologische Nische", "Nische", "oekologische Nische", "die ökologische Nische"],
      "Die ökologische Nische ist kein Ort, sondern die Gesamtheit der Beziehungen einer Art zu ihrer Umwelt.", "Es ist kein Ort, sondern eine Rolle.")
cloze("Licht und Temperatur sind ___ Umweltfaktoren, Fressfeinde und Parasiten sind ___ Umweltfaktoren.",
      [["abiotische", "abiotisch", "Abiotische", "Abiotisch"], ["biotische", "biotisch", "Biotische", "Biotisch"]],
      "Abiotisch: unbelebte Umwelt. Biotisch: Einflüsse anderer Lebewesen.", "a = nicht.", exact=True)
cloze("Im ___ gedeiht ein Lebewesen am besten. Außerhalb des ___ kann es nicht überleben.",
      [["Optimum"], ["Toleranzbereichs", "Toleranzbereiches", "Toleranzbereich"]],
      "Optimum: bester Bereich. Toleranzbereich: Bereich zwischen Minimum und Maximum, in dem Überleben möglich ist.",
      "Das zweite Wort setzt sich aus Toleranz und Bereich zusammen.")
cloze("Bei der ___ haben beide Partner einen Vorteil, beim ___ wird ein Partner geschädigt.",
      [["Symbiose"], ["Parasitismus"]],
      "Symbiose: Vorteil für beide. Parasitismus: Vorteil für den Parasiten, Schaden für den Wirt.", "Denk an Flechten und Zecken.")
mc("Lea misst in einem Bach und findet viele Steinfliegenlarven. Diese sind sehr empfindlich gegenüber Sauerstoffmangel. Was schließt sie?",
   ["Das Wasser ist vermutlich sauber und sauerstoffreich.", "Das Wasser ist stark verschmutzt.", "Im Bach gibt es keine Fische.",
    "Das Wasser ist sehr warm."], 0,
   "Steinfliegenlarven sind Zeigerorganismen für saubere, sauerstoffreiche Fließgewässer.", "Was brauchen empfindliche Arten?")
mc("Eine Toleranzkurve für die Temperatur einer Forellenart ist sehr schmal. Wie bezeichnet man diese Art in Bezug auf die Temperatur?",
   ["stenök", "euryök", "autotroph", "heterotroph"], 0,
   "Eine schmale Kurve bedeutet einen kleinen Toleranzbereich. Solche Arten heißen stenök.", "steno = eng.")
tf("Die Ansprüche einer Art an einen Umweltfaktor kann man in einem Diagramm als Toleranzkurve darstellen.", True,
   "Richtig. Auf der x-Achse steht der Umweltfaktor, auf der y-Achse zum Beispiel die Aktivität oder Wachstumsrate.",
   "Was steht auf den Achsen?")
mc("Welche Beziehung besteht zwischen Biene und Apfelbaum?", ["Symbiose: Die Biene bekommt Nektar, der Baum wird bestäubt.",
   "Parasitismus: Die Biene schädigt den Baum.", "Konkurrenz um Licht", "Räuber-Beute-Beziehung"], 0,
   "Beide profitieren. Diese Form der Symbiose nennt man auch Bestäubungssymbiose.", "Wer hat welchen Vorteil?")
multi("Welche Beispiele zeigen eine Angepasstheit an Kälte?", ["dickes Fell und Fettschicht beim Eisbären", "kleine Ohren beim Polarfuchs",
      "Winterschlaf beim Igel", "große Ohren beim Fennek"], [0, 1, 2],
      "Dickes Fell, kleine Körperanhänge und Winterschlaf helfen in der Kälte. Große Ohren helfen in der Hitze, Wärme abzugeben.",
      "Ein Beispiel stammt aus der Wüste.")
tf("Der Kuckuck legt seine Eier in fremde Nester und lässt die Jungen von anderen Vögeln aufziehen. Man nennt das Brutparasitismus.", True,
   "Richtig. Die Wirtsvögel investieren ihre Energie in den Kuckuck statt in eigene Junge und werden so geschädigt.",
   "Wer hat den Schaden?")
mc("Marienkäfer fressen Blattläuse. Was passiert vermutlich, wenn in einem Garten alle Marienkäfer verschwinden?",
   ["Die Blattläuse vermehren sich stark.", "Die Blattläuse sterben aus.", "Die Pflanzen wachsen besser.", "Nichts ändert sich."], 0,
   "Fällt der Räuber weg, fehlt die Regulation. Deshalb setzt man Marienkäfer auch zur biologischen Schädlingsbekämpfung ein.",
   "Der Räuber fehlt.")
match("Ordne zu: Welcher Faktor ist hier wohl der begrenzende?",
      [["Pflanzen am Waldboden im Sommer", "Licht"], ["Kakteen in der Wüste", "Wasser"], ["Pflanzen im Hochgebirge", "Temperatur"]],
      "Der Faktor, der am weitesten vom Optimum entfernt ist, begrenzt das Wachstum am stärksten.", "Was ist jeweils knapp?")
mc("Welche Aussage über Zecken als Parasiten ist richtig?", ["Sie saugen Blut und können Krankheitserreger wie Borrelien übertragen.",
   "Sie betreiben Fotosynthese.", "Sie leben im Darm des Wirtes.", "Sie nützen dem Wirt."], 0,
   "Zecken sind Ektoparasiten. Sie können Borreliose und FSME übertragen. Nach Waldspaziergängen sollte man sich absuchen.",
   "Zecken sitzen außen auf der Haut.")
free("Erkläre am Beispiel von Luchs und Schneehase, warum die Bestandskurven von Räuber und Beute schwanken.",
     "Gibt es viele Schneehasen, finden die Luchse viel Nahrung und bekommen mehr Junge. Die vielen Luchse fressen viele Hasen, deshalb nimmt "
     "der Hasenbestand ab. Danach finden die Luchse weniger Nahrung, ihr Bestand sinkt. Nun können sich die Hasen wieder vermehren. "
     "Die Räuberkurve folgt der Beutekurve zeitlich verzögert.",
     ["Zusammenhang Nahrungsangebot und Vermehrung der Räuber", "Rückgang der Beute durch Räuber", "zeitliche Verzögerung genannt"])
free("Erläutere den Unterschied zwischen Symbiose und Parasitismus an je einem Beispiel.",
     "Bei der Symbiose haben beide Partner einen Vorteil, zum Beispiel bei der Flechte: Die Alge liefert Zucker, der Pilz Wasser und Schutz. "
     "Beim Parasitismus hat nur der Parasit einen Vorteil, der Wirt wird geschädigt, zum Beispiel saugt die Zecke Blut beim Menschen.",
     ["Symbiose richtig erklärt mit Beispiel", "Parasitismus richtig erklärt mit Beispiel"])



# ------------------------------------------------------------------ Kl. 9: Ökosystem
TOPICS.append({"id": "oekosystem", "name": "Ökosysteme, Stoffkreislauf und Nachhaltigkeit", "grade": "9"})
topic("oekosystem")
mc("Wie ist ein Ökosystem definiert?", ["als Einheit aus Biotop und Biozönose", "als Gesamtheit aller Pflanzen eines Waldes",
   "als Lebensraum ohne Lebewesen", "als Gruppe von Tieren einer Art"], 0,
   "Ein Ökosystem besteht aus dem Lebensraum (Biotop) und der Lebensgemeinschaft (Biozönose) mit all ihren Wechselbeziehungen.",
   "Es sind zwei Fachbegriffe, die mit „Bio“ beginnen.")
match("Ordne die ökologischen Begriffe ihrer Bedeutung zu.",
      [["Biotop", "Lebensraum mit seinen abiotischen Faktoren"], ["Biozönose", "Lebensgemeinschaft aller Organismen"],
       ["Population", "alle Individuen einer Art in einem Gebiet"], ["Ökosystem", "Biotop und Biozönose mit ihren Wechselwirkungen"]],
      "Diese Begriffe bauen aufeinander auf: Mehrere Populationen bilden eine Biozönose, Biozönose und Biotop ein Ökosystem.",
      "„zönose“ bedeutet Gemeinschaft.")
short("Wie nennt man alle Individuen einer Art, die zur gleichen Zeit im selben Gebiet leben und sich miteinander fortpflanzen können?",
      ["Population", "die Population"],
      "Zum Beispiel alle Rehe eines Waldgebietes bilden eine Population.", "Das Wort kennst du auch aus der Geografie (Bevölkerung).")
tf("Ein Ökosystem ist ein offenes System, weil es Energie und Stoffe mit seiner Umgebung austauscht.", True,
   "Richtig. Sonnenlicht kommt hinein, Wärme geht hinaus. Auch Wasser, Gase und Lebewesen wandern ein und aus.",
   "Kommt das Sonnenlicht von innen oder außen?")
order("Ordne die Schichten eines Laubwaldes von oben nach unten.",
      ["Baumschicht", "Strauchschicht", "Krautschicht", "Moosschicht", "Wurzelschicht"],
      "Die Stockwerke eines Waldes heißen Schichtung. Sie zeigt die räumliche Struktur des Ökosystems.",
      "Ganz unten ist der Boden.")
mc("Warum blühen viele Frühblüher wie Buschwindröschen und Scharbockskraut im Laubwald schon im März und April?",
   ["Vor dem Laubaustrieb der Bäume erreicht noch viel Licht den Waldboden.", "Im Frühjahr gibt es die meisten Bestäuber im Wald.",
    "Im Sommer ist es im Wald zu kalt.", "Die Bäume geben ihnen im Frühjahr Zucker ab."], 0,
   "Sobald die Bäume Blätter haben, wird es am Boden dunkel. Frühblüher nutzen das Licht vorher und speichern Stoffe in Zwiebeln, Knollen oder Wurzelstöcken.",
   "Was fehlt den Bäumen im März noch?")
short("Wie nennt man die jahreszeitliche Abfolge von unterschiedlichen Erscheinungsbildern eines Ökosystems, z. B. Frühjahrsblüher im Wald?",
      ["Aspektfolge", "Aspektwechsel", "Aspekte"],
      "Die Aspektfolge zeigt die zeitliche Struktur eines Ökosystems: Frühjahrsaspekt, Sommeraspekt, Herbstaspekt und Winteraspekt.",
      "Ein Fachwort mit „Aspekt“.")
match("Ordne die Lebewesen ihrer Rolle im Ökosystem zu.",
      [["Buche", "Produzent"], ["Reh", "Konsument 1. Ordnung (Pflanzenfresser)"], ["Luchs", "Konsument 2. Ordnung (Fleischfresser)"],
       ["Regenwurm", "Destruent (Zersetzer)"]],
      "Produzenten bauen organische Stoffe auf, Konsumenten fressen andere Lebewesen, Destruenten zersetzen tote organische Substanz.",
      "Wer betreibt Fotosynthese, wer frisst Pflanzen, wer frisst Tiere?")
mc("Welche Lebewesen sind in einem Ökosystem die Produzenten?", ["grüne Pflanzen und Algen", "Pflanzenfresser", "Fleischfresser",
   "Bakterien und Pilze, die Laub zersetzen"], 0,
   "Produzenten stellen durch Fotosynthese organische Stoffe her. Sie sind die Grundlage aller Nahrungsketten.", "Wer betreibt Fotosynthese?")
mc("Welche Aufgabe haben Destruenten im Ökosystem?", ["Sie zersetzen abgestorbene Lebewesen zu Mineralsalzen, CO₂ und Wasser.",
   "Sie betreiben Fotosynthese.", "Sie fressen lebende Pflanzen.", "Sie bestäuben Blüten."], 0,
   "Destruenten wie Bakterien und Pilze schließen den Stoffkreislauf: Die Mineralsalze stehen den Pflanzen wieder zur Verfügung.",
   "„destruere“ heißt zerstören, abbauen.")
order("Bilde eine Nahrungskette im Wald.", ["Eichenblatt", "Raupe", "Kohlmeise", "Sperber"],
      "Am Anfang einer Nahrungskette steht immer ein Produzent. Pfeile zeigen in Richtung „wird gefressen von“.",
      "Ein Produzent steht am Anfang.")
order("Ordne die Glieder einer Nahrungskette im See.", ["Alge", "Wasserfloh", "Stichling", "Hecht"],
      "Algen sind die Produzenten im See, Wasserflöhe filtern sie, Stichlinge fressen Wasserflöhe, der Hecht frisst Stichlinge.",
      "Im Wasser sind kleine Algen die Produzenten.")
mc("Warum spricht man oft von einem Nahrungsnetz statt von einer Nahrungskette?", ["Die meisten Tiere fressen mehrere Arten und werden von mehreren Arten gefressen.",
   "Weil Spinnen Netze bauen.", "Weil Nahrungsketten nur im Wasser vorkommen.", "Weil es keine Produzenten gibt."], 0,
   "Nahrungsketten sind vereinfacht. In der Natur sind sie vielfach miteinander verknüpft.", "Ein Fuchs frisst nicht nur Mäuse.")
mc("Wie viel der Energie einer Nahrungsstufe gelangt ungefähr in die nächste Stufe?", ["etwa 10 %", "etwa 90 %", "genau 50 %",
   "100 %"], 0,
   "Der größte Teil der Energie wird für Lebensvorgänge verbraucht und als Wärme abgegeben. Nur etwa ein Zehntel steht der nächsten Stufe zur Verfügung.",
   "Es ist viel weniger als die Hälfte.")
short("Von 10 000 kJ Energie in Pflanzen gelangen etwa 10 % in die Pflanzenfresser. Wie viel kJ erreichen davon wiederum die Fleischfresser (Konsumenten 2. Ordnung)?",
      ["100", "100 kJ"],
      "10 000 kJ · 0,1 = 1000 kJ bei den Pflanzenfressern. 1000 kJ · 0,1 = 100 kJ bei den Fleischfressern.",
      "Zweimal ein Zehntel nehmen.")
tf("Energie wird in einem Ökosystem im Kreislauf immer wieder verwendet.", False,
   "Falsch. Stoffe werden im Kreislauf wiederverwertet, Energie dagegen fließt durch das Ökosystem und geht als Wärme verloren. Man spricht von Energiefluss.",
   "Was geht als Wärme verloren?")
tf("Stoffe wie Kohlenstoff und Stickstoff werden in einem Ökosystem im Kreislauf immer wieder genutzt.", True,
   "Richtig. Produzenten bauen sie ein, Konsumenten nehmen sie auf, Destruenten setzen sie wieder frei.", "Destruenten schließen den Kreis.")
mc("Warum gibt es in einem Ökosystem viel weniger Greifvögel als Mäuse?", ["Weil auf jeder Nahrungsstufe viel Energie verloren geht.",
   "Weil Greifvögel sich nicht fortpflanzen.", "Weil Mäuse Fotosynthese betreiben.", "Weil Greifvögel Pflanzen fressen."], 0,
   "Auf höheren Nahrungsstufen steht nur wenig Energie zur Verfügung. Deshalb können dort nur wenige Individuen leben.",
   "Denk an die Energiepyramide.")
order("Ordne den Kohlenstoffkreislauf in einem Wald.",
      ["CO₂ in der Luft", "Fotosynthese der Bäume baut Glucose auf", "Rehe fressen Blätter", "Rehe atmen CO₂ aus oder sterben",
       "Destruenten zersetzen tote Reste und setzen CO₂ frei"],
      "Kohlenstoff wird von Produzenten gebunden, über Nahrungsketten weitergegeben und durch Atmung und Zersetzung wieder als CO₂ frei.",
      "Start ist die Luft.")
multi("Welche Vorgänge setzen Kohlenstoffdioxid in die Luft frei?", ["Zellatmung", "Zersetzung durch Destruenten",
      "Verbrennung von Holz, Kohle und Erdöl", "Fotosynthese"], [0, 1, 2],
      "Fotosynthese nimmt CO₂ auf. Atmung, Zersetzung und Verbrennung setzen es frei.", "Ein Vorgang bindet CO₂.")
mc("Was versteht man unter der Selbstregulation eines Ökosystems?", ["Es kann Störungen in gewissen Grenzen ausgleichen und bleibt relativ stabil.",
   "Es verändert sich nie.", "Es braucht ständig Eingriffe des Menschen.", "Es besteht nur aus einer Art."], 0,
   "Zum Beispiel regulieren Räuber die Beute und umgekehrt. Die Stabilität ist aber nur relativ: Starke Störungen können das Gleichgewicht zerstören.",
   "Es reguliert sich selbst.")
tf("Ein artenreiches Ökosystem ist in der Regel stabiler als ein artenarmes.", True,
   "Richtig. Fällt eine Art aus, können andere ihre Rolle übernehmen. Das Nahrungsnetz ist vielfältiger verknüpft.",
   "Denk an ein Netz mit vielen Knoten.")
mc("Warum ist eine Fichten-Monokultur anfälliger für Schädlinge wie den Borkenkäfer als ein Mischwald?",
   ["Der Schädling findet überall seine Nahrung und es fehlen viele natürliche Gegenspieler.", "Fichten wachsen zu langsam.",
    "In Monokulturen gibt es mehr Spechte.", "Monokulturen haben eine höhere Artenvielfalt."], 0,
   "In einer Monokultur ist die Struktur- und Artenvielfalt gering. Ein Schädling kann sich ungehindert ausbreiten. Außerdem leiden Fichten bei Trockenheit stark.",
   "Was frisst der Borkenkäfer und wo findet er es?")
mc("Was ist eine Monokultur?", ["großflächiger Anbau nur einer Pflanzenart", "Anbau vieler Pflanzenarten gemischt",
   "ein natürlicher Urwald", "ein Gartenteich"], 0,
   "Monokulturen erleichtern Ernte und Bewirtschaftung, sind aber artenarm und anfällig.", "„mono“ heißt eins.")
mc("Was versteht man unter Renaturierung?", ["die Rückführung eines vom Menschen veränderten Lebensraums in einen naturnahen Zustand",
   "das Bebauen eines Flussufers", "das Fällen eines Waldes", "das Begradigen eines Baches"], 0,
   "Zum Beispiel werden begradigte Bäche wieder in Kurven gelegt und Ufer bepflanzt. So entstehen neue Lebensräume und die Artenvielfalt steigt.",
   "„Natur“ steckt im Wort.")
tf("Wird ein begradigter Bach renaturiert, nimmt meist die Struktur- und Artenvielfalt zu.", True,
   "Richtig. Kurven, unterschiedliche Strömungen, Kiesbänke und Ufergehölze schaffen viele neue Kleinlebensräume.",
   "Mehr unterschiedliche Strukturen bedeuten …")
mc("Was bedeutet das Prinzip der ökologischen Nachhaltigkeit?", ["Man nutzt natürliche Ressourcen nur so stark, wie sie sich erneuern können.",
   "Man nutzt so viel wie möglich, solange es noch geht.", "Man verzichtet völlig auf jede Nutzung der Natur.", "Man baut nur Monokulturen an."], 0,
   "Nachhaltig ist eine Nutzung, die auch künftigen Generationen intakte Ökosysteme und Ressourcen lässt.", "Denk an künftige Generationen.")
mc("Aus welchem Bereich stammt der Begriff „Nachhaltigkeit“ ursprünglich?", ["aus der Forstwirtschaft", "aus der Raumfahrt",
   "aus der Medizin", "aus dem Fußball"], 0,
   "Hans Carl von Carlowitz forderte 1713, nur so viel Holz zu schlagen, wie nachwachsen kann.", "Es ging um Holz.")
match("Vergleiche einen naturnahen Mischwald mit einer Fichten-Monokultur.",
      [["naturnaher Mischwald", "hohe Artenvielfalt, stabiler, geringerer kurzfristiger Holzertrag"],
       ["Fichten-Monokultur", "geringe Artenvielfalt, anfälliger, schneller und einfacher Holzertrag"]],
      "Ökonomisch bringt die Monokultur oft schnellen Gewinn, ökologisch ist der Mischwald stabiler und wertvoller.",
      "Ökologie und Ökonomie gegeneinander abwägen.")
multi("Welche Maßnahmen tragen zu einer nachhaltigen Landwirtschaft bei?", ["Fruchtwechsel statt jedes Jahr dieselbe Pflanze",
      "Hecken und Blühstreifen am Feldrand", "bedarfsgerechte Düngung", "möglichst große Felder ohne Randstreifen",
      "regelmäßiges Pflügen von Feuchtwiesen"], [0, 1, 2],
      "Fruchtwechsel, Strukturelemente und angepasste Düngung schonen Boden und Artenvielfalt.", "Was fördert die Vielfalt?")
mc("Was kann passieren, wenn zu viel Dünger von Feldern in einen See gelangt?", ["Algen vermehren sich stark, später fehlt Sauerstoff im Wasser.",
   "Das Wasser wird klarer.", "Die Fische wachsen schneller und gesünder.", "Der See trocknet aus."], 0,
   "Das nennt man Eutrophierung. Sterben die vielen Algen ab, verbrauchen Destruenten bei der Zersetzung viel Sauerstoff. Fische können ersticken.",
   "Dünger lässt auch Algen wachsen.")
short("Wie nennt man die Überdüngung eines Gewässers mit Mineralsalzen?", ["Eutrophierung", "Eutrophie"],
      "Bei der Eutrophierung gelangen zu viele Nährstoffe wie Nitrat und Phosphat ins Wasser.", "Das Wort beginnt mit Eu.")
cloze("Pflanzen sind ___, Tiere sind ___ und Bakterien und Pilze, die tote Stoffe abbauen, sind ___.",
      [["Produzenten"], ["Konsumenten"], ["Destruenten", "Zersetzer"]],
      "Produzenten, Konsumenten und Destruenten bilden zusammen den Stoffkreislauf eines Ökosystems.", "Erzeuger, Verbraucher, Zersetzer.")
cloze("Ein Ökosystem besteht aus dem Lebensraum, dem ___, und der Lebensgemeinschaft, der ___.",
      [["Biotop"], ["Biozönose", "Biocoenose", "Biozoenose"]],
      "Biotop und Biozönose bilden zusammen das Ökosystem.", "Beide Wörter beginnen mit „Bio“.")
cloze("Stoffe bewegen sich im Ökosystem im ___, Energie dagegen bildet einen ___.",
      [["Kreislauf", "Stoffkreislauf"], ["Energiefluss", "Fluss"]],
      "Stoffe werden wiederverwertet, Energie geht als Wärme verloren und muss ständig durch Sonnenlicht nachgeliefert werden.",
      "Kreis oder Fluss?")
mc("Woher stammt letztlich die Energie für fast alle Ökosysteme der Erde?", ["von der Sonne", "aus dem Erdinneren",
   "von den Destruenten", "aus dem Wind"], 0,
   "Produzenten wandeln Sonnenlicht in chemische Energie um. Davon leben alle weiteren Nahrungsstufen.", "Was nutzen die Produzenten?")
tf("Ohne Destruenten würden sich tote Pflanzen und Tiere anhäufen und den Pflanzen würden Mineralsalze fehlen.", True,
   "Richtig. Destruenten machen aus toter Biomasse wieder Mineralsalze, die Pflanzen aufnehmen können.", "Wer recycelt im Wald?")
mc("In einem Wald werden alle Füchse bejagt. Was ist eine mögliche Folge?", ["Die Zahl der Mäuse und Kaninchen kann stark zunehmen.",
   "Die Bäume wachsen schneller.", "Es gibt weniger Mäuse.", "Es gibt keine Folgen."], 0,
   "Füchse regulieren ihre Beutetiere. Fehlen sie, kann sich die Beute stark vermehren und zum Beispiel junge Bäume schädigen.",
   "Der Räuber fehlt.")
multi("Welche Bestandteile gehören zum Biotop eines Teiches?", ["Wassertemperatur", "Sauerstoffgehalt des Wassers", "Bodenschlamm",
      "Teichfrösche", "Seerosen"], [0, 1, 2],
      "Zum Biotop gehören die unbelebten Bestandteile. Frösche und Seerosen gehören zur Biozönose.", "Biotop = unbelebte Umwelt.")
mc("Was ist eine Nahrungspyramide?", ["eine Darstellung, die zeigt, wie Biomasse oder Energie von Stufe zu Stufe abnehmen",
   "eine Pyramide aus Lebensmitteln im Supermarkt", "eine Liste aller Tiere im Wald", "die Rangordnung in einem Wolfsrudel"], 0,
   "Die breite Basis bilden die Produzenten, die Spitze die Endkonsumenten. Jede Stufe ist deutlich kleiner als die darunter.",
   "Unten breit, oben schmal.")
mc("Warum ist es aus Sicht des Energieflusses effizienter, Getreide direkt zu essen, als es an Rinder zu verfüttern und Fleisch zu essen?",
   ["Bei jeder zusätzlichen Nahrungsstufe geht ein Großteil der Energie verloren.", "Rinder erzeugen Energie aus dem Nichts.",
    "Getreide enthält keine Energie.", "Fleisch enthält mehr Energie als das Futter."], 0,
   "Das Rind verbraucht den größten Teil der Futterenergie selbst. Nur etwa ein Zehntel steckt im Fleisch.", "Denk an die 10-%-Regel.")
tf("Ein Acker ist ein Ökosystem, das ohne ständige Eingriffe des Menschen auf Dauer so nicht bestehen bleiben würde.", True,
   "Richtig. Ohne Pflügen, Säen und Düngen würden sich andere Pflanzen ansiedeln, und langfristig entstünde bei uns meist ein Wald.",
   "Was passiert mit einem Feld, das niemand mehr bewirtschaftet?")
match("Ordne die Begriffe den Schichten eines Waldes zu.",
      [["Rotbuche", "Baumschicht"], ["Haselstrauch", "Strauchschicht"], ["Buschwindröschen", "Krautschicht"], ["Widertonmoos", "Moosschicht"]],
      "Jede Schicht hat eigene Bedingungen für Licht, Temperatur und Feuchtigkeit und eigene typische Arten.", "Wie hoch wird die Pflanze?")
order("Ordne die Stufen einer Nahrungspyramide von unten nach oben.",
      ["Produzenten", "Konsumenten 1. Ordnung", "Konsumenten 2. Ordnung", "Endkonsumenten"],
      "Unten stehen die Produzenten mit der größten Biomasse, oben die wenigen Endkonsumenten.", "Unten ist die Basis.")
free("Vergleiche einen naturnahen Laubmischwald und eine Fichten-Monokultur unter ökologischen und ökonomischen Gesichtspunkten.",
     "Ökologisch ist der Mischwald artenreicher, besser strukturiert und stabiler gegenüber Schädlingen, Stürmen und Trockenheit. Die Monokultur "
     "ist artenarm und anfällig. Ökonomisch liefert die Fichten-Monokultur schnell viel einheitliches Holz und ist leicht zu bewirtschaften. "
     "Langfristig können Schäden durch Borkenkäfer oder Sturm aber hohe Kosten verursachen.",
     ["ökologische Unterschiede (Artenvielfalt, Stabilität)", "ökonomische Unterschiede (Ertrag, Bewirtschaftung)", "abwägendes Fazit"])
free("Erkläre, warum Destruenten für den Stoffkreislauf in einem Ökosystem unverzichtbar sind.",
     "Destruenten wie Bakterien und Pilze zersetzen abgestorbene Pflanzen und Tiere sowie Ausscheidungen zu Mineralsalzen, Wasser und CO₂. "
     "Diese Stoffe können Produzenten wieder aufnehmen. Ohne Destruenten würde der Kreislauf unterbrochen, tote Biomasse würde sich anhäufen "
     "und den Pflanzen würden Mineralsalze fehlen.",
     ["Zersetzung toter Biomasse", "Rückführung von Mineralsalzen zu den Produzenten", "Folgen ohne Destruenten"])


more("oekosystem")
mc("Ein Teich wird von Jahr zu Jahr flacher und verlandet allmählich. Wie nennt man eine solche gerichtete Veränderung eines Ökosystems über lange Zeit?",
   ["Sukzession", "Aspektfolge", "Konkurrenz", "Schichtung"], 0,
   "Bei der Sukzession lösen sich Lebensgemeinschaften nacheinander ab, zum Beispiel vom Teich über Sumpf und Bruchwald bis zum Wald.",
   "Die Aspektfolge wiederholt sich jedes Jahr, diese Veränderung nicht.")
tf("Ein abgestorbener Baumstamm im Wald ist ein wertvoller Lebensraum für Pilze, Käfer und Spechte.", True,
   "Richtig. Totholz ist Nahrung und Wohnraum für viele Arten. In naturnahen Wäldern lässt man es deshalb liegen oder stehen.",
   "Denk an Destruenten und Höhlenbrüter.")
match("Ordne jedem Lebewesen im See seine Rolle zu.",
      [["Seerose", "Produzent"], ["Wasserschnecke, die Algen abweidet", "Konsument 1. Ordnung"],
       ["Hecht", "Endkonsument"], ["Bakterien im Bodenschlamm", "Destruent"]],
      "Auch im See gibt es Produzenten, Konsumenten und Destruenten. Der Hecht steht an der Spitze der Nahrungskette.",
      "Wer betreibt Fotosynthese, wer zersetzt?")



# ------------------------------------------------------------------ Kl. 10: DNA, Chromosomen, Mitose und Meiose
TOPICS.append({"id": "dna_zellteilung", "name": "DNA, Chromosomen, Mitose und Meiose", "grade": "10"})
topic("dna_zellteilung")
mc("Wo liegt bei Eukaryoten der größte Teil der Erbinformation?", ["im Zellkern", "in der Zellmembran", "in der Vakuole",
   "in den Ribosomen"], 0,
   "Bei Eukaryoten (Pflanzen, Tiere, Pilze) liegt die DNA vor allem im Zellkern. Ein kleiner Teil befindet sich auch in Mitochondrien und Chloroplasten.",
   "Eukaryoten haben einen echten Kern.")
short("Wofür steht die Abkürzung DNA?", ["Desoxyribonukleinsäure", "Desoxyribonucleinsäure", "deoxyribonucleic acid"],
      "DNA kommt vom englischen deoxyribonucleic acid, auf Deutsch Desoxyribonukleinsäure (früher auch DNS).",
      "Der Zucker heißt Desoxyribose.")
mc("Aus welchen drei Bestandteilen ist ein DNA-Nukleotid aufgebaut?", ["Phosphat, Desoxyribose und eine organische Base",
   "Aminosäure, Glucose und Phosphat", "Ribose, Fett und Base", "Protein, Zucker und Wasser"], 0,
   "Jedes Nukleotid besteht aus einem Phosphatrest, dem Zucker Desoxyribose und einer der vier Basen A, T, G oder C.",
   "Ein Zucker, eine Säuregruppe, eine Base.")
multi("Welche vier Basen kommen in der DNA vor?", ["Adenin", "Thymin", "Guanin", "Cytosin", "Uracil"], [0, 1, 2, 3],
      "Die DNA enthält A, T, G und C. Uracil kommt stattdessen in der RNA vor.", "Eine Base gibt es nur in der RNA.")
match("Ordne jeder Base ihren komplementären Partner in der DNA zu.",
      [["Adenin", "Thymin"], ["Guanin", "Cytosin"], ["Thymin", "Adenin"], ["Cytosin", "Guanin"]],
      "In der DNA paaren sich immer A mit T und G mit C. Das nennt man komplementäre Basenpaarung.", "A–T und G–C.")
short("Ein DNA-Strang hat die Basenfolge ATGCCA. Wie lautet die Basenfolge des komplementären Strangs?", ["TACGGT", "tacggt"],
      "A paart mit T, T mit A, G mit C, C mit G: ATGCCA → TACGGT.", "Ersetze A durch T, G durch C und umgekehrt.", exact=True)
short("Ergänze den komplementären DNA-Strang zu GGATTC.", ["CCTAAG", "cctaag"],
      "G→C, G→C, A→T, T→A, T→A, C→G ergibt CCTAAG.", "Ersetze A durch T, G durch C und umgekehrt.", exact=True)
mc("Welche Struktur hat das DNA-Molekül?", ["Doppelhelix", "Einzelstrang in Ringform", "Kugel", "gerade Kette ohne Windung"], 0,
   "Zwei Stränge winden sich schraubenförmig umeinander, wie eine verdrehte Strickleiter. Die Sprossen sind die Basenpaare.",
   "Denk an eine verdrehte Strickleiter.")
mc("Wer veröffentlichte 1953 das Doppelhelix-Modell der DNA, unter anderem gestützt auf Röntgenaufnahmen von Rosalind Franklin?",
   ["James Watson und Francis Crick", "Gregor Mendel und Charles Darwin", "Robert Hooke und Louis Pasteur", "Griffith und Avery"], 0,
   "Watson und Crick entwickelten das Modell. Wichtige Daten lieferten die Röntgenbeugungsbilder von Rosalind Franklin und Maurice Wilkins.",
   "Zwei Forscher aus Cambridge.")
mc("Was zeigte Frederick Griffith 1928 mit Experimenten an Pneumokokken und Mäusen?", ["Ein Erbfaktor aus abgetöteten Bakterien kann harmlose Bakterien gefährlich machen.",
   "DNA ist eine Doppelhelix.", "Viren bestehen aus Proteinen.", "Mäuse sind gegen Bakterien immun."], 0,
   "Hitzegetötete gefährliche S-Bakterien zusammen mit lebenden harmlosen R-Bakterien töteten die Mäuse. Etwas wurde übertragen: Transformation.",
   "Es ging um die Übertragung eines Merkmals.")
mc("Was wiesen Oswald Avery und seine Kollegen 1944 nach?", ["Die DNA ist der Stoff, der bei der Transformation die Erbinformation überträgt.",
   "Proteine sind die Träger der Erbinformation.", "Bakterien haben einen Zellkern.", "Erbinformation liegt in der Zellmembran."], 0,
   "Avery zerstörte nacheinander Proteine, RNA und DNA. Nur wenn die DNA zerstört war, fand keine Transformation statt.",
   "Er knüpfte an Griffith an.")
mc("Welcher Ansatz in Griffiths Experiment lieferte das überraschende Ergebnis, dass die Maus starb?",
   ["hitzegetötete S-Bakterien zusammen mit lebenden R-Bakterien", "nur hitzegetötete S-Bakterien", "nur lebende R-Bakterien",
    "eine Kochsalzlösung ohne Bakterien"], 0,
   "Weder tote S-Bakterien noch lebende R-Bakterien allein waren tödlich. Zusammen schon: Ein Erbfaktor aus den toten S-Bakterien hatte die R-Bakterien umgewandelt (Transformation).",
   "Es war eine Kombination aus zwei harmlosen Ansätzen.")
match("Vergleiche DNA und RNA.",
      [["Zucker der DNA", "Desoxyribose"], ["Zucker der RNA", "Ribose"], ["Base nur in der DNA", "Thymin"], ["Base nur in der RNA", "Uracil"]],
      "RNA ist meist einzelsträngig, enthält Ribose und statt Thymin die Base Uracil.", "U ersetzt T.")
tf("RNA ist in der Regel einzelsträngig.", True,
   "Richtig. DNA ist doppelsträngig, RNA meist einzelsträngig. Beispiele sind die mRNA und die tRNA.", "DNA ist die Doppelhelix.")
mc("Was ist Chromatin?", ["die DNA zusammen mit Proteinen im Zellkern", "ein Farbstoff in Blättern", "ein Teil der Zellmembran",
   "eine Form der RNA"], 0,
   "Im Zellkern ist die DNA um Proteine gewickelt. Zwischen den Teilungen liegt sie aufgelockert vor (Arbeitsform), bei der Teilung stark verdichtet (Transportform).",
   "Es lässt sich gut anfärben.")
match("Ordne die Zustandsformen des Chromatins zu.",
      [["Arbeitsform", "aufgelockert, Gene können abgelesen werden"], ["Transportform", "stark verdichtet, im Mikroskop als Chromosomen sichtbar"]],
      "Während der Interphase ist das Chromatin entspiralisiert. Für die Teilung wird es stark kondensiert, damit es sicher verteilt werden kann.",
      "Wann sieht man Chromosomen?")
mc("Wie viele Chromosomen hat eine normale Körperzelle des Menschen?", ["46", "23", "48", "92"], 0,
   "Menschliche Körperzellen enthalten 46 Chromosomen: 22 Paare Autosomen und ein Paar Gonosomen (XX oder XY).", "23 Paare.")
mc("Wie viele Chromosomen enthält eine menschliche Ei- oder Spermienzelle?", ["23", "46", "22", "92"], 0,
   "Keimzellen sind haploid. Bei der Befruchtung entsteht wieder ein diploider Chromosomensatz mit 46 Chromosomen.",
   "Halb so viele wie in einer Körperzelle.")
match("Ordne die Begriffe zum Chromosomensatz zu.",
      [["diploid", "zwei Chromosomensätze (2n)"], ["haploid", "ein Chromosomensatz (n)"], ["Autosomen", "Chromosomen, die nicht das Geschlecht bestimmen"],
       ["Gonosomen", "Geschlechtschromosomen X und Y"]],
      "Körperzellen des Menschen sind diploid (2n = 46), Keimzellen haploid (n = 23).", "di = zwei.")
short("Wie heißt die geordnete Darstellung aller Chromosomen einer Zelle nach Größe und Form?", ["Karyogramm", "Karyotyp"],
      "Im Karyogramm werden die Chromosomen paarweise geordnet. So lassen sich zum Beispiel Trisomien erkennen.", "Es beginnt mit „Karyo“.")
mc("Was sind homologe Chromosomen?", ["zwei Chromosomen mit gleicher Form und gleichen Genorten, eines von der Mutter und eines vom Vater",
   "zwei identische Schwesterchromatiden", "die Geschlechtschromosomen X und Y", "Chromosomen ohne Gene"], 0,
   "Homologe Chromosomen tragen dieselben Gene, können aber unterschiedliche Allele haben.", "Eines kommt von der Mutter, eines vom Vater.")
mc("Welche Gonosomen hat ein Mann normalerweise?", ["XY", "XX", "YY", "nur X"], 0,
   "Frauen haben in der Regel XX, Männer XY.", "Das Y-Chromosom gibt es nur bei einem Geschlecht.")
mc("Was bedeutet „semikonservative Replikation“?", ["Jede neue DNA-Doppelhelix besteht aus einem alten und einem neuen Strang.",
   "Beide alten Stränge bleiben zusammen, die neue DNA ist ganz neu.", "Die DNA wird nur zur Hälfte kopiert.", "Die DNA wird in RNA umgeschrieben."], 0,
   "Die Doppelhelix wird getrennt, an jedem Einzelstrang wird ein komplementärer neuer Strang gebildet. semi = halb, konservativ = erhaltend.",
   "semi = halb.")
order("Ordne die Schritte der Replikation.",
      ["Die Doppelhelix wird entwunden und die Basenpaare werden getrennt", "Freie Nukleotide lagern sich komplementär an die Einzelstränge an",
       "Die DNA-Polymerase verknüpft die Nukleotide zu einem neuen Strang", "Zwei identische Doppelhelices liegen vor"],
      "Jeder alte Strang dient als Vorlage für einen neuen Strang.", "Zuerst muss die DNA geöffnet werden.")
tf("Bei der Replikation werden Fehler durch Kontroll- und Reparaturmechanismen meist erkannt und korrigiert.", True,
   "Richtig. Enzyme überprüfen die neue DNA und reparieren falsche Basenpaarungen. So bleibt die Erbinformation weitgehend konstant.",
   "Fehler wären Mutationen.")
mc("Warum ist die Replikation vor jeder Zellteilung notwendig?", ["Damit beide Tochterzellen die vollständige Erbinformation erhalten.",
   "Damit die Zelle mehr Energie hat.", "Damit die Zelle kleiner wird.", "Damit Proteine gebildet werden."], 0,
   "Nach der Replikation besteht jedes Chromosom aus zwei identischen Chromatiden, die bei der Mitose auf die Tochterzellen verteilt werden.",
   "Jede Tochterzelle braucht alles.")
order("Ordne die Phasen der Mitose.", ["Prophase", "Metaphase", "Anaphase", "Telophase"],
      "Merkhilfe: PMAT. Pro-, Meta-, Ana-, Telophase.", "Merkwort PMAT.")
match("Ordne jeder Mitosephase das typische Geschehen zu.",
      [["Prophase", "Chromosomen verdichten sich, Kernhülle löst sich auf"], ["Metaphase", "Chromosomen ordnen sich in der Äquatorialebene an"],
       ["Anaphase", "Schwesterchromatiden werden zu den Polen gezogen"], ["Telophase", "Kernhüllen bilden sich neu, Zelle teilt sich"]],
      "Die Spindelfasern sorgen dafür, dass jede Tochterzelle genau eine Chromatide jedes Chromosoms erhält.", "Meta = Mitte, Ana = auseinander.")
mc("In welcher Phase der Mitose lassen sich Chromosomen im Mikroskop am besten zählen?", ["Metaphase", "Interphase", "Telophase",
   "Anaphase"], 0,
   "In der Metaphase sind die Chromosomen am stärksten verdichtet und liegen geordnet in einer Ebene.", "Die Chromosomen liegen in der Mitte.")
mc("In welcher Phase des Zellzyklus wird die DNA verdoppelt?", ["in der Interphase (S-Phase)", "in der Metaphase", "in der Anaphase",
   "in der Telophase"], 0,
   "In der Synthesephase der Interphase wird die DNA repliziert. Danach besteht jedes Chromosom aus zwei Chromatiden.",
   "S steht für Synthese.")
tf("Bei der Mitose entstehen zwei genetisch identische Tochterzellen mit demselben Chromosomensatz wie die Mutterzelle.", True,
   "Richtig. Aus einer diploiden Zelle entstehen zwei diploide Zellen mit gleicher Erbinformation. So wachsen wir und ersetzen Zellen.",
   "Mitose dient dem Wachstum.")
mc("Wozu dient die Mitose bei vielzelligen Lebewesen?", ["zu Wachstum, Regeneration und ungeschlechtlicher Vermehrung",
   "zur Bildung von Ei- und Spermienzellen", "zur Halbierung des Chromosomensatzes", "zur Neukombination der Erbanlagen"], 0,
   "Durch Mitose entstehen neue Körperzellen, zum Beispiel bei der Wundheilung oder in der Haut.", "Keimzellen entstehen anders.")
mc("Welche Aufgabe hat die Meiose?", ["Bildung haploider, genetisch verschiedener Keimzellen", "Bildung identischer Körperzellen",
   "Verdopplung der DNA", "Reparatur von Wunden"], 0,
   "Die Meiose halbiert den Chromosomensatz und kombiniert die Erbanlagen neu. So bleibt die Chromosomenzahl über Generationen konstant.",
   "Sie heißt auch Reduktionsteilung.")
match("Vergleiche Mitose und Meiose.",
      [["Anzahl der Tochterzellen bei der Mitose", "zwei"], ["Anzahl der Tochterzellen bei der Meiose", "vier"],
       ["Chromosomensatz nach der Mitose", "diploid, wie die Mutterzelle"], ["Chromosomensatz nach der Meiose", "haploid"]],
      "Mitose: eine Teilung, zwei identische diploide Zellen. Meiose: zwei Teilungen, vier verschiedene haploide Zellen.",
      "Die Meiose hat zwei Teilungsschritte.")
tf("Bei der ersten Reifeteilung der Meiose werden die homologen Chromosomen voneinander getrennt.", True,
   "Richtig. In der Meiose I trennen sich die homologen Chromosomen (Reduktion), in der Meiose II die Schwesterchromatiden.",
   "Die erste Teilung heißt Reduktionsteilung.")
short("Wie heißt der Austausch von Abschnitten zwischen homologen Chromosomen während der Meiose?", ["Crossing-over", "Crossing over",
      "Crossingover", "Crossover", "Cross-over"],
      "Beim Crossing-over werden Stücke zwischen mütterlichem und väterlichem Chromosom getauscht. Das erhöht die genetische Vielfalt.",
      "Ein englischer Fachbegriff.")
mc("Wie viele verschiedene Kombinationen der Chromosomen sind beim Menschen allein durch zufällige Verteilung der 23 Chromosomenpaare in den Keimzellen möglich?",
   ["2²³, also über 8 Millionen", "23", "46", "genau 1000"], 0,
   "Jedes Paar wird zufällig verteilt: 2 hoch 23 ≈ 8,4 Millionen Möglichkeiten. Mit Crossing-over sind es noch viel mehr.",
   "Für jedes Paar gibt es zwei Möglichkeiten.")
tf("Geschwister (außer eineiigen Zwillingen) haben nie genau dieselbe Erbinformation, weil die Meiose die Erbanlagen neu kombiniert.", True,
   "Richtig. Jede Keimzelle ist durch Zufallsverteilung und Crossing-over einzigartig.", "Jede Keimzelle ist ein Unikat.")
cloze("In der DNA paart sich Adenin mit ___ und Guanin mit ___.",
      [["Thymin", "T"], ["Cytosin", "C", "Zytosin"]],
      "Komplementäre Basenpaarung: A–T und G–C.", "A–T, G–C.")
cloze("Körperzellen des Menschen sind ___ und enthalten 46 Chromosomen. Keimzellen sind ___ und enthalten 23 Chromosomen.",
      [["diploid"], ["haploid"]],
      "Diploid: 2n. Haploid: n. Bei der Befruchtung entsteht aus zwei haploiden Keimzellen wieder eine diploide Zygote.", "di = zwei, haplo = einfach.")
cloze("Die Verdopplung der DNA heißt ___. Die Kernteilung, bei der zwei identische Zellen entstehen, heißt ___.",
      [["Replikation"], ["Mitose"]],
      "Erst Replikation, dann Mitose. So bekommt jede Tochterzelle eine vollständige Kopie.", "Kopieren, dann teilen.")
mc("Ein Chromosom in der Metaphase besteht aus zwei identischen Hälften. Wie heißen diese?", ["Schwesterchromatiden", "Homologe",
   "Nukleotide", "Gonosomen"], 0,
   "Nach der Replikation besteht jedes Chromosom aus zwei Schwesterchromatiden, die am Zentromer zusammenhängen.",
   "Sie sind wie Geschwister gleich.")
mc("Wo findet man die im Mikroskop gut sichtbaren Riesenchromosomen?", ["in den Speicheldrüsen von Zuckmückenlarven bzw. Fruchtfliegenlarven",
   "in menschlichen Blutzellen", "in Zwiebelhautzellen", "in Bakterien"], 0,
   "Riesenchromosomen entstehen, weil die DNA viele Male repliziert wird, ohne dass sich die Zelle teilt. Die Stränge bleiben nebeneinander liegen.",
   "Es sind Insektenlarven.")
mc("Wo kann man Mitosestadien in Pflanzen gut mikroskopieren?", ["in der Wurzelspitze, z. B. der Zwiebel", "in alten Blättern",
   "in der Rinde eines Baumes", "im Pollen"], 0,
   "In der Wurzelspitze teilen sich die Zellen besonders häufig. Deshalb findet man dort viele Mitosestadien.", "Wo wächst die Pflanze stark?")
tf("Bakterien besitzen keinen Zellkern, ihre DNA liegt frei im Zellplasma.", True,
   "Richtig. Bakterien sind Prokaryoten. Ihre ringförmige DNA liegt im Kernäquivalent ohne Kernhülle.", "Pro = vor, Karyon = Kern.")
order("Ordne von klein nach groß.", ["Nukleotid", "Gen", "Chromosom", "Zellkern"],
      "Nukleotide sind die Bausteine der DNA. Ein Gen ist ein DNA-Abschnitt. Ein Chromosom enthält viele Gene. Der Zellkern enthält alle Chromosomen.",
      "Der Baustein ist am kleinsten.")
free("Erläutere den Unterschied zwischen Mitose und Meiose und nenne jeweils ihre Bedeutung.",
     "Bei der Mitose entstehen aus einer diploiden Zelle zwei genetisch identische diploide Tochterzellen. Sie dient dem Wachstum und der "
     "Erneuerung von Zellen. Bei der Meiose entstehen in zwei Teilungen vier haploide, genetisch unterschiedliche Keimzellen. Sie halbiert "
     "den Chromosomensatz und sorgt durch Rekombination für Vielfalt bei der geschlechtlichen Fortpflanzung.",
     ["Anzahl und Chromosomensatz der Tochterzellen", "identisch vs. verschieden", "Bedeutung beider Teilungen"])
free("Erkläre, warum man die Replikation semikonservativ nennt, und welche Rolle die komplementäre Basenpaarung dabei spielt.",
     "Die beiden Stränge der DNA werden getrennt. An jedem alten Strang wird nach der Regel A–T und G–C ein neuer komplementärer Strang gebildet. "
     "Jede neue Doppelhelix besteht also zur Hälfte aus einem alten und zur Hälfte aus einem neuen Strang (semikonservativ). Durch die Basenpaarung "
     "sind beide Kopien identisch.",
     ["ein alter und ein neuer Strang", "komplementäre Basenpaarung A–T, G–C", "identische Kopien"])



# ------------------------------------------------------------------ Kl. 10: Mendelsche Regeln und Erbgänge
TOPICS.append({"id": "mendel", "name": "Mendelsche Regeln und Erbgänge", "grade": "10"})
topic("mendel")
mc("Mit welchen Pflanzen führte Gregor Mendel seine berühmten Kreuzungsversuche durch?", ["mit Erbsen", "mit Tomaten", "mit Rosen",
   "mit Weizen"], 0,
   "Der Augustinermönch Gregor Mendel kreuzte im Klostergarten in Brünn viele Jahre lang Erbsenpflanzen und veröffentlichte 1866 seine Ergebnisse.",
   "Eine Hülsenfrucht.")
match("Ordne jedem Fachbegriff seine Bedeutung zu.",
      [["Gen", "Abschnitt der DNA, der die Information für ein Merkmal trägt"], ["Allel", "eine Ausprägungsform eines Gens"],
       ["Genotyp", "Gesamtheit der Erbanlagen eines Lebewesens"], ["Phänotyp", "Erscheinungsbild eines Lebewesens"]],
      "Der Genotyp beschreibt die Allele, der Phänotyp das, was man sieht oder messen kann.", "Phäno = erscheinen.")
match("Ordne die Fachbegriffe der Vererbungslehre ihrer Bedeutung zu.",
      [["homozygot", "zwei gleiche Allele (reinerbig)"], ["heterozygot", "zwei verschiedene Allele (mischerbig)"],
       ["dominant", "setzt sich in der Ausprägung durch"], ["rezessiv", "wird von einem anderen Allel überdeckt"]],
      "Ein rezessives Merkmal zeigt sich nur, wenn das Lebewesen homozygot für das rezessive Allel ist.", "homo = gleich, hetero = verschieden.")
mc("Wie lautet die 1. Mendelsche Regel (Uniformitätsregel)?", ["Kreuzt man zwei reinerbige Eltern, die sich in einem Merkmal unterscheiden, sind alle Nachkommen der F1 gleich.",
   "In der F2 treten die Merkmale im Verhältnis 9:3:3:1 auf.", "Gene werden immer gekoppelt vererbt.", "Rezessive Merkmale gehen für immer verloren."], 0,
   "Alle F1-Nachkommen sind uniform, also gleich, und heterozygot.", "Uniform heißt einheitlich.")
mc("Wie lautet die 2. Mendelsche Regel (Spaltungsregel)?", ["Kreuzt man die F1 untereinander, spalten die Merkmale in der F2 in einem bestimmten Zahlenverhältnis auf.",
   "Alle Nachkommen der F1 sind gleich.", "Merkmale werden unabhängig voneinander vererbt.", "Dominante Allele verschwinden in der F2."], 0,
   "Bei dominant-rezessivem Erbgang zeigt die F2 das Verhältnis 3 : 1, bei intermediärem 1 : 2 : 1.", "Spalten heißt aufteilen.")
mc("Wie lautet die 3. Mendelsche Regel (Unabhängigkeitsregel)?", ["Verschiedene Merkmale werden unabhängig voneinander vererbt und neu kombiniert.",
   "Alle Merkmale werden immer zusammen vererbt.", "Nur dominante Merkmale werden vererbt.", "Die F1 ist immer uniform."], 0,
   "Bei dihybriden Erbgängen entstehen neue Merkmalskombinationen. Das gilt für Gene auf verschiedenen Chromosomen.",
   "Sie heißt auch Neukombinationsregel.")
mc("Reinerbig gelbe Erbsen (GG) werden mit reinerbig grünen Erbsen (gg) gekreuzt. Gelb ist dominant. Wie sehen alle F1-Erbsen aus?",
   ["alle gelb", "alle grün", "halb gelb, halb grün", "gelbgrün gemischt"], 0,
   "Alle F1-Erbsen haben den Genotyp Gg. Weil Gelb dominant ist, sind sie alle gelb.", "Welches Allel setzt sich durch?")
mc("Welchen Genotyp haben alle Nachkommen aus der Kreuzung GG × gg?", ["Gg", "GG", "gg", "teils GG, teils gg"], 0,
   "Jedes Elternteil gibt ein Allel weiter: G von der einen, g von der anderen Pflanze. Alle Nachkommen sind Gg.",
   "Jeder Elternteil gibt genau ein Allel.")
short("In welchem Zahlenverhältnis spalten die Phänotypen in der F2 eines dominant-rezessiven monohybriden Erbgangs auf? (Form: x:y)",
      ["3:1", "3 : 1", "3 zu 1", "drei zu eins"],
      "Kreuzt man Gg × Gg, entstehen GG, Gg, Gg und gg. Drei sehen dominant aus, eine rezessiv: 3 : 1.", "Zeichne ein Kreuzungsquadrat für Gg × Gg.",
      exact=True)
mc("Welche Genotypen entstehen bei der Kreuzung Gg × Gg und in welchem Verhältnis?", ["GG : Gg : gg = 1 : 2 : 1", "GG : gg = 1 : 1",
   "nur Gg", "GG : Gg : gg = 3 : 0 : 1"], 0,
   "Im Kreuzungsquadrat ergibt sich einmal GG, zweimal Gg und einmal gg.", "Zeichne ein Quadrat mit vier Feldern.")
short("Wie viel Prozent der Nachkommen aus Gg × Gg zeigen das rezessive Merkmal? (Nur die Zahl)", ["25", "25 %", "25%"],
      "Nur gg zeigt das rezessive Merkmal, das ist eines von vier Feldern, also 25 %.", "Eines von vier Feldern.")
tf("Eine Erbse mit gelbem Phänotyp kann sowohl den Genotyp GG als auch Gg haben.", True,
   "Richtig. Weil Gelb dominant ist, sieht man einer gelben Erbse ihren Genotyp nicht an.", "Dominanz überdeckt.")
mc("Wie kann man herausfinden, ob eine gelbe Erbse reinerbig (GG) oder mischerbig (Gg) ist?",
   ["durch Rückkreuzung (Testkreuzung) mit einer reinerbig rezessiven Pflanze (gg)", "durch Kreuzung mit einer anderen gelben Pflanze GG",
    "durch Anschauen der Farbe", "durch Wiegen der Erbse"], 0,
   "Ist die Pflanze GG, sind alle Nachkommen gelb. Ist sie Gg, sind etwa die Hälfte gelb und die Hälfte grün.",
   "Man kreuzt mit dem rezessiven Elternteil.")
mc("Eine gelbe Erbse wird mit einer grünen (gg) gekreuzt. Die Hälfte der Nachkommen ist grün. Welchen Genotyp hatte die gelbe Erbse?",
   ["Gg", "GG", "gg", "Das lässt sich nicht sagen."], 0,
   "Nur wenn die gelbe Pflanze ein g-Allel weitergeben kann, entstehen grüne Nachkommen. Das Verhältnis 1 : 1 zeigt Gg an.",
   "Woher stammt das zweite g der grünen Nachkommen?")
mc("Was ist ein intermediärer Erbgang?", ["Heterozygote zeigen eine Mischform zwischen den beiden Elternmerkmalen.",
   "Ein Allel überdeckt das andere vollständig.", "Beide Merkmale werden nebeneinander voll ausgeprägt.", "Das Merkmal wird nur bei Männern sichtbar."], 0,
   "Beispiel Wunderblume: rot × weiß ergibt rosa Blüten in der F1.", "intermediär = dazwischenliegend.")
mc("Rot blühende und weiß blühende Wunderblumen werden gekreuzt, die F1 blüht rosa. Wie spaltet die F2 auf?",
   ["rot : rosa : weiß = 1 : 2 : 1", "rot : weiß = 3 : 1", "alle rosa", "rosa : weiß = 1 : 1"], 0,
   "Beim intermediären Erbgang kann man jeden Genotyp am Phänotyp erkennen: RR rot, Rr rosa, rr weiß.", "Jeder Genotyp hat ein eigenes Aussehen.")
tf("Beim intermediären Erbgang entspricht das Zahlenverhältnis der Phänotypen in der F2 dem der Genotypen.", True,
   "Richtig. Weil Heterozygote eine eigene Mischform zeigen, gilt für Genotypen und Phänotypen 1 : 2 : 1.", "Kann man Rr von RR unterscheiden?")
mc("Was ist ein kodominanter Erbgang?", ["Beide Allele werden im Heterozygoten nebeneinander vollständig ausgeprägt.",
   "Ein Allel ist dominant, das andere rezessiv.", "Es entsteht eine Mischfarbe.", "Kein Allel wird ausgeprägt."], 0,
   "Beispiel Blutgruppe AB: Sowohl Merkmal A als auch Merkmal B ist auf den roten Blutzellen vorhanden.", "ko = gemeinsam.")
match("Ordne jedem Erbgang ein Beispiel zu.",
      [["dominant-rezessiv", "Samenfarbe der Erbse (gelb über grün)"], ["intermediär", "Blütenfarbe der Wunderblume (rosa)"],
       ["kodominant", "Blutgruppe AB"]],
      "Je nach Wechselwirkung der Allele unterscheidet man diese drei Erbgänge.", "Mischfarbe oder beides nebeneinander?")
multi("Welche Allele gibt es im AB0-Blutgruppensystem?", ["A", "B", "0", "AB", "Rh"], [0, 1, 2],
      "Es gibt drei Allele: A, B und 0. AB ist kein eigenes Allel, sondern ein Genotyp. Rh gehört zu einem anderen Blutgruppensystem.",
      "Drei Allele, ein Genotyp ist dabei.")
match("Ordne jedem Genotyp die Blutgruppe zu.",
      [["AA oder A0", "Blutgruppe A"], ["BB oder B0", "Blutgruppe B"], ["AB", "Blutgruppe AB"], ["00", "Blutgruppe 0"]],
      "A und B sind dominant über 0 und kodominant zueinander.", "0 ist rezessiv.")
mc("Die Mutter hat Blutgruppe 0, der Vater Blutgruppe AB. Welche Blutgruppen können die Kinder haben?", ["A oder B", "nur AB",
   "0 oder AB", "A, B, AB oder 0"], 0,
   "Die Mutter (00) gibt immer 0 weiter, der Vater A oder B. Mögliche Kinder: A0 (Blutgruppe A) oder B0 (Blutgruppe B).",
   "Schreib die Genotypen der Eltern auf.")
mc("Beide Eltern haben Blutgruppe A, ihr Kind hat Blutgruppe 0. Welche Genotypen haben die Eltern?", ["beide A0", "beide AA",
   "AA und A0", "AB und 00"], 0,
   "Das Kind (00) hat von jedem Elternteil ein 0-Allel bekommen. Also müssen beide Eltern A0 sein.", "Woher kommen die beiden 0-Allele?")
tf("Zwei Eltern mit Blutgruppe 0 können ein Kind mit Blutgruppe A bekommen.", False,
   "Falsch. Eltern mit Blutgruppe 0 haben beide den Genotyp 00 und können nur das Allel 0 weitergeben. Ihre Kinder haben Blutgruppe 0.",
   "Welche Allele haben die Eltern?")
mc("Mia hat Blutgruppe AB. Welche Blutgruppe kann ihr Vater auf keinen Fall haben?", ["0", "A", "B", "AB"], 0,
   "Mia hat ein A- und ein B-Allel. Ein Elternteil mit Blutgruppe 0 (Genotyp 00) könnte weder A noch B weitergeben.",
   "Welches Allel bekam sie vom Vater?")
mc("Wie wird beim Menschen das Geschlecht bestimmt?", ["durch die Spermienzelle, die ein X- oder ein Y-Chromosom trägt",
   "durch die Eizelle, die ein X- oder Y-Chromosom trägt", "durch die Temperatur in der Schwangerschaft", "durch die Ernährung der Mutter"], 0,
   "Eizellen tragen immer ein X-Chromosom. Trägt das Spermium ein X, entsteht ein Mädchen (XX), trägt es ein Y, ein Junge (XY).",
   "Eizellen haben immer X.")
short("Wie groß ist die Wahrscheinlichkeit, dass ein Kind ein Junge wird? (in Prozent, nur die Zahl)", ["50", "50 %", "50%"],
      "Je zur Hälfte tragen die Spermien ein X- oder ein Y-Chromosom. Deshalb liegt die Wahrscheinlichkeit bei etwa 50 %.",
      "Ein Kreuzungsquadrat XX × XY hilft.")
tf("Ein Paar hat schon drei Töchter. Die Wahrscheinlichkeit, dass das vierte Kind ein Junge wird, ist deshalb höher als 50 %.", False,
   "Falsch. Jede Befruchtung ist ein neues, unabhängiges Zufallsereignis. Die Wahrscheinlichkeit bleibt bei etwa 50 %.",
   "Hat der Zufall ein Gedächtnis?")
mc("Was ist ein dihybrider Erbgang?", ["Ein Erbgang, bei dem zwei Merkmale gleichzeitig betrachtet werden.",
   "Ein Erbgang mit zwei Generationen.", "Ein Erbgang zwischen zwei Arten.", "Ein Erbgang mit zwei Eltern."], 0,
   "Mono = ein Merkmal, di = zwei Merkmale. Mendel betrachtete zum Beispiel Farbe und Form der Erbsen zugleich.", "di = zwei.")
short("Welches Zahlenverhältnis der Phänotypen erhält man in der F2 eines dihybriden dominant-rezessiven Erbgangs? (Form: a:b:c:d)",
      ["9:3:3:1", "9 : 3 : 3 : 1", "9 zu 3 zu 3 zu 1"],
      "Von 16 Feldern im Kreuzungsquadrat zeigen 9 beide dominanten Merkmale, je 3 eine Mischkombination und 1 beide rezessiven Merkmale.",
      "Das Kreuzungsquadrat hat 16 Felder.", exact=True)
mc("Gelbe, runde Erbsen (GGRR) werden mit grünen, runzligen (ggrr) gekreuzt. Gelb und rund sind dominant. Welche Keimzellen bildet die F1 (GgRr)?",
   ["GR, Gr, gR und gr", "nur GR", "Gg und Rr", "GG, Rr"], 0,
   "Jede Keimzelle erhält ein Allel jedes Gens. Bei unabhängiger Vererbung entstehen vier Kombinationen zu gleichen Anteilen.",
   "Jede Keimzelle enthält ein Farb- und ein Form-Allel.")
mc("Wie viele der 16 F2-Nachkommen aus GgRr × GgRr sind grün und runzlig (ggrr)?", ["1", "3", "9", "4"], 0,
   "Nur ein Feld im 16er-Quadrat hat den Genotyp ggrr.", "Beide Merkmale müssen rezessiv sein.")
tf("In der F2 eines dihybriden Erbgangs können Merkmalskombinationen auftreten, die es bei den Eltern nicht gab.", True,
   "Richtig. Zum Beispiel gelb-runzlig und grün-rund. Das zeigt die 3. Mendelsche Regel (Neukombination).", "Unabhängigkeitsregel.")
order("Ordne die Arbeitsschritte zum Lösen einer Kreuzungsaufgabe.",
      ["Allele mit Buchstaben festlegen", "Genotypen der Eltern aufschreiben", "mögliche Keimzellen bestimmen",
       "Kreuzungsquadrat zeichnen", "Genotypen und Phänotypen der Nachkommen auszählen"],
      "Mit diesem Vorgehen lassen sich alle Kreuzungsaufgaben sicher lösen.", "Am Ende wird gezählt.")
order("Ordne die Generationen eines Kreuzungsversuchs.", ["Parentalgeneration (P)", "1. Tochtergeneration (F1)", "2. Tochtergeneration (F2)"],
      "P steht für Eltern (parentes), F für Nachkommen (filii).", "P sind die Eltern.")
cloze("Das sichtbare Erscheinungsbild heißt ___, die Gesamtheit der Erbanlagen heißt ___.",
      [["Phänotyp", "Phaenotyp"], ["Genotyp"]],
      "Phänotyp: Aussehen. Genotyp: Erbanlagen.", "Phäno = erscheinen.")
cloze("Ein Lebewesen mit zwei gleichen Allelen ist ___, mit zwei verschiedenen Allelen ist es ___.",
      [["homozygot", "reinerbig"], ["heterozygot", "mischerbig"]],
      "Homozygot (reinerbig): AA oder aa. Heterozygot (mischerbig): Aa.", "homo = gleich.")
cloze("Ein Allel, das sich durchsetzt, nennt man ___. Ein Allel, das überdeckt wird, nennt man ___.",
      [["dominant"], ["rezessiv"]],
      "Dominante Allele schreibt man mit Großbuchstaben, rezessive mit Kleinbuchstaben.", "Groß- und Kleinbuchstaben.")
tf("Die Zahlenverhältnisse der Mendelschen Regeln gelten nur statistisch, also bei einer großen Zahl von Nachkommen.", True,
   "Richtig. Bei wenigen Nachkommen kann das Ergebnis stark abweichen, so wie man beim Münzwurf nicht immer genau halb Kopf und halb Zahl erhält.",
   "Denk an einen Münzwurf.")
mc("Bei einer Kreuzung Gg × Gg entstehen nur vier Nachkommen, alle gelb. Was folgt daraus?", ["Das ist bei so wenigen Nachkommen durch Zufall möglich.",
   "Die Mendelschen Regeln sind falsch.", "Gelb ist rezessiv.", "Die Eltern müssen GG gewesen sein."], 0,
   "Die Wahrscheinlichkeit für jedes einzelne Kind ist 3/4 gelb. Bei nur vier Nachkommen ist „alle gelb“ ziemlich wahrscheinlich (etwa 32 %).",
   "Statistik braucht große Zahlen.")
mc("Warum wählte Mendel Erbsen für seine Versuche?", ["Sie sind leicht zu kreuzen, haben klar unterscheidbare Merkmale und viele Nachkommen.",
   "Sie wachsen nur im Kloster.", "Sie haben nur ein einziges Chromosom.", "Sie vermehren sich ungeschlechtlich."], 0,
   "Erbsen bestäuben sich selbst, lassen sich aber auch gezielt fremd bestäuben. Sie haben viele gut sichtbare Merkmale und eine kurze Generationsdauer.",
   "Was braucht man für gute Statistik?")
mc("Kaninchen: Schwarzes Fell (B) ist dominant über braunes (b). Zwei schwarze Kaninchen bekommen ein braunes Junges. Welche Genotypen haben die Eltern?",
   ["beide Bb", "beide BB", "BB und bb", "BB und Bb"], 0,
   "Das braune Junge ist bb und hat von jedem Elternteil ein b bekommen. Weil die Eltern schwarz sind, müssen sie Bb sein.",
   "Woher kommen die beiden b?")
short("Bb × bb: Wie viel Prozent der Nachkommen haben voraussichtlich braunes Fell (bb)? (Nur die Zahl)", ["50", "50 %", "50%"],
      "Bb bildet Keimzellen mit B oder b, bb nur mit b. Es entstehen Bb und bb im Verhältnis 1 : 1, also 50 % braun.",
      "Zeichne das Kreuzungsquadrat.")
multi("Welche Aussagen über Allele sind richtig?", ["Ein diploider Organismus besitzt für jedes Gen (außer auf den Gonosomen) zwei Allele.",
      "Allele liegen auf homologen Chromosomen am gleichen Genort.", "In eine Keimzelle gelangt von jedem Gen nur ein Allel.",
      "Ein Gen hat immer genau zwei verschiedene Allele in einer Population."], [0, 1, 2],
      "In einer Population können für ein Gen auch mehr als zwei Allele vorkommen, wie bei den Blutgruppen A, B und 0.",
      "Denk an die Blutgruppen.")
mc("Welche Schreibweise benutzt man bei einem dominant-rezessiven Erbgang für ein heterozygotes Lebewesen?", ["Aa", "AA", "aa", "A+A"], 0,
   "Großbuchstabe für das dominante, Kleinbuchstabe für das rezessive Allel. Heterozygot bedeutet: ein Allel von jeder Sorte.",
   "Zwei verschiedene Buchstaben.")
mc("Was bedeutet es, wenn bei einem Merkmal Männer und Frauen gleich häufig betroffen sind und das Gen nicht auf X oder Y liegt?",
   ["Es wird autosomal vererbt.", "Es wird gonosomal vererbt.", "Es wird nur von der Mutter vererbt.", "Es ist nicht erblich."], 0,
   "Autosomale Gene liegen auf den Chromosomen 1 bis 22. Sie werden bei beiden Geschlechtern gleich vererbt.", "Auto-somen sind keine Gonosomen.")
free("Erkläre mit einem Kreuzungsschema, warum zwei schwarze Meerschweinchen (Bb) braune Junge (bb) bekommen können. Schwarz ist dominant.",
     "Beide Eltern sind Bb und bilden Keimzellen mit B oder b. Im Kreuzungsquadrat entstehen BB, Bb, Bb und bb. Ein Viertel der Nachkommen "
     "erhält von beiden Eltern das b-Allel und ist braun. Schwarz : braun = 3 : 1.",
     ["Keimzellen B und b", "Kreuzungsquadrat oder Aufzählung der Kombinationen", "bb ist braun, Anteil 1/4"])
free("Ein Kind hat Blutgruppe 0, die Mutter Blutgruppe A. Kann der Vater Blutgruppe B haben? Begründe mit Genotypen.",
     "Ja. Das Kind ist 00 und hat von jedem Elternteil ein 0-Allel bekommen. Die Mutter ist also A0. Der Vater kann Blutgruppe B haben, "
     "wenn sein Genotyp B0 ist. Dann gibt er mit 50 % Wahrscheinlichkeit das 0-Allel weiter.",
     ["Kind 00, Mutter A0", "Vater B0 möglich", "Begründung über die Allelweitergabe"])



# ------------------------------------------------------------------ Kl. 10: Genetischer Code und Proteinbiosynthese
TOPICS.append({"id": "proteinbiosynthese", "name": "Genetischer Code und Proteinbiosynthese", "grade": "10"})
topic("proteinbiosynthese")
order("Ordne den Weg vom Gen zum Merkmal.", ["Gen (DNA-Abschnitt)", "mRNA", "Protein (Aminosäurekette)", "Merkmal"],
      "Die Information der DNA wird in mRNA umgeschrieben (Transkription) und in ein Protein übersetzt (Translation). Proteine prägen Merkmale aus.",
      "Die DNA steht am Anfang.")
match("Ordne die Schritte der Proteinbiosynthese zu.",
      [["Transkription", "Umschreiben eines DNA-Abschnitts in mRNA"], ["Translation", "Übersetzen der mRNA in eine Aminosäurekette"]],
      "Transkription heißt Umschreiben, Translation heißt Übersetzen.", "Denk an Transkript und Übersetzung.")
mc("Wo findet bei Eukaryoten die Transkription statt?", ["im Zellkern", "an den Ribosomen im Zellplasma", "in den Mitochondrien",
   "in der Zellmembran"], 0,
   "Die DNA verlässt den Zellkern nicht. Deshalb wird dort eine mRNA-Abschrift hergestellt, die durch die Kernporen ins Zellplasma wandert.",
   "Wo liegt die DNA?")
mc("Wo findet die Translation statt?", ["an den Ribosomen", "im Zellkern", "in der Vakuole", "im Golgi-Apparat"], 0,
   "Ribosomen lesen die mRNA ab und verknüpfen Aminosäuren zu einer Kette.", "Die „Proteinfabriken“ der Zelle.")
short("Wofür steht das „m“ in mRNA?", ["messenger", "Messenger", "Boten", "boten", "Bote", "bote", "Boten-RNA", "messenger-RNA", "Messenger-RNA"],
      "mRNA heißt messenger-RNA oder Boten-RNA. Sie überbringt die Information vom Zellkern zu den Ribosomen.", "Englisch für Bote.", exact=True)
mc("Was ist ein Codon (Triplett)?", ["eine Folge von drei Basen auf der mRNA, die für eine Aminosäure steht",
   "eine einzelne Base", "ein ganzes Gen", "ein Protein aus drei Aminosäuren"], 0,
   "Je drei Basen bilden ein Codon. Jedes Codon codiert eine bestimmte Aminosäure oder ein Stoppsignal.", "Tri = drei.")
short("Wie viele verschiedene Codons gibt es im genetischen Code?", ["64", "vierundsechzig"],
      "Es gibt vier Basen und drei Positionen: 4 · 4 · 4 = 64 Codons.", "4 hoch 3.")
mc("Wie viele verschiedene Aminosäuren werden beim Menschen standardmäßig in Proteine eingebaut?", ["20", "64", "4", "3"], 0,
   "64 Codons stehen für nur 20 Aminosäuren und Stoppsignale. Deshalb codieren meist mehrere Codons dieselbe Aminosäure.", "Weniger als 64.")
match("Ordne die Eigenschaften des genetischen Codes ihrer Bedeutung zu.",
      [["universell", "gilt für fast alle Lebewesen"], ["eindeutig", "jedes Codon steht für genau eine Aminosäure"],
       ["redundant (degeneriert)", "eine Aminosäure kann von mehreren Codons codiert werden"],
       ["kommafrei", "Codons werden lückenlos hintereinander abgelesen"]],
      "Diese Eigenschaften erklären zum Beispiel, warum Bakterien menschliches Insulin herstellen können (universell).", "Universal = überall gültig.")
tf("Der genetische Code ist universell, das heißt, fast alle Lebewesen verwenden denselben Code.", True,
   "Richtig. Deshalb können Bakterien nach Einbau eines menschlichen Gens menschliche Proteine herstellen.", "Denk an die Gentechnik.")
tf("Ein Codon kann für zwei verschiedene Aminosäuren stehen.", False,
   "Falsch. Der Code ist eindeutig: Jedes Codon codiert genau eine Aminosäure (oder ein Stoppsignal). Umgekehrt können aber mehrere Codons dieselbe Aminosäure codieren.",
   "Eindeutig oder mehrdeutig?")
short("Welches Codon ist das Startcodon der Translation? (mRNA, drei Buchstaben)", ["AUG", "aug"],
      "AUG codiert die Aminosäure Methionin und markiert den Start der Translation.", "Es codiert Methionin.", exact=True)
mc("Für welche Aminosäure steht das Startcodon AUG?", ["Methionin", "Glycin", "Alanin", "Lysin"], 0,
   "Fast jedes neu gebildete Protein beginnt mit Methionin. Es wird später oft wieder abgespalten.", "Sie beginnt mit M.")
multi("Welche Codons sind Stoppcodons?", ["UAA", "UAG", "UGA", "AUG", "UUU"], [0, 1, 2],
      "UAA, UAG und UGA beenden die Translation. AUG ist das Startcodon, UUU codiert Phenylalanin.", "Alle drei beginnen mit U.")
mc("Welche Base kommt in der mRNA anstelle von Thymin vor?", ["Uracil", "Adenin", "Guanin", "Cytosin"], 0,
   "RNA enthält Uracil statt Thymin. Bei der Transkription paart sich deshalb Adenin der DNA mit Uracil der RNA.", "Ein U.")
short("Der codogene DNA-Strang lautet TAC. Welches mRNA-Codon wird transkribiert?", ["AUG", "aug"],
      "T → A, A → U, C → G. Aus TAC wird das Startcodon AUG.", "In der RNA steht U statt T.", exact=True)
short("Der codogene DNA-Strang lautet AAA CCG. Wie lautet die mRNA?", ["UUUGGC", "UUU GGC", "uuuggc", "uuu ggc"],
      "A → U, A → U, A → U, C → G, C → G, G → C ergibt UUU GGC.", "A wird zu U, nicht zu T.", exact=True)
match("Bestimme mit der Codesonne die Aminosäure für jedes mRNA-Codon.",
      [["UUU", "Phenylalanin"], ["GGC", "Glycin"], ["UGG", "Tryptophan"], ["AAA", "Lysin"]],
      "Die Codesonne liest man von innen nach außen: erste Base innen, dritte Base außen.", "Von innen nach außen lesen.")
mc("mRNA: AUG UUU GGC UAA. Welche Aminosäurekette entsteht?", ["Met – Phe – Gly", "Met – Phe – Gly – Stopp-Aminosäure",
   "Phe – Gly – Met", "Met – Lys – Gly"], 0,
   "AUG = Methionin, UUU = Phenylalanin, GGC = Glycin, UAA = Stopp. Das Stoppcodon codiert keine Aminosäure.", "UAA ist ein Stoppcodon.")
mc("Wie liest man die Codesonne?", ["von innen nach außen, beginnend mit der ersten Base des Codons", "von außen nach innen",
   "im Uhrzeigersinn außen herum", "nur den innersten Ring"], 0,
   "Im innersten Ring steht die erste Base, im mittleren die zweite, im äußeren die dritte. Ganz außen steht die Aminosäure.",
   "Die erste Base steht in der Mitte.")
mc("Welche Aufgabe hat die tRNA?", ["Sie bringt passende Aminosäuren zum Ribosom.", "Sie trägt die Erbinformation aus dem Zellkern.",
   "Sie bildet die Zellmembran.", "Sie verdoppelt die DNA."], 0,
   "Jede tRNA trägt an einem Ende eine bestimmte Aminosäure und am anderen Ende ein Anticodon, das komplementär zum Codon der mRNA ist.",
   "t = transfer.")
short("Wie heißt die Basenfolge auf der tRNA, die sich komplementär an ein Codon der mRNA anlagert?", ["Anticodon", "Anti-Codon"],
      "Das Anticodon passt wie ein Schlüssel zum Codon. So wird die richtige Aminosäure eingebaut.", "Das Gegenstück zum Codon.")
short("Das mRNA-Codon lautet GCU. Wie lautet das passende Anticodon der tRNA?", ["CGA", "cga"],
      "G paart mit C, C mit G, U mit A. Aus GCU wird das Anticodon CGA.", "U paart mit A.", exact=True)
order("Ordne die Schritte der Proteinbiosynthese.",
      ["Ein DNA-Abschnitt wird im Zellkern entwunden", "RNA-Polymerase bildet eine komplementäre mRNA", "Die mRNA wandert ins Zellplasma",
       "Ein Ribosom bindet an die mRNA und beginnt am Startcodon", "tRNAs bringen Aminosäuren, die verknüpft werden",
       "Am Stoppcodon löst sich die fertige Aminosäurekette"],
      "Erst Transkription im Kern, dann Translation am Ribosom.", "Transkription vor Translation.")
mc("Welches Enzym stellt bei der Transkription die mRNA her?", ["RNA-Polymerase", "DNA-Polymerase", "Amylase", "Pepsin"], 0,
   "Die RNA-Polymerase liest den codogenen DNA-Strang ab und verknüpft passende RNA-Nukleotide.", "Sie stellt RNA her.")
mc("Welche Bindung verknüpft Aminosäuren in einer Proteinkette?", ["Peptidbindung", "Wasserstoffbrücke zwischen Basen",
   "Phosphatbindung", "Ionenbindung im Kochsalz"], 0,
   "Am Ribosom werden Aminosäuren über Peptidbindungen verbunden. Viele Aminosäuren bilden ein Polypeptid.", "Daher kommt das Wort Polypeptid.")
tf("Die Reihenfolge der Aminosäuren eines Proteins ist durch die Basenfolge seines Gens festgelegt.", True,
   "Richtig. Je drei Basen bestimmen eine Aminosäure. Ändert sich die Basenfolge, kann sich auch das Protein ändern.", "Codon für Codon.")
tf("Bei der Transkription wird die gesamte DNA einer Zelle auf einmal abgeschrieben.", False,
   "Falsch. Es werden nur einzelne Gene abgeschrieben, und zwar dann, wenn ihr Protein gebraucht wird.", "Nur was gebraucht wird.")
match("Ordne die Proteine ihrer Funktion zu.",
      [["Keratin", "Strukturprotein in Haaren und Nägeln"], ["Hämoglobin", "Transport von Sauerstoff im Blut"],
       ["Amylase", "Enzym, das Stärke spaltet"], ["Antikörper", "Abwehr von Krankheitserregern"], ["Insulin", "Hormon, senkt den Blutzuckerspiegel"]],
      "Proteine sind vielseitig: als Baustoffe (Strukturproteine) und als Funktionsproteine (Enzyme, Transporter, Hormone, Abwehrstoffe).",
      "Strukturprotein oder Funktionsprotein?")
mc("Warum bestimmen Proteine Merkmale wie die Haarfarbe?", ["Enzyme (Proteine) steuern zum Beispiel die Bildung des Farbstoffs Melanin.",
   "Haare bestehen aus DNA.", "Die mRNA färbt die Haare.", "Die Haarfarbe hängt nur von der Ernährung ab."], 0,
   "Viele Merkmale entstehen durch Enzyme, die Stoffwechselwege steuern. Fehlt ein Enzym, kann zum Beispiel kein Melanin gebildet werden (Albinismus).",
   "Enzyme sind Proteine.")
mc("Menschen mit Albinismus bilden kein Melanin. Was ist häufig die Ursache?", ["Ein Gen für ein Enzym der Melaninbildung ist verändert.",
   "Sie haben zu viel Sonne abbekommen.", "Sie haben keine Haare.", "Ihnen fehlen Chromosomen."], 0,
   "Durch eine Mutation im Gen wird ein Enzym, die Tyrosinase, nicht funktionsfähig gebildet. Dadurch fehlt der Farbstoff in Haut, Haaren und Augen.",
   "Gen → Enzym → Merkmal.")
cloze("Bei der ___ wird ein DNA-Abschnitt in mRNA umgeschrieben, bei der ___ wird die mRNA in eine Aminosäurekette übersetzt.",
      [["Transkription"], ["Translation"]],
      "Transkription im Zellkern, Translation an den Ribosomen.", "Erst schreiben, dann übersetzen.")
cloze("Drei aufeinanderfolgende Basen der mRNA bilden ein ___. Die passende Basenfolge der tRNA heißt ___.",
      [["Codon", "Triplett", "Kodon"], ["Anticodon", "Anti-Codon", "Antikodon"]],
      "Codon und Anticodon paaren sich komplementär am Ribosom.", "Das zweite ist das Gegenstück.")
cloze("In der RNA ersetzt die Base ___ die Base Thymin. Der Zucker der RNA heißt ___.",
      [["Uracil"], ["Ribose"]],
      "RNA: Uracil und Ribose. DNA: Thymin und Desoxyribose.", "U und R.")
mc("Wie viele Basen auf der mRNA braucht man mindestens, um eine Kette aus 100 Aminosäuren zu codieren (ohne Stoppcodon)?", ["300", "100", "64", "33"], 0,
   "Jede Aminosäure wird durch drei Basen codiert: 100 · 3 = 300 Basen.", "Pro Aminosäure drei Basen.")
short("Wie viele Aminosäuren codiert eine mRNA-Sequenz aus 30 Basen, wenn das letzte Codon ein Stoppcodon ist?", ["9", "neun"],
      "30 Basen sind 10 Codons. Das letzte ist ein Stoppcodon und codiert keine Aminosäure, also 9 Aminosäuren.", "Erst durch drei teilen, dann Stopp abziehen.")
tf("Mehrere Ribosomen können gleichzeitig dieselbe mRNA ablesen.", True,
   "Richtig. So entstehen in kurzer Zeit viele gleiche Proteine. Mehrere Ribosomen an einer mRNA nennt man Polysom.", "Effizienz.")
mc("Warum ist es sinnvoll, dass mehrere Codons für dieselbe Aminosäure stehen (Redundanz des Codes)?", ["Manche Basenaustausche verändern das Protein dann nicht.",
   "Dadurch wird die DNA kürzer.", "So kann ein Codon mehrere Aminosäuren codieren.", "Es gibt dadurch mehr als 20 Aminosäuren."], 0,
   "Ändert sich zum Beispiel die dritte Base eines Codons, entsteht oft noch dieselbe Aminosäure. Solche Mutationen bleiben stumm.",
   "Denk an Mutationen.")
mc("Was passiert, wenn durch eine Mutation mitten in einem Gen ein Stoppcodon entsteht?", ["Die Aminosäurekette bricht zu früh ab, das Protein ist meist funktionslos.",
   "Das Protein wird länger.", "Es passiert nie etwas.", "Die mRNA wird doppelt so lang."], 0,
   "Ein vorzeitiges Stoppcodon beendet die Translation. Das verkürzte Protein funktioniert meist nicht.", "Stopp heißt Ende.")
tf("Die Translation beginnt immer am ersten Nukleotid der mRNA, egal welche Basenfolge dort steht.", False,
   "Falsch. Die Translation beginnt am Startcodon AUG. Davor liegt ein nicht übersetzter Abschnitt.", "Es gibt ein Startsignal.")
mc("Welcher Strang der DNA dient als Vorlage für die mRNA?", ["der codogene Strang", "beide Stränge gleichzeitig", "der Strang mit Uracil",
   "der Strang mit Ribose"], 0,
   "Nur einer der beiden DNA-Stränge, der codogene Strang, wird abgelesen. Die mRNA ist komplementär zu ihm.", "codogen = codetragend.")
match("Ordne die Moleküle ihrer Rolle in der Proteinbiosynthese zu.",
      [["DNA", "dauerhafter Speicher der Erbinformation"], ["mRNA", "Abschrift eines Gens als Bote"],
       ["tRNA", "Transporter für Aminosäuren"], ["Ribosom", "Ort der Verknüpfung der Aminosäuren"]],
      "Alle zusammen ermöglichen den Weg vom Gen zum Protein.", "m = Bote, t = Transport.")
mc("Welche Aussage über die Proteinbiosynthese bei Bakterien ist richtig?", ["Transkription und Translation laufen gleichzeitig im Zellplasma ab.",
   "Die Transkription findet im Zellkern statt.", "Bakterien bilden keine Proteine.", "Bakterien benutzen einen völlig anderen Code."], 0,
   "Bakterien haben keinen Zellkern. Ribosomen können schon an die mRNA binden, während sie noch gebildet wird.", "Prokaryoten haben keinen Kern.")
order("Ordne von der kleinsten zur größten Einheit.", ["Base", "Codon", "Gen", "Chromosom"],
      "Drei Basen bilden ein Codon, viele Codons ein Gen, viele Gene liegen auf einem Chromosom.", "Drei Basen bilden …")
multi("Welche Aussagen über Proteine sind richtig?", ["Sie bestehen aus Aminosäuren.", "Ihre Form bestimmt ihre Funktion.",
      "Enzyme sind Proteine.", "Sie bestehen aus Nukleotiden."], [0, 1, 2],
      "Proteine sind Ketten aus Aminosäuren, die sich zu einer bestimmten räumlichen Form falten. Nukleotide sind die Bausteine der Nukleinsäuren.",
      "Nukleotide bilden DNA und RNA.")
free("Beschreibe den Weg vom Gen zum Protein. Verwende die Begriffe Transkription, mRNA, Ribosom, tRNA und Translation.",
     "Im Zellkern wird bei der Transkription ein Gen abgelesen und eine komplementäre mRNA gebildet. Die mRNA wandert ins Zellplasma zu einem "
     "Ribosom. Bei der Translation liest das Ribosom die mRNA Codon für Codon ab. tRNAs bringen mit ihrem Anticodon die passenden Aminosäuren, "
     "die zu einer Kette verknüpft werden. Am Stoppcodon löst sich das fertige Protein.",
     ["Transkription im Zellkern", "Translation am Ribosom mit tRNA", "alle fünf Begriffe richtig verwendet"])
free("Erkläre, warum Bakterien ein menschliches Gen ablesen und daraus ein menschliches Protein herstellen können.",
     "Der genetische Code ist universell. Ein Codon steht bei Bakterien und Menschen für dieselbe Aminosäure. Deshalb übersetzen Bakterien das "
     "menschliche Gen in dieselbe Aminosäurekette, zum Beispiel bei der Herstellung von Humaninsulin.",
     ["Universalität des Codes genannt", "gleiche Codons → gleiche Aminosäuren", "Beispiel oder Anwendung"])


more("proteinbiosynthese")
mc("mRNA: AUG GCU AAA UGA. Welche Aminosäurekette entsteht?", ["Met – Ala – Lys", "Met – Ala – Lys – Trp", "Ala – Lys – Met",
   "Met – Gly – Lys"], 0,
   "AUG = Methionin, GCU = Alanin, AAA = Lysin, UGA = Stopp. Das Stoppcodon codiert keine Aminosäure.", "UGA ist ein Stoppcodon.")
tf("Bei der Transkription paart sich die DNA-Base Adenin mit der RNA-Base Uracil.", True,
   "Richtig. In der RNA gibt es kein Thymin. Deshalb steht dem Adenin im codogenen Strang ein Uracil in der mRNA gegenüber.",
   "Welche Base ersetzt Thymin in der RNA?")



# ------------------------------------------------------------------ Kl. 10: Mutationen, Humangenetik und Gentechnik
TOPICS.append({"id": "humangenetik", "name": "Mutationen, Humangenetik und Gentechnik", "grade": "10"})
topic("humangenetik")
match("Ordne die Ursachen der Variabilität ihrer Beschreibung zu.",
      [["Rekombination", "Neukombination von Allelen bei Meiose und Befruchtung"], ["Mutation", "dauerhafte Veränderung der Erbinformation"],
       ["Modifikation", "umweltbedingte, nicht erbliche Veränderung des Phänotyps"]],
      "Rekombination und Mutation verändern den Genotyp, Modifikationen nur den Phänotyp.", "Welche Veränderung ist nicht erblich?")
mc("Was ist eine Modifikation?", ["eine durch die Umwelt bewirkte Veränderung des Phänotyps, die nicht vererbt wird",
   "eine Veränderung der DNA", "eine Verdopplung von Chromosomen", "ein Fehler bei der Meiose"], 0,
   "Beispiel: Ein Löwenzahn im Gebirge bleibt klein, im Tal wird er groß, obwohl die Pflanzen genetisch gleich sein können.",
   "Der Genotyp bleibt gleich.")
tf("Ein Bodybuilder, der durch Training große Muskeln bekommt, vererbt diese Muskeln an seine Kinder.", False,
   "Falsch. Trainierte Muskeln sind eine Modifikation. Sie verändern nicht die Erbinformation in den Keimzellen.", "Modifikation oder Mutation?")
mc("Welches Beispiel ist eine Modifikation?", ["Hortensien blühen auf saurem Boden blau, auf kalkhaltigem rosa.",
   "Ein Kind hat durch eine zusätzliche Chromosomenkopie Trisomie 21.", "Ein Bakterium wird durch Mutation resistent.",
   "Ein Kind erbt Blutgruppe A von der Mutter."], 0,
   "Die Blütenfarbe der Hortensie hängt vom Boden ab. Die Pflanze ist genetisch dieselbe.", "Hier entscheidet die Umwelt.")
match("Ordne die Mutationstypen ihrer Beschreibung zu.",
      [["Genmutation", "Veränderung der Basenfolge eines einzelnen Gens"], ["Chromosomenmutation", "Veränderung der Struktur eines Chromosoms"],
       ["Genommutation", "Veränderung der Anzahl der Chromosomen"]],
      "Mutationen können einzelne Basen, Chromosomenabschnitte oder ganze Chromosomen betreffen.", "Gen < Chromosom < Genom.")
multi("Welche Faktoren können Mutationen auslösen (Mutagene)?", ["UV-Strahlung", "Röntgenstrahlung", "bestimmte Chemikalien, z. B. im Tabakrauch",
      "Mineralwasser", "Vitamin C"], [0, 1, 2],
      "Energiereiche Strahlung und bestimmte Chemikalien schädigen die DNA. Mutationen können aber auch spontan durch Kopierfehler entstehen.",
      "Was schützt man mit Sonnencreme?")
tf("Mutationen in Körperzellen der Haut werden an die Kinder vererbt.", False,
   "Falsch. Vererbt werden nur Mutationen in Keimzellen (Keimbahnmutationen). Mutationen in Körperzellen können aber zum Beispiel Hautkrebs auslösen.",
   "Welche Zellen geben ihre DNA an Kinder weiter?")
mc("Warum schützt man sich mit Sonnencreme und Kleidung vor starker UV-Strahlung?", ["UV-Strahlung kann Mutationen in Hautzellen auslösen und Hautkrebs fördern.",
   "UV-Strahlung färbt die Haare.", "UV-Strahlung verursacht Modifikationen der Blutgruppe.", "UV-Strahlung ist völlig harmlos."], 0,
   "UV-Strahlung schädigt die DNA. Werden die Schäden nicht repariert, können Hautzellen entarten.", "Mutagene Strahlung.")
mc("Welche Folge hat eine Genmutation, bei der ein Basenaustausch dasselbe Codon-Ergebnis liefert, z. B. GGU → GGC (beide Glycin)?",
   ["keine, die Aminosäure bleibt gleich (stumme Mutation)", "ein vorzeitiger Kettenabbruch", "eine ganz neue Proteinfunktion",
    "Verlust eines Chromosoms"], 0,
   "Weil der genetische Code redundant ist, bleiben manche Mutationen ohne Wirkung auf das Protein.", "Beide Codons codieren dieselbe Aminosäure.")
mc("Was ist die Ursache der Sichelzellanämie?", ["eine Genmutation im Hämoglobin-Gen, die eine Aminosäure verändert",
   "ein zusätzliches Chromosom 21", "ein Vitaminmangel", "eine Infektion mit Viren"], 0,
   "Durch einen einzigen Basenaustausch wird an einer Stelle des Hämoglobins Valin statt Glutaminsäure eingebaut. Die roten Blutzellen verformen sich sichelförmig.",
   "Es ist ein einziger Basenaustausch.")
match("Ordne die Chromosomenmutationen ihrer Beschreibung zu.",
      [["Deletion", "Verlust eines Chromosomenstücks"], ["Duplikation", "Verdopplung eines Chromosomenstücks"],
       ["Inversion", "ein Stück wird umgedreht wieder eingebaut"], ["Translokation", "ein Stück wird an ein anderes Chromosom angelagert"]],
      "Solche strukturellen Veränderungen können zu Krankheiten führen, zum Beispiel das Katzenschrei-Syndrom durch eine Deletion an Chromosom 5.",
      "Deletion = löschen.")
mc("Welche Mutation liegt bei Trisomie 21 vor?", ["eine Genommutation: Das Chromosom 21 liegt dreimal vor.",
   "eine Genmutation in einer einzigen Base", "eine Modifikation durch Ernährung", "ein Verlust des Y-Chromosoms"], 0,
   "Menschen mit Trisomie 21 (Down-Syndrom) haben 47 statt 46 Chromosomen. Das Chromosom 21 ist dreifach vorhanden.", "tri = drei.")
mc("Wie entsteht Trisomie 21 meist?", ["Bei der Meiose trennen sich die Chromosomen 21 nicht, eine Keimzelle erhält zwei Chromosomen 21.",
   "Durch Ansteckung während der Schwangerschaft.", "Durch zu viel UV-Strahlung beim Kind.", "Durch eine Modifikation nach der Geburt."], 0,
   "Bei dieser Fehlverteilung (Non-Disjunction) entsteht eine Keimzelle mit 24 Chromosomen. Nach der Befruchtung hat die Zygote 47 Chromosomen.",
   "Es passiert bei der Keimzellbildung.")
short("Wie viele Chromosomen haben die Körperzellen eines Menschen mit Trisomie 21?", ["47", "siebenundvierzig"],
      "46 + 1 zusätzliches Chromosom 21 = 47.", "Eins mehr als normal.")
tf("Die Wahrscheinlichkeit für ein Kind mit Trisomie 21 steigt mit dem Alter der Mutter.", True,
   "Richtig. Mit zunehmendem Alter der Eizellen steigt das Risiko einer Fehlverteilung bei der Meiose. Trisomie 21 tritt aber in jedem Alter spontan auf.",
   "Eizellen sind so alt wie die Frau.")
tf("Trisomie 21 ist eine ansteckende Krankheit.", False,
   "Falsch. Trisomie 21 ist eine spontan entstehende Genommutation. Menschen mit Down-Syndrom können sehr unterschiedlich gefördert werden und ein selbstbestimmtes Leben führen.",
   "Es ist eine Chromosomenveränderung.")
match("Ordne die Erbkrankheiten ihrem Erbgang zu.",
      [["Mukoviszidose", "autosomal-rezessiv"], ["Rot-Grün-Sehschwäche", "gonosomal (X-chromosomal) rezessiv"],
       ["Chorea Huntington", "autosomal-dominant"]],
      "Autosomale Erbgänge betreffen beide Geschlechter gleich, X-chromosomal-rezessive Erbgänge häufiger Männer.", "Wer ist häufiger betroffen?")
mc("Warum sind Männer viel häufiger von der Rot-Grün-Sehschwäche betroffen als Frauen?", ["Männer haben nur ein X-Chromosom, ein rezessives Allel wirkt sich sofort aus.",
   "Männer haben zwei X-Chromosomen.", "Das Gen liegt auf dem Y-Chromosom.", "Frauen können keine Farben unterscheiden."], 0,
   "Frauen haben zwei X-Chromosomen. Ein gesundes Allel auf dem zweiten X kann das veränderte ausgleichen. Männer haben kein zweites X.",
   "XY oder XX?")
mc("Eine Frau ist Konduktorin (Überträgerin) für Hämophilie (XᴴXʰ), ihr Mann ist gesund (XᴴY). Wie groß ist die Wahrscheinlichkeit, dass ein Sohn erkrankt?",
   ["50 %", "25 %", "0 %", "100 %"], 0,
   "Söhne erhalten das Y vom Vater und eines der beiden X der Mutter. Mit 50 % Wahrscheinlichkeit ist es das Xʰ.", "Söhne erben ihr X von der Mutter.")
tf("Ein Vater mit Rot-Grün-Sehschwäche kann diese nicht an seine Söhne vererben.", True,
   "Richtig. Söhne bekommen vom Vater das Y-Chromosom. Das X mit dem veränderten Allel geht nur an die Töchter.", "Was bekommen Söhne vom Vater?")
mc("Was ist die Ursache der Mukoviszidose?", ["ein verändertes Gen für einen Chloridkanal, dadurch entsteht zäher Schleim",
   "ein zusätzliches Chromosom", "ein Vitaminmangel", "eine Infektion mit Bakterien bei der Geburt"], 0,
   "Durch das veränderte CFTR-Gen wird zäher Schleim in Lunge und Verdauungsorganen gebildet. Die Krankheit wird autosomal-rezessiv vererbt.",
   "Es ist ein Kanal in der Zellmembran betroffen.")
multi("Welche Therapiemöglichkeiten gibt es bei Mukoviszidose?", ["Inhalationen und Atemtherapie", "Enzympräparate zur Verdauung",
      "moderne Medikamente, die das veränderte Kanalprotein verbessern", "eine Brille"], [0, 1, 2],
      "Mukoviszidose ist nicht heilbar, aber die Behandlung hat sich stark verbessert. Die Lebenserwartung ist deutlich gestiegen.",
      "Welche Organe sind betroffen?")
mc("Wie wird Phenylketonurie (PKU) behandelt?", ["durch eine eiweißarme, phenylalaninarme Diät von Geburt an", "durch eine Operation am Herzen",
   "durch Antibiotika", "durch eine Brille"], 0,
   "Bei PKU kann die Aminosäure Phenylalanin nicht abgebaut werden. Sie würde das Gehirn schädigen. Wird PKU beim Neugeborenenscreening erkannt, hilft eine Diät.",
   "Der Stoff kommt mit der Nahrung.")
mc("Bei PKU ist ein Enzym defekt. Welches Prinzip zeigt das?", ["Gen → Enzym → Merkmal", "Modifikation → Mutation", "Mitose → Meiose",
   "Fotosynthese → Zellatmung"], 0,
   "Das veränderte Gen führt zu einem funktionslosen Enzym. Dadurch ändert sich der Stoffwechsel und damit das Merkmal.", "Wie wirken Gene?")
match("Ordne die Stammbaum-Symbole zu.",
      [["Quadrat", "männlich"], ["Kreis", "weiblich"], ["ausgefülltes Symbol", "Merkmal ausgeprägt (betroffen)"],
       ["waagerechte Linie zwischen zwei Symbolen", "Elternpaar"]],
      "Mit diesen Symbolen lassen sich Familienstammbäume einheitlich darstellen.", "Quadrat und Kreis stehen für die Geschlechter.")
mc("In einem Stammbaum haben zwei gesunde Eltern ein betroffenes Kind. Welcher Erbgang ist für das Merkmal sicher ausgeschlossen?",
   ["dominanter Erbgang", "rezessiver Erbgang", "autosomaler Erbgang", "Es ist kein Erbgang ausgeschlossen."], 0,
   "Bei dominantem Erbgang müsste mindestens ein Elternteil betroffen sein. Gesunde Eltern mit krankem Kind zeigen: Das Merkmal ist rezessiv, die Eltern sind Überträger.",
   "Dominante Merkmale überspringen keine Generation.")
mc("Ein betroffener Vater hat eine betroffene Tochter, die Mutter ist reinerbig gesund. Welcher der folgenden Erbgänge ist damit ausgeschlossen?",
   ["X-chromosomal-rezessiv", "autosomal-dominant", "X-chromosomal-dominant", "keiner"], 0,
   "Bei X-chromosomal-rezessivem Erbgang müsste die Tochter auch von der Mutter ein verändertes X erhalten haben. Die Mutter ist aber reinerbig gesund.",
   "Die Tochter hat zwei X-Chromosomen.")
tf("Bei einem autosomal-rezessiven Erbgang können betroffene Kinder gesunde Eltern haben.", True,
   "Richtig. Beide Eltern sind dann heterozygote Überträger (Aa). Mit 25 % Wahrscheinlichkeit ist ein Kind aa.", "Die Eltern sind Aa.")
short("Beide Eltern sind heterozygote Überträger der Mukoviszidose (Aa). Mit welcher Wahrscheinlichkeit ist ein Kind erkrankt? (in Prozent, nur Zahl)",
      ["25", "25 %", "25%"],
      "Aa × Aa ergibt AA, Aa, Aa, aa. Nur aa ist erkrankt, das ist ein Viertel.", "Kreuzungsquadrat zeichnen.")
mc("Was versteht man unter Pränataldiagnostik?", ["Untersuchungen des ungeborenen Kindes während der Schwangerschaft",
   "Untersuchungen direkt nach der Geburt", "die Behandlung von Erbkrankheiten im Alter", "die Untersuchung von Pflanzen"], 0,
   "Prä = vor, natal = Geburt. Beispiele sind Ultraschall, Bluttests der Mutter oder die Fruchtwasseruntersuchung.", "prä = vor.")
mc("Welche Methode der Pränataldiagnostik ist mit einem kleinen Risiko für eine Fehlgeburt verbunden?", ["Fruchtwasseruntersuchung (Amniozentese)",
   "Ultraschall", "Blutdruckmessung der Mutter", "Wiegen der Mutter"], 0,
   "Bei der Amniozentese wird mit einer Nadel Fruchtwasser entnommen. Daraus kann man ein Karyogramm erstellen. Der Eingriff birgt ein geringes Risiko.",
   "Es ist ein Eingriff mit einer Nadel.")
tf("Die Ergebnisse von Pränataldiagnostik können Eltern vor schwierige Entscheidungen stellen, deshalb gibt es dazu eine ärztliche Beratung.", True,
   "Richtig. Ärztinnen und Ärzte sowie Beratungsstellen informieren über Methoden, Aussagekraft und mögliche Folgen. Die Entscheidung treffen die Eltern.",
   "Es geht um Information und Beratung.")
mc("Warum wird die Fruchtfliege Drosophila oft als Modellorganismus in der Genetik genutzt?", ["kurze Generationsdauer, viele Nachkommen, wenige Chromosomen, leicht zu halten",
   "Sie hat 46 Chromosomen wie der Mensch.", "Sie lebt viele Jahre.", "Sie vermehrt sich nur ungeschlechtlich."], 0,
   "Drosophila hat nur vier Chromosomenpaare und eine Generationszeit von etwa zwei Wochen. So lassen sich viele Generationen schnell untersuchen.",
   "Was braucht man für schnelle Kreuzungsversuche?")
mc("Wie wird Humaninsulin heute meist hergestellt?", ["von gentechnisch veränderten Bakterien oder Hefen, die das menschliche Insulin-Gen tragen",
   "aus Zuckerrüben", "durch Fotosynthese", "aus Blutspenden"], 0,
   "Das menschliche Insulin-Gen wird in Bakterien eingeschleust. Die Bakterien vermehren sich und bilden große Mengen Insulin für Menschen mit Diabetes.",
   "Mikroorganismen als Fabriken.")
order("Ordne die Schritte der gentechnischen Herstellung von Humaninsulin.",
      ["Insulin-Gen wird aus menschlicher DNA gewonnen", "Ein Plasmid wird mit einem Restriktionsenzym aufgeschnitten",
       "Das Gen wird mit Ligase in das Plasmid eingebaut", "Das Plasmid wird in Bakterien übertragen",
       "Die Bakterien vermehren sich und bilden Insulin", "Insulin wird gereinigt"],
      "Das ist das Grundprinzip des Gentransfers: Gen gewinnen, in einen Vektor einbauen, übertragen, vermehren.", "Erst schneiden, dann kleben.")
match("Ordne die Werkzeuge der Gentechnik ihrer Aufgabe zu.",
      [["Restriktionsenzym", "schneidet DNA an bestimmten Basenfolgen"], ["Ligase", "verknüpft DNA-Stücke miteinander"],
       ["Plasmid", "kleiner DNA-Ring als Transportmittel (Vektor)"]],
      "Diese „Genscheren“ und „Klebstoffe“ ermöglichen es, Gene gezielt zu übertragen.", "Schere, Kleber, Transporter.")
short("Wie heißt der kleine, ringförmige DNA-Abschnitt in Bakterien, der in der Gentechnik als Transportmittel für Gene dient?",
      ["Plasmid", "Plasmide", "Plasmid-Vektor"],
      "Plasmide lassen sich aufschneiden, mit einem fremden Gen bestücken und in Bakterien übertragen.", "Es beginnt mit P.")
mc("Was ist transgener Bt-Mais?", ["Mais mit einem Bakterien-Gen, das ein Gift gegen bestimmte Fraßinsekten bildet",
   "Mais, der durch Kreuzung blauer wurde", "Mais, der ohne Wasser wächst", "Mais, der Fotosynthese im Dunkeln betreibt"], 0,
   "Bt steht für das Bakterium Bacillus thuringiensis. Sein Gen für ein Eiweiß gegen den Maiszünsler wurde in Mais übertragen.",
   "Bt ist der Name eines Bakteriums.")
multi("Welche Argumente werden in der Diskussion über transgene Pflanzen häufig genannt?", ["möglicher Vorteil: weniger Insektizideinsatz",
      "mögliches Risiko: Auswirkungen auf andere Insekten oder Auskreuzung", "möglicher Vorteil: höhere Erträge",
      "Transgene Pflanzen enthalten keine DNA."], [0, 1, 2],
      "Bei der Bewertung wägt man Chancen und Risiken ab. Alle Pflanzen enthalten DNA, auch transgene.", "Eine Aussage ist sachlich falsch.")
tf("Bei der Bewertung gentechnischer Anwendungen sollte man wissenschaftliche Fakten, Chancen, Risiken und Werte unterscheiden.", True,
   "Richtig. Eine sachliche Bewertung trennt, was man weiß, was man befürchtet oder erhofft und welche Werte einem wichtig sind.",
   "Fakten und Meinungen trennen.")
cloze("Eine erbliche Veränderung der DNA heißt ___, eine nicht erbliche, umweltbedingte Veränderung des Phänotyps heißt ___.",
      [["Mutation"], ["Modifikation"]],
      "Mutationen betreffen den Genotyp, Modifikationen nur den Phänotyp.", "Beide beginnen mit M.")
cloze("Bei Trisomie 21 liegt das Chromosom ___ dreimal vor. Es handelt sich um eine ___mutation.",
      [["21", "einundzwanzig"], ["Genom"]],
      "Trisomie 21 ist eine Genommutation, weil sich die Anzahl der Chromosomen ändert.", "Die Zahl steckt im Namen.")
cloze("Frauen, die ein verändertes Allel für Hämophilie auf einem X-Chromosom tragen, aber gesund sind, nennt man ___.",
      [["Konduktorinnen", "Konduktorin", "Überträgerinnen", "Überträgerin"]],
      "Konduktorinnen können das Allel an ihre Kinder weitergeben. Söhne erkranken dann mit 50 % Wahrscheinlichkeit.", "Überträgerin.")
mc("Welche Chromosomen-Kombination liegt beim Klinefelter-Syndrom vor?", ["XXY", "X0", "XYY", "XX"], 0,
   "Beim Klinefelter-Syndrom liegt ein zusätzliches X-Chromosom bei Männern vor (47, XXY). Es ist eine Genommutation der Gonosomen.",
   "Ein X zu viel bei Männern.")
mc("Welche Chromosomen-Kombination liegt beim Turner-Syndrom vor?", ["X0 (nur ein X-Chromosom)", "XXY", "XXX", "XY"], 0,
   "Beim Turner-Syndrom fehlt ein Gonosom, betroffene Frauen haben nur ein X-Chromosom (45, X0).", "Ein Gonosom fehlt.")
free("Erkläre, warum die Rot-Grün-Sehschwäche bei Männern häufiger vorkommt als bei Frauen.",
     "Das Gen liegt auf dem X-Chromosom und das veränderte Allel ist rezessiv. Männer haben nur ein X-Chromosom, deshalb zeigt sich ein "
     "verändertes Allel bei ihnen immer. Frauen haben zwei X-Chromosomen. Sie sind nur betroffen, wenn beide X das veränderte Allel tragen.",
     ["Gen auf dem X-Chromosom", "rezessiv", "Männer XY, Frauen XX richtig begründet"])
free("Nenne je ein Argument für und gegen den Anbau von transgenem Bt-Mais und bilde dir ein begründetes Urteil.",
     "Dafür: Der Mais schützt sich selbst gegen den Maiszünsler, dadurch kann weniger Insektizid gespritzt werden. Dagegen: Das Bt-Gift könnte "
     "auch andere Insekten schädigen, und Schädlinge können resistent werden. Urteil: zum Beispiel Anbau nur mit Begleitforschung und Regeln, "
     "da Chancen und Risiken abgewogen werden müssen.",
     ["ein sachliches Pro-Argument", "ein sachliches Contra-Argument", "begründetes eigenes Urteil"])


more("humangenetik")
order("Ordne die Mutationstypen nach der Größe des betroffenen Erbguts, vom kleinsten zum größten.",
      ["Genmutation (einzelne Base)", "Chromosomenmutation (Chromosomenabschnitt)", "Genommutation (ganzes Chromosom oder Chromosomensatz)"],
      "Genmutationen betreffen einzelne Basen, Chromosomenmutationen größere Abschnitte, Genommutationen die Zahl der Chromosomen.",
      "Gen, Chromosom, Genom.")
mc("Ein Gärtner zieht aus einem Löwenzahn zwei Hälften der Wurzel. Eine wächst im Tal, eine im Gebirge. Die Gebirgspflanze bleibt klein. Was zeigt der Versuch?",
   ["Gleiche Erbanlagen können je nach Umwelt unterschiedliche Phänotypen hervorbringen.", "Im Gebirge entstehen Mutationen.",
    "Die Pflanzen haben verschiedene Genotypen.", "Kleinwuchs wird an die Nachkommen vererbt."], 0,
   "Beide Hälften sind genetisch gleich. Die Unterschiede sind Modifikationen, die durch Temperatur, Licht und Boden entstehen.",
   "Die Pflanzen stammen von derselben Wurzel.")



# ------------------------------------------------------------------ Kl. 10: Evolution
TOPICS.append({"id": "evolution", "name": "Evolution und Evolution des Menschen", "grade": "10"})
topic("evolution")
multi("Welche Evolutionsfaktoren nennt die Synthetische Evolutionstheorie?", ["Mutation", "Rekombination", "Selektion", "Gendrift",
      "Isolation", "Modifikation"], [0, 1, 2, 3, 4],
      "Mutation, Rekombination, Selektion, Gendrift und Isolation verändern den Genpool einer Population. Modifikationen sind nicht erblich und daher kein Evolutionsfaktor.",
      "Ein Begriff ist nicht erblich.")
match("Ordne jedem Evolutionsfaktor seine Wirkung zu.",
      [["Mutation", "erzeugt neue Allele"], ["Rekombination", "mischt vorhandene Allele neu"], ["Selektion", "begünstigt besser angepasste Individuen"],
       ["Gendrift", "zufällige Veränderung der Allelhäufigkeit in kleinen Populationen"], ["Isolation", "unterbricht den Genfluss zwischen Populationen"]],
      "Mutation und Rekombination schaffen Vielfalt, Selektion und Gendrift verändern die Häufigkeiten, Isolation trennt Genpools.",
      "Welcher Faktor wirkt zufällig?")
mc("Was versteht man unter dem Genpool einer Population?", ["die Gesamtheit aller Allele aller Individuen einer Population",
   "alle Gene eines einzelnen Individuums", "ein Schwimmbad für Forschung", "die Chromosomen einer Keimzelle"], 0,
   "Evolution bedeutet aus Sicht der Synthetischen Theorie: Die Häufigkeit von Allelen im Genpool verändert sich über Generationen.",
   "Pool = Gesamtheit, Vorrat.")
mc("Welche Definition entspricht dem populationsgenetischen Artbegriff?", ["Eine Art ist eine Fortpflanzungsgemeinschaft, deren Mitglieder fruchtbare Nachkommen zeugen können.",
   "Eine Art umfasst alle Tiere, die gleich aussehen.", "Eine Art besteht aus allen Tieren eines Lebensraums.", "Eine Art sind alle Tiere mit gleicher Nahrung."], 0,
   "Entscheidend ist, ob sich Individuen unter natürlichen Bedingungen miteinander fortpflanzen und fruchtbare Nachkommen haben können.",
   "Es geht um Fortpflanzung.")
tf("Pferd und Esel gehören zu verschiedenen Arten, obwohl sie gemeinsam Nachkommen (Maultiere) zeugen können.", True,
   "Richtig. Maultiere sind fast immer unfruchtbar. Nach dem populationsgenetischen Artbegriff sind Pferd und Esel deshalb verschiedene Arten.",
   "Sind Maultiere fruchtbar?")
mc("Was versteht man unter Selektion?", ["Individuen mit vorteilhaften Merkmalen überleben häufiger und haben mehr Nachkommen.",
   "Alle Individuen haben immer gleich viele Nachkommen.", "Lebewesen verändern sich gezielt, weil sie es brauchen.", "Neue Allele entstehen durch Strahlung."], 0,
   "Durch Selektion werden vorteilhafte Allele über Generationen häufiger. Entscheidend ist der Fortpflanzungserfolg.",
   "Selektion = Auslese.")
mc("Warum werden Bakterien gegen Antibiotika resistent?", ["Durch zufällige Mutationen sind einige resistent, sie überleben die Behandlung und vermehren sich.",
   "Die Bakterien lernen, das Antibiotikum zu vertragen.", "Das Antibiotikum verwandelt die Bakterien gezielt.", "Resistenz entsteht durch Modifikation."], 0,
   "Das Antibiotikum wirkt als Selektionsfaktor: Empfindliche Bakterien sterben, resistente bleiben übrig. Deshalb Antibiotika nur nach ärztlicher Verordnung und vollständig einnehmen.",
   "Mutation und Selektion.")
tf("Lebewesen verändern sich in der Evolution gezielt, weil sie ein Merkmal brauchen.", False,
   "Falsch. Mutationen entstehen zufällig und ungerichtet. Erst die Selektion begünstigt die Varianten, die zufällig besser angepasst sind.",
   "Sind Mutationen gerichtet?")
mc("Wie erklärte Lamarck den langen Hals der Giraffe?", ["Durch ständiges Strecken wurde der Hals länger und diese Veränderung wurde vererbt.",
   "Giraffen mit zufällig längeren Hälsen hatten mehr Nachkommen.", "Durch Gendrift.", "Durch eine einzelne Mutation in einem Jahr."], 0,
   "Lamarck nahm eine Vererbung erworbener Eigenschaften an. Diese Annahme gilt heute als widerlegt.", "Lamarck dachte an Gebrauch.")
mc("Wie erklärt die Theorie Darwins den langen Hals der Giraffe?", ["Unter den Vorfahren gab es Variation. Tiere mit längerem Hals erreichten mehr Futter und hatten mehr Nachkommen.",
   "Die Tiere streckten ihren Hals so lange, bis er länger wurde.", "Gott gab ihnen lange Hälse.", "Der Hals wuchs durch gutes Futter."], 0,
   "Darwin erklärte Evolution durch Variabilität, Überproduktion von Nachkommen und natürliche Auslese.", "Variation und Auslese.")
mc("In welchem Jahr veröffentlichte Charles Darwin sein Hauptwerk „Über die Entstehung der Arten“?", ["1859", "1759", "1953", "1905"], 0,
   "Darwin veröffentlichte 1859 seine Theorie der Evolution durch natürliche Selektion. Er stützte sich unter anderem auf Beobachtungen seiner Weltreise mit der Beagle.",
   "Mitte des 19. Jahrhunderts.")
order("Ordne die Grundgedanken von Darwins Selektionstheorie.",
      ["Lebewesen erzeugen mehr Nachkommen, als überleben können", "Die Nachkommen unterscheiden sich in ihren Merkmalen (Variabilität)",
       "Es kommt zum Konkurrenzkampf um Ressourcen", "Besser angepasste Individuen überleben häufiger und pflanzen sich fort",
       "Ihre Merkmale werden in der Population häufiger"],
      "Überproduktion, Variabilität, Konkurrenz und Selektion führen über viele Generationen zu Angepasstheit.", "Am Ende steht die Veränderung der Population.")
mc("Was versteht man unter Gendrift?", ["zufällige Veränderung von Allelhäufigkeiten, besonders in kleinen Populationen",
   "gezielte Auslese durch Fressfeinde", "das Wandern von Genen zwischen Chromosomen", "die Entstehung neuer Allele durch Strahlung"], 0,
   "Zum Beispiel überleben nach einer Naturkatastrophe zufällig nur wenige Individuen (Flaschenhalseffekt) oder wenige besiedeln eine Insel (Gründereffekt).",
   "Drift = Treiben, zufällig.")
match("Ordne die Beispiele zu.",
      [["Wenige Vögel besiedeln eine neue Insel.", "Gründereffekt (Gendrift)"], ["Ein Sturm tötet zufällig 90 % einer kleinen Population.", "Flaschenhalseffekt (Gendrift)"],
       ["Dunkle Birkenspanner werden auf rußigen Stämmen seltener gefressen.", "Selektion"]],
      "Bei Gendrift entscheidet der Zufall, bei Selektion die Angepasstheit.", "Zufall oder Vorteil?")
mc("Welche Rolle spielt die Isolation bei der Artbildung?", ["Sie verhindert den Genaustausch, sodass sich getrennte Populationen unabhängig verändern.",
   "Sie erzeugt neue Allele.", "Sie verhindert Mutationen.", "Sie macht alle Individuen gleich."], 0,
   "Ohne Genfluss können sich die Genpools zweier Populationen so weit auseinanderentwickeln, dass neue Arten entstehen.",
   "Kein Austausch mehr.")
order("Ordne die Schritte der Artbildung durch geografische Isolation.",
      ["Eine Population wird durch ein Gebirge, Meer oder Fluss getrennt", "Es findet kein Genaustausch mehr statt",
       "Mutation, Selektion und Gendrift verändern die Genpools unterschiedlich", "Es entsteht eine Fortpflanzungsbarriere",
       "Zwei getrennte Arten sind entstanden"],
      "So entstanden zum Beispiel die verschiedenen Darwinfinken auf den Galapagosinseln.", "Zuerst kommt die Trennung.")
mc("Was zeigen die Darwinfinken auf den Galapagosinseln?", ["Aus einer Stammart entstanden durch Anpassung an verschiedene Nahrung viele Arten mit unterschiedlichen Schnäbeln.",
   "Alle Finken sind gleich geblieben.", "Finken verändern ihren Schnabel durch Training.", "Vögel können nicht evolvieren."], 0,
   "Diese Auffächerung in viele Arten nennt man adaptive Radiation.", "Achte auf die Schnäbel.")
mc("Was sind Fossilien?", ["Überreste oder Spuren von Lebewesen aus früheren Erdzeitaltern", "heute lebende seltene Tiere",
   "künstlich hergestellte Modelle", "Kristalle im Gestein"], 0,
   "Versteinerungen, Abdrücke oder in Bernstein eingeschlossene Insekten zeigen, wie Lebewesen früher aussahen.", "Versteinerungen.")
tf("In tieferen Gesteinsschichten findet man in der Regel ältere Fossilien als in höheren Schichten.", True,
   "Richtig. Gesteinsschichten lagern sich nacheinander ab. Ungestörte untere Schichten sind älter.", "Was liegt unten in einem Stapel Zeitungen?")
mc("Warum ist der Urvogel Archaeopteryx eine Mosaikform (Brückentier)?", ["Er hat Merkmale von Reptilien (Zähne, Schwanzwirbelsäule) und Vögeln (Federn).",
   "Er ist halb Fisch, halb Säugetier.", "Er ist der Vorfahre aller Säugetiere.", "Er lebt heute noch."], 0,
   "Mosaikformen vereinen Merkmale zweier Tiergruppen und belegen deren Verwandtschaft.", "Federn und Zähne.")
mc("Was sind homologe Organe?", ["Organe mit gleichem Grundbauplan aufgrund gemeinsamer Abstammung, auch wenn sie verschiedene Funktionen haben",
   "Organe mit gleicher Funktion, aber verschiedenem Bauplan", "Organe, die nur bei Pflanzen vorkommen", "Organe, die durch Modifikation entstehen"], 0,
   "Beispiel: Der Arm des Menschen, der Flügel einer Fledermaus und die Flosse eines Wals haben dieselben Knochen.", "Gleiche Herkunft.")
mc("Was sind konvergente (analoge) Organe?", ["Organe mit ähnlicher Funktion und Form, die unabhängig voneinander entstanden sind",
   "Organe mit gleichem Bauplan aus gemeinsamer Abstammung", "Organe ohne Funktion", "Organe, die nur Säugetiere haben"], 0,
   "Beispiel: Die Flügel von Vögeln und Insekten dienen dem Fliegen, sind aber völlig verschieden gebaut. Sie zeigen ähnliche Anpassung, keine nahe Verwandtschaft.",
   "Gleiche Funktion, andere Herkunft.")
match("Ordne die Beispiele zu: Homologie oder Konvergenz?",
      [["Vorderbein der Katze und Flügel der Fledermaus", "Homologie"], ["Flügel des Vogels und Flügel der Biene", "Konvergenz"]],
      "Homologie zeigt Verwandtschaft, Konvergenz nur ähnliche Anpassung an ähnliche Lebensweise.", "Gleiche Knochen oder nur gleiche Funktion?")
tf("Die stromlinienförmige Körperform von Hai und Delfin ist ein Beispiel für Konvergenz.", True,
   "Richtig. Hai (Fisch) und Delfin (Säugetier) sind nicht näher verwandt. Ihre ähnliche Form ist eine Anpassung an das schnelle Schwimmen.",
   "Fisch und Säugetier.")
mc("Was versteht man unter Archäogenetik?", ["die Untersuchung von DNA aus fossilen Funden und den Vergleich mit heutigen Lebewesen",
   "das Ausgraben von Tempeln", "die Züchtung neuer Pflanzensorten", "die Untersuchung von Steinen"], 0,
   "Aus Knochen von Neandertalern konnte DNA gewonnen werden. Der Vergleich zeigt zum Beispiel, dass viele heutige Menschen einen kleinen Anteil Neandertaler-DNA tragen.",
   "Archäo = alt.")
tf("Viele heute lebende Menschen außerhalb Afrikas tragen einen kleinen Anteil Neandertaler-DNA in ihrem Erbgut.", True,
   "Richtig. Das zeigen Untersuchungen alter DNA. Svante Pääbo erhielt dafür 2022 den Nobelpreis für Physiologie oder Medizin.",
   "Es gab Kontakte zwischen den Gruppen.")
mc("Welche heute lebende Art ist mit dem Menschen am nächsten verwandt?", ["Schimpanse (und Bonobo)", "Gorilla", "Orang-Utan", "Makake"], 0,
   "Mensch und Schimpanse hatten vor etwa 6 bis 7 Millionen Jahren gemeinsame Vorfahren. Sie stimmen in rund 98 % ihrer DNA-Sequenz überein.",
   "Der Mensch stammt nicht vom Schimpansen ab, aber …")
tf("Der Mensch stammt vom heutigen Schimpansen ab.", False,
   "Falsch. Mensch und Schimpanse haben gemeinsame Vorfahren. Beide Linien haben sich seit der Trennung eigenständig weiterentwickelt.",
   "Gemeinsame Vorfahren sind etwas anderes.")
mc("Was zeigt ein Kladogramm?", ["die Verwandtschaftsbeziehungen von Arten in Form einer Verzweigung", "den Körperbau eines Tieres",
   "die Nahrungskette eines Waldes", "den Chromosomensatz einer Zelle"], 0,
   "Jede Verzweigung steht für einen gemeinsamen Vorfahren. Je später sich zwei Linien trennen, desto näher sind sie verwandt.",
   "Klados = Zweig.")
order("Ordne die Hominiden nach der Zeit ihres ersten Auftretens, vom ältesten zum jüngsten.",
      ["Australopithecus afarensis („Lucy“)", "Homo erectus", "Homo neanderthalensis", "Homo sapiens"],
      "Australopithecus lebte vor über 3 Millionen Jahren, Homo erectus ab knapp 2 Millionen Jahren, Neandertaler und Homo sapiens erst in den letzten Hunderttausenden Jahren.",
      "Lucy ist am ältesten.")
multi("Welche Merkmale kennzeichnen die Menschwerdung (Hominisation)?", ["aufrechter Gang", "Vergrößerung des Gehirns", "Werkzeugherstellung",
      "Sprache und Kultur", "Rückbildung des Daumens"], [0, 1, 2, 3],
      "Der Daumen wurde nicht zurückgebildet, sondern er ist beim Menschen besonders gut gegenüberstellbar (Präzisionsgriff).",
      "Der Mensch hat einen besonders beweglichen Daumen.")
mc("Wo entstand der moderne Mensch (Homo sapiens) nach heutigem Wissensstand?", ["in Afrika", "in Europa", "in Australien", "in Südamerika"], 0,
   "Die ältesten Funde von Homo sapiens stammen aus Afrika und sind etwa 300 000 Jahre alt. Von dort breitete er sich über die Welt aus (Out-of-Africa).",
   "Out of …")
tf("Neue Fossilfunde und DNA-Analysen können das Bild von der Evolution des Menschen verändern.", True,
   "Richtig. Wissenschaftliche Erkenntnisse sind vorläufig. Neue Funde haben zum Beispiel das Alter von Homo sapiens weiter zurückdatiert.",
   "Wissenschaft ist vorläufig.")
mc("Was versteht man unter kultureller Evolution?", ["die Weitergabe von Wissen, Fähigkeiten und Traditionen durch Lernen und Lehren",
   "die Vererbung von Merkmalen über die DNA", "die Veränderung der Chromosomenzahl", "die Entstehung neuer Arten durch Isolation"], 0,
   "Kulturelle Evolution läuft viel schneller als biologische Evolution, zum Beispiel bei Feuernutzung, Ackerbau, Schrift oder Technik.",
   "Lernen statt Vererben.")
mc("Welche Erkenntnis hält die Jenaer Erklärung (2019) aus Sicht der Biologie fest?", ["Es gibt beim Menschen keine biologisch begründbaren „Rassen“.",
   "Menschen lassen sich in klar getrennte Rassen einteilen.", "Die Hautfarbe bestimmt die Intelligenz.", "Menschen haben je nach Herkunft unterschiedlich viele Chromosomen."], 0,
   "Die genetischen Unterschiede innerhalb einer Gruppe sind meist größer als zwischen Gruppen. Merkmale wie die Hautfarbe ändern sich fließend und betreffen nur wenige Gene.",
   "Was sagen genetische Daten?")
tf("Die genetische Vielfalt innerhalb einer Bevölkerungsgruppe ist meist größer als die Unterschiede zwischen verschiedenen Gruppen.", True,
   "Richtig. Deshalb lassen sich Menschen biologisch nicht sinnvoll in „Rassen“ einteilen. Alle heutigen Menschen gehören zur Art Homo sapiens.",
   "Vergleiche innerhalb und zwischen Gruppen.")
mc("Wie lässt sich die helle Hautfarbe vieler Menschen in nördlichen Breiten evolutionsbiologisch erklären?",
   ["Bei wenig Sonnenlicht ist helle Haut vorteilhaft für die Bildung von Vitamin D.", "Menschen im Norden waschen sich häufiger.",
    "Kälte bleicht die Haut dauerhaft.", "Helle Haut schützt besser vor UV-Strahlung."], 0,
   "Die Hautfarbe ist eine Anpassung an die UV-Strahlung: Dunkle Haut schützt in sonnigen Regionen, helle Haut ermöglicht bei wenig Licht genug Vitamin-D-Bildung.",
   "Vitamin D braucht UV-Licht.")
cloze("Nach der Synthetischen Evolutionstheorie verändert sich in der Evolution die Häufigkeit von ___ im ___ einer Population.",
      [["Allelen", "Allele", "Genen"], ["Genpool"]],
      "Evolution ist die Veränderung des Genpools über Generationen.", "Ein Wort enthält „Pool“.")
cloze("Organe mit gleichem Grundbauplan aufgrund gemeinsamer Abstammung heißen ___, ähnliche Organe ohne nahe Verwandtschaft heißen ___.",
      [["homolog", "homologe Organe", "homologe"], ["analog", "konvergent", "analoge Organe", "analoge", "konvergente"]],
      "Homologie belegt Verwandtschaft, Analogie (Konvergenz) zeigt ähnliche Anpassung.", "homo = gleich.")
cloze("Fossile Lebewesen mit Merkmalen zweier Tiergruppen nennt man ___. Ein bekanntes Beispiel ist der Urvogel ___.",
      [["Mosaikformen", "Brückentiere", "Mosaikform", "Brückentier", "Übergangsformen"], ["Archaeopteryx", "Archäopteryx"]],
      "Archaeopteryx zeigt Merkmale von Reptilien und Vögeln.", "Der Urvogel lebte im Jura.")
mc("Welche Aussage beschreibt Angepasstheit richtig?", ["Sie ist das Ergebnis eines langen Evolutionsprozesses, nicht die Absicht eines Lebewesens.",
   "Ein Lebewesen passt sich absichtlich innerhalb seines Lebens genetisch an.", "Angepasstheit entsteht durch Modifikation und wird vererbt.",
   "Angepasstheit ist bei allen Arten gleich."], 0,
   "Man spricht in der Biologie lieber von Angepasstheit als von Anpassung, um zu betonen: Es ist ein Ergebnis der Evolution.",
   "Ergebnis, nicht Absicht.")
mc("Was ist die sexuelle Selektion?", ["Auslese durch die Partnerwahl, z. B. bevorzugen Weibchen Männchen mit auffälligen Merkmalen",
   "Auslese durch Fressfeinde", "Auslese durch Kälte", "zufällige Veränderung der Allelhäufigkeit"], 0,
   "Das prächtige Rad des Pfaus ist ein Beispiel. Es lockt Weibchen an, auch wenn es Fressfeinde anzieht.", "Denk an den Pfau.")
tf("Mutationen sind für die Evolution wichtig, weil sie neue Allele und damit neue Variabilität schaffen.", True,
   "Richtig. Ohne Mutationen gäbe es keine neuen Allele, auf die die Selektion wirken könnte.", "Woher kommen neue Allele?")
mc("Birkenspanner kommen in einer hellen und einer dunklen Form vor. In der Industriezeit wurden die dunklen auf rußgeschwärzten Bäumen häufiger. Was erklärt das?",
   ["Selektion durch Vögel: Die jeweils besser getarnte Form wurde seltener gefressen.", "Der Ruß färbte die Falter dunkel.",
    "Die Falter wollten sich anpassen.", "Gendrift durch einen Sturm."], 0,
   "Auf dunklen Stämmen waren dunkle Falter besser getarnt. Nach der Luftreinhaltung wurden die hellen Falter wieder häufiger.",
   "Wer frisst Falter?")
free("Erkläre mit der Synthetischen Evolutionstheorie, wie aus einer Vogelart auf dem Festland zwei Arten auf verschiedenen Inseln entstehen können.",
     "Einige Vögel gelangen auf eine Insel und sind dann geografisch isoliert, es findet kein Genfluss mehr statt. Auf Insel und Festland entstehen "
     "unterschiedliche Mutationen, Rekombination und Gendrift wirken, und durch unterschiedliche Umweltbedingungen werden andere Merkmale selektiert. "
     "Über viele Generationen werden die Genpools so verschieden, dass sich die Vögel nicht mehr miteinander fortpflanzen können. Zwei Arten sind entstanden.",
     ["Isolation", "Mutation/Rekombination/Gendrift/Selektion", "Fortpflanzungsbarriere als Kriterium für neue Art"])
free("Erläutere den Unterschied zwischen Homologie und Konvergenz an je einem Beispiel.",
     "Homologe Organe haben denselben Grundbauplan, weil sie von einem gemeinsamen Vorfahren stammen, zum Beispiel die Vordergliedmaßen von Mensch, "
     "Fledermaus und Wal. Konvergente Organe sehen ähnlich aus oder haben dieselbe Funktion, sind aber unabhängig entstanden, zum Beispiel die Flügel "
     "von Vogel und Schmetterling.",
     ["Homologie richtig mit Beispiel", "Konvergenz richtig mit Beispiel"])


more("evolution")
short("Wie heißt der englische Naturforscher, der 1859 die Theorie der Evolution durch natürliche Selektion veröffentlichte? (Nachname)",
      ["Darwin", "Charles Darwin"],
      "Charles Darwin begründete mit seinem Buch über die Entstehung der Arten die moderne Abstammungslehre. Alfred Russel Wallace kam unabhängig zu ähnlichen Ideen.",
      "Er reiste mit der Beagle zu den Galapagosinseln.")
short("Wie heißt die Gesamtheit aller Allele einer Population mit einem Fachbegriff?", ["Genpool", "Gen-Pool", "der Genpool"],
      "Evolution verändert die Allelhäufigkeiten im Genpool.", "Ein englisches Wort für Becken steckt darin.")
short("Wie nennt man versteinerte Überreste oder Spuren von Lebewesen aus der Vorzeit?", ["Fossilien", "Fossil", "Fossile", "Versteinerungen"],
      "Fossilien sind wichtige Belege für die Evolution. Sie zeigen, wie sich Lebewesen über lange Zeiträume verändert haben.",
      "Vom lateinischen fossilis = ausgegraben.")


# ================================================================== Qualifikationsphase (Kl. 11/12)
TOPICS.append({"id": "q_membran", "name": "Cytologie: Zelle, Biomembran und Stofftransport", "grade": "11/12"})
topic("q_membran")
mc("Welches Merkmal unterscheidet eine Prokaryotenzelle (Procyte) grundlegend von einer Eukaryotenzelle (Eucyte)?",
   ["Sie besitzt keinen von einer Hülle umgebenen Zellkern.", "Sie besitzt keine Zellmembran.", "Sie besitzt keine Ribosomen.", "Sie besitzt keine DNA."], 0,
   "Bei Procyten liegt die DNA frei im Cytoplasma (Kernäquivalent, Nucleoid). Zellmembran, Ribosomen und DNA haben beide Zelltypen.",
   "Der Name Eukaryot bedeutet „mit echtem Kern“.")
mc("Welche Aussage zur Größe stimmt in der Regel?",
   ["Eucyten sind meist deutlich größer als Procyten.", "Procyten sind meist deutlich größer als Eucyten.", "Beide Zelltypen sind etwa gleich groß.", "Procyten sind immer mit bloßem Auge sichtbar."], 0,
   "Procyten messen meist 1 bis 5 µm, Eucyten oft 10 bis 100 µm.", "Denke an Bakterien und Zellen deines Körpers im Vergleich.")
multi("Welche Strukturen kommen in typischen Eucyten, aber NICHT in Bakterienzellen vor?",
      ["Mitochondrien", "Endoplasmatisches Reticulum", "Golgi-Apparat", "Ribosomen", "Zellmembran", "Plasmid"], [0, 1, 2],
      "Membranumhüllte Organellen (Kompartimente) sind typisch für Eucyten. Ribosomen und Zellmembran haben auch Bakterien, Plasmide gibt es vor allem bei Bakterien.")
mc("Was versteht man unter Kompartimentierung der Eucyte?",
   ["die Aufteilung der Zelle in membranumgrenzte Reaktionsräume", "die Teilung der Zelle in zwei Tochterzellen", "die Aufnahme von Stoffen durch Vesikel", "das Wachstum der Zellwand"], 0,
   "Durch Membranen entstehen getrennte Räume mit eigenem Milieu, in denen unterschiedliche Reaktionen gleichzeitig ablaufen können, ohne sich zu stören.")
tf("Die Kompartimentierung ermöglicht es, dass in einer Zelle gleichzeitig Reaktionen mit gegensätzlichen Milieubedingungen ablaufen.", True,
   "Richtig. Zum Beispiel arbeiten Lysosomen im sauren Milieu, während das Cytoplasma etwa neutral ist.")
mc("Welches Modell beschreibt den Aufbau der Biomembran?",
   ["Flüssig-Mosaik-Modell", "Schlüssel-Schloss-Modell", "Doppelhelix-Modell", "Gleitfilament-Modell"], 0,
   "Im Flüssig-Mosaik-Modell schwimmen Proteine wie ein Mosaik in der beweglichen Lipiddoppelschicht.")
mc("Wie sind die Phospholipide in der Biomembran angeordnet?",
   ["als Doppelschicht, Köpfe nach außen, Schwänze nach innen", "als Doppelschicht, Köpfe nach innen, Schwänze nach außen", "als einfache Schicht mit allen Köpfen nach außen", "ungeordnet im Cytoplasma verteilt"], 0,
   "Die hydrophilen Köpfe zeigen zum wässrigen Milieu, die hydrophoben Fettsäureschwänze liegen im Membraninneren.",
   "Hydrophil = wasserliebend.")
mc("Welche Eigenschaft hat der Kopf eines Phospholipids?",
   ["hydrophil (wasserlöslich)", "hydrophob (wasserabweisend)", "lipophil (fettlöslich)", "unpolar"], 0,
   "Der Phosphatrest mit Glycerin ist polar und wechselwirkt mit Wasser, die Fettsäureschwänze sind unpolar.")
cloze("Phospholipide haben einen ___ Kopf und zwei ___ Fettsäureschwänze.",
      [["hydrophilen", "hydrophil", "polaren", "wasserliebenden"], ["hydrophoben", "hydrophob", "unpolaren", "wasserabweisenden"]],
      "Diese Doppelnatur (amphiphil) ist die Grundlage der Lipiddoppelschicht.")
multi("Welche Bestandteile findet man in der Biomembran?",
      ["Phospholipide", "Membranproteine", "Cholesterin (bei Tieren)", "Glykoproteine", "Cellulosefasern", "DNA-Doppelhelix"], [0, 1, 2, 3],
      "Cellulose bildet die Zellwand außerhalb der Membran, DNA liegt im Kern oder Nucleoid.")
mc("Welche Aufgabe haben Kanal- und Carrierproteine in der Membran?",
   ["Sie ermöglichen den Durchtritt bestimmter Stoffe.", "Sie speichern Erbinformation.", "Sie bilden Energie aus Licht.", "Sie bauen Proteine zusammen."], 0,
   "Transportproteine machen die Membran selektiv permeabel: Nur bestimmte Teilchen kommen hindurch.")
mc("Was bedeutet „selektiv permeabel“ für die Biomembran?",
   ["Sie lässt manche Stoffe leichter durch als andere.", "Sie lässt alle Stoffe ungehindert durch.", "Sie lässt keinerlei Stoffe durch.", "Sie lässt nur Wasser durch."], 0,
   "Kleine unpolare Moleküle und Wasser passieren leicht, große oder geladene Teilchen brauchen Transportproteine.")
tf("Geladene Ionen wie Na⁺ können die Lipiddoppelschicht ohne Transportprotein leicht durchdringen.", False,
   "Falsch. Das unpolare Membraninnere ist für Ionen eine Barriere, sie brauchen Kanäle oder Pumpen.")
mc("Was ist Diffusion?",
   ["die selbstständige Teilchenbewegung vom Ort höherer zum Ort niedrigerer Konzentration", "der Transport gegen ein Konzentrationsgefälle unter ATP-Verbrauch", "die Aufnahme fester Partikel durch Einstülpung", "die Teilung des Zellkerns"], 0,
   "Diffusion beruht auf der ungerichteten Wärmebewegung der Teilchen und führt zum Konzentrationsausgleich. Sie benötigt keine Energie von der Zelle.")
mc("Was versteht man unter Osmose?",
   ["Diffusion von Wasser durch eine selektiv permeable Membran", "Diffusion von Gasen in die Luft", "aktiver Ionentransport mit ATP", "Auflösung der Zellwand"], 0,
   "Wasser strömt durch die Membran in Richtung der höher konzentrierten Lösung, wenn gelöste Teilchen die Membran nicht passieren können.")
mc("Eine Zelle liegt in einer Lösung, deren Teilchenkonzentration höher ist als im Zellinneren. Wie nennt man diese Außenlösung?",
   ["hypertonisch", "hypotonisch", "isotonisch", "osmoneutral"], 0,
   "Hypertonisch: mehr gelöste Teilchen als in der Zelle. Wasser verlässt die Zelle.", "hyper = über, hypo = unter.")
mc("Was passiert mit einer tierischen Zelle (z. B. rotem Blutkörperchen) in destilliertem Wasser?",
   ["Sie nimmt Wasser auf, schwillt an und kann platzen.", "Sie schrumpft.", "Sie bleibt unverändert.", "Sie bildet eine Zellwand."], 0,
   "Destilliertes Wasser ist hypotonisch gegenüber der Zelle. Wasser strömt hinein. Ohne Zellwand platzt die Zelle (Hämolyse).")
mc("Was ist Plasmolyse?",
   ["Das Ablösen des Protoplasten von der Zellwand bei Wasserverlust der Pflanzenzelle", "Das Aufplatzen einer tierischen Zelle", "Die Aufnahme von Wasser durch Wurzelhaare", "Die Neubildung der Zellwand"], 0,
   "In hypertonischer Lösung verliert die Vakuole Wasser, der Protoplast schrumpft und löst sich von der Zellwand.")
mc("Wie nennt man die Rückkehr einer plasmolysierten Pflanzenzelle in den Normalzustand nach Zugabe von Wasser?",
   ["Deplasmolyse", "Hämolyse", "Endocytose", "Turgorverlust"], 0,
   "Durch Wasseraufnahme dehnt sich der Protoplast wieder aus und legt sich an die Zellwand.")
mc("Welche Rolle hat der Turgor in Pflanzenzellen?",
   ["Der Druck des Protoplasten gegen die Zellwand stabilisiert krautige Pflanzenteile.", "Er bildet ATP.", "Er transportiert Zucker in Vesikeln.", "Er bestimmt die Zellkernteilung."], 0,
   "Bei ausreichend Wasser ist die Zelle prall (turgeszent). Welken entsteht bei Turgorverlust.")
tf("In einer isotonischen Lösung kommt es netto zu keiner Wasserbewegung in oder aus der Zelle.", True,
   "Richtig. Gleich viele Wasserteilchen strömen in beide Richtungen (dynamisches Gleichgewicht).")
mc("Wodurch unterscheiden sich einfache und erleichterte Diffusion?",
   ["Bei der erleichterten Diffusion helfen Kanal- oder Carrierproteine, beide laufen ohne ATP ab.", "Erleichterte Diffusion braucht ATP.", "Einfache Diffusion läuft gegen das Konzentrationsgefälle.", "Es gibt keinen Unterschied."], 0,
   "Beide Formen folgen dem Konzentrationsgefälle. Bei der erleichterten Diffusion passieren Teilchen (z. B. Glucose, Ionen) über Proteine.")
mc("Was kennzeichnet aktiven Transport?",
   ["Transport gegen das Konzentrationsgefälle unter Energieverbrauch", "Transport mit dem Konzentrationsgefälle ohne Energie", "Transport nur von Wasser", "Transport ausschließlich in Vesikeln"], 0,
   "Für den Transport gegen das Gefälle wird meist ATP gespalten.")
mc("Welche Funktion hat die Natrium-Kalium-Pumpe?",
   ["Sie transportiert Na⁺ aus der Zelle und K⁺ in die Zelle unter ATP-Verbrauch.", "Sie transportiert Na⁺ in die Zelle und K⁺ heraus ohne Energie.", "Sie pumpt Wasser durch die Membran.", "Sie baut ATP auf."], 0,
   "Pro Zyklus werden 3 Na⁺ nach außen und 2 K⁺ nach innen befördert. So entsteht ein Ionengefälle (wichtig für das Ruhepotenzial).")
cloze("Die Na-K-Pumpe befördert ___ Natrium-Ionen nach außen und ___ Kalium-Ionen nach innen.",
      [["3", "drei"], ["2", "zwei"]],
      "3 Na⁺ nach außen, 2 K⁺ nach innen: Dabei wird ein ATP gespalten.")
match("Ordne die Transportart ihrer Eigenschaft zu.",
      [["Einfache Diffusion", "ohne Protein, mit dem Gefälle"], ["Erleichterte Diffusion", "über Kanal oder Carrier, mit dem Gefälle"],
       ["Primär aktiver Transport", "Pumpe spaltet ATP direkt, gegen das Gefälle"], ["Sekundär aktiver Transport", "nutzt das Gefälle eines anderen Stoffes als Antrieb"]],
      "Beim sekundär aktiven Transport (Symport/Antiport) wird der Antrieb indirekt durch ein zuvor aufgebautes Ionengefälle geliefert.")
mc("Wie wird bei einem sekundär aktiven Transport (z. B. Glucose-Na⁺-Symport) die Energie bereitgestellt?",
   ["durch das Natrium-Gefälle, das zuvor von einer ATP-verbrauchenden Pumpe aufgebaut wurde", "direkt durch Spaltung von ATP am Transporter", "durch Licht", "durch die Zellwand"], 0,
   "Na⁺ strömt mit dem Gefälle in die Zelle und zieht Glucose mit. Das Gefälle hat die Na-K-Pumpe aufgebaut.")
mc("Was ist Endocytose?",
   ["Aufnahme von Stoffen durch Einstülpung der Membran und Abschnürung eines Vesikels", "Abgabe von Stoffen durch Verschmelzen von Vesikeln mit der Membran", "Diffusion durch Kanäle", "Pumpen von Ionen"], 0,
   "Endocytose bringt große Teilchen oder Flüssigkeitströpfchen (Phagocytose, Pinocytose) in die Zelle.")
mc("Was ist Exocytose?",
   ["Vesikel verschmelzen mit der Zellmembran und geben ihren Inhalt nach außen ab.", "Die Zelle nimmt Partikel auf.", "Die Zelle teilt sich.", "Ionen werden durch Kanäle geschleust."], 0,
   "So setzen Zellen z. B. Hormone, Verdauungsenzyme oder Neurotransmitter frei.")
match("Ordne den Begriff dem Vorgang zu.",
      [["Phagocytose", "Aufnahme fester Partikel"], ["Pinocytose", "Aufnahme von Flüssigkeitströpfchen"], ["Exocytose", "Abgabe von Stoffen aus Vesikeln"],
       ["Osmose", "Wasserdiffusion durch eine Membran"]],
      "Phagocytose („Zellfressen“), Pinocytose („Zelltrinken“) und Exocytose sind vesikelvermittelter Transport, Osmose ist Diffusion von Wasser.")
mc("Wie kommt der Membranfluss zustande?",
   ["Membranstücke werden über Vesikel zwischen ER, Golgi-Apparat und Zellmembran ständig weitergegeben.", "Die Zellmembran wird bei jeder Mitose neu gebildet.", "Lipide diffundieren durch die Kernporen.", "Die Zellwand liefert Membranmaterial."], 0,
   "Einstülpung (Endocytose) und Verschmelzung (Exocytose) halten die Fläche der Zellmembran im Gleichgewicht.")
order("Bringe die Schritte der Endocytose in die richtige Reihenfolge.",
      ["Teilchen bindet an die Zelloberfläche", "Die Membran stülpt sich ein", "Ein Vesikel wird abgeschnürt", "Das Vesikel wandert ins Cytoplasma"],
      "Die Membran umschließt das Teilchen, das als Vesikel in die Zelle gelangt.")
order("Ordne die Vorgänge nach dem Zugeben konzentrierter Salzlösung zu einer Zwiebelzelle.",
      ["Außenlösung ist hypertonisch", "Wasser verlässt die Vakuole", "Der Protoplast schrumpft", "Er löst sich von der Zellwand (Plasmolyse)"],
      "Die Zellwand ist starr, deshalb löst sich der schrumpfende Protoplast von ihr.")
short("Wie heißt der Vorgang, bei dem sich der Protoplast einer Pflanzenzelle in hypertonischer Lösung von der Zellwand löst?",
      ["Plasmolyse"], "Plasmolyse. Zurück in Wasser tritt Deplasmolyse ein.", "Eine Silbe des Wortes bedeutet „Auflösen“ (-lyse).")
short("Welches Molekül liefert der Na-K-Pumpe die Energie? (Abkürzung)", ["ATP", "Adenosintriphosphat"],
      "ATP wird in ADP und Phosphat gespalten, die frei werdende Energie treibt die Pumpe an.")
short("Wie nennt man die Lösung, die dieselbe Teilchenkonzentration hat wie das Zellinnere?", ["isotonisch", "isoton", "isotone Lösung"],
      "In einer isotonischen Lösung bleibt das Zellvolumen konstant (z. B. 0,9 % NaCl für Blutzellen).")
short("Welches Modell beschreibt Proteine, die in einer beweglichen Lipidschicht „schwimmen“? (Name des Modells)",
      ["Flüssig-Mosaik-Modell", "Fluid-Mosaic-Modell", "Flüssig-Mosaik", "Fluessig-Mosaik-Modell"],
      "Singer und Nicolson stellten das Modell 1972 vor.")
short("Wie heißt die Membran, die die Vakuole der Pflanzenzelle umgibt? (ein Wort)", ["Tonoplast"],
      "Der Tonoplast umhüllt die Vakuole und regelt den Stoffaustausch mit dem Cytoplasma.", "Beginnt mit „Tono“.", exact=False)
cloze("Wasser bewegt sich bei der ___ durch eine ___ Membran in Richtung der höher konzentrierten Lösung.",
      [["Osmose"], ["selektiv permeable", "semipermeable", "selektiv durchlässige", "halbdurchlässige", "teildurchlässige"]],
      "Wasser folgt dem Konzentrationsgefälle des Wassers, also strömt es dahin, wo mehr gelöste Teilchen sind.")
cloze("Eine Pflanzenzelle in hypotonischer Lösung wird ___, die Zellwand verhindert das ___.",
      [["turgeszent", "prall", "straff"], ["Platzen", "Zerplatzen", "Aufplatzen"]],
      "Der Wanddruck hält dem Innendruck stand, deshalb platzen Pflanzenzellen nicht.")
tf("Plasmolyse kann auch bei tierischen Zellen auftreten, weil sie eine Zellwand haben.", False,
   "Falsch. Tierische Zellen haben keine Zellwand, es gibt dort keinen Protoplasten, der sich ablösen könnte.")
tf("Aktiver Transport kann Stoffe entgegen einem Konzentrationsgefälle anreichern.", True,
   "Richtig. Dafür ist Energie (meist ATP) nötig.")
tf("Die Biomembran ist starr und unbeweglich.", False,
   "Falsch. Lipide und viele Proteine können sich seitlich bewegen, die Membran ist flüssig-beweglich.")
tf("Cholesterin in tierischen Membranen beeinflusst deren Fließfähigkeit.", True,
   "Richtig. Es macht die Membran bei Wärme etwas fester und verhindert bei Kälte starkes Erstarren.")
mc("Worauf beruht die Fähigkeit der Membran, Zellen voneinander und vom Außenmilieu abzugrenzen?",
   ["auf der Lipiddoppelschicht mit hydrophobem Inneren", "auf der Cellulose", "auf dem Zellkern", "auf den Ribosomen"], 0,
   "Das hydrophobe Innere ist eine Barriere für wasserlösliche und geladene Stoffe.")
mc("Welche Rolle spielen Glykoproteine auf der Zelloberfläche?",
   ["Sie wirken bei der Erkennung von Zellen und beim Signalempfang mit.", "Sie speichern Energie.", "Sie bauen Fette ab.", "Sie bilden die Zellwand."], 0,
   "Zuckerketten an Proteinen dienen als Erkennungsmerkmale, z. B. beim Immunsystem oder bei Blutgruppen.")
mc("Welcher Nachweis passt zum Nachweis von Stärke in Pflanzenzellen?",
   ["Lugolsche Lösung (blauschwarz)", "Fehling-Lösung (blau zu rot)", "Biuret-Reagenz (violett)", "Sudan-III (rot, Fett)"], 0,
   "Iod-Kaliumiodid-Lösung (Lugol) färbt Stärke blauschwarz. Fehling zeigt reduzierende Zucker (z. B. Glucose), Biuret Proteine.")
mc("Welcher Nachweis zeigt Proteine?",
   ["Biuret-Reaktion (violett)", "Lugolsche Lösung", "Fehling-Probe", "Kalkwasser-Probe"], 0,
   "Mit Kupfer(II)-Ionen in alkalischer Lösung färben Peptidbindungen violett.")
free("Erkläre, warum Pflanzen bei Düngung mit zu viel Salz „verbrennen“ (welken), obwohl der Boden feucht ist.",
     "Zu viel Salz im Boden macht die Bodenlösung hypertonisch gegenüber den Wurzelzellen. Wasser strömt durch Osmose aus den Zellen in den Boden, die Zellen verlieren Turgor und es kann zur Plasmolyse kommen. Die Pflanze welkt, obwohl Wasser vorhanden ist.",
     ["Bodenlösung hypertonisch", "Osmose: Wasser fließt aus der Zelle", "Turgorverlust/Plasmolyse"])
free("Vergleiche Procyte und Eucyte in einer kleinen Tabelle oder in Stichpunkten (mindestens drei Merkmale).",
     "Procyte: kein Zellkern (Nucleoid), keine membranumhüllten Organellen, kleine 70S-Ribosomen, meist 1 bis 5 µm, ringförmige DNA. Eucyte: Zellkern mit Kernhülle, Organellen wie Mitochondrien/ER/Golgi, 80S-Ribosomen, meist 10 bis 100 µm, lineare Chromosomen.",
     ["Kern/Nucleoid", "Organellen/Kompartimente", "Größe oder Ribosomen oder DNA-Form"])


TOPICS.append({"id": "q_enzyme", "name": "Enzymatik", "grade": "11/12"})
topic("q_enzyme")
mc("Was sind Enzyme?",
   ["Biokatalysatoren, meist Proteine, die chemische Reaktionen beschleunigen", "Speicherstoffe der Zelle", "Bausteine der Zellwand", "Hormone, die Gene ablesen"], 0,
   "Enzyme senken die Aktivierungsenergie und gehen unverändert aus der Reaktion hervor.")
mc("Wie wirkt ein Enzym auf die Aktivierungsenergie einer Reaktion?",
   ["Es senkt sie.", "Es erhöht sie.", "Es verändert sie nicht.", "Es macht sie negativ."], 0,
   "Durch die Senkung der Aktivierungsenergie läuft die Reaktion bei Körpertemperatur schnell genug ab.")
tf("Ein Enzym verschiebt die Lage des chemischen Gleichgewichts einer Reaktion.", False,
   "Falsch. Es beschleunigt nur die Einstellung des Gleichgewichts, Hin- und Rückreaktion werden gleichermaßen beschleunigt.")
tf("Ein Enzym wird bei der Katalyse verbraucht.", False,
   "Falsch. Es liegt nach der Reaktion unverändert vor und kann erneut arbeiten.")
mc("Wie nennt man den Stoff, der von einem Enzym umgesetzt wird?",
   ["Substrat", "Produkt", "Coenzym", "Inhibitor"], 0, "Das Enzym bindet das Substrat im aktiven Zentrum und wandelt es in Produkte um.")
mc("Was ist das aktive Zentrum?",
   ["die Region des Enzyms, an der das Substrat gebunden und umgesetzt wird", "der Zellkern", "das Produkt der Reaktion", "die Zellmembran"], 0,
   "Im aktiven Zentrum bestimmen wenige Aminosäuren die Bindung und Umsetzung des Substrats.")
cloze("Der Eiweißanteil eines zusammengesetzten Enzyms heißt ___, der nicht proteinhafte Helfer heißt ___.",
      [["Apoenzym", "Apoprotein"], ["Cofaktor", "Coenzym", "Co-Faktor", "Cofaktoren"]],
      "Apoenzym und Cofaktor bilden zusammen das aktive Holoenzym. Organische Cofaktoren nennt man Coenzyme (z. B. NAD⁺), anorganische sind oft Metall-Ionen.")
mc("Wie heißt das vollständige, aktive Enzym aus Apoenzym und Cofaktor?",
   ["Holoenzym", "Isoenzym", "Proenzym", "Substratenzym"], 0, "Holo = ganz, vollständig.")
mc("Was versteht man unter Substratspezifität?",
   ["Ein Enzym setzt nur ein bestimmtes Substrat (oder eine Substratgruppe) um.", "Ein Enzym wirkt bei jedem Stoff.", "Ein Substrat kann nur einmal verwendet werden.", "Ein Enzym besteht nur aus einem Substrat."], 0,
   "Die räumliche Struktur des aktiven Zentrums passt nur zu bestimmten Substraten.")
mc("Was versteht man unter Wirkungs- bzw. Reaktionsspezifität?",
   ["Ein Enzym katalysiert nur eine bestimmte Reaktionsart.", "Ein Enzym wirkt bei jeder Temperatur.", "Ein Enzym wirkt nur in Pflanzen.", "Ein Enzym wird nur einmal gebildet."], 0,
   "Z. B. spaltet Katalase Wasserstoffperoxid, aber sie hydrolysiert keine Stärke.")
mc("Welches Modell erklärt die Passung von Substrat und aktivem Zentrum durch starre, komplementäre Formen?",
   ["Schlüssel-Schloss-Prinzip", "Induced-fit-Modell", "Flüssig-Mosaik-Modell", "Z-Schema"], 0,
   "Emil Fischer verglich Enzym und Substrat mit Schloss und Schlüssel.")
mc("Was besagt das Induced-fit-Modell?",
   ["Das aktive Zentrum passt sich beim Binden des Substrats in seiner Form an.", "Das Substrat verändert das Enzym dauerhaft.", "Das Enzym ist vollkommen starr.", "Substrat und Produkt sehen gleich aus."], 0,
   "Nach Koshland wird die Passform durch Bindung „induziert“, das erklärt die Wirkung auf Substratgruppen.")
order("Bringe den Ablauf einer enzymatischen Reaktion in die richtige Reihenfolge.",
      ["Substrat bindet an das aktive Zentrum (Enzym-Substrat-Komplex)", "Die Aktivierungsenergie wird gesenkt, das Substrat wird umgesetzt", "Enzym-Produkt-Komplex bildet sich", "Das Produkt löst sich, das Enzym liegt unverändert vor"],
      "Das freie Enzym kann sofort ein weiteres Substratmolekül binden.")
mc("Was geschieht mit einem Enzym bei sehr hoher Temperatur (z. B. 80 °C)?",
   ["Es wird denaturiert und verliert seine Wirkung.", "Es arbeitet noch schneller.", "Es wird zum Substrat.", "Es bildet mehr aktive Zentren."], 0,
   "Hohe Temperaturen zerstören die räumliche Struktur (Tertiärstruktur) des Proteins, das aktive Zentrum passt nicht mehr.")
mc("Wie wirkt sich eine Temperaturerhöhung von 10 °C unterhalb des Optimums in etwa auf die Reaktionsgeschwindigkeit aus?",
   ["Sie steigt etwa auf das Doppelte bis Dreifache (RGT-Regel).", "Sie sinkt auf die Hälfte.", "Sie bleibt gleich.", "Sie wird null."], 0,
   "RGT-Regel: Teilchen bewegen sich schneller und stoßen häufiger zusammen, deshalb steigt die Geschwindigkeit. Erst über dem Optimum überwiegt die Denaturierung.")
mc("Welche Kurve zeigt die Abhängigkeit der Enzymaktivität von der Temperatur typischerweise?",
   ["eine Optimumkurve mit steilem Abfall nach dem Maximum", "eine Gerade, die immer weiter ansteigt", "eine waagerechte Linie", "eine Kurve, die bei null Grad am höchsten ist"], 0,
   "Zuerst steigt die Aktivität, am Optimum (beim Menschen ca. 37 °C) ist sie maximal, dann sinkt sie durch Denaturierung.")
tf("Bei tiefen Temperaturen werden Enzyme denaturiert und dauerhaft zerstört.", False,
   "Falsch. Kälte verlangsamt nur die Bewegung der Teilchen. Die Enzymstruktur bleibt erhalten, die Aktivität steigt beim Erwärmen wieder an.")
mc("Pepsin arbeitet im Magen bei etwa pH 2, Trypsin im Dünndarm bei etwa pH 8. Was folgt daraus?",
   ["Jedes Enzym hat sein eigenes pH-Optimum.", "Alle Enzyme haben pH 7 als Optimum.", "Der pH-Wert beeinflusst Enzyme nicht.", "Enzyme arbeiten nur im Sauren."], 0,
   "Der pH-Wert verändert die Ladungen der Aminosäurereste im Enzym und damit seine Struktur.")
mc("Wie wirkt ein pH-Wert weit abseits des Optimums auf ein Enzym?",
   ["Ladungen im Enzym ändern sich, die Struktur und das aktive Zentrum werden gestört.", "Das Substrat wird zum Enzym.", "Die Aktivierungsenergie steigt auf null.", "Die Produkte werden zu Substraten."], 0,
   "Ionenbindungen und Wasserstoffbrücken, die die Tertiärstruktur halten, werden gestört.")
mc("Wie verändert sich die Reaktionsgeschwindigkeit bei steigender Substratkonzentration (Enzymmenge konstant)?",
   ["Sie steigt zunächst an und erreicht dann einen Sättigungswert.", "Sie steigt immer linear weiter.", "Sie sinkt sofort.", "Sie bleibt immer gleich."], 0,
   "Bei hoher Substratkonzentration sind alle aktiven Zentren besetzt (Sättigung), mehr Substrat bringt keine weitere Beschleunigung.")
mc("Was kann man im Sättigungsbereich tun, um die Reaktionsgeschwindigkeit weiter zu erhöhen?",
   ["die Enzymkonzentration erhöhen", "noch mehr Substrat zugeben", "die Lösung verdünnen", "einen Inhibitor zugeben"], 0,
   "Im Sättigungsbereich ist die Enzymmenge der begrenzende Faktor.")
tf("Bei Enzymmangel und Substratüberschuss hängt die Reaktionsgeschwindigkeit von der Enzymmenge ab.", True,
   "Richtig, die aktiven Zentren sind alle besetzt. Mehr Enzym heißt mehr aktive Zentren.")
mc("Wie wirken Schwermetall-Ionen wie Hg²⁺ oder Pb²⁺ auf Enzyme?",
   ["Sie binden z. B. an SH-Gruppen, verändern die Struktur und hemmen oder zerstören die Enzymwirkung.", "Sie sind Cofaktoren aller Enzyme.", "Sie senken die Aktivierungsenergie.", "Sie haben keinen Einfluss."], 0,
   "Schwermetalle reagieren mit Schwefelgruppen der Aminosäuren (Cystein) und lösen Disulfidbrücken oder blockieren das aktive Zentrum. Das ist die Ursache ihrer Giftigkeit.")
mc("Was ist die kompetitive Hemmung?",
   ["Ein Hemmstoff ähnelt dem Substrat und konkurriert um das aktive Zentrum.", "Ein Hemmstoff bindet an eine andere Stelle und verformt das Enzym.", "Das Enzym wird durch Hitze zerstört.", "Das Produkt wird verbraucht."], 0,
   "Der kompetitive Hemmstoff blockiert das aktive Zentrum, aber er wird nicht umgesetzt. Mehr Substrat kann die Hemmung zurückdrängen.")
mc("Wie lässt sich eine kompetitive Hemmung verringern?",
   ["durch Erhöhung der Substratkonzentration", "durch Erhöhung der Temperatur auf 90 °C", "durch Zugabe von mehr Inhibitor", "durch Zugabe von Säure"], 0,
   "Bei hoher Substratkonzentration konkurriert das Substrat erfolgreich mit dem Hemmstoff um das aktive Zentrum.")
mc("Was ist die allosterische Regulation?",
   ["Ein Effektor bindet außerhalb des aktiven Zentrums und verändert dessen Form (Hemmung oder Aktivierung).", "Ein Hemmstoff blockiert das aktive Zentrum direkt.", "Das Substrat wird zum Produkt.", "Das Enzym wird von Ribosomen gebildet."], 0,
   "Das allosterische Zentrum ist eine zweite Bindestelle. Die Bindung des Effektors ändert die Konformation des Enzyms.")
mc("Wie wirkt sich eine hohe Substratkonzentration auf die allosterische Hemmung aus?",
   ["Sie kann sie nicht aufheben, da der Hemmstoff nicht um das aktive Zentrum konkurriert.", "Sie hebt sie vollständig auf.", "Sie verdoppelt sie.", "Sie macht das Enzym zum Substrat."], 0,
   "Das ist der Unterschied zur kompetitiven Hemmung.")
cloze("Bei der ___ Hemmung bindet der Hemmstoff im aktiven Zentrum, bei der ___ Regulation an eine andere Stelle des Enzyms.",
      [["kompetitiven", "kompetitive"], ["allosterischen", "allosterische"]],
      "Beide Mechanismen regeln die Enzymaktivität, unterscheiden sich aber in der Bindestelle.")
mc("Was ist Feedbackhemmung (Endprodukthemmung)?",
   ["Das Endprodukt einer Synthesekette hemmt das erste Enzym der Kette.", "Das Substrat hemmt das letzte Enzym.", "Das Enzym wird von der Zellwand gehemmt.", "Das Substrat verlässt die Zelle."], 0,
   "So wird nicht mehr Produkt gebildet als die Zelle braucht. Die Hemmung ist meist allosterisch und reversibel.")
mc("Welchen Vorteil hat die Feedbackhemmung für die Zelle?",
   ["Sie vermeidet Überproduktion und Verschwendung von Ausgangsstoffen.", "Sie erhöht die Temperatur.", "Sie vermehrt die Enzyme.", "Sie baut die Zellwand ab."], 0,
   "Das Endprodukt wirkt als Regelgröße im Sinne einer negativen Rückkopplung.")
tf("Bei der Feedbackhemmung wird meist das erste Enzym einer Stoffwechselkette gehemmt.", True,
   "Richtig. So werden keine unnötigen Zwischenprodukte angehäuft.")
mc("Wofür ist die Katalase wichtig?",
   ["Sie spaltet das Zellgift Wasserstoffperoxid in Wasser und Sauerstoff.", "Sie baut Stärke zu Maltose ab.", "Sie spaltet Eiweiße im Magen.", "Sie bildet ATP."], 0,
   "2 H₂O₂ → 2 H₂O + O₂. Der Sauerstoff zeigt sich als Schäumen bei Kartoffel oder Leber.")
mc("Du gibst frische Kartoffelstückchen in Wasserstoffperoxid und es schäumt. Welches Gas entsteht, das du mit der Glimmspanprobe nachweisen kannst?",
   ["Sauerstoff", "Kohlenstoffdioxid", "Wasserstoff", "Stickstoff"], 0,
   "Katalase setzt Sauerstoff frei, ein glimmender Span flammt auf.")
mc("Du gibst gekochte Kartoffelstückchen in Wasserstoffperoxid und es schäumt nicht. Wie erklärst du das?",
   ["Die Katalase wurde durch Kochen denaturiert.", "Die Katalase ist durch Kochen aktiver geworden.", "Gekochte Kartoffeln enthalten keinen Zucker.", "Wasserstoffperoxid wird gekocht nicht zersetzt."], 0,
   "Durch Hitze verliert das Enzym die Struktur seines aktiven Zentrums.")
mc("Welches Enzym spaltet Stärke im Mund zu Maltose?",
   ["Amylase", "Lipase", "Pepsin", "Katalase"], 0, "Die Speichelamylase beginnt bereits im Mund den Stärkeabbau.")
mc("Wozu dienen Proteasen in Waschmitteln?",
   ["Sie spalten Eiweißflecken wie Blut oder Ei.", "Sie lösen Fett.", "Sie bleichen Farbstoffe.", "Sie lösen Kalk."], 0,
   "Enzyme erlauben ein Waschen bei niedriger Temperatur und sparen Energie. Lipasen spalten Fette, Amylasen Stärke.")
mc("Welches Enzym wird in der Lebensmittelherstellung zur Käseherstellung genutzt?",
   ["Labenzym (Chymosin), das Milcheiweiß gerinnen lässt", "Katalase", "Amylase aus Speichel", "DNA-Polymerase"], 0,
   "Chymosin spaltet Caseine der Milch, die Milch dickt ein.")
match("Ordne dem Enzym seine Wirkung zu.",
      [["Amylase", "spaltet Stärke"], ["Lipase", "spaltet Fette"], ["Protease", "spaltet Proteine"], ["Katalase", "spaltet Wasserstoffperoxid"]],
      "Der Name eines Enzyms nennt oft das Substrat plus Endung -ase.")
match("Ordne die Begriffe der Beschreibung zu.",
      [["Substrat", "Stoff, der umgesetzt wird"], ["Produkt", "Stoff, der entsteht"], ["Aktives Zentrum", "Bindestelle für das Substrat"], ["Inhibitor", "Stoff, der die Enzymaktivität verringert"]],
      "Diese Begriffe sind Grundlage jeder Enzymaufgabe.")
short("Wie nennt man das Zerstören der räumlichen Struktur eines Proteins durch Hitze oder Säure?", ["Denaturierung", "Denaturieren", "Denaturation"],
      "Bei der Denaturierung bleibt die Primärstruktur erhalten, höhere Strukturebenen gehen verloren.", "Das Wort beginnt mit „De-“.")
short("Wie nennt man Stoffe, die die Aktivität eines Enzyms herabsetzen?", ["Inhibitoren", "Inhibitor", "Hemmstoffe", "Hemmstoff"],
      "Inhibitoren wirken kompetitiv, allosterisch oder durch Schädigung der Struktur.")
short("Wie heißt das Enzym, das Wasserstoffperoxid zersetzt?", ["Katalase", "Catalase"],
      "Katalase ist in fast allen Zellen vorhanden, besonders in Peroxisomen.")
short("Wie nennt man organische Cofaktoren, die Gruppen oder Elektronen übertragen (z. B. NAD⁺)?", ["Coenzyme", "Coenzym", "Cosubstrate"],
      "Viele Coenzyme leiten sich von Vitaminen ab.")
short("Welcher Forscher stellte das Schlüssel-Schloss-Prinzip auf? (Nachname)", ["Fischer", "Emil Fischer"],
      "Emil Fischer formulierte es 1894.", exact=False)
tf("Die Enzymaktivität hängt nur von der Temperatur ab.", False,
   "Falsch. Auch pH-Wert, Substrat- und Enzymkonzentration, Inhibitoren und Cofaktoren beeinflussen sie.")
tf("Enzyme sind spezifisch, weil das aktive Zentrum eine bestimmte räumliche Struktur hat.", True,
   "Richtig. Struktur bestimmt Funktion.")
mc("Welche Aussage zu Enzymen im Experiment stimmt?",
   ["Eine Kontrolle ohne Enzym zeigt, dass die Reaktion ohne das Enzym viel langsamer abläuft.", "Eine Kontrolle ist bei Enzymversuchen überflüssig.", "Enzyme liefern bei jedem Versuch gleiche Ergebnisse unabhängig von der Temperatur.", "Zur Kontrolle gibt man immer Säure dazu."], 0,
   "Kontrollversuche zeigen, dass die beobachtete Wirkung auf das Enzym zurückgeht.")
mc("In einem Versuch steigt die Enzymaktivität bis 40 °C, fällt zwischen 45 und 60 °C auf null und steigt nach Abkühlen nicht wieder. Was zeigt das?",
   ["Die Denaturierung ist irreversibel.", "Das Enzym ist bei Kälte zerstört.", "Das Enzym wirkt nur bei 60 °C.", "Das Substrat ist verbraucht."], 0,
   "Nach der Denaturierung kehrt die Struktur nicht zurück, die Aktivität bleibt verloren.")
tf("Die Entwicklung enzymbasierter Waschmittel hilft, Energie zu sparen, weil bei niedrigeren Temperaturen gewaschen werden kann.", True,
   "Richtig. Enzyme arbeiten bei 30 bis 40 °C effektiv.")
free("Erkläre, warum eine kompetitive Hemmung bei hoher Substratkonzentration schwächer wird, eine allosterische aber nicht.",
     "Beim kompetitiven Hemmstoff konkurrieren Hemmstoff und Substrat um das aktive Zentrum. Bei viel Substrat besetzt das Substrat das aktive Zentrum häufiger, die Hemmung nimmt ab. Beim allosterischen Hemmstoff bindet der Effektor an eine andere Stelle und verformt das aktive Zentrum, dort konkurriert er nicht mit dem Substrat. Mehr Substrat hebt die Hemmung nicht auf.",
     ["Konkurrenz um das aktive Zentrum", "allosterisch: andere Bindestelle", "Substratmenge wirkt nur bei kompetitiver Hemmung"])
free("Beschreibe die Regulation einer Synthesekette durch Feedbackhemmung und begründe den Nutzen.",
     "Das Endprodukt der Kette bindet allosterisch an das erste Enzym und hemmt es. Sinkt die Menge des Endprodukts, löst es sich, das Enzym wird wieder aktiv. So bleibt die Menge des Endprodukts bedarfsgerecht und die Zelle spart Stoffe und Energie.",
     ["Endprodukt hemmt erstes Enzym", "allosterisch/reversibel", "Nutzen: bedarfsgerecht, spart Ressourcen"])


TOPICS.append({"id": "q_foto", "name": "Fotosynthese: Licht- und Dunkelreaktion", "grade": "11/12"})
topic("q_foto")
mc("Wie lautet die Summengleichung der Fotosynthese?",
   ["6 CO₂ + 12 H₂O → C₆H₁₂O₆ + 6 O₂ + 6 H₂O", "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O", "6 CO₂ + 6 O₂ → C₆H₁₂O₆ + 6 H₂O", "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂"], 0,
   "Aus Kohlenstoffdioxid und Wasser entstehen mit Lichtenergie Glucose und Sauerstoff. Die Gleichung mit 12 H₂O zeigt, dass 6 Wassermoleküle neu entstehen; gekürzt ergibt sich 6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂.",
   "Fotosynthese ist der Gegenspieler der Zellatmung.")
mc("In welchem Zellorganell läuft die Fotosynthese ab?",
   ["Chloroplast", "Mitochondrium", "Zellkern", "Golgi-Apparat"], 0, "Chloroplasten enthalten Thylakoide mit Chlorophyll und das Stroma.")
mc("Wo laufen die lichtabhängigen Reaktionen (Primärreaktion) ab?",
   ["an den Thylakoidmembranen", "im Stroma", "im Cytoplasma", "im Zellkern"], 0, "In der Thylakoidmembran liegen Fotosysteme, Elektronentransportkette und ATP-Synthase.")
mc("Wo läuft der Calvin-Zyklus (Sekundärreaktion) ab?",
   ["im Stroma des Chloroplasten", "in der Thylakoidmembran", "im Mitochondrium", "in der Vakuole"], 0, "Das Stroma enthält die Enzyme des Calvin-Zyklus.")
mc("Welche Produkte der lichtabhängigen Reaktion werden im Calvin-Zyklus gebraucht?",
   ["ATP und NADPH + H⁺", "Glucose und Sauerstoff", "CO₂ und Wasser", "ADP und NADP⁺"], 0,
   "ATP liefert Energie, NADPH + H⁺ liefert Wasserstoff als Reduktionsmittel.")
mc("Woher stammt der bei der Fotosynthese freigesetzte Sauerstoff?",
   ["aus der Spaltung (Fotolyse) von Wasser", "aus dem Kohlenstoffdioxid", "aus der Glucose", "aus der Luft im Stroma"], 0,
   "Mit Tracer-Methoden (Wasser mit ¹⁸O) wurde gezeigt, dass der Sauerstoff aus dem Wasser stammt.")
mc("Wie hat man gezeigt, dass der Sauerstoff aus dem Wasser stammt?",
   ["Mit markiertem Wasser (H₂¹⁸O) erschien das schwere Isotop im Sauerstoff.", "Durch Wiegen der Pflanze.", "Durch Messen der Temperatur.", "Mit Kalkwasser."], 0,
   "Tracer-Methode: Radioaktive oder schwere Isotope machen den Weg von Atomen sichtbar.")
cloze("Bei der Fotolyse wird ___ gespalten, dabei entstehen ___, Protonen und Elektronen.",
      [["Wasser", "H₂O", "H2O"], ["Sauerstoff", "O₂", "O2"]],
      "2 H₂O → O₂ + 4 H⁺ + 4 e⁻. Die Elektronen füllen das Fotosystem II auf.")
mc("Welche Pigmente gehören zu den Fotosynthesepigmenten?",
   ["Chlorophylle und Carotinoide", "Melanin und Hämoglobin", "Insulin und Glucagon", "Cellulose und Lignin"], 0,
   "Chlorophyll a und b absorbieren vor allem blaues und rotes Licht, Carotinoide blaues bis grünes Licht.")
mc("Warum erscheinen Laubblätter grün?",
   ["Chlorophyll absorbiert vor allem blaues und rotes Licht, grünes wird stark reflektiert.", "Chlorophyll absorbiert nur grünes Licht.", "Grünes Licht wird in Zucker umgewandelt.", "Blätter strahlen selbst grünes Licht aus."], 0,
   "Das Absorptionsspektrum des Chlorophylls hat Maxima im blauvioletten und roten Bereich, im grünen Bereich nur ein Minimum.")
mc("Was gibt das Wirkungsspektrum der Fotosynthese an?",
   ["die Fotosyntheserate in Abhängigkeit von der Wellenlänge des Lichts", "die Lichtabsorption eines einzelnen Pigments", "die Temperatur der Blätter", "die CO₂-Konzentration der Luft"], 0,
   "Das Wirkungsspektrum folgt weitgehend den Absorptionsspektren der Pigmente.")
tf("Das Wirkungsspektrum der Fotosynthese entspricht ungefähr der Summe der Absorptionsspektren der Fotosynthesepigmente.", True,
   "Richtig. Nur absorbiertes Licht kann Fotosynthese antreiben.")
mc("Wie lassen sich Fotosynthesepigmente aus einem Blattextrakt trennen?",
   ["durch Chromatografie", "durch Zentrifugation bei 100 °C", "durch Filtration mit Papier allein", "durch Kalkwasser"], 0,
   "Bei der Chromatografie wandern die Pigmente je nach Löslichkeit und Haftung unterschiedlich weit mit dem Laufmittel.")
mc("Bei der Papierchromatografie von Blattfarbstoffen wandern die Carotine am weitesten. Was folgt daraus?",
   ["Sie lösen sich am besten im unpolaren Laufmittel und haften am schwächsten am Papier.", "Sie sind am schwersten.", "Sie enthalten kein Magnesium.", "Sie sind am polarsten."], 0,
   "Unpolare Stoffe wandern im unpolaren Laufmittel weit, polare Stoffe werden vom Papier festgehalten.")
mc("Welches Zentralatom besitzt das Chlorophyll-Molekül?",
   ["Magnesium", "Eisen", "Kupfer", "Zink"], 0, "Chlorophyll enthält Mg²⁺ in einem Porphyrinring. Das Hämoglobin enthält Eisen.")
mc("Was ist die Aufgabe des Lichtsammelkomplexes (Antennenkomplex)?",
   ["Er fängt Lichtenergie ein und leitet sie an das Reaktionszentrum weiter.", "Er spaltet Glucose.", "Er bildet CO₂.", "Er speichert Stärke."], 0,
   "Viele Pigmentmoleküle absorbieren Licht und geben die Anregungsenergie an das Chlorophyll im Reaktionszentrum weiter.")
mc("Wie viele Fotosysteme sind an der nichtzyklischen Elektronenübertragung beteiligt?",
   ["zwei (Fotosystem II und I)", "eines", "drei", "vier"], 0, "Der Elektronenfluss verläuft von Wasser über PS II und PS I zu NADP⁺ (Z-Schema).")
order("Ordne den Weg der Elektronen bei der nichtzyklischen Lichtreaktion.",
      ["Wasser (Fotolyse)", "Fotosystem II", "Elektronentransportkette", "Fotosystem I", "NADP⁺"],
      "Die Elektronen aus dem Wasser werden mithilfe von Licht zweimal angehoben und reduzieren schließlich NADP⁺ zu NADPH + H⁺.")
mc("Was geschieht im Z-Schema mit der Energie der Elektronen?",
   ["Sie werden durch Licht in PS II und PS I auf ein höheres Energieniveau gehoben und geben dazwischen Energie ab.", "Sie verlieren ständig Energie, ohne Licht.", "Sie werden zu Sauerstoff.", "Sie bleiben auf gleichem Niveau."], 0,
   "Die Energie, die zwischen PS II und PS I frei wird, treibt Protonen ins Thylakoidinnere.")
mc("Wie entsteht ATP bei der Fotosynthese (Fotophosphorylierung)?",
   ["Ein Protonengradient über der Thylakoidmembran treibt die ATP-Synthase an (Chemiosmose).", "Durch Substratkettenphosphorylierung im Stroma.", "Durch Gärung im Cytoplasma.", "Durch Zerfall von Glucose."], 0,
   "Protonen sammeln sich im Thylakoidinnenraum und fließen durch die ATP-Synthase zurück ins Stroma, dabei wird ADP + Pi zu ATP.")
mc("Wo ist die Protonenkonzentration im Licht höher?",
   ["im Thylakoidinnenraum", "im Stroma", "im Cytoplasma", "in der Zellwand"], 0, "Die Fotolyse und der Protonentransport füllen den Innenraum mit H⁺.")
tf("Die ATP-Synthase nutzt den Protonengradienten, um ATP zu bilden.", True, "Richtig. Das ist das Prinzip der Chemiosmose nach Mitchell.")
cloze("Im Calvin-Zyklus laufen drei Phasen ab: ___ von CO₂, ___ und Regeneration des CO₂-Akzeptors.",
      [["Fixierung", "Carboxylierung", "CO2-Fixierung"], ["Reduktion"]],
      "Die Fixierung bindet CO₂ an Ribulose-1,5-bisphosphat (RuBP), die Reduktion nutzt ATP und NADPH.")
mc("Welches Enzym fixiert CO₂ im Calvin-Zyklus?",
   ["RubisCO", "ATP-Synthase", "Katalase", "Amylase"], 0, "RubisCO (Ribulose-1,5-bisphosphat-Carboxylase/Oxygenase) ist das häufigste Enzym der Erde.")
mc("Welches Molekül ist der CO₂-Akzeptor im Calvin-Zyklus?",
   ["Ribulose-1,5-bisphosphat (RuBP)", "Glucose", "Pyruvat", "Acetyl-CoA"], 0, "RuBP hat fünf C-Atome und nimmt ein CO₂ auf.")
mc("Wie viele C-Atome hat das erste stabile Produkt der CO₂-Fixierung bei C3-Pflanzen?",
   ["3-Phosphoglycerat (drei C-Atome)", "Oxalacetat (vier C-Atome)", "Glucose (sechs C-Atome)", "Ethanol (zwei C-Atome)"], 0, "Das C₆-Zwischenprodukt zerfällt sofort in zwei Moleküle 3-Phosphoglycerat. Daher der Name C3-Pflanze.")
mc("Was geschieht bei der Reduktionsphase des Calvin-Zyklus?",
   ["3-Phosphoglycerat wird mit ATP und NADPH zu Glycerinaldehyd-3-phosphat reduziert.", "Wasser wird gespalten.", "CO₂ wird freigesetzt.", "Stärke wird abgebaut."], 0,
   "Das Triosephosphat ist die Vorstufe von Glucose, Stärke und anderen Stoffen.")
mc("Was geschieht mit dem Großteil des gebildeten Triosephosphats?",
   ["Es wird zur Regeneration des CO₂-Akzeptors genutzt, ein kleiner Teil wird zu Glucose und anderen Stoffen.", "Es wird komplett zu Glucose.", "Es verlässt die Pflanze als Gas.", "Es wird verbrannt."], 0,
   "Von sechs gebildeten Triosephosphaten werden fünf zur Regeneration von drei RuBP gebraucht, eines ist der Netto-Gewinn.")
mc("Wie viele CO₂ müssen im Calvin-Zyklus mindestens fixiert werden, damit ein Glucosemolekül entstehen kann?",
   ["sechs", "eins", "drei", "zwölf"], 0, "Glucose hat sechs C-Atome, jedes stammt aus einem CO₂.")
mc("Welche Aussage zu Primär- und Sekundärreaktion stimmt?",
   ["Die Sekundärreaktion benötigt ATP und NADPH aus der Primärreaktion und kann nicht dauerhaft ohne Licht laufen.", "Die Sekundärreaktion läuft in der Thylakoidmembran ab.", "Die Primärreaktion braucht CO₂.", "Beide laufen im Zellkern."], 0,
   "Nur kurz, solange ATP und NADPH vorrätig sind, läuft der Calvin-Zyklus im Dunkeln weiter. Er ist also indirekt vom Licht abhängig.")
tf("Der Begriff „Dunkelreaktion“ bedeutet, dass der Calvin-Zyklus nachts besonders aktiv ist.", False,
   "Falsch. Der Calvin-Zyklus braucht ATP und NADPH aus der Lichtreaktion und läuft daher vor allem bei Licht.")
mc("Wie wirkt sich steigende Lichtintensität auf die Fotosyntheserate aus?",
   ["Sie steigt zunächst an und erreicht dann einen Sättigungswert.", "Sie steigt immer linear weiter.", "Sie sinkt sofort.", "Sie ist unabhängig vom Licht."], 0,
   "Bei hoher Lichtintensität begrenzen andere Faktoren wie CO₂, Temperatur oder Enzyme (Minimumgesetz, Faktor im Minimum).")
mc("Bei Zunahme des Lichts steigt die Fotosyntheserate nicht mehr, obwohl sehr viel Licht vorhanden ist. Was kann der begrenzende Faktor sein?",
   ["die CO₂-Konzentration oder die Temperatur", "die Menge an Sauerstoff in der Luft", "die Zellwand", "der Zellkern"], 0,
   "Der Faktor im Minimum begrenzt die Rate.")
mc("Wie verläuft die Kurve der Fotosyntheserate in Abhängigkeit von der Temperatur?",
   ["Optimumkurve: Anstieg bis zum Optimum, danach Abfall durch Denaturierung der Enzyme", "gerade ansteigend", "waagerecht", "fallend ab 0 °C"], 0, "Enzyme des Calvin-Zyklus bestimmen den Temperaturverlauf.")
mc("Was versteht man unter dem Kompensationspunkt?",
   ["die Lichtintensität, bei der Fotosynthese und Zellatmung im Gaswechsel ausgeglichen sind", "den höchsten Wert der Fotosynthese", "den Temperaturwert, bei dem Enzyme zerstört sind", "die CO₂-Aufnahme im Dunkeln"], 0,
   "Am Kompensationspunkt nimmt die Pflanze netto kein CO₂ auf und gibt keines ab.")
mc("Was bedeutet in einer Gaswechsel-Kurve eine CO₂-Abgabe im Dunkeln?",
   ["Zellatmung läuft weiter, Fotosynthese ist nicht möglich.", "Fotosynthese läuft schneller.", "Die Pflanze ist tot.", "CO₂ wird im Dunkeln fixiert."], 0,
   "Im Dunkeln liefert nur die Zellatmung CO₂.")
mc("Was ist ein Merkmal von C4-Pflanzen wie Mais oder Zuckerrohr?",
   ["Die CO₂-Fixierung erfolgt zunächst in Mesophyllzellen in ein C4-Molekül, das CO₂ wird zu den Leitbündelscheidenzellen transportiert.", "Sie betreiben nur Fotosynthese in der Nacht.", "Sie haben keine Chloroplasten.", "Sie fixieren CO₂ nur mit RubisCO im Mesophyll."], 0,
   "PEP-Carboxylase fixiert CO₂ in Oxalacetat (C₄) und konzentriert es für die RubisCO.")
mc("Welchen Vorteil haben C4-Pflanzen bei Hitze und Trockenheit?",
   ["Sie haben geringere Verluste durch Fotorespiration und nutzen CO₂ auch bei teilweise geschlossenen Spaltöffnungen effizient.", "Sie brauchen kein Licht.", "Sie benötigen keine Enzyme.", "Sie wachsen nur im Wasser."], 0,
   "PEP-Carboxylase bindet CO₂ auch bei niedriger Konzentration. In den Bündelscheidenzellen ist CO₂ stark angereichert.")
mc("Was geschieht bei der Fotorespiration?",
   ["RubisCO bindet O₂ statt CO₂, es entstehen Verluste an Energie und Kohlenstoff.", "Die Pflanze atmet nachts.", "Wasser wird gespalten.", "Glucose wird zu Ethanol."], 0,
   "Bei hohen Temperaturen und geschlossenen Spaltöffnungen steigt der O₂-Anteil im Blatt, RubisCO oxygeniert RuBP.")
match("Ordne den Ort dem Teilprozess der Fotosynthese zu.",
      [["Thylakoidmembran", "Fotolyse und ATP-Bildung"], ["Stroma", "Calvin-Zyklus"], ["Spaltöffnung", "Gasaustausch (CO₂ und O₂)"], ["Palisadengewebe", "Gewebe mit besonders vielen Chloroplasten"]],
      "Im Blatt sind Gewebe und Organellen auf die Fotosynthese spezialisiert.")
match("Ordne dem Begriff den Inhalt zu.",
      [["PS II", "spaltet Wasser, liefert Elektronen"], ["PS I", "reduziert NADP⁺ zu NADPH"], ["ATP-Synthase", "bildet ATP durch Protonenfluss"], ["RubisCO", "fixiert CO₂ an RuBP"]],
      "PS II steht im Z-Schema am Anfang, PS I danach.")
order("Bringe die Phasen des Calvin-Zyklus in die richtige Reihenfolge.",
      ["Fixierung von CO₂ an RuBP", "Bildung von 3-Phosphoglycerat", "Reduktion zu Triosephosphat (ATP und NADPH werden verbraucht)", "Regeneration von RuBP"],
      "Danach beginnt der Zyklus von vorn.")
short("Wie heißt das Enzym, das im Calvin-Zyklus CO₂ bindet? (Kurzname)", ["RubisCO", "Rubisco", "RuBisCO"], "Der Kurzname leitet sich vom englischen Namen ab.")
short("Wie heißt der grüne Hauptfarbstoff der Pflanzen?", ["Chlorophyll", "Blattgrün"], "Chlorophyll a ist an der Umwandlung von Lichtenergie beteiligt.")
short("Wie heißt der Stoff, der im Calvin-Zyklus CO₂ aufnimmt? (Abkürzung)", ["RuBP", "Ribulose-1,5-bisphosphat", "Ribulosebisphosphat"], "Ribulose-1,5-bisphosphat wird im Zyklus regeneriert.")
short("Wie nennt man Lebewesen, die aus anorganischen Stoffen und Lichtenergie organische Stoffe aufbauen?", ["Fotoautotroph", "fotoautotrophe Lebewesen", "photoautotroph", "Fotoautotrophe", "Photoautotrophe"], "Autotroph = sich selbst ernährend, foto = mit Licht.")
tf("Fotosynthese findet nur in Pflanzen statt.", False, "Falsch. Auch Algen und Cyanobakterien betreiben Fotosynthese.")
tf("Die bei der Fotosynthese in der Glucose gespeicherte Energie stammt letztlich vom Sonnenlicht.", True, "Richtig. Lichtenergie wird in chemische Energie umgewandelt.")
tf("Die Lichtreaktion der Fotosynthese benötigt CO₂.", False, "Falsch. CO₂ wird erst im Calvin-Zyklus verbraucht.")
free("Erkläre, warum das Wirkungsspektrum der Fotosynthese und das Absorptionsspektrum von Chlorophyll a nicht genau deckungsgleich sind.",
     "Neben Chlorophyll a absorbieren weitere Pigmente (Chlorophyll b, Carotinoide) und leiten Energie an das Reaktionszentrum weiter. Dadurch trägt auch Licht zur Fotosynthese bei, das Chlorophyll a allein schwach absorbiert, das Wirkungsspektrum ist breiter.",
     ["Hilfspigmente nennen", "Energieweiterleitung", "Wirkungsspektrum breiter"])
free("Vergleiche C3- und C4-Pflanzen hinsichtlich der CO₂-Fixierung und ihres Verhaltens bei Hitze.",
     "C3: CO₂ wird direkt durch RubisCO im Calvin-Zyklus fixiert, bei Hitze und geschlossenen Spaltöffnungen nimmt die Fotorespiration zu. C4: erste Fixierung durch PEP-Carboxylase im Mesophyll, CO₂ wird in die Leitbündelscheide transportiert und dort angereichert, die Fotorespiration ist gering und die Effizienz bei Hitze und Trockenheit höher.",
     ["C3: RubisCO direkt", "C4: PEP-Carboxylase und räumliche Trennung", "Vorteil C4 bei Hitze"])


TOPICS.append({"id": "q_atmung", "name": "Zellatmung, Gärungen und Stoffwechsel", "grade": "11/12"})
topic("q_atmung")
mc("Wie lautet die Summengleichung der aeroben Zellatmung?",
   ["C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + Energie", "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂", "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂", "C₆H₁₂O₆ → 2 C₃H₆O₃"], 0,
   "Glucose wird mit Sauerstoff vollständig zu CO₂ und Wasser abgebaut. Ein Teil der Energie wird in ATP gespeichert.")
mc("Wo läuft die Glykolyse ab?",
   ["im Cytoplasma", "in der Matrix des Mitochondriums", "an der inneren Mitochondrienmembran", "im Zellkern"], 0, "Die Glykolyse braucht keinen Sauerstoff und findet im Cytosol statt.")
mc("Wo findet der Citratzyklus (Tricarbonsäurezyklus) statt?",
   ["in der Mitochondrienmatrix", "im Cytoplasma", "im Chloroplasten", "in der Zellwand"], 0, "Die Enzyme des Citratzyklus liegen in der Matrix des Mitochondriums.")
mc("Wo liegt die Atmungskette?",
   ["in der inneren Mitochondrienmembran", "in der äußeren Mitochondrienmembran", "im Cytoplasma", "im Stroma des Chloroplasten"], 0, "Die innere Membran ist durch Cristae vergrößert und trägt Elektronenüberträger und ATP-Synthase.")
mc("Welche Aufgabe haben die Cristae des Mitochondriums?",
   ["Sie vergrößern die innere Membranfläche für die Atmungskette.", "Sie speichern DNA.", "Sie bilden Zellwand.", "Sie spalten Wasser."], 0, "Mehr Fläche heißt mehr Atmungsketten und ATP-Synthasen.")
mc("Welche Produkte entstehen bei der Glykolyse aus einem Molekül Glucose?",
   ["2 Pyruvat, netto 2 ATP und 2 NADH + H⁺", "2 Ethanol und 2 CO₂", "6 CO₂ und 6 H₂O", "38 ATP"], 0,
   "Verbraucht werden 2 ATP, gebildet werden 4 ATP, netto 2 ATP. Pyruvat hat drei C-Atome.")
tf("Die Glykolyse benötigt molekularen Sauerstoff.", False, "Falsch. Sie läuft ohne Sauerstoff ab und ist auch Teil der Gärungen.")
mc("Was geschieht bei der oxidativen Decarboxylierung?",
   ["Pyruvat wird unter CO₂-Abspaltung und NADH-Bildung zu Acetyl-CoA.", "Glucose wird zu Pyruvat.", "Acetyl-CoA wird zu Ethanol.", "ATP wird zu ADP."], 0,
   "Ein C-Atom wird als CO₂ abgespalten, übrig bleibt die Acetylgruppe, die an Coenzym A gebunden wird.")
mc("Wie viele CO₂ entstehen insgesamt beim Abbau eines Glucosemoleküls in der aeroben Zellatmung?",
   ["6", "2", "4", "12"], 0, "2 CO₂ bei der oxidativen Decarboxylierung, 4 CO₂ im Citratzyklus.")
mc("Wo wird in der Zellatmung der Sauerstoff verbraucht?",
   ["am Ende der Atmungskette als Elektronenakzeptor, es entsteht Wasser", "in der Glykolyse", "im Citratzyklus als Substrat", "bei der Gärung"], 0,
   "O₂ nimmt Elektronen und Protonen auf: ½ O₂ + 2 H⁺ + 2 e⁻ → H₂O.")
mc("Welche Funktion haben NAD⁺ und FAD in der Zellatmung?",
   ["Sie nehmen Wasserstoff (Elektronen und Protonen) auf und übertragen ihn zur Atmungskette.", "Sie bauen Glucose auf.", "Sie spalten ATP.", "Sie bilden Sauerstoff."], 0,
   "NAD⁺ wird zu NADH + H⁺ reduziert, FAD zu FADH₂.")
tf("NADH + H⁺ gibt seine Elektronen an die Atmungskette ab und wird dabei zu NAD⁺ oxidiert.", True, "Richtig. So steht NAD⁺ wieder für den Abbau zur Verfügung.")
mc("Wie entsteht in der Atmungskette ATP?",
   ["Elektronentransport baut einen Protonengradienten auf, die ATP-Synthase nutzt ihn (Chemiosmose).", "Durch Spaltung von Glucose in der Matrix.", "Durch Gärung.", "Durch direkte Reaktion von O₂ mit ADP."], 0,
   "Protonen werden in den Intermembranraum gepumpt und fließen durch die ATP-Synthase zurück in die Matrix.")
mc("Wo ist bei der Atmungskette die Protonenkonzentration höher?",
   ["im Intermembranraum", "in der Matrix", "im Cytoplasma", "im Zellkern"], 0, "Die Protonen werden von der Matrix in den Intermembranraum gepumpt.")
mc("Welche Gemeinsamkeit haben ATP-Bildung in Chloroplasten und Mitochondrien?",
   ["Beide nutzen einen Protonengradienten und eine ATP-Synthase.", "Beide brauchen Licht.", "Beide spalten Wasser.", "Beide benötigen Gärung."], 0, "Chemiosmose ist ein universelles Prinzip der ATP-Bildung.")
mc("Wie viel ATP liefert die vollständige Oxidation eines Glucosemoleküls in der Zellatmung nach heutigen Berechnungen ungefähr?",
   ["etwa 30 bis 32 ATP", "2 ATP", "etwa 100 ATP", "ein einziges ATP"], 0,
   "Ältere Lehrbücher nennen 36 bis 38 ATP. Die Zahl hängt vom Transport der Elektronen in die Mitochondrien und dem H⁺/ATP-Verhältnis ab.")
mc("Wie viel ATP gewinnt man bei der Gärung pro Glucose netto?",
   ["2 ATP", "30 ATP", "0 ATP", "6 ATP"], 0, "Es entsteht ATP nur in der Glykolyse.")
mc("Welche Aufgabe hat die Gärung für die Zelle?",
   ["Sie regeneriert NAD⁺, damit die Glykolyse weiterlaufen kann.", "Sie bildet Sauerstoff.", "Sie bildet viel ATP.", "Sie baut Fette auf."], 0,
   "NADH + H⁺ gibt seinen Wasserstoff an Pyruvat bzw. Acetaldehyd ab, NAD⁺ steht wieder zur Verfügung.")
mc("Welche Endprodukte hat die alkoholische Gärung?",
   ["Ethanol und CO₂", "Milchsäure", "CO₂ und Wasser", "Essigsäure und Sauerstoff"], 0, "Hefen bilden aus Pyruvat über Acetaldehyd Ethanol und CO₂.")
mc("Welches Endprodukt hat die Milchsäuregärung?",
   ["Lactat (Milchsäure)", "Ethanol", "Kohlenstoffdioxid", "Glucose"], 0, "Pyruvat wird mit NADH + H⁺ zu Lactat reduziert, es entsteht kein CO₂.")
cloze("Bei der Milchsäuregärung entsteht aus ___ mit Hilfe von NADH + H⁺ das Produkt ___.",
      [["Pyruvat", "Brenztraubensäure"], ["Lactat", "Milchsäure"]], "Die Gärung dient der NAD⁺-Regeneration.")
mc("Wo kommt Milchsäuregärung in der Natur vor?",
   ["in Muskelzellen bei Sauerstoffmangel und in Milchsäurebakterien", "nur in Pilzen", "nur in Pflanzen", "in Chloroplasten"], 0, "Auch beim Joghurt und Sauerkraut sind Milchsäurebakterien beteiligt.")
tf("Bei der alkoholischen Gärung entsteht neben Ethanol auch Kohlenstoffdioxid.", True, "Richtig. Das CO₂ lässt den Teig aufgehen bzw. perlt im Gärröhrchen.")
mc("Wie lässt sich CO₂ im Gärversuch nachweisen?",
   ["mit Kalkwasser, das sich trübt", "mit Iod-Kaliumiodid-Lösung", "mit Glimmspan", "mit Fehling-Lösung"], 0, "CO₂ + Ca(OH)₂ → CaCO₃ (weißer Niederschlag) + H₂O.")
mc("Warum ist die Energieausbeute der Gärung geringer als die der Zellatmung?",
   ["Glucose wird nur unvollständig abgebaut, die Endprodukte enthalten noch viel Energie.", "Bei der Gärung wird zu viel Wasser gebildet.", "Gärung läuft nur bei Kälte.", "Hefe hat keine Enzyme."], 0, "Ethanol und Lactat sind noch energiereich, bei der Zellatmung wird bis zu CO₂ und H₂O oxidiert.")
mc("Hefe wird mit Traubenzucker in ein Gärröhrchen gegeben. Wird Sauerstoff zugeführt, sinkt die Ethanolbildung. Was erklärt das?",
   ["Hefe wechselt bei Sauerstoff zur Zellatmung, die mehr ATP liefert.", "Hefe stirbt bei Sauerstoff sofort.", "Sauerstoff zerstört Zucker.", "Ethanol reagiert mit Sauerstoff zu Glucose."], 0, "Hefe ist fakultativ anaerob.")
mc("Was versteht man unter fakultativ anaeroben Organismen?",
   ["Sie können mit und ohne Sauerstoff Energie gewinnen.", "Sie leben nur ohne Sauerstoff.", "Sie brauchen immer Sauerstoff.", "Sie betreiben nur Fotosynthese."], 0, "Hefe ist ein Beispiel.")
tf("Die Zellatmung läuft in Pflanzenzellen nur nachts ab.", False, "Falsch. Pflanzen atmen ständig, tagsüber wird das gebildete CO₂ oft für die Fotosynthese genutzt.")
match("Ordne den Abschnitt der Zellatmung seinem Ort zu.",
      [["Glykolyse", "Cytoplasma"], ["Citratzyklus", "Mitochondrienmatrix"], ["Atmungskette", "innere Mitochondrienmembran"], ["Zellatmung insgesamt", "Cytoplasma und Mitochondrium"]],
      "Aerobe Dissimilation verteilt sich auf Cytoplasma und Mitochondrium.")
match("Ordne Prozess und Hauptprodukt zu.",
      [["Alkoholische Gärung", "Ethanol und CO₂"], ["Milchsäuregärung", "Lactat"], ["Zellatmung", "CO₂ und H₂O"], ["Fotosynthese", "Glucose und O₂"]],
      "Fotosynthese ist assimilatorisch, die anderen drei Prozesse sind dissimilatorisch.")
order("Bringe die Teilschritte der Zellatmung in die richtige Reihenfolge.",
      ["Glykolyse", "Oxidative Decarboxylierung", "Citratzyklus", "Atmungskette"],
      "Glucose → Pyruvat → Acetyl-CoA → CO₂ und Reduktionsäquivalente → ATP und H₂O.")
order("Ordne den Weg der Wasserstoffatome (Elektronen) bei der Zellatmung.",
      ["Substrate (z. B. Glucose, Pyruvat)", "NAD⁺ wird zu NADH + H⁺", "Atmungskette", "Sauerstoff wird zu Wasser reduziert"],
      "Die Elektronen werden stufenweise auf O₂ übertragen.")
short("Wie heißt das Endprodukt der Glykolyse mit drei C-Atomen?", ["Pyruvat", "Brenztraubensäure"], "Pyruvat ist der Ausgangspunkt für Zellatmung und Gärung.")
short("Wie heißt das Coenzym, das den aktivierten Essigsäurerest in den Citratzyklus bringt? (Kurzname mit CoA)", ["Acetyl-CoA", "Acetyl CoA", "Acetyl-Coenzym A", "Acetylcoenzym A", "Acetyl-Coenzym-A"], "Acetyl-CoA ist der zentrale Zwischenstoff des Stoffwechsels.")
short("Wie nennt man den Abbau energiereicher organischer Stoffe zur Energiegewinnung allgemein? (Begriff mit D)", ["Dissimilation", "dissimilatorischer Stoffwechsel", "Katabolismus"], "Assimilation = Aufbau, Dissimilation = Abbau.")
short("Wie nennt man den Aufbau körpereigener Stoffe aus aufgenommenen Stoffen? (Begriff mit A)", ["Assimilation", "Anabolismus"], "Assimilation braucht Energie.")
short("Wie heißt das Enzym, das den Protonenfluss in ATP-Bildung umsetzt?", ["ATP-Synthase", "ATP-Synthetase", "ATPase", "ATP Synthase"], "Es arbeitet wie ein winziger Rotor.")
tf("Autotrophe Lebewesen bauen organische Stoffe aus anorganischen Stoffen auf.", True, "Richtig. Das Gegenstück sind heterotrophe Lebewesen, die organische Stoffe aufnehmen müssen.")
tf("Die Zellatmung ist ein Prozess, bei dem Energie freigesetzt wird (exergonisch).", True, "Richtig. Die Energie wird teils in ATP gespeichert, der Rest als Wärme abgegeben.")
tf("Bei Sauerstoffmangel steigt in Muskelzellen die Milchsäuregärung.", True, "Richtig. Dadurch kann die Glykolyse weiterlaufen.")
mc("Welche Rolle hat ATP in der Zelle?",
   ["Es ist der universelle Energieüberträger.", "Es speichert Erbinformation.", "Es ist ein Enzym.", "Es bildet Zellwand."], 0, "Die Spaltung von ATP zu ADP + Pᵢ liefert Energie für Arbeit, Transport und Synthesen.")
mc("Was geschieht bei der Hydrolyse von ATP?",
   ["ATP wird zu ADP und Phosphat gespalten, Energie wird frei.", "ADP wird zu ATP aufgebaut, Energie wird gespeichert.", "Glucose wird zu Pyruvat.", "Wasser wird gespalten."], 0, "Die Reaktion ist exergonisch und treibt endergone Prozesse an (Kopplung).")
mc("Welche Aussage zu Assimilation und Dissimilation ist richtig?",
   ["Produkte der Fotosynthese sind Edukte der Zellatmung und umgekehrt.", "Beide laufen nur in Tieren ab.", "Beide sind identisch.", "Sie haben keine Beziehung zueinander."], 0, "Stoffkreisläufe verbinden Assimilation und Dissimilation, der Energiefluss geht jedoch nur in eine Richtung.")
mc("Welche Bedeutung hat Acetyl-CoA im Stoffwechsel?",
   ["Es ist Zwischenprodukt beim Abbau und Aufbau von Kohlenhydraten, Fetten und teilweise Aminosäuren.", "Es speichert nur Erbinformation.", "Es ist ein Enzym.", "Es wird nur bei der Gärung gebildet."], 0, "Fettsäuren werden zu Acetyl-CoA abgebaut und aus Acetyl-CoA aufgebaut.")
mc("Fette liefern pro Gramm mehr Energie als Kohlenhydrate. Warum?",
   ["Fette sind stärker reduziert (enthalten mehr Wasserstoff, weniger Sauerstoff).", "Fette enthalten mehr Wasser.", "Fette enthalten mehr Sauerstoff.", "Fette sind kleiner."], 0, "Je mehr C–H-Bindungen oxidiert werden können, desto mehr Energie wird frei.")
mc("Welche Lebewesen gewinnen Energie durch Chemosynthese, z. B. nitrifizierende Bakterien?",
   ["Sie nutzen die Energie aus der Oxidation anorganischer Stoffe wie Ammonium zur Assimilation von CO₂.", "Sie nutzen Licht.", "Sie bauen Stärke mit Chlorophyll auf.", "Sie fressen Pflanzen."], 0, "Nitrifizierende Bakterien oxidieren NH₄⁺ zu Nitrit bzw. Nitrat.")
mc("Welche Beobachtung zeigt, dass keimende Erbsen Zellatmung betreiben?",
   ["Es wird O₂ verbraucht, CO₂ und Wärme entstehen.", "Es wird nur Licht abgegeben.", "Es wird Stärke ausgeschieden.", "Es wird nur Wasser aufgenommen."], 0, "Das lässt sich mit Kalkwasser (CO₂) und einem Thermometer zeigen.")
mc("Wie kann man experimentell zeigen, dass die Zellatmung von der Temperatur abhängt?",
   ["Man misst bei verschiedenen Temperaturen den CO₂-Ausstoß oder O₂-Verbrauch.", "Man misst die Zellwanddicke.", "Man misst die Chlorophyllmenge.", "Man zählt Zellkerne."], 0, "Auch die Atmung folgt einer Optimumkurve, weil Enzyme beteiligt sind.")
tf("Bei Sauerstoffmangel kann die Atmungskette weiterarbeiten, weil Sauerstoff dafür nicht gebraucht wird.", False, "Falsch. Ohne O₂ als letzten Elektronenakzeptor stockt die Atmungskette.")
free("Erkläre, warum die Zellatmung deutlich mehr ATP liefert als die Gärung, obwohl beide mit der Glykolyse beginnen.",
     "Bei Gärung bleibt das Pyruvat bzw. ein Folgeprodukt (Ethanol, Lactat) energiereich. Es wird nur in der Glykolyse ATP gebildet (netto 2). Bei der Zellatmung wird Pyruvat vollständig zu CO₂ oxidiert, dabei entstehen viele NADH + H⁺ und FADH₂. Deren Elektronen treiben die Atmungskette an, die einen Protonengradienten für die ATP-Synthase liefert. Dadurch entstehen etwa 30 ATP je Glucose.",
     ["Gärung: unvollständiger Abbau, nur 2 ATP", "Zellatmung: vollständige Oxidation", "Atmungskette und Protonengradient"])
free("Beschreibe, wie Fotosynthese und Zellatmung zusammenhängen (Stoffe und Energie).",
     "Fotosynthese baut aus CO₂ und H₂O mit Lichtenergie Glucose und O₂ auf. Zellatmung baut Glucose mit O₂ zu CO₂ und H₂O ab und setzt Energie (ATP) frei. Die Stoffe laufen im Kreislauf, die Energie jedoch nicht: Lichtenergie wird letztlich als Wärme abgegeben.",
     ["Stoffkreislauf", "Energie fließt einseitig"])


TOPICS.append({"id": "q_neuro", "name": "Neurobiologie: Neuron, Potenziale und Synapse", "grade": "11/12"})
topic("q_neuro")
mc("Aus welchen Hauptteilen besteht ein typisches Neuron?",
   ["Zellkörper (Soma), Dendriten und Axon (Neurit)", "Zellwand, Vakuole und Chloroplasten", "Kern, Zentriolen und Zilien", "nur aus Axonen"], 0,
   "Dendriten nehmen Signale auf, das Axon leitet sie weiter, im Soma liegen Zellkern und Stoffwechsel.")
mc("Welche Aufgabe haben Dendriten?",
   ["Aufnahme von Erregung anderer Zellen", "Weiterleitung über große Strecken", "Bildung von Myelin", "Speicherung von Fett"], 0, "Dendriten bilden viele verzweigte Fortsätze mit großer Oberfläche.")
mc("Wie nennt man die Stelle, an der das Axon vom Soma abgeht und die Erregung (Aktionspotenziale) ausgelöst wird?",
   ["Axonhügel", "Ranvier-Schnürring", "Endknöpfchen", "Synapsenspalt"], 0, "Am Axonhügel werden die Potenziale verrechnet, bei Erreichen des Schwellenwerts entsteht ein Aktionspotenzial.")
mc("Welche Zellen bilden im peripheren Nervensystem die Myelinscheide?",
   ["Schwann-Zellen", "Blutzellen", "Muskelzellen", "Drüsenzellen"], 0, "Im Zentralnervensystem übernehmen Oligodendrocyten diese Aufgabe.")
mc("Was ist ein Ruhepotenzial?",
   ["eine Spannung über der Membran einer nicht erregten Nervenzelle (innen negativ)", "eine Spannung nur während der Erregung", "ein Hormon", "ein Neurotransmitter"], 0, "Beim Neuron liegt sie bei etwa −70 mV.")
mc("Wie groß ist das Ruhepotenzial einer Nervenzelle typischerweise?",
   ["etwa −70 mV", "etwa +70 mV", "etwa 0 mV", "etwa −700 mV"], 0, "Die Innenseite der Membran ist gegenüber außen negativ geladen.")
mc("Wie kommt das Ruhepotenzial hauptsächlich zustande?",
   ["Die Membran ist für K⁺ durchlässig (Kaliumkanäle), K⁺ strömt aus der Zelle, organische Anionen bleiben zurück.", "Natrium strömt frei in die Zelle.", "Durch ATP-Spaltung im Axon.", "Durch Wasseraufnahme."], 0,
   "Das chemische Gefälle treibt K⁺ nach außen, die entstehende Ladung zieht K⁺ zurück: Ein Gleichgewicht stellt sich ein.")
mc("Welche Aufgabe hat die Na-K-Pumpe für das Ruhepotenzial?",
   ["Sie erhält die Ionenkonzentrationsunterschiede aufrecht.", "Sie öffnet Natriumkanäle.", "Sie bildet Transmitter.", "Sie baut Myelin."], 0, "Ohne Pumpe würden sich Ionenunterschiede langsam ausgleichen.")
cloze("Im Ruhezustand befinden sich innerhalb der Zelle viel ___ und außerhalb viel ___.",
      [["Kalium", "K⁺", "Kaliumionen", "Kalium-Ionen"], ["Natrium", "Na⁺", "Natriumionen", "Natrium-Ionen"]],
      "Die Na-K-Pumpe und die Durchlässigkeit der Membran erzeugen diese Verteilung.")
tf("Beim Ruhepotenzial ist die Innenseite der Axonmembran gegenüber der Außenseite negativ geladen.", True, "Richtig.")
mc("Wie wird das Membranpotenzial einer Nervenzelle gemessen?",
   ["mit Mikroelektroden und einem Oszilloskop oder Spannungsmessgerät", "mit einer Waage", "mit Kalkwasser", "mit einem Lichtmikroskop allein"], 0, "Eine Elektrode steckt im Axon, die andere liegt außen (Bezugselektrode).")
order("Bringe die Phasen eines Aktionspotenzials in die richtige Reihenfolge.",
      ["Ruhepotenzial", "Depolarisation", "Repolarisation", "Hyperpolarisation", "Ruhepotenzial wird wieder erreicht"],
      "Nach der Hyperpolarisation (Nachpotenzial) stellt die Na-K-Pumpe die Ausgangsverteilung wieder her.")
mc("Was geschieht bei der Depolarisation?",
   ["Spannungsgesteuerte Na⁺-Kanäle öffnen, Na⁺ strömt in die Zelle.", "K⁺-Kanäle bleiben offen, Na⁺ strömt heraus.", "Die Zelle nimmt Cl⁻ auf.", "Die Na-K-Pumpe stoppt."], 0, "Das Membranpotenzial steigt bis in den positiven Bereich (Overshoot, etwa +30 mV).")
mc("Was geschieht bei der Repolarisation?",
   ["Na⁺-Kanäle schließen (inaktiviert), K⁺-Kanäle öffnen, K⁺ strömt aus.", "Na⁺ strömt weiter ein.", "Ca²⁺ strömt aus.", "Es wird ATP gebildet."], 0, "Dadurch wird das Innere wieder negativ.")
mc("Warum kommt es nach dem Aktionspotenzial zur Hyperpolarisation?",
   ["Die K⁺-Kanäle bleiben kurz länger geöffnet, mehr K⁺ strömt aus.", "Na⁺-Kanäle bleiben offen.", "Die Na-K-Pumpe fällt aus.", "Wasser strömt in die Zelle."], 0, "Das Potenzial liegt kurz unter dem Ruhepotenzial.")
mc("Was bedeutet das Alles-oder-Nichts-Gesetz bei Aktionspotenzialen?",
   ["Ein Aktionspotenzial entsteht nur beim Erreichen des Schwellenwertes und hat dann immer dieselbe Größe.", "Je stärker der Reiz, desto größer die Amplitude.", "Es entsteht immer ein Aktionspotenzial.", "Es entsteht nie ein Aktionspotenzial."], 0, "Die Reizstärke wird über die Frequenz der Aktionspotenziale codiert.")
mc("Wie wird die Stärke eines Reizes im Nervensystem codiert?",
   ["durch die Frequenz der Aktionspotenziale", "durch die Amplitude der Aktionspotenziale", "durch die Länge des Axons", "durch die Zahl der Dendriten"], 0, "Stärkerer Reiz bedeutet mehr Aktionspotenziale pro Zeit.")
mc("Was versteht man unter der Refraktärzeit?",
   ["Eine kurze Zeit nach einem Aktionspotenzial, in der kein oder nur ein stärkerer Reiz ein neues Aktionspotenzial auslöst.", "Die Zeit der Depolarisation.", "Die Dauer des Ruhepotenzials.", "Die Zeit bis zur Transmitterfreisetzung."], 0, "Die Na⁺-Kanäle sind inaktiviert. Die Refraktärzeit sorgt für die Richtung der Erregungsleitung.")
tf("Die Refraktärzeit verhindert, dass sich die Erregung am Axon rückwärts ausbreitet.", True, "Richtig, hinter dem Aktionspotenzial sind die Na⁺-Kanäle noch inaktiviert.")
mc("Wie breitet sich eine Erregung an einem marklosen Axon aus?",
   ["kontinuierlich: Lokalströme depolarisieren die Nachbarbereiche bis zum Schwellenwert", "sprunghaft", "durch Diffusion von Transmittern", "durch Muskelzug"], 0, "Das Aktionspotenzial wandert Stück für Stück entlang des Axons.")
mc("Wie breitet sich die Erregung an einem markhaltigen Axon aus?",
   ["saltatorisch, von Schnürring zu Schnürring", "kontinuierlich entlang der ganzen Membran", "gar nicht", "nur in den Dendriten"], 0, "Nur an den Ranvier-Schnürringen sind Ionenkanäle, die Myelinhülle isoliert den Rest.")
mc("Welchen Vorteil hat die saltatorische Erregungsleitung?",
   ["höhere Leitungsgeschwindigkeit und geringerer Energieaufwand", "größere Amplitude", "kein Ionenfluss nötig", "mehr Transmitter"], 0, "Es sind weniger Ionenverschiebungen und weniger ATP für die Na-K-Pumpe nötig.")
mc("Von welchen Faktoren hängt die Leitungsgeschwindigkeit eines Axons ab?",
   ["Axondurchmesser und Myelinisierung", "Farbe des Axons", "Zahl der Zellkerne", "Alter der Person"], 0, "Dicke und myelinisierte Axone leiten schneller.")
tf("Bei der Multiplen Sklerose wird die Myelinscheide geschädigt, wodurch die Erregungsleitung gestört ist.", True, "Richtig. Das Immunsystem greift dabei Myelin an.")
mc("Wie heißt die Kontaktstelle zwischen zwei Nervenzellen?",
   ["Synapse", "Axonhügel", "Ranvier-Schnürring", "Dendrit"], 0, "Bei der chemischen Synapse wird das Signal durch einen Transmitter übertragen.")
order("Bringe den Ablauf der Erregungsübertragung an einer erregenden chemischen Synapse in die richtige Reihenfolge.",
      ["Aktionspotenzial erreicht das Endknöpfchen", "Ca²⁺-Kanäle öffnen, Ca²⁺ strömt ein", "Vesikel verschmelzen mit der präsynaptischen Membran, Transmitter wird freigesetzt", "Transmitter bindet an Rezeptoren der postsynaptischen Membran", "Na⁺-Kanäle öffnen, es entsteht ein EPSP"],
      "Ca²⁺ ist das Signal zur Exocytose der Vesikel.")
mc("Welche Aufgabe hat Ca²⁺ in der präsynaptischen Endigung?",
   ["Es löst die Verschmelzung der Vesikel mit der Membran aus.", "Es bindet an den Rezeptor.", "Es spaltet den Transmitter.", "Es bildet Myelin."], 0, "Ohne Ca²⁺ gibt es keine Transmitterfreisetzung.")
mc("Welche Funktion hat die Acetylcholinesterase?",
   ["Sie spaltet Acetylcholin im synaptischen Spalt und beendet so das Signal.", "Sie bildet Acetylcholin.", "Sie öffnet Natriumkanäle.", "Sie baut Myelin ab."], 0, "Das gespaltene Cholin wird zum Teil wieder aufgenommen.")
mc("Was ist ein EPSP?",
   ["erregendes postsynaptisches Potenzial (Depolarisation)", "hemmendes Potenzial", "ein Aktionspotenzial", "das Ruhepotenzial"], 0, "Es ist ein graduiertes Potenzial, dessen Größe von der Transmittermenge abhängt.")
mc("Was ist ein IPSP und wodurch entsteht es?",
   ["hemmendes postsynaptisches Potenzial, z. B. durch Öffnung von Cl⁻- oder K⁺-Kanälen (Hyperpolarisation)", "erregendes Potenzial", "ein Aktionspotenzial", "eine Ruhepause"], 0, "Das IPSP verringert die Wahrscheinlichkeit eines Aktionspotenzials im Postneuron.")
mc("Wie wird bei der räumlichen Summation die Erregung verrechnet?",
   ["EPSPs und IPSPs mehrerer Synapsen gleichzeitig addieren sich am Axonhügel.", "Ein Neuron sendet nacheinander Signale.", "Das Axon teilt sich.", "Transmitter werden gespeichert."], 0, "Erreicht die Summe den Schwellenwert, entsteht ein Aktionspotenzial.")
mc("Was versteht man unter zeitlicher Summation?",
   ["Schnell aufeinander folgende EPSPs einer Synapse addieren sich.", "Mehrere Synapsen feuern gleichzeitig.", "Das Aktionspotenzial wird länger.", "Die Refraktärzeit entfällt."], 0, "Ist die Folge schnell genug, bauen sich die Potenziale auf.")
tf("Bei einer chemischen Synapse ist die Erregungsübertragung nur in eine Richtung möglich.", True, "Richtig. Transmitter wird nur präsynaptisch freigesetzt, Rezeptoren sitzen nur postsynaptisch.")
mc("Was ist die neuromuskuläre Synapse (motorische Endplatte)?",
   ["Synapse zwischen einem Motoneuron und einer Muskelfaser, Transmitter ist Acetylcholin", "Synapse zwischen zwei Sinneszellen", "Synapse im Auge", "Kontakt zweier Muskeln"], 0, "Ein Aktionspotenzial der Motoneuronen löst in der Muskelfaser Kontraktion aus.")
mc("Curare hemmt die Wirkung von Acetylcholin an der Endplatte, weil es die Rezeptoren blockiert. Was folgt?",
   ["Die Muskulatur wird gelähmt.", "Die Muskulatur verkrampft dauerhaft.", "Die Herzfrequenz wird erhöht.", "Nichts passiert."], 0, "Curare konkurriert mit Acetylcholin um den Rezeptor, es löst aber kein EPSP aus.")
mc("Botulinumtoxin verhindert die Freisetzung von Acetylcholin. Welche Folge hat das?",
   ["schlaffe Lähmung der Muskeln", "Muskelkrämpfe", "erhöhte Erregbarkeit", "Fieber"], 0, "Botulinum ist ein starkes Nervengift, in kleinen Dosen wird es medizinisch genutzt.")
mc("Nervengifte wie E 605 hemmen die Acetylcholinesterase. Welche Folge hat das?",
   ["Acetylcholin bleibt im Spalt, die Muskeln sind dauererregt (Krämpfe).", "Acetylcholin wird schneller abgebaut.", "Die Muskeln erschlaffen sofort.", "Es wird mehr Myelin gebildet."], 0, "Dauererregung führt zu Krämpfen und zum Tod durch Atemlähmung.")
mc("Welche Wirkung haben viele Drogen (z. B. Cocain) auf die Synapse?",
   ["Sie verändern Freisetzung, Wiederaufnahme oder Abbau von Transmittern.", "Sie vermehren Zellkerne.", "Sie lösen Zellwände auf.", "Sie verändern das Erbgut sofort."], 0, "Cocain blockiert die Wiederaufnahme von Dopamin, der Transmitter bleibt länger wirksam.")
mc("Nikotin bindet an bestimmte Acetylcholin-Rezeptoren. Wie nennt man solche Stoffe, die einen Rezeptor aktivieren?",
   ["Agonisten", "Antagonisten", "Inhibitoren", "Hormone"], 0, "Antagonisten blockieren Rezeptoren (z. B. Curare).")
match("Ordne dem Begriff die Aufgabe zu.",
      [["Axon", "leitet Erregung vom Zellkörper weg"], ["Dendrit", "nimmt Erregung auf"], ["Myelinscheide", "isoliert das Axon"], ["Synaptischer Spalt", "Raum zwischen prä- und postsynaptischer Membran"]],
      "Der Bau des Neurons passt zu seiner Funktion.")
match("Ordne dem Ion seine Rolle im Aktionspotenzial zu.",
      [["Na⁺-Einstrom", "Depolarisation"], ["K⁺-Ausstrom", "Repolarisation"], ["Ca²⁺-Einstrom (Endknöpfchen)", "Transmitterfreisetzung"], ["Na-K-Pumpe", "Wiederherstellung der Ionenverteilung"]],
      "Die Ionenströme erklären den Verlauf der Potenzialkurve.")
match("Ordne dem Teil des Nervensystems die Aufgabe zu.",
      [["Sympathicus", "Leistungssteigerung, z. B. Pulsbeschleunigung"], ["Parasympathicus", "Ruhe und Verdauung"], ["ZNS", "Gehirn und Rückenmark"], ["Peripheres Nervensystem", "Nerven außerhalb von Gehirn und Rückenmark"]],
      "Sympathicus und Parasympathicus bilden das vegetative (autonome) Nervensystem.")
short("Wie heißt der Fachbegriff für die Umkehr der Membranspannung von negativ zu positiv während des Aktionspotenzials? (ein Begriff)", ["Depolarisation", "Overshoot"], "Bei der Depolarisation steigt das Potenzial von −70 mV in positive Werte.")
short("Wie nennt man die Einschnürungen zwischen den Myelinhüllen am Axon?", ["Ranvier-Schnürringe", "Schnürringe", "Ranvier'sche Schnürringe", "Ranvierscher Schnürring", "Ranvier-Schnürring"], "An diesen Stellen springt die Erregung.")
short("Wie heißt der klassische Transmitter an der motorischen Endplatte?", ["Acetylcholin", "ACh"], "Er wird von der Acetylcholinesterase abgebaut.")
short("Wie heißen die Fortsätze einer Nervenzelle, die Erregung aufnehmen?", ["Dendriten", "Dendrit"], "Dendron = Baum, wegen der Verzweigung.")
short("Wie nennt man das Teil des vegetativen Nervensystems, das den Körper auf Leistung und Stress einstellt?", ["Sympathicus", "Sympathikus"], "Sein Gegenspieler ist der Parasympathicus.")
tf("Ein stärkerer Reiz erzeugt ein größeres Aktionspotenzial.", False, "Falsch. Die Amplitude bleibt gleich, nur die Frequenz steigt.")
tf("Hemmende Synapsen können das Auslösen eines Aktionspotenzials im Postneuron unwahrscheinlicher machen.", True, "Richtig, über IPSPs wird die Summe unter den Schwellenwert gedrückt.")
tf("Der Transmitter überquert den synaptischen Spalt durch Diffusion.", True, "Richtig. Der Spalt ist nur etwa 20 nm breit.")
free("Erkläre, wie ein Aktionspotenzial entsteht. Gehe auf die Rolle der Na⁺- und K⁺-Kanäle ein.",
     "Ein überschwelliger Reiz öffnet spannungsgesteuerte Na⁺-Kanäle, Na⁺ strömt ein, das Innere wird positiv (Depolarisation). Dann schließen die Na⁺-Kanäle (Inaktivierung) und K⁺-Kanäle öffnen verzögert, K⁺ strömt aus (Repolarisation). Wegen der noch geöffneten K⁺-Kanäle kommt es zur Hyperpolarisation, danach stellt die Na-K-Pumpe die Verteilung wieder her.",
     ["Na⁺-Einstrom und Depolarisation", "K⁺-Ausstrom und Repolarisation", "Schwellenwert/Pumpe"])
free("Vergleiche kontinuierliche und saltatorische Erregungsleitung.",
     "Kontinuierlich: markloses Axon, Aktionspotenzial entlang der ganzen Membran, langsam und energieaufwändig. Saltatorisch: markhaltiges Axon, nur an den Ranvier-Schnürringen entstehen Aktionspotenziale, die Erregung springt zwischen den Schnürringen, schneller und sparsamer.",
     ["kontinuierlich markloses Axon", "saltatorisch Schnürringe", "Geschwindigkeit/Energie"])


TOPICS.append({"id": "q_oeko", "name": "Ökologie: Populationen, Stoffkreisläufe und Sukzession", "grade": "11/12"})
topic("q_oeko")
mc("Was beschreibt die ökologische Potenz einer Art?",
   ["die Fähigkeit, Schwankungen eines Umweltfaktors zu ertragen", "die Zahl der Nachkommen", "die Größe des Reviers", "die Fressgeschwindigkeit"], 0, "Die Potenz zeigt sich in der Toleranzkurve: Optimum, Pessimum, Toleranzbereich.")
mc("Welche Bereiche zeigt eine Toleranzkurve?",
   ["Optimum, Pessimum und Toleranzgrenzen (Minimum und Maximum)", "nur das Optimum", "nur Minimum und Maximum", "Vorkommen und Fehlen von Arten gleichzeitig"], 0, "Außerhalb der Toleranzgrenzen ist kein Überleben möglich, im Pessimum nur kurzzeitig.")
mc("Was bedeutet der Begriff stenök?",
   ["Die Art hat eine geringe ökologische Potenz (enger Toleranzbereich).", "Die Art hat einen weiten Toleranzbereich.", "Die Art lebt im Wasser.", "Die Art ist ausgestorben."], 0, "Euryök = weite Potenz, stenök = enge Potenz.")
mc("Welche Art ist für einen Umweltfaktor eurytherm?",
   ["eine Art, die große Temperaturschwankungen verträgt", "eine Art, die nur bei kalten Temperaturen lebt", "eine Art, die nur im Wasser lebt", "eine Art ohne Stoffwechsel"], 0, "Eurytherm (viele Temperaturen) im Gegensatz zu stenotherm.")
mc("Was versteht man unter der Präferenz einer Art?",
   ["Bevorzugter Aufenthaltsbereich bzw. Vorzugsbereich eines Umweltfaktors", "Der Toleranzbereich", "Das Minimum", "Das Maximum der Population"], 0, "Die Präferenz kann man im Wahlversuch (z. B. Temperaturorgel) messen.")
mc("Was beschreibt die ökologische Nische einer Art?",
   ["die Gesamtheit aller Umweltbeziehungen und Ansprüche der Art", "nur ihren Wohnort", "nur ihre Nahrung", "nur ihr Revier"], 0, "Der Begriff beschreibt die Rolle der Art im Ökosystem, nicht nur den Ort (Biotop).")
mc("Zwei Arten besetzen dieselbe Nische. Was geschieht nach dem Konkurrenzausschlussprinzip auf Dauer?",
   ["Eine Art verdrängt die andere oder sie spalten die Nische auf.", "Beide wachsen unbegrenzt.", "Beide sterben aus.", "Keine Veränderung."], 0, "Gause zeigte das mit Pantoffeltierchen. Ökologische Einnischung ermöglicht Koexistenz.")
mc("Was versteht man unter interspezifischer Konkurrenz?",
   ["Konkurrenz zwischen Individuen verschiedener Arten", "Konkurrenz zwischen Individuen derselben Art", "Zusammenarbeit zweier Arten", "Kampf um ein Weibchen"], 0, "Konkurrenz innerhalb einer Art heißt intraspezifisch.")
mc("Was versteht man unter einer Symbiose?",
   ["enges Zusammenleben zweier Arten zum gegenseitigen Nutzen", "Beziehung, in der ein Partner geschädigt wird", "Fressbeziehung", "Konkurrenz um Licht"], 0, "Beispiele: Mykorrhiza (Pilz und Baum), Flechten, Knöllchenbakterien an Hülsenfrüchten.")
mc("Was ist ein Beispiel für Parasitismus?",
   ["Bandwurm im Darm eines Menschen", "Mykorrhiza", "Flechten", "Bestäubung durch Bienen"], 0, "Der Parasit nutzt den Wirt und schädigt ihn, tötet ihn aber meist nicht sofort.")
mc("Wie lautet die erste Lotka-Volterra-Regel?",
   ["Population von Räuber und Beute schwanken periodisch, die Maxima des Räubers sind zeitlich verschoben.", "Räuber sterben immer aus.", "Beute nimmt immer zu.", "Beide bleiben konstant."], 0, "Auf das Maximum der Beute folgt zeitversetzt das Maximum der Räuber.")
mc("Wie lautet die zweite Lotka-Volterra-Regel (Konstanz der Mittelwerte)?",
   ["Die Mittelwerte der Populationsgrößen bleiben langfristig konstant.", "Die Populationen wachsen unbegrenzt.", "Die Räuber sterben aus.", "Die Beute vermehrt sich nicht."], 0, "Trotz der Schwankungen bleiben die Durchschnittswerte über viele Perioden gleich.")
mc("Wie lautet die dritte Lotka-Volterra-Regel (Störung der Mittelwerte)?",
   ["Werden Räuber und Beute gleichermaßen dezimiert, erholt sich zuerst die Beute, danach der Räuber.", "Der Räuber erholt sich zuerst.", "Beide erholen sich gleichzeitig.", "Nur der Räuber erholt sich."], 0, "Nach einer Dezimierung (z. B. durch ein Insektizid) steigt die Beutepopulation schneller an.")
mc("Welche Aussage gilt für das Räuber-Beute-System bei Ausfall des Räubers?",
   ["Die Beutepopulation kann stark wachsen und dann durch Nahrungsmangel einbrechen.", "Die Beutepopulation sinkt sofort.", "Es ändert sich nichts.", "Die Beute wird zum Räuber."], 0, "Dichteabhängige Faktoren (Nahrung, Krankheit) begrenzen dann die Population.")
mc("Was sind dichteabhängige Faktoren?",
   ["Faktoren, deren Wirkung mit der Populationsdichte zunimmt, z. B. Nahrungskonkurrenz und Parasiten", "Faktoren wie Frost, die unabhängig von der Dichte wirken", "Faktoren nur im Wasser", "Faktoren, die nur Pflanzen betreffen"], 0, "Dichteunabhängig sind z. B. Frost oder Überschwemmung.")
mc("Wie sieht das Wachstum einer Population bei unbegrenzten Ressourcen aus?",
   ["exponentiell", "linear", "periodisch", "konstant"], 0, "Bei begrenzten Ressourcen entsteht eine logistische Kurve (Sättigungswert K, Kapazitätsgrenze).")
mc("Wie nennt man die maximale Populationsgröße, die ein Lebensraum dauerhaft tragen kann?",
   ["Umweltkapazität (Kapazitätsgrenze, K)", "Toleranzbereich", "Biomasse", "Potenz"], 0, "Bei der Annäherung an K wird das Wachstum langsamer, die Kurve wird S-förmig.")
mc("Wie nennt man die vertikale Gliederung des Waldes in Schichten?",
   ["Stratifikation", "Sukzession", "Aspektfolge", "Kolonisation"], 0, "Moos-, Kraut-, Strauch- und Baumschicht.")
mc("Was versteht man unter einer Aspektfolge?",
   ["jahreszeitlich wechselndes Erscheinungsbild (z. B. Frühblüher, Sommer, Herbst) einer Lebensgemeinschaft", "die Sukzession über Jahrhunderte", "die Nahrungskette", "die Fruchtfolge im Ackerbau"], 0, "Frühblüher wie Buschwindröschen nutzen das Licht vor dem Laubaustrieb der Bäume.")
mc("Wie nennt man die zeitliche Abfolge von Lebensgemeinschaften an einem Standort?",
   ["Sukzession", "Stratifikation", "Symbiose", "Konkurrenz"], 0, "Sukzession führt von Pionieren zum Klimax- bzw. Schlusswald.")
order("Bringe die Stadien einer Primärsukzession auf Fels in die richtige Reihenfolge.",
      ["Pionierorganismen (Flechten, Moose)", "Gräser und Kräuter", "Sträucher", "Pionierbäume (z. B. Birke)", "Schlusswald (z. B. Buchenwald)"],
      "Mit der Zeit verändern die Lebewesen den Boden und das Mikroklima und ermöglichen neue Arten.")
mc("Was unterscheidet Primär- und Sekundärsukzession?",
   ["Primär: Besiedlung von Neuland ohne Boden; sekundär: Besiedlung nach Störung auf vorhandenem Boden.", "Primär ist schneller.", "Sekundär beginnt auf Fels.", "Kein Unterschied."], 0, "Beispiele: Gletscherrückzug (primär), Brandfläche oder Brache (sekundär).")
mc("Wodurch ist ein Klimaxstadium gekennzeichnet?",
   ["relativ stabiles Endstadium, das sich im Gleichgewicht mit dem Klima befindet", "Pionierstadium", "Zerstörung", "ein Gewässer"], 0, "Die Artenzusammensetzung ändert sich dann kaum noch.")
tf("Pionierarten sind meist konkurrenzschwach, aber anspruchslos und besiedeln neue Flächen als erste.", True, "Richtig. Pionierarten schaffen Bedingungen für nachfolgende Arten.")
mc("Welche Nahrungsbeziehung entspricht der Reihe Gras → Heuschrecke → Frosch → Storch?",
   ["Nahrungskette mit Produzent, Primär-, Sekundär- und Tertiärkonsument", "Symbiose", "Stoffkreislauf", "Sukzession"], 0, "Gras ist Produzent, die anderen sind Konsumenten verschiedener Ordnung.")
mc("Welche Aufgabe haben Destruenten im Ökosystem?",
   ["Sie bauen organische Reste zu anorganischen Stoffen ab (Mineralisierung).", "Sie betreiben Fotosynthese.", "Sie fressen Produzenten.", "Sie sind nur Parasiten."], 0, "Bakterien und Pilze schließen den Stoffkreislauf.")
mc("Wie viel der aufgenommenen Energie gelangt etwa in die nächste Trophieebene?",
   ["etwa 10 %", "etwa 90 %", "100 %", "etwa 50 %"], 0, "Der größte Teil wird in der Zellatmung als Wärme abgegeben (Zehn-Prozent-Regel).")
mc("Warum gibt es in der Regel nur 4 bis 5 Trophieebenen?",
   ["Die verfügbare Energie nimmt von Stufe zu Stufe stark ab.", "Es gibt keine Konsumenten mehr.", "Es fehlt Sauerstoff.", "Die Sonne scheint nicht."], 0, "Auf höheren Ebenen reicht die Energie für größere Populationen nicht aus.")
tf("In einem Ökosystem fließt die Energie im Kreislauf, die Stoffe fließen einseitig.", False, "Falsch. Stoffe zirkulieren, die Energie fließt einseitig (Sonne → Wärme).")
mc("Welcher Vorgang entzieht der Atmosphäre Kohlenstoffdioxid?",
   ["Fotosynthese", "Zellatmung", "Verbrennung fossiler Brennstoffe", "Vulkanismus"], 0, "Fotosynthese bindet Kohlenstoff in organischen Verbindungen.")
mc("Welche Vorgänge setzen CO₂ in die Atmosphäre frei?",
   ["Zellatmung, Verbrennung und Zersetzung", "nur Fotosynthese", "nur Verwitterung", "keiner"], 0, "Dazu zählt auch die Verbrennung fossiler Energieträger durch den Menschen.")
mc("Was sind Kohlenstoffsenken?",
   ["Speicher, die mehr CO₂ aufnehmen als abgeben, z. B. Wälder, Moore, Ozeane", "Quellen für CO₂", "Orte ohne Kohlenstoff", "Vulkane"], 0, "Moore und Wälder speichern Kohlenstoff in Biomasse und Torf.")
mc("Was bewirkt der anthropogene Treibhauseffekt?",
   ["Zusätzliche Treibhausgase verstärken die Rückstrahlung der Wärme und erwärmen die Erde.", "Er kühlt die Erde.", "Er verhindert Sonneneinstrahlung.", "Er erhöht den Sauerstoffgehalt."], 0, "Die zusätzlichen Emissionen von CO₂ und CH₄ erhöhen die Durchschnittstemperatur.")
multi("Welche Gase tragen zum Treibhauseffekt bei?",
      ["Kohlenstoffdioxid", "Methan", "Distickstoffoxid (Lachgas)", "Wasserdampf", "Argon", "Stickstoff (N₂)"], [0, 1, 2, 3], "N₂ und Argon sind keine Treibhausgase, sie absorbieren kaum Infrarotstrahlung.")
mc("Welche Bakterien wandeln in Knöllchen von Hülsenfrüchten Luftstickstoff in verwertbare Form um?",
   ["Knöllchenbakterien (Rhizobien)", "Milchsäurebakterien", "Cyanobakterien allein", "Darmbakterien"], 0, "Luftstickstoff wird zu Ammonium fixiert, die Pflanze liefert Zucker.")
order("Bringe die Schritte des Stickstoffkreislaufs in eine sinnvolle Reihenfolge, beginnend mit dem Abbau von Proteinen.",
      ["Ammonifikation (Proteine zu Ammonium)", "Nitrifikation zu Nitrit", "Nitrifikation zu Nitrat", "Aufnahme des Nitrats durch Pflanzen", "Denitrifikation zu N₂"],
      "Nitrifizierende Bakterien oxidieren Ammonium über Nitrit zu Nitrat (Chemosynthese). Unter Sauerstoffmangel setzen Denitrifikanten N₂ frei.")
mc("Wie nennt man die Umwandlung von Nitrat zu molekularem Stickstoff durch Bakterien?",
   ["Denitrifikation", "Nitrifikation", "Ammonifikation", "Stickstofffixierung"], 0, "Sie findet bei Sauerstoffmangel im Boden statt.")
mc("Was ist eine Folge von Überdüngung mit Nitrat und Phosphat in Seen?",
   ["Eutrophierung mit Algenblüten und Sauerstoffmangel in der Tiefe", "Der See wird klarer.", "Mehr Sauerstoff am Seegrund.", "Weniger Algen."], 0, "Abgestorbene Algen werden unter Sauerstoffverbrauch abgebaut.")
mc("Was bedeutet Biodiversität?",
   ["Vielfalt der Arten, der genetischen Variabilität und der Lebensräume", "nur die Zahl der Individuen", "nur die Vielfalt der Pflanzen", "die Größe eines Waldes"], 0, "Man unterscheidet genetische, Arten- und Ökosystemvielfalt.")
mc("Warum ist eine hohe Artenvielfalt für die Stabilität eines Ökosystems günstig?",
   ["Der Ausfall einer Art kann eher durch andere ausgeglichen werden.", "Weil dann weniger Energie fließt.", "Weil es dann keine Konkurrenz gibt.", "Weil es dann keine Nahrungsketten gibt."], 0, "Redundanz erhöht die Resilienz.")
mc("Was bedeutet Renaturierung?",
   ["Wiederherstellung naturnaher Zustände, z. B. eines begradigten Flusses oder eines Moores", "Neubau einer Stadt", "Anlegen von Monokulturen", "Düngung von Feldern"], 0, "Renaturierung fördert Biodiversität und Hochwasserschutz.")
mc("Was versteht man unter dem ökologischen Fußabdruck?",
   ["die Fläche, die nötig ist, um den Ressourcenbedarf und die Abfälle eines Menschen oder einer Gruppe dauerhaft zu tragen", "die Größe eines Schuhs", "die Zahl der Haustiere", "der Wasserverbrauch allein"], 0, "Er wird in globalen Hektar angegeben und macht den Verbrauch vergleichbar.")
mc("Was kennzeichnet urbane Ökosysteme?",
   ["hoher Anteil versiegelter Flächen, Wärmeinsel-Effekt und viele gebietsfremde Arten", "keine Lebewesen", "reine Naturlandschaften", "sie sind Meere"], 0, "Städte können aber auch artenreich sein (Parks, Brachen).")
mc("Warum wird für den Erhalt mancher offener Landschaften (z. B. Magerrasen) Beweidung oder Mahd benötigt?",
   ["Sonst würden Sträucher und Wald (Sukzession) die Fläche besiedeln und lichtliebende Arten verdrängen.", "Sonst würde der Boden verdunsten.", "Sonst würde Wasser fehlen.", "Sonst würden sie versteinern."], 0, "Viele artenreiche Kulturlandschaften sind durch Nutzung entstanden und müssen gepflegt werden.")
mc("Welche Methode erfasst die Siedlungsdichte der Pflanzen auf einer Wiese quantitativ?",
   ["Zählen in Probeflächen (Quadratmethode)", "Messen der Temperatur", "Messen der pH-Werte", "Fotografieren der Wiese von Weitem"], 0, "Die Hochrechnung der Probefläche auf die Gesamtfläche liefert die Abundanz.")
mc("Welche Messgrößen gehören zu den abiotischen Faktoren bei einer Gewässeruntersuchung?",
   ["pH-Wert, Sauerstoffgehalt und Temperatur", "Zahl der Fische", "Zahl der Algenarten", "Konkurrenz und Parasitismus"], 0, "Biotische Faktoren sind Wechselwirkungen zwischen Lebewesen.")
match("Ordne den Begriff der passenden Beschreibung zu.",
      [["Produzent", "baut organische Stoffe aus anorganischen auf"], ["Konsument", "ernährt sich von organischen Stoffen anderer Lebewesen"], ["Destruent", "zersetzt organische Reste zu anorganischen Stoffen"], ["Pionierart", "Erstbesiedler einer neuen Fläche"]],
      "Diese Rollen bilden zusammen die Stoffkreisläufe.")
match("Ordne die Beziehung dem Beispiel zu.",
      [["Symbiose", "Mykorrhiza an Waldbäumen"], ["Parasitismus", "Zecke am Hund"], ["Räuber-Beute", "Luchs und Schneehase"], ["Konkurrenz", "zwei Pflanzenarten um Licht"]],
      "Wechselbeziehungen unterscheiden sich in Nutzen und Schaden für die Partner.")
short("Wie nennt man Pflanzen oder Tiere, die einen Faktor nur in engen Grenzen tolerieren? (Adjektiv)", ["stenök", "stenoek", "stenöke"], "Stenök bedeutet geringe ökologische Potenz.")
short("Wie heißt die Anreicherung von Nährstoffen in Gewässern mit Algenwachstum?", ["Eutrophierung", "Eutrophisierung"], "Ursache sind oft Phosphat und Nitrat aus Düngern und Abwasser.")
short("Wie nennt man die Besiedlung einer neuen Fläche und die Abfolge der Pflanzengesellschaften? (Begriff mit S)", ["Sukzession"], "Sukzession endet im Klimaxstadium.")
short("Wie heißt die Umwandlung von Ammonium in Nitrat durch Bakterien? (Begriff mit N)", ["Nitrifikation", "Nitrifizierung"], "Zuerst Nitritbildner, dann Nitratbildner.")
short("Wie nennt man Lebewesen, die organische Stoffe zu anorganischen abbauen? (Begriff mit D)", ["Destruenten", "Destruent", "Zersetzer", "Reduzenten"], "Pilze und Bakterien sind typische Destruenten.")
tf("Die ökologische Nische umfasst nur den Ort, an dem eine Art lebt.", False, "Falsch. Der Ort ist das Biotop. Die Nische umfasst alle Umweltansprüche und die Rolle der Art.")
tf("Intraspezifische Konkurrenz findet zwischen Individuen derselben Art statt.", True, "Richtig. Sie reguliert häufig die Populationsgröße.")
tf("Die Zehn-Prozent-Regel besagt, dass etwa 10 % der Energie einer Stufe auf die nächste Stufe übergehen.", True, "Richtig, als grobe Faustregel.")
free("Erkläre mit Lotka-Volterra, warum bei Luchs und Schneehase die Populationsgrößen periodisch schwanken.",
     "Mit vielen Hasen finden Luchse reichlich Nahrung und vermehren sich. Wenn die Luchse zahlreich sind, sinkt die Hasenpopulation. Dann fehlt den Luchsen Nahrung, sie nehmen ab. Danach kann die Hasenpopulation wieder steigen. Die Maxima des Räubers sind gegenüber der Beute zeitverzögert.",
     ["Beute steigt, Räuber folgt", "Räuber senkt Beute", "zeitliche Verschiebung, periodisch"])
free("Erkläre, wie die Kohlenstoffdioxid-Konzentration der Atmosphäre durch Landwirtschaft und Energieerzeugung beeinflusst wird und nenne eine Gegenmaßnahme.",
     "Die Verbrennung fossiler Brennstoffe und die Rodung von Wäldern setzen CO₂ frei und verringern die Senken, die Konzentration steigt und verstärkt den Treibhauseffekt. Gegenmaßnahmen sind z. B. erneuerbare Energien, Wiederaufforstung, Moorschutz oder Energiesparen.",
     ["Quellen nennen", "Senken/Verstärkung des Treibhauseffekts", "eine sinnvolle Maßnahme"])


TOPICS.append({"id": "q_molgen", "name": "Molekulargenetik, Genregulation und Gentechnik", "grade": "11/12"})
topic("q_molgen")
mc("Aus welchen Bausteinen besteht ein Nucleotid der DNA?",
   ["Desoxyribose, Phosphatrest und eine organische Base", "Ribose, Phosphatrest und Base", "Aminosäure und Phosphat", "Glycerin und drei Fettsäuren"], 0, "Die vier Basen der DNA sind Adenin, Thymin, Guanin und Cytosin.")
mc("Welche Basenpaare bilden sich in der DNA?",
   ["A–T und G–C", "A–G und T–C", "A–C und G–T", "A–U und G–C"], 0, "A und T sind durch zwei, G und C durch drei Wasserstoffbrücken verbunden.")
mc("Welche Base ersetzt Thymin in der RNA?",
   ["Uracil", "Adenin", "Guanin", "Cytosin"], 0, "RNA enthält Ribose und Uracil.")
mc("Wie sind die beiden Stränge der DNA-Doppelhelix angeordnet?",
   ["antiparallel", "parallel", "gekreuzt", "ringförmig verknotet"], 0, "Ein Strang läuft von 5' nach 3', der Gegenstrang von 3' nach 5'.")
mc("Welche Bindungen halten die beiden DNA-Stränge zusammen?",
   ["Wasserstoffbrücken zwischen den Basen", "Peptidbindungen", "Ionenbindungen zwischen Zuckern", "Disulfidbrücken"], 0, "Die Wasserstoffbrücken sind schwach genug, damit der Doppelstrang bei Replikation und Transkription geöffnet werden kann.")
mc("In einem DNA-Strang sind 20 % der Basen Adenin. Welchen Anteil hat Guanin im Doppelstrang?",
   ["30 %", "20 %", "40 %", "60 %"], 0, "A = T = 20 %, zusammen 40 %. Die restlichen 60 % teilen sich G und C: je 30 % (Chargaff-Regeln).")
mc("Was bedeutet semikonservative Replikation?",
   ["Jeder neue DNA-Doppelstrang besteht aus einem alten und einem neu synthetisierten Strang.", "Der alte Doppelstrang bleibt vollständig erhalten.", "Beide Stränge sind neu.", "Die DNA wird zerstört."], 0, "Das haben Meselson und Stahl 1958 mit Stickstoffisotopen gezeigt.")
mc("Welche Aufgabe hat die DNA-Polymerase?",
   ["Sie verknüpft Nucleotide am Matrizenstrang zu einem neuen Strang (5'→3').", "Sie öffnet die Doppelhelix.", "Sie bildet Proteine.", "Sie spaltet DNA im Lysosom."], 0, "Die Polymerase braucht einen Primer mit freiem 3'-Ende.")
mc("Welche Funktion hat die Helicase bei der Replikation?",
   ["Sie entwindet die DNA und trennt die Stränge.", "Sie verbindet Okazaki-Fragmente.", "Sie bildet Primer.", "Sie baut RNA ab."], 0, "Dadurch entsteht die Replikationsgabel.")
mc("Welche Aufgabe hat die DNA-Ligase?",
   ["Sie verknüpft Okazaki-Fragmente zu einem durchgehenden Strang.", "Sie öffnet die Helix.", "Sie bildet Aminosäuren.", "Sie transkribiert Gene."], 0, "Am Folgestrang wird die DNA in Stücken synthetisiert.")
mc("Warum entstehen am Folgestrang Okazaki-Fragmente?",
   ["Weil die Polymerase nur in 5'→3'-Richtung arbeitet, der Folgestrang aber entgegen der Öffnungsrichtung synthetisiert wird.", "Weil dort keine Polymerase wirkt.", "Weil dort RNA-Moleküle vorliegen.", "Weil die DNA dort beschädigt ist."], 0, "Der Leitstrang wird kontinuierlich, der Folgestrang diskontinuierlich gebildet.")
order("Bringe die Schritte der Replikation in die richtige Reihenfolge.",
      ["Helicase öffnet die Doppelhelix", "Primer lagert sich an", "DNA-Polymerase verlängert den Strang", "Ligase verknüpft die Fragmente"],
      "Am Ende liegen zwei identische DNA-Moleküle vor.")
mc("Was ist die Transkription?",
   ["Synthese von mRNA nach der Vorlage eines DNA-Abschnitts", "Synthese von Proteinen am Ribosom", "Verdopplung der DNA", "Zellteilung"], 0, "Die RNA-Polymerase liest den Matrizenstrang ab. Das Ergebnis ist eine RNA mit der Sequenz des Codestrangs, aber U statt T.")
mc("Wo findet bei Eukaryoten die Transkription statt?",
   ["im Zellkern", "im Ribosom", "im Golgi-Apparat", "im Mitochondrium (nur dort)"], 0, "Bei Eukaryoten sind Transkription (Kern) und Translation (Cytoplasma) räumlich getrennt.")
mc("Welche Basenfolge hat die mRNA, die vom DNA-Matrizenstrang 3'-TACGGT-5' transkribiert wird?",
   ["5'-AUGCCA-3'", "5'-ATGCCA-3'", "5'-UACGGU-3'", "5'-TACGGT-3'"], 0, "Komplementär zum Matrizenstrang: T→A, A→U, C→G, G→C, G→C, T→A. Ergebnis 5'-AUGCCA-3'.")
mc("Was geschieht beim Spleißen der Prä-mRNA?",
   ["Introns werden entfernt, Exons verknüpft.", "Exons werden entfernt.", "Die DNA wird verdoppelt.", "Aminosäuren werden verknüpft."], 0, "Nur die Exons enthalten die codierende Information für das Protein.")
mc("Welche Merkmale hat der genetische Code?",
   ["Triplettcode, universell, degeneriert, kommafrei", "Duplettcode, artspezifisch", "Quadruplettcode", "ein Codon pro Base"], 0, "Drei Basen codieren eine Aminosäure, mehrere Codons können dieselbe Aminosäure codieren.")
mc("Was bedeutet „degeneriert“ beim genetischen Code?",
   ["Mehrere Codons können für dieselbe Aminosäure stehen.", "Der Code ist fehlerhaft.", "Der Code ist bei jeder Art anders.", "Ein Codon codiert mehrere Aminosäuren."], 0, "64 Codons stehen für nur 20 Aminosäuren und Stoppsignale.")
mc("Wie viele mögliche Codons gibt es bei vier Basen und Tripletts?",
   ["64", "20", "12", "16"], 0, "4³ = 64.")
mc("Welches Codon ist das Startcodon der Translation?",
   ["AUG (Methionin)", "UAA", "UGA", "GGG"], 0, "UAA, UAG und UGA sind Stoppcodons.")
mc("Welche Aufgabe haben tRNA-Moleküle?",
   ["Sie bringen Aminosäuren zum Ribosom und lesen mit dem Anticodon das Codon ab.", "Sie bilden die Ribosomen.", "Sie speichern Erbinformation.", "Sie spalten DNA."], 0, "Jede tRNA trägt am einen Ende eine bestimmte Aminosäure und am anderen das Anticodon.")
mc("Welches Anticodon gehört zum mRNA-Codon 5'-GCU-3'?",
   ["3'-CGA-5'", "3'-GCU-5'", "3'-ATC-5'", "3'-UCG-5'"], 0, "Antiparallel komplementär: G–C, C–G, U–A.")
order("Bringe die Schritte der Translation in die richtige Reihenfolge.",
      ["mRNA bindet an die kleine Ribosomenuntereinheit", "Initiation am Startcodon AUG", "Elongation: Aminosäuren werden verknüpft", "Stoppcodon, Termination", "Freisetzung der Polypeptidkette"],
      "Das Ribosom wandert in 5'→3'-Richtung über die mRNA.")
mc("Welche Aminosäuresequenz wird von der mRNA 5'-AUG UUU GGG UAA-3' codiert? (AUG = Met, UUU = Phe, GGG = Gly, UAA = Stopp)",
   ["Met–Phe–Gly", "Met–Phe–Gly–Stopp", "Phe–Gly", "Met–Gly–Phe"], 0, "Das Stoppcodon codiert keine Aminosäure.")
mc("Wo laufen bei Prokaryoten Transkription und Translation ab?",
   ["beide im Cytoplasma, teilweise gleichzeitig", "Transkription im Kern, Translation im ER", "beide im Mitochondrium", "beide in Lysosomen"], 0, "Da kein Kern vorhanden ist, kann ein Ribosom schon an der entstehenden mRNA arbeiten.")
mc("Was ist eine Punktmutation?",
   ["Austausch, Verlust oder Einfügen einzelner Basen", "Verlust eines ganzen Chromosoms", "Verdopplung des Chromosomensatzes", "Übergang von DNA in RNA"], 0, "Man unterscheidet Substitution, Deletion und Insertion.")
mc("Welche Mutation führt zu einer Verschiebung des Leserasters?",
   ["Insertion oder Deletion einer Base", "Substitution gegen ein synonymes Codon", "Substitution der dritten Base eines Codons", "Keine der genannten"], 0, "Nach der Rasterverschiebung ändern sich alle nachfolgenden Codons.")
mc("Warum bleibt eine Substitution der dritten Base eines Codons häufig ohne Folge?",
   ["Wegen der Degeneration des Codes wird dieselbe Aminosäure codiert (stille Mutation).", "Weil die DNA geflickt wird.", "Weil die dritte Base nicht gelesen wird.", "Weil mRNA nicht gebildet wird."], 0, "Beispiel: GGU und GGC codieren beide Glycin.")
mc("Was ist eine Nonsense-Mutation?",
   ["Ein Basenaustausch erzeugt ein Stoppcodon, die Polypeptidkette bricht ab.", "Ein Basenaustausch ändert die Aminosäure.", "Eine Base fällt weg.", "Zwei Chromosomen verschmelzen."], 0, "Das Protein ist meist verkürzt und funktionslos.")
mc("Welche Mutation ist die Ursache der Sichelzellanämie?",
   ["Substitution einer Base im β-Globin-Gen (Glutaminsäure → Valin)", "Trisomie 21", "Verlust des X-Chromosoms", "Verdopplung des Genoms"], 0, "Das veränderte Hämoglobin verformt Erythrocyten.")
mc("Welche Aufgabe haben Transkriptionsfaktoren?",
   ["Sie binden an DNA-Abschnitte und steuern die Transkription von Genen.", "Sie spalten Proteine.", "Sie bilden Ribosomen.", "Sie verknüpfen Aminosäuren."], 0, "Sie wirken als Aktivatoren oder Repressoren.")
mc("Was versteht man unter Epigenetik?",
   ["Veränderungen der Genaktivität ohne Veränderung der DNA-Sequenz, z. B. durch DNA-Methylierung und Histonmodifikation", "Veränderungen der Basenfolge", "Chromosomenmutationen", "Gentransfer zwischen Arten"], 0, "Epigenetische Markierungen können Gene stilllegen und teilweise weitergegeben werden.")
mc("Wie wirkt die DNA-Methylierung in Promotorbereichen meist?",
   ["Sie verringert die Transkription (Gen wird abgeschaltet).", "Sie erhöht die Transkription immer.", "Sie verändert die Aminosäurefolge.", "Sie verdoppelt die DNA."], 0, "Methylgruppen an Cytosin hemmen die Bindung von Transkriptionsfaktoren.")
mc("Was bewirkt die RNA-Interferenz?",
   ["Kleine RNA-Moleküle binden an mRNA und verhindern deren Translation bzw. führen zum Abbau.", "DNA wird verdoppelt.", "Ribosomen werden gebildet.", "Proteine werden aktiviert."], 0, "So lässt sich die Genaktivität nach der Transkription steuern.")
mc("Wie lässt sich das Auftreten einer rezessiv-autosomal vererbten Krankheit in einem Stammbaum erkennen?",
   ["Gesunde Eltern bekommen ein krankes Kind.", "Jedes betroffene Kind hat mindestens einen kranken Elternteil.", "Es sind nur Männer betroffen.", "Alle Kinder erkranken."], 0, "Die Eltern sind heterozygote Anlageträger.")
mc("Wie sieht ein typischer Stammbaum einer dominant-autosomalen Krankheit aus?",
   ["Jedes betroffene Kind hat mindestens einen betroffenen Elternteil.", "Gesunde Eltern bekommen kranke Kinder.", "Nur Töchter sind betroffen.", "Die Krankheit überspringt immer eine Generation."], 0, "Dominante Allele zeigen sich im Phänotyp bereits heterozygot.")
mc("Ein gesundes Elternpaar hat eine kranke Tochter. Was folgt für die Vererbung?",
   ["autosomal-rezessiv", "autosomal-dominant", "gonosomal-dominant", "mitochondrial"], 0, "Bei X-chromosomal-rezessiv wäre das nur möglich, wenn der Vater betroffen wäre.")
mc("Was ist die PCR?",
   ["ein Verfahren zur Vervielfältigung eines DNA-Abschnitts", "ein Verfahren zur Trennung von Proteinen", "eine Methode zur Zellteilung", "ein Mikroskopieverfahren"], 0, "Polymerase-Kettenreaktion: wiederholte Zyklen aus Denaturierung, Primer-Anlagerung und Verlängerung.")
order("Bringe die Schritte eines PCR-Zyklus in die richtige Reihenfolge.",
      ["Denaturierung der DNA (etwa 95 °C)", "Primer-Anlagerung (Annealing)", "Verlängerung durch hitzestabile Polymerase (Elongation)"],
      "Der Zyklus wird 25- bis 35-mal wiederholt, die DNA-Menge verdoppelt sich theoretisch in jedem Zyklus.")
mc("Warum nutzt man bei der PCR eine hitzestabile Polymerase (z. B. Taq-Polymerase)?",
   ["Sie übersteht die hohen Temperaturen der Denaturierung.", "Sie braucht kein Substrat.", "Sie arbeitet nur bei 0 °C.", "Sie spaltet DNA."], 0, "Die Taq-Polymerase stammt aus Thermus aquaticus.")
mc("Wie viele DNA-Kopien entstehen theoretisch nach 5 PCR-Zyklen aus einem Molekül?",
   ["32", "10", "25", "5"], 0, "2⁵ = 32.")
mc("Wie trennt die Gelelektrophorese DNA-Fragmente?",
   ["nach Größe: Kleine Fragmente wandern im elektrischen Feld schneller zum Pluspol.", "nach Farbe", "nach Dichte", "nach Basenfolge"], 0, "DNA ist wegen der Phosphatgruppen negativ geladen.")
mc("Zu welchem Pol wandert DNA bei der Gelelektrophorese?",
   ["zum Pluspol (Anode)", "zum Minuspol (Kathode)", "nirgends hin", "zu beiden gleichzeitig"], 0, "DNA ist insgesamt negativ geladen.")
mc("Wofür werden Restriktionsenzyme in der Gentechnik genutzt?",
   ["Sie schneiden DNA an bestimmten Basenfolgen.", "Sie bilden Proteine.", "Sie vermehren Bakterien.", "Sie bauen Zellwände ab."], 0, "Sie erzeugen oft „klebrige Enden“, an denen sich Fremd-DNA einfügen lässt.")
mc("Welche Rolle spielen Plasmide in der Gentechnik?",
   ["Sie dienen als Vektoren, um Fremd-DNA in Bakterien zu bringen.", "Sie sind Enzyme.", "Sie sind Zellorganellen der Pflanzen.", "Sie sind Proteine."], 0, "Plasmide sind kleine ringförmige DNA-Moleküle in Bakterien.")
mc("Welches Enzym verbindet DNA-Fragmente mit klebrigen Enden in rekombinante Plasmide?",
   ["DNA-Ligase", "Helicase", "Katalase", "RubisCO"], 0, "Das Enzym bildet die Phosphodiesterbindungen im Zucker-Phosphat-Rückgrat.")
mc("Was ist ein Beispiel für die Nutzung gentechnisch veränderter Bakterien in der Medizin?",
   ["Herstellung von Humaninsulin", "Herstellung von Fotosynthese-Pigmenten", "Bau von Zellwänden", "Fütterung von Fischen"], 0, "Das menschliche Insulin-Gen wird in Bakterien oder Hefen exprimiert.")
mc("Was beschreibt der horizontale Gentransfer?",
   ["Übertragung von Genen zwischen Individuen, die nicht in Eltern-Kind-Beziehung stehen, z. B. von Plasmiden bei Bakterien", "Vererbung von Eltern auf Kinder", "Mutation von Genen", "Meiose"], 0, "So verbreiten sich z. B. Antibiotikaresistenzen.")
mc("Was kennzeichnet Krebszellen?",
   ["unkontrollierte Teilung und oft Verlust der Zelldifferenzierung", "Verlust des Zellkerns", "feste Zellwand", "ausschließlich Zellatmung"], 0, "Sie entziehen sich der Kontrolle des Zellzyklus.")
mc("Welche Rolle spielen Onkogene?",
   ["Ihre Aktivierung fördert die Zellteilung und kann Krebs begünstigen.", "Sie verhindern die Zellteilung.", "Sie reparieren DNA.", "Sie sind Proteine der Zellwand."], 0, "Aus Proto-Onkogenen werden durch Mutation Onkogene.")
mc("Welche Rolle spielen Tumorsuppressorgene (Anti-Onkogene)?",
   ["Sie bremsen den Zellzyklus oder lösen bei DNA-Schäden den Zelltod aus.", "Sie fördern die Teilung.", "Sie vermehren Zellen.", "Sie stellen Ribosomen her."], 0, "Beispiel: p53. Fällt es aus, steigt das Krebsrisiko.")
match("Ordne Enzym und Aufgabe zu.",
      [["Helicase", "öffnet die Doppelhelix"], ["DNA-Polymerase", "baut den neuen Strang auf"], ["Ligase", "verbindet Fragmente"], ["Restriktionsenzym", "schneidet DNA an Erkennungsstellen"]],
      "Diese Enzyme findet man bei Replikation und in der Gentechnik.")
match("Ordne dem Begriff die Beschreibung zu.",
      [["Codon", "Basentriplett der mRNA"], ["Anticodon", "Basentriplett der tRNA"], ["Exon", "codierender Abschnitt eines Gens"], ["Intron", "nicht codierender Abschnitt, wird herausgeschnitten"]],
      "Introns werden beim Spleißen entfernt.")
short("Wie nennt man die Übersetzung der mRNA-Basenfolge in eine Aminosäurekette?", ["Translation"], "Sie findet an den Ribosomen statt.", exact=False)
short("Wie heißt das Enzym, das bei der Transkription die RNA aufbaut?", ["RNA-Polymerase", "RNA Polymerase"], "Es bindet am Promotor.")
short("Wie viele Basen bilden ein Codon?", ["3", "drei"], "Ein Basentriplett codiert eine Aminosäure.")
short("Wie heißt der Vorgang, bei dem sich das Leseraster durch Verlust oder Zugewinn einer Base verschiebt? (Begriff mit R)", ["Rasterschubmutation", "Rastermutation", "Rasterverschiebung", "Leserasterverschiebung", "Frameshift-Mutation"], "Alle nachfolgenden Codons verändern sich.")
short("Wie heißt das Verfahren zur Vervielfältigung von DNA in der Abkürzung?", ["PCR"], "Polymerase Chain Reaction.")
tf("Die DNA-Replikation läuft in der S-Phase des Zellzyklus ab.", True, "Richtig. Danach folgt die G2-Phase und die Mitose.")
tf("Introns werden zu Proteinen translatiert.", False, "Falsch. Introns werden als Teil der Prä-mRNA gebildet, aber vor der Translation entfernt.")
tf("Epigenetische Veränderungen ändern die Basenfolge der DNA.", False, "Falsch. Sie verändern die Zugänglichkeit und Aktivität von Genen, nicht die Basenfolge.")
tf("Jede Körperzelle eines Menschen besitzt dieselbe DNA, aber nicht jedes Gen ist in jeder Zelle aktiv.", True, "Richtig. Die Genregulation führt zur Zelldifferenzierung.")
free("Erkläre, warum man aus einer Basensubstitution nicht immer auf eine Veränderung des Proteins schließen kann.",
     "Der genetische Code ist degeneriert: Mehrere Codons codieren dieselbe Aminosäure. Wird eine Base so ausgetauscht, dass das neue Codon dieselbe Aminosäure codiert (stille Mutation), bleibt das Protein gleich. Auch ein Austausch in einem Intron oder eine unwichtige Aminosäure im Protein kann ohne Wirkung bleiben.",
     ["Degeneration des Codes", "stille Mutation", "Wirkung hängt von der Position ab"])
free("Beschreibe in Schritten, wie ein Bakterium durch Gentechnik Humaninsulin herstellen kann.",
     "Das Insulin-Gen wird isoliert (z. B. als cDNA), mit einem Restriktionsenzym zusammen mit einem Plasmid geschnitten, mit Ligase eingefügt (rekombinantes Plasmid), in Bakterien eingebracht und diese werden vermehrt. Die Bakterien exprimieren das Gen, das Insulin wird gereinigt.",
     ["Gen isolieren und schneiden", "rekombinantes Plasmid", "Bakterien vermehren, Insulin gewinnen"])


TOPICS.append({"id": "q_immun", "name": "Immunbiologie", "grade": "11/12"})
topic("q_immun")
mc("Was gehört zur unspezifischen Abwehr?",
   ["Haut, Schleimhäute, Fresszellen und Entzündung", "Antikörper gegen ein bestimmtes Antigen", "T-Killerzellen gegen ein bestimmtes Virus", "Gedächtniszellen"], 0, "Die unspezifische Abwehr wirkt gegen viele Erreger sofort, ohne Anpassung an einen bestimmten Erreger.")
mc("Welche Aufgabe haben Fresszellen (Makrophagen)?",
   ["Sie nehmen Erreger durch Phagocytose auf und bauen sie ab.", "Sie bilden Antikörper.", "Sie transportieren Sauerstoff.", "Sie bilden Blutgerinnsel."], 0, "Makrophagen präsentieren Bruchstücke des Erregers auch auf ihrer Oberfläche (Antigenpräsentation).")
mc("Was ist ein Antigen?",
   ["ein Molekül, das vom Immunsystem als fremd erkannt wird und eine Immunantwort auslösen kann", "ein Antikörper", "ein Hormon", "ein Enzym"], 0, "Antigene sind oft Proteine oder Zucker auf der Oberfläche von Erregern.")
mc("Was ist ein Antikörper?",
   ["ein Protein, das spezifisch ein Antigen bindet", "ein Zucker der Zellwand", "ein Fettmolekül", "eine Bakterienzelle"], 0, "Antikörper haben die Form eines Y mit zwei Antigenbindungsstellen.")
mc("Welche Zellen bilden Antikörper?",
   ["Plasmazellen (aus B-Lymphocyten)", "T-Killerzellen", "Erythrocyten", "Thrombocyten"], 0, "Nach Aktivierung teilen sich B-Zellen und reifen zu Plasmazellen.")
mc("Welche Aufgabe haben T-Helferzellen?",
   ["Sie aktivieren B-Zellen und T-Killerzellen durch Botenstoffe.", "Sie bilden Antikörper.", "Sie transportieren Sauerstoff.", "Sie phagocytieren selbst Bakterien."], 0, "Sie steuern die Immunantwort und verknüpfen humorale und zelluläre Abwehr.")
mc("Welche Aufgabe haben T-Killerzellen (cytotoxische T-Zellen)?",
   ["Sie töten virusinfizierte Zellen und Tumorzellen.", "Sie bilden Antikörper.", "Sie bilden Gedächtnisstoffe.", "Sie phagocytieren Staub."], 0, "Sie erkennen das Antigen auf MHC-I-Molekülen und lösen den Zelltod aus.")
mc("Was ist die humorale Immunantwort?",
   ["Abwehr durch Antikörper in Körperflüssigkeiten", "Abwehr durch Killerzellen", "Abwehr durch die Haut", "Fieber"], 0, "Humor = Flüssigkeit. Die zelluläre Antwort wird dagegen durch T-Zellen getragen.")
mc("Welche Funktion haben Gedächtniszellen?",
   ["Bei erneutem Kontakt mit demselben Antigen sorgen sie für eine schnelle und starke Immunantwort.", "Sie speichern Erbgut.", "Sie bilden Erythrocyten.", "Sie transportieren Hormone."], 0, "Das ist die Grundlage der Immunität und der Impfung.")
mc("Wie unterscheidet sich die Sekundärantwort von der Primärantwort?",
   ["Sie setzt schneller und stärker ein.", "Sie ist langsamer.", "Sie ist schwächer.", "Sie tritt nicht auf."], 0, "Gedächtniszellen sind bereits vorhanden.")
mc("Wie kommt die Vielfalt der Antikörper zustande?",
   ["Durch Neukombination von Genabschnitten und Mutation in B-Zellen entstehen Millionen verschiedener Antikörper.", "Jeder Mensch besitzt nur einen Antikörper.", "Antikörper werden von Bakterien gebildet.", "Sie entstehen im Magen."], 0, "Jede B-Zelle trägt nur einen Antikörpertyp.")
mc("Was besagt die klonale Selektion?",
   ["Das Antigen aktiviert nur die B-Zelle mit passendem Rezeptor, diese vermehrt sich zu einem Klon.", "Alle B-Zellen werden aktiviert.", "Antikörper verändern das Antigen.", "T-Zellen werden zu B-Zellen."], 0, "Der Klon enthält Plasmazellen und Gedächtniszellen.")
mc("Was geschieht bei einer aktiven Immunisierung (Schutzimpfung)?",
   ["Abgeschwächte oder inaktivierte Erreger bzw. deren Antigene regen die eigene Antikörperbildung an.", "Fertige Antikörper werden gespritzt.", "Antibiotika werden gegeben.", "Blut wird gespendet."], 0, "Es entstehen Gedächtniszellen, der Schutz hält lange an.")
mc("Was geschieht bei einer passiven Immunisierung?",
   ["Fertige Antikörper werden zugeführt, der Schutz setzt sofort ein, hält aber nur kurz.", "Der Körper bildet Gedächtniszellen.", "Es werden Erreger gegeben.", "Es werden Hormone gegeben."], 0, "Beispiel: Tetanus-Immunglobulin nach Verletzung ohne Impfschutz.")
mc("Welcher Vorteil hat die passive gegenüber der aktiven Immunisierung?",
   ["Der Schutz beginnt sofort.", "Der Schutz hält jahrelang.", "Es entstehen Gedächtniszellen.", "Es gibt keinen Vorteil."], 0, "Die Antikörper werden aber abgebaut, ein Langzeitschutz entsteht nicht.")
mc("Welcher Nachteil entsteht bei einer passiven Immunisierung?",
   ["Es bilden sich keine Gedächtniszellen, der Schutz ist nur kurzzeitig.", "Der Schutz beginnt erst nach Wochen.", "Der Körper wird dauerhaft verändert.", "Sie verursacht die Krankheit."], 0, "Fremde Antikörper werden mit der Zeit abgebaut.")
mc("Wie wirkt ein mRNA-Impfstoff prinzipiell?",
   ["Die mRNA enthält die Bauanleitung für ein Antigen, Körperzellen bilden es kurzzeitig, das Immunsystem reagiert darauf.", "Die mRNA wird in das Erbgut des Zellkerns eingebaut.", "Sie enthält fertige Antikörper.", "Sie enthält lebende Viren."], 0, "mRNA wird im Cytoplasma translatiert und nach kurzer Zeit abgebaut, sie gelangt nicht in den Zellkern.")
mc("Welche Aussage zur mRNA-Impfung ist richtig?",
   ["Die mRNA wird nicht in die DNA der Zellkerne eingebaut und ist nach kurzer Zeit abgebaut.", "Die mRNA verändert dauerhaft das Erbgut.", "Die mRNA vermehrt sich im Körper unbegrenzt.", "Die mRNA ist ein Antikörper."], 0, "Dafür fehlt der mRNA die Reverse Transkriptase, und sie kommt nicht in den Kern.")
mc("Wogegen wirken Antibiotika?",
   ["Bakterien", "Viren", "Pilzsporen allein", "Allergene"], 0, "Gegen Viren sind Antibiotika wirkungslos, weil Viren keinen eigenen Stoffwechsel haben.")
mc("Welcher Mechanismus gehört zu Penicillin?",
   ["Hemmung der Zellwandsynthese bei Bakterien", "Hemmung der Fotosynthese", "Hemmung der Meiose", "Zerstörung von Viren"], 0, "Bakterienzellen platzen osmotisch, wenn die Zellwand nicht gebildet wird. Menschliche Zellen besitzen keine Zellwand.")
mc("Wieso schadet ein Antibiotikum, das bakterielle Ribosomen hemmt, menschlichen Zellen kaum?",
   ["Bakterielle 70S-Ribosomen unterscheiden sich von den 80S-Ribosomen der Eucyten.", "Es wirkt nicht im Körper.", "Menschliche Zellen haben keine Ribosomen.", "Es wirkt nur auf Viren."], 0, "Selektive Toxizität: Das Mittel greift Strukturen an, die nur Bakterien besitzen.")
mc("Wie entstehen Antibiotikaresistenzen?",
   ["Durch zufällige Mutationen; unter Antibiotikaeinsatz werden resistente Bakterien selektiert und vermehren sich.", "Durch Gewöhnung der Bakterien.", "Durch Absicht der Bakterien.", "Durch Kälte."], 0, "Das ist Evolution in Echtzeit. Resistenzgene können durch Plasmide weitergegeben werden.")
mc("Warum sollte man ein verordnetes Antibiotikum nicht zu früh absetzen?",
   ["Überlebende Bakterien können resistent werden und sich wieder vermehren.", "Es würde süchtig machen.", "Es würde Viren schaden.", "Es würde das Erbgut verändern."], 0, "Eine zu kurze Behandlung fördert die Selektion resistenter Keime.")
mc("Was ist eine Allergie?",
   ["eine Überempfindlichkeitsreaktion des Immunsystems gegen eigentlich harmlose Stoffe (Allergene)", "eine Infektion durch Viren", "eine Erbkrankheit", "ein Mangel an Antikörpern"], 0, "Bei der Sofortreaktion bilden sich IgE-Antikörper, die Mastzellen aktivieren.")
mc("Welche Substanz wird bei der allergischen Sofortreaktion von Mastzellen freigesetzt?",
   ["Histamin", "Insulin", "Adrenalin", "Cholesterin"], 0, "Histamin erweitert Blutgefäße und löst Juckreiz, Schwellung und Schnupfen aus.")
mc("Was ist ein anaphylaktischer Schock?",
   ["eine lebensbedrohliche allergische Reaktion des ganzen Körpers", "eine Impfreaktion", "eine Infektion", "ein Insektenstich"], 0, "Er erfordert sofortige ärztliche Hilfe (z. B. Adrenalin).")
mc("Was ist eine Autoimmunerkrankung?",
   ["Das Immunsystem greift körpereigene Strukturen an.", "Das Immunsystem fehlt.", "Eine Infektion durch Bakterien.", "Eine Allergie gegen Pollen."], 0, "Beispiele: Typ-1-Diabetes, Multiple Sklerose.")
mc("Welche Zellen befällt das HI-Virus vorwiegend?",
   ["T-Helferzellen", "Erythrocyten", "Muskelzellen", "Nervenzellen"], 0, "Durch den Verlust der T-Helferzellen bricht die Immunabwehr zusammen (AIDS).")
mc("Warum ist HIV schwer mit Impfstoffen zu bekämpfen?",
   ["Das Virus verändert durch hohe Mutationsrate ständig seine Antigene.", "Es hat keine Antigene.", "Es lebt nur im Darm.", "Es wird nicht vom Immunsystem erkannt."], 0, "Das Enzym Reverse Transkriptase arbeitet fehleranfällig.")
mc("Warum werden Transplantationspatienten mit Immunsuppressiva behandelt?",
   ["Sie verhindern, dass das Immunsystem das fremde Organ abstößt.", "Sie stärken das Immunsystem.", "Sie töten Bakterien.", "Sie verändern die Blutgruppe."], 0, "Fremde MHC-Moleküle werden von T-Zellen erkannt und führen zur Abstoßung.")
mc("Welche Folge hat die Immunsuppression für den Patienten?",
   ["erhöhte Infektionsanfälligkeit", "erhöhte Antikörperbildung", "Resistenz gegen alle Krankheiten", "dauerhafte Immunität"], 0, "Deshalb werden Medikamente und Infektionsschutz sorgfältig abgewogen.")
mc("Was ist die Aufgabe der MHC-Moleküle?",
   ["Sie präsentieren Bruchstücke von Proteinen auf der Zelloberfläche für T-Zellen.", "Sie transportieren Sauerstoff.", "Sie bilden Zellwand.", "Sie sind Hormone."], 0, "MHC = Haupthistokompatibilitätskomplex. Sie unterscheiden sich von Mensch zu Mensch.")
mc("Welche Wirkung hat Fieber bei einer Infektion?",
   ["Es verbessert die Abwehrleistung und hemmt oft das Wachstum von Erregern.", "Es schwächt das Immunsystem immer.", "Es tötet alle Viren sofort.", "Es hat keine Wirkung."], 0, "Moderates Fieber kann Teil der unspezifischen Abwehr sein.")
mc("Welche Beobachtung deutet bei einer Wunde auf eine Entzündungsreaktion hin?",
   ["Rötung, Schwellung, Wärme und Schmerz", "Blässe und Kälte", "Taubheit", "Blaue Fingernägel"], 0, "Die Gefäße erweitern sich, Abwehrzellen wandern ins Gewebe.")
mc("Wie unterscheidet sich die Blutgruppe A von der Blutgruppe 0 in Bezug auf Antikörper im Serum?",
   ["A hat Anti-B-Antikörper, 0 hat Anti-A und Anti-B.", "A hat Anti-A.", "0 hat keine Antikörper.", "Beide haben keine."], 0, "Menschen bilden Antikörper gegen die Blutgruppenmerkmale, die sie selbst nicht tragen.")
mc("Warum gilt Blutgruppe 0 negativ als Universalspender für Erythrocytenkonzentrate?",
   ["Die Erythrocyten tragen weder A- noch B-Antigene noch Rhesusfaktor D.", "Das Plasma enthält keine Antikörper.", "Die Zellen haben keinen Zellkern.", "Es ist die häufigste Blutgruppe."], 0, "Ohne diese Antigene gibt es keine Agglutination bei den Empfängern.")
match("Ordne die Zelle ihrer Aufgabe zu.",
      [["Makrophage", "frisst Erreger und präsentiert Antigene"], ["B-Zelle", "wird zur Plasmazelle, bildet Antikörper"], ["T-Helferzelle", "koordiniert die Immunantwort"], ["T-Killerzelle", "tötet infizierte Zellen"]],
      "Diese Zellen arbeiten bei der spezifischen Abwehr zusammen.")
match("Ordne Begriff und Beschreibung zu.",
      [["Aktive Immunisierung", "Impfung mit Antigenen"], ["Passive Immunisierung", "Gabe fertiger Antikörper"], ["Allergie", "Überreaktion auf harmlose Stoffe"], ["Autoimmunerkrankung", "Angriff auf körpereigenes Gewebe"]],
      "Die Begriffe unterscheiden sich in Ursache und Verlauf.")
order("Bringe die Schritte der humoralen Immunantwort in eine sinnvolle Reihenfolge.",
      ["Makrophage nimmt Erreger auf und präsentiert Antigen", "T-Helferzelle erkennt das Antigen und wird aktiviert", "passende B-Zelle wird aktiviert und vermehrt sich", "Plasmazellen bilden Antikörper", "Gedächtniszellen bleiben zurück"],
      "Die Gedächtniszellen ermöglichen die schnelle Sekundärantwort.")
order("Ordne den Weg bei einer Impfung gegen Tetanus (aktive Impfung) bis zum Schutz.",
      ["Injektion des inaktivierten Toxins", "Antigenpräsentation und Aktivierung von T- und B-Zellen", "Bildung von Antikörpern und Gedächtniszellen", "Schnelle Antikörperbildung bei späterer Infektion"],
      "Ohne Erreger-Kontakt entsteht dennoch ein Gedächtnis.")
short("Wie nennt man den Eintritt von Fresszellen in ein Gewebe und die Aufnahme von Erregern? (Begriff mit P)", ["Phagocytose", "Phagozytose"], "Phago = fressen, cyt = Zelle.")
short("Wie heißen die Zellen, die nach Aktivierung Antikörper bilden?", ["Plasmazellen", "Plasmazelle"], "Sie entstehen aus B-Lymphocyten.")
short("Wie nennt man ein Antigen, das eine Allergie auslöst?", ["Allergen", "Allergene"], "Beispiele: Pollen, Hausstaubmilbenkot.")
short("Welches Organ gilt als Bildungsort der T-Lymphocyten (Reifung)? (ein Wort)", ["Thymus", "Thymusdrüse", "Bries"], "Das T in T-Zelle steht für Thymus.")
short("Wie heißt die Hauptantikörperklasse im Blut mit Y-Form? (Abkürzung)", ["IgG", "Immunglobulin G"], "IgG ist die häufigste Antikörperklasse im Blut.")
tf("Antibiotika helfen bei Virusinfektionen wie Grippe.", False, "Falsch. Antibiotika wirken nur gegen Bakterien.")
tf("Jede B-Zelle bildet nur eine Sorte Antikörper.", True, "Richtig. Das Antigen wählt die passende B-Zelle aus (klonale Selektion).")
tf("Gedächtniszellen sind der Grund, warum man manche Kinderkrankheiten nur einmal bekommt.", True, "Richtig. Sie reagieren bei erneutem Kontakt schneller.")
tf("Bei einer passiven Immunisierung entstehen Gedächtniszellen.", False, "Falsch. Es werden fertige Antikörper übertragen, das Immunsystem lernt nichts.")
tf("Die unspezifische Abwehr richtet sich nur gegen einen einzigen Erreger.", False, "Falsch. Sie wirkt gegen viele Erreger, wie Haut, Magensäure oder Fresszellen.")
free("Erkläre, warum bei der zweiten Infektion mit demselben Erreger die Krankheit oft nicht mehr ausbricht.",
     "Bei der ersten Infektion werden spezifische B- und T-Zellen aktiviert und vermehren sich. Neben Plasmazellen entstehen Gedächtniszellen, die lange im Körper bleiben. Bei erneutem Kontakt erkennen sie das Antigen sofort und bilden schneller und in größerer Menge Antikörper, der Erreger wird abgewehrt, bevor die Krankheit ausbricht.",
     ["Gedächtniszellen", "schnellere und stärkere Sekundärantwort", "Antikörper"])
free("Erkläre den Unterschied zwischen aktiver und passiver Immunisierung und nenne je ein Anwendungsbeispiel.",
     "Aktiv: Antigene werden verabreicht, der Körper bildet selbst Antikörper und Gedächtniszellen (z. B. Masernimpfung), langer Schutz. Passiv: fertige Antikörper werden gegeben (z. B. Tetanus-Immunglobulin nach Verletzung), sofortiger, aber kurzer Schutz ohne Gedächtnis.",
     ["aktiv richtig mit Beispiel", "passiv richtig mit Beispiel", "Unterschied Gedächtnis/Dauer"])


# 0.1.53: Einzeller (Klassenbuch); Lehrplan: am Beispiel eines Einzellers zeigen, dass eine Zelle alle Merkmale des Lebens erfüllt
topic("einzeller")
PANTOFFEL, EUGLENA = "bio_pantoffeltierchen", "bio_euglena"
REGIONS[PANTOFFEL] = {"wimpern": "Wimpern", "mundfeld": "Mundfeld", "grosskern": "Großkern", "kleinkern": "Kleinkern",
                      "nahrungsvakuole": "Nahrungsvakuole", "pulsierend": "pulsierende Vakuole"}
REGIONS[EUGLENA] = {"geissel": "Geißel", "augenfleck": "Augenfleck", "chloroplast": "Chloroplast", "zellkern": "Zellkern"}
mc("Was ist ein Einzeller?", ["ein Lebewesen, das aus nur einer Zelle besteht", "eine Zelle aus dem Blut des Menschen", "ein Tier mit nur einem Bein", "ein sehr kleines Insekt"], 0, "Beim Einzeller übernimmt eine einzige Zelle alle Aufgaben des Lebens.", "Das Wort sagt es schon: ein-Zeller.")
short("Womit pumpt das Pantoffeltierchen überschüssiges Wasser nach außen? (mit der …)", ["pulsierenden Vakuole", "pulsierende Vakuole", "mit der pulsierenden Vakuole", "kontraktile Vakuole", "kontraktilen Vakuole"], "Ständig dringt Süßwasser in die Zelle ein. Die pulsierende Vakuole sammelt es und stößt es aus.", "Es ist eine Vakuole, die sich regelmäßig zusammenzieht.")
image("Tippe auf die Wimpern des Pantoffeltierchens.", PANTOFFEL, "wimpern", "Die Wimpern sitzen rund um die Zelle. Mit ihnen schwimmt das Pantoffeltierchen und strudelt Nahrung herbei.", "Es sind die feinen Härchen ganz außen.")
image("Tippe auf den Großkern des Pantoffeltierchens.", PANTOFFEL, "grosskern", "Der Großkern steuert die Lebensvorgänge wie Stoffwechsel und Bewegung.", "Es gibt zwei Kerne, gesucht ist der größere.")
image("Tippe auf den Kleinkern des Pantoffeltierchens.", PANTOFFEL, "kleinkern", "Der Kleinkern ist für den Austausch von Erbanlagen wichtig. Er liegt direkt am Großkern.", "Er ist klein und liegt neben dem großen Kern.")
image("Tippe auf das Mundfeld des Pantoffeltierchens.", PANTOFFEL, "mundfeld", "Durch das Mundfeld gelangen Bakterien zum Zellmund.", "Suche die Einbuchtung am Rand der Zelle.")
image("Tippe auf eine pulsierende Vakuole.", PANTOFFEL, "pulsierend", "Man erkennt sie an den strahlenförmigen Kanälen rundherum.", "Sie sieht aus wie ein kleiner Stern.")
image("Tippe auf eine Nahrungsvakuole.", PANTOFFEL, "nahrungsvakuole", "In den Nahrungsvakuolen werden die aufgenommenen Bakterien verdaut.", "Es sind runde Bläschen mit kleinen Punkten darin.")
image("Tippe auf die Geißel von Euglena.", EUGLENA, "geissel", "Die Geißel ist ein langer Faden. Mit ihr zieht sich Euglena durchs Wasser.", "Sie sitzt vorne und sieht aus wie ein Faden.")
image("Tippe auf den Augenfleck von Euglena.", EUGLENA, "augenfleck", "Mit dem roten Augenfleck kann Euglena die Richtung des Lichts erkennen.", "Er ist rot.")
image("Tippe auf einen Chloroplasten von Euglena.", EUGLENA, "chloroplast", "In den grünen Chloroplasten findet die Fotosynthese statt.", "Achte auf die grüne Farbe.")
image("Tippe auf den Zellkern von Euglena.", EUGLENA, "zellkern", "Der Zellkern enthält die Erbinformation und steuert die Zelle.", "Er ist rund und liegt im hinteren Teil der Zelle.")
match("Womit bewegt sich welcher Einzeller?", [["Pantoffeltierchen", "Wimpern"], ["Amöbe", "Scheinfüßchen"], ["Euglena", "Geißel"]], "Drei Einzeller, drei Arten der Fortbewegung: schwimmen mit Wimpern, kriechen mit Scheinfüßchen, schwimmen mit der Geißel.", "Die Amöbe ändert ständig ihre Form.")
match("Ordne jedem Zellteil des Pantoffeltierchens seine Aufgabe zu.", [["Wimpern", "Fortbewegung"], ["Nahrungsvakuole", "Verdauung"], ["pulsierende Vakuole", "Abgabe von Wasser"], ["Großkern", "Steuerung der Zelle"], ["Zellafter", "Ausscheidung von Resten"]], "Die Zellorganellen arbeiten wie kleine Organe.", "Der Name verrät oft schon die Aufgabe.")
order("Ordne den Weg der Nahrung im Pantoffeltierchen.", ["Wimpern strudeln Bakterien herbei.", "Bakterien gelangen durch das Mundfeld zum Zellmund.", "Eine Nahrungsvakuole entsteht.", "Die Nahrung wird verdaut.", "Unverdauliches verlässt die Zelle am Zellafter."], "Herbeistrudeln, aufnehmen, einschließen, verdauen, ausscheiden.", "Am Ende steht der Zellafter.")
mc("Wovon ernährt sich das Pantoffeltierchen hauptsächlich?", ["von Bakterien", "von Fischen", "von Salz", "von großen Wasserpflanzen"], 0, "Es strudelt vor allem Bakterien in sein Mundfeld.", "Die Nahrung muss kleiner sein als das Pantoffeltierchen selbst.")
mc("Wo leben Pantoffeltierchen?", ["in Tümpeln, Teichen und Pfützen", "in der trockenen Wüste", "auf Hausdächern in der Sonne", "nur im menschlichen Blut"], 0, "Sie leben im Süßwasser, wo es viele Bakterien gibt.", "Sie brauchen Wasser.")
mc("Wie kann man Pantoffeltierchen für die Schule vermehren?", ["in einem Heuaufguss", "in kochendem Wasser", "in trockenem Sand", "in Speiseöl"], 0, "Man übergießt Heu mit Teichwasser und lässt es einige Tage stehen. Darin vermehren sich Bakterien und dann die Einzeller.", "Man braucht getrocknetes Gras und Wasser.")
short("Wie heißt der Ansatz aus Heu und Teichwasser, in dem sich Einzeller vermehren?", ["Heuaufguss"], "Im Heuaufguss vermehren sich zuerst Bakterien, dann Einzeller, die sie fressen.", "Heu + …")
short("Welches Gerät braucht man, um Einzeller genau zu beobachten?", ["Mikroskop", "Lichtmikroskop"], "Pantoffeltierchen sind etwa 0,2 mm groß. Mit bloßem Auge sieht man höchstens helle Pünktchen.", "Damit vergrößert man Zellen.")
mc("Wie groß ist ein Pantoffeltierchen ungefähr?", ["0,2 mm", "2 cm", "20 cm", "2 m"], 0, "Die meisten sind 0,1 bis 0,3 mm lang, also gerade an der Grenze des Sichtbaren.", "Man braucht ein Mikroskop.")
mc("Warum heißt das Pantoffeltierchen so?", ["Seine Form erinnert an eine Schuhsohle.", "Es lebt in Hausschuhen.", "Ein Forscher hieß Pantoffel.", "Es frisst Leder."], 0, "Die längliche, eingebuchtete Zelle sieht aus wie ein Pantoffel.", "Denke an die Form.")
cloze("Die Amöbe bewegt sich mit ___ fort.", [["Scheinfüßchen", "Scheinfüsschen", "Pseudopodien"]], "Das Zellplasma fließt in eine Richtung und bildet Ausstülpungen, die Scheinfüßchen.", "Es sind keine echten Füße, sie sehen nur so aus.")
mc("Wie nimmt die Amöbe Nahrung auf?", ["Sie umfließt sie und schließt sie ein.", "Sie beißt sie mit Zähnen ab.", "Sie saugt sie mit einem Rüssel auf.", "Sie nimmt keine Nahrung auf."], 0, "Die Scheinfüßchen umschließen die Beute. So entsteht eine Nahrungsvakuole.", "Die Amöbe kann ihre Form verändern.")
order("Eine Amöbe frisst. Ordne die Schritte.", ["Die Amöbe trifft auf ein Nahrungsteilchen.", "Scheinfüßchen umfließen das Teilchen.", "Eine Nahrungsvakuole entsteht.", "Die Nahrung wird verdaut."], "Umfließen, einschließen, verdauen: So frisst die Amöbe ohne Mund.", "Erst die Begegnung, zuletzt die Verdauung.")
tf("Die Amöbe hat eine feste, immer gleiche Form.", False, "Falsch. Sie ändert ihre Form ständig. Deshalb heißt sie auch Wechseltierchen.", "Ihr anderer Name ist Wechseltierchen.")
short("Wie heißt die Amöbe mit deutschem Namen?", ["Wechseltierchen", "Wechseltier"], "Der Name kommt von der ständig wechselnden Form.", "Sie wechselt ständig ihre Form.")
mc("Was ist das Besondere an Euglena?", ["Sie kann Fotosynthese betreiben und auch Nahrung aufnehmen.", "Sie hat zwei Köpfe.", "Sie lebt nur an Land.", "Sie besteht aus vielen Zellen."], 0, "Im Licht stellt sie wie eine Pflanze selbst Nährstoffe her. Im Dunkeln nimmt sie Stoffe aus dem Wasser auf.", "Sie hat Merkmale von Pflanzen und von Tieren.")
mc("Was macht Euglena im Dunkeln, wenn keine Fotosynthese möglich ist?", ["Sie nimmt Nährstoffe aus dem Wasser auf.", "Sie stirbt sofort.", "Sie wird zu einer Amöbe.", "Sie bildet Blätter."], 0, "Euglena kann ihre Ernährungsweise wechseln. Das ist ein großer Vorteil.", "Tiere brauchen kein Licht, um sich zu ernähren.")
short("Mit welchem Zellbestandteil erkennt Euglena die Richtung des Lichts?", ["Augenfleck", "mit dem Augenfleck", "dem Augenfleck"], "Der rote Augenfleck beschattet eine lichtempfindliche Stelle. So findet Euglena helles Wasser.", "Es ist kein echtes Auge, heißt aber ähnlich.")
mc("Warum ist es für Euglena nützlich, zum Licht zu schwimmen?", ["Dort kann sie Fotosynthese betreiben.", "Dort ist es immer wärmer als 50 °C.", "Dort gibt es keine Fressfeinde.", "Dort ist das Wasser salziger."], 0, "Fotosynthese braucht Licht. Je heller, desto mehr Nährstoffe kann sie herstellen.", "Was brauchen grüne Pflanzen?")
multi("Welche Merkmale von Euglena erinnern an Pflanzen?", ["Chloroplasten", "Fotosynthese", "Fortbewegung mit einer Geißel", "Aufnahme von Nährstoffen aus dem Wasser im Dunkeln"], [0, 1], "Chloroplasten und Fotosynthese kennt man von Pflanzen. Aktive Fortbewegung erinnert an Tiere.", "Wozu brauchen Pflanzen Licht?")
mc("Warum besitzt das Pantoffeltierchen im Süßwasser pulsierende Vakuolen?", ["Weil ständig Wasser in die Zelle eindringt.", "Weil es sonst kein Licht sieht.", "Weil es damit atmet wie mit einer Lunge.", "Weil es damit Beute fängt."], 0, "In der Zelle ist mehr gelöst als im Süßwasser. Deshalb strömt Wasser ein. Ohne Abpumpen würde die Zelle platzen.", "Was würde passieren, wenn immer mehr Wasser hineinkommt?")
multi("Welche Kennzeichen des Lebens zeigt auch ein Einzeller?", ["Stoffwechsel", "Bewegung", "Fortpflanzung", "Reizbarkeit", "Er besitzt ein Skelett."], [0, 1, 2, 3], "Auch eine einzelne Zelle erfüllt alle Kennzeichen des Lebens. Ein Skelett gehört nicht dazu.", "Nur eine Aussage nennt einen Körperteil.")
match("Ordne die Beobachtung am Pantoffeltierchen dem Kennzeichen des Lebens zu.", [["Es weicht einem Hindernis aus.", "Reizbarkeit"], ["Es teilt sich in zwei Zellen.", "Fortpflanzung"], ["Es verdaut Bakterien.", "Stoffwechsel"], ["Eine junge Zelle wird größer.", "Wachstum"]], "An jedem Kennzeichen kann man prüfen, ob etwas lebt.", "Reizbarkeit heißt: auf die Umwelt reagieren.")
mc("Ein Pantoffeltierchen stößt an ein Hindernis, schwimmt zurück und dann in eine andere Richtung. Was zeigt das?", ["Es reagiert auf Reize.", "Es pflanzt sich fort.", "Es betreibt Fotosynthese.", "Es ist tot."], 0, "Reizbarkeit bedeutet, dass ein Lebewesen auf seine Umwelt reagiert.", "Es „merkt“ das Hindernis.")
mc("Wie vermehrt sich das Pantoffeltierchen ungeschlechtlich?", ["durch Querteilung", "durch Eier", "durch Samen", "durch Knospen mit Blüten"], 0, "Die Zelle schnürt sich in der Mitte quer durch. Es entstehen zwei Tochterzellen.", "Aus einer Zelle werden zwei.")
cloze("Aus einer Zelle werden zwei: Einzeller vermehren sich durch ___.", [["Zellteilung", "Teilung", "Zweiteilung", "Querteilung"]], "Vor der Teilung wird die Erbinformation im Kern verdoppelt.", "Die Zelle … sich.")
mc("Ein Pantoffeltierchen teilt sich einmal am Tag, alle Nachkommen auch. Wie viele sind es nach 3 Tagen?", ["8", "3", "6", "9"], 0, "Jeden Tag verdoppelt sich die Zahl: 1, 2, 4, 8.", "Verdopple dreimal.")
order("Ordne die Teilung eines Einzellers.", ["Der Zellkern verdoppelt seine Erbinformation.", "Der Kern teilt sich.", "Die Zelle schnürt sich durch.", "Zwei Tochterzellen schwimmen davon."], "Erst die Erbinformation und der Kern, dann die ganze Zelle.", "Zuletzt gibt es zwei Lebewesen.")
mc("Wie nehmen Einzeller Sauerstoff auf?", ["über die ganze Zelloberfläche", "über eine Lunge", "über Kiemen", "über die Nase"], 0, "Der im Wasser gelöste Sauerstoff gelangt durch die Zellmembran in die Zelle.", "Sie haben keine Organe.")
tf("Einzeller haben Organe wie Herz und Lunge, nur sehr kleine.", False, "Falsch. Eine Zelle hat keine Organe, sondern Zellorganellen, zum Beispiel Vakuolen und Kerne.", "Woraus bestehen Organe?")
short("Wie heißen die Bestandteile einer Zelle, die ähnlich wie Organe bestimmte Aufgaben haben? (Mehrzahl)", ["Organellen", "Zellorganellen", "Organelle"], "Organellen sind zum Beispiel Zellkern, Vakuole und Chloroplast.", "Es klingt fast wie „Organe“.")
multi("Welche dieser Lebewesen sind Einzeller?", ["Pantoffeltierchen", "Amöbe", "Euglena", "Regenwurm", "Wasserfloh"], [0, 1, 2], "Der Regenwurm ist ein Ringelwurm, der Wasserfloh ein kleiner Krebs. Beide bestehen aus vielen Zellen.", "Zwei davon haben einen Körper aus vielen Zellen.")
mc("Worin unterscheidet sich ein Vielzeller vom Einzeller?", ["Seine Zellen haben verschiedene Aufgaben.", "Er lebt nur im Wasser.", "Er hat keinen Zellkern.", "Er braucht keine Nahrung."], 0, "Beim Vielzeller sind Zellen spezialisiert, etwa als Muskel- oder Nervenzellen.", "Denke an deine Muskel- und Nervenzellen.")
tf("Stirbt eine Hautzelle des Menschen, stirbt der ganze Mensch. Stirbt die Zelle eines Einzellers, stirbt das ganze Lebewesen. Beide Aussagen stimmen.", False, "Falsch. Nur die zweite Aussage stimmt. Der Mensch verliert täglich viele Hautzellen und ersetzt sie.", "Prüfe jede Aussage einzeln.")
mc("Bakterien bestehen auch aus einer Zelle. Was fehlt ihnen im Vergleich zum Pantoffeltierchen?", ["ein echter Zellkern", "die Erbinformation", "die Zellmembran", "das Zellplasma"], 0, "Bei Bakterien liegt die Erbinformation frei im Zellplasma. Pantoffeltierchen haben Zellkerne.", "Wo liegt die Erbinformation?")
mc("Welche Krankheit wird durch einen Einzeller verursacht?", ["Malaria", "Grippe", "Karies", "Knochenbruch"], 0, "Malaria wird durch Plasmodien ausgelöst, die von Anopheles-Mücken übertragen werden. Grippe kommt von Viren, Karies von Bakterien.", "Sie kommt vor allem in den Tropen vor und wird durch Mücken übertragen.")
mc("Welche Rolle spielen viele Einzeller in Gewässern?", ["Sie fressen Bakterien und sind Nahrung für andere Tiere.", "Sie färben das Wasser immer blau.", "Sie machen das Wasser salzig.", "Sie haben keine Bedeutung."], 0, "Sie halten die Zahl der Bakterien klein und werden selbst zum Beispiel von Wasserflöhen gefressen.", "Denke an eine Nahrungskette.")
free("Erkläre an einem Einzeller deiner Wahl, dass schon eine einzige Zelle alle Kennzeichen des Lebens zeigt.", "Das Pantoffeltierchen bewegt sich mit Wimpern. Es nimmt Bakterien auf und verdaut sie, das ist Stoffwechsel. Es weicht Hindernissen aus, reagiert also auf Reize. Es wächst und vermehrt sich durch Teilung. Es besteht aus einer Zelle und zeigt damit alle Kennzeichen des Lebens.", ["Ein Einzeller ist genannt.", "Mindestens vier Kennzeichen des Lebens mit passendem Beispiel"])
free("Vergleiche Pantoffeltierchen und Euglena. Nenne zwei Gemeinsamkeiten und zwei Unterschiede.", "Beide bestehen aus einer Zelle und leben im Süßwasser. Das Pantoffeltierchen bewegt sich mit Wimpern, Euglena mit einer Geißel. Euglena hat Chloroplasten und kann Fotosynthese betreiben, das Pantoffeltierchen nicht.", ["Zwei richtige Gemeinsamkeiten", "Zwei richtige Unterschiede"])


def main(out):
    pack = {"subject": "biologie", "version": 2, "title": "Biologie Klasse 7 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Biologie Gymnasium Thüringen, Erprobungsfassung 2026/27", "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
