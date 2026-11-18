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


def main(out):
    pack = {"subject": "biologie", "version": 1, "title": "Biologie Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Biologie Gymnasium Thüringen, Erprobungsfassung 2026/27", "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
