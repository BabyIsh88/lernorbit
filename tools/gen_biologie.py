"""Erzeugt mathewelt/backend/mathewelt/packs/biologie.json (Biologie Gymnasium Thüringen, Klasse 7/8).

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


def short(q, answers, explain, hint=""):
    add("short", q, explain, hint, answers=answers)


def cloze(q, gaps, explain, hint=""):
    add("cloze", q, explain, hint, gaps=gaps)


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


def main(out):
    pack = {"subject": "biologie", "version": 2, "title": "Biologie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Biologie Gymnasium Thüringen, Erprobungsfassung 2026/27", "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
