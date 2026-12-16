"""Erzeugt mathewelt/backend/mathewelt/packs/deutsch.json (Deutsch, Gymnasium Thüringen, Klasse 5/6 bis 11/12).

Aufruf: python tools/gen_deutsch.py mathewelt/backend/mathewelt/packs/deutsch.json

Grundlage ist der Lehrplan Deutsch Gymnasium Thüringen (Erprobungsfassung 2026/27), Klassenstufen 7/8, mit den
Inhaltsübersichten in Abschnitt 3 (Lesen, Schreiben, Sprachreflexion). Grammatik aus Klasse 5/6, die der Plan in 7/8
festigt, steht als Wiederholung dabei. Alle Lesetexte und Gedichtzeilen sind für Lernorbit selbst geschrieben.
Ab dem Abschnitt „Klassen 9/10 und 11/12“ folgen die Themen der höheren Klassen (Grundlagen stehen dort);
Zitate daraus stammen nur aus gemeinfreien Werken.

Rechtschreibaufgaben nutzen exact=True: Dann zählt Groß- und Kleinschreibung, und es gibt keine Tippfehler-Toleranz.
Ein Lesetext (text=...) steht in einem Kasten über der Frage.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", text=None, **kw):
    cur["n"] += 1
    t = {"id": f"deu-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    t.update(kw)
    if text:
        t["text"] = text
    if hint:
        t["hint"] = hint
    t["explain"] = explain
    T.append(t)


def mc(q, options, answer, explain, hint="", text=None):
    add("mc", q, explain, hint, text, options=options, answer=answer)


def multi(q, options, answer, explain, hint="", text=None):
    add("multi", q, explain, hint, text, options=options, answer=answer)


def tf(q, answer, explain, hint="", text=None):
    add("tf", q, explain, hint, text, answer=answer)


def short(q, answers, explain, hint="", text=None):
    add("short", q, explain, hint, text, answers=answers)


def spell(q, answers, explain, hint=""):
    """Rechtschreibung: genau so geschrieben, auch groß und klein."""
    add("short", q, explain, hint, answers=answers, exact=True)


def cloze(q, gaps, explain, hint="", exact=False):
    kw = {"exact": True} if exact else {}
    add("cloze", q, explain, hint, gaps=gaps, **kw)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"deu-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


W56 = "Wiederholung aus Klasse 5/6. Der Lehrplan festigt das in Klasse 7/8."
TOPICS = [
    {"id": "wortarten", "name": "Wortarten", "grade": "5/6", "note": W56},
    {"id": "zeitformen", "name": "Verben: Zeitformen und Leitformen", "grade": "5/6", "note": W56},
    {"id": "aktiv_passiv", "name": "Aktiv und Passiv", "grade": "7/8"},
    {"id": "konjunktiv", "name": "Konjunktiv I und II", "grade": "7/8"},
    {"id": "pronomen", "name": "Pronomen", "grade": "7/8"},
    {"id": "satzglieder", "name": "Satzglieder", "grade": "5/6", "note": W56},
    {"id": "attribute", "name": "Attribute und Appositionen", "grade": "7/8"},
    {"id": "saetze", "name": "Satzreihe, Satzgefüge und Nebensätze", "grade": "7/8"},
    {"id": "komma", "name": "Zeichensetzung", "grade": "7/8"},
    {"id": "rechtschreibung", "name": "Rechtschreibung", "grade": "7/8"},
    {"id": "wortbedeutung", "name": "Wortbedeutung und Wortbildung", "grade": "7/8"},
    {"id": "sprachwandel", "name": "Sprachebenen und Sprachwandel", "grade": "7/8"},
    {"id": "epik", "name": "Erzähltexte: Kurzgeschichte, Anekdote, Novelle", "grade": "7/8"},
    {"id": "figuren", "name": "Figuren charakterisieren", "grade": "7/8"},
    {"id": "lyrik", "name": "Gedichte und Balladen", "grade": "7/8"},
    {"id": "stilmittel", "name": "Sprachliche Bilder und Stilmittel", "grade": "7/8"},
    {"id": "sachtexte", "name": "Sachtexte, Zeitung und Medien", "grade": "7/8"},
    {"id": "schreiben", "name": "Schreiben: Inhaltsangabe, Bericht, Erörterung", "grade": "7/8"},
    {"id": "textverstehen", "name": "Texte lesen und verstehen", "grade": "7/8"},
]

# ------------------------------------------------------------------ Wortarten (5/6)
topic("wortarten")
mc("Welche Wortart ist das unterstrichene Wort? „Der Hund bellt LAUT.“", ["Adjektiv", "Verb", "Nomen", "Präposition"], 0,
   "„laut“ beschreibt, wie der Hund bellt. Adjektive können auch neben einem Verb stehen (adverbial gebraucht).")
mc("Welche Wortart ist „unter“ in „Die Katze liegt unter dem Tisch.“?", ["Präposition", "Adverb", "Konjunktion", "Artikel"], 0,
   "Präpositionen (Verhältniswörter) zeigen ein Verhältnis an, hier den Ort. Sie verlangen einen bestimmten Fall: unter dem Tisch (Dativ).")
mc("Welche Wortart ist „weil“?", ["Konjunktion", "Präposition", "Adverb", "Pronomen"], 0,
   "Konjunktionen (Bindewörter) verbinden Wörter oder Sätze. „weil“ leitet einen Nebensatz ein.")
match("Ordne jedem Wort seine Wortart zu.",
      [["Freundschaft", "Nomen"], ["schwimmen", "Verb"], ["mutig", "Adjektiv"], ["gestern", "Adverb"], ["und", "Konjunktion"]],
      "Nomen schreibt man groß. Verben kann man konjugieren, Adjektive steigern.")
multi("Welche Wörter sind Nomen?", ["das Glück", "die Freiheit", "das Laufen", "schnell"], [0, 1, 2],
      "„das Laufen“ ist ein nominalisiertes (substantiviertes) Verb. Mit Artikel davor wird es zum Nomen und großgeschrieben.")
tf("Adverbien kann man nicht beugen (deklinieren oder konjugieren).", True,
   "Richtig. Adverbien wie „heute“, „dort“ oder „gern“ bleiben immer gleich. Sie gehören zu den nichtflektierbaren Wörtern.")
multi("Welche Wortarten sind flektierbar (veränderbar)?", ["Verb", "Nomen", "Adjektiv", "Präposition"], [0, 1, 2],
      "Präpositionen, Konjunktionen, Adverbien und Interjektionen verändern ihre Form nicht.")
mc("Wie heißen die Steigerungsformen von „gut“?", ["gut, besser, am besten", "gut, guter, am gutesten", "gut, mehr gut, am meisten gut",
                                                    "gut, besser, am bestesten"], 0,
   "Positiv, Komparativ, Superlativ. „gut“ wird unregelmäßig gesteigert, wie auch „viel, mehr, am meisten“.")
mc("In welchem Fall steht „dem Lehrer“ in „Ich gebe dem Lehrer das Heft.“?", ["Dativ", "Nominativ", "Genitiv", "Akkusativ"], 0,
   "Frage: Wem gebe ich das Heft? Dem Lehrer. Wem-Fall = Dativ.")
match("Ordne jedem Fall seine Frage zu.",
      [["Nominativ", "Wer oder was?"], ["Genitiv", "Wessen?"], ["Dativ", "Wem?"], ["Akkusativ", "Wen oder was?"]],
      "Mit diesen Fragen bestimmst du den Fall (Kasus) eines Nomens.")
mc("Welche Wortart ist „Oh!“?", ["Interjektion", "Adjektiv", "Nomen", "Numerale"], 0,
   "Interjektionen (Ausrufewörter) drücken Gefühle aus: oh, ach, autsch, hurra.")
cloze("Ergänze den richtigen Artikel: Ich helfe ___ Mann. Ich sehe ___ Mann.", [["dem"], ["den"]],
      "helfen verlangt den Dativ (wem?), sehen den Akkusativ (wen?).", exact=True)

# ------------------------------------------------------------------ Zeitformen (5/6)
topic("zeitformen")
match("Ordne jedem Satz seine Zeitform zu.",
      [["Ich lese.", "Präsens"], ["Ich las.", "Präteritum"], ["Ich habe gelesen.", "Perfekt"], ["Ich hatte gelesen.", "Plusquamperfekt"],
       ["Ich werde lesen.", "Futur I"]],
      "Präteritum und Perfekt bezeichnen beide Vergangenes. Das Plusquamperfekt steht für etwas, das noch früher war.")
mc("In welcher Zeitform schreibt man meist eine Erzählung?", ["Präteritum", "Präsens", "Futur I", "Plusquamperfekt"], 0,
   "Erzählungen und Berichte stehen meist im Präteritum. Die Inhaltsangabe steht dagegen im Präsens.")
spell("Bilde das Präteritum (3. Person Singular) von „laufen“: er …", ["lief"],
      "laufen ist ein starkes Verb: laufen – lief – gelaufen. Der Stammvokal ändert sich.")
spell("Bilde das Partizip II von „bringen“.", ["gebracht"], "bringen – brachte – gebracht. Ein unregelmäßiges Verb.")
match("Ordne den Verben ihre Leitformen (Infinitiv – Präteritum – Partizip II) zu.",
      [["gehen", "ging – gegangen"], ["schreiben", "schrieb – geschrieben"], ["denken", "dachte – gedacht"],
       ["spielen", "spielte – gespielt"]],
      "Schwache Verben wie „spielen“ bilden das Präteritum mit -te. Starke Verben ändern den Stammvokal.")
mc("Welches Verb ist schwach (regelmäßig)?", ["machen", "singen", "fahren", "nehmen"], 0,
   "machen – machte – gemacht. Die anderen ändern den Stammvokal: sang, fuhr, nahm.")
cloze("Plusquamperfekt: Nachdem wir gegessen ___, gingen wir spazieren.", [["hatten"]],
      "Das Plusquamperfekt bildet man mit „hatte“ oder „war“ + Partizip II. Es zeigt, was vor dem Präteritum geschah.", exact=True)
mc("Welcher Satz steht im Futur II?", ["Morgen werde ich das Buch gelesen haben.", "Morgen werde ich das Buch lesen.",
                                        "Ich habe das Buch gelesen.", "Ich las das Buch."], 0,
   "Futur II: werden + Partizip II + haben/sein. Es drückt aus, dass etwas in der Zukunft abgeschlossen sein wird.")
match("Ordne jedem Verb seine Art zu.",
      [["können", "Modalverb"], ["haben (in „ich habe gelacht“)", "Hilfsverb"], ["lachen", "Vollverb"]],
      "Modalverben sind dürfen, können, mögen, müssen, sollen, wollen.")
tf("„Ich bin gerannt“ ist eine Form im Perfekt.", True, "Richtig. Perfekt = Präsens von haben/sein + Partizip II.")
mc("Welche Form ist eine infinite Verbform?", ["gesungen", "sang", "singt", "singst"], 0,
   "Infinite Formen (Infinitiv, Partizip I und II) zeigen keine Person an. „sang“, „singt“ und „singst“ sind finit.")
spell("Bilde den Imperativ (Befehlsform) von „lesen“ für eine Person: … das Buch!", ["Lies"],
      "lesen – lies! Bei e/i-Wechsel steht auch im Imperativ das i: geben – gib!, helfen – hilf!")

# ------------------------------------------------------------------ Aktiv und Passiv
topic("aktiv_passiv")
mc("Welcher Satz steht im Passiv?", ["Das Fenster wird geöffnet.", "Tom öffnet das Fenster.", "Das Fenster ist offen.",
                                      "Tom hat das Fenster geöffnet."], 0,
   "Vorgangspassiv: werden + Partizip II. Wichtig ist, was passiert, nicht wer es tut.")
mc("Wie lautet der Satz „Der Bäcker backt das Brot.“ im Passiv?", ["Das Brot wird vom Bäcker gebacken.", "Das Brot backt der Bäcker.",
                                                                   "Der Bäcker wird das Brot backen.", "Das Brot hat gebacken."], 0,
   "Das Akkusativobjekt (das Brot) wird zum Subjekt. Der Handelnde kann mit „von“ genannt werden.")
mc("Wie lautet „Die Kinder bemalten die Wand.“ im Passiv Präteritum?", ["Die Wand wurde von den Kindern bemalt.",
                                                                        "Die Wand wird von den Kindern bemalt.",
                                                                        "Die Wand ist bemalt worden.", "Die Wand war bemalt."], 0,
   "Passiv Präteritum: wurde + Partizip II. Die Zeitform bleibt beim Umformen gleich.")
cloze("Passiv Perfekt: Der Brief ist gestern abgeschickt ___.", [["worden"]],
      "Im Passiv Perfekt heißt es „worden“, nicht „geworden“: Der Brief ist abgeschickt worden.", exact=True)
tf("Im Passiv muss man immer sagen, wer etwas tut.", False,
   "Falsch. Oft lässt man den Handelnden weg, weil er unwichtig oder unbekannt ist: „Die Straße wird gesperrt.“")
mc("Wo findet man besonders oft Passivsätze?", ["in Vorgangsbeschreibungen, Rezepten und Sachtexten", "in Liebesgedichten",
                                                "in Witzen", "in Dialogen unter Freunden"], 0,
   "Passiv macht Texte sachlich: „Das Wasser wird erhitzt.“ Wichtig ist der Vorgang.")
mc("Welcher Satz ist ein Zustandspassiv?", ["Die Tür ist geschlossen.", "Die Tür wird geschlossen.", "Ich schließe die Tür.",
                                            "Die Tür wurde geschlossen."], 0,
   "Zustandspassiv: sein + Partizip II. Es beschreibt das Ergebnis eines Vorgangs.")
mc("Welches Verb kann man nicht ins Passiv setzen?", ["schlafen", "malen", "bauen", "waschen"], 0,
   "Ein persönliches Passiv braucht ein Akkusativobjekt. Man kann nichts „schlafen“, aber ein Bild malen.")
match("Ordne Aktiv und Passiv zu.",
      [["Man repariert das Dach.", "Das Dach wird repariert."], ["Man reparierte das Dach.", "Das Dach wurde repariert."],
       ["Man wird das Dach reparieren.", "Das Dach wird repariert werden."]],
      "„man“-Sätze lassen sich gut ins Passiv umformen, weil kein bestimmter Handelnder genannt wird.")
spell("Setze ins Passiv Präsens: „Die Lehrerin lobt den Schüler.“ → Der Schüler … von der Lehrerin gelobt.", ["wird"],
      "Passiv Präsens: wird + Partizip II.")

# ------------------------------------------------------------------ Konjunktiv
topic("konjunktiv")
mc("Wofür verwendet man den Konjunktiv I?", ["für die indirekte Rede", "für Wünsche, die unwirklich sind",
                                              "für Befehle", "für die Vergangenheit"], 0,
   "Mit dem Konjunktiv I gibt man wieder, was jemand gesagt hat: Sie sagt, sie komme morgen.")
mc("Wofür verwendet man den Konjunktiv II?", ["für Unwirkliches, Wünsche und höfliche Bitten", "nur für die indirekte Rede",
                                               "für Tatsachen", "für Befehle"], 0,
   "Wenn ich Zeit hätte, käme ich mit. Könntest du mir helfen?")
mc("Wie lautet die indirekte Rede? Lena sagt: „Ich habe Hunger.“", ["Lena sagt, sie habe Hunger.", "Lena sagt, ich habe Hunger.",
                                                                  "Lena sagt, sie hat gehabt Hunger.", "Lena sagt: sie hätte gehabt."], 0,
   "Das Pronomen wird angepasst (ich → sie), das Verb steht im Konjunktiv I: sie habe.")
spell("Bilde den Konjunktiv I von „sein“ in der 3. Person Singular: Er sagt, er … müde.", ["sei"],
      "sein → er sei. Das ist die wichtigste Form der indirekten Rede.")
spell("Bilde den Konjunktiv II von „kommen“: Wenn er doch nur …!", ["käme"], "kommen – kam – käme. Der Konjunktiv II leitet sich vom Präteritum ab.")
mc("Welcher Satz drückt einen unerfüllbaren Wunsch aus?", ["Wenn ich doch fliegen könnte!", "Ich kann fliegen.", "Ich konnte fliegen.",
                                                            "Er sagt, er könne fliegen."], 0, "Konjunktiv II: könnte. Der Wunsch ist nicht wirklich.")
mc("Wann nimmt man in der indirekten Rede den Konjunktiv II statt des Konjunktivs I?",
   ["wenn der Konjunktiv I genauso klingt wie der Indikativ", "immer bei Mädchennamen", "nur in Gedichten", "nie"], 0,
   "„Sie sagen, sie haben Zeit“ klingt wie Indikativ. Darum: „Sie sagen, sie hätten Zeit.“")
match("Ordne die Formen zu.",
      [["er gehe", "Konjunktiv I"], ["er ginge", "Konjunktiv II"], ["er geht", "Indikativ"], ["geh!", "Imperativ"]],
      "Indikativ ist die Wirklichkeitsform, Konjunktiv die Möglichkeitsform.")
mc("Welche Form ist eine höfliche Bitte?", ["Würden Sie bitte das Fenster schließen?", "Schließen Sie das Fenster!",
                                            "Sie schließen das Fenster.", "Das Fenster wird geschlossen."], 0,
   "Konjunktiv II mit „würde“ klingt höflich.")
tf("Die „würde“-Form ersetzt oft den Konjunktiv II, wenn dieser altmodisch klingt.", True,
   "Richtig. Statt „Ich hülfe dir“ sagt man „Ich würde dir helfen“.")
mc("Wie wird „Er fragt: „Kommst du mit?““ in indirekter Rede wiedergegeben?", ["Er fragt, ob ich mitkomme.",
                                                                                "Er fragt, dass ich mitkomme.",
                                                                                "Er fragt, kommst du mit.", "Er fragt, weil ich mitkomme."], 0,
   "Entscheidungsfragen werden mit „ob“ eingeleitet.")

# ------------------------------------------------------------------ Pronomen
topic("pronomen")
match("Ordne jedem Pronomen seine Art zu.",
      [["wer, was, welcher", "Interrogativpronomen (Fragefürwort)"], ["sich, mich, dich", "Reflexivpronomen (rückbezügliches Fürwort)"],
       ["jemand, niemand, etwas", "Indefinitpronomen (unbestimmtes Fürwort)"], ["mein, dein, sein", "Possessivpronomen (besitzanzeigendes Fürwort)"],
       ["dieser, jener", "Demonstrativpronomen (hinweisendes Fürwort)"]],
      "Pronomen stehen für ein Nomen oder begleiten es.")
mc("Welches Pronomen ist ein Reflexivpronomen? „Paul wäscht sich die Hände.“", ["sich", "Paul", "die", "Hände"], 0,
   "Das Reflexivpronomen bezieht sich auf das Subjekt zurück: Paul wäscht sich.")
cloze("Ergänze das Reflexivpronomen: Ich freue ___ auf die Ferien. Ihr freut ___ auch.", [["mich"], ["euch"]],
      "Das Reflexivpronomen richtet sich nach der Person: ich – mich, du – dich, ihr – euch.", exact=True)
mc("Welches Wort ist ein Indefinitpronomen?", ["niemand", "dieser", "unser", "welcher"], 0,
   "Indefinitpronomen stehen für unbestimmte Personen oder Dinge: man, jemand, niemand, alle, etwas, nichts.")
mc("Welches Pronomen leitet in „Das ist das Buch, das ich suche.“ den Nebensatz ein?", ["das (Relativpronomen)", "das (Artikel)",
                                                                                     "ich", "ist"], 0,
   "Das zweite „das“ ist ein Relativpronomen. Man kann es durch „welches“ ersetzen, darum schreibt man es mit einem s.")
cloze("Ergänze das Possessivpronomen: Lisa sucht ___ Schlüssel. Die Kinder suchen ___ Mützen.", [["ihren"], ["ihre"]],
      "Lisa → ihr Schlüssel (Akkusativ: ihren). Die Kinder → ihre Mützen.", exact=True)
mc("Welche Frage enthält ein Interrogativpronomen?", ["Wer hat das gesagt?", "Hast du das gesagt?", "Du hast das gesagt?",
                                                       "Sag das!"], 0, "„Wer“ ist ein Fragepronomen. Entscheidungsfragen haben keins.")
tf("Personalpronomen sind zum Beispiel ich, du, er, sie, es, wir, ihr, sie.", True,
   "Richtig. Sie stehen für Personen oder Dinge und vermeiden Wiederholungen.")
mc("Welcher Satz enthält ein Demonstrativpronomen?", ["Dieses Fahrrad gehört mir.", "Mein Fahrrad ist rot.",
                                                      "Jemand hat mein Fahrrad.", "Wem gehört das Fahrrad?"], 0,
   "Demonstrativpronomen weisen auf etwas hin: dieser, jener, derselbe.")
mc("Worauf bezieht sich „sie“ im zweiten Satz? „Mia schenkt ihrer Oma eine Blume. Sie freut sich sehr.“",
   ["auf die Oma", "auf die Blume", "auf Mia", "Das ist eindeutig, auf alle."], 0,
   "Wer freut sich über ein Geschenk? Die Oma. Pronomen müssen eindeutig sein, sonst stiften sie Verwirrung.")

# ------------------------------------------------------------------ Satzglieder (5/6)
topic("satzglieder")
mc("Was ist das Subjekt in „Am Morgen backt der Bäcker frische Brötchen.“?", ["der Bäcker", "Am Morgen", "frische Brötchen", "backt"], 0,
   "Frage: Wer oder was backt? Der Bäcker. Das Subjekt steht im Nominativ.")
mc("Was ist das Prädikat in „Die Kinder haben den ganzen Tag gespielt.“?", ["haben … gespielt", "Die Kinder", "den ganzen Tag",
                                                                         "gespielt"], 0,
   "Das Prädikat kann zweiteilig sein: Hilfsverb und Partizip bilden eine Satzklammer.")
mc("Welches Satzglied ist „dem Nachbarn“ in „Tom hilft dem Nachbarn.“?", ["Dativobjekt", "Akkusativobjekt", "Subjekt",
                                                                        "Adverbiale Bestimmung"], 0,
   "Frage: Wem hilft Tom? Dem Nachbarn. Wem-Frage = Dativobjekt.")
mc("Welches Satzglied ist „einen Brief“ in „Oma schreibt einen Brief.“?", ["Akkusativobjekt", "Dativobjekt", "Genitivobjekt", "Subjekt"], 0,
   "Frage: Wen oder was schreibt Oma? Einen Brief. Das ist das Akkusativobjekt.")
match("Ordne jeder adverbialen Bestimmung ihre Art zu.",
      [["seit drei Tagen", "Zeit (temporal)"], ["im Garten", "Ort (lokal)"], ["wegen des Regens", "Grund (kausal)"],
       ["mit großer Freude", "Art und Weise (modal)"]],
      "Fragen: Wann? Seit wann? → Zeit. Wo? → Ort. Warum? → Grund. Wie? → Art und Weise.")
mc("Mit welcher Probe findest du heraus, welche Wörter zusammen ein Satzglied bilden?", ["Umstellprobe", "Ersatzprobe für Verben",
                                                                                      "Weglassprobe für Kommas", "Silbenprobe"], 0,
   "Was sich nur zusammen verschieben lässt, ist ein Satzglied: „Morgen fahren wir nach Erfurt.“ → „Wir fahren morgen nach Erfurt.“")
tf("In einem deutschen Aussagesatz steht das gebeugte Verb an zweiter Satzgliedstelle.", True,
   "Richtig. Egal, was vorne steht: „Heute gehe ich …“, „Ich gehe heute …“. Das gebeugte Verb bleibt auf Platz zwei.")
mc("Wie viele Satzglieder hat der Satz „Gestern kaufte meine Schwester im Laden ein neues Fahrrad.“?", ["5", "4", "6", "9"], 0,
   "Gestern | kaufte | meine Schwester | im Laden | ein neues Fahrrad. Die Umstellprobe zeigt die fünf Teile.")
mc("Welches Satzglied ist „wegen der Hitze“ in „Wegen der Hitze fiel der Sport aus.“?", ["kausale adverbiale Bestimmung",
                                                                                       "temporale adverbiale Bestimmung", "Subjekt",
                                                                                       "Akkusativobjekt"], 0,
   "Frage: Warum fiel der Sport aus? Wegen der Hitze. Das ist ein Grund.")
mc("Was ist das Subjekt in „Mir gefällt dein Bild.“?", ["dein Bild", "Mir", "gefällt", "Es gibt keins."], 0,
   "Wer oder was gefällt? Dein Bild. Das Subjekt muss nicht vorne stehen. „Mir“ ist ein Dativobjekt.")
multi("Welche Teile sind adverbiale Bestimmungen? „Am Wochenende spielt Lea im Park begeistert Fußball.“",
      ["Am Wochenende", "im Park", "begeistert", "Fußball", "Lea"], [0, 1, 2],
      "Wann? Am Wochenende. Wo? Im Park. Wie? Begeistert. „Fußball“ ist das Akkusativobjekt, „Lea“ das Subjekt.")
mc("Welches Satzglied ist „ein guter Sänger“ in „Mein Bruder ist ein guter Sänger.“?", ["Prädikativ (Gleichsetzungsnominativ)",
                                                                                      "Akkusativobjekt", "Subjekt", "Dativobjekt"], 0,
   "Nach „sein“, „werden“ oder „bleiben“ steht ein Nominativ, der dem Subjekt gleichgesetzt wird. Man nennt ihn Prädikativ.")

# ------------------------------------------------------------------ Attribute
topic("attribute")
tf("Ein Attribut ist ein eigenes Satzglied.", False,
   "Falsch. Ein Attribut ist ein Teil eines Satzglieds. Es beschreibt ein Nomen genauer und wird bei der Umstellprobe mitverschoben.")
match("Ordne jedem markierten Attribut seine Art zu.",
      [["das ROTE Auto", "Adjektivattribut"], ["das Auto MEINES VATERS", "Genitivattribut"], ["das Haus AM SEE", "präpositionales Attribut"],
       ["der Junge, DER DORT STEHT", "Attributsatz (Relativsatz)"], ["Herr Krause, UNSER HAUSMEISTER", "Apposition"]],
      "Attribute stehen vor oder hinter dem Nomen, das sie näher bestimmen.")
mc("Welches Wort ist ein Attribut? „Der freundliche Busfahrer grüßte alle.“", ["freundliche", "Busfahrer", "grüßte", "alle"], 0,
   "„freundliche“ beschreibt den Busfahrer genauer. Es ist ein Adjektivattribut.")
mc("Was ist eine Apposition?", ["ein nachgestelltes Nomen im gleichen Fall, das ein anderes Nomen erklärt",
                                 "ein Nebensatz mit „weil“", "ein Adverb am Satzanfang", "ein Verb im Infinitiv"], 0,
   "Beispiel: „Goethe, der berühmte Dichter, lebte in Weimar.“ Die Apposition steht im selben Fall und zwischen Kommas.")
mc("Wo fehlen Kommas? „Weimar die Stadt der Klassik liegt in Thüringen.“", ["nach „Weimar“ und nach „Klassik“", "nur nach „Weimar“",
                                                                            "nur nach „Klassik“", "Es fehlen keine."], 0,
   "Die Apposition „die Stadt der Klassik“ wird vorn und hinten mit Komma abgetrennt.")
mc("Welche Art Attribut ist „des Königs“ in „Die Krone des Königs glänzte.“?", ["Genitivattribut", "Adjektivattribut", "Apposition",
                                                                               "präpositionales Attribut"], 0,
   "Wessen Krone? Die des Königs. Ein Nomen im Genitiv bestimmt ein anderes Nomen näher.")
mc("Welche Art Attribut ist „mit den blauen Fensterläden“ in „Das Haus mit den blauen Fensterläden gehört uns.“?",
   ["präpositionales Attribut", "Genitivattribut", "adverbiale Bestimmung", "Apposition"], 0,
   "Es beginnt mit einer Präposition und beschreibt das Nomen „Haus“. Es lässt sich nicht allein verschieben.")
multi("Welche Wörter oder Wortgruppen sind Attribute? „Der kleine Hund unseres Nachbarn bellt am Zaun.“",
      ["kleine", "unseres Nachbarn", "am Zaun", "bellt"], [0, 1],
      "„am Zaun“ gehört zum Verb (Wo bellt er?) und ist eine adverbiale Bestimmung, kein Attribut.")
tf("Ein Relativsatz kann als Attribut ein Nomen näher bestimmen.", True,
   "Richtig. „Das Buch, das auf dem Tisch liegt, …“ Der Relativsatz ist ein Attributsatz.")
mc("Welcher Satz enthält eine Apposition?", ["Lisa, meine beste Freundin, wohnt nebenan.", "Lisa wohnt nebenan, weil es schön ist.",
                                              "Lisa, komm her!", "Lisa und Max wohnen nebenan."], 0,
   "„meine beste Freundin“ erklärt Lisa genauer und steht im selben Fall. Bei „Lisa, komm her!“ ist Lisa eine Anrede.")
mc("Welcher Ausdruck nennt mit Attributen am genauesten, welches Fahrrad gemeint ist?", ["das alte grüne Fahrrad meiner Tante",
                                                                                         "das Fahrrad", "ein Fahrrad", "es"], 0,
   "Attribute machen Beschreibungen genauer. Das hilft zum Beispiel bei einer Personen- oder Gegenstandsbeschreibung.")
spell("Setze das Genitivattribut richtig ein: „das Ende ___ (der Film)“. Schreibe nur die zwei Wörter.", ["des Films", "des Filmes"],
      "Genitiv von „der Film“: des Films oder des Filmes. Beides ist richtig.")

# ------------------------------------------------------------------ Sätze
topic("saetze")
mc("Was ist eine Satzreihe?", ["zwei oder mehr Hauptsätze, die verbunden sind", "ein Hauptsatz mit einem Nebensatz",
                                "ein Satz ohne Verb", "ein Fragesatz"], 0,
   "Beispiel: „Es regnet, und wir bleiben drinnen.“ Beide Teile können allein stehen.")
mc("Was ist ein Satzgefüge?", ["ein Hauptsatz mit mindestens einem Nebensatz", "zwei Hauptsätze ohne Komma",
                                "ein Satz aus nur einem Wort", "eine Aufzählung"], 0,
   "Beispiel: „Wir bleiben drinnen, weil es regnet.“ Der Nebensatz kann nicht allein stehen.")
tf("Im Nebensatz steht das gebeugte Verb meist am Ende.", True,
   "Richtig: „…, weil es heute REGNET.“ Daran erkennst du Nebensätze gut.")
mc("Welcher Satz ist ein Satzgefüge?", ["Ich bleibe zu Hause, weil ich krank bin.", "Ich bin krank, ich bleibe zu Hause.",
                                         "Ich bin krank und bleibe zu Hause.", "Bleib zu Hause!"], 0,
   "„weil ich krank bin“ ist ein Nebensatz. Das gebeugte Verb „bin“ steht am Ende.")
match("Ordne jeder Konjunktion zu, was der Nebensatz ausdrückt.",
      [["weil", "Grund (kausal)"], ["obwohl", "Gegengrund (konzessiv)"], ["damit", "Zweck (final)"], ["wenn", "Bedingung (konditional)"],
       ["nachdem", "Zeit (temporal)"]],
      "Die Konjunktion zeigt, wie Haupt- und Nebensatz zusammenhängen.")
mc("Welche Art Nebensatz ist „…, das ich gestern gekauft habe“ in „Das Buch, das ich gestern gekauft habe, ist spannend.“?",
   ["Relativsatz", "Kausalsatz", "Temporalsatz", "Konditionalsatz"], 0,
   "Er wird von einem Relativpronomen (das) eingeleitet und bezieht sich auf das Nomen „Buch“.")
mc("Welche Art Nebensatz ist „Obwohl es kalt war, …“?", ["Konzessivsatz", "Kausalsatz", "Finalsatz", "Relativsatz"], 0,
   "„obwohl“ nennt einen Gegengrund: Etwas geschieht trotzdem.")
mc("Welche Art Nebensatz ist „…, dass du kommst.“ in „Ich hoffe, dass du kommst.“?", ["Inhaltssatz (dass-Satz) als Objekt",
                                                                                     "Relativsatz", "Kausalsatz", "Temporalsatz"], 0,
   "Was hoffe ich? Dass du kommst. Der Nebensatz steht an der Stelle eines Akkusativobjekts.")
order("Bringe die Teile in die Reihenfolge eines richtigen Satzgefüges.",
      ["Als wir am Bahnhof ankamen,", "war der Zug", "schon", "abgefahren."],
      "Steht der Nebensatz vorn, folgt direkt danach das gebeugte Verb des Hauptsatzes: „…, war der Zug …“.")
mc("Welcher Satz ist ein Finalsatz (Zweck)?", ["Sie übt viel, damit sie gewinnt.", "Sie übt viel, weil sie gewinnen will.",
                                                "Sie übt viel, obwohl sie müde ist.", "Sie übt viel, wenn sie Zeit hat."], 0,
   "„damit“ nennt den Zweck: Wozu übt sie? Damit sie gewinnt.")
mc("Woran erkennst du einen Konditionalsatz?", ["Er nennt eine Bedingung, oft mit „wenn“ oder „falls“.",
                                                 "Er nennt immer einen Ort.", "Er beginnt immer mit „der, die, das“.",
                                                 "Er hat kein Verb."], 0,
   "Beispiel: „Wenn es morgen schneit, bauen wir einen Schneemann.“")
mc("Wie kann man „Es regnete. Wir gingen trotzdem spazieren.“ zu einem Satzgefüge verbinden?",
   ["Obwohl es regnete, gingen wir spazieren.", "Weil es regnete, gingen wir spazieren.", "Es regnete, wir gingen trotzdem spazieren.",
    "Damit es regnete, gingen wir spazieren."], 0,
   "„trotzdem“ zeigt einen Gegengrund. Dazu passt die Konjunktion „obwohl“.")

# ------------------------------------------------------------------ Zeichensetzung
topic("komma")
mc("Welcher Satz ist richtig?", ["Ich weiß, dass du recht hast.", "Ich weiß dass, du recht hast.", "Ich weiß dass du recht hast.",
                                 "Ich, weiß dass du recht hast."], 0,
   "Vor der Konjunktion „dass“ steht ein Komma, denn dort beginnt der Nebensatz.")
mc("Welcher Satz ist richtig?", ["Wir kauften Äpfel, Birnen und Pflaumen.", "Wir kauften Äpfel, Birnen, und Pflaumen.",
                                 "Wir kauften, Äpfel, Birnen und Pflaumen.", "Wir kauften Äpfel Birnen und Pflaumen."], 0,
   "Bei Aufzählungen trennt das Komma die Glieder. Vor „und“ steht in der Aufzählung kein Komma.")
mc("Welcher Satz ist richtig?", ["Der Hund, der im Garten bellt, gehört Paul.", "Der Hund der im Garten bellt, gehört Paul.",
                                 "Der Hund, der im Garten bellt gehört Paul.", "Der Hund der im Garten bellt gehört Paul."], 0,
   "Ein eingeschobener Relativsatz wird vorn und hinten durch Komma abgetrennt.")
mc("Welcher Satz ist richtig?", ["Wenn die Sonne scheint, gehen wir baden.", "Wenn die Sonne, scheint gehen wir baden.",
                                 "Wenn die Sonne scheint gehen wir baden.", "Wenn, die Sonne scheint, gehen wir baden."], 0,
   "Zwischen Nebensatz und Hauptsatz steht ein Komma, auch wenn der Nebensatz vorne steht.")
mc("Welcher Satz ist richtig?", ["Lena, kannst du mir helfen?", "Lena kannst, du mir helfen?", "Lena kannst du mir, helfen?",
                                 "Lena kannst du mir helfen?"], 0,
   "Eine Anrede wird mit Komma abgetrennt.")
mc("Welcher Satz ist richtig?", ["Ja, ich komme gern mit.", "Ja ich, komme gern mit.", "Ja ich komme, gern mit.", "Ja ich komme gern, mit."], 0,
   "Ausrufe und Bekräftigungen wie „ja“, „nein“, „ach“ werden durch Komma abgetrennt.")
tf("Vor „aber“, „sondern“ und „doch“ steht immer ein Komma, wenn sie Gegensätze verbinden.", True,
   "Richtig: „Er ist klein, aber stark.“ „Nicht heute, sondern morgen.“")
mc("Welcher Satz ist richtig?", ["Sie versprach, pünktlich zu sein.", "Sie versprach pünktlich, zu sein.", "Sie, versprach pünktlich zu sein.",
                                 "Sie versprach pünktlich zu, sein."], 0,
   "Das Komma trennt die ganze Infinitivgruppe „pünktlich zu sein“ ab. Hier dürfte es auch fehlen. "
   "Falsch ist aber ein Komma mitten in der Gruppe.")
mc("Welcher Satz ist richtig?", ["Um den Bus zu erreichen, rannte sie los.", "Um den Bus, zu erreichen rannte sie los.",
                                 "Um, den Bus zu erreichen rannte sie los.", "Um den Bus zu erreichen rannte, sie los."], 0,
   "Infinitivgruppen mit „um … zu“, „ohne … zu“, „statt … zu“ werden immer durch Komma abgetrennt.")
mc("Welche Zeichensetzung bei der wörtlichen Rede ist richtig?", ["„Komm bald wieder“, sagte Oma.", "„Komm bald wieder.“, sagte Oma.",
                                                                    "„Komm bald wieder“ sagte Oma.", "„Komm bald wieder,“ sagte Oma."], 0,
   "Steht der Begleitsatz hinten, fällt der Punkt der wörtlichen Rede weg. Nach dem schließenden Anführungszeichen folgt ein Komma.")
mc("Welche Zeichensetzung ist richtig?", ["Tim fragte: „Wann fährt der Zug?“", "Tim fragte, „Wann fährt der Zug?“",
                                          "Tim fragte: „Wann fährt der Zug“?", "Tim fragte „wann fährt der Zug?“"], 0,
   "Steht der Begleitsatz vorn, folgt ein Doppelpunkt. Das Fragezeichen gehört in die Anführungszeichen.")
mc("Welcher Satz ist richtig?", ["Es war spät, und alle waren müde.", "Es war spät und, alle waren müde.", "Es war, spät und alle waren müde.",
                                 "Es war spät und alle, waren müde."], 0,
   "Zwischen zwei Hauptsätzen mit „und“ darf ein Komma stehen, um die Gliederung zu zeigen. Ohne Komma ist es auch richtig.")
mc("Welcher Satz ist richtig?", ["Paul, mein Cousin, kommt morgen.", "Paul mein Cousin, kommt morgen.", "Paul, mein Cousin kommt morgen.",
                                 "Paul mein Cousin kommt, morgen."], 0,
   "Die Apposition „mein Cousin“ steht zwischen zwei Kommas.")

# ------------------------------------------------------------------ Rechtschreibung
topic("rechtschreibung")
cloze("Setze „das“ oder „dass“ ein: Ich glaube, ___ ___ Wetter morgen besser wird.", [["dass"], ["das"]],
      "„dass“ ist eine Konjunktion und leitet einen Nebensatz ein. „das Wetter“: Hier ist „das“ ein Artikel.",
      "Lässt sich das Wort durch „dieses“ oder „welches“ ersetzen? Dann nur ein s.", exact=True)
cloze("Setze „das“ oder „dass“ ein: Das Fahrrad, ___ dort steht, ist so alt, ___ es quietscht.", [["das"], ["dass"]],
      "Das erste „das“ ist ein Relativpronomen (welches). „so …, dass“ leitet einen Folgesatz ein.",
      "Probe: Kann man „welches“ einsetzen?", exact=True)
cloze("Ergänze s, ss oder ß: der Gru___, das Schlo___, die Stra___e", [["ß"], ["ss"], ["ß"]],
      "Nach langem Vokal oder Doppellaut steht ß (Gruß, Straße). Nach kurzem Vokal steht ss (Schloss).",
      "Sprich das Wort laut: Ist der Vokal davor lang oder kurz?", exact=True)
cloze("Ergänze s, ss oder ß: er wei___, sie fa___te, das Gra___", [["ß"], ["ss"], ["s"]],
      "„weiß“: langer Doppellaut ei → ß. „fasste“: kurzes a → ss. „Gras“: Verlängere zu „Gräser“, dort hört man ein weiches s.",
      exact=True)
cloze("Schreibe richtig groß oder klein: Beim ___ (LESEN) vergesse ich die Zeit. Wir wünschen dir alles ___ (GUTE).",
      [["Lesen"], ["Gute"]],
      "Nominalisierungen schreibt man groß. Signale sind Artikel (beim = bei dem) und Wörter wie „alles“, „etwas“, „nichts“, „viel“.",
      "Steht ein Begleiter wie „beim“ oder „alles“ davor?", exact=True)
cloze("Schreibe richtig groß oder klein: Am ___ (MORGEN) fahren wir los. Ich komme ___ (MORGEN) wieder.", [["Morgen"], ["morgen"]],
      "„am Morgen“ ist ein Nomen (mit Artikel). „morgen“ ohne Begleiter ist ein Adverb und wird kleingeschrieben.", exact=True)
cloze("Schreibe richtig groß oder klein: Wir gehen am ___ (DIENSTAGABEND) ins Kino. Wir gehen ___ (DIENSTAGS) zum Sport.",
      [["Dienstagabend"], ["dienstags"]],
      "Tageszeiten mit Begleiter werden großgeschrieben. Wörter mit -s wie „dienstags“, „abends“ sind Adverbien und klein.", exact=True)
spell("Schreibe richtig: Es ist [WIEDER/WIDER] so weit. (Nur das eine Wort.)", ["wieder"],
      "„wieder“ mit ie bedeutet „noch einmal“. „wider“ bedeutet „gegen“ (Widerstand, widersprechen).")
spell("Schreibe richtig: der [WIEDERSTAND/WIDERSTAND]", ["Widerstand"],
      "Widerstand heißt „gegen etwas stehen“. Darum schreibt man „wider“, ohne e. Nomen schreibt man groß.")
spell("Bilde die Mehrzahl von „das Ergebnis“ (ohne Artikel).", ["Ergebnisse"],
      "Wörter auf -nis bekommen in der Mehrzahl ss: Ergebnis → Ergebnisse, Zeugnis → Zeugnisse.")
mc("Welches Wort ist richtig geschrieben?", ["Rhythmus", "Rytmus", "Rhytmus", "Rythmus"], 0,
   "Rhythmus kommt aus dem Griechischen und hat zwei h: Rh und th.")
mc("Welche Schreibung ist richtig?", ["Fahrrad fahren", "fahrradfahren", "Fahrrad-Fahren", "fahrrad fahren"], 0,
   "Nomen + Verb schreibt man meist getrennt: Fahrrad fahren, Ski laufen. Als Nomen: das Fahrradfahren.")
mc("Welcher Satz ist richtig geschrieben?", ["Wir haben uns lange nicht gesehen.", "Wir haben uns Lange nicht gesehen.",
                                              "wir haben uns lange nicht gesehen.", "Wir haben uns lange Nicht gesehen."], 0,
   "Am Satzanfang groß, „lange“ ist hier ein Adverb (wie lange?) und wird kleingeschrieben.")
spell("Bilde das Nomen von „frei“ (mit -heit) und schreibe es richtig.", ["Freiheit"],
      "Wörter mit den Endungen -heit, -keit, -ung, -nis, -schaft sind Nomen und werden großgeschrieben.")

# ------------------------------------------------------------------ Wortbedeutung und Wortbildung
topic("wortbedeutung")
mc("Was ist ein Synonym für „beginnen“?", ["anfangen", "aufhören", "beenden", "zögern"], 0,
   "Synonyme haben (fast) die gleiche Bedeutung.")
mc("Was ist ein Antonym (Gegenwort) zu „mutig“?", ["ängstlich", "tapfer", "kühn", "stark"], 0,
   "Antonyme haben die entgegengesetzte Bedeutung.")
match("Ordne die Begriffe zu.",
      [["Synonym", "bedeutungsgleiches Wort"], ["Antonym", "Gegenwort"], ["Oberbegriff", "Fahrzeug für Auto, Bus, Fahrrad"],
       ["Homonym", "gleiches Wort, verschiedene Bedeutungen"]],
      "Ein Homonym ist zum Beispiel „Bank“ (zum Sitzen und für Geld) oder „Schloss“ (Tür und Gebäude).")
mc("Welches Wort hat mehrere Bedeutungen?", ["Schloss", "Fenster", "Zahnbürste", "Regenschirm"], 0,
   "Ein Schloss kann ein Türschloss oder ein großes Gebäude sein.")
mc("Wie ist das Wort „Haustür“ gebildet?", ["Zusammensetzung (Kompositum) aus Haus + Tür", "Ableitung mit einer Vorsilbe",
                                           "Kurzwort", "Fremdwort"], 0,
   "Bei Zusammensetzungen bestimmt das letzte Wort (Grundwort) die Wortart und das Geschlecht: die Tür → die Haustür.")
mc("Was ist das Grundwort in „Sonnenblume“?", ["Blume", "Sonne", "Sonnen", "n"], 0,
   "Das Grundwort steht hinten. Das Bestimmungswort (Sonne) sagt, welche Art Blume gemeint ist.")
match("Ordne jede Ableitung ihrer Bildung zu.",
      [["unklar", "Präfix un-"], ["Schönheit", "Suffix -heit"], ["lesbar", "Suffix -bar"], ["verlaufen", "Präfix ver-"]],
      "Ableitungen entstehen mit Vorsilben (Präfixen) oder Nachsilben (Suffixen).")
mc("Welche Wörter gehören zur gleichen Wortfamilie wie „fahren“?", ["Fahrt, Gefährt, Fähre", "laufen, rennen, gehen",
                                                                   "Auto, Bus, Zug", "Farbe, Farn, Fahne"], 0,
   "Eine Wortfamilie hat denselben Wortstamm. „laufen, rennen, gehen“ ist dagegen ein Wortfeld.")
mc("Was ist ein Wortfeld?", ["Wörter mit ähnlicher Bedeutung, z. B. sagen, rufen, flüstern", "Wörter mit gleichem Stamm",
                              "Wörter mit gleichem Anfangsbuchstaben", "ein Feld im Kreuzworträtsel"], 0,
   "Wortfelder helfen, abwechslungsreich zu schreiben: statt immer „sagen“ auch „antworten“, „murmeln“, „erklären“.")
mc("Was bedeutet die Redewendung „jemandem einen Bären aufbinden“?", ["jemandem eine Lüge erzählen", "jemandem helfen",
                                                                      "ein Tier fangen", "jemanden einsperren"], 0,
   "Redewendungen haben eine übertragene Bedeutung. Man darf sie nicht wörtlich nehmen.")
mc("Was bedeutet „Tomaten auf den Augen haben“?", ["etwas Offensichtliches nicht bemerken", "Hunger haben", "weinen",
                                                    "sehr gut sehen"], 0, "Übertragen: Man sieht etwas nicht, obwohl es direkt vor einem ist.")
mc("Was ist ein Fremdwort?", ["ein Wort aus einer anderen Sprache, das man noch daran erkennt", "ein Wort, das niemand kennt",
                               "ein Schimpfwort", "ein Wort aus einem Dialekt"], 0,
   "Beispiele: Computer, Restaurant, Rhythmus. Lehnwörter dagegen haben sich angepasst: Fenster (von lat. fenestra).")

# ------------------------------------------------------------------ Sprachebenen und Sprachwandel
topic("sprachwandel")
match("Ordne jedem Satz seine Sprachebene zu.",
      [["Sehr geehrte Frau Müller, hiermit bitte ich Sie …", "Standardsprache, förmlich"], ["Boah, voll krass, Alter!", "Jugendsprache"],
       ["Nu, gugge mal, das is ja schäne!", "Mundart (Dialekt)"], ["Kannst du mir mal kurz das Heft geben?", "Umgangssprache"]],
      "Je nach Situation und Gegenüber wählen wir eine andere Sprachebene.")
mc("Welche Sprachebene passt in eine Bewerbung für ein Praktikum?", ["Standardsprache", "Jugendsprache", "Mundart", "Chatsprache mit Emojis"], 0,
   "In förmlichen Schreiben verwendet man die Standardsprache und die Höflichkeitsform „Sie“.")
tf("Sprache verändert sich ständig. Wörter verschwinden, neue kommen dazu, und Bedeutungen ändern sich.", True,
   "Richtig. Das nennt man Sprachwandel.")
mc("Welches Wort ist in den letzten Jahrzehnten neu ins Deutsche gekommen?", ["googeln", "Fenster", "Brot", "laufen"], 0,
   "Neue Dinge brauchen neue Wörter. Viele kommen heute aus dem Englischen.")
mc("Was bedeutete das Wort „billig“ früher?", ["angemessen, gerecht", "kaputt", "sehr teuer", "schnell"], 0,
   "Früher hieß „billig“ angemessen. Heute noch in „recht und billig“. Später wurde daraus „preiswert“ oder „minderwertig“.")
mc("Was ist ein Anglizismus?", ["ein Wort aus dem Englischen, z. B. Handy, Team, chillen", "ein Wort aus Thüringen", "ein Wort ohne Vokal",
                                 "ein sehr altes deutsches Wort"], 0,
   "Anglizismen sind Wörter aus dem Englischen. Manche gibt es im Englischen gar nicht so, z. B. „Handy“.")
mc("Was bedeutete „Weib“ ursprünglich?", ["neutral: Frau", "ein Schimpfwort", "Mädchen unter zehn", "Königin"], 0,
   "Das Wort war früher neutral. Heute wirkt es abwertend. Man spricht von Bedeutungsverschlechterung.")
match("Ordne die Begriffe zu.",
      [["Bedeutungsverschlechterung", "Weib: früher neutral, heute abwertend"],
       ["Bedeutungsverbesserung", "Marschall: früher Pferdeknecht, heute hoher Offiziersrang"],
       ["Bedeutungserweiterung", "Maus: früher nur Tier, heute auch Computergerät"],
       ["Bedeutungsverengung", "Hochzeit: früher jedes hohe Fest, heute nur die Heirat"]],
      "Wörter können ihre Bedeutung auf verschiedene Weise ändern.")
mc("Was ist ein Archaismus?", ["ein veraltetes Wort, z. B. „Base“ für Cousine", "ein neues Modewort", "ein Fremdwort aus dem Lateinischen",
                                "eine Abkürzung"], 0,
   "Archaismen sind Wörter, die man kaum noch benutzt: Oheim (Onkel), Gevatter, Lichtspielhaus.")
mc("In welcher Situation passt Umgangssprache gut?", ["im Gespräch mit Freunden", "in einem Brief an die Schulleitung",
                                                     "in einem Zeitungsbericht", "in einer Inhaltsangabe"], 0,
   "Umgangssprache ist locker und mündlich. In Texten für die Schule verwendet man die Standardsprache.")
multi("Welche Wörter sind Anglizismen?", ["Meeting", "Download", "Fenster", "Smartphone", "Kindergarten"], [0, 1, 3],
      "„Kindergarten“ ist umgekehrt ein deutsches Wort, das ins Englische gewandert ist.")
mc("Welche Aussage über Dialekte stimmt?", ["Dialekte sind regionale Sprachformen mit eigener Aussprache und eigenen Wörtern.",
                                            "Dialekte sind falsches Deutsch.", "Dialekte gibt es nur in Bayern.", "Dialekte haben keine Grammatik."], 0,
   "Dialekte sind vollwertige Sprachformen. In Thüringen spricht man zum Beispiel thüringische Mundarten.")

# ------------------------------------------------------------------ Erzähltexte
BUSTEXT = ("Der Bus war voll, wie jeden Morgen. Jana stand eingeklemmt zwischen Rucksäcken und starrte auf ihr Handy, "
           "obwohl der Akku längst leer war. Neben ihr murmelte ein alter Mann vor sich hin. Er hielt einen Zettel in der Hand "
           "und drehte ihn immer wieder um. An der Haltestelle „Rathaus“ stieg er nicht aus, obwohl er aufgestanden war. "
           "Jana sah den Zettel: eine Adresse, mit zittriger Schrift. Sie hätte gleich aussteigen müssen, die Mathearbeit wartete. "
           "„Da müssen Sie hier raus“, sagte sie. Der Mann schaute sie an, als hätte er sie gerade erst bemerkt. "
           "Die Türen schlossen sich. Jana blieb stehen. Zwei Stationen später stiegen sie zusammen aus.")
topic("epik")
mc("Welche Merkmale passen zu einer Kurzgeschichte?", ["unvermittelter Anfang, offener Schluss, Alltagssituation",
                                                      "Märchenfiguren und Zauberei", "immer ein glückliches Ende mit Moral",
                                                      "viele Kapitel und Hauptfiguren"], 0,
   "Kurzgeschichten beginnen mitten im Geschehen, zeigen einen Ausschnitt aus dem Alltag und enden oft offen.", text=BUSTEXT)
mc("Wie beginnt der Text?", ["unvermittelt, mitten in einer Alltagssituation", "mit „Es war einmal“", "mit einer Vorstellung aller Figuren",
                              "mit einer Moral"], 0,
   "Der erste Satz führt direkt in den vollen Bus. Das ist typisch für Kurzgeschichten.", text=BUSTEXT)
mc("Wer erzählt die Geschichte?", ["ein Er-/Sie-Erzähler, der nah bei Jana ist", "Jana als Ich-Erzählerin", "der alte Mann",
                                   "der Busfahrer"], 0,
   "Der Erzähler spricht von „Jana“ und „sie“. Er weiß, was Jana denkt (die Mathearbeit), also erzählt er aus ihrer Sicht.",
   text=BUSTEXT)
mc("Welcher Konflikt steckt in Janas Entscheidung?", ["Pünktlich zur Mathearbeit oder dem verwirrten Mann helfen",
                                                     "Handy aufladen oder Musik hören", "Bus oder Fahrrad", "Streit mit ihrer Freundin"], 0,
   "Jana hätte aussteigen müssen, bleibt aber, um zu helfen. Ein innerer Konflikt.", text=BUSTEXT)
tf("Der Schluss erzählt genau, wie die Mathearbeit ausging.", False,
   "Falsch. Der Schluss ist offen. Die Leserin muss selbst weiterdenken. Das ist typisch für Kurzgeschichten.", text=BUSTEXT)
mc("Was zeigt das Detail, dass Jana auf ihr Handy starrt, obwohl der Akku leer ist?",
   ["Sie will sich abschotten und niemanden ansehen.", "Sie wartet auf eine Nachricht.", "Ihr Handy ist neu.", "Sie liest ein Buch darauf."], 0,
   "Ein leerer Bildschirm zeigt nichts. Das Starren ist eine Art Schutz vor dem vollen Bus. Solche Details deuten Figuren indirekt.",
   text=BUSTEXT)
mc("Was ist eine Anekdote?", ["eine kurze, oft witzige Erzählung über eine bekannte Person mit einer Pointe",
                              "ein langes Heldengedicht", "ein Zeitungsbericht", "ein Märchen mit Tieren"], 0,
   "Anekdoten zeigen in einer kleinen Begebenheit eine typische Eigenschaft einer Person. Am Ende steht eine Pointe.")
mc("Was ist eine Novelle?", ["eine mittellange Erzählung über eine „unerhörte Begebenheit“ mit einem Wendepunkt",
                             "ein kurzes Gedicht", "ein Sachtext", "ein Theaterstück mit fünf Akten"], 0,
   "Novellen erzählen ein ungewöhnliches Ereignis straff und auf einen Wendepunkt hin. Oft gibt es ein Dingsymbol.")
match("Ordne jeder Erzählform ihr Merkmal zu.",
      [["Ich-Erzähler", "erzählt als Figur selbst mit"], ["Er-/Sie-Erzähler", "erzählt von außen über die Figuren"],
       ["auktorialer Erzähler", "weiß alles und kommentiert"], ["personaler Erzähler", "erzählt aus der Sicht einer Figur"]],
      "Erzähler und Autor sind nicht dasselbe. Der Erzähler ist eine Rolle im Text.")
tf("Der Erzähler einer Geschichte ist immer dieselbe Person wie die Autorin oder der Autor.", False,
   "Falsch. Der Erzähler ist eine erfundene Stimme im Text. Eine Autorin kann zum Beispiel einen alten Mann erzählen lassen.")
order("Bringe die Teile einer typischen Novelle in die Reihenfolge des Aufbaus.",
      ["Ausgangslage", "steigende Handlung", "unerhörte Begebenheit / Wendepunkt", "Lösung oder Katastrophe"],
      "Novellen sind straff gebaut, ähnlich wie ein Drama.")
mc("Was ist eine Pointe?", ["eine überraschende Wendung am Ende", "die Einleitung", "der Titel", "eine Beschreibung der Landschaft"], 0,
   "Die Pointe bringt die Geschichte auf den Punkt, oft mit Witz.")

# ------------------------------------------------------------------ Gedichte und Balladen
HERBST = ("Der Wind fährt durch die Gassen,\n"
          "er pfeift ein altes Lied.\n"
          "Die Bäume, die ihn hassen,\n"
          "verlieren, was er zieht.\n\n"
          "Die Blätter tanzen leise,\n"
          "sie wirbeln, gelb und rot,\n"
          "auf ihre letzte Reise,\n"
          "ein buntes Abendrot.")
topic("lyrik")
mc("Wie viele Strophen hat das Gedicht?", ["2", "8", "4", "1"], 0,
   "Eine Strophe ist ein Abschnitt aus mehreren Versen. Hier: zwei Strophen mit je vier Versen.", text=HERBST)
mc("Welches Reimschema hat die erste Strophe?", ["Kreuzreim (abab)", "Paarreim (aabb)", "umarmender Reim (abba)", "kein Reim"], 0,
   "Gassen – hassen (a), Lied – zieht (b). Die Reime wechseln sich ab: abab.", text=HERBST)
mc("Welches Stilmittel steht in „er pfeift ein altes Lied“?", ["Personifikation", "Vergleich", "Alliteration", "Hyperbel"], 0,
   "Der Wind pfeift wie ein Mensch. Etwas Unbelebtes bekommt menschliche Eigenschaften.", text=HERBST)
mc("Welche Stimmung hat das Gedicht am ehesten?", ["herbstlich, etwas wehmütig", "fröhlich und ausgelassen", "wütend",
                                                   "spannend wie ein Krimi"], 0,
   "„letzte Reise“ und „Abendrot“ zeigen Abschied und Vergänglichkeit, aber die Farben machen es auch schön.", text=HERBST)
match("Ordne jedem Reimschema sein Muster zu.",
      [["Paarreim", "aabb"], ["Kreuzreim", "abab"], ["umarmender Reim", "abba"], ["Schweifreim", "aabccb"]],
      "Gleiche Buchstaben stehen für Verse, die sich reimen.")
match("Ordne die Begriffe zu.",
      [["Vers", "eine Zeile im Gedicht"], ["Strophe", "ein Abschnitt aus mehreren Versen"], ["lyrisches Ich", "die Stimme, die im Gedicht spricht"],
       ["Metrum", "das Versmaß, der Wechsel von betonten und unbetonten Silben"]],
      "Mit diesen Fachbegriffen beschreibst du Gedichte genau.")
mc("Welches Versmaß hat „Die BLÄTter TANzen LEIse“? (Großbuchstaben = betont)", ["Jambus (unbetont – betont)", "Trochäus (betont – unbetont)",
                                                                                   "Daktylus (betont – unbetont – unbetont)", "gar keins"], 0,
   "di-DA di-DA di-DA-di: Auf eine unbetonte folgt eine betonte Silbe. Das ist ein Jambus.", text=HERBST)
mc("Was ist eine Ballade?", ["ein Gedicht, das eine spannende Geschichte erzählt, oft mit wörtlicher Rede",
                             "ein kurzes Liebesgedicht ohne Handlung", "ein Sachtext in Versen", "ein Lied ohne Text"], 0,
   "Balladen verbinden Lyrik (Verse, Reime), Epik (Handlung, Erzähler) und Dramatik (Dialoge, Spannung).")
multi("Welche Merkmale hat eine Ballade?", ["Strophen und Verse", "eine Handlung mit Spannung", "oft wörtliche Rede", "immer ein lustiges Ende"],
      [0, 1, 2], "Viele Balladen enden tragisch, zum Beispiel naturmagische oder Heldenballaden.")
tf("Das lyrische Ich ist immer der Dichter oder die Dichterin selbst.", False,
   "Falsch. Das lyrische Ich ist eine Sprecherrolle. Man darf es nicht einfach mit der Person gleichsetzen, die das Gedicht geschrieben hat.")
mc("Was ist ein Enjambement (Zeilensprung)?", ["Ein Satz geht über das Versende hinaus in den nächsten Vers.",
                                               "Ein Vers wird zweimal wiederholt.", "Zwei Strophen reimen sich.",
                                               "Ein Gedicht hat keinen Titel."], 0,
   "Beispiel: „Die Bäume, die ihn hassen, / verlieren, was er zieht.“ Der Satz läuft über das Versende weiter.", text=HERBST)
mc("Was bedeutet „ein buntes Abendrot“ hier am ehesten?", ["Die fallenden Blätter leuchten wie der Himmel bei Sonnenuntergang.",
                                                          "Es ist wirklich Abend.", "Es wird gleich regnen.", "Die Bäume brennen."], 0,
   "Das ist ein sprachliches Bild (Metapher): Die bunten Blätter werden mit dem Abendrot gleichgesetzt. Auch „Abend“ passt zum Ende.",
   text=HERBST)

# ------------------------------------------------------------------ Stilmittel
topic("stilmittel")
match("Ordne jedem Beispiel sein Stilmittel zu.",
      [["Er ist stark wie ein Bär.", "Vergleich"], ["Sie hat ein Herz aus Gold.", "Metapher"], ["Die Sonne lacht.", "Personifikation"],
       ["Ich habe dir das schon tausendmal gesagt!", "Hyperbel (Übertreibung)"], ["Milch macht müde Männer munter.", "Alliteration"]],
      "Stilmittel machen Texte anschaulich und wirkungsvoll.")
mc("Woran erkennst du einen Vergleich?", ["an Vergleichswörtern wie „wie“ oder „als ob“", "an einer Frage", "an einem Ausrufezeichen",
                                         "an einer Wiederholung"], 0,
   "Ein Vergleich verbindet zwei Bereiche mit „wie“: „schnell wie der Wind“. Die Metapher lässt das „wie“ weg.")
mc("Welches Stilmittel ist „Ist das nicht wunderbar?“, wenn keine Antwort erwartet wird?", ["rhetorische Frage", "Metapher", "Klimax",
                                                                                            "Alliteration"], 0,
   "Eine rhetorische Frage ist eigentlich eine Aussage. Die Antwort ist klar.")
mc("Welches Stilmittel steht in „Er kam, sah und siegte.“?", ["Klimax (Steigerung) in drei Schritten", "Personifikation", "Vergleich",
                                                            "Ironie"], 0,
   "Drei Glieder steigern sich bis zum Höhepunkt. Das berühmte Zitat wird Julius Caesar zugeschrieben.")
mc("Welches Stilmittel ist „Na toll, jetzt regnet es auch noch!“?", ["Ironie", "Vergleich", "Alliteration", "Anapher"], 0,
   "Bei der Ironie meint man das Gegenteil von dem, was man sagt.")
mc("Was ist eine Anapher?", ["Mehrere Verse oder Sätze beginnen mit demselben Wort.", "eine Übertreibung", "ein Gegenwort",
                             "ein Reim am Versende"], 0,
   "Beispiel: „Wer kämpft, kann verlieren. Wer nicht kämpft, hat schon verloren.“")
mc("Welches Stilmittel steht in „Die Zeit rennt.“?", ["Personifikation", "Vergleich", "Hyperbel", "Anapher"], 0,
   "Die Zeit kann nicht wirklich rennen. Sie bekommt eine menschliche Tätigkeit.")
mc("Was ist eine Metapher?", ["ein bildhafter Ausdruck ohne „wie“, z. B. „Fuchs“ für einen schlauen Menschen",
                              "ein Wort mit gleicher Bedeutung", "eine wörtliche Rede", "eine Frage mit Antwort"], 0,
   "Bei der Metapher wird ein Wort in übertragener Bedeutung gebraucht. Es gibt eine Gemeinsamkeit (schlau wie ein Fuchs).")
mc("Welches Stilmittel ist „Ein Meer von Tränen“?", ["Metapher und Hyperbel", "Alliteration", "rhetorische Frage", "Anapher"], 0,
   "Niemand weint ein ganzes Meer. Das Bild übertreibt und ist übertragen gemeint.")
tf("Ein Stilmittel zu benennen reicht in einer Gedichtanalyse. Die Wirkung muss man nicht erklären.", False,
   "Falsch. Wichtig ist immer die Wirkung: Was zeigt das Bild? Welche Stimmung entsteht?")
mc("Welche Wirkung hat die Alliteration in „Mit Kind und Kegel“?", ["Sie macht die Wendung klangvoll und einprägsam.",
                                                                   "Sie macht den Satz traurig.", "Sie zeigt eine Frage an.",
                                                                   "Sie hat keine Wirkung."], 0,
   "Gleiche Anlaute klingen gut und bleiben im Gedächtnis. Darum nutzen auch Werbung und Sprichwörter Alliterationen.")
mc("Was ist ein Euphemismus?", ["eine beschönigende Umschreibung, z. B. „von uns gegangen“ für „gestorben“",
                                "eine starke Übertreibung", "ein Fremdwort", "ein Wort mit zwei Bedeutungen"], 0,
   "Euphemismen machen Unangenehmes weicher. In der Werbung und Politik verschleiern sie manchmal etwas.")

# ------------------------------------------------------------------ Sachtexte, Zeitung und Medien
BIBER = ("Biber zurück an der Ilm\n\n"
         "Weimar. Nach mehr als hundert Jahren leben wieder Biber an der Ilm. Das bestätigte am Montag die Naturschutzbehörde. "
         "Spaziergänger hatten zuerst angenagte Baumstämme am Ufer entdeckt. Inzwischen haben Fachleute mindestens zwei Tiere beobachtet. "
         "Biber standen früher kurz vor dem Aussterben, weil sie wegen ihres Fells gejagt wurden. Heute sind sie streng geschützt. "
         "Nicht alle freuen sich: Ein Landwirt befürchtet, dass Dämme seine Wiesen überfluten könnten. "
         "Die Behörde will mit ihm über Lösungen sprechen.")
topic("sachtexte")
mc("Um welche Textsorte handelt es sich?", ["Bericht (Zeitungsmeldung)", "Kommentar", "Kurzgeschichte", "Gedicht"], 0,
   "Der Text informiert sachlich über ein Ereignis, nennt Ort und Quelle und bewertet nicht. Das ist typisch für einen Bericht.",
   text=BIBER)
multi("Welche W-Fragen beantwortet der erste Absatz?", ["Was?", "Wo?", "Wann?", "Wer?"], [0, 1, 2, 3],
      "Was: Biber sind zurück. Wo: an der Ilm bei Weimar. Wann: bestätigt am Montag. Wer: Naturschutzbehörde, Spaziergänger, Fachleute.",
      text=BIBER)
mc("Warum waren Biber früher fast ausgestorben?", ["Sie wurden wegen ihres Fells gejagt.", "Die Flüsse waren zugefroren.",
                                                  "Es gab keine Bäume mehr.", "Landwirte haben sie vertrieben."], 0,
   "Das steht direkt im Text: „weil sie wegen ihres Fells gejagt wurden“.", text=BIBER)
tf("Der Text sagt, dass der Landwirt im Unrecht ist.", False,
   "Falsch. Ein Bericht bewertet nicht. Er nennt nur die Sorge des Landwirts und den Plan der Behörde.", text=BIBER)
match("Ordne jede journalistische Textsorte ihrem Merkmal zu.",
      [["Nachricht", "kurz, sachlich, das Wichtigste zuerst"], ["Reportage", "anschaulich, mit Eindrücken vom Ort"],
       ["Kommentar", "Meinung einer Journalistin oder eines Journalisten"], ["Interview", "Fragen und Antworten"]],
      "Informierende Texte trennen Tatsachen und Meinung. Ein Kommentar ist als Meinung gekennzeichnet.")
mc("Wie ist eine Nachricht aufgebaut?", ["Das Wichtigste steht am Anfang, Einzelheiten folgen danach.",
                                         "Die Spannung steigt bis zum Schluss.", "Sie beginnt mit einer Meinung.", "Sie hat keinen Aufbau."], 0,
   "Man nennt das die umgekehrte Pyramide: Auch wer nur den Anfang liest, weiß das Wichtigste.")
mc("Welche Aussage ist eine Meinung und keine Tatsache?", ["Biber sind die schönsten Tiere Thüringens.", "Biber sind Nagetiere.",
                                                           "Biber bauen Dämme.", "Biber stehen unter Schutz."], 0,
   "„die schönsten“ ist eine Bewertung. Tatsachen kann man überprüfen.")
mc("Was ist eine kontinuierliche Textform?", ["ein Fließtext aus Sätzen und Absätzen", "eine Tabelle", "ein Diagramm", "eine Landkarte"], 0,
   "Tabellen, Diagramme und Grafiken nennt man diskontinuierliche Texte. Man liest sie nicht von vorn nach hinten.")
mc("Woran erkennst du eine verlässliche Internetquelle eher?", ["Impressum, Autor, Datum und Belege sind angegeben.",
                                                               "Sie hat viele bunte Bilder.", "Sie steht als erstes Suchergebnis.",
                                                               "Sie benutzt viele Ausrufezeichen."], 0,
   "Prüfe immer: Wer hat das geschrieben? Wann? Mit welchen Belegen? Vergleiche mit einer zweiten Quelle.")
multi("Welche Mittel sind typisch für Werbung?", ["Superlative wie „das Beste“", "Alliterationen und Reime", "Bilder glücklicher Menschen",
                                                  "neutrale Tabellen mit Nachteilen"], [0, 1, 2],
      "Werbung will überzeugen und zum Kauf bringen. Nachteile verschweigt sie meistens.")
mc("Was ist die Aufgabe einer Überschrift in der Zeitung?", ["Sie macht neugierig und sagt kurz, worum es geht.",
                                                             "Sie nennt den Namen der Zeitung.", "Sie erzählt das Ende.",
                                                             "Sie ist nur Schmuck."], 0,
   "Überschrift und Vorspann (Lead) sollen schnell informieren und zum Weiterlesen bringen.")
tf("Ein Bericht steht meist im Präteritum.", True,
   "Richtig. Berichte erzählen Vergangenes sachlich, meist im Präteritum. Zeitungsmeldungen nutzen auch das Perfekt und das Präsens.")

# ------------------------------------------------------------------ Schreiben
topic("schreiben")
mc("In welcher Zeitform schreibt man eine Inhaltsangabe?", ["Präsens", "Präteritum", "Futur I", "Plusquamperfekt"], 0,
   "Die Inhaltsangabe steht im Präsens. Vorzeitiges steht im Perfekt.")
multi("Was gehört in die Einleitung einer Inhaltsangabe?", ["Titel", "Autorin oder Autor", "Textsorte", "das Kernthema in einem Satz",
                                                          "wörtliche Zitate der Figuren"], [0, 1, 2, 3],
      "Die Einleitung nennt Titel, Autor, Textsorte (oft Erscheinungsjahr) und das Thema. Wörtliche Rede gehört nicht in die Inhaltsangabe.")
tf("In einer Inhaltsangabe darf wörtliche Rede stehen.", False,
   "Falsch. Wörtliche Rede wird in indirekte Rede umgewandelt oder zusammengefasst: Er sagt, er komme gleich.")
mc("Wie gibst du „Ich habe keine Zeit!“, ruft Tom. in einer Inhaltsangabe wieder?", ["Tom ruft, er habe keine Zeit.",
                                                                                   "Tom ruft: „Ich habe keine Zeit!“", "Ich habe keine Zeit, ruft Tom.",
                                                                                   "Tom rief, ich habe keine Zeit."], 0,
   "Indirekte Rede mit Konjunktiv I und im Präsens.")
mc("Was gehört nicht in einen Bericht?", ["persönliche Gefühle und Ausschmückungen", "Ort und Zeit", "die Reihenfolge der Ereignisse",
                                          "die Beteiligten"], 0,
   "Ein Bericht ist sachlich und genau. Er beantwortet die W-Fragen.")
order("Bringe die Teile einer Erörterung in die richtige Reihenfolge.",
      ["Einleitung mit Hinführung zum Thema", "Argumente der einen Seite", "Argumente der anderen Seite", "Schluss mit eigener Meinung"],
      "So ist eine dialektische (Pro-und-Kontra-)Erörterung aufgebaut. Das stärkste Argument steht am Ende des jeweiligen Teils.")
match("Ordne die Teile eines Arguments zu.",
      [["Behauptung", "Handys sollten in der Pause erlaubt sein."], ["Begründung", "denn Schüler lernen so, verantwortungsvoll damit umzugehen."],
       ["Beispiel", "In unserer Partnerschule klappt das seit einem Jahr gut."]],
      "Ein vollständiges Argument hat Behauptung, Begründung und Beleg oder Beispiel.")
mc("Welches Wort passt, um ein Gegenargument einzuleiten?", ["Andererseits", "Außerdem", "Zudem", "Darüber hinaus"], 0,
   "„andererseits“, „dagegen“, „jedoch“ leiten die Gegenseite ein. „außerdem“ und „zudem“ reihen gleichartige Argumente.")
mc("Was ist ein sachlicher Brief an die Schulleitung?", ["ein formeller Brief mit Anrede, Anliegen, Begründung und Grußformel",
                                                         "eine kurze Chatnachricht", "ein Gedicht", "eine Inhaltsangabe"], 0,
   "Anrede: „Sehr geehrte Frau …“, Gruß: „Mit freundlichen Grüßen“. Die Höflichkeitsform „Sie“ wird großgeschrieben.")
free("Schreibe eine Einleitung für eine Inhaltsangabe des Textes über Jana im Bus. Die Geschichte heißt „Zwei Stationen“. "
     "Denk dir einen Autor aus.",
     "In der Kurzgeschichte „Zwei Stationen“ von Ina Beispiel geht es um ein Mädchen, das auf dem Schulweg einem verwirrten "
     "alten Mann hilft und dafür in Kauf nimmt, zu spät zur Mathearbeit zu kommen.",
     ["Titel, Autor und Textsorte sind genannt.", "Das Thema steht in einem Satz.", "Der Satz steht im Präsens.",
      "Keine Einzelheiten und keine wörtliche Rede."], text=BUSTEXT)
free("Schreibe ein vollständiges Argument (Behauptung, Begründung, Beispiel) zur Frage: Sollte es an Schulen mehr Sportstunden geben?",
     "Mehr Sportstunden wären gut, denn Bewegung hilft, sich danach besser zu konzentrieren. Viele merken das zum Beispiel nach der "
     "Hofpause: Wer sich bewegt hat, kann im Unterricht wieder besser zuhören.",
     ["Eine klare Behauptung (These).", "Eine Begründung, z. B. mit „denn“ oder „weil“.", "Ein passendes Beispiel oder ein Beleg.",
      "Sachliche Sprache, ganze Sätze."])
free("Fasse den Zeitungstext über die Biber in zwei bis drei Sätzen zusammen.",
     "In Weimar leben nach über hundert Jahren wieder Biber an der Ilm. Die Tiere waren früher wegen ihres Fells fast ausgerottet und "
     "sind heute geschützt. Ein Landwirt fürchtet Überschwemmungen, deshalb will die Behörde mit ihm sprechen.",
     ["Die wichtigsten W-Fragen sind beantwortet.", "Eigene Worte, keine abgeschriebenen Sätze.", "Präsens oder Perfekt, sachlich.",
      "Höchstens drei Sätze."], text=BIBER)

# ------------------------------------------------------------------ Texte lesen und verstehen
FUND = ("Als Ben den Geldbeutel unter der Parkbank fand, sah er sich zuerst um. Niemand. Er öffnete ihn: zwanzig Euro, eine Busfahrkarte "
        "und ein Foto von einem kleinen Hund. Zwanzig Euro, das waren drei Kinobesuche. Ben steckte den Geldbeutel in die Jackentasche "
        "und ging los, erst langsam, dann schneller. Vor dem Fundbüro blieb er stehen. Er dachte an den Hund auf dem Foto, an jemanden, "
        "der jetzt vielleicht weinte. Dann drückte er die Tür auf.")
topic("textverstehen")
mc("Wo findet Ben den Geldbeutel?", ["unter einer Parkbank", "im Bus", "vor dem Fundbüro", "in seiner Jacke"], 0,
   "Das steht im ersten Satz. Bei solchen Fragen hilft genaues Lesen.", text=FUND)
multi("Was ist im Geldbeutel?", ["zwanzig Euro", "eine Busfahrkarte", "ein Foto von einem Hund", "ein Ausweis"], [0, 1, 2],
      "Ein Ausweis wird nicht genannt. Antworte nur mit dem, was im Text steht.", text=FUND)
mc("Warum sieht sich Ben zuerst um?", ["Er prüft, ob ihn jemand beobachtet.", "Er sucht seinen Hund.", "Er hat Angst vor dem Wetter.",
                                       "Er wartet auf den Bus."], 0,
   "Das steht nicht wörtlich da. Man schließt es aus der Situation. Das nennt man Lesen zwischen den Zeilen.", text=FUND)
mc("Was zeigt der Satz „Zwanzig Euro, das waren drei Kinobesuche.“?", ["Ben ist in Versuchung, das Geld zu behalten.",
                                                                       "Ben geht gern ins Kino mit dem Hund.", "Kino ist teuer.",
                                                                       "Ben hat schon drei Filme gesehen."], 0,
   "Der Satz zeigt Bens Gedanken. Er rechnet aus, was er sich kaufen könnte.", text=FUND)
mc("Was bedeutet „erst langsam, dann schneller“?", ["Ben wird entschlossener.", "Ben hat es eilig, weil es regnet.", "Ben verläuft sich.",
                                                   "Ben ist müde."], 0,
   "Die Bewegung zeigt, wie sich Bens Entscheidung festigt. Gefühle werden hier über Handlungen gezeigt.", text=FUND)
mc("Was gibt den Ausschlag für Bens Entscheidung?", ["Er denkt an die Person, die den Geldbeutel verloren hat.", "Ein Polizist sieht ihn.",
                                                     "Das Geld ist zu wenig.", "Seine Mutter ruft an."], 0,
   "Das Foto vom Hund macht den Besitzer für Ben zu einem echten Menschen.", text=FUND)
tf("Am Ende gibt Ben den Geldbeutel ab.", True,
   "Richtig. Das steht nicht direkt da, aber „Dann drückte er die Tür auf“ vor dem Fundbüro zeigt es.", text=FUND)
mc("Welche Überschrift passt am besten?", ["Die Entscheidung", "Ein Hund im Park", "Drei Kinobesuche", "Der Bus kommt"], 0,
   "Im Mittelpunkt steht Bens innerer Kampf und seine Entscheidung.", text=FUND)
order("Bringe die Ereignisse in die Reihenfolge des Textes.",
      ["Ben findet den Geldbeutel.", "Er schaut hinein.", "Er steckt ihn ein und geht los.", "Er bleibt vor dem Fundbüro stehen.",
       "Er öffnet die Tür."], "Die Handlung wird in zeitlicher Reihenfolge erzählt.", text=FUND)
mc("Welche Lesestrategie hilft, einen schwierigen Sachtext zu verstehen?", ["Schlüsselwörter markieren und Absätze mit Überschriften versehen",
                                                                            "nur die erste Zeile lesen", "möglichst schnell lesen",
                                                                            "unbekannte Wörter überspringen und nie nachschlagen"], 0,
   "Die Fünf-Schritt-Lesemethode: Überfliegen, Fragen stellen, gründlich lesen und markieren, Abschnitte zusammenfassen, wiederholen.")
mc("Was bedeutet „Lesen zwischen den Zeilen“?", ["Dinge verstehen, die der Text nicht direkt ausspricht",
                                                  "nur jede zweite Zeile lesen", "laut lesen", "die Zeilen zählen"], 0,
   "Man zieht Schlüsse aus Andeutungen, Handlungen und Details.")
mc("Welche Frage prüft das Textverständnis am besten?", ["Warum handelt die Figur so?", "Wie viele Wörter hat der Text?",
                                                         "Welche Schriftart hat der Text?", "Auf welcher Seite steht er?"], 0,
   "Warum-Fragen verlangen, dass du Zusammenhänge verstehst.")


def more(tid):
    """Setzt ein Thema fort, die Nummern laufen weiter (alte Kennungen bleiben gleich)."""
    cur["topic"], cur["n"] = tid, sum(t["topic"] == tid for t in T)


# ================================================================== Erweiterung 0.1.9: mindestens 24 Aufgaben je Thema

# ------------------------------------------------------------------ Wortarten (+12)
more("wortarten")
mc("Welche Wortart ist „dort“ in „Dort steht mein Fahrrad.“?", ["Adverb", "Präposition", "Pronomen", "Adjektiv"], 0,
   "„dort“ gibt den Ort an und ist unveränderlich. Es ist ein Adverb (Umstandswort).")
mc("Welche Wortart ist „diesen“ in „Ich nehme diesen hier.“?", ["Pronomen (Demonstrativpronomen)", "Artikel", "Adjektiv", "Adverb"], 0,
   "„diesen“ steht hier für ein Nomen und zeigt auf etwas Bestimmtes. Es ist ein Demonstrativpronomen (hinweisendes Fürwort).")
multi("Welche Wörter sind Verben?", ["rennen", "dachte", "gelacht", "schnell", "Freude"], [0, 1, 2],
      "„rennen“ (Infinitiv), „dachte“ (Präteritum) und „gelacht“ (Partizip II) sind Verbformen. „schnell“ ist ein Adjektiv, „Freude“ ein Nomen.")
mc("In welchem Fall steht „des Hauses“ in „Das Dach des Hauses ist rot.“?", ["Genitiv", "Dativ", "Akkusativ", "Nominativ"], 0,
   "Frage: Wessen Dach? Des Hauses. Wessen-Fall = Genitiv.")
mc("In welchem Fall steht „den Ball“ in „Mia wirft den Ball.“?", ["Akkusativ", "Dativ", "Genitiv", "Nominativ"], 0,
   "Frage: Wen oder was wirft Mia? Den Ball. Wen-Fall = Akkusativ.")
match("Ordne jedes Adjektiv seiner Steigerungsstufe zu.",
      [["groß", "Positiv"], ["größer", "Komparativ"], ["am größten", "Superlativ"]],
      "Positiv = Grundform, Komparativ = erste Steigerung (mit -er), Superlativ = höchste Stufe (am …sten).")
tf("Nomen erkennt man daran, dass man einen Artikel davorsetzen kann.", True,
   "Richtig. Die Artikelprobe hilft: der Tisch, die Freude, das Laufen. Nomen schreibt man groß.")
mc("Welche Wortart ist „neben“ in „Ich sitze neben dir.“?", ["Präposition", "Adverb", "Konjunktion", "Adjektiv"], 0,
   "„neben“ zeigt eine Lage an und steht vor einem Nomen oder Pronomen. Präpositionen bestimmen den Fall: neben dir (Dativ).")
mc("Wie heißt der Komparativ von „viel“?", ["mehr", "vieler", "am meisten", "mehrer"], 0,
   "viel – mehr – am meisten. „viel“ wird unregelmäßig gesteigert.")
multi("Welche Wörter sind Konjunktionen?", ["und", "aber", "obwohl", "unter", "heute"], [0, 1, 2],
      "„und“, „aber“ und „obwohl“ verbinden Wörter oder Sätze. „unter“ ist eine Präposition, „heute“ ein Adverb.")
cloze("Ergänze den richtigen Artikel: Wir gehen mit ___ Hund spazieren. Ohne ___ Hund gehen wir nicht.", [["dem"], ["den"]],
      "„mit“ verlangt den Dativ (mit dem Hund), „ohne“ den Akkusativ (ohne den Hund).", exact=True)
mc("Welches Wort ist ein Numerale (Zahlwort)?", ["drei", "die", "dreist", "dreht"], 0,
   "Zahlwörter geben eine Menge oder Reihenfolge an: drei, der dritte, beide, viele.")

# ------------------------------------------------------------------ Zeitformen (+12)
more("zeitformen")
spell("Bilde das Präteritum (3. Person Singular) von „schwimmen“: sie …", ["schwamm"],
      "schwimmen – schwamm – geschwommen. Im Präteritum mit doppeltem m.")
spell("Bilde das Partizip II von „denken“.", ["gedacht"], "denken – dachte – gedacht. Ein unregelmäßiges Verb.")
spell("Bilde das Präteritum (3. Person Singular) von „essen“: er …", ["aß"], "essen – aß – gegessen. Im Präteritum mit ß, weil das a lang ist.")
mc("Welcher Satz steht im Plusquamperfekt?", ["Sie war schon gegangen.", "Sie ist gegangen.", "Sie ging.", "Sie wird gehen."], 0,
   "Plusquamperfekt: Präteritum von haben oder sein + Partizip II (war gegangen, hatte gesehen).")
mc("Welcher Satz steht im Präteritum?", ["Wir spielten im Hof.", "Wir haben im Hof gespielt.", "Wir spielen im Hof.", "Wir werden im Hof spielen."], 0,
   "Präteritum: eine Verbform ohne Hilfsverb (spielten). Das Perfekt braucht ein Hilfsverb (haben gespielt).")
match("Ordne dem Satz das richtige Hilfsverb im Perfekt zu.",
      [["Ich ___ nach Hause gelaufen.", "bin"], ["Ich ___ einen Kuchen gebacken.", "habe"]],
      "Verben der Bewegung und Zustandsveränderung bilden das Perfekt meist mit „sein“ (bin gelaufen), die meisten anderen mit „haben“.")
cloze("Perfekt: Gestern ___ wir ins Kino gegangen.", [["sind"]],
      "„gehen“ ist ein Verb der Bewegung. Es bildet das Perfekt mit „sein“: wir sind gegangen.", exact=True)
mc("In welcher Zeitform steht „Morgen fahre ich zu Oma.“, obwohl es um die Zukunft geht?", ["Präsens", "Futur I", "Präteritum", "Perfekt"], 0,
   "Steht eine Zeitangabe wie „morgen“ dabei, kann das Präsens Zukünftiges ausdrücken.")
tf("Das Partizip II von „spielen“ heißt „gespielt“.", True,
   "Richtig. „spielen“ ist ein schwaches Verb: spielen – spielte – gespielt.")
spell("Bilde den Imperativ von „helfen“ für eine Person: … mir bitte!", ["Hilf"],
      "helfen – hilf! Bei e/i-Wechsel steht auch im Imperativ das i.")
mc("Welche Leitformen hat „fliegen“?", ["fliegen – flog – geflogen", "fliegen – fliegte – gefliegt", "fliegen – flug – geflugen",
                                       "fliegen – flog – geflogt"], 0,
   "fliegen ist ein starkes Verb: Der Stammvokal wechselt (ie – o – o), das Partizip endet auf -en.")
mc("Welcher Satz steht im Futur I?", ["Ich werde dich anrufen.", "Ich habe dich angerufen.", "Ich rief dich an.", "Ich werde dich angerufen haben."], 0,
   "Futur I: werden + Infinitiv. „werde angerufen haben“ ist Futur II.")

# ------------------------------------------------------------------ Aktiv und Passiv (+14)
more("aktiv_passiv")
mc("Wie lautet „Der Hausmeister schließt die Tür ab.“ im Passiv?", ["Die Tür wird vom Hausmeister abgeschlossen.",
   "Die Tür ist vom Hausmeister abschließen.", "Der Hausmeister wird die Tür abschließen.", "Die Tür schließt ab."], 0,
   "Das Akkusativobjekt „die Tür“ wird Subjekt. Passiv Präsens: wird + Partizip II.")
mc("Welcher Satz steht im Aktiv?", ["Die Feuerwehr löscht den Brand.", "Der Brand wird gelöscht.", "Der Brand wurde von der Feuerwehr gelöscht.",
                                      "Der Brand ist gelöscht worden."], 0,
   "Im Aktiv ist der Handelnde (die Feuerwehr) das Subjekt.")
cloze("Passiv Futur I: Das Ergebnis wird morgen bekannt gegeben ___.", [["werden"]],
      "Passiv Futur I: wird + Partizip II + werden.", exact=True)
mc("In welcher Zeitform steht „Das Haus war renoviert worden.“?", ["Passiv Plusquamperfekt", "Passiv Präteritum", "Passiv Perfekt", "Aktiv Präteritum"], 0,
   "war + Partizip II + worden = Passiv Plusquamperfekt.")
mc("In welcher Zeitform steht „Die Straße ist gesperrt worden.“?", ["Passiv Perfekt", "Passiv Präsens", "Zustandspassiv", "Aktiv Perfekt"], 0,
   "ist + Partizip II + worden = Vorgangspassiv im Perfekt.")
mc("Wie lautet „Der Brief wurde von Anna geschrieben.“ im Aktiv?", ["Anna schrieb den Brief.", "Anna schreibt den Brief.",
   "Anna hat den Brief geschrieben worden.", "Der Brief schrieb Anna."], 0,
   "Passiv Präteritum (wurde geschrieben) wird zu Aktiv Präteritum (schrieb). Der Handelnde (Anna) wird wieder Subjekt.")
tf("Beim Umformen vom Aktiv ins Passiv ändert sich die Zeitform.", False,
   "Falsch. Die Zeitform bleibt gleich: Aktiv Perfekt wird Passiv Perfekt.")
mc("Warum steht in Bastelanleitungen und Rezepten oft das Passiv?", ["Wichtig ist, was getan wird, nicht wer es tut.",
   "Weil das Passiv kürzer ist.", "Weil man Rezepte in der Vergangenheit schreibt.", "Weil das Aktiv unhöflich ist."], 0,
   "„Die Eier werden verrührt.“ Der Handelnde ist unwichtig, im Mittelpunkt steht der Vorgang.")
mc("Was ist der Unterschied zwischen „Die Tür wird geöffnet.“ und „Die Tür ist geöffnet.“?",
   ["Das erste beschreibt einen Vorgang, das zweite einen Zustand.", "Es gibt keinen Unterschied.",
    "Das erste steht im Aktiv.", "Das zweite steht in der Zukunft."], 0,
   "werden + Partizip II = Vorgangspassiv (es passiert gerade). sein + Partizip II = Zustandspassiv (Ergebnis).")
short("Setze ins Passiv Präteritum: „Der Wind riss das Zelt um.“ → Das Zelt … vom Wind umgerissen.",
      ["wurde"], "Passiv Präteritum: wurde + Partizip II. Das Zelt wurde vom Wind umgerissen.")
match("Ordne jedem Passivsatz seine Zeitform zu.",
      [["Das Auto wird repariert.", "Präsens"], ["Das Auto wurde repariert.", "Präteritum"],
       ["Das Auto ist repariert worden.", "Perfekt"], ["Das Auto wird repariert werden.", "Futur I"]],
      "Die Zeitform erkennt man an der Form von „werden“: wird, wurde, ist … worden, wird … werden.")
mc("Welcher Satz kann nicht ins Passiv gesetzt werden?", ["Ich bekomme einen Brief.", "Ich schreibe einen Brief.",
   "Ich lese einen Brief.", "Ich öffne einen Brief."], 0,
   "„bekommen“ bildet kein Passiv, auch wenn ein Akkusativobjekt dabei ist. Die anderen Sätze gehen: Der Brief wird geschrieben, gelesen, geöffnet.")
tf("Im Passivsatz kann man den Handelnden mit „von“ oder „durch“ nennen.", True,
   "Richtig: Das Bild wurde von Mia gemalt. Die Stadt wurde durch ein Erdbeben zerstört.")
mc("Welcher Satz ist ein unpersönliches Passiv ohne Subjekt?", ["Hier wird nicht geraucht.", "Das Fenster wird geputzt.",
   "Die Kinder werden abgeholt.", "Der Kuchen wurde gegessen."], 0,
   "„Hier wird nicht geraucht.“ hat kein Subjekt. So etwas geht auch bei Verben ohne Akkusativobjekt.")

# ------------------------------------------------------------------ Konjunktiv (+13)
more("konjunktiv")
short("Bilde den Konjunktiv I von „haben“ in der 3. Person Singular: Sie sagt, sie … keine Zeit.", ["habe"],
      "Konjunktiv I: sie habe. In der indirekten Rede zeigt er, dass man wiedergibt, was jemand gesagt hat.")
short("Bilde den Konjunktiv II von „sein“: Wenn ich doch reich …!", ["wäre"],
      "sein – war – wäre. Den Konjunktiv II bildet man oft aus dem Präteritum mit Umlaut.")
short("Bilde den Konjunktiv II von „haben“: Ich … gern einen Hund.", ["hätte"], "haben – hatte – hätte.")
mc("Wie lautet die indirekte Rede? Tim sagt: „Ich komme morgen.“", ["Tim sagt, er komme morgen.", "Tim sagt, ich komme morgen.",
   "Tim sagt, er kommt gestern.", "Tim sagt, er käme gestern."], 0,
   "In der indirekten Rede ändert sich das Pronomen (ich → er), das Verb steht im Konjunktiv I (komme).")
mc("Wie lautet die indirekte Rede? Die Kinder sagen: „Wir haben Hunger.“", ["Die Kinder sagen, sie hätten Hunger.",
   "Die Kinder sagen, sie haben Hunger.", "Die Kinder sagen, wir hätten Hunger.", "Die Kinder sagen, sie habe Hunger."], 0,
   "Konjunktiv I „sie haben“ sieht aus wie der Indikativ. Dann nimmt man den Konjunktiv II: sie hätten.")
mc("Wie gibst du einen Befehl in indirekter Rede wieder? Mama sagt: „Räum dein Zimmer auf!“",
   ["Mama sagt, ich solle mein Zimmer aufräumen.", "Mama sagt, räum dein Zimmer auf.",
    "Mama sagt, ich räume mein Zimmer auf.", "Mama sagt, ich hätte mein Zimmer aufgeräumt."], 0,
   "Aufforderungen gibt man in der indirekten Rede mit „sollen“ (oder „mögen“) im Konjunktiv wieder.")
tf("Zeitungen nutzen den Konjunktiv I, um zu zeigen, dass sie eine Aussage nur wiedergeben.", True,
   "Richtig. „Der Minister sagte, die Lage sei ernst.“ So bleibt klar, wer etwas behauptet.")
mc("Welcher Satz ist ein irrealer Bedingungssatz?", ["Wenn ich Zeit hätte, käme ich mit.", "Wenn ich Zeit habe, komme ich mit.",
   "Weil ich Zeit habe, komme ich mit.", "Ich habe Zeit und komme mit."], 0,
   "Der Konjunktiv II in beiden Teilen zeigt: Die Bedingung ist nicht erfüllt, ich habe keine Zeit.")
mc("Welche Form ist Konjunktiv II von „gehen“?", ["ginge", "gehe", "ging", "gegangen"], 0,
   "gehen – ging – ginge. Heute sagt man oft „würde gehen“.")
mc("Wie lautet die indirekte Rede in der Vergangenheit? Lisa sagt: „Ich war krank.“", ["Lisa sagt, sie sei krank gewesen.",
   "Lisa sagt, sie war krank.", "Lisa sagt, sie wäre krank.", "Lisa sagt, sie sei krank."], 0,
   "Vergangenes gibt man im Konjunktiv I mit „sei“ oder „habe“ + Partizip II wieder: sie sei krank gewesen.")
match("Ordne jeden Satz der Funktion des Konjunktivs zu.",
      [["Er sagt, er sei krank.", "indirekte Rede"], ["Hätte ich nur besser aufgepasst!", "unerfüllbarer Wunsch"],
       ["Könnten Sie mir bitte helfen?", "höfliche Bitte"]],
      "Konjunktiv I dient vor allem der indirekten Rede. Konjunktiv II drückt Wünsche, Unwirkliches und Höflichkeit aus.")
short("Bilde den Konjunktiv I von „können“ in der 3. Person Singular: Er sagt, er … nicht kommen.", ["könne"],
      "können – er könne (Konjunktiv I). Im Indikativ heißt es „er kann“.")
mc("Welches Wort wird in der indirekten Frage ohne Fragewort verwendet? Sie fragt: „Hast du Zeit?“",
   ["ob", "dass", "weil", "wenn"], 0,
   "Ja/Nein-Fragen werden mit „ob“ eingeleitet: Sie fragt, ob ich Zeit habe.")

# ------------------------------------------------------------------ Pronomen (+14)
more("pronomen")
mc("Welches Pronomen ist ein Possessivpronomen?", ["unser", "uns", "wir", "sich"], 0,
   "Possessivpronomen zeigen ein Besitzverhältnis: mein, dein, sein, ihr, unser, euer.")
mc("Welches Pronomen ist ein Relativpronomen? „Der Junge, dem ich geholfen habe, bedankte sich.“", ["dem", "ich", "sich", "der"], 0,
   "„dem“ leitet den Relativsatz ein und bezieht sich auf „der Junge“. „der“ am Satzanfang ist hier ein Artikel.")
cloze("Ergänze das Relativpronomen: Das ist die Frau, ___ ich geholfen habe. Das ist der Mann, ___ Auto kaputt ist.",
      [["der"], ["dessen"]],
      "„helfen“ verlangt den Dativ: der Frau → „der“. Besitz zeigt der Genitiv: dessen Auto.", exact=True)
mc("Welcher Satz enthält ein Interrogativpronomen?", ["Wem gehört die Jacke?", "Die Jacke gehört mir.", "Das ist meine Jacke.",
   "Jemand hat seine Jacke vergessen."], 0,
   "Interrogativpronomen sind Fragewörter, die für ein Nomen stehen: wer, wem, wen, was, welcher.")
multi("Welche Wörter sind Indefinitpronomen?", ["jemand", "niemand", "etwas", "dieser", "mein"], [0, 1, 2],
      "Indefinitpronomen stehen für etwas Unbestimmtes: jemand, niemand, etwas, nichts, man, alle. „dieser“ ist demonstrativ, „mein“ possessiv.")
mc("Welche Art Pronomen ist „euch“ in „Ich sehe euch.“?", ["Personalpronomen", "Possessivpronomen", "Reflexivpronomen", "Relativpronomen"], 0,
   "„euch“ ist das Personalpronomen „ihr“ im Akkusativ.")
tf("„sich“ ist ein Reflexivpronomen.", True,
   "Richtig. Reflexivpronomen beziehen sich auf das Subjekt zurück: Er freut sich.")
cloze("Ergänze das Possessivpronomen: Wir besuchen ___ Großeltern. Habt ihr ___ Hausaufgaben gemacht?",
      [["unsere"], ["eure"]],
      "„wir“ → unser (Mehrzahl: unsere Großeltern). „ihr“ → euer (Mehrzahl: eure Hausaufgaben, ohne e in der Mitte).", exact=True)
mc("Welches Wort ist kein Pronomen?", ["schnell", "welcher", "jeder", "ihr"], 0,
   "„schnell“ ist ein Adjektiv. „welcher“, „jeder“ und „ihr“ sind Pronomen.")
mc("Wofür verwendet man Pronomen in Texten besonders?", ["um Wiederholungen von Nomen zu vermeiden", "um Sätze länger zu machen",
   "nur in Gedichten", "um Verben zu ersetzen"], 0,
   "Pronomen stehen für Nomen. So musst du nicht ständig „Lisa“ schreiben, sondern kannst „sie“ sagen.")
mc("Welches Relativpronomen passt? „Die Kinder, ___ Ball über den Zaun flog, klingelten beim Nachbarn.“",
   ["deren", "die", "denen", "dessen"], 0,
   "Besitz im Plural: deren. Die Kinder, deren Ball über den Zaun flog.")
match("Ordne jedes Pronomen seiner Art zu.",
      [["wir", "Personalpronomen"], ["euer", "Possessivpronomen"], ["jener", "Demonstrativpronomen"], ["wer", "Interrogativpronomen"]],
      "Personal-, Possessiv-, Demonstrativ- und Interrogativpronomen haben verschiedene Aufgaben.")
mc("Worauf bezieht sich „ihn“? „Tom hat einen neuen Rucksack. Er trägt ihn jeden Tag.“", ["auf den Rucksack", "auf Tom",
   "auf den Tag", "auf niemanden"], 0,
   "Tom (er) trägt etwas: den Rucksack (ihn). Pronomen musst du beim Lesen richtig zuordnen.")
tf("„man“ ist ein Indefinitpronomen.", True, "Richtig. „man“ steht für eine unbestimmte Person: Man sagt, es wird regnen.")

# ------------------------------------------------------------------ Satzglieder (+12)
more("satzglieder")
mc("Was ist das Subjekt in „Den Kuchen hat meine Oma gebacken.“?", ["meine Oma", "den Kuchen", "hat gebacken", "gebacken"], 0,
   "Frage: Wer hat den Kuchen gebacken? Meine Oma. Das Subjekt steht im Nominativ, nicht unbedingt am Anfang.")
mc("Welches Satzglied ist „im Garten“ in „Wir spielen im Garten.“?", ["adverbiale Bestimmung des Ortes", "Akkusativobjekt",
   "Subjekt", "Prädikat"], 0, "Frage: Wo spielen wir? Im Garten. Das ist eine Ortsangabe.")
mc("Welches Satzglied ist „seit drei Jahren“ in „Sie spielt seit drei Jahren Geige.“?", ["adverbiale Bestimmung der Zeit",
   "adverbiale Bestimmung des Ortes", "Dativobjekt", "Subjekt"], 0, "Frage: Seit wann? Das ist eine Zeitangabe.")
mc("Welches Satzglied ist „sehr vorsichtig“ in „Er fuhr sehr vorsichtig.“?", ["adverbiale Bestimmung der Art und Weise",
   "adverbiale Bestimmung des Grundes", "Akkusativobjekt", "Prädikat"], 0, "Frage: Wie fuhr er? Das ist die Art und Weise.")
mc("Welches Satzglied ist „auf den Bus“ in „Wir warten auf den Bus.“?", ["Präpositionalobjekt", "adverbiale Bestimmung des Ortes",
   "Akkusativobjekt", "Subjekt"], 0,
   "„warten auf“ gehört fest zusammen. Frage: Worauf warten wir? Das ist ein Präpositionalobjekt.")
multi("Welche Satzglieder hat „Lea schenkt ihrer Freundin ein Buch.“?", ["Subjekt", "Prädikat", "Dativobjekt", "Akkusativobjekt",
      "Genitivobjekt"], [0, 1, 2, 3],
      "Lea (Subjekt) schenkt (Prädikat) ihrer Freundin (Dativobjekt, wem?) ein Buch (Akkusativobjekt, was?).")
mc("Wie viele Satzglieder hat „Morgen fahren wir mit dem Zug nach Erfurt.“?", ["5", "4", "6", "7"], 0,
   "Morgen | fahren | wir | mit dem Zug | nach Erfurt. Die Umstellprobe zeigt: fünf Satzglieder.")
tf("Ein Prädikat kann aus mehreren Teilen bestehen, zum Beispiel „hat … gelesen“.", True,
   "Richtig. Bei zusammengesetzten Zeiten und trennbaren Verben ist das Prädikat zweiteilig: Sie hat das Buch gelesen.")
match("Ordne jeder Frage das Satzglied zu.", [["Wer oder was?", "Subjekt"], ["Wem?", "Dativobjekt"], ["Wen oder was?", "Akkusativobjekt"],
      ["Warum?", "adverbiale Bestimmung des Grundes"]],
      "Mit Fragen bestimmst du Satzglieder. Das Prädikat findest du mit „Was tut …?“.")
mc("Was ist das Prädikat in „Der Zug fährt pünktlich ab.“?", ["fährt … ab", "der Zug", "pünktlich", "fährt"], 0,
   "„abfahren“ ist ein trennbares Verb. Beide Teile gehören zum Prädikat: fährt … ab.")
mc("Mit welcher Probe prüfst du, ob ein Satzglied weggelassen werden kann?", ["Weglassprobe", "Umstellprobe", "Ersatzprobe", "Artikelprobe"], 0,
   "Mit der Weglassprobe findest du heraus, was für den Satz notwendig ist und was nur eine Zusatzinformation ist.")
mc("Welches Satzglied ist „des Diebstahls“ in „Man beschuldigte ihn des Diebstahls.“?", ["Genitivobjekt", "Dativobjekt",
   "Attribut", "adverbiale Bestimmung"], 0,
   "„beschuldigen“ verlangt ein Genitivobjekt: Wessen beschuldigte man ihn? Des Diebstahls. Genitivobjekte sind selten.")

# ------------------------------------------------------------------ Attribute (+12)
more("attribute")
mc("Welche Art Attribut ist „rote“ in „die rote Jacke“?", ["Adjektivattribut", "Genitivattribut", "Präpositionalattribut", "Apposition"], 0,
   "Ein Adjektiv vor dem Nomen ist ein Adjektivattribut. Es wird mit dem Nomen gebeugt: die rote Jacke, der roten Jacke.")
mc("Welche Art Attribut ist „auf dem Tisch“ in „Das Buch auf dem Tisch gehört mir.“?", ["Präpositionalattribut", "Adjektivattribut",
   "adverbiale Bestimmung", "Genitivattribut"], 0,
   "„auf dem Tisch“ beschreibt, welches Buch gemeint ist. Es gehört zum Nomen, deshalb ist es ein Attribut und kein eigenes Satzglied.")
mc("Welcher Satz enthält ein Genitivattribut?", ["Das Fahrrad meines Bruders ist rot.", "Mein Bruder fährt Fahrrad.",
   "Das rote Fahrrad steht dort.", "Das Fahrrad im Keller ist alt."], 0,
   "„meines Bruders“: Wessen Fahrrad? Ein Genitivattribut steht meist hinter dem Nomen.")
tf("Eine Apposition steht im selben Fall wie das Nomen, auf das sie sich bezieht.", True,
   "Richtig: Ich treffe Herrn Meier, unseren Nachbarn (beides Akkusativ).")
mc("Welcher Satz ist richtig?", ["Wir besuchten Erfurt, die Hauptstadt Thüringens.", "Wir besuchten Erfurt die Hauptstadt Thüringens.",
   "Wir besuchten, Erfurt die Hauptstadt Thüringens.", "Wir besuchten Erfurt die, Hauptstadt Thüringens."], 0,
   "Die Apposition „die Hauptstadt Thüringens“ wird durch Komma abgetrennt.")
multi("Welche Attribute bestimmen „Hund“ näher? „Der große braune Hund mit dem roten Halsband schläft.“",
      ["große", "braune", "mit dem roten Halsband", "schläft"], [0, 1, 2],
      "Zwei Adjektivattribute und ein Präpositionalattribut. „schläft“ ist das Prädikat.")
mc("Welcher Satz enthält einen Relativsatz als Attribut?", ["Die Katze, die auf der Mauer sitzt, gehört Lea.",
   "Die Katze sitzt auf der Mauer.", "Weil die Katze müde war, schlief sie.", "Die Katze schläft, und der Hund bellt."], 0,
   "Der Relativsatz beschreibt näher, welche Katze gemeint ist. Er ist ein Attributsatz.")
mc("Welches Attribut ist in „das Haus dort“ enthalten?", ["ein Adverb als Attribut", "ein Genitivattribut", "eine Apposition",
   "ein Adjektivattribut"], 0,
   "Auch Adverbien können ein Nomen näher bestimmen: das Haus dort, der Tag gestern.")
tf("Attribute kann man allein an eine andere Stelle im Satz verschieben.", False,
   "Falsch. Attribute bleiben bei ihrem Nomen. Bei der Umstellprobe wandern sie mit dem Nomen.")
mc("Welcher Satz macht mit Attributen am deutlichsten, welches Kind gemeint ist?",
   ["Das kleine Mädchen mit der gelben Mütze weint.", "Das Mädchen weint.", "Ein Kind weint.", "Jemand weint."], 0,
   "Attribute machen Beschreibungen genauer. Das hilft zum Beispiel bei einer Personenbeschreibung.")
cloze("Setze das Genitivattribut ein: die Farbe ___ (das Auto), der Name ___ (die Lehrerin)",
      [["des Autos"], ["der Lehrerin"]],
      "Genitiv: das Auto → des Autos, die Lehrerin → der Lehrerin.", exact=True)
match("Ordne jedem Ausdruck seine Attributart zu.",
      [["der Hut des Zauberers", "Genitivattribut"], ["der spitze Hut", "Adjektivattribut"],
       ["der Hut mit den Sternen", "Präpositionalattribut"], ["Merlin, der Zauberer", "Apposition"]],
      "Genitiv, Adjektiv, Präposition und Apposition sind die wichtigsten Attributarten.")

# ------------------------------------------------------------------ Sätze (+12)
more("saetze")
mc("Welcher Satz ist eine Satzreihe?", ["Es regnet, und wir bleiben drinnen.", "Weil es regnet, bleiben wir drinnen.",
   "Wir bleiben drinnen, wenn es regnet.", "Es regnet, sodass wir drinnen bleiben."], 0,
   "Eine Satzreihe besteht aus zwei Hauptsätzen. „und“ verbindet zwei Hauptsätze.")
mc("Welche Art Nebensatz ist „…, weil er krank war“?", ["Kausalsatz (Grund)", "Temporalsatz (Zeit)", "Konditionalsatz (Bedingung)",
   "Konzessivsatz (Einräumung)"], 0, "„weil“ und „da“ leiten Kausalsätze ein. Sie nennen einen Grund.")
mc("Welche Art Nebensatz ist „Als ich nach Hause kam, …“?", ["Temporalsatz (Zeit)", "Kausalsatz (Grund)", "Finalsatz (Zweck)",
   "Relativsatz"], 0, "„als“, „nachdem“, „während“, „bevor“ leiten Temporalsätze ein.")
mc("Welche Art Nebensatz ist „…, sodass alle lachten“?", ["Konsekutivsatz (Folge)", "Finalsatz (Zweck)", "Kausalsatz (Grund)",
   "Konditionalsatz (Bedingung)"], 0, "„sodass“ und „so …, dass“ leiten einen Folgesatz ein.")
mc("Wo steht im Hauptsatz das gebeugte Verb?", ["an zweiter Stelle", "immer am Ende", "immer am Anfang", "an beliebiger Stelle"], 0,
   "Im Aussagesatz steht das finite Verb an zweiter Satzgliedstelle. Im Nebensatz steht es meist am Ende.")
tf("Ein Nebensatz kann allein stehen.", False,
   "Falsch. Ein Nebensatz ist von einem Hauptsatz abhängig. „Weil ich müde bin.“ allein ist kein vollständiger Satz.")
mc("Welcher Satz enthält einen Konzessivsatz?", ["Obwohl er müde war, lernte er weiter.", "Weil er müde war, ging er schlafen.",
   "Wenn er müde ist, geht er schlafen.", "Er war müde, also ging er schlafen."], 0,
   "„obwohl“ leitet einen Konzessivsatz ein: Etwas geschieht trotz eines Gegengrundes.")
match("Ordne jeder Konjunktion die passende Nebensatzart zu.",
      [["damit", "Finalsatz"], ["falls", "Konditionalsatz"], ["nachdem", "Temporalsatz"], ["da", "Kausalsatz"]],
      "Die Konjunktion verrät, welche Beziehung der Nebensatz ausdrückt.")
mc("Wie heißt der Satz „Ich weiß, dass du kommst.“, wenn man auf den Nebensatz schaut?", ["Objektsatz", "Subjektsatz", "Relativsatz",
   "Temporalsatz"], 0,
   "Der dass-Satz ersetzt ein Akkusativobjekt: Was weiß ich? Dass du kommst. Er ist ein Objektsatz.")
mc("Wie kannst du „Ich war krank. Ich konnte nicht kommen.“ als Satzgefüge verbinden?",
   ["Weil ich krank war, konnte ich nicht kommen.", "Ich war krank, ich konnte nicht kommen.",
    "Ich war krank und konnte nicht kommen.", "Ich war krank. Deshalb konnte ich nicht kommen."], 0,
   "Ein Satzgefüge braucht einen Nebensatz. „Weil ich krank war“ ist ein Nebensatz mit dem Verb am Ende.")
tf("„denn“ leitet einen Nebensatz ein.", False,
   "Falsch. Nach „denn“ steht ein Hauptsatz: Ich bleibe zu Hause, denn ich bin krank. Nach „weil“ folgt ein Nebensatz.")
order("Bringe die Wörter in die Reihenfolge eines Nebensatzes: (dass) (er) (morgen) (kommt)",
      ["dass", "er", "morgen", "kommt"], "Im Nebensatz steht das gebeugte Verb am Ende: …, dass er morgen kommt.")

# ------------------------------------------------------------------ Zeichensetzung (+11)
more("komma")
mc("Welcher Satz ist richtig?", ["Ich gehe ins Bett, weil ich müde bin.", "Ich gehe ins Bett weil, ich müde bin.",
   "Ich gehe, ins Bett weil ich müde bin.", "Ich gehe ins Bett weil ich müde bin."], 0,
   "Vor der Konjunktion „weil“ beginnt ein Nebensatz, deshalb steht davor ein Komma.")
mc("Welcher Satz ist richtig?", ["Das Wetter war schlecht, trotzdem gingen wir los.", "Das Wetter war schlecht trotzdem, gingen wir los.",
   "Das Wetter, war schlecht trotzdem gingen wir los.", "Das Wetter war schlecht trotzdem gingen wir los."], 0,
   "Zwei Hauptsätze ohne „und“ oder „oder“ werden durch Komma getrennt.")
mc("Welcher Satz ist richtig?", ["Er kam nach Hause, setzte sich und schlief ein.", "Er kam, nach Hause setzte sich und schlief ein.",
   "Er kam nach Hause setzte sich, und schlief ein.", "Er kam nach Hause, setzte sich, und schlief ein."], 0,
   "Aufgezählte Satzteile werden durch Komma getrennt, vor „und“ steht kein Komma.")
mc("Welcher Satz ist richtig?", ["Statt zu lernen, spielte er.", "Statt, zu lernen spielte er.", "Statt zu lernen spielte, er.",
   "Statt zu, lernen spielte er."], 0, "Infinitivgruppen mit „statt … zu“ werden immer durch Komma abgetrennt.")
mc("Welche Zeichensetzung ist richtig?", ["„Hast du Hunger?“, fragte Mama.", "„Hast du Hunger“, fragte Mama.",
   "„Hast du Hunger?“ fragte Mama.", "„Hast du Hunger?,“ fragte Mama."], 0,
   "Frage- und Ausrufezeichen der wörtlichen Rede bleiben stehen. Nach dem schließenden Anführungszeichen kommt das Komma.")
mc("Welche Zeichensetzung ist richtig?", ["„Morgen“, sagte Ben, „gehen wir schwimmen.“", "„Morgen, sagte Ben, gehen wir schwimmen.“",
   "„Morgen“ sagte Ben „gehen wir schwimmen.“", "„Morgen“, sagte Ben „gehen wir schwimmen“."], 0,
   "Ist der Begleitsatz eingeschoben, steht vor und nach ihm ein Komma. Die wörtliche Rede wird zweimal unterbrochen.")
tf("Vor „und“ steht bei einer einfachen Aufzählung ein Komma.", False,
   "Falsch. In der Aufzählung ersetzt „und“ das Komma: Äpfel, Birnen und Kirschen.")
mc("Welcher Satz ist richtig?", ["Nein, das stimmt nicht.", "Nein das, stimmt nicht.", "Nein das stimmt, nicht.", "Nein das stimmt nicht,."], 0,
   "„Nein“ als Antwort wird durch ein Komma abgetrennt.")
mc("Welcher Satz ist richtig?", ["Am Montag, dem 3. März, beginnt der Kurs.", "Am Montag dem 3. März beginnt, der Kurs.",
   "Am Montag dem 3. März, beginnt der Kurs.", "Am, Montag dem 3. März beginnt der Kurs."], 0,
   "Eine nachgestellte Datumsangabe wird wie eine Apposition durch Komma abgetrennt. Das zweite Komma darf man auch weglassen, das erste nicht.")
mc("Welcher Satz ist richtig?", ["Ohne sich zu verabschieden, ging er.", "Ohne sich, zu verabschieden ging er.",
   "Ohne, sich zu verabschieden ging er.", "Ohne sich zu verabschieden ging, er."], 0,
   "Infinitivgruppen mit „ohne … zu“ werden immer durch Komma abgetrennt.")
mc("Welcher Satz ist richtig?", ["Der Film, den wir gestern sahen, war lustig.", "Der Film den wir gestern sahen, war lustig.",
   "Der Film, den wir gestern sahen war lustig.", "Der Film den wir, gestern sahen war lustig."], 0,
   "Der eingeschobene Relativsatz wird vorn und hinten durch Komma abgetrennt.")

# ------------------------------------------------------------------ Rechtschreibung (+10)
more("rechtschreibung")
cloze("Setze „das“ oder „dass“ ein: Weißt du, ___ ich ___ Buch schon gelesen habe?", [["dass"], ["das"]],
      "Konjunktion „dass“ leitet den Nebensatz ein. „das Buch“: Artikel.", "Lässt sich „dieses“ oder „welches“ einsetzen?", exact=True)
cloze("Ergänze s, ss oder ß: der Fu___, der Flu___, das Glä___chen", [["ß"], ["ss"], ["s"]],
      "Fuß: langes u → ß. Fluss: kurzes u → ss. Gläschen kommt von Glas, das schreibt man mit s.", exact=True)
cloze("Ergänze s, ss oder ß: drau___en, die Ta___e, der Prei___", [["ß"], ["ss"], ["s"]],
      "draußen: Doppellaut au → ß. Tasse: kurzes a → ss. Preis: in „die Preise“ hört man ein weiches s.", exact=True)
cloze("Schreibe richtig groß oder klein: Das ___ (SCHWIMMEN) macht Spaß. Wir wollen ___ (SCHWIMMEN).",
      [["Schwimmen"], ["schwimmen"]],
      "Mit Artikel ist das Verb nominalisiert und wird großgeschrieben. Ohne Begleiter bleibt es ein Verb.", exact=True)
cloze("Schreibe richtig groß oder klein: Ich habe etwas ___ (SCHÖNES) gesehen. Das Bild ist ___ (SCHÖN).",
      [["Schönes"], ["schön"]],
      "Nach „etwas“, „nichts“, „viel“, „alles“ wird das Adjektiv zum Nomen und großgeschrieben.", exact=True)
spell("Schreibe richtig: Wir haben das Spiel [GEWONEN/GEWONNEN].", ["gewonnen"],
      "gewinnen – gewann – gewonnen. Nach kurzem o steht ein doppeltes n.")
spell("Schreibe richtig: die [MASCHIENE/MASCHINE]", ["Maschine"],
      "Maschine schreibt man mit einfachem i, obwohl es lang gesprochen wird. Es ist ein Fremdwort aus dem Französischen.")
mc("Welches Wort ist richtig geschrieben?", ["vielleicht", "vieleicht", "fielleicht", "vielleich"], 0,
   "„vielleicht“ mit zwei l: viel + leicht.")
mc("Welcher Satz ist richtig geschrieben?", ["Sie hat recht.", "Sie hat Recht und recht.", "Sie hat rächt.", "Sie hatt recht."], 0,
   "„recht haben“ darf man klein- oder großschreiben, beides ist erlaubt. Falsch sind „rächt“ und „hatt“.")
cloze("Schreibe richtig: Ich komme ___ (HEUTE ABEND). Wir treffen uns am ___ (ABEND).", [["heute Abend"], ["Abend"]],
      "Nach „heute“, „morgen“, „gestern“ schreibt man die Tageszeit groß: heute Abend. Mit Artikel ist „Abend“ ein Nomen.", exact=True)

# ------------------------------------------------------------------ Wortbedeutung (+12)
more("wortbedeutung")
mc("Was ist ein Synonym für „schnell“?", ["rasch", "langsam", "laut", "schwer"], 0,
   "Synonyme haben (fast) dieselbe Bedeutung: schnell, rasch, flink, zügig.")
mc("Was ist ein Antonym zu „hell“?", ["dunkel", "leuchtend", "klar", "sonnig"], 0, "Antonyme sind Gegenwörter: hell – dunkel.")
mc("Welches Wort ist ein Homonym (gleich geschrieben, verschiedene Bedeutungen)?", ["Bank", "Tisch", "Sonne", "Regen"], 0,
   "Bank kann eine Sitzbank oder ein Geldinstitut sein.")
mc("Wie ist das Wort „unglücklich“ gebildet?", ["Präfix un- + Glück + Suffix -lich", "zwei Nomen zusammengesetzt",
   "nur aus einem Verb", "aus zwei Adjektiven"], 0,
   "Mit dem Präfix „un-“ und dem Suffix „-lich“ wird aus dem Nomen „Glück“ das Adjektiv „unglücklich“.")
mc("Was ist das Bestimmungswort in „Fußball“?", ["Fuß", "Ball", "Fußball", "es gibt keins"], 0,
   "Bei Zusammensetzungen steht das Bestimmungswort vorn. Es bestimmt das Grundwort „Ball“ näher. Das Grundwort bestimmt die Wortart und den Artikel.")
mc("Welcher Artikel passt zu „Hausschuh“?", ["der", "das", "die", "den"], 0,
   "Das Grundwort entscheidet: der Schuh → der Hausschuh, nicht das Haus.")
match("Ordne jedes Suffix der Wortart zu, die es bildet.", [["-ung", "Nomen"], ["-lich", "Adjektiv"], ["-ieren", "Verb"]],
      "Endungen verraten oft die Wortart: Zeitung, freundlich, telefonieren.")
mc("Welche Wörter gehören zum Wortfeld „sprechen“?", ["flüstern, rufen, erzählen", "gehen, laufen, rennen",
   "Sprache, Sprecher, Spruch", "lesen, schreiben, rechnen"], 0,
   "Ein Wortfeld sind Wörter mit ähnlicher Bedeutung. „Sprache, Sprecher, Spruch“ ist eine Wortfamilie.")
mc("Was bedeutet „etwas auf die lange Bank schieben“?", ["etwas aufschieben", "etwas reparieren", "sich ausruhen", "umziehen"], 0,
   "Wer etwas auf die lange Bank schiebt, erledigt es nicht gleich, sondern später.")
mc("Was bedeutet „ins Fettnäpfchen treten“?", ["etwas Unpassendes sagen oder tun", "kochen", "ausrutschen", "jemandem helfen"], 0,
   "Man sagt oder tut etwas, das peinlich oder unangenehm für andere ist.")
mc("Was bedeutet das Fremdwort „Information“?", ["Auskunft, Nachricht", "Wettbewerb", "Erfindung", "Gefühl"], 0,
   "Eine Information ist eine Auskunft oder Nachricht über etwas.")
tf("Wörter einer Wortfamilie haben denselben Wortstamm.", True, "Richtig: fahren, Fahrer, Fahrt, Gefährt, abfahren.")

# ------------------------------------------------------------------ Sprachwandel (+12)
more("sprachwandel")
mc("Welcher Satz ist Standardsprache?", ["Ich habe heute keine Zeit.", "Hab heut kein Bock.", "Keine Zeit, digga.", "Ich hab heut nich."], 0,
   "Die Standardsprache (Hochdeutsch) gilt überall und ist richtig für Schule, Briefe und Ämter.")
mc("Was ist Jugendsprache?", ["besondere Wörter und Ausdrücke, die Jugendliche untereinander verwenden", "die Sprache in Schulbüchern",
   "eine alte Form des Deutschen", "ein Dialekt aus Bayern"], 0,
   "Jugendsprache zeigt Zugehörigkeit zu einer Gruppe und verändert sich schnell.")
mc("Welches Wort ist ein Anglizismus?", ["Download", "Herunterladen", "Kühlschrank", "Fenster"], 0,
   "„Download“ stammt aus dem Englischen. Das deutsche Wort dafür ist „Herunterladen“.")
mc("Woher stammt das Wort „Fenster“ ursprünglich?", ["aus dem Lateinischen (fenestra)", "aus dem Englischen", "aus dem Japanischen",
   "aus dem Französischen der Neuzeit"], 0,
   "„Fenster“ ist ein Lehnwort aus dem Lateinischen. Man merkt es heute nicht mehr, so gut ist es angepasst.")
tf("Ein Dialekt ist falsches Deutsch.", False,
   "Falsch. Dialekte (Mundarten) sind regionale Sprachformen mit eigenen Regeln, zum Beispiel Thüringisch oder Sächsisch.")
mc("Welche Sprachebene passt in einen Chat mit der besten Freundin?", ["Umgangssprache", "Amtssprache", "Fachsprache der Medizin",
   "gehobene Sprache wie in einer Rede"], 0, "Unter Freunden ist Umgangssprache normal. Die Sprachebene richtet sich nach der Situation.")
match("Ordne jedes Wort seiner Sprachebene zu.", [["Kopf", "Standardsprache"], ["Birne (für Kopf)", "Umgangssprache"],
      ["Haupt", "gehobene Sprache"]],
      "Dasselbe kann auf verschiedenen Sprachebenen ausgedrückt werden.")
mc("Was ist ein Neologismus?", ["ein neu gebildetes Wort", "ein ausgestorbenes Wort", "ein Wort aus dem Dialekt", "ein Fachbegriff aus der Chemie"], 0,
   "Neologismen sind neue Wörter wie „googeln“ oder „Selfie“.")
mc("Was bedeutete „Hochzeit“ im Mittelalter?", ["ein hohes Fest allgemein", "nur die Ehe", "ein Berggipfel", "eine Mahlzeit"], 0,
   "„hôchgezît“ war jedes hohe Fest. Heute bedeutet das Wort nur noch die Feier der Eheschließung (Bedeutungsverengung).")
mc("Was ist Fachsprache?", ["Sprache mit Fachbegriffen eines bestimmten Gebiets", "Sprache nur für Erwachsene",
   "eine besonders höfliche Sprache", "die Sprache in Märchen"], 0,
   "Ärzte, Mechaniker oder Biologen nutzen Fachbegriffe wie „Diagnose“ oder „Mitochondrium“.")
tf("Die deutsche Sprache hat viele Wörter aus anderen Sprachen übernommen.", True,
   "Richtig, zum Beispiel aus dem Lateinischen (Schule), Französischen (Portemonnaie) und Englischen (Computer).")
mc("Warum ändern sich Sprachen?", ["Weil es neue Dinge gibt und Menschen sich beeinflussen.", "Weil Wörterbücher es so wollen.",
   "Weil Lehrer die Regeln jedes Jahr ändern.", "Sprachen ändern sich nie."], 0,
   "Neue Erfindungen, Kontakt mit anderen Sprachen und neue Lebensweisen verändern den Wortschatz.")

# ------------------------------------------------------------------ Stilmittel (+12)
more("stilmittel")
mc("Welches Stilmittel steht in „Der Wind flüstert in den Bäumen.“?", ["Personifikation", "Vergleich", "Alliteration", "Anapher"], 0,
   "Der Wind kann eigentlich nicht flüstern. Wenn Dinge menschliche Eigenschaften bekommen, heißt das Personifikation.")
mc("Welches Stilmittel steht in „stark wie ein Bär“?", ["Vergleich", "Metapher", "Ironie", "Hyperbel"], 0,
   "Mit „wie“ wird verglichen. Ohne „wie“ wäre es eine Metapher: „Er ist ein Bär.“")
mc("Welches Stilmittel steht in „Ich habe dir das schon tausendmal gesagt!“?", ["Hyperbel (Übertreibung)", "Euphemismus",
   "Personifikation", "Alliteration"], 0, "„tausendmal“ ist eine Übertreibung, um Ärger auszudrücken.")
mc("Welches Stilmittel steht in „Milch macht müde Männer munter“?", ["Alliteration", "Anapher", "Metapher", "Vergleich"], 0,
   "Mehrere Wörter beginnen mit demselben Laut (m). Das ist eine Alliteration.")
mc("Welches Stilmittel steht in „Ich will lachen. Ich will tanzen. Ich will leben.“?", ["Anapher", "Alliteration", "Ironie", "Personifikation"], 0,
   "Mehrere Sätze beginnen mit denselben Wörtern. Das ist eine Anapher. Sie verstärkt die Aussage.")
mc("Was ist eine Hyperbel?", ["eine starke Übertreibung", "eine Abschwächung", "ein Vergleich mit wie", "eine Frage ohne Antwort"], 0,
   "Beispiele: „Ich sterbe vor Hunger.“ „Es dauert eine Ewigkeit.“")
mc("Welches Stilmittel steht in „Er ist von uns gegangen“ statt „Er ist gestorben“?", ["Euphemismus", "Hyperbel", "Anapher", "Alliteration"], 0,
   "Ein Euphemismus beschönigt etwas Unangenehmes.")
match("Ordne jedem Beispiel sein Stilmittel zu.",
      [["die Sonne lacht", "Personifikation"], ["schlau wie ein Fuchs", "Vergleich"], ["ein Herz aus Stein", "Metapher"],
       ["Wind und Wetter", "Alliteration"]],
      "Personifikation: Dinge handeln wie Menschen. Vergleich: mit wie. Metapher: bildlicher Ausdruck ohne wie.")
tf("Eine Metapher ist ein Vergleich ohne „wie“.", True,
   "Richtig. „Sie ist ein Sonnenschein“ ist eine Metapher. „Sie ist wie ein Sonnenschein“ ist ein Vergleich.")
mc("Welche Wirkung hat eine Wiederholung am Versanfang (Anapher) meistens?", ["Sie betont und verstärkt die Aussage.",
   "Sie macht den Text langweilig und sinnlos.", "Sie zeigt, dass der Autor sich vertippt hat.", "Sie verwirrt absichtlich."], 0,
   "Durch die Wiederholung bleibt die Aussage im Gedächtnis und wirkt eindringlich.")
mc("Welches Stilmittel steht in „Was soll ich nur tun?“, wenn der Sprecher keine Antwort erwartet, sondern verzweifelt ist?",
   ["rhetorische Frage", "Anapher", "Hyperbel", "Personifikation"], 0,
   "Eine rhetorische Frage erwartet keine Antwort. Sie drückt hier Ratlosigkeit aus.")
mc("Welches Stilmittel ist „Löwenmut“?", ["Metapher", "Vergleich", "Ironie", "Anapher"], 0,
   "„Löwenmut“ überträgt den Mut eines Löwen bildlich auf einen Menschen, ohne „wie“. Das ist eine Metapher.")

# ------------------------------------------------------------------ Erzähltexte (+12), eigener Text
SCHLUESSEL = ("Ich drehte den Schlüssel im Schloss, aber er bewegte sich nicht. Hinter mir rauschte der Regen. "
              "Drinnen brannte kein Licht, Mama hatte Spätschicht. Ich versuchte es noch einmal, fester. Nichts. "
              "Mein Handy zeigte drei Prozent. Ich tippte: „Schlüssel geht nicht.“ Dann wurde der Bildschirm schwarz.\n"
              "Neben mir ging die Tür von Frau Kowalski auf. Ich kannte sie nur vom Grüßen. Sie roch nach Zwiebeln und trug "
              "Hausschuhe mit Bommeln. „Komm erst mal rein“, sagte sie, „du tropfst ja den ganzen Flur voll.“\n"
              "Ihre Küche war winzig. Auf dem Tisch stand ein Teller Suppe, als hätte sie auf mich gewartet. "
              "Ich wollte nein sagen. Ich sagte danke.\n"
              "Als Mama um neun klingelte, saß ich immer noch dort. Frau Kowalski hatte mir gezeigt, wie man Piroggen faltet. "
              "„Morgen um vier?“, fragte sie an der Tür. Ich nickte, bevor ich wusste, warum.")
more("epik")
mc("Wer erzählt die Geschichte „Der Schlüssel“?", ["eine Ich-Erzählerin oder ein Ich-Erzähler", "Frau Kowalski",
   "ein allwissender Er-Erzähler", "die Mutter"], 0,
   "Die Geschichte steht in der Ich-Form: „Ich drehte den Schlüssel …“. Wir erleben alles aus der Sicht des Kindes.", text=SCHLUESSEL)
mc("Welches Problem steht am Anfang?", ["Das Kind kommt nicht in die Wohnung.", "Das Kind hat Hunger.", "Frau Kowalski ist krank.",
   "Die Mutter hat sich verlaufen."], 0,
   "Der Schlüssel klemmt, niemand ist zu Hause und das Handy ist fast leer.", text=SCHLUESSEL)
mc("Warum ist es wichtig, dass das Handy ausgeht?", ["Das Kind kann niemanden mehr erreichen und ist auf Hilfe angewiesen.",
   "Damit es Strom spart.", "Weil die Mutter anruft.", "Es ist unwichtig."], 0,
   "Der leere Akku verschärft die Lage. Jetzt braucht das Kind Hilfe vor Ort, und Frau Kowalski kommt ins Spiel.", text=SCHLUESSEL)
mc("Was zeigt der Satz „Ich wollte nein sagen. Ich sagte danke.“?", ["Das Kind überwindet seine Scheu und nimmt die Hilfe an.",
   "Das Kind ist unhöflich.", "Das Kind mag keine Suppe.", "Das Kind will nach Hause."], 0,
   "Die zwei kurzen Sätze zeigen den Wechsel von Zurückhaltung zu Vertrauen.", text=SCHLUESSEL)
mc("Wie verändert sich die Beziehung zwischen dem Kind und Frau Kowalski?", ["Aus fremden Nachbarn werden Bekannte, die sich wiedersehen wollen.",
   "Sie streiten sich.", "Sie bleibt genauso fremd.", "Frau Kowalski zieht weg."], 0,
   "Am Anfang kennt das Kind sie nur vom Grüßen, am Ende verabreden sie sich für morgen.", text=SCHLUESSEL)
tf("Die Geschichte hat Merkmale einer Kurzgeschichte.", True,
   "Richtig: unvermittelter Anfang, Alltagssituation, wenige Figuren, eine Wendung und ein offener Schluss.", text=SCHLUESSEL)
mc("Was bedeutet der letzte Satz „Ich nickte, bevor ich wusste, warum.“?", ["Das Kind spürt, dass es gern wiederkommt, ohne es erklären zu können.",
   "Das Kind ist müde.", "Das Kind versteht die Frage nicht.", "Das Kind will nicht wiederkommen."], 0,
   "Das Gefühl ist schneller als das Nachdenken. Der Schluss bleibt offen und deutet eine neue Freundschaft an.", text=SCHLUESSEL)
mc("Welche Aufgabe haben Details wie „Hausschuhe mit Bommeln“?", ["Sie machen die Figur anschaulich und sympathisch.",
   "Sie sind überflüssig.", "Sie zeigen, dass es Winter ist.", "Sie verraten das Ende."], 0,
   "Kleine Details lassen Figuren lebendig wirken. Frau Kowalski wirkt gemütlich und freundlich.", text=SCHLUESSEL)
mc("Was ist ein Wendepunkt in einer Erzählung?", ["eine Stelle, an der sich die Handlung entscheidend ändert", "das letzte Wort",
   "die Überschrift", "die Beschreibung des Ortes"], 0,
   "In „Der Schlüssel“ ist der Wendepunkt, als Frau Kowalski die Tür öffnet.")
match("Ordne jeder Erzählperspektive ihr Merkmal zu.",
      [["Ich-Erzähler", "erzählt aus eigener Sicht"], ["personaler Erzähler", "erzählt in der Er-Form nah bei einer Figur"],
       ["auktorialer Erzähler", "weiß alles und kommentiert"]],
      "Die Erzählperspektive bestimmt, was der Leser erfährt.")
tf("In einer Anekdote wird eine kurze, oft witzige Begebenheit aus dem Leben einer bekannten Person erzählt.", True,
   "Richtig. Anekdoten enden meist mit einer Pointe und zeigen eine typische Eigenschaft der Person.")
mc("Was ist ein innerer Monolog?", ["die Gedanken einer Figur in der Ich-Form und im Präsens, ohne Anführungszeichen",
   "ein Gespräch zwischen zwei Figuren", "die Beschreibung der Landschaft", "eine Zusammenfassung am Ende"], 0,
   "Beim inneren Monolog hört der Leser die Gedanken direkt: Warum geht der Schlüssel nicht? Was mache ich jetzt?")

# ------------------------------------------------------------------ Lyrik (+12), eigenes Gedicht
WINTER = ("Der Schnee liegt still auf Dach und Feld,\n"
          "die Straße schläft im Licht,\n"
          "ein Rabe ruft in weiter Welt,\n"
          "doch Antwort kommt ihm nicht.\n\n"
          "Ich steh am Fenster, warm und satt,\n"
          "und schau den Flocken zu,\n"
          "als hätte sich die müde Stadt\n"
          "gelegt zur Winterruh.")
more("lyrik")
mc("Welches Reimschema hat die erste Strophe?", ["Kreuzreim (abab)", "Paarreim (aabb)", "umarmender Reim (abba)", "kein Reim"], 0,
   "Feld – Welt (a), Licht – nicht (b). Die Reime wechseln sich ab: abab.", text=WINTER)
mc("Welches Stilmittel steht in „die Straße schläft im Licht“?", ["Personifikation", "Vergleich", "Alliteration", "Anapher"], 0,
   "Eine Straße kann nicht schlafen. Sie bekommt eine menschliche Eigenschaft.", text=WINTER)
mc("Welches Stilmittel leitet „als hätte“ in der zweiten Strophe ein?", ["einen Vergleich", "eine Anapher", "eine rhetorische Frage",
   "eine Hyperbel"], 0, "„als hätte“ leitet wie „wie“ einen Vergleich ein: Die Stadt wirkt, als ruhe sie im Winterschlaf.", text=WINTER)
mc("Welche Stimmung hat das Gedicht?", ["still, ruhig und geborgen", "laut und fröhlich", "wütend", "ängstlich und bedrohlich"], 0,
   "Stille, Schnee, Wärme am Fenster: Das Gedicht wirkt ruhig. Der rufende Rabe bringt etwas Einsamkeit hinein.", text=WINTER)
mc("Wie viele Verse hat jede Strophe?", ["4", "2", "6", "8"], 0, "Jede Strophe hat vier Verse (Zeilen).", text=WINTER)
tf("Im Gedicht gibt es ein lyrisches Ich.", True,
   "Richtig: „Ich steh am Fenster“. Das lyrische Ich ist die Stimme, die im Gedicht spricht.", text=WINTER)
mc("Welcher Gegensatz prägt das Gedicht?", ["draußen kalt und einsam, drinnen warm und geborgen", "Tag und Nacht", "Stadt und Meer",
   "Sommer und Winter"], 0,
   "Draußen ruft der Rabe ohne Antwort, drinnen steht das lyrische Ich „warm und satt“.", text=WINTER)
short("Welches Wort reimt sich in der zweiten Strophe auf „satt“?", ["Stadt"],
      "satt – Stadt und zu – Winterruh: Auch die zweite Strophe hat einen Kreuzreim.", text=WINTER)
match("Ordne die Fachbegriffe zu.", [["Vers", "eine Zeile im Gedicht"], ["Strophe", "ein Abschnitt aus mehreren Versen"],
      ["Reim", "Gleichklang am Versende"], ["Metrum", "Versmaß aus betonten und unbetonten Silben"]],
      "Diese Begriffe brauchst du für jede Gedichtanalyse.")
mc("Welches Versmaß hat „der SCHNEE liegt STILL auf DACH und FELD“? (Großbuchstaben = betont)", ["Jambus (unbetont – betont)",
   "Trochäus (betont – unbetont)", "Daktylus", "kein Versmaß"], 0,
   "Auf eine unbetonte folgt eine betonte Silbe: Jambus.", text=WINTER)
tf("Eine Ballade erzählt eine spannende Geschichte in Versen und enthält oft wörtliche Rede.", True,
   "Richtig. Balladen verbinden Lyrik (Verse, Reime), Epik (Handlung) und Drama (Dialoge). Ein Beispiel ist „Der Erlkönig“ von Goethe.")
mc("Wer schrieb die Ballade „Der Erlkönig“?", ["Johann Wolfgang von Goethe", "Friedrich Schiller", "Theodor Fontane", "die Brüder Grimm"], 0,
   "Goethe schrieb den „Erlkönig“ 1782. Er lebte lange in Weimar.")

# ------------------------------------------------------------------ Sachtexte (+12), eigener Text
INSEKTEN = ("Neues Zuhause für Wildbienen\n\n"
            "Lindenau. Die Klasse 7b des Lindenauer Gymnasiums hat am Freitag auf dem Schulhof ein zwei Meter hohes Insektenhotel "
            "aufgestellt. Gebaut haben es die 26 Schülerinnen und Schüler im Biologieunterricht aus Holzresten, Bambusrohren "
            "und Lehm. „Wildbienen finden in Städten kaum noch Nistplätze“, erklärt Biologielehrerin Sandra Wendt. "
            "Rund die Hälfte der etwa 560 Wildbienenarten in Deutschland gilt als gefährdet.\n"
            "Das Holz spendete eine Tischlerei aus dem Ort. Die Schüler wollen nun ein Jahr lang beobachten, welche Insekten "
            "einziehen. Ihre Ergebnisse stellen sie im Sommer beim Schulfest vor. Hausmeister Jörg Brandt ist skeptisch: "
            "„Hoffentlich kommen nicht nur Wespen.“ Die Klasse ist zuversichtlich.")
more("sachtexte")
mc("Um welche Textsorte handelt es sich?", ["Bericht (Zeitungsartikel)", "Kommentar", "Kurzgeschichte", "Gedicht"], 0,
   "Der Text berichtet sachlich über ein Ereignis und beantwortet die W-Fragen.", text=INSEKTEN)
multi("Welche W-Fragen beantwortet der erste Satz?", ["Wer?", "Was?", "Wann?", "Wo?", "Warum?"], [0, 1, 2, 3],
      "Wer: die Klasse 7b. Was: ein Insektenhotel aufgestellt. Wann: am Freitag. Wo: auf dem Schulhof. Das Warum folgt später.",
      text=INSEKTEN)
mc("Warum hat die Klasse das Insektenhotel gebaut?", ["Wildbienen finden in Städten kaum Nistplätze.", "Der Hausmeister wollte es.",
   "Für eine Wette.", "Um Wespen anzulocken."], 0,
   "Die Biologielehrerin erklärt: Wildbienen fehlen Nistplätze, viele Arten sind gefährdet.", text=INSEKTEN)
mc("Wozu dient das Zitat der Lehrerin im Text?", ["Es liefert eine fachkundige Begründung.", "Es soll lustig sein.",
   "Es zeigt die Meinung des Journalisten.", "Es beschreibt das Wetter."], 0,
   "Zitate von Fachleuten machen einen Bericht glaubwürdiger.", text=INSEKTEN)
tf("Im Text steht, dass das Insektenhotel teuer war.", False,
   "Falsch. Das Holz wurde gespendet. Über Kosten steht nichts im Text.", text=INSEKTEN)
mc("Wie wird die Haltung des Hausmeisters beschrieben?", ["skeptisch", "begeistert", "wütend", "gleichgültig"], 0,
   "„Hausmeister Jörg Brandt ist skeptisch“. Er befürchtet, dass Wespen einziehen.", text=INSEKTEN)
mc("Was planen die Schüler als Nächstes?", ["ein Jahr lang beobachten, welche Insekten einziehen", "ein zweites Hotel bauen",
   "Honig verkaufen", "den Hausmeister überzeugen, Bienen zu halten"], 0, "Sie beobachten ein Jahr und stellen die Ergebnisse beim Schulfest vor.",
   text=INSEKTEN)
mc("Welche Zahl nennt der Text für die Wildbienenarten in Deutschland?", ["etwa 560", "26", "etwa 56", "zwei"], 0,
   "Im Text: etwa 560 Wildbienenarten, rund die Hälfte gefährdet.", text=INSEKTEN)
mc("Was ist ein Kommentar in der Zeitung?", ["ein Text, in dem ein Journalist seine Meinung begründet", "eine neutrale Nachricht",
   "eine Wettervorhersage", "eine Werbeanzeige"], 0, "Ein Kommentar ist meinungsbildend und namentlich gekennzeichnet.")
mc("Was ist ein diskontinuierlicher Text?", ["ein Text mit Tabellen, Diagrammen oder Grafiken", "ein Text ohne Satzzeichen",
   "ein Gedicht", "eine Erzählung mit vielen Absätzen"], 0,
   "Diskontinuierliche Texte liest man nicht Zeile für Zeile, zum Beispiel Fahrpläne, Diagramme oder Karten.")
tf("Ein Bericht soll sachlich sein und keine persönliche Meinung des Schreibers enthalten.", True,
   "Richtig. Meinungen anderer dürfen als Zitat vorkommen, aber der Schreiber bleibt neutral.")
mc("Welche Überschrift passt auch zum Text?", ["Schüler bauen Insektenhotel auf dem Schulhof", "Wespenplage in Lindenau",
   "Tischlerei schließt", "Schulfest abgesagt"], 0,
   "Eine gute Überschrift fasst das Wichtigste zusammen.", text=INSEKTEN)

# ------------------------------------------------------------------ Schreiben (+12)
more("schreiben")
mc("Wie beginnt eine Inhaltsangabe?", ["mit einem Einleitungssatz: Titel, Autor, Textsorte, Thema", "mit der spannendsten Stelle",
   "mit der eigenen Meinung", "mit wörtlicher Rede"], 0,
   "Der Einleitungssatz informiert über Titel, Autor, Textsorte, Erscheinungsjahr (wenn bekannt) und das Thema.")
tf("In einer Inhaltsangabe schreibt man spannend und mit vielen Adjektiven.", False,
   "Falsch. Eine Inhaltsangabe ist sachlich und knapp. Spannung und Ausschmückungen gehören nicht hinein.")
mc("Welcher Satz passt in eine Inhaltsangabe?", ["Das Kind bittet die Nachbarin um Hilfe, weil der Schlüssel klemmt.",
   "Oh nein, der blöde Schlüssel klemmt schon wieder!", "„Komm rein“, sagte sie.", "Ich finde die Geschichte toll."], 0,
   "Inhaltsangabe: Präsens, sachlich, ohne wörtliche Rede und ohne eigene Wertung im Hauptteil.")
mc("Was gehört in den Schluss einer Erörterung?", ["eine abwägende eigene Meinung", "neue Argumente", "eine Inhaltsangabe", "ein Gedicht"], 0,
   "Im Schluss fasst du zusammen, wägst ab und nimmst begründet Stellung.")
mc("Was ist eine Behauptung (These) in einem Argument?", ["die Meinung, die man vertritt", "ein Beispiel aus dem Alltag",
   "eine Begründung mit weil", "eine Frage an den Leser"], 0,
   "Ein Argument besteht aus Behauptung, Begründung und Beispiel.")
match("Ordne jedem Satz seine Funktion im Argument zu.",
      [["Schuluniformen sind sinnvoll.", "Behauptung"], ["Denn sie verringern Neid auf teure Kleidung.", "Begründung"],
       ["An unserer Partnerschule in England gibt es deshalb weniger Streit um Marken.", "Beispiel"]],
      "Behauptung – Begründung – Beispiel: So wird ein Argument überzeugend.")
mc("Welches Wort leitet ein Argument ein, das die Gegenseite stützt?", ["Allerdings", "Außerdem", "Zudem", "Ebenso"], 0,
   "„Allerdings“, „jedoch“, „dagegen spricht“ leiten Gegenargumente ein. „Außerdem“ fügt ein weiteres Argument hinzu.")
mc("In welcher Zeitform schreibt man einen Bericht über ein vergangenes Ereignis?", ["Präteritum", "Präsens", "Futur I", "Plusquamperfekt"], 0,
   "Berichte über Vergangenes stehen im Präteritum.")
multi("Was gehört in einen Unfallbericht?", ["Ort und Zeit", "beteiligte Personen", "Ablauf in richtiger Reihenfolge", "spannende Ausschmückungen"],
      [0, 1, 2], "Ein Bericht ist sachlich, genau und in zeitlicher Reihenfolge. Ausschmückungen gehören in eine Erzählung.")
mc("Wie schreibst du in einem sachlichen Brief die Anrede?", ["Sehr geehrte Frau Wendt,", "Hey Frau Wendt!", "Hallo Leute,", "Liebe Sandra"], 0,
   "Im sachlichen Brief: „Sehr geehrte Frau …,“ oder „Sehr geehrter Herr …,“. Danach geht es klein weiter.")
tf("Bei einer Personenbeschreibung beginnt man mit dem Gesamteindruck und geht dann ins Detail.", True,
   "Richtig: zuerst Alter, Größe, Statur, dann von oben nach unten Gesicht, Haare, Kleidung und Besonderheiten.")
free("Schreibe eine Einleitung für eine Inhaltsangabe der Geschichte „Der Schlüssel“.",
     "In der Kurzgeschichte „Der Schlüssel“ geht es um ein Kind, das nicht in die Wohnung kommt und dabei die Nachbarin Frau Kowalski kennenlernt.",
     ["nennt Titel und Textsorte", "nennt das Thema in einem Satz", "steht im Präsens", "keine Einzelheiten aus dem Hauptteil"],
     text=SCHLUESSEL)

# ------------------------------------------------------------------ Textverstehen (+12), eigener Text
UMZUG = ("Als Lukas erfuhr, dass sie nach Gera ziehen würden, sagte er drei Tage lang kein Wort. Er packte seine Kisten "
         "so langsam, dass Papa schließlich half. Im neuen Zimmer roch es nach frischer Farbe. Durch das Fenster sah Lukas "
         "einen Basketballkorb im Hinterhof, an dem ein Mädchen allein Würfe übte. Sie traf fast nie.\n"
         "Am zweiten Abend nahm er seinen Ball und ging hinunter. Er sagte nichts, stellte sich nur an die Linie und warf. "
         "Der Ball fiel durch den Ring, ohne ihn zu berühren. Das Mädchen sah ihn an. „Zeigst du mir das?“, fragte sie. "
         "Lukas zuckte mit den Schultern. Dann zeigte er es ihr.")
more("textverstehen")
mc("Wie reagiert Lukas zuerst auf den Umzug?", ["Er schweigt drei Tage lang.", "Er freut sich sehr.", "Er läuft weg.", "Er packt sofort alles."], 0,
   "„sagte er drei Tage lang kein Wort“: Er ist enttäuscht und zieht sich zurück.", text=UMZUG)
mc("Was zeigt, dass Lukas nicht umziehen will?", ["Er packt seine Kisten sehr langsam.", "Er streicht sein Zimmer.",
   "Er spielt Basketball.", "Er fragt das Mädchen nach dem Weg."], 0,
   "Das langsame Packen zeigt seinen Widerwillen, ohne dass es direkt gesagt wird.", text=UMZUG)
mc("Was sieht Lukas aus dem Fenster?", ["ein Mädchen, das am Basketballkorb übt", "seinen alten Freund", "einen Umzugswagen", "einen Park"], 0,
   "Im Hinterhof übt ein Mädchen allein Würfe.", text=UMZUG)
tf("Das Mädchen trifft fast immer.", False, "Falsch. Im Text steht: „Sie traf fast nie.“", text=UMZUG)
mc("Warum geht Lukas wohl am zweiten Abend hinunter?", ["Er möchte Kontakt aufnehmen, ohne viel sagen zu müssen.",
   "Papa hat es ihm befohlen.", "Er will das Mädchen ärgern.", "Er sucht seinen Schlüssel."], 0,
   "Der Text sagt es nicht direkt. Man kann zwischen den Zeilen lesen, dass er über den Sport Anschluss sucht.", text=UMZUG)
mc("Was bedeutet „Lukas zuckte mit den Schultern. Dann zeigte er es ihr.“?", ["Er tut gleichgültig, hilft aber gern.",
   "Er will nicht helfen.", "Er versteht die Frage nicht.", "Er ist verletzt."], 0,
   "Das Schulterzucken wirkt lässig, die Handlung zeigt, dass er sich freut.", text=UMZUG)
order("Bringe die Ereignisse in die richtige Reihenfolge.",
      ["Lukas erfährt vom Umzug.", "Er packt langsam seine Kisten.", "Er sieht das Mädchen im Hinterhof.",
       "Er wirft einen Korb.", "Das Mädchen bittet ihn um Hilfe."],
      "So läuft die Handlung ab.", text=UMZUG)
mc("Welche Überschrift passt am besten?", ["Der erste Wurf", "Der Umzugswagen", "Streit im Hinterhof", "Ein Tag in Erfurt"], 0,
   "Der Wurf ist der Wendepunkt: Mit ihm beginnt die neue Bekanntschaft.", text=UMZUG)
mc("In welche Stadt zieht die Familie?", ["Gera", "Erfurt", "Jena", "Weimar"], 0, "Im ersten Satz: „nach Gera“.", text=UMZUG)
mc("Was ist das Thema des Textes?", ["Neuanfang und Freundschaft nach einem Umzug", "Basketballregeln", "Wohnungsrenovierung",
   "Streit in der Familie"], 0,
   "Der Text zeigt, wie Lukas nach dem ungewollten Umzug einen ersten Kontakt knüpft.", text=UMZUG)
mc("Was machst du beim Lesen eines schwierigen Textes zuerst am besten?", ["den Text überfliegen und die Überschrift beachten",
   "nur das letzte Wort lesen", "jeden Satz auswendig lernen", "sofort Fragen beantworten, ohne zu lesen"], 0,
   "Überfliegen gibt einen ersten Überblick. Danach liest du genau und markierst Wichtiges.")
tf("Unbekannte Wörter kann man oft aus dem Zusammenhang erschließen.", True,
   "Richtig. Der Satz drumherum verrät oft die Bedeutung. Sonst hilft ein Wörterbuch.")


# ================================================================== Lernorbit 0.1.13: Figuren charakterisieren
FIG = ("Jonas stand wie jeden Morgen als Erster am Bus. Seine Jacke war ihm zu groß, die Ärmel hatte er zweimal "
       "umgekrempelt. Als Lea ihr Pausenbrot in den Matsch fallen ließ, brach er wortlos seines in zwei Hälften und "
       "hielt ihr eine hin. „Ich hab eh keinen Hunger“, murmelte er und sah dabei auf seine Schuhe. In der Klasse "
       "meldete er sich selten, obwohl er die Antworten fast immer wusste. Frau Berger sagte einmal: „Jonas denkt "
       "länger nach als andere, aber dann stimmt es.“ Nur wenn es um Fußball ging, redete er ohne Pause.")
topic("figuren")
mc("Was macht man bei einer Figurencharakterisierung?", ["Man beschreibt, wie eine Figur ist: Aussehen, Verhalten, Denken, Eigenschaften.",
   "Man erzählt die ganze Geschichte nach.", "Man schreibt eine eigene Fortsetzung.", "Man bewertet den Autor."], 0,
   "Eine Charakterisierung zeigt, was für ein Mensch die Figur ist, und belegt das am Text.")
mc("Was ist eine direkte Charakterisierung?", ["Eigenschaften werden ausdrücklich genannt, z. B. „Er war geizig.“",
   "Man erschließt Eigenschaften aus dem Verhalten.", "Die Figur spricht direkt mit dem Leser.", "Ein Bild der Figur."], 0,
   "Direkt: Der Erzähler oder eine andere Figur sagt, wie jemand ist.")
mc("Was ist eine indirekte Charakterisierung?", ["Der Leser erschließt Eigenschaften aus dem, was die Figur tut, sagt oder denkt.",
   "Der Erzähler nennt die Eigenschaft ausdrücklich.", "Eine Figur wird gar nicht beschrieben.", "Die Figur stellt sich selbst vor."], 0,
   "Indirekt: Man muss vom Verhalten auf die Eigenschaft schließen.")
match("Ordne zu: direkt oder indirekt charakterisiert?",
      [["„Mia war sehr mutig.“", "direkte Charakterisierung"],
       ["Mia sprang als Erste vom Fünfmeterbrett.", "indirekte Charakterisierung"]],
      "Im ersten Satz steht die Eigenschaft da. Im zweiten zeigt sie sich nur im Verhalten.")
multi("Was gehört in eine Figurencharakterisierung?", ["äußere Merkmale (Alter, Aussehen)", "Verhalten und Handlungen",
      "Gedanken, Gefühle und Eigenschaften", "die Lieblingsfarbe des Autors"], [0, 1, 2],
      "Dazu kommen die Beziehungen zu anderen Figuren und wie sich die Figur entwickelt.")
order("Bringe den Aufbau einer Charakterisierung in die richtige Reihenfolge.",
      ["Einleitung: Titel, Autor, Textsorte, wer die Figur ist", "Hauptteil: äußere Merkmale",
       "Hauptteil: Verhalten, Eigenschaften, Beziehungen mit Belegen", "Schluss: Gesamteindruck oder eigene Meinung"],
      "Vom Allgemeinen (Einleitung) zu den Einzelheiten (Hauptteil) und zum Fazit (Schluss).")
mc("In welcher Zeitform schreibt man eine Charakterisierung?", ["im Präsens", "im Präteritum", "im Futur", "im Plusquamperfekt"], 0,
   "Wie die Inhaltsangabe steht die Charakterisierung im Präsens: „Jonas ist hilfsbereit.“")
tf("In einer Charakterisierung belegt man seine Aussagen mit Textstellen.", True,
   "Richtig. Ein Zitat mit Zeilenangabe oder ein Verweis zeigt, woher man die Eigenschaft hat.")
mc("Wie zitiert man richtig?", ["Wörtlich in Anführungszeichen mit Zeilenangabe, z. B. (Z. 4)", "irgendwie sinngemäß ohne Angabe",
   "nur mit der Seitenzahl des Buches", "in Großbuchstaben"], 0,
   "Wörtliche Zitate stehen in Anführungszeichen, dahinter die Fundstelle.")
mc("Lies den Text. Welche Eigenschaft zeigt Jonas, als Lea ihr Brot fallen lässt?", ["hilfsbereit", "geizig", "frech", "ängstlich"], 0,
   "Er teilt sein Brot, ohne dass sie fragt. Das ist eine indirekte Charakterisierung.", text=FIG)
mc("Lies den Text. Warum sagt Jonas „Ich hab eh keinen Hunger“?", ["Er will nicht, dass Lea sich bedankt oder schlecht fühlt.",
   "Er mag kein Brot.", "Er ist krank.", "Er will Lea ärgern."], 0,
   "Er spielt seine Hilfe herunter und schaut dabei auf die Schuhe: Er ist bescheiden und eher schüchtern.", text=FIG)
multi("Lies den Text. Welche Eigenschaften passen zu Jonas?", ["hilfsbereit", "zurückhaltend", "nachdenklich", "angeberisch"],
      [0, 1, 2], "Er hilft Lea, meldet sich selten und denkt lange nach. Angeberisch ist er nicht.", text=FIG)
mc("Lies den Text. Welche Stelle ist eine direkte Charakterisierung?", ["„Jonas denkt länger nach als andere, aber dann stimmt es.“",
   "Er brach sein Brot in zwei Hälften.", "Er stand als Erster am Bus.", "Die Ärmel hatte er umgekrempelt."], 0,
   "Hier sagt eine andere Figur (Frau Berger) ausdrücklich, wie Jonas ist.", text=FIG)
mc("Lies den Text. Was verrät die zu große Jacke vielleicht?", ["Vielleicht trägt er Sachen von älteren Geschwistern oder die Familie hat wenig Geld.",
   "Er ist sehr groß.", "Es ist Sommer.", "Er hat die Jacke gestohlen."], 0,
   "Äußere Merkmale können Hinweise geben. In der Charakterisierung schreibt man dann „vermutlich“ oder „vielleicht“.", text=FIG)
tf("Lies den Text. Jonas ist in jeder Lage still und schüchtern.", False,
   "Falsch. Beim Thema Fußball redet er ohne Pause. Figuren haben oft mehrere Seiten.", text=FIG)
mc("Welcher Satz passt in eine Charakterisierung?", ["Jonas wirkt schüchtern, denn er „sah dabei auf seine Schuhe“ (Z. 4).",
   "Ich finde Jonas total süß!!!", "Jonas stand am Bus. Dann kam Lea. Dann fiel das Brot.", "Jonas wird später Fußballprofi."], 0,
   "Eine Eigenschaft nennen und mit einem Beleg begründen. Nacherzählen oder Ausschmücken gehört nicht hinein.")
mc("Woran erkennt man die Gefühle einer Figur oft?", ["an Gestik, Mimik und Körperhaltung", "nur an ihrem Namen",
   "an der Seitenzahl", "an der Überschrift"], 0, "Zum Beispiel: Wer auf den Boden schaut, ist vielleicht verlegen.")
match("Ordne zu: Was zeigt das Verhalten?", [["Sie schlägt die Tür hinter sich zu.", "wütend"],
      ["Er wird rot und stottert.", "verlegen"], ["Sie hilft dem Neuen beim Zurechtfinden.", "hilfsbereit"],
      ["Er gibt bei jeder Kleinigkeit an.", "eingebildet"]],
      "Aus dem Verhalten auf die Eigenschaft zu schließen heißt, indirekt zu charakterisieren.")
cloze("Bei der ___ Charakterisierung wird eine Eigenschaft ausdrücklich genannt. Bei der ___ Charakterisierung muss man sie aus dem Verhalten erschließen.",
      [["direkten", "direkte"], ["indirekten", "indirekte"]], "Direkt = genannt, indirekt = gezeigt.")
mc("Was gehört in den Schluss einer Charakterisierung?", ["ein Gesamteindruck der Figur, eventuell die eigene Meinung",
   "eine neue Eigenschaft ohne Beleg", "die Nacherzählung des Endes", "eine Liste aller Figuren"], 0,
   "Der Schluss fasst zusammen, wie die Figur insgesamt wirkt, und kann eine begründete Bewertung enthalten.")
tf("In einer Charakterisierung schreibt man in der Ich-Form wie in einer Erzählung.", False,
   "Falsch. Man schreibt sachlich in der 3. Person: „Jonas ist …“. Nur im Schluss darf die eigene Meinung stehen.")
mc("Was beschreibt man unter „Beziehungen“ einer Figur?", ["wie sie zu anderen Figuren steht, z. B. Freund, Gegner, Familie",
   "ihre Lieblingsspeisen", "wo das Buch spielt", "wie viele Seiten das Buch hat"], 0,
   "Beziehungen zeigen oft viel über eine Figur: Wem hilft sie, mit wem streitet sie?")
mc("Eine Figur verändert sich im Laufe der Geschichte. Was schreibt man dazu?", ["wie sie am Anfang ist, was passiert und wie sie am Ende ist",
   "nichts, Veränderungen sind unwichtig", "nur das Ende", "nur den Anfang"], 0,
   "Die Entwicklung einer Figur gehört in eine gute Charakterisierung.")
free("Charakterisiere Jonas in drei bis vier Sätzen. Nenne mindestens zwei Eigenschaften und belege sie mit dem Text.",
     "Jonas ist ein hilfsbereiter Junge: Er teilt sein Brot mit Lea, als ihres in den Matsch fällt. Gleichzeitig ist er "
     "zurückhaltend, denn er sieht dabei auf seine Schuhe und meldet sich im Unterricht selten. Er denkt gründlich nach, "
     "wie Frau Berger sagt. Beim Thema Fußball wird er aber gesprächig.",
     ["mindestens zwei passende Eigenschaften", "jede Eigenschaft mit einem Textbeleg", "Präsens und sachlicher Ton"], text=FIG)


# ---- 0.1.13: je Thema 48 Aufgaben (Fabi)
FIG2 = ("Paula kam immer zu spät, aber nie ohne eine Geschichte. Mal war angeblich der Bus ausgefallen, mal hatte "
        "ihr Hund das Hausaufgabenheft zerkaut. Ihre Haare waren grün gefärbt, und an ihrem Rucksack klimperten zehn "
        "Schlüsselanhänger. Als Tim in der Pause ausgelacht wurde, stellte sie sich vor ihn und sagte laut: „Lasst ihn "
        "in Ruhe, sonst kriegt ihr es mit mir zu tun.“ Danach tat sie so, als wäre nichts gewesen. Ihre Mutter seufzte "
        "oft: „Paula hat das Herz am rechten Fleck, nur die Uhr nicht.“")
more("figuren")
mc("Lies den Text. Welche Eigenschaft zeigt Paula, als Tim ausgelacht wird?", ["mutig", "feige", "schüchtern", "gleichgültig"], 0,
   "Sie stellt sich vor Tim und spricht laut. Das erschließt man aus ihrem Verhalten.", text=FIG2)
mc("Lies den Text. Welche Stelle ist eine direkte Charakterisierung?", ["„Paula hat das Herz am rechten Fleck, nur die Uhr nicht.“",
   "Sie stellte sich vor Tim.", "Ihre Haare waren grün gefärbt.", "An ihrem Rucksack klimperten Schlüsselanhänger."], 0,
   "Die Mutter sagt ausdrücklich, wie Paula ist: gutherzig, aber unpünktlich.", text=FIG2)
multi("Lies den Text. Welche Eigenschaften passen zu Paula?", ["unpünktlich", "fantasievoll", "hilfsbereit", "ängstlich"], [0, 1, 2],
      "Sie kommt zu spät, erfindet Ausreden und hilft Tim. Ängstlich ist sie nicht.", text=FIG2)
mc("Lies den Text. Was verraten die grünen Haare und die vielen Anhänger vermutlich?", ["Paula ist gern auffällig und hat ihren eigenen Stil.",
   "Paula ist sehr ordentlich.", "Paula mag keine Farben.", "Paula ist sehr alt."], 0,
   "Äußere Merkmale geben Hinweise auf die Persönlichkeit. Man schreibt dann „vermutlich“.", text=FIG2)
tf("Lies den Text. Paula sagt immer die Wahrheit, wenn sie zu spät kommt.", False,
   "Falsch. Das Wort „angeblich“ zeigt, dass ihre Ausreden wohl ausgedacht sind.", text=FIG2)
mc("Lies den Text. Warum tut Paula nach dem Streit so, als wäre nichts gewesen?", ["Sie will kein großes Aufheben um ihre Hilfe machen.",
   "Sie hat den Streit vergessen.", "Sie ist wütend auf Tim.", "Sie hat nichts bemerkt."], 0,
   "Sie hilft, ohne Dank zu erwarten. Das zeigt, dass sie das Herz am rechten Fleck hat.", text=FIG2)
match("Ordne die Textstelle der Eigenschaft zu.", [["„sonst kriegt ihr es mit mir zu tun“", "mutig"],
      ["„nie ohne eine Geschichte“", "fantasievoll"], ["„kam immer zu spät“", "unpünktlich"],
      ["„Haare waren grün gefärbt“", "auffällig"]], "Jede Eigenschaft braucht einen Beleg aus dem Text.")
free("Charakterisiere Paula in drei bis vier Sätzen. Nenne mindestens zwei Eigenschaften und belege sie mit dem Text.",
     "Paula ist ein mutiges Mädchen: Als Tim ausgelacht wird, stellt sie sich vor ihn. Sie ist aber auch unpünktlich und "
     "erfindet fantasievolle Ausreden, zum Beispiel dass ihr Hund das Heft zerkaut hat. Mit grünen Haaren und vielen "
     "Anhängern fällt sie auf. Ihre Mutter sagt, dass sie das Herz am rechten Fleck hat.",
     ["mindestens zwei passende Eigenschaften", "jede Eigenschaft mit einem Textbeleg", "Präsens und sachlicher Ton"], text=FIG2)
mc("Welche Eigenschaft ist hier gemeint: Jemand gibt sein Geld nur ungern aus und teilt nie?", ["geizig", "großzügig", "faul", "mutig"], 0,
   "Das Gegenteil von geizig ist großzügig.")
match("Ordne die Gegenteile zu.", [["mutig", "feige"], ["fleißig", "faul"], ["ehrlich", "verlogen"], ["großzügig", "geizig"]],
      "Wer viele Eigenschaftswörter kennt, kann Figuren genauer beschreiben.")
mc("Welches Wort beschreibt eine Charaktereigenschaft und kein Aussehen?", ["zuverlässig", "blond", "groß", "sommersprossig"], 0,
   "Blond, groß und sommersprossig sind äußere Merkmale. Zuverlässig beschreibt den Charakter.")
multi("Welche Wörter beschreiben äußere Merkmale?", ["schlank", "lockig", "sommersprossig", "neugierig"], [0, 1, 2],
      "„Neugierig“ ist eine innere Eigenschaft, die man am Verhalten erkennt.")
mc("Welcher Satzanfang passt gut in die Einleitung einer Charakterisierung?",
   ["In der Erzählung „Der Neue“ von … geht es um …; die Hauptfigur ist …", "Es war einmal …", "Ich finde, dass …", "Plötzlich …"], 0,
   "Die Einleitung nennt Titel, Autor, Textsorte und stellt die Figur kurz vor.")
mc("Welcher Satz ist eine Vermutung und deshalb vorsichtig formuliert?", ["Vermutlich fühlt sich Jonas in großen Gruppen unwohl.",
   "Jonas ist der traurigste Junge der Welt.", "Jonas hasst alle Menschen.", "Jonas wird nie Freunde finden."], 0,
   "Was nicht im Text steht, formuliert man mit „vermutlich“, „wahrscheinlich“ oder „vielleicht“.")
tf("Die Meinung des Lesers gehört in den Hauptteil der Charakterisierung.", False,
   "Falsch. Im Hauptteil beschreibt man sachlich mit Belegen. Die eigene Meinung gehört höchstens in den Schluss.")
tf("Was eine Figur über sich selbst sagt, muss nicht immer stimmen.", True,
   "Richtig. Figuren können sich irren, lügen oder untertreiben, wie Jonas mit „Ich hab eh keinen Hunger“.")
mc("Was ist eine Hauptfigur?", ["die Figur, um die es in der Geschichte vor allem geht", "die älteste Figur", "die Figur auf dem Titelbild",
   "die Figur, die zuerst stirbt"], 0, "Nebenfiguren treten seltener auf und helfen oder stören die Hauptfigur.")
mc("Welche Verben helfen beim Beschreiben einer Figur?", ["wirkt, zeigt sich, erscheint", "lief, kam, sah", "wird, würde, hätte",
   "ist gewesen, war gewesen"], 0, "„Er wirkt unsicher“ oder „Sie zeigt sich hilfsbereit“ klingen sachlich und abwechslungsreich.")
cloze("Eine Charakterisierung schreibt man im ___. Behauptungen belegt man mit ___ aus dem Text.",
      [["Präsens"], ["Zitaten", "Textstellen", "Belegen"]], "Präsens und Belege sind die beiden wichtigsten Regeln.")
cloze("Wenn eine Figur durch ihr Verhalten zeigt, wie sie ist, nennt man das ___ Charakterisierung.",
      [["indirekte", "indirekten"]], "Indirekt heißt: Der Leser muss die Eigenschaft selbst erschließen.")
order("Ordne die Arbeitsschritte vor dem Schreiben einer Charakterisierung.", ["Text genau lesen", "Textstellen zur Figur markieren",
      "Eigenschaften zu den Stellen notieren", "Gliederung erstellen", "Charakterisierung schreiben"],
      "Wer erst sammelt und ordnet, schreibt danach leichter und mit guten Belegen.")
short("Wie nennt man eine wörtlich übernommene Textstelle in Anführungszeichen?", ["Zitat", "ein Zitat", "das Zitat"],
      "Hinter das Zitat schreibt man die Zeile, z. B. (Z. 3).")
mc("Was ist der Unterschied zwischen Charakterisierung und Personenbeschreibung?",
   ["Die Charakterisierung beschreibt auch Verhalten, Denken und Eigenschaften, nicht nur das Aussehen.",
    "Es gibt keinen Unterschied.", "Die Personenbeschreibung ist immer länger.", "Die Charakterisierung beschreibt nur Kleidung."], 0,
   "Eine Personenbeschreibung zeigt vor allem das Äußere. Die Charakterisierung zeigt den ganzen Menschen.")
mc("Woran erkennt man oft die Beziehung zwischen zwei Figuren?", ["wie sie miteinander reden und umgehen", "an ihren Namen",
   "an der Länge des Kapitels", "an der Schriftgröße"], 0,
   "Freundlich, streitend, ängstlich: Der Umgang miteinander verrät die Beziehung.")


# ================================================================== Klassen 9/10 und 11/12
# Grundlage 9/10: Lehrplan Deutsch Gymnasium Thüringen (Erprobungsfassung 2026), Abschnitte 2.3, 2.4 und 3
# (Epochenüberblick mit Goethe und Schiller, Romane, Parabeln, Satire, klassische und moderne Dramen, Gedanken-,
# Liebes- und politische Lyrik, Erörterungen, Interpretationen, Bewerbung; Rechtschreibrahmen bis Klasse 10).
# Grundlage 11/12: Lehrplan für den Erwerb der allgemeinen Hochschulreife Deutsch (2016), Kapitel 4
# (Qualifikationsphase): Epochen von der Aufklärung bis zur Gegenwart, Analyse und Interpretation, Erörtern,
# materialgestütztes Schreiben, Rhetorik, Kommunikationsmodelle, Sprachreflexion. Alle Beispieltexte sind für
# Lernorbit selbst geschrieben; Zitate stammen nur aus gemeinfreien Werken (Quelle steht dabei).
TOPICS += [
    {"id": "epochen", "name": "Literarische Epochen im Überblick", "grade": "9/10"},
    {"id": "goethe_schiller", "name": "Goethe und Schiller", "grade": "9/10"},
    {"id": "drama", "name": "Drama: Aufbau und Fachbegriffe", "grade": "9/10"},
    {"id": "roman_parabel", "name": "Roman, Parabel und Satire", "grade": "9/10"},
    {"id": "lyrik_910", "name": "Gedanken-, Liebes- und politische Lyrik", "grade": "9/10"},
    {"id": "eroerterung", "name": "Erörtern und Argumentieren", "grade": "9/10"},
    {"id": "rs_910", "name": "Rechtschreibung und Zeichensetzung festigen", "grade": "9/10"},
    {"id": "bewerbung", "name": "Bewerbung, Lebenslauf und Vorstellungsgespräch", "grade": "9"},
    {"id": "kommunikation", "name": "Kommunikationsmodelle", "grade": "11/12"},
    {"id": "aufklaerung_romantik", "name": "Epochen vertieft: Aufklärung bis Romantik", "grade": "11/12"},
    {"id": "vormaerz_gegenwart", "name": "Epochen vertieft: Vormärz bis Gegenwart", "grade": "11/12"},
    {"id": "interpretation", "name": "Epik, Drama und Lyrik interpretieren", "grade": "11/12"},
    {"id": "sachtextanalyse", "name": "Sachtextanalyse und materialgestütztes Schreiben", "grade": "11/12"},
    {"id": "rhetorik", "name": "Rhetorik und Redeanalyse", "grade": "11/12"},
    {"id": "sprachreflexion", "name": "Sprache, Denken und Wirklichkeit", "grade": "11/12"},
]

EPOCHEN = ["Barock", "Aufklärung", "Sturm und Drang", "Weimarer Klassik", "Romantik", "Vormärz", "Realismus",
           "Naturalismus", "Expressionismus", "Exilliteratur", "Nachkriegsliteratur"]


def epoche_mc(q, epoche, explain, hint=""):
    """Epoche bestimmen. Ablenker sind nur Epochen, die zeitlich mindestens zwei Stufen entfernt liegen,
    damit es keine Grenzfälle (z. B. Sturm und Drang oder Klassik) gibt."""
    i = EPOCHEN.index(epoche)
    fern = [e for j, e in enumerate(EPOCHEN) if abs(j - i) >= 2]
    opts = [epoche] + [fern[(i * 3 + s) % len(fern)] for s in (0, 3, 6)]
    mc(q, opts, 0, explain, hint)


# ------------------------------------------------------------------ Literarische Epochen (9/10)
topic("epochen")
for werk, autor, ep, info in [
    ("Der abenteuerliche Simplicissimus Teutsch", "Grimmelshausen", "Barock",
     "Der Roman (1668) erzählt vom Leben im Dreißigjährigen Krieg. Er gilt als wichtigster Roman des Barock."),
    ("Es ist alles eitel", "Andreas Gryphius", "Barock",
     "Das Sonett (1637) zeigt das Vanitas-Motiv: Alles Irdische ist vergänglich."),
    ("Nathan der Weise", "Gotthold Ephraim Lessing", "Aufklärung",
     "Das Drama (1779) mit der Ringparabel wirbt für religiöse Toleranz, ein Kernanliegen der Aufklärung."),
    ("Die Leiden des jungen Werthers", "Johann Wolfgang Goethe", "Sturm und Drang",
     "Der Briefroman (1774) stellt das Gefühl über die Vernunft und machte Goethe berühmt."),
    ("Die Räuber", "Friedrich Schiller", "Sturm und Drang",
     "Schillers erstes Drama (1781) zeigt Auflehnung gegen Ordnung und Autorität, typisch für den Sturm und Drang."),
    ("Wilhelm Tell", "Friedrich Schiller", "Weimarer Klassik",
     "Schiller schrieb das Drama 1804 in Weimar. Es ist sein letztes vollendetes Drama."),
    ("Iphigenie auf Tauris", "Johann Wolfgang Goethe", "Weimarer Klassik",
     "Die Versfassung (1787) ist ein Musterbeispiel der Klassik: Humanität siegt über Gewalt."),
    ("Aus dem Leben eines Taugenichts", "Joseph von Eichendorff", "Romantik",
     "Die Novelle (1826) erzählt von Wanderlust, Sehnsucht und Natur, typisch romantische Motive."),
    ("Deutschland. Ein Wintermärchen", "Heinrich Heine", "Vormärz",
     "Das Versepos (1844) kritisiert spöttisch die politischen Zustände vor der Revolution von 1848."),
    ("Der Schimmelreiter", "Theodor Storm", "Realismus",
     "Die Novelle (1888) gehört zum poetischen Realismus: Wirklichkeitsnah erzählt, aber künstlerisch gestaltet."),
    ("Effi Briest", "Theodor Fontane", "Realismus",
     "Der Roman (1896) zeigt die Zwänge der Gesellschaft im Kaiserreich, ein typisches Thema des Realismus."),
    ("Die Weber", "Gerhart Hauptmann", "Naturalismus",
     "Das Drama (1892) zeigt das Elend der schlesischen Weber, teils im Dialekt. Das ist typisch naturalistisch."),
    ("Weltende", "Jakob van Hoddis", "Expressionismus",
     "Das Gedicht (1911) mit seinen aneinandergereihten Katastrophenbildern gilt als Startsignal des Expressionismus."),
    ("Draußen vor der Tür", "Wolfgang Borchert", "Nachkriegsliteratur",
     "Das Drama (1947) zeigt einen Kriegsheimkehrer, der keinen Platz mehr findet. Es ist Trümmerliteratur."),
]:
    epoche_mc(f"Welcher Epoche ordnet man „{werk}“ von {autor} zu?", ep, info,
              "Überlege, wann das Werk entstand und welches Thema es hat.")

order("Bringe die Epochen in die zeitliche Reihenfolge (von früh nach spät).",
      ["Barock", "Aufklärung", "Weimarer Klassik", "Realismus", "Expressionismus"],
      "Barock (17. Jh.), Aufklärung (18. Jh.), Klassik (um 1800), Realismus (2. Hälfte 19. Jh.), Expressionismus (ab 1910).",
      "Das Barock ist die älteste, der Expressionismus die jüngste dieser Epochen.")
order("Bringe die Epochen in die zeitliche Reihenfolge (von früh nach spät).",
      ["Sturm und Drang", "Romantik", "Vormärz", "Naturalismus", "Nachkriegsliteratur"],
      "Sturm und Drang (ab etwa 1767), Romantik (ab etwa 1795), Vormärz (bis 1848), Naturalismus (um 1880–1900), "
      "Nachkriegsliteratur (ab 1945).",
      "Der Vormärz heißt so, weil er vor der Märzrevolution 1848 liegt.")
order("Bringe die Epochen des 19. und 20. Jahrhunderts in die richtige Reihenfolge.",
      ["Realismus", "Naturalismus", "Expressionismus", "Exilliteratur", "Nachkriegsliteratur"],
      "Exilliteratur entstand 1933–1945, als viele Schriftsteller vor den Nationalsozialisten fliehen mussten.",
      "Die Exilliteratur liegt zwischen 1933 und 1945.")
match("Ordne jeder Epoche ihren ungefähren Zeitraum zu.",
      [["Barock", "etwa 1600–1720"], ["Aufklärung", "etwa 1720–1800"], ["Weimarer Klassik", "etwa 1786–1805"],
       ["Realismus", "etwa 1848–1890"], ["Expressionismus", "etwa 1910–1925"]],
      "Epochengrenzen sind nie ganz scharf. Die Klassik wird oft von Goethes Italienreise (1786) bis zu Schillers Tod (1805) gerechnet.",
      "Die Klassik ist die kürzeste Epoche in dieser Liste.")
match("Ordne jeder Epoche ein typisches Schlagwort zu.",
      [["Barock", "Vergänglichkeit (Vanitas)"], ["Aufklärung", "Vernunft und Toleranz"], ["Sturm und Drang", "Genie und Gefühl"],
       ["Romantik", "Sehnsucht und Fantasie"], ["Naturalismus", "Elend genau abbilden"]],
      "Diese Schlagwörter helfen, Texte einzuordnen. In jedem Werk zeigen sie sich aber anders.",
      "Die Aufklärung setzt auf den Verstand, der Sturm und Drang auf das Herz.")
match("Ordne jeder Epoche ein typisches Motiv oder Thema zu.",
      [["Romantik", "die blaue Blume"], ["Expressionismus", "Großstadt und Weltuntergang"],
       ["Nachkriegsliteratur", "Trümmer und Heimkehr"], ["Weimarer Klassik", "Harmonie und Humanität"]],
      "Die blaue Blume (aus Novalis' Roman „Heinrich von Ofterdingen“) ist das Sinnbild romantischer Sehnsucht.",
      "Trümmer gab es nach dem Zweiten Weltkrieg.")
mc("Welche Erfahrung prägte die Literatur des Barock besonders?", ["der Dreißigjährige Krieg (1618–1648)",
   "die Erfindung des Autos", "die Französische Revolution", "der Erste Weltkrieg"], 0,
   "Krieg, Pest und Hunger ließen die Menschen spüren, wie vergänglich das Leben ist. Daher die Motive Vanitas und Memento mori.",
   "Das Barock liegt im 17. Jahrhundert.")
mc("Was bedeutet „Memento mori“?", ["Bedenke, dass du sterben wirst.", "Nutze den Tag.", "Habe Mut, deinen Verstand zu gebrauchen.",
   "Zurück zur Natur."], 0,
   "Das lateinische Motto erinnert an den Tod. Es ist ein Kernmotiv des Barock, ebenso wie „Carpe diem“ (Nutze den Tag).")
mc("Welche Gedichtform war im Barock besonders beliebt?", ["das Sonett", "der Poetry-Slam", "das Haiku", "das Elfchen"], 0,
   "Das Sonett hat 14 Verse: zwei Quartette und zwei Terzette. Gryphius schrieb viele Sonette.",
   "Die Form hat 14 Verse.")
short("Wie heißt die Epoche, deren Leitmotto nach Kant lautet: „Habe Muth dich deines eigenen Verstandes zu bedienen!“?",
      ["Aufklärung", "die Aufklärung"],
      "Immanuel Kant beantwortete 1784 die Frage „Was ist Aufklärung?“ mit diesem Satz (Sapere aude). Die Aufklärung setzt auf Vernunft.",
      "Es geht um den Verstand und die Vernunft.")
mc("Welche Textsorte nutzten Dichter der Aufklärung gern, um eine Lehre zu vermitteln?", ["die Fabel", "das Liebesgedicht",
   "der Kriminalroman", "der Comic"], 0,
   "Lessing und Gellert schrieben Fabeln: Tiere handeln wie Menschen, am Ende steht eine Lehre.",
   "Tiere sprechen und am Ende steht eine Moral.")
mc("Wogegen lehnten sich die jungen Dichter des Sturm und Drang auf?", ["gegen strenge Regeln, Standesgrenzen und eine Vernunft ohne Gefühl",
   "gegen das Internet", "gegen die Romantik", "gegen den Naturalismus"], 0,
   "Sie feierten das Gefühl, die Natur und das schöpferische Genie, das sich keinen Regeln unterwirft.",
   "Der Sturm und Drang ist eine Jugendbewegung um 1770.")
mc("Was ist mit „Genie“ im Sturm und Drang gemeint?", ["ein schöpferischer Mensch, der aus sich selbst heraus Neues schafft",
   "ein besonders guter Schüler in Mathematik", "ein Erfinder von Maschinen", "ein Herrscher"], 0,
   "Das Originalgenie folgt nicht den alten Regeln, sondern seiner eigenen Natur und seinem Gefühl.")
mc("Woran orientierte sich die Weimarer Klassik?", ["an der Kunst der griechischen und römischen Antike", "an amerikanischen Filmen",
   "an der Großstadt", "an Märchen aus dem Orient"], 0,
   "Goethe und Schiller sahen in der Antike ein Vorbild für Maß, Harmonie und Schönheit.",
   "Goethe reiste dazu nach Italien.")
mc("In welcher Stadt wirkten Goethe und Schiller gemeinsam?", ["Weimar", "Berlin", "Wien", "Leipzig"], 0,
   "Deshalb spricht man von der Weimarer Klassik. Das Goethe-Schiller-Denkmal steht vor dem Theater in Weimar.",
   "Die Stadt liegt in Thüringen.")
mc("Welcher Vers von Goethe fasst das Menschenbild der Klassik gut zusammen?", ["„Edel sei der Mensch, / Hülfreich und gut!“",
   "„Ich bin klein, mein Herz ist rein.“", "„Alles neu macht der Mai.“", "„Wer reitet so spät durch Nacht und Wind?“"], 0,
   "Das Zitat stammt aus Goethes Gedicht „Das Göttliche“ (1783). Die Klassik stellt Humanität in den Mittelpunkt.",
   "Gesucht ist ein Vers über das Ideal des Menschen.")
mc("Was ist typisch für die Romantik?", ["Sehnsucht, Nacht, Traum, Natur und das Geheimnisvolle", "genaue Schilderung von Fabriken",
   "Kritik am Kaiser in nüchterner Sprache", "Gedichte über Großstadtverkehr"], 0,
   "Die Romantiker suchten das Unendliche und Wunderbare. Sie sammelten auch Volksmärchen und Volkslieder.",
   "Denke an Eichendorff und die Brüder Grimm.")
mc("Welche Sammlung entstand in der Romantik?", ["die Kinder- und Hausmärchen der Brüder Grimm", "das Nibelungenlied",
   "die Fabeln von Äsop", "die Bibelübersetzung Luthers"], 0,
   "Jacob und Wilhelm Grimm veröffentlichten die Märchen ab 1812. Die Romantik interessierte sich sehr für Volkspoesie.",
   "Die Sammler waren zwei Brüder.")
mc("Was kennzeichnet die Literatur des Vormärz?", ["Sie ist politisch und kritisiert Zensur und fehlende Freiheit.",
   "Sie schildert vor allem Märchenwelten.", "Sie lobt den Adel.", "Sie verzichtet auf jede Meinung."], 0,
   "Autoren wie Heine und Büchner forderten Freiheit und Einheit. Viele wurden zensiert oder mussten fliehen.",
   "Der Vormärz endet mit der Revolution von 1848.")
mc("Was will der Realismus darstellen?", ["die Wirklichkeit des bürgerlichen Lebens, aber künstlerisch verdichtet",
   "nur Träume und Fantasien", "nur das Leben in der Antike", "Weltuntergangsvisionen"], 0,
   "Man spricht vom poetischen Realismus: Die Wirklichkeit wird gezeigt, Hässliches aber oft gemildert.",
   "Denke an Fontane und Storm.")
mc("Was unterscheidet den Naturalismus vom Realismus?", ["Der Naturalismus zeigt Elend und Not ungeschönt, oft mit Dialekt und Alltagssprache.",
   "Der Naturalismus erzählt nur Märchen.", "Der Naturalismus schreibt nur in Sonetten.", "Es gibt keinen Unterschied."], 0,
   "Naturalisten wollten die Wirklichkeit möglichst genau, fast wissenschaftlich abbilden, auch Armut und Krankheit.",
   "Der Naturalismus geht noch näher an die Wirklichkeit heran.")
mc("Was bezeichnet der Begriff „Sekundenstil“?", ["eine naturalistische Erzählweise, die Vorgänge fast in Echtzeit wiedergibt",
   "Gedichte mit genau 60 Silben", "ein Stil, bei dem jedes Kapitel eine Sekunde dauert", "die schnelle Sprechweise im Rap"], 0,
   "Erzählzeit und erzählte Zeit sind fast gleich lang. Jedes Geräusch, jede Bewegung wird festgehalten.")
mc("Welche Themen sind typisch für den Expressionismus?", ["Großstadt, Krieg, Ich-Zerfall und Weltuntergang",
   "Schäferidylle und Hofleben", "Ritter und Burgfräulein", "Tierfabeln mit Moral"], 0,
   "Die Expressionisten drückten Angst und Aufbruch der Zeit um den Ersten Weltkrieg in grellen, oft verstörenden Bildern aus.",
   "Die Epoche fällt in die Zeit um den Ersten Weltkrieg.")
mc("Warum entstand zwischen 1933 und 1945 eine „Exilliteratur“?", ["Viele Autorinnen und Autoren mussten vor den Nationalsozialisten ins Ausland fliehen.",
   "Damals schrieben alle Autoren auf Inseln.", "Man durfte nur noch auf Englisch schreiben.", "Es gab keine Verlage mehr in der Welt."], 0,
   "Bertolt Brecht, Thomas Mann, Anna Seghers und viele andere schrieben im Exil weiter. Ihre Bücher wurden in Deutschland verbrannt oder verboten.",
   "Exil heißt: Leben außerhalb der Heimat, oft erzwungen.")
mc("Was meint der Begriff „Trümmerliteratur“?", ["Literatur nach 1945 über Krieg, Zerstörung und Heimkehr", "Literatur über Bauarbeiten",
   "Gedichte über Ruinen im Barock", "Romane über Erdbeben"], 0,
   "Autoren wie Borchert und Böll schrieben in knapper, einfacher Sprache über die zerstörten Städte und Menschen.",
   "Gemeint sind die zerbombten Städte.")
mc("Welche Schriftstellervereinigung prägte die westdeutsche Nachkriegsliteratur?", ["die Gruppe 47", "der Göttinger Hain",
   "die Weimarer Klassik", "der Sturm und Drang"], 0,
   "Die Gruppe 47 traf sich ab 1947, las sich Texte vor und kritisierte sie. Dazu gehörten z. B. Heinrich Böll und Ingeborg Bachmann.",
   "Der Name enthält das Gründungsjahr.")
multi("Welche Merkmale passen zur Aufklärung?", ["Vertrauen in die Vernunft", "Toleranz", "Erziehung des Menschen durch Literatur",
      "Sehnsucht nach der Nacht"], [0, 1, 2],
      "Die Nacht und das Geheimnisvolle sind romantische Motive. Die Aufklärung wollte den Menschen bilden und mündig machen.",
      "Eine Antwort gehört zur Romantik.")
multi("Welche Autoren gehören zur Romantik?", ["Joseph von Eichendorff", "Novalis", "E. T. A. Hoffmann", "Gerhart Hauptmann"], [0, 1, 2],
      "Gerhart Hauptmann ist der bekannteste Dramatiker des Naturalismus.",
      "Einer schrieb „Die Weber“.")
tf("Epochen haben ganz genaue Anfangs- und Enddaten, an die sich alle Autoren halten.", False,
   "Falsch. Epochen sind nachträgliche Einteilungen. Sie überschneiden sich, und viele Autoren passen nicht nur in eine Epoche.",
   "Denke an Goethe: Er schrieb über 60 Jahre lang.")
tf("Goethe hat sowohl Werke des Sturm und Drang als auch der Klassik geschrieben.", True,
   "Richtig. Der „Werther“ gehört zum Sturm und Drang, „Iphigenie auf Tauris“ zur Klassik. Autoren entwickeln sich.")
tf("Die Romantik ist eine Gegenbewegung zur nüchternen Vernunft der Aufklärung.", True,
   "Richtig. Die Romantiker betonten Gefühl, Fantasie und das Unerklärliche.")
tf("Heinrich Heine gilt als typischer Vertreter des Naturalismus.", False,
   "Falsch. Heine (1797–1856) steht zwischen später Romantik und Vormärz. Der Naturalismus begann erst um 1880.",
   "Heine starb 1856.")
cloze("Die Epoche zwischen Barock und Sturm und Drang heißt ___. Auf den Sturm und Drang folgt die Weimarer ___.",
      [["Aufklärung"], ["Klassik"]], "Barock → Aufklärung → Sturm und Drang → Klassik → Romantik.",
      "Die zweite Lücke ist mit Goethe und Schiller in Weimar verbunden.")
cloze("Das Sinnbild der romantischen Sehnsucht ist die blaue ___. Es stammt aus einem Roman von ___.",
      [["Blume"], ["Novalis", "Friedrich von Hardenberg"]],
      "Novalis (eigentlich Friedrich von Hardenberg) schrieb den Roman „Heinrich von Ofterdingen“.",
      "Der Dichter nannte sich mit einem lateinischen Künstlernamen.")
cloze("Der Vormärz heißt so, weil er vor der Revolution im März ___ liegt.", [["1848"]],
      "Die Märzrevolution von 1848 forderte Freiheit, Einheit und eine Verfassung.", "Mitte des 19. Jahrhunderts.")
short("Wie heißt die Epoche um 1910–1925, deren Name von „Ausdruck“ (lateinisch expressio) kommt?",
      ["Expressionismus", "der Expressionismus"],
      "Die Expressionisten wollten innere Erlebnisse ausdrücken, nicht die Außenwelt abbilden.")
short("Wie heißt das lateinische Motto „Nutze den Tag“, das neben „Memento mori“ im Barock wichtig war?",
      ["Carpe diem"], "Weil das Leben kurz ist, soll man den Tag genießen. Beide Motive gehören zusammen.")
mc("Woran erkennst du am ehesten ein Gedicht des Expressionismus?", ["grelle Farben, Großstadtbilder, Reihung von Schreckensbildern",
   "Schäfer, Wiesen und sanfte Hirtenflöten", "eine klare Moral am Ende", "lange Briefe an die Geliebte"], 0,
   "Typisch ist der Reihungsstil: Bilder stehen unverbunden nebeneinander, wie in „Weltende“.")
mc("Welche Aussage über Epochen trifft zu?", ["Sie helfen, Texte in ihre Zeit einzuordnen und zu verstehen.",
   "Man braucht sie nur für Gedichte.", "Sie sagen genau, wie ein Text zu deuten ist.", "Sie gelten nur für die deutsche Literatur."], 0,
   "Wer die Epoche kennt, versteht Themen, Werte und Formen eines Textes besser. Die genaue Deutung ersetzt sie aber nicht.")
free("Erkläre in drei bis vier Sätzen den Unterschied zwischen Aufklärung und Sturm und Drang. Nenne zu jeder Epoche ein Werk.",
     "Die Aufklärung setzt auf Vernunft, Toleranz und Erziehung des Menschen, zum Beispiel Lessings „Nathan der Weise“. "
     "Der Sturm und Drang ist eine Jugendbewegung, die Gefühl, Natur und das freie Genie über starre Regeln stellt, etwa "
     "Goethes „Die Leiden des jungen Werthers“. Beide wollen den Menschen befreien, aber auf verschiedenen Wegen.",
     ["Vernunft gegenüber Gefühl richtig zugeordnet", "je ein passendes Werk", "sachlicher Stil in ganzen Sätzen"])


# ------------------------------------------------------------------ Goethe und Schiller (9/10)
topic("goethe_schiller")
mc("Wo wurde Johann Wolfgang Goethe 1749 geboren?", ["in Frankfurt am Main", "in Weimar", "in Marbach am Neckar", "in Leipzig"], 0,
   "Goethe kam am 28. August 1749 in Frankfurt am Main zur Welt. 1775 ging er nach Weimar, wo er 1832 starb.",
   "Sein Geburtshaus ist heute ein Museum am Großen Hirschgraben.")
mc("Wo wurde Friedrich Schiller 1759 geboren?", ["in Marbach am Neckar", "in Frankfurt am Main", "in Jena", "in Berlin"], 0,
   "Schiller wurde am 10. November 1759 in Marbach am Neckar (Württemberg) geboren. Dort steht heute das Deutsche Literaturarchiv.",
   "Der Ort liegt in Württemberg am Neckar.")
mc("Warum kam Goethe 1775 nach Weimar?", ["Herzog Carl August hatte ihn eingeladen.", "Er floh vor dem Krieg.",
   "Er wollte dort Medizin studieren.", "Er wurde dort Bürgermeister."], 0,
   "Goethe wurde in Weimar bald Minister (Geheimrat) und blieb dort bis zu seinem Tod 1832.",
   "Weimar war damals ein kleines Herzogtum.")
mc("Welchen Beruf hatte Schiller ursprünglich gelernt?", ["Arzt (Medizin an der Karlsschule)", "Pfarrer", "Bäcker", "Rechtsanwalt"], 0,
   "Herzog Carl Eugen ließ ihn an der Karlsschule in Stuttgart ausbilden. Schiller wurde Regimentsarzt, wollte aber Dichter sein.",
   "Er studierte an einer Militärakademie in Stuttgart.")
mc("Was geschah 1782 nach der Uraufführung der „Räuber“ in Mannheim?", ["Schiller floh aus Stuttgart, weil der Herzog ihm das Schreiben verbieten wollte.",
   "Schiller wurde zum Herzog ernannt.", "Goethe verbot das Stück.", "Schiller zog nach Amerika."], 0,
   "Schiller war heimlich zur Aufführung gereist und bekam Arrest. Danach floh er und lebte einige Jahre unsicher an verschiedenen Orten.",
   "Der Herzog von Württemberg war sein Dienstherr.")
mc("Wann begann die enge Freundschaft zwischen Goethe und Schiller?", ["1794", "1749", "1832", "1900"], 0,
   "Nach einem Gespräch in Jena 1794 arbeiteten beide eng zusammen, bis Schiller 1805 starb.",
   "Etwa zehn Jahre vor Schillers Tod.")
mc("Welche Stadt war neben Weimar für Schiller wichtig, weil er dort Professor für Geschichte wurde?", ["Jena", "Erfurt", "Gotha", "Eisenach"], 0,
   "Schiller hielt 1789 in Jena seine Antrittsvorlesung. Sein Gartenhaus dort kann man heute noch besichtigen.",
   "Die Universitätsstadt liegt an der Saale.")
mc("Welche Reise veränderte Goethes Schreiben hin zur Klassik?", ["die Italienreise 1786–1788", "eine Reise nach Amerika",
   "eine Reise nach Russland", "eine Reise nach Ägypten"], 0,
   "In Italien beschäftigte sich Goethe mit der antiken Kunst. Danach suchte er in seinen Werken Maß und Harmonie.",
   "Dort sah er die antiken Bauwerke.")
match("Ordne jedes Werk seinem Autor zu.",
      [["Die Leiden des jungen Werthers", "Goethe"], ["Kabale und Liebe", "Schiller"]],
      "Beide Werke stammen aus dem Sturm und Drang: der Werther von 1774, „Kabale und Liebe“ von 1784.",
      "Der Werther ist ein Briefroman.")
match("Ordne jedes Werk seiner Gattung zu.",
      [["Faust. Der Tragödie erster Teil", "Drama"], ["Die Leiden des jungen Werthers", "Roman"],
       ["Der Erlkönig", "Ballade"], ["An die Freude", "Gedicht (Hymne)"]],
      "Goethe und Schiller schrieben in allen drei Gattungen: Epik, Lyrik und Dramatik.",
      "Eine Ballade ist ein erzählendes Gedicht.")
match("Ordne jede Figur ihrem Werk zu.",
      [["Mephisto", "Faust"], ["Luise Miller", "Kabale und Liebe"], ["Karl Moor", "Die Räuber"], ["Lotte", "Die Leiden des jungen Werthers"],
       ["Gessler", "Wilhelm Tell"]],
      "Gessler ist der Landvogt, der Tell zum Apfelschuss zwingt. Lotte ist die Frau, in die Werther sich verliebt.",
      "Mephisto ist der Teufel.")
match("Ordne die Werke Goethes ihrer Epoche zu.",
      [["Götz von Berlichingen (1773)", "Sturm und Drang"], ["Iphigenie auf Tauris (1787)", "Weimarer Klassik"]],
      "Goethes Werke vor 1775 gehören zum Sturm und Drang, nach der Italienreise schrieb er klassisch.",
      "Die Italienreise begann 1786.")
mc("Wer schrieb „Wer reitet so spät durch Nacht und Wind? / Es ist der Vater mit seinem Kind“?", ["Goethe", "Schiller", "Heine", "Eichendorff"], 0,
   "Das sind die ersten Verse der Ballade „Erlkönig“ (1782). Am Ende ist das Kind tot.",
   "Die Ballade heißt „Erlkönig“.")
mc("Wie endet Goethes Ballade „Erlkönig“?", ["Das Kind ist tot, als der Vater den Hof erreicht.", "Der Erlkönig wird besiegt.",
   "Vater und Kind kommen fröhlich an.", "Das Kind reitet allein weiter."], 0,
   "Der letzte Vers lautet: „In seinen Armen das Kind war tot.“ Das Ende bleibt rätselhaft: Fieber oder Geisterwelt?",
   "Die Ballade endet tragisch.")
mc("Aus welcher Ballade stammt „Die ich rief, die Geister, / Werd ich nun nicht los“?", ["„Der Zauberlehrling“ (Goethe)",
   "„Die Bürgschaft“ (Schiller)", "„Der Handschuh“ (Schiller)", "„Erlkönig“ (Goethe)"], 0,
   "Der Lehrling lässt einen Besen Wasser holen und kann ihn nicht mehr stoppen. Der Vers wird heute noch als Redewendung benutzt.",
   "Ein Besen holt Wasser.")
mc("Welches Thema hat Schillers Ballade „Die Bürgschaft“?", ["Treue und Freundschaft, die sogar einen Tyrannen bekehren",
   "ein Zauberer, der Besen verzaubert", "ein Ritter, der einen Handschuh holt", "ein Vater, der mit seinem Kind reitet"], 0,
   "Ein Freund bürgt mit seinem Leben. Der Held kehrt trotz aller Hindernisse rechtzeitig zurück. Der König will nun selbst ihr Freund sein.",
   "Ein Freund steht mit seinem Leben für den anderen ein.")
mc("In welchem Jahr schrieben Goethe und Schiller so viele Balladen, dass man vom „Balladenjahr“ spricht?", ["1797", "1749", "1848", "1914"], 0,
   "1797 entstanden u. a. „Der Zauberlehrling“, „Der Handschuh“, „Der Taucher“ und „Die Kraniche des Ibykus“.",
   "Kurz vor 1800.")
mc("Welches Gedicht Schillers wurde durch Beethovens 9. Sinfonie berühmt und ist heute die Melodie der Europahymne?",
   ["„An die Freude“", "„Das Lied von der Glocke“", "„Der Taucher“", "„Die Bürgschaft“"], 0,
   "„Freude, schöner Götterfunken“ (1785). Die Europahymne nutzt nur Beethovens Melodie, ohne Text.",
   "Es beginnt mit „Freude, schöner Götterfunken“.")
mc("Worum geht es in „Die Leiden des jungen Werthers“?", ["Werther liebt Lotte, die mit Albert verlobt ist, und zerbricht an dieser Liebe.",
   "Werther wird Räuberhauptmann.", "Werther schließt einen Pakt mit dem Teufel.", "Werther befreit die Schweiz."], 0,
   "Der Briefroman (1774) endet tragisch mit Werthers Tod. Er machte Goethe in ganz Europa berühmt.",
   "Es ist eine unglückliche Liebesgeschichte.")
mc("Welche Form hat der „Werther“?", ["Briefroman", "Drama in fünf Akten", "Ballade", "Tagebuch eines Kindes"], 0,
   "Fast der ganze Roman besteht aus Werthers Briefen an seinen Freund Wilhelm. So erlebt man seine Gefühle unmittelbar.",
   "Werther schreibt an seinen Freund Wilhelm.")
mc("Welcher Konflikt steht im Mittelpunkt von „Kabale und Liebe“?", ["Die Liebe zwischen einem Adligen und einer Bürgerlichen scheitert an Standesgrenzen und Intrigen.",
   "Zwei Brüder streiten um ein Erbe.", "Ein Gelehrter will alles wissen.", "Ein Schütze kämpft gegen einen Landvogt."], 0,
   "Ferdinand von Walter liebt Luise Miller, die Tochter eines Musikers. Kabale bedeutet Intrige.",
   "Kabale bedeutet Intrige.")
mc("Welche Gattung ist „Kabale und Liebe“?", ["ein bürgerliches Trauerspiel", "eine Komödie", "ein Roman", "eine Fabel"], 0,
   "Im bürgerlichen Trauerspiel können auch Bürger tragische Helden sein, nicht nur Könige und Adlige.",
   "Die Hauptfigur Luise ist eine Bürgerliche.")
mc("Worum geht es in Schillers „Die Räuber“?", ["Franz Moor intrigiert gegen seinen Bruder Karl, der daraufhin Anführer einer Räuberbande wird.",
   "Ein Lehrling verzaubert einen Besen.", "Eine Königin wird hingerichtet.", "Ein Ritter holt einen Handschuh."], 0,
   "Die Brüder Karl und Franz Moor stehen für Freiheitsdrang und kalte Berechnung.",
   "Es geht um zwei Brüder.")
mc("Was ist der berühmteste Moment in „Wilhelm Tell“?", ["Tell muss einen Apfel vom Kopf seines Sohnes schießen.",
   "Tell schließt einen Pakt mit dem Teufel.", "Tell wird König von Frankreich.", "Tell schreibt Briefe an Lotte."], 0,
   "Der Landvogt Gessler zwingt ihn dazu, weil Tell den aufgestellten Hut nicht gegrüßt hat.",
   "Es geht um einen Apfel und eine Armbrust.")
mc("Wer spricht in „Wilhelm Tell“ den Satz „Durch diese hohle Gasse muß er kommen“?", ["Tell, der dort auf Gessler wartet",
   "Gessler", "Mephisto", "Karl Moor"], 0,
   "Tell lauert dem Landvogt in der hohlen Gasse bei Küssnacht auf. Das Zitat ist gemeinfrei und sehr bekannt.",
   "Er wartet dort mit der Armbrust.")
mc("Worum wettet Mephisto im „Faust“?", ["um Fausts Seele, falls Faust je einen Augenblick festhalten will",
   "um ein Pferd", "um einen Apfel", "um die Krone von Weimar"], 0,
   "Faust: „Werd ich zum Augenblicke sagen: / Verweile doch! du bist so schön! / Dann magst du mich in Fesseln schlagen“.",
   "Es geht um den Moment, in dem Faust zufrieden wäre.")
mc("Was beklagt Faust in seinem ersten Monolog („Da steh ich nun, ich armer Tor! / Und bin so klug als wie zuvor“)?",
   ["Trotz seines Studiums aller Wissenschaften erkennt er nicht, was die Welt im Innersten zusammenhält.",
    "Er hat sein Geld verloren.", "Er hat keine Freunde in Weimar.", "Er ist zu jung für die Universität."], 0,
   "Faust ist ein Gelehrter, der an den Grenzen des Wissens verzweifelt. Darum lässt er sich auf Mephisto ein.",
   "Faust ist ein Wissenschaftler.")
mc("Was ist die „Gretchenfrage“?", ["„Nun sag, wie hast du's mit der Religion?“ – eine heikle Gewissensfrage",
   "eine Frage nach dem Weg", "eine Rechenaufgabe", "die Frage nach der Uhrzeit"], 0,
   "Gretchen stellt sie Faust. Heute nennt man jede unangenehme Grundsatzfrage so.",
   "Gretchen fragt Faust nach seinem Glauben.")
mc("Wie beschreibt sich Mephisto selbst?", ["„Ein Teil von jener Kraft, / Die stets das Böse will und stets das Gute schafft.“",
   "„Ein armer Tor, so klug als wie zuvor.“", "„Der Vater mit seinem Kind.“", "„Ein einzig Volk von Brüdern.“"], 0,
   "Der Teufel ist bei Goethe Teil einer größeren Ordnung. Das Zitat ist gemeinfrei.",
   "Er spricht über Gut und Böse.")
mc("Welche Aussage über Fausts inneren Konflikt passt zum Vers „Zwei Seelen wohnen, ach! in meiner Brust“?",
   ["Faust ist zwischen irdischer Lust und dem Streben nach Höherem hin- und hergerissen.", "Faust hat einen Zwilling.",
    "Faust ist verliebt in zwei Frauen.", "Faust hat Herzprobleme."], 0,
   "Der Vers beschreibt die Zerrissenheit des Menschen zwischen Welt und Geist.")
mc("Welche Figur ist eine historische Person, über die Schiller ein Drama schrieb?", ["Maria Stuart", "Mephisto", "Gretchen", "Werther"], 0,
   "Maria Stuart war Königin von Schottland. Schiller zeigt in seinem Drama (1800) ihren Konflikt mit Elisabeth I.",
   "Sie war Königin von Schottland.")
multi("Welche Dramen stammen von Schiller?", ["Maria Stuart", "Wilhelm Tell", "Die Jungfrau von Orleans", "Iphigenie auf Tauris"], [0, 1, 2],
      "„Iphigenie auf Tauris“ ist von Goethe.", "Ein Drama ist von Goethe.")
multi("Welche Werke stammen von Goethe?", ["Faust", "Der Zauberlehrling", "Wilhelm Meisters Lehrjahre", "Die Räuber"], [0, 1, 2],
      "„Die Räuber“ ist Schillers erstes Drama. „Wilhelm Meisters Lehrjahre“ ist Goethes Bildungsroman.", "Ein Werk ist von Schiller.")
tf("Goethe war nicht nur Dichter, sondern in Weimar auch Minister und Theaterleiter.", True,
   "Richtig. Goethe leitete Bergbau, Finanzen und Straßenbau mit und war von 1791 bis 1817 Direktor des Weimarer Hoftheaters.")
tf("Schiller lebte länger als Goethe.", False,
   "Falsch. Schiller starb schon 1805 mit 45 Jahren, Goethe erst 1832 mit 82 Jahren.", "Vergleiche die Todesjahre 1805 und 1832.")
tf("Goethe und Schiller liegen beide in der Fürstengruft in Weimar.", True,
   "Richtig. Schillers Gebeine wurden 1827 dorthin gebracht, Goethe wurde 1832 dort beigesetzt. Ob alle Schiller-Gebeine echt sind, ist allerdings umstritten.")
tf("Die Weimarer Klassik will vor allem das Hässliche und Elende genau zeigen.", False,
   "Falsch. Das ist ein Ziel des Naturalismus. Die Klassik strebt nach Harmonie, Schönheit und Humanität.")
cloze("Goethe wurde 1749 in ___ geboren und starb 1832 in ___.", [["Frankfurt am Main", "Frankfurt"], ["Weimar"]],
      "Er lebte von 1775 bis zu seinem Tod in Weimar.", "Die zweite Stadt liegt in Thüringen.")
cloze("Schiller starb im Jahr ___ in Weimar.", [["1805"]], "Er wurde nur 45 Jahre alt. Goethe war tief erschüttert.",
      "Kurz nach 1800.")
cloze("Im Drama „Wilhelm Tell“ ist ___ der grausame Landvogt.", [["Gessler", "Geßler"]],
      "Hermann Gessler zwingt Tell zum Apfelschuss. Tell tötet ihn später in der hohlen Gasse.", "Sein Hut steht auf einer Stange.")
cloze("Im „Faust“ heißt der Teufel ___, die junge Frau, die Faust verführt, heißt ___.", [["Mephisto", "Mephistopheles"], ["Gretchen", "Margarete"]],
      "Die Gretchentragödie bildet einen großen Teil von „Faust I“.", "Die Frau wird auch Margarete genannt.")
short("Wie heißt der Herzog, der Goethe 1775 nach Weimar holte? (Vorname reicht)", ["Carl August", "Karl August", "Herzog Carl August"],
      "Carl August von Sachsen-Weimar-Eisenach war damals 18 Jahre alt und wurde Goethes Freund.", "Zwei Vornamen.")
short("Wie heißt Schillers Gedicht, das mit „Freude, schöner Götterfunken“ beginnt?", ["An die Freude"],
      "Schiller schrieb es 1785. Beethoven vertonte es in seiner 9. Sinfonie.")
short("Wie nennt man einen Roman, der die Entwicklung eines jungen Menschen zur reifen Persönlichkeit erzählt, wie „Wilhelm Meisters Lehrjahre“?",
      ["Bildungsroman", "Entwicklungsroman"], "Goethes Roman gilt als Muster des Bildungsromans.", "Es geht um Bildung.")
order("Bringe die Ereignisse aus Schillers Leben in die richtige Reihenfolge.",
      ["Geburt in Marbach (1759)", "Uraufführung der „Räuber“ in Mannheim (1782)", "Professor in Jena (1789)",
       "Beginn der Freundschaft mit Goethe (1794)", "Tod in Weimar (1805)"],
      "Schiller lebte nur 45 Jahre, schrieb aber sehr viel.", "Die Jahreszahlen helfen dir.")
order("Bringe Goethes Werke in die Reihenfolge ihres Erscheinens.",
      ["Götz von Berlichingen (1773)", "Die Leiden des jungen Werthers (1774)", "Iphigenie auf Tauris (1787)",
       "Faust. Der Tragödie erster Teil (1808)"],
      "Faust I erschien erst 1808. Goethe arbeitete fast sein ganzes Leben am Faust.", "Achte auf die Jahreszahlen.")
mc("Was steht vor dem Deutschen Nationaltheater in Weimar?", ["das Goethe-Schiller-Denkmal", "eine Statue Luthers",
   "ein Denkmal für Bach", "das Brandenburger Tor"], 0,
   "Das Denkmal (1857) zeigt die beiden Dichter nebeneinander mit einem gemeinsamen Lorbeerkranz.")
mc("Was ist das Ziel der „ästhetischen Erziehung“ nach Schiller?", ["Durch Kunst soll der Mensch frei und harmonisch werden.",
   "Kinder sollen nur Malen lernen.", "Schüler sollen Schönheitswettbewerbe gewinnen.", "Man soll ohne Gefühl handeln."], 0,
   "In seinen Briefen „Über die ästhetische Erziehung des Menschen“ (1795) sieht Schiller in der Kunst den Weg zur Freiheit.",
   "Ästhetik ist die Lehre vom Schönen.")
mc("Woran forschte Goethe neben dem Schreiben auch?", ["an Farben, Pflanzen und Gesteinen", "an Computern", "an Raumfahrt", "an Impfstoffen"], 0,
   "Goethe schrieb eine „Farbenlehre“ und wies beim Menschen den Zwischenkieferknochen nach. Er war vielseitig interessiert.")
mc("Welche Zeitschrift gab Schiller ab 1795 mit Beiträgen Goethes heraus?", ["„Die Horen“", "„Der Spiegel“", "„Die Zeit“", "„Der Sturm“"], 0,
   "„Die Horen“ waren ein Programm der Klassik. „Der Sturm“ war 100 Jahre später eine Zeitschrift des Expressionismus.",
   "Der Name stammt aus der griechischen Sage (Göttinnen der Jahreszeiten).")
mc("Was sind die „Xenien“?", ["kurze spöttische Verse, die Goethe und Schiller gemeinsam gegen Kritiker schrieben",
   "Schillers Briefe an seine Frau", "Goethes Reisetagebücher", "Opern von Mozart"], 0,
   "Die Xenien (1796) sind Zweizeiler (Distichen), mit denen beide ihre Gegner verspotteten.")
free("Erkläre in drei bis vier Sätzen, warum man Weimar um 1800 als Zentrum der deutschen Literatur bezeichnet.",
     "In Weimar lebten und arbeiteten Goethe und Schiller, die ab 1794 eng zusammenarbeiteten. Dort entstanden Werke der "
     "Weimarer Klassik wie „Wilhelm Tell“ und „Iphigenie auf Tauris“. Goethe leitete das Hoftheater, an dem Schillers Dramen "
     "uraufgeführt wurden. Auch Wieland und Herder wirkten in Weimar.",
     ["Goethe und Schiller und ihre Zusammenarbeit", "mindestens ein Werk", "sachlich und zusammenhängend formuliert"])


# ------------------------------------------------------------------ Drama (9/10)
SZENE = ("Küche, abends. LEA sitzt am Tisch, vor ihr liegt ein Brief. Der VATER kommt herein.\n"
         "VATER: Noch wach? (Er öffnet den Kühlschrank.)\n"
         "LEA: Die Zusage ist gekommen. Für das Auslandsjahr.\n"
         "VATER (schließt den Kühlschrank langsam): Ein ganzes Jahr.\n"
         "LEA: Du hast gesagt, ich soll mich bewerben.\n"
         "VATER: Ich habe gesagt, du kannst. (Pause.) Und wer hilft dann Oma beim Einkaufen?\n"
         "LEA (leise, zu sich): Immer ich.\n"
         "VATER: Was hast du gesagt?\n"
         "LEA: Nichts. (Sie faltet den Brief klein zusammen.) Ich sage morgen ab.\n"
         "VATER (zögert, legt ihr dann die Hand auf die Schulter): Warte. Schlaf erst mal drüber.")
topic("drama")
mc("Lies die Szene. Was ist „(Er öffnet den Kühlschrank.)“?", ["eine Regieanweisung (Nebentext)", "ein Monolog", "ein Botenbericht",
   "eine Pointe"], 0,
   "Regieanweisungen stehen meist in Klammern oder kursiv. Sie sagen, was die Figuren tun und wie sie sprechen.",
   "Dieser Text wird auf der Bühne nicht gesprochen.", text=SZENE)
mc("Lies die Szene. Wie nennt man Leas Äußerung „Immer ich.“, die der Vater nicht verstehen soll?",
   ["Beiseitesprechen", "Monolog", "Stichomythie", "Teichoskopie"], 0,
   "Beim Beiseitesprechen hört das Publikum, was die Figur denkt, die anderen Figuren aber nicht.",
   "Die Regieanweisung lautet „leise, zu sich“.", text=SZENE)
mc("Lies die Szene. Welcher Konflikt steht im Mittelpunkt?", ["Lea will ins Ausland, fühlt sich aber für die Familie verantwortlich.",
   "Lea und ihr Vater streiten über das Abendessen.", "Der Vater will ins Ausland gehen.", "Lea hat ihre Bewerbung vergessen."], 0,
   "Ein innerer Konflikt (eigener Wunsch gegen Pflichtgefühl) verbindet sich mit einem Konflikt zwischen Tochter und Vater.",
   text=SZENE)
mc("Lies die Szene. Was zeigt die Regieanweisung „(schließt den Kühlschrank langsam)“?",
   ["Der Vater ist von der Nachricht getroffen und braucht einen Moment.", "Der Kühlschrank ist kaputt.",
    "Der Vater hat Hunger.", "Der Vater freut sich sehr."], 0,
   "Regieanweisungen verraten oft Gefühle, die die Figuren nicht aussprechen (Subtext).", "Achte auf das Wort „langsam“.", text=SZENE)
mc("Lies die Szene. Was zeigt die Geste, dass Lea den Brief „klein zusammen“ faltet?",
   ["Sie gibt ihren Wunsch auf und macht ihn symbolisch klein.", "Sie will Papier sparen.", "Sie bastelt ein Origami.",
    "Sie will den Brief verschicken."], 0, "Gegenstände und Gesten können im Drama symbolisch wirken.", text=SZENE)
mc("Lies die Szene. Wie verändert sich die Lage mit dem letzten Satz des Vaters?",
   ["Er öffnet eine Tür: Vielleicht unterstützt er Lea doch.", "Er verbietet Lea das Auslandsjahr.",
    "Er geht wütend aus dem Raum.", "Nichts ändert sich."], 0,
   "Die Hand auf der Schulter und „Warte“ deuten eine Wende an. Das Ende bleibt offen.", "Achte auf seine Geste.", text=SZENE)
tf("Lies die Szene. Der Vater sagt klar, dass Lea nicht fahren darf.", False,
   "Falsch. Er sagt es nicht direkt. Seine Frage nach der Oma setzt Lea aber unter Druck. Das nennt man Subtext.",
   "Achte darauf, was er sagt und was er meint.", text=SZENE)
multi("Lies die Szene. Welche Merkmale eines Dramentextes findest du?", ["Figurennamen vor der Rede", "Regieanweisungen in Klammern",
      "Dialog", "einen Erzähler, der alles kommentiert"], [0, 1, 2],
      "Im Drama gibt es normalerweise keinen Erzähler. Die Handlung entsteht aus Rede und Handeln der Figuren.",
      "Im Drama fehlt etwas, das es in Romanen gibt.", text=SZENE)
match("Ordne die Fachbegriffe zu.",
      [["Haupttext", "die gesprochene Figurenrede"], ["Nebentext", "Regieanweisungen, Personenverzeichnis, Ortsangaben"],
       ["Dialog", "Wechselrede zwischen Figuren"], ["Monolog", "längere Rede einer Figur, die allein ist oder für sich spricht"]],
      "Haupt- und Nebentext zusammen bilden den Dramentext.", "Haupttext = was gesprochen wird.")
match("Ordne die Begriffe zu.",
      [["Akt (Aufzug)", "großer Abschnitt eines Dramas"], ["Szene (Auftritt)", "kleinerer Abschnitt, oft beim Auf- oder Abtritt einer Figur"],
       ["Exposition", "Einführung in Figuren, Ort und Konflikt"], ["Katastrophe", "tragischer Ausgang der Handlung"]],
      "Klassische Dramen haben meist fünf Akte.", "Exposition heißt Darlegung.")
order("Bringe die Stufen des klassischen Dramas nach Gustav Freytag in die richtige Reihenfolge.",
      ["Exposition", "steigende Handlung (erregendes Moment)", "Höhepunkt und Wendepunkt (Peripetie)",
       "fallende Handlung (retardierendes Moment)", "Katastrophe (in der Komödie: glückliche Lösung)"],
      "Diese Pyramide (1863) beschreibt das geschlossene Drama in fünf Akten.", "Der Höhepunkt liegt in der Mitte.")
mc("Was ist die Peripetie?", ["der Umschwung, an dem sich das Schicksal der Hauptfigur wendet", "die Einführung der Figuren",
   "das Ende des Stücks", "das Personenverzeichnis"], 0,
   "Peripetie kommt aus dem Griechischen und bedeutet Wendung. Sie liegt meist im 3. Akt.", "Das Wort bedeutet Wendung.")
mc("Was ist ein retardierendes Moment?", ["eine Verzögerung kurz vor der Katastrophe, die noch einmal Hoffnung weckt",
   "eine besonders schnelle Szene", "der erste Auftritt des Helden", "das Bühnenbild"], 0,
   "Retardieren heißt verzögern. Das Publikum hofft noch einmal, bevor das Unglück eintritt.", "Retardieren = verzögern.")
mc("Was ist Teichoskopie (Mauerschau)?", ["Eine Figur beschreibt ein Geschehen, das sie sieht, das Publikum aber nicht.",
   "eine Szene auf einer Burgmauer", "ein Gespräch zwischen zwei Mauern", "der Abbau der Kulissen"], 0,
   "So kann man Schlachten oder große Ereignisse zeigen, die auf der Bühne schwer darstellbar sind.",
   "Die Figur schaut z. B. von einer Mauer herab.")
mc("Was ist ein Botenbericht?", ["Eine Figur erzählt, was vorher woanders passiert ist.", "ein Brief im Programmheft",
   "eine Szene ohne Worte", "eine Kritik in der Zeitung"], 0,
   "Anders als bei der Mauerschau liegt das Geschehen beim Botenbericht schon in der Vergangenheit.")
mc("Was ist eine Stichomythie?", ["ein schneller Wechsel von Rede und Gegenrede, oft Vers für Vers", "ein langer Monolog",
   "eine Regieanweisung", "ein Lied am Ende"], 0,
   "Der schnelle Schlagabtausch zeigt Streit oder starke Spannung zwischen Figuren.", "Denke an ein Wortgefecht.")
mc("Wer ist der Protagonist eines Dramas?", ["die Hauptfigur, um die sich die Handlung dreht", "der Gegenspieler",
   "der Regisseur", "der Souffleur"], 0, "Der Gegenspieler heißt Antagonist.", "Proto- heißt erster.")
mc("Was zeigt eine Figurenkonstellation?", ["wie die Figuren zueinander stehen (Freunde, Gegner, Familie)", "wie viele Seiten das Stück hat",
   "wann das Stück geschrieben wurde", "welche Kostüme die Figuren tragen"], 0,
   "Man stellt sie oft als Schaubild mit Pfeilen dar.", "Konstellation = Anordnung.")
mc("Welche Merkmale hat eine Tragödie?", ["Die Hauptfigur gerät in einen unlösbaren Konflikt und scheitert meist.",
   "Alles endet mit einer Hochzeit.", "Es gibt keine Konflikte.", "Sie wird immer ohne Worte gespielt."], 0,
   "Tragödie = Trauerspiel. Das Gegenstück ist die Komödie (Lustspiel) mit glücklichem Ausgang.")
mc("Was ist eine Komödie?", ["ein Lustspiel, in dem Konflikte heiter gelöst werden", "ein Trauerspiel mit tödlichem Ende",
   "ein Roman in Briefen", "ein Gedicht mit 14 Versen"], 0,
   "Komödien leben von Verwechslungen, Witz und Übertreibung. Am Ende steht meist eine glückliche Lösung.")
mc("Was verlangte die Ständeklausel im älteren Drama?", ["In Tragödien durften nur hochgestellte Personen (Adlige, Könige) die Helden sein.",
   "Alle Figuren müssen Bürger sein.", "Schauspieler müssen stehen.", "Jedes Stück muss eine Klausur enthalten."], 0,
   "Das bürgerliche Trauerspiel (z. B. Lessing, Schiller) brach mit dieser Regel.", "Stand = gesellschaftliche Schicht.")
mc("Was sind die „drei Einheiten“ des klassischen Dramas?", ["Einheit von Ort, Zeit und Handlung",
   "Einheit von Autor, Regisseur und Schauspieler", "Einheit von Akt, Szene und Vers", "Einheit von Anfang, Mitte und Ende"], 0,
   "Die Handlung spielt an einem Ort, in kurzer Zeit (etwa einem Tag) und hat einen Handlungsstrang. Man beruft sich dabei auf Aristoteles.",
   "Wo? Wann? Was?")
match("Ordne die Merkmale der Dramenform zu.",
      [["geschlossenes Drama", "streng gebaut, fünf Akte, Einheit von Ort, Zeit und Handlung"],
       ["offenes Drama", "viele lose Szenen, wechselnde Orte, oft offenes Ende"]],
      "Goethes „Iphigenie“ ist geschlossen gebaut, Büchners „Woyzeck“ ist ein offenes Drama.",
      "Offen heißt: Die Form ist locker.")
mc("Was ist ein bürgerliches Trauerspiel?", ["eine Tragödie, deren Hauptfiguren aus dem Bürgertum stammen",
   "eine Komödie über Bürgermeister", "ein Roman über Steuern", "ein Theaterstück ohne Konflikt"], 0,
   "Lessings „Emilia Galotti“ und Schillers „Kabale und Liebe“ sind Beispiele.", "Gegenteil zur Ständeklausel.")
mc("Was wollte Bertolt Brecht mit dem epischen Theater erreichen?", ["Das Publikum soll nicht mitfühlen, sondern kritisch nachdenken.",
   "Das Publikum soll weinen und sich mit dem Helden ganz identifizieren.", "Das Theater soll nur unterhalten.",
   "Die Schauspieler sollen nie sprechen."], 0,
   "Brecht wollte zeigen, dass die Verhältnisse veränderbar sind. Darum durchbrach er die Illusion auf der Bühne.",
   "Episch heißt hier erzählend und distanziert.")
mc("Was ist der Verfremdungseffekt (V-Effekt)?", ["Bekanntes wird fremd gezeigt, damit man es neu betrachtet, z. B. durch Songs oder Spruchbänder",
   "ein Spezialeffekt mit Nebel", "eine fremde Sprache auf der Bühne", "ein Kostüm aus dem Ausland"], 0,
   "Schauspieler sprechen das Publikum an, Lieder unterbrechen die Handlung. So entsteht Distanz.", "Es geht um Distanz.")
match("Ordne zu: aristotelisches oder episches Theater?",
      [["Das Publikum fühlt mit dem Helden und erlebt eine Reinigung der Gefühle.", "aristotelisches Theater"],
       ["Songs unterbrechen die Handlung, das Publikum soll urteilen.", "episches Theater"]],
      "Aristoteles sprach von Katharsis (Reinigung) durch Jammer und Schaudern. Brecht setzte auf Distanz.",
      "Brecht ist der Vertreter des epischen Theaters.")
short("Wie heißt die Reinigung der Gefühle des Publikums, die nach Aristoteles die Tragödie bewirken soll?", ["Katharsis"],
      "Durch Jammer (Mitleid) und Schaudern (Furcht) sollen die Zuschauer innerlich gereinigt werden.", "Ein griechisches Wort mit K.")
short("Wie heißt der Gegenspieler der Hauptfigur?", ["Antagonist", "der Antagonist", "Gegenspieler"],
      "Protagonist und Antagonist stehen sich gegenüber.", "Anti = gegen.")
short("Wie heißt der erste Teil eines Dramas, der in Figuren, Ort, Zeit und Konflikt einführt?", ["Exposition", "die Exposition"],
      "Die Exposition liegt im ersten Akt.")
cloze("Ein klassisches Drama besteht meist aus fünf ___. Diese sind in kleinere ___ unterteilt.",
      [["Akten", "Aufzügen", "Akte", "Aufzüge"], ["Szenen", "Auftritten", "Auftritte"]],
      "Statt Akt sagt man auch Aufzug, statt Szene auch Auftritt.", "Akt und Szene.")
cloze("Spricht eine Figur allein auf der Bühne, nennt man das ___. Sprechen mehrere miteinander, heißt das ___.",
      [["Monolog"], ["Dialog"]], "Monos = allein, dia = zwischen.", "Mono- heißt allein.")
tf("Im Drama gibt es meistens einen Erzähler, der die Handlung kommentiert.", False,
   "Falsch. Das Drama zeigt die Handlung durch Rede und Handeln der Figuren. Ausnahmen gibt es im epischen Theater.")
tf("Eine Inszenierung ist die Umsetzung eines Dramentextes auf der Bühne durch Regie, Schauspieler und Bühnenbild.", True,
   "Richtig. Derselbe Text kann sehr unterschiedlich inszeniert werden.")
tf("Ein Monolog verrät oft die Gedanken und Gefühle einer Figur.", True,
   "Richtig. Im Monolog spricht die Figur offen aus, was sie bewegt, etwa Fausts Eingangsmonolog.")
tf("Die Katastrophe im Drama ist immer ein Naturereignis wie ein Erdbeben.", False,
   "Falsch. Katastrophe bedeutet hier Wendung zum Schlimmen, meist das Scheitern oder der Tod der Hauptfigur.")
mc("Welches Drama gilt als modernes Drama eines Schweizer Autors?", ["„Der Besuch der alten Dame“ von Friedrich Dürrenmatt",
   "„Wilhelm Tell“ von Friedrich Schiller", "„Faust“ von Goethe", "„Nathan der Weise“ von Lessing"], 0,
   "Dürrenmatt (1921–1990) nannte das Stück eine „tragische Komödie“. Schillers „Tell“ spielt zwar in der Schweiz, aber Schiller war Deutscher.",
   "Der Autor lebte im 20. Jahrhundert.")
mc("Worum geht es in Dürrenmatts „Der Besuch der alten Dame“?", ["Eine reiche Frau bietet ihrer verarmten Heimatstadt viel Geld, wenn jemand ihren früheren Geliebten tötet.",
   "Eine alte Dame besucht ihre Enkel zu Weihnachten.", "Ein Physiker flieht in eine Irrenanstalt.", "Ein König verliert sein Reich."], 0,
   "Das Stück zeigt, wie Geld die Moral einer ganzen Gemeinschaft zerstört.", "Es geht um Geld und Moral.")
mc("Worum geht es in Dürrenmatts „Die Physiker“?", ["Ein genialer Physiker versteckt sich in einer Nervenheilanstalt, damit seine Erfindungen nicht missbraucht werden.",
   "Schüler bauen eine Rakete.", "Ein Lehrer erklärt die Schwerkraft.", "Zwei Brüder streiten um ein Erbe."], 0,
   "Die Komödie (1962) fragt nach der Verantwortung der Wissenschaft. Am Ende kommt es zur schlimmstmöglichen Wendung.",
   "Es geht um Verantwortung der Wissenschaft.")
mc("Was ist eine Tragikomödie?", ["ein Stück, das tragische und komische Elemente verbindet", "eine Komödie mit Tieren",
   "eine Tragödie ohne Figuren", "ein Roman in Versen"], 0,
   "Man lacht und erschrickt zugleich. Viele moderne Dramen sind so gebaut.")
mc("Was verrät oft schon das Personenverzeichnis am Anfang eines Dramas?", ["Stand, Beruf und Beziehungen der Figuren",
   "das Ende der Handlung", "die Meinung des Regisseurs", "die Eintrittspreise"], 0,
   "Im Verzeichnis von „Kabale und Liebe“ sieht man schon den Gegensatz zwischen Adel und Bürgertum.")
mc("Was macht man bei einer Szenenanalyse?", ["Man ordnet die Szene ins Stück ein, beschreibt Inhalt und Gesprächsverlauf und deutet die Sprache und das Verhalten der Figuren.",
   "Man schreibt die Szene einfach ab.", "Man erfindet ein neues Ende.", "Man zählt die Wörter."], 0,
   "Wichtig sind Kontext, Gesprächsverlauf, Redeanteile, sprachliche Mittel und die Bedeutung für das ganze Stück.",
   "Es gibt mehrere Schritte.")
order("Bringe den Aufbau einer Szenenanalyse in die richtige Reihenfolge.",
      ["Einleitung: Titel, Autor, Entstehungsjahr, Thema", "Einordnung der Szene in den Handlungszusammenhang",
       "Inhalt und Gesprächsverlauf", "Analyse von Sprache, Gestik und Figurenverhalten", "Deutung und Bedeutung für das Drama"],
      "Vom Überblick zum Detail und schließlich zur Deutung.", "Zuerst kommt die Einleitung.")
multi("Was untersucht man bei der Analyse eines Dialogs?", ["Redeanteile: Wer spricht viel, wer wenig?", "Wer lenkt das Gespräch?",
      "Sprachliche Mittel und Tonfall", "die Schriftart der Buchausgabe"], [0, 1, 2],
      "Redeanteile und Gesprächssteuerung zeigen Machtverhältnisse zwischen Figuren.", "Eine Antwort hat mit dem Inhalt nichts zu tun.")
mc("Welche Aussage über ein analytisches Drama stimmt?", ["Die entscheidende Tat liegt vor Beginn der Handlung und wird nach und nach aufgedeckt.",
   "Es wird von Wissenschaftlern gespielt.", "Es hat keinen Konflikt.", "Es endet immer mit einer Hochzeit."], 0,
   "Kleists „Der zerbrochne Krug“ ist ein Beispiel: Im Gerichtsverfahren wird nach und nach enthüllt, dass der Richter selbst der Täter ist.",
   "Analyse heißt Auflösung, hier: Aufdeckung.")
mc("Was ist ein Requisit?", ["ein Gegenstand, den die Schauspieler auf der Bühne benutzen", "ein Kostüm aus Stoff",
   "die Regieanweisung am Anfang", "der Vorhang"], 0,
   "Requisiten wie der Brief in Leas Szene können eine wichtige Bedeutung tragen.", "Denke an den Brief in der Szene oben.")
mc("Was ist das erregende Moment?", ["das Ereignis, das den Konflikt in Gang setzt", "der letzte Satz des Stücks",
   "die Pause zwischen zwei Akten", "der Applaus"], 0,
   "Es folgt auf die Exposition und lässt die Handlung ansteigen. In Leas Szene wäre es die Zusage für das Auslandsjahr.",
   "Erregen heißt hier: in Bewegung setzen.")
short("Wie nennt man die Person, die eine Inszenierung leitet und den Schauspielern Anweisungen gibt?",
      ["Regisseur", "Regisseurin", "Regie", "der Regisseur", "die Regisseurin"],
      "Die Regie entscheidet, wie der Text auf der Bühne umgesetzt wird.", "Das Wort kommt aus dem Französischen.")
mc("Welches bürgerliche Trauerspiel schrieb Lessing 1772?", ["„Emilia Galotti“", "„Kabale und Liebe“", "„Die Räuber“", "„Woyzeck“"], 0,
   "Emilia, eine Bürgerstochter, gerät in die Gewalt eines Prinzen. „Kabale und Liebe“ ist von Schiller, „Woyzeck“ von Büchner.",
   "Die Titelfigur ist eine junge Frau.")
tf("Im Drama erschließt man den Charakter einer Figur vor allem aus dem, was sie sagt und tut.", True,
   "Richtig. Weil kein Erzähler kommentiert, charakterisieren sich die Figuren durch ihre Rede, ihr Verhalten und die Regieanweisungen.")
free("Erkläre mit eigenen Worten in drei bis vier Sätzen den Unterschied zwischen dem aristotelischen und dem epischen Theater.",
     "Im aristotelischen Theater soll sich das Publikum in die Figuren einfühlen und durch Furcht und Mitleid eine Katharsis "
     "erleben. Brechts episches Theater will dagegen Distanz schaffen. Durch Verfremdungseffekte wie Songs, Spruchbänder oder "
     "das direkte Ansprechen des Publikums sollen die Zuschauer kritisch nachdenken und erkennen, dass Verhältnisse veränderbar sind.",
     ["Einfühlung und Katharsis gegenüber Distanz", "mindestens ein Mittel des epischen Theaters", "eigene Worte, sachlich"])


# ------------------------------------------------------------------ Roman, Parabel, Satire (9/10)
PARABEL = ("In einem Dorf gab es einen einzigen Brunnen. Jeder durfte am Tag einen Eimer schöpfen, so hatten es die Alten "
           "bestimmt. Eines Sommers kam ein Mann mit zwei Eimern. „Wer soll es schon merken?“, sagte er. Am nächsten Tag "
           "kamen drei Nachbarn mit zwei Eimern, und bald trug jeder so viele, wie er schleppen konnte. Im August stand der "
           "Brunnen trocken. Die Leute versammelten sich am leeren Schacht und fragten einander, wer schuld sei. Jeder zeigte "
           "auf einen anderen. Nur ein Kind sagte: „Wir alle.“")
SATIRE = ("Die Stadt hat endlich ein Problem gelöst, das niemand hatte: Ab Montag braucht man für jede Parkbank eine "
          "Sitzgenehmigung. Der Antrag umfasst nur zwölf Seiten und kann bequem im Bürgeramt gestellt werden, dienstags von "
          "9 bis 9.30 Uhr. Wer ohne Genehmigung sitzt, darf gern stehen bleiben. Ein Sprecher erklärte stolz, man habe die "
          "Verwaltung damit noch bürgernäher gemacht. Tauben sind vorerst ausgenommen. Sie haben Widerspruch eingelegt.")
topic("roman_parabel")
mc("Lies den Text. Um welche Textsorte handelt es sich?", ["Parabel", "Sachtext", "Ballade", "Bewerbung"], 0,
   "Eine kurze, bildhafte Geschichte, die auf eine allgemeine Lehre über menschliches Verhalten zielt, ist eine Parabel.",
   "Die Geschichte steht für etwas anderes.", text=PARABEL)
mc("Lies den Text. Was ist die Bildebene der Parabel?", ["Dorfbewohner schöpfen einen Brunnen leer.",
   "Menschen gehen mit gemeinsamen Gütern rücksichtslos um.", "Wasser ist ein chemischer Stoff.", "Kinder sind klüger als Erwachsene."], 0,
   "Die Bildebene ist die erzählte Geschichte. Die Sachebene ist das, was damit gemeint ist.",
   "Die Bildebene ist das, was wörtlich erzählt wird.", text=PARABEL)
mc("Lies den Text. Was ist die Sachebene (die übertragene Bedeutung)?",
   ["Gemeinsame Güter gehen verloren, wenn jeder nur an sich denkt, und am Ende will niemand verantwortlich sein.",
    "Man sollte immer zwei Eimer mitnehmen.", "Brunnen sind im August immer leer.", "Alte Regeln sind immer falsch."], 0,
   "Man kann die Parabel z. B. auf Wasser, Wälder, das Klima oder einen gemeinsamen Klassenraum übertragen.",
   "Was lässt sich auf unser Leben übertragen?", text=PARABEL)
mc("Lies den Text. Welche Funktion hat der Satz des Kindes „Wir alle.“?", ["Er spricht die Lehre klar aus: Alle tragen Verantwortung.",
   "Er zeigt, dass das Kind frech ist.", "Er ist nur ein Scherz.", "Er nennt den Namen des Schuldigen."], 0,
   "Die Pointe am Schluss bringt die Sachebene auf den Punkt. Gerade das Kind sieht, was die Erwachsenen verdrängen.",
   "Er steht ganz am Ende.", text=PARABEL)
mc("Lies den Text. Was zeigt der Satz „Wer soll es schon merken?“?", ["Der Mann rechtfertigt einen kleinen Regelbruch, der Nachahmer findet.",
   "Der Mann ist sehr ehrlich.", "Der Mann ist neu im Dorf.", "Der Mann hat Angst vor dem Brunnen."], 0,
   "Kleine Regelbrüche verbreiten sich, wenn andere sie sehen. Daraus entsteht die Katastrophe.", text=PARABEL)
tf("Lies den Text. In der Parabel werden Ort und Figuren genau beschrieben, mit Namen und Jahreszahl.", False,
   "Falsch. Parabeln bleiben allgemein: „ein Dorf“, „ein Mann“, „ein Kind“. So lassen sie sich leicht übertragen.",
   "Achte darauf, ob Namen genannt werden.", text=PARABEL)
match("Ordne die Begriffe der Parabel zu.",
      [["Bildebene", "die erzählte Geschichte"], ["Sachebene", "die gemeinte allgemeine Bedeutung"],
       ["Tertium comparationis", "das Gemeinsame, das Bild und Sache verbindet"]],
      "Das Tertium comparationis (lateinisch: das Dritte des Vergleichs) ist der Vergleichspunkt.",
      "Tertium heißt das Dritte.")
mc("Welche berühmte Parabel steht in Lessings „Nathan der Weise“?", ["die Ringparabel", "die Brunnenparabel", "die Gretchenfrage",
   "die Erlkönig-Parabel"], 0,
   "Ein Vater hat drei gleiche Ringe für drei Söhne. Welcher Ring der echte ist, lässt sich nicht beweisen, ebenso wenig, welche der drei Religionen die wahre ist.",
   "Es geht um drei Ringe.")
mc("Welche Lehre zieht die Ringparabel?", ["Jede Religion soll sich durch gutes Handeln beweisen, statt die anderen zu verachten.",
   "Nur eine Religion ist wahr.", "Ringe sind wertvoller als Geld.", "Väter sollen keine Geschenke machen."], 0,
   "Der Richter rät den Söhnen, die Kraft ihres Rings durch Sanftmut und Liebe zu zeigen. Das ist ein Plädoyer für Toleranz.")
mc("Mit welchem Satz beginnt Franz Kafkas Parabel „Vor dem Gesetz“ (1915)?", ["„Vor dem Gesetz steht ein Türhüter.“",
   "„Es war einmal ein König.“", "„Da steh ich nun, ich armer Tor!“", "„Wer reitet so spät durch Nacht und Wind?“"], 0,
   "Ein Mann vom Lande wartet sein Leben lang vergeblich auf Einlass. Kafkas Parabeln lassen sich nicht eindeutig auflösen.",
   "Es geht um ein Gesetz und einen Wächter.")
tf("Kafkas Parabeln haben meist eine eindeutige Lehre, die am Ende klar ausgesprochen wird.", False,
   "Falsch. Moderne Parabeln wie Kafkas sind rätselhaft und offen. Mehrere Deutungen sind möglich.")
mc("Was unterscheidet eine Parabel von einer Fabel?", ["In der Parabel handeln meist Menschen, und die Lehre wird oft nicht ausgesprochen.",
   "In der Parabel sprechen immer Tiere.", "Die Parabel ist immer gereimt.", "Die Fabel hat keine Lehre."], 0,
   "Fabeln arbeiten mit Tieren und nennen die Moral meist am Ende ausdrücklich.", "Denke an Fuchs und Rabe.")
mc("Lies den Text. Welche Textsorte liegt vor?", ["Satire (in Form einer Glosse)", "Ballade", "Bewerbungsschreiben", "Sachtext ohne Wertung"], 0,
   "Die Übertreibung und der ironische Ton zeigen: Hier wird etwas verspottet, nämlich überflüssige Bürokratie.",
   "Kann das ernst gemeint sein?", text=SATIRE)
mc("Lies den Text. Was wird kritisiert?", ["übertriebene, bürgerferne Bürokratie", "Tauben in der Stadt", "zu viele Parkbänke",
   "zu lange Öffnungszeiten"], 0,
   "Die Sitzgenehmigung ist absurd. Satire übertreibt, damit man den Missstand erkennt.", text=SATIRE)
mc("Lies den Text. Welches Mittel steckt in „Der Antrag umfasst nur zwölf Seiten“?", ["Ironie", "Personifikation", "Alliteration", "Anapher"], 0,
   "„Nur“ ist ironisch gemeint: Zwölf Seiten sind sehr viel. Man meint das Gegenteil von dem, was man sagt.",
   "Ist „nur“ ernst gemeint?", text=SATIRE)
mc("Lies den Text. Welches Mittel ist „Sie haben Widerspruch eingelegt.“ über die Tauben?", ["Personifikation mit absurder Pointe",
   "Vergleich", "Euphemismus", "Rhetorische Frage"], 0,
   "Tauben handeln wie Bürger im Amt. Das macht die Lage lächerlich und bildet die Pointe.", text=SATIRE)
tf("Lies den Text. „Wer ohne Genehmigung sitzt, darf gern stehen bleiben“ ist ein Widerspruch, der die Absurdität zeigt.", True,
   "Richtig. Man kann nicht sitzen und stehen bleiben zugleich. Das Paradox macht die Regel lächerlich.", text=SATIRE)
multi("Welche Mittel sind typisch für Satire?", ["Übertreibung", "Ironie", "Spott über Missstände", "neutrale Faktenliste ohne Wertung"],
      [0, 1, 2], "Satire ist nie neutral. Sie will durch Lachen auf Missstände aufmerksam machen.", "Eine Antwort ist das Gegenteil von Satire.")
mc("Welches Ziel hat Satire?", ["Missstände durch Spott und Übertreibung sichtbar machen und kritisieren",
   "nur Fakten sachlich berichten", "ein Produkt verkaufen", "Kinder in den Schlaf wiegen"], 0,
   "Kurt Tucholsky schrieb 1919: „Was darf die Satire? Alles.“ Sie darf scharf sein, will aber etwas verbessern.")
match("Ordne die Begriffe zu.",
      [["Ironie", "Man sagt das Gegenteil von dem, was man meint."], ["Parodie", "Ein bekannter Text wird spöttisch nachgeahmt."],
       ["Glosse", "kurzer, pointierter Meinungsbeitrag in der Zeitung"], ["Karikatur", "Zeichnung, die übertreibt und kritisiert"]],
      "Alle vier Formen arbeiten mit Komik und Kritik.", "Eine Karikatur ist ein Bild.")
mc("Was ist ein Roman?", ["eine umfangreiche Erzählung in Prosa mit vielen Figuren und Handlungssträngen", "ein kurzes Gedicht",
   "ein Theaterstück in fünf Akten", "eine Zeitungsnachricht"], 0,
   "Romane sind länger und vielschichtiger als Novellen oder Kurzgeschichten.", "Prosa heißt: nicht in Versen.")
match("Ordne jeder Romanart ihr Merkmal zu.",
      [["Briefroman", "besteht aus Briefen einer oder mehrerer Figuren"], ["Bildungsroman", "zeigt die Reifung eines jungen Menschen"],
       ["historischer Roman", "spielt in einer vergangenen Zeit mit realen Ereignissen"],
       ["Dystopie", "entwirft eine erschreckende Zukunftsgesellschaft"]],
      "Goethes „Werther“ ist ein Briefroman, „Wilhelm Meisters Lehrjahre“ ein Bildungsroman.",
      "Eine Dystopie ist das Gegenteil einer Utopie.")
mc("Was ist eine Dystopie?", ["ein Roman über eine düstere, unfreie Zukunftsgesellschaft", "ein Liebesroman", "eine Tierfabel",
   "ein Reisebericht"], 0,
   "Bekannte Dystopien sind George Orwells „1984“ oder Ray Bradburys „Fahrenheit 451“. Sie warnen vor Entwicklungen der Gegenwart.",
   "Gegenteil von Utopie, der Vorstellung einer idealen Welt.")
mc("Was ist typisch für Science-Fiction?", ["Die Handlung spielt in einer technisch veränderten Zukunft oder Welt.",
   "Die Handlung spielt immer im Mittelalter.", "Es gibt nie Figuren.", "Sie ist immer gereimt."], 0,
   "Science-Fiction fragt: Was wäre, wenn …? Sie spielt mit wissenschaftlichen und technischen Möglichkeiten.")
match("Ordne die Begriffe der Zeitgestaltung zu.",
      [["Erzählzeit", "Zeit, die man zum Lesen braucht"], ["erzählte Zeit", "Zeitraum, über den sich die Handlung erstreckt"],
       ["Rückblende", "Sprung in die Vergangenheit der Handlung"], ["Vorausdeutung", "Hinweis auf etwas, das noch geschehen wird"]],
      "Wer Erzählzeit und erzählte Zeit vergleicht, erkennt, wo ein Text rafft oder dehnt.", "Erzählzeit = Lesezeit.")
match("Ordne zu: Wie verhalten sich Erzählzeit und erzählte Zeit?",
      [["zeitraffend", "Erzählzeit ist kürzer als die erzählte Zeit."], ["zeitdeckend", "Beide sind etwa gleich lang."],
       ["zeitdehnend", "Erzählzeit ist länger als die erzählte Zeit."]],
      "„Drei Jahre vergingen“ rafft. Ein Dialog ist etwa zeitdeckend. Gedanken in einer Sekunde ausführlich zu schildern, dehnt die Zeit.",
      "Raffen heißt zusammenfassen.")
mc("Welcher Satz ist zeitraffend erzählt?", ["Die nächsten zehn Jahre verbrachte sie in Hamburg.",
   "„Komm her“, sagte sie. „Nein“, antwortete er.", "In dieser einen Sekunde dachte sie an alles: an die Schule, den Hund, den Sommer …",
   "Er hob langsam die Hand, dann den Arm, dann den Blick."], 0,
   "Zehn Jahre werden in einem Satz zusammengefasst.", "Viel Zeit in wenigen Worten.")
match("Ordne die Erzählform zu.",
      [["Rahmenhandlung", "äußere Geschichte, in die eine andere eingebettet ist"], ["Binnenhandlung", "die eingebettete, innere Geschichte"]],
      "Storms „Der Schimmelreiter“ hat sogar mehrere Rahmen.", "Binnen heißt innen.")
mc("Was ist ein Leitmotiv?", ["ein Bild oder Satz, der im Text immer wiederkehrt und Bedeutung trägt", "die Hauptfigur",
   "der Titel eines Kapitels", "der Name des Verlags"], 0,
   "Ein wiederkehrendes Motiv, z. B. eine Farbe oder ein Gegenstand, verbindet Textstellen und lenkt die Deutung.",
   "Es leitet den Leser durch den Text.")
mc("Was ist ein auktorialer Erzähler?", ["ein allwissender Erzähler, der Gedanken aller Figuren kennt und kommentiert",
   "ein Erzähler, der nur Dialoge wiedergibt", "eine Figur, die in der Ich-Form erzählt", "der Autor selbst als Person"], 0,
   "Der auktoriale Erzähler steht über dem Geschehen, kann vor- und zurückblicken und sich an den Leser wenden.",
   "Auktor = Urheber; er weiß alles.")
mc("Was kennzeichnet personales Erzählen?", ["Man erlebt das Geschehen aus der Sicht einer Figur in der Er- oder Sie-Form, ohne Kommentar von außen.",
   "Der Erzähler weiß alles über alle.", "Es wird nur in der Ich-Form erzählt.", "Es gibt nur Dialoge."], 0,
   "Man sieht nur, was diese Figur wahrnimmt und denkt. Das erzeugt Nähe.", "Die Sicht ist an eine Person gebunden.")
mc("Was ist ein literarisches Porträt?", ["ein Text, der einen Menschen in wichtigen Zügen lebendig darstellt", "ein Foto im Buch",
   "eine Liste von Lebensdaten", "ein Gemälde im Museum"], 0,
   "Ein literarisches Porträt verbindet Fakten mit Szenen und Eindrücken, sodass die Person anschaulich wird.")
tf("Der Erzähler eines Romans ist dasselbe wie der Autor.", False,
   "Falsch. Der Erzähler ist eine vom Autor erfundene Instanz. Auch ein Ich-Erzähler ist nicht der Autor selbst.",
   "Ein Mann kann ein Buch mit einer Ich-Erzählerin schreiben.")
tf("Ein Roman kann mehrere Handlungsstränge haben, die nebeneinander herlaufen.", True,
   "Richtig. Das unterscheidet ihn oft von der Novelle, die sich auf ein Ereignis konzentriert.")
cloze("Eine Parabel hat eine ___ebene (die erzählte Geschichte) und eine ___ebene (die gemeinte Bedeutung).",
      [["Bild"], ["Sach"]], "Beim Deuten überträgt man die Bildebene auf die Sachebene.", "Bild und Sache.")
cloze("Die Satire arbeitet mit ___ und ___, um Missstände zu kritisieren.",
      [["Übertreibung", "Ironie", "Spott", "Überzeichnung"], ["Ironie", "Übertreibung", "Spott", "Überzeichnung"]],
      "Übertreibung, Ironie und Spott sind die Hauptwerkzeuge der Satire.", "Zwei typische Mittel genügen.")
cloze("Bei einer Rückblende springt die Erzählung in die ___. Bei einer Vorausdeutung weist sie in die ___.",
      [["Vergangenheit"], ["Zukunft"]], "Beides durchbricht die zeitliche Reihenfolge.", "Zurück und voraus.")
short("Wie heißt die bildhafte Erzählung, deren Lehre man durch Übertragen auf das eigene Leben erschließt?", ["Parabel", "die Parabel"],
      "Das Wort kommt vom Griechischen parabolé: Vergleich, Gleichnis.", "Gleichnis.")
short("Wie heißt die Stilform, bei der man das Gegenteil von dem sagt, was man meint?", ["Ironie", "die Ironie"],
      "„Na super!“ bei Regen ist ironisch.")
mc("Was ist der erste Schritt, um eine Parabel zu deuten?", ["die Bildebene genau erfassen: Wer handelt wie, und was passiert?",
   "sofort eine Moral erfinden", "den Autor im Internet suchen", "die Wörter zählen"], 0,
   "Erst wenn das Bild klar ist, sucht man Vergleichspunkte und überträgt sie auf die Sachebene.")
order("Bringe die Schritte der Parabeldeutung in die richtige Reihenfolge.",
      ["Bildebene erfassen", "auffällige Signale und Vergleichspunkte suchen", "auf die Sachebene übertragen",
       "Deutung am Text begründen"], "So entsteht eine nachvollziehbare Deutung.", "Zuerst das Bild verstehen.")
mc("Welche Aussage über Brechts „Geschichten vom Herrn Keuner“ stimmt?", ["Es sind kurze parabelhafte Texte, die zum Nachdenken anregen sollen.",
   "Es ist ein Liebesroman in Briefen.", "Es ist ein Drama in fünf Akten.", "Es sind Märchen für Kleinkinder."], 0,
   "Herr Keuner („keiner“) gibt kurze, überraschende Antworten. Die Texte sind parabelhaft und lehrhaft.",
   "Brecht wollte zum Denken anregen.")
mc("Welche Aufgabe passt zum produktiven Umgang mit einem Roman?", ["einen inneren Monolog einer Figur an einer Schlüsselstelle schreiben",
   "die Seitenzahlen addieren", "das Cover beschreiben", "den Preis des Buches vergleichen"], 0,
   "Produktive Aufgaben zeigen, ob man Figuren und Situation verstanden hat.")
mc("Was kennzeichnet einen Ich-Erzähler?", ["Eine Figur erzählt selbst in der 1. Person und weiß nur, was sie erlebt oder erfährt.",
   "Er kennt die Gedanken aller Figuren.", "Er ist immer der Autor.", "Er spricht nie über sich."], 0,
   "Der Ich-Erzähler ist Teil der Handlung. Seine Sicht ist begrenzt und manchmal auch unzuverlässig.", "Ich-Form.")
mc("Welcher Satz ist ironisch gemeint?", ["„Toll, schon wieder Regen am Wandertag!“", "„Morgen soll es regnen.“",
   "„Ich nehme einen Schirm mit.“", "„Der Wandertag fällt aus.“"], 0,
   "Wer sich über Regen am Wandertag ärgert, meint mit „toll“ das Gegenteil.", "Wer freut sich schon über Regen?")
match("Ordne jeder Romanart ihr Thema zu.",
      [["Kriminalroman", "Aufklärung eines Verbrechens"], ["Abenteuerroman", "gefährliche Reisen und Bewährungsproben"],
       ["Coming-of-Age-Roman", "Erwachsenwerden und erste große Entscheidungen"]],
      "Viele Jugendromane sind Coming-of-Age-Romane.", "Coming of Age heißt: erwachsen werden.")
mc("Was ist erlebte Rede?", ["Gedanken einer Figur in der 3. Person und im Präteritum, ohne Anführungszeichen",
   "wörtliche Rede in Anführungszeichen", "ein Gespräch zwischen zwei Figuren", "eine Rede vor Publikum"], 0,
   "Beispiel: „Morgen würde sie es ihm sagen. Ja, ganz bestimmt.“ Man ist nah an der Figur, ohne dass sie „ich“ sagt.",
   "Sie steht zwischen wörtlicher Rede und Erzählerbericht.")
mc("Woran erkennt man eine Glosse?", ["Sie ist kurz, subjektiv, ironisch zugespitzt und endet oft mit einer Pointe.",
   "Sie berichtet neutral nach den W-Fragen.", "Sie ist ein langer Roman.", "Sie ist immer gereimt."], 0,
   "Die Glosse ist eine Meinungsform der Zeitung. Der Text über die Sitzgenehmigung ist eine Glosse.", "Denke an den Text über die Parkbank.")
tf("Satire und Lüge sind dasselbe, weil beide nicht die Wahrheit sagen.", False,
   "Falsch. Die Satire übertreibt so, dass jeder es erkennen soll. Sie will durch die Übertreibung auf eine Wahrheit hinweisen.",
   "Die Übertreibung soll erkannt werden.")
free("Deute die Parabel vom Brunnen in drei bis vier Sätzen: Nenne Bild- und Sachebene und übertrage sie auf ein Beispiel aus der Gegenwart.",
     "Auf der Bildebene schöpfen die Dorfbewohner einen Brunnen leer, weil jeder mehr nimmt als erlaubt. Auf der Sachebene geht es "
     "darum, dass gemeinsame Güter zerstört werden, wenn jeder nur an den eigenen Vorteil denkt, und dass am Ende alle verantwortlich "
     "sind. Das lässt sich etwa auf Wasserknappheit oder Müll in der Natur übertragen. Das Kind spricht die Lehre aus: „Wir alle.“",
     ["Bildebene richtig", "Sachebene treffend", "passendes Gegenwartsbeispiel"], text=PARABEL)


# ------------------------------------------------------------------ Lyrik 9/10
BAHNSTEIG = ("Bahnsteig\n\n"
             "Du stehst am Gleis, der Zug fährt ein,\n"
             "ich halte deine Tasche fest.\n"
             "Wie kann ein Abschied leise sein,\n"
             "der nichts als Lärm im Herzen lässt?\n\n"
             "Die Türen piepen, schließen sich,\n"
             "dein Atem malt ans Glas ein Herz.\n"
             "Ich winke, doch du siehst nicht mich,\n"
             "und Gleis um Gleis zieht sich der Schmerz.\n\n"
             "Am Morgen leuchtet mein Display:\n"
             "„Bin gut zu Haus. Ich denk an dich.“\n"
             "Ich lese es, und das tut weh\n"
             "und gut zugleich. Und freut auch mich.")
WEBER = ("Im düstern Auge keine Thräne,\n"
         "Sie sitzen am Webstuhl und fletschen die Zähne:\n"
         "Deutschland, wir weben Dein Leichentuch,\n"
         "Wir weben hinein den dreifachen Fluch –\n"
         "Wir weben, wir weben!\n\n"
         "(Heinrich Heine: Die schlesischen Weber, 1844, spätere Fassung, Anfang; gemeinfrei)")
topic("lyrik_910")
mc("Lies das Gedicht. Welches Reimschema haben die Strophen?", ["Kreuzreim (abab)", "Paarreim (aabb)", "umarmender Reim (abba)",
   "kein Reim"], 0, "ein – sein, fest – lässt: Jeder zweite Vers reimt sich.", "Vergleiche Vers 1 mit Vers 3.", text=BAHNSTEIG)
mc("Lies das Gedicht. Welches Metrum hat der Vers „Du stehst am Gleis, der Zug fährt ein“?", ["Jambus (unbetont – betont)",
   "Trochäus (betont – unbetont)", "Daktylus (betont – unbetont – unbetont)", "Anapäst (unbetont – unbetont – betont)"], 0,
   "du STEHST am GLEIS der ZUG fährt EIN: Auf eine unbetonte folgt eine betonte Silbe. Es sind vier Hebungen.",
   "Lies laut und klopfe die betonten Silben mit.", text=BAHNSTEIG)
short("Lies das Gedicht. Wie viele Hebungen (betonte Silben) hat jeder Vers?", ["4", "vier"],
      "Das Gedicht ist in vierhebigen Jamben geschrieben, einem sehr häufigen Versmaß.", "Zähle in „ich HALte DEIne TAsche FEST“.",
      text=BAHNSTEIG)
mc("Lies das Gedicht. Welche Kadenz haben die Versenden?", ["männlich (stumpf): Sie enden auf einer betonten Silbe.",
   "weiblich (klingend): Sie enden auf einer unbetonten Silbe.", "Es gibt keine Versenden.", "Sie wechseln jedes Mal."], 0,
   "ein, fest, sein, lässt, sich, Herz … enden alle betont. Das wirkt knapp und bestimmt.",
   "Ist die letzte Silbe betont?", text=BAHNSTEIG)
mc("Lies das Gedicht. Zu welcher Art von Lyrik gehört es?", ["Liebeslyrik", "politische Lyrik", "Naturlyrik", "Ballade"], 0,
   "Es geht um den Abschied zweier Menschen, die sich lieben. Die Bahnsteig-Situation ist modern, das Thema uralt.",
   text=BAHNSTEIG)
mc("Lies das Gedicht. Welches Stilmittel steckt in „Wie kann ein Abschied leise sein, / der nichts als Lärm im Herzen lässt?“",
   ["Antithese (leise – Lärm) in einer rhetorischen Frage", "Alliteration", "Anapher", "Euphemismus"], 0,
   "Außen ist der Abschied leise, innen tobt der Schmerz. Der Gegensatz macht den inneren Aufruhr sichtbar.",
   "Achte auf die Gegensätze.", text=BAHNSTEIG)
mc("Lies das Gedicht. Was bedeutet „und Gleis um Gleis zieht sich der Schmerz“?",
   ["Mit jedem Meter, den der Zug wegfährt, wird der Abschiedsschmerz größer.", "Das lyrische Ich hat sich am Gleis verletzt.",
    "Der Zug hat Verspätung.", "Die Gleise sind kaputt."], 0,
   "Die räumliche Entfernung wird zum Bild für den wachsenden Schmerz. Das ist eine Metapher.", text=BAHNSTEIG)
mc("Lies das Gedicht. Welches Stilmittel findet sich zwischen „und das tut weh“ und „und gut zugleich“?",
   ["Enjambement (Zeilensprung)", "Zäsur", "Binnenreim", "Refrain"], 0,
   "Der Satz läuft über das Versende hinaus. So entsteht eine Pause, die die überraschende Wendung „und gut“ betont.",
   "Der Satz endet nicht am Versende.", text=BAHNSTEIG)
mc("Lies das Gedicht. Wie entwickelt sich die Stimmung?", ["vom Abschiedsschmerz zu einer Mischung aus Schmerz und Freude",
   "von Freude zu Wut", "sie bleibt durchgehend fröhlich", "von Langeweile zu Angst"], 0,
   "Die dritte Strophe bringt die Nachricht am Morgen: Es tut weh und ist zugleich schön.", "Vergleiche die erste und die letzte Strophe.",
   text=BAHNSTEIG)
tf("Lies das Gedicht. Das lyrische Ich ist die Person, die im Zug wegfährt.", False,
   "Falsch. Das lyrische Ich bleibt am Bahnsteig zurück und winkt. Das Du fährt weg.", text=BAHNSTEIG)
tf("Lies das Gedicht. Die Nachricht auf dem Display verbindet moderne Technik mit dem alten Thema Abschied.", True,
   "Richtig. Auch Gegenwartslyrik nimmt klassische Motive auf und gestaltet sie neu.", text=BAHNSTEIG)
mc("Lies den Auszug. Welche Art von Lyrik ist das?", ["politische Lyrik", "Liebeslyrik", "Naturlyrik", "Kinderlyrik"], 0,
   "Heine stellt sich auf die Seite der hungernden Weber, deren Aufstand 1844 niedergeschlagen wurde, und klagt die Zustände an.",
   "Es geht um Arbeit, Not und Deutschland.", text=WEBER)
mc("Lies den Auszug. Welches Stilmittel ist „Wir weben, wir weben!“?", ["Wiederholung (Geminatio)", "Vergleich", "Oxymoron", "Personifikation"], 0,
   "Die Wiederholung ahmt den eintönigen Takt des Webstuhls nach und klingt wie eine Drohung.",
   "Dieselben Wörter folgen direkt aufeinander.", text=WEBER)
mc("Lies den Auszug. Was ist mit „Deutschland, wir weben Dein Leichentuch“ gemeint?",
   ["Die Weber kündigen dem alten Deutschland den Untergang an.", "Die Weber stellen Bettwäsche her.",
    "Die Weber freuen sich auf ein Fest.", "Deutschland soll neue Kleider bekommen."], 0,
   "Das Leichentuch ist eine Metapher: Das bestehende Deutschland soll zu Grabe getragen werden.", text=WEBER)
mc("Lies den Auszug. Welches Bild zeigt die Wut der Weber besonders deutlich?", ["„fletschen die Zähne“", "„am Webstuhl“",
   "„Deutschland“", "„Im düstern Auge“"], 0,
   "Zähnefletschen ist eine drohende Geste, wie bei einem Tier, das sich wehrt.", text=WEBER)
tf("Lies den Auszug. „Thräne“ ist ein Rechtschreibfehler im Gedicht.", False,
   "Falsch. Das ist die Schreibweise von 1844. Bei Zitaten aus alten Texten übernimmt man die Originalschreibung.", text=WEBER)
match("Ordne jedem Versfuß sein Betonungsmuster zu (x = unbetont, X = betont).",
      [["Jambus", "xX"], ["Trochäus", "Xx"], ["Daktylus", "Xxx"], ["Anapäst", "xxX"]],
      "Merkhilfe: „Gedicht“ (ge-DICHT) ist ein Jambus, „Sonne“ (SON-ne) ein Trochäus.", "Der Jambus beginnt unbetont.")
match("Ordne jedem Wort seinen Versfuß zu.",
      [["Gedicht", "Jambus"], ["Sonne", "Trochäus"], ["Königin", "Daktylus"], ["Paradies", "Anapäst"]],
      "ge-DICHT, SON-ne, KÖ-ni-gin, pa-ra-DIES. Sprich die Wörter laut.", "Wo liegt die Betonung?")
match("Ordne jedem Reimschema seinen Namen zu.",
      [["aabb", "Paarreim"], ["abab", "Kreuzreim"], ["abba", "umarmender Reim"], ["aabccb", "Schweifreim"]],
      "Der Schweifreim kommt oft in Volksliedern vor.", "Beim umarmenden Reim umschließt a das Paar b.")
match("Ordne die Begriffe zu.",
      [["männliche Kadenz", "Vers endet auf betonter Silbe"], ["weibliche Kadenz", "Vers endet auf unbetonter Silbe"],
       ["Zäsur", "deutlicher Einschnitt innerhalb eines Verses"], ["Enjambement", "Satz läuft über das Versende hinaus"]],
      "Statt männlich und weiblich sagt man heute oft stumpf und klingend.", "Kadenz = Versschluss.")
mc("Wie ist ein Sonett gebaut?", ["14 Verse: zwei Quartette (je 4 Verse) und zwei Terzette (je 3 Verse)", "drei Strophen mit je 5 Versen",
   "beliebig viele Verse ohne Reim", "ein einziger langer Vers"], 0,
   "Das Sonett kam aus Italien. Im Barock war es besonders beliebt, später nutzten es z. B. Rilke und die Expressionisten.",
   "4 + 4 + 3 + 3.")
mc("Was ist ein Alexandriner?", ["ein sechshebiger Jambus mit einer Zäsur in der Mitte", "ein Gedicht über Alexander den Großen",
   "ein Kreuzreim", "ein Vers mit zwei Silben"], 0,
   "Er war das typische Versmaß im Barock, z. B. in Gryphius' Sonett „Es ist alles eitel“.", "Er hat sechs Hebungen.")
mc("Was ist Gedankenlyrik?", ["Lyrik, die über allgemeine Fragen wie Freiheit, Zeit, Wahrheit oder den Sinn des Lebens nachdenkt",
   "Lyrik ohne Gedanken", "Gedichte nur über Liebe", "Werbereime"], 0,
   "Schiller ist ein Meister der Gedankenlyrik. Auch moderne Gedichte stellen philosophische Fragen.",
   "Es geht um große Ideen.")
mc("Was unterscheidet politische Lyrik von anderer Lyrik?", ["Sie nimmt Stellung zu gesellschaftlichen Missständen und will oft aufrütteln.",
   "Sie muss von Politikern geschrieben sein.", "Sie hat immer genau vier Strophen.", "Sie handelt nur von Wahlen."], 0,
   "Politische Lyrik kritisiert, warnt oder ruft auf. Heines „Die schlesischen Weber“ ist ein bekanntes Beispiel.")
mc("Wer ist das lyrische Ich?", ["die Stimme, die im Gedicht spricht, nicht automatisch der Autor", "immer der Dichter selbst",
   "die Person, die das Gedicht vorliest", "der Verlag"], 0,
   "Das lyrische Ich ist eine Sprecherinstanz. Der Dichter kann z. B. auch aus Sicht eines Kindes oder Tieres schreiben.",
   "Vergleiche mit dem Erzähler im Roman.")
mc("Was ist Rollenlyrik?", ["Das lyrische Ich spricht erkennbar als eine bestimmte Figur, z. B. als Weber oder Soldat.",
   "Gedichte auf Papierrollen", "Gedichte für Theaterrollen", "Gedichte ohne Sprecher"], 0,
   "In Heines Gedicht sprechen die Weber selbst („wir weben“). Das ist Rollenlyrik.")
mc("Was ist ein Dinggedicht?", ["ein Gedicht, das einen Gegenstand oder ein Tier genau beschreibt und dabei tiefer deutet",
   "ein Gedicht über Möbel im Baumarkt", "ein Gedicht ohne Wörter", "ein Rätselgedicht"], 0,
   "Rilkes „Der Panther“ (1902) ist das bekannteste Beispiel: „Sein Blick ist vom Vorübergehn der Stäbe / so müd geworden, daß er nichts mehr hält.“",
   "Rilke beschreibt einen Panther im Käfig.")
mc("Was bedeutet in Rilkes „Der Panther“ der Vers „Sein Blick ist vom Vorübergehn der Stäbe / so müd geworden, daß er nichts mehr hält“ am ehesten?",
   ["Die Gefangenschaft hat das Tier innerlich leer und kraftlos gemacht.", "Der Panther braucht eine Brille.",
    "Der Panther schläft gleich ein.", "Die Stäbe sind zu dünn."], 0,
   "Das Bild zeigt den Verlust von Freiheit und Lebenskraft. Man kann es auch auf Menschen übertragen.")
mc("Was ist typisch für Poetry Slam?", ["Selbst geschriebene Texte werden in begrenzter Zeit vorgetragen, und das Publikum bewertet sie.",
   "Gedichte werden nur gedruckt, nie vorgetragen.", "Es dürfen nur Sonette vorgetragen werden.", "Der Vortrag dauert mehrere Stunden."], 0,
   "Beim Slam zählen Text und Vortrag. Requisiten und Musik sind meist verboten.", "Slam ist ein Wettbewerb.")
multi("Welche Merkmale können Poetry-Slam-Texte haben?", ["Rhythmus und Wiederholungen", "direkte Ansprache des Publikums",
      "Wortspiele und Pointen", "ein Personenverzeichnis wie im Drama"], [0, 1, 2],
      "Slam-Texte sind für das Ohr geschrieben. Ein Personenverzeichnis gibt es nur im Drama.", "Eine Antwort gehört zum Drama.")
mc("Welcher Vers enthält eine Alliteration?", ["„Wir weben, wir weben!“", "„Am Morgen leuchtet mein Display“",
   "„Ich lese es, und das tut weh“", "„Die Türen piepen, schließen sich“"], 0,
   "Bei „wir weben“ beginnen beide Wörter mit w. Die Alliteration verstärkt den Klang, die Wiederholung den Takt.",
   "Gleicher Anlaut aufeinanderfolgender Wörter.")
mc("Was ist ein unreiner Reim?", ["Die Reimwörter klingen nur ähnlich, z. B. „Höhe – Nähe“.", "ein Reim mit Schimpfwörtern",
   "ein Reim über Schmutz", "ein Reim in der Mitte des Verses"], 0,
   "ö und ä klingen ähnlich, aber nicht gleich. Bei „Herz – Schmerz“ dagegen stimmen alle Laute ab dem betonten Vokal überein: ein reiner Reim.",
   "Ähnlich, aber nicht gleich.")
mc("Was gehört in die Einleitung einer Gedichtinterpretation?", ["Titel, Autor, Erscheinungsjahr, Gedichtart und Thema",
   "die Beschreibung jedes einzelnen Reims", "die Lebensgeschichte des Autors in allen Einzelheiten", "eine Nacherzählung aller Strophen"], 0,
   "Oft folgt am Ende der Einleitung eine erste Deutungshypothese.", "Wer, was, wann, worüber?")
order("Bringe die Arbeitsschritte einer Gedichtinterpretation in eine sinnvolle Reihenfolge.",
      ["Gedicht mehrmals lesen und ersten Eindruck notieren", "Deutungshypothese formulieren",
       "Inhalt, Form und Sprache untersuchen", "Ergebnisse auf die Hypothese beziehen", "Schluss mit Gesamtdeutung"],
      "Die Hypothese wird am Text überprüft und am Ende bestätigt oder verändert.", "Die Hypothese kommt vor der genauen Untersuchung.")
mc("Was ist eine Deutungshypothese?", ["eine erste begründete Vermutung, was das Gedicht aussagen will", "eine Liste aller Reime",
   "die Meinung des Lehrers", "die Zusammenfassung des Lebenslaufs"], 0,
   "Sie wird im Hauptteil am Text überprüft. Beispiel: „Das Gedicht zeigt, dass Abschied Schmerz und Hoffnung zugleich bedeutet.“")
tf("Bei einer Gedichtinterpretation reicht es, Stilmittel aufzuzählen.", False,
   "Falsch. Man muss erklären, welche Wirkung sie haben und wie sie zur Aussage des Gedichts beitragen.",
   "Form und Inhalt gehören zusammen.")
tf("Das Metrum bestimmt man, indem man das Gedicht laut liest und auf die natürliche Wortbetonung achtet.", True,
   "Richtig. Die Betonung der Wörter (z. B. SON-ne) gibt das Muster vor.")
cloze("Ein Sonett besteht aus zwei ___ und zwei ___.", [["Quartetten", "Quartette"], ["Terzetten", "Terzette"]],
      "Quartett = vier Verse, Terzett = drei Verse.", "Lateinisch quattuor = vier, tres = drei.")
cloze("Bei einem ___ folgt auf eine unbetonte eine betonte Silbe. Beim ___ ist es umgekehrt.",
      [["Jambus"], ["Trochäus"]], "Jambus: xX, Trochäus: Xx.", "Gedicht ist ein Beispiel für den ersten Versfuß.")
cloze("Läuft ein Satz über das Versende hinaus in den nächsten Vers, nennt man das ___.", [["Enjambement", "Zeilensprung"]],
      "Das Enjambement kann Spannung oder Überraschung erzeugen.", "Französisch: überspringen.")
short("Wie nennt man ein feierliches, begeistertes Preisgedicht, oft in freien Rhythmen?", ["Hymne", "die Hymne"],
      "Goethes „Prometheus“ ist eine Hymne aus dem Sturm und Drang.", "Wie eine Nationalhymne, nur als Gedicht.")
short("Wie heißt ein Klagegedicht, das Trauer über Verlorenes ausdrückt?", ["Elegie", "die Elegie"],
      "Elegien sind traurig und nachdenklich, z. B. Rilkes „Duineser Elegien“.")
mc("Welcher Vers stammt aus Goethes Liebesgedicht „Willkommen und Abschied“?", ["„Es schlug mein Herz, geschwind zu Pferde!“",
   "„Freude, schöner Götterfunken“", "„Wir weben, wir weben!“", "„Vor dem Gesetz steht ein Türhüter.“"], 0,
   "Das Gedicht aus der Sturm-und-Drang-Zeit erzählt von einem nächtlichen Ritt zur Geliebten und dem Abschied am Morgen.",
   "Es geht um einen Ritt zur Geliebten.")
mc("Welche Wirkung hat ein Paarreim meistens?", ["Er wirkt geschlossen, eingängig und manchmal liedhaft.", "Er wirkt immer traurig.",
   "Er macht ein Gedicht unverständlich.", "Er hat keine Wirkung."], 0,
   "Wirkung hängt immer vom Zusammenhang ab. Paarreime findet man oft in Kinderreimen und Liedern.")
mc("Lies das Gedicht. Wie ist es äußerlich gebaut?", ["drei Strophen mit je vier Versen", "zwei Quartette und zwei Terzette",
   "vier Strophen mit je drei Versen", "eine einzige Strophe"], 0,
   "Drei Vierzeiler (Quartette) mit Kreuzreim. Ein Sonett hätte 14 Verse.", "Zähle Strophen und Verse.", text=BAHNSTEIG)
mc("Was ist ein Refrain (Kehrreim)?", ["ein Vers oder eine Versgruppe, die am Ende von Strophen wiederkehrt",
   "der erste Vers eines Gedichts", "ein Vers ohne Reim", "eine Pause beim Vortrag"], 0,
   "Refrains gibt es in Liedern, Balladen und politischer Lyrik. In Heines Gedicht endet jede Strophe mit „Wir weben, wir weben!“.",
   "Denke an Lieder.")
mc("Was ist ein Binnenreim?", ["ein Reim innerhalb eines Verses", "ein Reim am Versende", "ein Reim zwischen zwei Gedichten",
   "ein Reim nur aus Vokalen"], 0, "Beispiel: „Ich kam, ich sah, ich war so nah.“ Der Reim steht im Vers selbst.", "Binnen heißt innen.")
tf("Freie Rhythmen haben kein festes Metrum und meist keinen Reim.", True,
   "Richtig. Goethes Hymne „Prometheus“ ist in freien Rhythmen geschrieben. Trotzdem sind sie sorgfältig rhythmisch gestaltet.")
match("Ordne jeder Lyrikart ihr typisches Thema zu.",
      [["Naturlyrik", "Landschaft, Jahreszeiten, Natur als Spiegel der Seele"], ["Liebeslyrik", "Sehnsucht, Glück und Abschied"],
       ["politische Lyrik", "Kritik an gesellschaftlichen Missständen"], ["Gedankenlyrik", "Nachdenken über Freiheit, Zeit, Wahrheit"]],
      "Viele Gedichte verbinden mehrere Themen, z. B. Natur und Liebe.", "Gedankenlyrik ist philosophisch.")
free("Interpretiere die erste Strophe von „Bahnsteig“ in drei bis vier Sätzen. Gehe auf ein Stilmittel und seine Wirkung ein.",
     "In der ersten Strophe beschreibt das lyrische Ich den Moment, in dem der Zug einfährt und der Abschied naht. Es hält die "
     "Tasche fest, als wolle es das Du noch nicht gehen lassen. Die rhetorische Frage mit der Antithese „leise“ und „Lärm“ zeigt, "
     "dass der Abschied von außen ruhig wirkt, innen aber großen Schmerz auslöst.",
     ["Situation und Gefühl des lyrischen Ichs erfasst", "ein Stilmittel richtig benannt", "Wirkung erklärt"], text=BAHNSTEIG)


# ------------------------------------------------------------------ Erörtern und Argumentieren (9/10)
SCHULSTART = ("Später anfangen, besser lernen\n\n"
              "Viele Jugendliche sitzen um 7.30 Uhr im Unterricht und sind kaum wach. Schlafforscher erklären das mit der "
              "inneren Uhr: In der Pubertät verschiebt sie sich nach hinten, Jugendliche werden abends später müde. Ein "
              "späterer Schulbeginn um 8.30 Uhr wäre deshalb sinnvoll. Wer ausgeschlafen ist, lernt besser; das zeigen "
              "Studien aus mehreren Ländern. Natürlich gibt es Einwände: Busse müssten neu geplant werden, und der "
              "Nachmittag würde kürzer. Doch was nützt ein langer Nachmittag, wenn der Vormittag verschlafen wird? "
              "Die Schulen sollten den Mut haben, es auszuprobieren.")
topic("eroerterung")
mc("Lies den Text. Welche These vertritt die Verfasserin oder der Verfasser?", ["Ein späterer Schulbeginn wäre sinnvoll.",
   "Busse fahren zu früh.", "Jugendliche sollten früher ins Bett gehen.", "Nachmittagsunterricht sollte abgeschafft werden."], 0,
   "Die These ist die zentrale Behauptung, die der Text begründen will. Sie steht hier im dritten Satz.",
   "Welche Behauptung wird begründet?", text=SCHULSTART)
mc("Lies den Text. Welches Argument stützt die These?", ["Die innere Uhr verschiebt sich in der Pubertät nach hinten.",
   "Busse müssten neu geplant werden.", "Der Nachmittag würde kürzer.", "Die Schulen sollten mutig sein."], 0,
   "Das Argument begründet, warum Jugendliche früh am Morgen müde sind.", "Busse und Nachmittag sind Einwände.", text=SCHULSTART)
mc("Lies den Text. Welche Art von Argument ist der Hinweis auf „Schlafforscher“?", ["Autoritätsargument", "Erfahrungsargument",
   "Analogieargument", "Scheinargument"], 0,
   "Man beruft sich auf Fachleute. Das wirkt überzeugend, wenn die Experten wirklich zuständig sind.",
   "Wer wird als Quelle genannt?", text=SCHULSTART)
mc("Lies den Text. Welche Art von Beleg sind die „Studien aus mehreren Ländern“?", ["Faktenargument (empirischer Beleg)",
   "Gefühlsappell", "Analogie", "persönliche Erfahrung"], 0,
   "Studien liefern überprüfbare Daten. Besser wäre noch eine genaue Quellenangabe.", text=SCHULSTART)
mc("Lies den Text. Wie geht der Text mit Gegenargumenten um?", ["Er nennt Einwände und entkräftet sie mit einer rhetorischen Frage.",
   "Er verschweigt sie.", "Er übernimmt sie und ändert seine Meinung.", "Er beleidigt die Gegenseite."], 0,
   "„Natürlich gibt es Einwände …“ räumt sie ein, „Doch was nützt …?“ entkräftet sie. Das macht den Text glaubwürdiger.",
   "Achte auf „Natürlich“ und „Doch“.", text=SCHULSTART)
mc("Lies den Text. Welche Funktion hat der letzte Satz?", ["Er ist ein Appell an die Schulen.", "Er ist ein Gegenargument.",
   "Er ist ein Beispiel.", "Er nennt eine Quelle."], 0,
   "Am Schluss einer Argumentation steht oft eine Aufforderung oder ein Ausblick.", text=SCHULSTART)
mc("Lies den Text. Um welche Textsorte handelt es sich am ehesten?", ["Kommentar", "Nachricht", "Bericht", "Inhaltsangabe"], 0,
   "Der Text vertritt offen eine Meinung und begründet sie. Eine Nachricht würde neutral informieren.", text=SCHULSTART)
tf("Lies den Text. Die Verfasserin oder der Verfasser nennt genaue Namen und Jahreszahlen der Studien.", False,
   "Falsch. Es heißt nur „Studien aus mehreren Ländern“. In einer textgebundenen Erörterung kann man das kritisch anmerken.",
   text=SCHULSTART)
order("Lies den Text. Bringe die Teile seiner Argumentation in die richtige Reihenfolge.",
      ["Problem: Jugendliche sind morgens müde", "Erklärung: innere Uhr", "These: später beginnen", "Beleg: Studien",
       "Einwände und Entkräftung", "Appell"],
      "So ist der Kommentar aufgebaut: vom Problem über These und Begründung zum Appell.", text=SCHULSTART)
match("Ordne die Bausteine eines Arguments zu.",
      [["These", "Behauptung, die bewiesen werden soll"], ["Begründung", "Warum stimmt die These?"],
       ["Beleg oder Beispiel", "Tatsache, Zahl oder Fall, der die Begründung stützt"], ["Folgerung", "Rückbezug auf die These"]],
      "Ein vollständiges Argument verbindet These, Begründung und Beleg.", "Die These steht am Anfang.")
match("Ordne jeder Argumentart ein Beispiel zu.",
      [["Faktenargument", "Laut einer Umfrage nutzen 9 von 10 Jugendlichen täglich ein Smartphone."],
       ["Autoritätsargument", "Kinderärzte empfehlen mindestens neun Stunden Schlaf."],
       ["normatives Argument", "Jeder Mensch hat das Recht auf Bildung."],
       ["Erfahrungsargument", "Seit ich früher schlafen gehe, kann ich mich besser konzentrieren."],
       ["Analogieargument", "Wie ein Akku muss auch das Gehirn regelmäßig aufgeladen werden."]],
      "Normative Argumente berufen sich auf Werte und Normen, Analogien auf einen Vergleich.", "Normativ = auf Werte bezogen.")
match("Ordne zu: lineare oder dialektische Erörterung?",
      [["Welche Vorteile hat ein Schülerpraktikum?", "lineare Erörterung"],
       ["Sollte ein Schülerpraktikum Pflicht sein?", "dialektische Erörterung"]],
      "Eine Ergänzungsfrage (W-Frage) führt oft zur linearen, eine Entscheidungsfrage (Ja/Nein) zur dialektischen Erörterung.",
      "Bei Ja-Nein-Fragen wägt man ab.")
mc("Was ist eine dialektische Erörterung?", ["Man wägt Argumente dafür und dagegen ab und kommt zu einem begründeten Urteil.",
   "Man sammelt nur Argumente für eine Seite.", "Man fasst einen Text zusammen.", "Man erzählt eine Geschichte."], 0,
   "Dialektisch kommt vom Griechischen und meint das Abwägen von These und Gegenthese.", "Pro und Kontra.")
mc("Was ist eine lineare (steigernde) Erörterung?", ["Man entwickelt Argumente für eine Position und steigert sie bis zum stärksten.",
   "Man stellt Pro und Kontra gegenüber.", "Man gibt nur Beispiele ohne These.", "Man schreibt einen Brief."], 0,
   "Linear heißt: in einer Linie, in eine Richtung.", "Eine Richtung.")
match("Ordne die Gliederungsprinzipien der dialektischen Erörterung zu.",
      [["Sanduhrprinzip", "zuerst alle Gegenargumente, dann alle eigenen Argumente"],
       ["Pingpong-Prinzip", "Argument und Gegenargument wechseln sich ab"]],
      "Beim Sanduhrprinzip beginnt man mit dem stärksten Gegenargument und endet mit dem stärksten eigenen Argument.",
      "Die Sanduhr hat eine Engstelle in der Mitte.")
mc("Wo steht in einer steigernd aufgebauten Erörterung das stärkste Argument?", ["am Ende des Hauptteils", "ganz am Anfang der Einleitung",
   "im Schluss als neues Argument", "es wird weggelassen"], 0,
   "Was zuletzt gelesen wird, bleibt am besten im Gedächtnis.", "Was bleibt am besten hängen?")
mc("Was gehört in die Einleitung einer Erörterung?", ["ein Anlass oder aktueller Bezug, der zum Thema und zur Leitfrage hinführt",
   "das stärkste Argument", "die abschließende Meinung", "eine Liste aller Quellen"], 0,
   "Ein guter Einstieg ist z. B. eine aktuelle Meldung, eine Zahl oder ein Erlebnis. Am Ende steht die Leitfrage.")
mc("Was gehört in den Schluss einer Erörterung?", ["ein begründetes Fazit, eventuell ein Ausblick oder Kompromiss", "ein ganz neues Argument",
   "eine Wiederholung der Einleitung, Wort für Wort", "eine Geschichte ohne Bezug"], 0,
   "Neue Argumente gehören in den Hauptteil. Der Schluss fasst zusammen und bezieht Stellung.", "Kein neues Argument.")
order("Bringe die Arbeitsschritte beim Erörtern in die richtige Reihenfolge.",
      ["Thema und Leitfrage klären", "Stoff sammeln (Argumente, Beispiele)", "Argumente gewichten und ordnen",
       "Gliederung erstellen", "Erörterung schreiben", "Text überarbeiten"],
      "Wer gut plant, schreibt danach schneller und klarer.", "Zuerst muss klar sein, worum es geht.")
mc("Welcher Satz ist ein Scheinargument (Killerphrase)?", ["„Das haben wir schon immer so gemacht.“",
   "„Studien zeigen, dass Jugendliche morgens weniger aufnehmen.“", "„Der Lärmschutz ist gesetzlich vorgeschrieben.“",
   "„Kinderärzte empfehlen mehr Bewegung.“"], 0,
   "Gewohnheit ist keine Begründung. Killerphrasen sollen Diskussionen beenden, statt sie zu führen.",
   "Welcher Satz begründet nichts?")
mc("Welcher Satz greift die Person an statt ihres Arguments?", ["„Du bist doch erst 14, was weißt du schon?“",
   "„Dein Argument übersieht die Kosten.“", "„Gibt es dafür Belege?“", "„Das stimmt teilweise, aber …“"], 0,
   "Ein persönlicher Angriff (lateinisch: ad hominem) ist unfair und kein Argument.", "Es geht um das Alter, nicht um die Sache.")
mc("Welcher Satz ist eine unzulässige Verallgemeinerung?", ["„Alle Jugendlichen sind handysüchtig.“",
   "„Viele Jugendliche nutzen ihr Handy mehrere Stunden am Tag.“", "„Laut Umfrage nutzen 70 Prozent ein Tablet.“",
   "„In meiner Klasse hat jeder ein Handy.“"], 0,
   "„Alle“ ist fast nie zu belegen. Vorsichtige Formulierungen wie „viele“ oder genaue Zahlen sind sachlicher.",
   "Achte auf das Wort „alle“.")
mc("Welcher Konnektor leitet ein Gegenargument ein?", ["jedoch", "außerdem", "deshalb", "zum Beispiel"], 0,
   "jedoch, allerdings, dagegen, andererseits zeigen einen Gegensatz an.", "Gegensatz.")
match("Ordne jedem Konnektor seine Funktion zu.",
      [["außerdem", "fügt ein weiteres Argument an"], ["deshalb", "zieht eine Folgerung"], ["allerdings", "schränkt ein"],
       ["beispielsweise", "leitet einen Beleg ein"]],
      "Konnektoren machen den Gedankengang für den Leser sichtbar.", "Folgerung: daraus folgt …")
cloze("Ein vollständiges Argument besteht aus ___, Begründung und ___.", [["These", "Behauptung"], ["Beleg", "Beispiel", "Belegen", "Beispielen"]],
      "Das Beispiel oder der Beleg macht die Begründung anschaulich und überprüfbar.", "Behauptung und Beispiel.")
cloze("Bei der ___ Erörterung werden Pro- und Kontra-Argumente abgewogen. Bei der ___ Erörterung vertritt man eine Seite.",
      [["dialektischen", "dialektische"], ["linearen", "lineare", "steigernden", "steigernde"]],
      "Dialektisch = abwägend, linear = in eine Richtung steigernd.", "Pro und Kontra = dialektisch.")
cloze("Wer in einer Erörterung ein Gegenargument erst einräumt und dann widerlegt, ___ es.", [["entkräftet", "widerlegt"]],
      "Typische Formulierung: „Zwar …, aber …“.", "Man nimmt ihm die Kraft.")
mc("Welcher Satz entkräftet ein Gegenargument geschickt?", ["„Zwar kostet die Umstellung Geld, aber ausgeschlafene Schüler lernen effektiver.“",
   "„Die Umstellung kostet Geld.“", "„Geld ist egal.“", "„Wer an Geld denkt, hat keine Ahnung.“"], 0,
   "Das „zwar … aber“ erkennt den Einwand an und stellt ein stärkeres Argument dagegen.", "Zwar …, aber …")
mc("Was ist eine textgebundene Erörterung?", ["Man setzt sich mit der Argumentation eines vorgegebenen Textes auseinander.",
   "Man erörtert ohne Textvorlage.", "Man schreibt einen Text ab.", "Man bindet ein Buch."], 0,
   "Zuerst erfasst und analysiert man die Argumentation des Textes, dann prüft und bewertet man sie mit eigenen Argumenten.",
   "Es gibt eine Textvorlage.")
order("Bringe die Teile einer textgebundenen Erörterung in eine sinnvolle Reihenfolge.",
      ["Einleitung mit Angaben zum Text und Thema", "Wiedergabe der These und der Hauptargumente",
       "Analyse des Argumentationsaufbaus", "eigene Auseinandersetzung mit den Argumenten", "begründetes Fazit"],
      "Erst verstehen und darstellen, dann bewerten.", "Bewerten kommt nach dem Darstellen.")
mc("Wie gibt man die Position eines Autors in einer textgebundenen Erörterung wieder?", ["im Präsens und mit indirekter Rede oder redeeinleitenden Verben",
   "wörtlich und vollständig abgeschrieben", "in der Ich-Form des Autors", "im Futur"], 0,
   "Beispiel: „Der Verfasser behauptet, ein späterer Schulbeginn sei sinnvoll.“", "Konjunktiv I hilft.")
match("Ordne jeder argumentierenden Textsorte ihr Merkmal zu.",
      [["Kommentar", "Meinungsbeitrag zu einem aktuellen Ereignis in einer Zeitung"], ["Leserbrief", "Meinung eines Lesers zu einem Artikel"],
       ["Rezension", "Besprechung und Bewertung eines Buches, Films oder Spiels"], ["Plädoyer", "leidenschaftliches Eintreten für eine Sache"]],
      "Alle diese Textsorten verbinden Information und Wertung.", "Rezensionen bewerten Medien.")
multi("Was gehört in eine Rezension eines Buches?", ["kurze Inhaltsangabe ohne das Ende zu verraten", "Angaben zu Autor, Titel und Genre",
      "begründete Bewertung", "das komplette Ende mit allen Überraschungen"], [0, 1, 2],
      "Wer das Ende verrät (Spoiler), nimmt anderen die Spannung.", "Spoiler sind unbeliebt.")
mc("Was ist ein Gegentext?", ["ein Text, der zu einem vorhandenen Text die Gegenposition entwickelt", "ein Text, der gegen die Rechtschreibung verstößt",
   "eine Zusammenfassung", "ein Gedicht ohne Reim"], 0,
   "Gegentexte schärfen das eigene Urteil, weil man die andere Seite ernst nehmen muss.")
mc("Welche Leitfrage eignet sich für eine Erörterung?", ["„Sollten Hausaufgaben abgeschafft werden?“", "„Wie spät ist es?“",
   "„Wer hat den Faust geschrieben?“", "„Wie viele Einwohner hat Erfurt?“"], 0,
   "Eine Erörterungsfrage muss strittig sein. Fragen nach Fakten kann man nachschlagen.", "Man muss darüber streiten können.")
tf("In einer Erörterung sollte man auch die Gegenseite fair darstellen.", True,
   "Richtig. Wer Gegenargumente ernst nimmt und entkräftet, überzeugt stärker.")
tf("Persönliche Erfahrungen sind in Erörterungen immer die stärksten Argumente.", False,
   "Falsch. Einzelfälle lassen sich schlecht verallgemeinern. Fakten, Studien und Werte sind meist überzeugender.",
   "Ein Einzelfall ist nicht die Regel.")
tf("Ein Kompromiss kann ein gutes Fazit einer dialektischen Erörterung sein.", True,
   "Richtig. Man kann z. B. vorschlagen, einen späteren Schulbeginn erst an einigen Schulen zu testen.")
short("Wie heißt die zentrale Behauptung, die in einem Argument bewiesen werden soll?", ["These", "die These", "Behauptung"],
      "Sie wird durch Begründungen und Belege gestützt.", "Ein Wort mit T.")
short("Wie nennt man die Frage, die eine Erörterung beantworten soll?", ["Leitfrage", "Erörterungsfrage", "Themafrage", "Kernfrage"],
      "Sie steht am Ende der Einleitung.", "Sie leitet durch die ganze Erörterung.")
mc("Was ist ein Appell?", ["eine Aufforderung an die Leser, etwas zu tun oder zu denken", "eine Frage nach Fakten",
   "eine Zusammenfassung", "ein Gegenargument"], 0,
   "Appelle stehen oft am Schluss argumentierender Texte: „Probieren wir es aus!“")
mc("Welche Formulierung passt in eine sachliche Erörterung?", ["„Ein wichtiges Argument für längere Pausen ist die bessere Konzentration.“",
   "„Pausen sind voll mega!“", "„Wer gegen Pausen ist, ist doof.“", "„Ich finde halt Pausen gut, weil halt.“"], 0,
   "Erörterungen stehen in sachlicher Standardsprache. Umgangssprache und Beleidigungen schwächen die Argumentation.",
   "Achte auf den Ton.")
mc("Welche Aussage über Belege stimmt?", ["Gute Belege sind überprüfbar und stammen aus verlässlichen Quellen.",
   "Belege kann man frei erfinden, wenn sie gut klingen.", "Ein Beleg ist dasselbe wie eine Meinung.", "Belege braucht man nur im Schluss."], 0,
   "Erfundene Zahlen untergraben die Glaubwürdigkeit. Quellen sollten genannt werden.")
mc("Was ist eine Stellungnahme?", ["eine begründete Darstellung der eigenen Meinung zu einer Frage", "ein Protokoll einer Sitzung",
   "eine Inhaltsangabe", "eine Gegenstandsbeschreibung"], 0,
   "Sie ist kürzer als eine Erörterung und konzentriert sich auf die eigene Position.")
mc("Lies den Text. Welches Stilmittel ist „Doch was nützt ein langer Nachmittag, wenn der Vormittag verschlafen wird?“",
   ["rhetorische Frage", "Vergleich", "Alliteration", "Euphemismus"], 0,
   "Die Antwort steckt schon in der Frage: nichts. So wird der Einwand geschickt zurückgewiesen.",
   "Wird hier wirklich eine Antwort erwartet?", text=SCHULSTART)
mc("Was unterscheidet ein Argument von einer bloßen Meinung?", ["Ein Argument begründet eine Meinung nachvollziehbar.",
   "Ein Argument ist immer lauter.", "Eine Meinung ist immer falsch.", "Es gibt keinen Unterschied."], 0,
   "„Ich finde Pausen gut“ ist eine Meinung. „Pausen sind gut, weil sich das Gehirn erholt“ ist ein Argument.", "Was fehlt der Meinung?")
mc("Welche Einleitung für eine Erörterung zum Thema „Schuluniformen“ ist am besten?",
   ["„In Großbritannien tragen die meisten Schülerinnen und Schüler Uniform. Auch hierzulande wird darüber diskutiert. Sollten Schuluniformen eingeführt werden?“",
    "„Schuluniformen sind blöd, Ende.“", "„Erstens sind Uniformen teuer.“", "„Zum Schluss möchte ich sagen, dass …“"], 0,
   "Die gelungene Einleitung führt mit einem Bezug zum Thema hin und endet mit der Leitfrage.", "Anlass und Leitfrage.")
short("Wie heißt ein Argument, das sich auf allgemein anerkannte Werte wie Gerechtigkeit oder Freiheit beruft?",
      ["normatives Argument", "Wertargument", "normatives", "Normargument"],
      "Beispiel: „Alle Kinder sollen die gleichen Bildungschancen haben.“", "Norm = Regel, Wert.")
tf("In einer dialektischen Erörterung sollte man das stärkste Gegenargument verschweigen.", False,
   "Falsch. Wer starke Gegenargumente weglässt, wirkt einseitig. Besser ist es, sie zu nennen und zu entkräften.",
   "Fairness überzeugt.")
free("Schreibe einen kurzen Absatz (drei bis vier Sätze) für eine dialektische Erörterung zur Frage „Sollte es an Schulen ein Handyverbot geben?“. "
     "Nenne ein Argument dafür und ein Gegenargument und ziehe ein Fazit.",
     "Für ein Handyverbot spricht, dass Schülerinnen und Schüler sich in Pausen mehr unterhalten und bewegen, statt auf Bildschirme zu "
     "schauen. Allerdings ist das Handy auch ein Werkzeug, mit dem man im Unterricht recherchieren und lernen kann. Deshalb halte ich "
     "ein vollständiges Verbot für übertrieben; sinnvoller sind klare Regeln, wann das Handy genutzt werden darf.",
     ["ein begründetes Pro-Argument", "ein begründetes Kontra-Argument", "Fazit mit eigener Position", "sachlicher Stil und Konnektoren"])


# ------------------------------------------------------------------ Rechtschreibung und Zeichensetzung festigen (9/10)
topic("rs_910")
# Groß- und Kleinschreibung
cloze("Schreibe richtig (das Wort in Großbuchstaben): Wir treffen uns heute ___ (ABEND) im Park.", [["Abend"]],
      "Tageszeiten nach heute, gestern, morgen schreibt man groß: heute Abend, gestern Mittag.", "Es ist ein Nomen.", exact=True)
cloze("Schreibe richtig: Ich habe ___ (MONTAGS) immer Training.", [["montags"]],
      "Wochentage mit -s sind Adverbien und werden kleingeschrieben: montags, abends, nachts.", "Endet auf -s.", exact=True)
cloze("Schreibe richtig: Wir sehen uns am ___ (MONTAGABEND).", [["Montagabend"]],
      "Wochentag und Tageszeit werden zusammen- und großgeschrieben: am Montagabend.", "Mit „am“ davor ist es ein Nomen.", exact=True)
cloze("Schreibe richtig: Beim ___ (LESEN) vergesse ich die Zeit.", [["Lesen"]],
      "„beim“ (= bei dem) ist ein Signal für eine Nominalisierung. Das Verb wird zum Nomen.", "Achte auf das Wort davor.", exact=True)
cloze("Schreibe richtig: Im Urlaub habe ich etwas ___ (NEUES) gelernt.", [["Neues"]],
      "Nach etwas, nichts, viel, wenig, alles werden Adjektive nominalisiert und großgeschrieben.", "Signalwort „etwas“.", exact=True)
cloze("Schreibe richtig: Heute ist nichts ___ (BESONDERES) passiert.", [["Besonderes"]],
      "„nichts“ ist ein Signalwort für Nominalisierung: nichts Besonderes, nichts Neues.", "Signalwort „nichts“.", exact=True)
cloze("Schreibe richtig: Lea lief am ___ (SCHNELLSTEN).", [["schnellsten"]],
      "Superlative mit „am“ fragt man mit „wie?“. Sie bleiben klein: am schnellsten, am besten.", "Wie lief sie?", exact=True)
cloze("Schreibe richtig: Jonas war der ___ (ERSTE), der das Ziel erreichte.", [["Erste"]],
      "Nominalisierte Ordnungszahlen schreibt man groß: der Erste, die Letzte.", "Mit Artikel und ohne Nomen danach.", exact=True)
cloze("Schreibe richtig: Im ___ (ALLGEMEINEN) mag ich Gedichte.", [["Allgemeinen"]],
      "Die feste Wendung „im Allgemeinen“ schreibt man groß, ebenso „im Wesentlichen“.", "Im = in dem.", exact=True)
cloze("Schreibe richtig: Zum Grillen gab es echte ___ (THÜRINGER) Bratwurst.", [["Thüringer"]],
      "Ableitungen von Orts- und Ländernamen auf -er schreibt man immer groß: Thüringer Wald, Erfurter Dom.", "Endung -er.", exact=True)
cloze("Schreibe richtig: Die ___ (DEUTSCHE) Sprache hat viele Lehnwörter.", [["deutsche"]],
      "Hier ist „deutsch“ ein Adjektiv vor einem Nomen und wird kleingeschrieben. Groß nur in Namen: die Deutsche Bahn.",
      "Es steht vor dem Nomen „Sprache“.", exact=True)
cloze("Schreibe richtig: Sie unterhalten sich auf ___ (DEUTSCH).", [["Deutsch"]],
      "Nach Präpositionen wie „auf“ oder „in“ ist die Sprachbezeichnung ein Nomen: auf Deutsch, in Englisch.", "Nach „auf“.", exact=True)
mc("Welcher Satz ist richtig geschrieben?", ["Darf ich Sie etwas fragen?", "Darf ich sie etwas fragen? (an Frau Berger gerichtet)",
   "Darf Ich Sie etwas fragen?", "darf ich Sie etwas fragen?"], 0,
   "Die höfliche Anrede „Sie“ und alle Formen davon (Ihnen, Ihr) schreibt man groß.", "Höflichkeitsform.")
tf("In Briefen und E-Mails darf man „du“ und „dein“ klein- oder großschreiben.", True,
   "Richtig. Beides ist erlaubt. Die Höflichkeitsform „Sie“ muss dagegen immer großgeschrieben werden.")
# Getrennt- und Zusammenschreibung, Bindestrich
mc("Welche Schreibung ist richtig?", ["Wir wollen spazieren gehen.", "Wir wollen spazierengehen.", "Wir wollen Spazieren gehen.",
   "Wir wollen spazieren-gehen."], 0,
   "Verbindungen aus zwei Verben schreibt man getrennt: spazieren gehen, schwimmen lernen. Nur bei „kennenlernen“ ist auch Zusammenschreibung erlaubt.",
   "Verb + Verb.")
mc("Welche Schreibung ist richtig?", ["Ich fahre gern Rad.", "Ich fahre gern rad.", "Ich radfahre gern.", "Ich fahre gern-Rad."], 0,
   "Rad fahren schreibt man getrennt, das Nomen groß: Rad fahren, Auto fahren.", "Rad ist ein Nomen.")
cloze("Schreibe richtig: Wir werden uns bald ___ (WIEDERSEHEN).", [["wiedersehen"]],
      "„wiedersehen“ im Sinn von „erneut treffen“ schreibt man zusammen.", "Gemeint ist: sich erneut treffen.", exact=True)
cloze("Schreibe richtig: Hat ___ (IRGENDJEMAND) meinen Schlüssel gesehen?", [["irgendjemand"]],
      "Verbindungen mit „irgend-“ schreibt man zusammen: irgendjemand, irgendetwas, irgendwann.", "Ein Wort.", exact=True)
cloze("Schreibe richtig: Die Matheaufgabe ist mir nicht ___ (SCHWERGEFALLEN).", [["schwergefallen"]],
      "„schwerfallen“ im Sinn von „Mühe machen“ schreibt man zusammen.", "Übertragene Bedeutung.", exact=True)
cloze("Schreibe richtig: Das tut mir ___ (LEID).", [["leid"]],
      "In „leidtun“ ist „leid“ kein Nomen mehr: Es tut mir leid. Man schreibt klein und getrennt, im Infinitiv zusammen: leidtun.",
      "Kein Nomen.", exact=True)
spell("Wie schreibt man „ein Kurs in erster Hilfe“ als ein zusammengesetztes Nomen?", ["Erste-Hilfe-Kurs"],
      "Bei Zusammensetzungen aus Wortgruppen koppelt man alle Teile mit Bindestrichen durch: Erste-Hilfe-Kurs.",
      "Alle Teile werden mit Bindestrich verbunden.")
spell("Schreibe mit Ziffer: ein Mädchen, das zwölf Jahre alt ist, ist eine …", ["12-Jährige"],
      "Bei Ziffern steht ein Bindestrich: 12-Jährige (Nomen, groß), aber 12-jährig (Adjektiv, klein).", "Ziffer + Bindestrich.")
mc("Welche Schreibung ist richtig?", ["E-Mail", "Email", "E Mail", "e-mail"], 0,
   "Bei Einzelbuchstaben steht ein Bindestrich: E-Mail, T-Shirt, x-beliebig, U-Bahn.", "Einzelbuchstabe am Anfang.")
mc("Welche Schreibung ist richtig?", ["Lkw-Fahrer", "Lkwfahrer", "Lkw Fahrer", "lkw-Fahrer"], 0,
   "Bei Abkürzungen in Zusammensetzungen steht ein Bindestrich: Lkw-Fahrer (auch LKW-Fahrer), Kfz-Werkstatt.", "Abkürzung + Nomen.")
mc("Wo steht ein Ergänzungsstrich richtig?", ["Ein- und Ausgang", "Ein und Ausgang", "Ein- und -Ausgang", "Ein und -Ausgang"], 0,
   "Der Ergänzungsstrich zeigt, dass ein Wortteil eingespart wird: Eingang und Ausgang → Ein- und Ausgang.", "Ein Teil wird gespart.")
# Worttrennung
mc("Welche Worttrennung ist richtig?", ["Zu-cker", "Zuc-ker", "Zuck-er", "Z-ucker"], 0,
   "ck wird nicht getrennt, es kommt ganz auf die neue Zeile: Zu-cker, Bä-cker.", "ck bleibt zusammen.")
mc("Welche Worttrennung ist richtig?", ["Kis-te", "Ki-ste", "Kist-e", "K-iste"], 0,
   "st wird getrennt wie andere Konsonanten: Kis-te, Fens-ter. Früher galt „Trenne nie st“, das ist seit 1996 abgeschafft.",
   "Seit der Reform wird st getrennt.")
mc("Welche Worttrennung ist falsch?", ["A-bend", "Abend (nicht getrennt)", "Mor-gen", "Was-ser"], 0,
   "Ein einzelner Vokal am Wortanfang wird nicht abgetrennt. „Abend“ bleibt deshalb ungetrennt.", "Einzelner Buchstabe am Anfang.")
mc("Wie trennt man „Hausaufgabe“ richtig?", ["Haus-auf-ga-be", "Hau-sauf-ga-be", "Haus-au-fga-be", "Ha-us-auf-ga-be"], 0,
   "Zusammensetzungen trennt man zuerst zwischen ihren Bestandteilen, dann nach Sprechsilben.", "Haus + auf + gabe.")
# Laut-Buchstaben-Zuordnung
cloze("Setze „das“ oder „dass“ ein: Ich hoffe, ___ das Wetter hält. Das Buch, ___ ich lese, ist spannend.",
      [["dass"], ["das"]],
      "„dass“ ist eine Konjunktion. „das“ als Relativpronomen kann man durch „welches“ ersetzen.", "Ersatzprobe mit „welches“.", exact=True)
cloze("Setze „das“ oder „dass“ ein: ___ du kommst, freut mich. Ist ___ dein Fahrrad?", [["Dass"], ["das"]],
      "Am Satzanfang leitet „Dass“ hier einen Nebensatz ein. „das“ im zweiten Satz ist ein Demonstrativpronomen (ersetzbar durch „dies“).",
      "Erster Buchstabe am Satzanfang groß.", exact=True)
cloze("Ergänze s, ss oder ß: Die Stra___e ist na___ und ein bi___chen glatt.", [["ß"], ["ss"], ["ss"]],
      "Nach langem Vokal oder Doppellaut ß (Straße), nach kurzem Vokal ss (nass, bisschen).", "Ist der Vokal davor lang oder kurz?", exact=True)
cloze("Ergänze s, ss oder ß: Wir grü___en euch. Der Flu___ ist breit. Das Ergebni___ ist gut.", [["ß"], ["ss"], ["s"]],
      "grüßen (langes ü), Fluss (kurzes u), Ergebnis (Plural: Ergebnisse, im Singular aber nur ein s).", "Ergebnis endet mit einem s.", exact=True)
cloze("Setze „seit“ oder „seid“ ein: ___ wann ___ ihr schon hier?", [["Seit"], ["seid"]],
      "„seit“ ist zeitlich (seit gestern), „seid“ ist eine Form von „sein“ (ihr seid).", "Zeit oder Verb?", exact=True)
cloze("Setze „wider“ oder „wieder“ ein: Ich habe keinen ___spruch und hole das Buch ___.", [["Wider"], ["wieder"]],
      "„wider“ heißt gegen (Widerspruch), „wieder“ heißt erneut (wiederholen).", "gegen oder erneut?", exact=True)
cloze("Setze „end“ oder „ent“ ein: ___lich sind wir am Ziel. Wir gehen den Fluss ___lang.", [["End"], ["ent"]],
      "„end-“ hat mit Ende zu tun (endlich), „ent-“ ist eine Vorsilbe (entlang, entdecken).", "Hat es mit Ende zu tun?", exact=True)
cloze("Setze „tot“ oder „tod“ ein: Ich bin ___müde. Wir haben uns ___gelacht.", [["tod"], ["tot"]],
      "Bei Adjektiven bedeutet „tod-“ sehr (todmüde, todernst). Bei Verben steht „tot“ (totlachen, totschlagen).", "Adjektiv oder Verb?", exact=True)
spell("Schreibe das Fremdwort richtig: Musik hat einen guten R…", ["Rhythmus"],
      "Rhythmus kommt aus dem Griechischen: rh, y und th. Merkhilfe: zweimal h.", "rh – y – th.")
spell("Schreibe das Fremdwort für „Gespräch, in dem man Meinungen austauscht“ richtig: D…", ["Diskussion"],
      "Wörter auf -sion und -tion: Diskussion, Information. Nach kurzem u: ss.", "-ssion.")
spell("Schreibe das Fremdwort richtig: die Stimmung, die in einem Raum herrscht: A…", ["Atmosphäre"],
      "Atmosphäre: griechisch atmos (Dampf) und sphaira (Kugel). Mit ph und ä.", "ph und ä.")
match("Ordne jeder Vorsilbe aus dem Lateinischen oder Griechischen ihre Bedeutung zu.",
      [["anti- (Antibiotikum)", "gegen"], ["pro- (Protest)", "für, vor"], ["prä- (Prävention)", "vorher, voraus"]],
      "Wer die Vorsilben kennt, versteht viele Fremdwörter.", "Ein Antibiotikum wirkt gegen Bakterien.")
# Zeichensetzung
mc("In welchem Satz steht das Komma richtig?", ["Ich gehe früh ins Bett, um morgen fit zu sein.",
   "Ich gehe früh, ins Bett um morgen fit zu sein.", "Ich gehe früh ins Bett um, morgen fit zu sein.",
   "Ich, gehe früh ins Bett um morgen fit zu sein."], 0,
   "Infinitivgruppen mit um, ohne, statt, anstatt, außer, als werden immer durch Komma abgetrennt.", "„um … zu“.")
mc("In welchem Satz steht das Komma richtig?", ["Er verließ den Raum, ohne ein Wort zu sagen.", "Er verließ, den Raum ohne ein Wort zu sagen.",
   "Er verließ den Raum ohne, ein Wort zu sagen.", "Er verließ den Raum ohne ein Wort, zu sagen."], 0,
   "„ohne … zu“ verlangt ein Komma vor der Infinitivgruppe.", "„ohne … zu“.")
mc("Welcher Satz ist richtig gesetzt?", ["Herr Berg, unser Klassenlehrer, kommt heute später.", "Herr Berg unser Klassenlehrer, kommt heute später.",
   "Herr Berg, unser Klassenlehrer kommt heute später.", "Herr Berg unser, Klassenlehrer kommt heute später."], 0,
   "Eine nachgestellte Apposition wird in Kommas eingeschlossen: vorne und hinten.", "Die Apposition braucht zwei Kommas.")
mc("Welcher Satz ist richtig gesetzt?", ["Lea, kommst du mit ins Kino?", "Lea kommst du, mit ins Kino?", "Lea kommst du mit, ins Kino?",
   "Lea kommst du mit ins, Kino?"], 0, "Eine Anrede wird durch Komma abgetrennt.", "Lea wird angesprochen.")
mc("Welcher Satz ist richtig gesetzt?", ["Ich wollte kommen, aber der Bus fiel aus.", "Ich wollte kommen aber, der Bus fiel aus.",
   "Ich wollte, kommen aber der Bus fiel aus.", "Ich wollte kommen aber der Bus, fiel aus."], 0,
   "Vor entgegensetzenden Konjunktionen wie aber, sondern, doch steht ein Komma.", "Vor „aber“.")
mc("Welcher Satz ist richtig gesetzt?", ["Ben hatte die Idee, ein Theaterstück zu schreiben.",
   "Ben hatte die Idee ein, Theaterstück zu schreiben.", "Ben, hatte die Idee ein Theaterstück zu schreiben.",
   "Ben hatte, die Idee ein Theaterstück zu schreiben."], 0,
   "Hängt die Infinitivgruppe von einem Nomen ab (die Idee), muss ein Komma stehen.", "Die Infinitivgruppe erklärt „die Idee“.")
mc("Welcher Satz ist richtig gesetzt?", ["„Komm schnell!“, rief Mia.", "„Komm schnell!“ rief Mia.", "„Komm schnell“! rief Mia.",
   "„Komm schnell!, “ rief Mia."], 0,
   "Folgt der Begleitsatz nach der wörtlichen Rede, steht nach dem schließenden Anführungszeichen ein Komma, auch nach ! oder ?.",
   "Komma nach dem Anführungszeichen.")
mc("Welcher Satz ist richtig gesetzt?", ["Ich mag Obst, besonders Äpfel und Birnen.", "Ich mag Obst besonders, Äpfel und Birnen.",
   "Ich mag, Obst besonders Äpfel und Birnen.", "Ich mag Obst besonders Äpfel, und Birnen."], 0,
   "Nachgestellte Zusätze mit besonders, vor allem, und zwar, nämlich werden mit Komma abgetrennt.", "Ein Zusatz wird angehängt.")
tf("In „Er versprach zu kommen.“ muss ein Komma stehen.", False,
   "Falsch. Bei einem bloßen Infinitiv mit zu ohne Signalwort ist das Komma freigestellt. Man darf es setzen, muss aber nicht.",
   "Kein „um“, „ohne“, kein Nomen, kein Verweiswort.")
tf("Zwischen zwei Hauptsätzen, die mit „und“ verbunden sind, darf man ein Komma setzen, muss aber nicht.", True,
   "Richtig. „Ich lese(,) und sie malt.“ Das Komma kann die Gliederung deutlicher machen.")
tf("Vor „dass“ steht immer ein Komma, wenn es einen Nebensatz einleitet.", True,
   "Richtig. Nebensätze werden vom Hauptsatz durch Komma abgetrennt: Ich weiß, dass du recht hast.")
mc("Welches Satzzeichen passt am besten: „Zum Ausflug brauchst du drei Dinge ___ Wasser, Brot und Sonnencreme.“?",
   ["einen Doppelpunkt", "ein Fragezeichen", "ein Semikolon", "ein Ausrufezeichen"], 0,
   "Vor einer angekündigten Aufzählung steht ein Doppelpunkt.", "Die Aufzählung wird angekündigt.")
mc("Wofür verwendet man das Semikolon (Strichpunkt)?", ["um gleichrangige Sätze stärker als mit Komma, aber schwächer als mit Punkt zu trennen",
   "am Ende jeder Frage", "vor wörtlicher Rede", "nur in Mathematik"], 0,
   "Beispiel: „Die Sonne schien; trotzdem blieben wir drinnen.“ Das Semikolon ist ein Zeichen zwischen Komma und Punkt.")
free("Erkläre einer Mitschülerin in zwei bis drei Sätzen, wann man bei einer Infinitivgruppe ein Komma setzen muss. Nenne ein Beispiel.",
     "Ein Komma muss stehen, wenn die Infinitivgruppe mit um, ohne, statt, anstatt, außer oder als eingeleitet wird, wenn sie von "
     "einem Nomen abhängt oder wenn ein Verweiswort wie „es“ oder „daran“ auf sie hinweist. Beispiel: „Ich lerne viel, um die "
     "Prüfung zu bestehen.“ Bei einem bloßen „zu“-Infinitiv ohne solche Signale ist das Komma freigestellt.",
     ["mindestens zwei Regeln richtig", "richtiges Beispiel", "verständlich erklärt"])


# ------------------------------------------------------------------ Bewerbung (9)
ANSCHREIBEN = ("Bewerbung um ein Schülerpraktikum vom 2. bis 13. März\n\n"
               "Sehr geehrte Frau Grünwald,\n\n"
               "auf Ihrer Internetseite habe ich gelesen, dass Ihre Gärtnerei Praktikumsplätze für Schülerinnen und Schüler anbietet. "
               "Ich besuche die 9. Klasse eines Gymnasiums und möchte den Beruf des Gärtners kennenlernen.\n\n"
               "Seit drei Jahren kümmere ich mich um das Hochbeet unserer Schule und habe dort gelernt, Gemüse zu säen, zu pflegen "
               "und zu ernten. Die Arbeit an der frischen Luft macht mir Spaß, und ich packe gern mit an. In Biologie gehören "
               "Pflanzen zu meinen Lieblingsthemen.\n\n"
               "Über eine Einladung zu einem persönlichen Gespräch freue ich mich sehr.\n\n"
               "Mit freundlichen Grüßen\n"
               "Jonas Weber\n\n"
               "Anlagen: Lebenslauf, letztes Zeugnis")
topic("bewerbung")
mc("Lies das Anschreiben. Was steht in der Betreffzeile?", ["worum es geht: Bewerbung um ein Praktikum mit Zeitraum",
   "die Adresse der Gärtnerei", "eine Begrüßung", "das Wort „Betreff“ mit Doppelpunkt"], 0,
   "Die Betreffzeile nennt knapp den Anlass. Das Wort „Betreff“ selbst schreibt man heute nicht mehr davor.",
   "Sie steht über der Anrede.", text=ANSCHREIBEN)
mc("Lies das Anschreiben. Warum beginnt „auf Ihrer Internetseite …“ mit einem kleinen Buchstaben?",
   ["Nach der Anrede mit Komma geht der Satz klein weiter.", "Das ist ein Fehler.", "Weil es eine Überschrift ist.",
    "Weil Internetseiten immer kleingeschrieben werden."], 0,
   "Die Anrede endet mit Komma, der Brieftext ist die Fortsetzung des Satzes. Nomen bleiben natürlich groß.",
   "Achte auf das Zeichen nach der Anrede.", text=ANSCHREIBEN)
mc("Lies das Anschreiben. Was zeigt der zweite Absatz?", ["Jonas belegt sein Interesse mit konkreten Erfahrungen.",
   "Jonas nennt seine Schwächen.", "Jonas erzählt von seinen Ferien.", "Jonas fragt nach dem Lohn."], 0,
   "Statt nur „Ich bin interessiert“ zu schreiben, nennt er das Hochbeet als Beleg. So wird die Bewerbung glaubwürdig.",
   text=ANSCHREIBEN)
mc("Lies das Anschreiben. Warum ist „Über eine Einladung … freue ich mich sehr.“ besser als „Ich würde mich freuen“?",
   ["Es wirkt selbstbewusster und weniger unsicher.", "Es ist kürzer.", "Der Konjunktiv ist verboten.", "Es klingt umgangssprachlich."], 0,
   "Der Indikativ wirkt bestimmter. Der Konjunktiv ist nicht falsch, klingt aber zurückhaltender.", text=ANSCHREIBEN)
mc("Lies das Anschreiben. Woher weiß Jonas, dass die Gärtnerei Praktika anbietet?", ["von der Internetseite der Gärtnerei",
   "von seiner Lehrerin", "aus der Zeitung", "von einem Freund"], 0,
   "Der Bezug auf die Quelle gehört in die Einleitung.", text=ANSCHREIBEN)
tf("Lies das Anschreiben. Nach „Mit freundlichen Grüßen“ steht ein Komma.", False,
   "Falsch. Nach der Grußformel steht kein Satzzeichen.", "Schau genau hin.", text=ANSCHREIBEN)
tf("Lies das Anschreiben. Unter „Anlagen“ nennt Jonas die Unterlagen, die er mitschickt.", True,
   "Richtig. Zu einer Bewerbung gehören meist Lebenslauf und Zeugniskopien.", text=ANSCHREIBEN)
order("Bringe die Teile eines Bewerbungsanschreibens in die richtige Reihenfolge.",
      ["Absender und Empfänger", "Ort und Datum", "Betreff", "Anrede", "Einleitung, Hauptteil und Schluss",
       "Grußformel und Unterschrift", "Anlagen"],
      "Diese Reihenfolge entspricht der üblichen Form (DIN 5008).", "Ganz oben stehen die Adressen.")
match("Ordne die Abschnitte des Anschreibens ihrem Inhalt zu.",
      [["Einleitung", "Wie bin ich auf die Stelle aufmerksam geworden, und was möchte ich?"],
       ["Hauptteil", "Warum passe ich? Interessen und Fähigkeiten mit Beispielen"],
       ["Schluss", "Bitte um ein persönliches Gespräch"]],
      "Ein gutes Anschreiben ist kurz: höchstens eine Seite.", "Der Schluss blickt nach vorn.")
mc("Welche Anrede ist richtig, wenn du den Namen der Ansprechpartnerin kennst?", ["Sehr geehrte Frau Berg,", "Hallo Frau Berg!",
   "Liebe Frau Berg,", "Sehr geehrte Damen und Herren,"], 0,
   "Ist der Name bekannt, spricht man die Person direkt an. „Sehr geehrte Damen und Herren“ nimmt man nur, wenn man keinen Namen findet.",
   "Persönlich, aber förmlich.")
mc("Welche Grußformel passt in ein Bewerbungsschreiben?", ["Mit freundlichen Grüßen", "Liebe Grüße", "Tschüss", "Bis bald!"], 0,
   "Das ist die übliche förmliche Grußformel, ohne Komma danach.", "Förmlich.")
cloze("Schreibe die Grußformel richtig: Mit ___ ___", [["freundlichen"], ["Grüßen"]],
      "„freundlichen“ ist ein Adjektiv (klein), „Grüßen“ ein Nomen (groß, mit ß).", "Adjektiv klein, Nomen groß.", exact=True)
mc("Welcher Einleitungssatz ist am besten?", ["„In der Tageszeitung vom 4. Mai habe ich gelesen, dass Sie eine Ausbildung zur Mediengestalterin anbieten.“",
   "„Hiermit bewerbe ich mich.“", "„Hi, ich bin Mia!“", "„Ich brauche dringend einen Job.“"], 0,
   "Ein guter Einstieg nennt einen konkreten Anlass. „Hiermit bewerbe ich mich“ gilt als veraltete Floskel.", "Konkret und höflich.")
mc("Welcher Satz zeigt eine Stärke mit Beleg?", ["„Als Klassensprecherin habe ich gelernt, Streit zu schlichten.“",
   "„Ich bin super.“", "„Ich bin teamfähig, belastbar und flexibel.“", "„Ich kann alles.“"], 0,
   "Bloße Schlagwörter überzeugen wenig. Ein Beispiel aus dem eigenen Leben macht die Stärke glaubwürdig.", "Mit Beispiel.")
multi("Was gehört in ein Bewerbungsanschreiben?", ["Bezug auf die Stelle", "Gründe für das Interesse", "eigene Fähigkeiten mit Beispielen",
      "Kritik an anderen Firmen"], [0, 1, 2], "Abwertende Bemerkungen über andere gehören nicht hinein.", "Eine Antwort ist unhöflich.")
mc("Wie lang sollte ein Bewerbungsanschreiben höchstens sein?", ["eine Seite", "fünf Seiten", "zwei Sätze", "so lang wie möglich"], 0,
   "Personalverantwortliche lesen viele Bewerbungen. Knapp und präzise wirkt professionell.")
mc("Welche E-Mail-Adresse eignet sich für eine Bewerbung?", ["jonas.weber@beispiel.de", "partyking2010@beispiel.de",
   "schnuckelmaus@beispiel.de", "zocker_ohne_plan@beispiel.de"], 0,
   "Eine seriöse Adresse mit Vor- und Nachnamen wirkt professionell.", "Vor- und Nachname.")
mc("In welchem Dateiformat schickt man Bewerbungsunterlagen per E-Mail am besten?", ["als PDF", "als Handyfoto", "als Sprachnachricht",
   "als Video ohne Ton"], 0,
   "Ein PDF sieht auf jedem Gerät gleich aus. Am besten alle Unterlagen in einer Datei mit sinnvollem Namen.")
# Lebenslauf
mc("Wie ist ein tabellarischer Lebenslauf heute meist geordnet?", ["umgekehrt chronologisch: das Neueste zuerst",
   "alphabetisch", "nach Lieblingsfächern", "zufällig"], 0,
   "Die neueste Station steht oben, weil sie für den Leser am wichtigsten ist.", "Was ist am wichtigsten?")
match("Ordne die Angaben den Abschnitten des Lebenslaufs zu.",
      [["Geburtsdatum, Adresse", "Persönliche Daten"], ["Gymnasium, Klassenstufe", "Schulbildung"],
       ["Englisch (gut), Französisch (Grundkenntnisse)", "Sprachkenntnisse"], ["Handball im Verein, Schulband", "Interessen und Engagement"]],
      "Ein übersichtlicher Lebenslauf ist in solche Abschnitte gegliedert.", "Sprachen bekommen einen eigenen Abschnitt.")
tf("Ein Bewerbungsfoto ist in Deutschland Pflicht.", False,
   "Falsch. Ein Foto ist freiwillig. Viele legen trotzdem eins bei; dann sollte es aktuell und seriös sein.")
tf("Hobbys können im Lebenslauf sinnvoll sein, wenn sie Fähigkeiten zeigen, die zur Stelle passen.", True,
   "Richtig. Wer im Verein Kinder trainiert, zeigt z. B. Verantwortungsbewusstsein.")
mc("Was gehört nicht in einen Lebenslauf?", ["die Noten aller Klassenarbeiten", "Schulbildung", "Praktika", "Sprachkenntnisse"], 0,
   "Noten stehen im Zeugnis, das man als Anlage beilegt.", "Was steht im Zeugnis?")
mc("Wie gibt man Sprachkenntnisse im Lebenslauf an?", ["mit Einschätzung des Niveaus, z. B. „Englisch: sehr gut“", "nur „Sprachen: ja“",
   "gar nicht", "mit einem Gedicht in jeder Sprache"], 0,
   "Man kann auch Niveaustufen des Europäischen Referenzrahmens nennen, z. B. B1.")
# Vorstellungsgespräch
mc("Was ist bei einem Vorstellungsgespräch besonders wichtig?", ["pünktlich sein und sich vorher über den Betrieb informieren",
   "möglichst spät kommen, um entspannt zu wirken", "das Handy auf dem Tisch liegen lassen", "nur mit Ja oder Nein antworten"], 0,
   "Wer sich informiert hat, kann zeigen, dass er wirklich Interesse hat.", "Vorbereitung zählt.")
multi("Welche Fragen solltest du im Vorstellungsgespräch beantworten können?", ["Warum möchtest du gerade bei uns arbeiten?",
      "Was sind deine Stärken?", "Was weißt du über unseren Betrieb?", "Wie hoch ist dein Taschengeld?"], [0, 1, 2],
      "Diese Fragen kommen fast immer. Nach dem Taschengeld fragt kein Betrieb.", "Eine Frage ist privat und unüblich.")
mc("Wie antwortest du am besten auf die Frage nach einer Schwäche?", ["Eine echte, kleine Schwäche nennen und sagen, wie man daran arbeitet.",
   "„Ich habe keine Schwächen.“", "Eine Schwäche nennen, die die Arbeit unmöglich macht.", "Schweigen."], 0,
   "Ehrlichkeit und Selbstreflexion wirken positiv: „Ich bin manchmal ungeduldig, darum plane ich Pausen ein.“", "Ehrlich, aber klug.")
mc("Welche Körpersprache wirkt im Gespräch positiv?", ["aufrechte Haltung, Blickkontakt, freundliches Lächeln",
   "verschränkte Arme und Blick auf den Boden", "Kaugummi kauen", "ständig auf die Uhr schauen"], 0,
   "Nonverbale Signale wirken oft stärker als Worte.", "Offen und interessiert.")
mc("Welche Frage kannst du am Ende des Gesprächs gut selbst stellen?", ["„Wie sieht ein typischer Arbeitstag im Praktikum aus?“",
   "„Muss ich wirklich jeden Tag kommen?“", "„Wann ist Feierabend? Möglichst früh?“", "„Kann ich auch von zu Hause aus faulenzen?“"], 0,
   "Eigene Fragen zeigen Interesse. Sie sollten sich auf die Arbeit beziehen.", "Zeige Interesse an der Arbeit.")
tf("Im Vorstellungsgespräch siezt man die Gesprächspartner, bis sie selbst das Du anbieten.", True,
   "Richtig. In manchen Betrieben duzt man sich, aber das bietet die Firma an, nicht der Bewerber.")
order("Bringe die Phasen eines Vorstellungsgesprächs in eine typische Reihenfolge.",
      ["Begrüßung und Smalltalk", "Selbstvorstellung des Bewerbers", "Fragen des Betriebs", "Fragen des Bewerbers", "Verabschiedung"],
      "Der Smalltalk am Anfang soll die Stimmung lockern.", "Zuerst begrüßt man sich.")
mc("Was ist eine Initiativbewerbung?", ["eine Bewerbung, ohne dass eine Stelle ausgeschrieben ist", "eine Bewerbung als Klassensprecher",
   "eine Bewerbung nur per Telefon", "eine Bewerbung, die der Lehrer schreibt"], 0,
   "Man fragt von sich aus nach, ob ein Praktikum oder eine Ausbildung möglich ist.", "Man ergreift selbst die Initiative.")
mc("Was ist ein Bewerbungsportfolio?", ["eine Mappe mit Arbeitsproben, Zertifikaten und Nachweisen", "ein Geldbeutel",
   "eine Liste mit Lieblingsfilmen", "das Zeugnis der Grundschule"], 0,
   "Ein Portfolio zeigt, was man kann, z. B. Zeichnungen, Programmierprojekte oder Bescheinigungen über Ehrenämter.")
cloze("Ein Lebenslauf in Tabellenform heißt ___ Lebenslauf.", [["tabellarischer", "tabellarisch"]],
      "Daneben gibt es den ausführlichen Lebenslauf in ganzen Sätzen, der heute selten verlangt wird.", "Tabelle.")
cloze("Die Unterlagen, die man einem Anschreiben beilegt, nennt man ___.", [["Anlagen", "Anlage"]],
      "Typische Anlagen: Lebenslauf, Zeugnisse, Bescheinigungen.", "Sie werden angelegt.")
cloze("Wenn man keinen Namen kennt, lautet die Anrede: Sehr geehrte ___ und ___,", [["Damen"], ["Herren"]],
      "Besser ist es aber, vorher anzurufen und nach dem Namen der zuständigen Person zu fragen.", "Allgemeine Anrede.", exact=True)
short("Wie heißt die Zeile über der Anrede, die kurz sagt, worum es im Schreiben geht?", ["Betreff", "Betreffzeile", "der Betreff"],
      "Sie wird oft fett gedruckt, aber ohne das Wort „Betreff“.", "Worum es betrifft.")
short("Wie nennt man ein Treffen, bei dem Bewerber sich persönlich im Betrieb vorstellen?", ["Vorstellungsgespräch", "Bewerbungsgespräch"],
      "Es kann auch per Video stattfinden.")
mc("Welcher Satz ist im Anschreiben ungeschickt?", ["„Leider habe ich in Mathe nur eine Vier, aber das ist mir eigentlich egal.“",
   "„Im Fach Biologie interessiere ich mich besonders für Pflanzen.“", "„Ich arbeite gern mit Menschen zusammen.“",
   "„Mein Praktikum im Tierheim hat mir gezeigt, dass ich Verantwortung übernehmen kann.“"], 0,
   "Man betont Stärken und vermeidet Gleichgültigkeit. Schwächen gehören, wenn überhaupt, ins Gespräch.", "Welcher Satz wirkt desinteressiert?")
mc("Warum lässt man eine Bewerbung vor dem Abschicken von jemandem gegenlesen?", ["um Rechtschreibfehler und unklare Sätze zu finden",
   "um sie länger zu machen", "damit jemand anderes unterschreibt", "weil es Pflicht ist"], 0,
   "Fehler wirken unaufmerksam. Vier Augen sehen mehr als zwei.")
mc("Woran erkennt man eine unseriöse Praktikumsanzeige am ehesten?", ["Man soll vorab Geld überweisen oder Bankdaten schicken.",
   "Es wird eine Ansprechpartnerin genannt.", "Der Zeitraum ist angegeben.", "Die Aufgaben werden beschrieben."], 0,
   "Seriöse Betriebe verlangen kein Geld von Bewerbern. Persönliche Daten gibt man nur gezielt weiter.", "Geld vorab ist ein Warnsignal.")
tf("In einer Online-Bewerbung kann man auf Rechtschreibung weniger achten als auf Papier.", False,
   "Falsch. Auch E-Mail-Bewerbungen werden genau gelesen. Fehler wirken in jedem Format unaufmerksam.")
mc("Was ist das Ziel eines Schülerpraktikums?", ["einen Beruf und die Arbeitswelt kennenlernen", "Geld verdienen",
   "Schulstunden ausfallen lassen", "Freunde treffen"], 0,
   "Im Praktikum prüft man, ob ein Beruf zu den eigenen Interessen und Fähigkeiten passt.")
mc("Welche Kleidung passt zu einem Vorstellungsgespräch in einer Bank?", ["gepflegte, eher förmliche Kleidung", "Jogginghose",
   "Badelatschen", "ein Partyoutfit"], 0,
   "Die Kleidung sollte zum Betrieb passen. In einer Werkstatt darf es weniger förmlich sein als in einer Bank.", "Zum Betrieb passend.")
mc("Was macht man nach einem Vorstellungsgespräch sinnvollerweise?", ["sich kurz notieren, was gut lief und was man verbessern möchte",
   "sofort täglich anrufen", "dem Betrieb eine schlechte Bewertung schreiben", "nichts mehr tun und alles vergessen"], 0,
   "Reflexion hilft beim nächsten Gespräch. Wenn man nach einer vereinbarten Frist nichts hört, darf man höflich nachfragen.")
mc("Welcher Satz passt in den Schluss eines Anschreibens?", ["„Über die Möglichkeit, mich persönlich vorzustellen, freue ich mich.“",
   "„Melden Sie sich bloß schnell!“", "„Ich habe noch andere Angebote.“", "„Das war's von mir.“"], 0,
   "Der Schluss ist höflich und blickt auf ein Gespräch voraus.")
mc("Wo steht im Anschreiben das Datum?", ["rechtsbündig über der Betreffzeile", "unter der Unterschrift", "in der Anrede",
   "ganz unten links"], 0, "Ort und Datum stehen rechts, z. B. „Erfurt, 12. Januar 2027“.", "Über dem Betreff.")
cloze("Schreibe richtig: Ich freue mich auf ___ (IHRE) Antwort.", [["Ihre"]],
      "In der höflichen Anrede schreibt man auch die Possessivpronomen groß: Ihre, Ihr, Ihnen.", "Höflichkeitsform.", exact=True)
tf("Ein Anschreiben sollte man für jede Stelle neu anpassen.", True,
   "Richtig. Ein Standardtext für alle Betriebe fällt auf. Wer auf den Betrieb eingeht, zeigt echtes Interesse.")
mc("Was bedeutet es, dass ein Lebenslauf „lückenlos“ sein soll?", ["Es gibt keine längeren Zeiträume ohne Angabe.",
   "Er hat keine Leerzeilen.", "Er ist ohne Rechtschreibfehler.", "Er ist mindestens fünf Seiten lang."], 0,
   "Längere Pausen, z. B. ein Auslandsjahr, gibt man an, damit keine Fragen entstehen.", "Lücke = fehlender Zeitraum.")
free("Schreibe den Hauptteil (zwei bis drei Sätze) eines Anschreibens für ein Praktikum in einer Stadtbibliothek. Nenne ein Interesse und belege es mit einer Erfahrung.",
     "Bücher begleiten mich seit meiner Kindheit, und in der Schulbibliothek helfe ich seit einem Jahr zweimal pro Woche beim "
     "Ausleihen und Einsortieren. Dabei habe ich gelernt, sorgfältig zu arbeiten und Mitschülern bei der Suche nach passenden "
     "Büchern zu helfen. Deshalb möchte ich erfahren, wie eine öffentliche Bibliothek arbeitet.",
     ["Interesse am Beruf deutlich", "konkrete Erfahrung als Beleg", "förmlicher, fehlerfreier Stil"])


# ------------------------------------------------------------------ Kommunikationsmodelle (11/12)
MUELL = ("Mia kommt nach Hause. Ihr Bruder Ben sitzt am Laptop.\n"
         "MIA: Der Mülleimer ist voll.\n"
         "BEN (ohne aufzusehen): Ich hab Augen im Kopf.\n"
         "MIA: Ich mein ja nur. Gestern war ich dran.\n"
         "BEN: Immer musst du alles aufrechnen.\n"
         "MIA (knallt ihre Tasche auf den Stuhl): Und du machst nie was!\n"
         "BEN: Weil du ständig rummeckerst!")
topic("kommunikation")
match("Ordne Mias Satz „Der Mülleimer ist voll.“ den vier Seiten einer Nachricht nach Schulz von Thun zu.",
      [["Sachinhalt", "Der Eimer ist voll."], ["Selbstoffenbarung", "Mich stört das."],
       ["Beziehung", "Du bist dafür zuständig."], ["Appell", "Bring den Müll raus!"]],
      "Jede Nachricht hat nach Schulz von Thun diese vier Seiten. Der Empfänger hört sie mit „vier Ohren“.",
      "Der Appell ist eine Aufforderung.")
mc("Lies den Dialog. Mit welchem „Ohr“ hört Ben Mias ersten Satz vor allem?", ["mit dem Beziehungsohr", "mit dem Sachohr",
   "mit dem Selbstoffenbarungsohr", "gar nicht"], 0,
   "„Ich hab Augen im Kopf“ zeigt: Ben versteht den Satz als Vorwurf, als hielte Mia ihn für unaufmerksam oder faul.",
   "Er fühlt sich angegriffen.", text=MUELL)
mc("Lies den Dialog. Welches Axiom Watzlawicks zeigt sich darin, dass beide den anderen als Ursache des Streits sehen?",
   ["Die Interpunktion der Abläufe bestimmt die Beziehung.", "Man kann nicht nicht kommunizieren.",
    "Kommunikation ist digital und analog.", "Kommunikation ist symmetrisch oder komplementär."], 0,
   "Mia: „Du machst nie was.“ Ben: „Weil du ständig rummeckerst.“ Jeder setzt den Anfang der Kette beim anderen. Das ist das dritte Axiom.",
   "Wer hat angefangen?", text=MUELL)
mc("Lies den Dialog. Welche Beziehungsform zeigt der Verlauf am Ende?", ["symmetrische Eskalation: beide überbieten sich gegenseitig",
   "komplementär: einer gibt nach, einer bestimmt", "harmonisch", "Metakommunikation"], 0,
   "Beide reagieren gleich (Vorwurf auf Vorwurf). Symmetrische Abläufe können sich so hochschaukeln.", text=MUELL)
mc("Lies den Dialog. Was teilt Ben mit, als er „ohne aufzusehen“ antwortet?",
   ["Auch ohne Worte zeigt er, dass ihm das Gespräch unwichtig ist.", "Nichts, weil er nicht hinsieht.",
    "Dass er sehr interessiert ist.", "Dass er schlecht sieht."], 0,
   "Das erste Axiom: „Man kann nicht nicht kommunizieren.“ Auch Wegsehen ist eine Botschaft.", text=MUELL)
mc("Lies den Dialog. Was ist „knallt ihre Tasche auf den Stuhl“ im Sinne Watzlawicks?", ["analoge (nonverbale) Kommunikation",
   "digitale Kommunikation", "Metakommunikation", "Sachinhalt"], 0,
   "Analog sind Gestik, Mimik, Tonfall und Handlungen. Digital ist die Sprache mit festen Zeichen.", "Ohne Worte.", text=MUELL)
mc("Lies den Dialog. Welche Formulierung verschärft den Streit besonders?", ["die Verallgemeinerungen „immer“, „nie“, „ständig“",
   "„Der Mülleimer ist voll.“", "„Ich mein ja nur.“", "„Gestern war ich dran.“"], 0,
   "Verallgemeinerungen sind fast nie wahr und lösen Abwehr aus.", "Achte auf Zeitwörter, die keine Ausnahme zulassen.", text=MUELL)
mc("Lies den Dialog. Welche Ich-Botschaft könnte Mia statt „Und du machst nie was!“ sagen?",
   ["„Ich ärgere mich, weil ich das Gefühl habe, das meiste allein zu machen.“", "„Du bist faul!“",
    "„Mach endlich mal was!“", "„Typisch du!“"], 0,
   "Ich-Botschaften beschreiben das eigene Gefühl statt den anderen anzuklagen. Das senkt die Abwehr.", text=MUELL)
tf("Lies den Dialog. Mias erster Satz enthält einen klaren, ausgesprochenen Appell.", False,
   "Falsch. Der Appell („Bring den Müll raus“) steckt nur unausgesprochen in der Sachaussage. Solche versteckten Appelle führen oft zu Missverständnissen.",
   text=MUELL)
free("Lies den Dialog. Erkläre in drei bis vier Sätzen mit einem Kommunikationsmodell, warum das Gespräch eskaliert, und mache einen Vorschlag für eine bessere Reaktion Bens.",
     "Nach Schulz von Thun sendet Mia mit „Der Mülleimer ist voll“ vor allem einen versteckten Appell, Ben hört aber mit dem "
     "Beziehungsohr einen Vorwurf. Daraus entsteht nach Watzlawick eine symmetrische Eskalation, bei der jeder die Schuld beim "
     "anderen sieht (Interpunktion). Ben könnte nachfragen: „Meinst du, ich soll ihn rausbringen? Mach ich nach der Folge.“ "
     "So würde er auf der Sachebene bleiben.",
     ["Modell korrekt angewendet", "Ursache der Eskalation erklärt", "sinnvoller Gegenvorschlag"], text=MUELL)
# Watzlawick
order("Bringe die fünf Axiome Watzlawicks in die übliche Reihenfolge.",
      ["Man kann nicht nicht kommunizieren.", "Jede Kommunikation hat einen Inhalts- und einen Beziehungsaspekt.",
       "Die Beziehung hängt von der Interpunktion der Abläufe ab.", "Kommunikation ist digital und analog.",
       "Kommunikation ist symmetrisch oder komplementär."],
      "Paul Watzlawick formulierte die Axiome 1969 mit Janet Beavin und Don Jackson.", "Das berühmteste Axiom steht am Anfang.")
match("Ordne jedem Axiom ein Beispiel zu.",
      [["Man kann nicht nicht kommunizieren.", "Jonas schweigt im Bus demonstrativ und starrt aus dem Fenster."],
       ["Inhalts- und Beziehungsaspekt", "„Schön, dass du auch schon kommst“ informiert über die Zeit und kritisiert zugleich."],
       ["digital und analog", "Lea sagt „Klar, gern“, verdreht dabei aber die Augen."],
       ["komplementäre Beziehung", "Die Ärztin erklärt, der Patient fragt nach und folgt dem Rat."]],
      "Komplementär heißt: Die Verhaltensweisen ergänzen sich, oft bei unterschiedlichen Rollen.", "Augenverdrehen ist analog.")
mc("Was besagt Watzlawicks zweites Axiom genauer?", ["Der Beziehungsaspekt bestimmt, wie der Inhalt verstanden wird.",
   "Der Inhalt ist immer wichtiger als die Beziehung.", "Beziehungen haben keinen Inhalt.", "Nur Sachinformationen zählen."], 0,
   "Ein sachlich richtiger Satz kann wegen eines abwertenden Tons trotzdem als Angriff ankommen.", "Wie sagt man es?")
mc("Was ist Metakommunikation?", ["Kommunikation über die Kommunikation selbst", "Kommunikation per E-Mail",
   "Kommunikation mit mehreren Personen gleichzeitig", "eine besonders laute Kommunikation"], 0,
   "Beispiel: „Ich habe gerade den Eindruck, wir reden aneinander vorbei.“ Metakommunikation kann Konflikte klären.",
   "Meta = über.")
match("Ordne zu: symmetrisch oder komplementär?",
      [["Zwei Freundinnen überbieten sich mit Prahlereien.", "symmetrisch"],
       ["Eine Trainerin gibt Anweisungen, die Spieler setzen sie um.", "komplementär"]],
      "Symmetrisch: gleichartiges Verhalten. Komplementär: sich ergänzende, oft ungleiche Rollen.", "Gleich oder ergänzend?")
tf("Nach Watzlawick ist auch Schweigen eine Form der Kommunikation.", True,
   "Richtig. Wer schweigt, teilt etwas mit, etwa Ablehnung, Desinteresse oder Nachdenklichkeit.")
cloze("Watzlawicks bekanntestes Axiom lautet: Man kann nicht ___ kommunizieren.", [["nicht"]],
      "Jedes Verhalten hat in Anwesenheit anderer Mitteilungscharakter.", "Eine doppelte Verneinung.")
mc("Was versteht Watzlawick unter digitaler Kommunikation?", ["sprachliche Mitteilungen mit eindeutig festgelegten Zeichen",
   "Kommunikation über Computer", "nur Zahlen", "Körpersprache"], 0,
   "„Digital“ meint hier nicht Technik, sondern Sprache: Das Wort „Katze“ hat keine Ähnlichkeit mit einer Katze.",
   "Nicht mit Technik verwechseln.")
# Schulz von Thun
mc("Wer entwickelte das Vier-Seiten-Modell (Kommunikationsquadrat)?", ["Friedemann Schulz von Thun", "Paul Watzlawick", "Karl Bühler",
   "Bertolt Brecht"], 0,
   "Der Hamburger Psychologe stellte es 1981 in „Miteinander reden“ vor.", "Ein Hamburger Psychologe.")
match("Ordne jeder Seite der Nachricht ihre Leitfrage zu.",
      [["Sachinhalt", "Worüber informiere ich?"], ["Selbstoffenbarung", "Was gebe ich von mir preis?"],
       ["Beziehung", "Was halte ich von dir, wie stehen wir zueinander?"], ["Appell", "Wozu möchte ich dich veranlassen?"]],
      "Sender sprechen mit „vier Schnäbeln“, Empfänger hören mit „vier Ohren“.", "Appell = Aufforderung.")
mc("Ein Lehrer sagt: „Das Fenster steht offen.“ Welche Aussage gehört zur Appellseite?", ["Schließ bitte das Fenster.",
   "Das Fenster ist geöffnet.", "Mir ist kalt.", "Ich bin hier der Lehrer."], 0,
   "Die Appellseite fragt: Was soll der andere tun?", "Was soll jemand tun?")
mc("Ein Lehrer sagt: „Das Fenster steht offen.“ Welche Aussage gehört zur Selbstoffenbarungsseite?", ["Mir ist kalt.",
   "Schließ bitte das Fenster.", "Das Fenster ist geöffnet.", "Du hättest das merken müssen."], 0,
   "Die Selbstoffenbarung verrät etwas über den Sender: Gefühle, Wünsche, Zustand.", "Was sagt er über sich?")
mc("Was passiert, wenn jemand vor allem mit dem „Beziehungsohr“ hört?", ["Er bezieht sachliche Aussagen schnell auf sich und fühlt sich angegriffen.",
   "Er hört nur Fakten.", "Er überhört alle Aufforderungen.", "Er versteht alles richtig."], 0,
   "Ein überempfindliches Beziehungsohr führt zu Missverständnissen und Streit.")
tf("Nach Schulz von Thun entscheidet allein der Sender, wie eine Nachricht ankommt.", False,
   "Falsch. Der Empfänger wählt, mit welchem Ohr er hört. Missverständnisse entstehen, wenn gesendete und gehörte Seite auseinanderfallen.")
cloze("Die vier Seiten einer Nachricht sind Sachinhalt, ___, Beziehung und ___.", [["Selbstoffenbarung", "Selbstkundgabe"], ["Appell"]],
      "Statt Selbstoffenbarung sagt Schulz von Thun später auch Selbstkundgabe.", "Was der Sender über sich verrät.")
# Bühler
mc("Wie heißt das Zeichenmodell von Karl Bühler (1934)?", ["Organon-Modell", "Vier-Ohren-Modell", "Eisbergmodell", "Sender-Empfänger-Modell"], 0,
   "Organon ist griechisch für Werkzeug: Sprache ist ein Werkzeug, mit dem einer dem anderen etwas über die Dinge mitteilt.",
   "Griechisch für Werkzeug.")
match("Ordne den Funktionen des sprachlichen Zeichens bei Bühler ihren Bezug zu.",
      [["Darstellung (Symbol)", "Gegenstände und Sachverhalte"], ["Ausdruck (Symptom)", "der Sender"], ["Appell (Signal)", "der Empfänger"]],
      "Ein Zeichen ist Symbol für die Sache, Symptom für den Sprecher und Signal für den Hörer.", "Ausdruck kommt vom Sender.")
mc("Welche Funktion steht im Vordergrund des Satzes „Autsch, das tut weh!“ nach Bühler?", ["Ausdruck", "Darstellung", "Appell", "keine"], 0,
   "Der Sprecher drückt vor allem seinen eigenen Zustand aus.", "Wer zeigt hier etwas von sich?")
mc("Welche Funktion steht in „Wasser siedet bei 100 °C.“ im Vordergrund?", ["Darstellung", "Ausdruck", "Appell", "Beziehung"], 0,
   "Der Satz stellt einen Sachverhalt dar. Typisch für Sachtexte und Lexikonartikel.", "Ein Sachverhalt.")
mc("Welche Funktion steht in „Bitte Ruhe!“ im Vordergrund?", ["Appell", "Darstellung", "Ausdruck", "Symbol"], 0,
   "Der Satz will beim Empfänger etwas bewirken.", "Es ist eine Aufforderung.")
tf("Das Vier-Seiten-Modell von Schulz von Thun greift Gedanken von Bühler und Watzlawick auf.", True,
   "Richtig. Bühlers Darstellung, Ausdruck und Appell und Watzlawicks Beziehungsaspekt finden sich im Kommunikationsquadrat wieder.")
# Weitere Modelle und Gesprächsführung
order("Bringe die Stationen des Sender-Empfänger-Modells in die richtige Reihenfolge.",
      ["Sender", "Kodierung der Nachricht", "Übertragung über einen Kanal", "Dekodierung", "Empfänger"],
      "Das Modell geht auf Shannon und Weaver (1949) zurück. Störungen (Rauschen) können die Übertragung beeinträchtigen.",
      "Am Anfang steht der Sender.")
mc("Was ist eine Schwäche des einfachen Sender-Empfänger-Modells?", ["Es beachtet Beziehung, Gefühle und Deutung kaum.",
   "Es hat zu viele Stationen.", "Es gilt nur für Briefe.", "Es kennt keinen Sender."], 0,
   "Es stammt aus der Nachrichtentechnik. Menschliche Kommunikation ist mehr als Datenübertragung.")
match("Ordne die Begriffe zu.",
      [["verbal", "die Wörter selbst"], ["paraverbal", "Lautstärke, Tonfall, Sprechtempo"], ["nonverbal", "Mimik, Gestik, Haltung"]],
      "Para heißt neben: Paraverbales begleitet die Wörter.", "Para = neben.")
mc("Was kennzeichnet aktives Zuhören?", ["Man wendet sich zu, fasst das Gehörte mit eigenen Worten zusammen und fragt nach.",
   "Man unterbricht oft, um zu zeigen, dass man aktiv ist.", "Man gibt sofort Ratschläge.", "Man schweigt und schaut aufs Handy."], 0,
   "Das Konzept geht auf den Psychologen Carl Rogers zurück. Es zeigt Wertschätzung und vermeidet Missverständnisse.")
match("Ordne zu: Ich-Botschaft oder Du-Botschaft?",
      [["„Ich bin enttäuscht, weil ich mich auf das Treffen gefreut habe.“", "Ich-Botschaft"],
       ["„Du denkst immer nur an dich!“", "Du-Botschaft"]],
      "Du-Botschaften klagen an, Ich-Botschaften beschreiben die eigene Wirkung.", "Wer steht im Mittelpunkt?")
mc("Was ist ein asymmetrisches Gespräch?", ["Die Gesprächspartner haben ungleiche Rollen oder Redeanteile, z. B. Prüfer und Prüfling.",
   "Ein Gespräch ohne Pausen.", "Ein Gespräch im Dunkeln.", "Ein Streit unter Gleichaltrigen."], 0,
   "Rollen, Wissen und Macht verteilen Rederechte oft ungleich. Das kann man an Redeanteilen und Fragen erkennen.")
multi("Woran erkennt man bei einer Gesprächsanalyse, wer das Gespräch lenkt?", ["wer Themen setzt und wechselt", "wer Fragen stellt",
      "wer andere unterbricht oder das Wort erteilt", "wer die schönere Kleidung trägt"], [0, 1, 2],
      "Gesprächssteuerung zeigt sich in Themensetzung, Fragen, Unterbrechungen und Redeanteilen.", "Eine Antwort ist unsachlich.")
mc("Welche Ich-Zustände unterscheidet die Transaktionsanalyse nach Eric Berne?", ["Eltern-Ich, Erwachsenen-Ich, Kind-Ich",
   "Sach-Ich, Beziehungs-Ich, Appell-Ich", "Sender-Ich, Empfänger-Ich, Kanal-Ich", "Ich, Du, Wir"], 0,
   "Kommunikation verläuft reibungslos, wenn die Transaktionen parallel sind. Gekreuzte Transaktionen führen oft zu Konflikten.",
   "Drei Lebensphasen.")
mc("Was ist ein Missverständnis im Sinne der Kommunikationsmodelle?", ["Gesendete und empfangene Botschaft stimmen nicht überein.",
   "Ein Wort wird falsch geschrieben.", "Zwei Personen sprechen gleichzeitig.", "Jemand ist nicht erreichbar."], 0,
   "Ursachen können unterschiedliche Ohren, Mehrdeutigkeit oder widersprüchliche analoge und digitale Signale sein.")
short("Wie heißt die Kommunikation über die Art, wie man miteinander kommuniziert?", ["Metakommunikation"],
      "„Lass uns mal darüber reden, wie wir miteinander reden.“", "Meta- heißt über.")
short("Welcher Psychologe formulierte den Satz „Man kann nicht nicht kommunizieren“? (Nachname)", ["Watzlawick", "Paul Watzlawick"],
      "Paul Watzlawick (1921–2007) war ein österreichisch-amerikanischer Kommunikationswissenschaftler.", "Er stammt aus Österreich.")
mc("Welcher Satz zeigt, dass analoge und digitale Botschaft sich widersprechen?", ["„Mir geht's gut“, sagt Ben mit zitternder Stimme.",
   "„Mir geht's gut“, sagt Ben und lacht.", "„Mir geht's schlecht“, sagt Ben und weint.", "Ben sagt nichts."], 0,
   "Die Worte sagen gut, die Stimme sagt etwas anderes. Meist glauben wir dann eher der analogen Botschaft.", "Achte auf die Stimme.")
mc("Was ist für eine sachliche Diskussionsleitung (Moderation) wichtig?", ["neutral bleiben, Redezeiten fair verteilen und Ergebnisse zusammenfassen",
   "die eigene Meinung durchsetzen", "nur Freunde zu Wort kommen lassen", "möglichst viel selbst reden"], 0,
   "Moderatoren lenken das Gespräch, ohne Partei zu ergreifen.")
mc("Warum kommt es in Chats leicht zu Missverständnissen?", ["Analoge Signale wie Tonfall und Mimik fehlen; Emojis ersetzen sie nur teilweise.",
   "Weil man im Chat nicht lesen kann.", "Weil Chats nur digitale Zahlen übertragen.", "Weil es dort keine Sender gibt."], 0,
   "Ohne Tonfall kann ein knappes „ok.“ wie Ärger wirken. Der Empfänger muss die Beziehungsseite erraten.", "Was fehlt im Vergleich zum Gespräch?")
mc("Was meint Schulz von Thun mit einer stimmigen (kongruenten) Nachricht?", ["Worte, Tonfall und Körpersprache passen zusammen.",
   "Die Nachricht reimt sich.", "Die Nachricht ist besonders kurz.", "Die Nachricht hat nur eine Seite."], 0,
   "Inkongruent ist z. B. ein gepresstes „Alles bestens“. Das verunsichert den Empfänger.", "Kongruent = übereinstimmend.")
mc("Was ist eine gekreuzte Transaktion nach Eric Berne?", ["Jemand antwortet aus einem anderen Ich-Zustand als dem angesprochenen, z. B. auf eine Sachfrage mit einem Vorwurf.",
   "Zwei Menschen reden gleichzeitig.", "Ein Gespräch über eine Kreuzung.", "Eine Antwort im gleichen Ich-Zustand."], 0,
   "Beispiel: „Weißt du, wo mein Schlüssel ist?“ – „Kannst du nicht einmal auf deine Sachen aufpassen?“ Solche Kreuzungen führen oft zu Streit.",
   "Die Linien kreuzen sich.")
tf("Bei Bühler stellt ein sprachliches Zeichen immer nur Sachverhalte dar.", False,
   "Falsch. Es ist zugleich Ausdruck des Senders und Appell an den Empfänger. Je nach Äußerung steht eine Funktion im Vordergrund.")
cloze("Bei Bühler heißt die Funktion des Zeichens, die sich auf den Sender bezieht, ___; die auf den Empfänger bezogene heißt ___.",
      [["Ausdruck", "Ausdrucksfunktion"], ["Appell", "Appellfunktion"]],
      "Darstellung bezieht sich auf die Dinge, Ausdruck auf den Sender, Appell auf den Empfänger.", "Der Sender drückt sich aus.")
tf("Kommunikationsmodelle beschreiben vereinfacht, wie Verständigung funktioniert, und helfen, Störungen zu erklären.", True,
   "Richtig. Kein Modell erfasst alles. Für Analysen wählt man das Modell, das am besten passt.")


# ------------------------------------------------------------------ Aufklärung bis Romantik (11/12)
MONDNACHT = ("Es war, als hätt' der Himmel\n"
             "Die Erde still geküsst,\n"
             "Dass sie im Blütenschimmer\n"
             "Von ihm nun träumen müsst'.\n\n"
             "(Joseph von Eichendorff: Mondnacht, 1837, 1. Strophe; gemeinfrei, in heutiger Rechtschreibung)")
topic("aufklaerung_romantik")
for werk, autor, ep, info in [
    ("Emilia Galotti", "Lessing", "Aufklärung",
     "Das bürgerliche Trauerspiel (1772) kritisiert die Willkür eines absolutistischen Prinzen gegenüber einer Bürgerfamilie."),
    ("Minna von Barnhelm", "Lessing", "Aufklärung",
     "Die Komödie (1767) zeigt, wie Vernunft und Menschlichkeit ein übertriebenes Ehrgefühl überwinden."),
    ("Der Hofmeister", "Jakob Michael Reinhold Lenz", "Sturm und Drang",
     "Die Tragikomödie (1774) zeigt die Abhängigkeit eines Hauslehrers vom Adel, ein typisches Sozialdrama des Sturm und Drang."),
    ("Prometheus", "Goethe", "Sturm und Drang",
     "Die Hymne (entstanden 1774) lässt den Titanen gegen Zeus rebellieren: Selbstbewusstsein des Genies gegen jede Autorität."),
    ("Maria Stuart", "Schiller", "Weimarer Klassik",
     "Das Drama (1800) zeigt, wie Maria trotz äußerer Niederlage innere Freiheit und Würde gewinnt, ein klassisches Ideal."),
    ("Torquato Tasso", "Goethe", "Weimarer Klassik",
     "Das Künstlerdrama (1790) in Blankversen behandelt den Konflikt zwischen Dichter und Hofgesellschaft."),
    ("Der Sandmann", "E. T. A. Hoffmann", "Romantik",
     "Die Erzählung (1816) gehört zur „Schwarzen Romantik“: Wahnsinn, Doppelgänger und ein unheimlicher Automat."),
    ("Hymnen an die Nacht", "Novalis", "Romantik",
     "Die Gedichte (1800) feiern die Nacht als Raum der Sehnsucht, der Liebe und des Unendlichen."),
    ("Des Knaben Wunderhorn", "Achim von Arnim und Clemens Brentano", "Romantik",
     "Die Volksliedsammlung (1805–1808) zeigt das romantische Interesse an Volkspoesie und Vergangenheit."),
]:
    epoche_mc(f"Aus welcher Epoche stammt „{werk}“ ({autor})?", ep, info, "Denke an Entstehungszeit und Leitideen.")
mc("Wie beginnt Kants Aufsatz „Beantwortung der Frage: Was ist Aufklärung?“ (1784)?",
   ["„Aufklärung ist der Ausgang des Menschen aus seiner selbstverschuldeten Unmündigkeit.“",
    "„Die Welt muß romantisiert werden.“", "„Edel sei der Mensch, / Hülfreich und gut!“", "„Der Mensch ist frei geschaffen.“"], 0,
   "Unmündigkeit ist nach Kant das Unvermögen, sich seines Verstandes ohne Leitung eines anderen zu bedienen.",
   "Es geht um Mündigkeit.")
mc("Was meint Kant mit „selbstverschuldeter Unmündigkeit“?", ["Man könnte selbst denken, tut es aber aus Faulheit oder Feigheit nicht.",
   "Kinder dürfen nicht wählen.", "Man ist krank und kann nicht sprechen.", "Man hat keinen Schulabschluss."], 0,
   "Selbstverschuldet ist sie, wenn es nicht am Verstand liegt, sondern am Mangel an Mut. Daher: „Sapere aude!“")
short("Wie lautet der lateinische Wahlspruch der Aufklärung, den Kant mit „Habe Mut, dich deines eigenen Verstandes zu bedienen!“ übersetzt?",
      ["Sapere aude", "Sapere aude!"], "Das Zitat stammt ursprünglich vom römischen Dichter Horaz.", "Zwei lateinische Wörter.")
mc("Welche Aufgabe gab die Aufklärung der Literatur vor allem?", ["belehren und erziehen, aber auf unterhaltsame Weise",
   "nur unterhalten, ohne Botschaft", "die Natur als Gott verehren", "den Weltuntergang darstellen"], 0,
   "Nach Horaz soll Dichtung „prodesse et delectare“: nützen und erfreuen.", "Nutzen und Vergnügen.")
mc("Welche Wirkung sollte die Tragödie nach Lessings Mitleidspoetik haben?", ["Mitleid wecken und die Zuschauer dadurch zu besseren Menschen machen",
   "Angst und Schrecken verbreiten", "die Zuschauer zum Lachen bringen", "nur Könige unterhalten"], 0,
   "Lessing schrieb 1756: „Der mitleidigste Mensch ist der beste Mensch.“ Deshalb sollen auch Bürger tragische Helden sein, mit denen man mitfühlt.",
   "Lessing deutet Aristoteles neu.")
mc("Wofür stand Johann Christoph Gottsched in der frühen Aufklärung?", ["für eine strenge Regelpoetik nach französischem Vorbild",
   "für den Sturm und Drang", "für das Volkslied", "für das epische Theater"], 0,
   "Gottsched verlangte vernünftige Regeln für Dichtung und Theater, etwa die drei Einheiten. Lessing kritisierte ihn scharf.")
mc("Was ist die Empfindsamkeit?", ["eine Strömung innerhalb der Aufklärung, die Gefühl, Freundschaft und Mitgefühl betont",
   "eine Epoche nach dem Expressionismus", "eine Form der Satire", "eine Regel der Rechtschreibung"], 0,
   "Klopstock und Gellert verbanden Vernunft mit Gefühl. Die Empfindsamkeit bereitet den Sturm und Drang vor.")
mc("Woher hat der Sturm und Drang seinen Namen?", ["von einem gleichnamigen Drama von Friedrich Maximilian Klinger (1776)",
   "von einem Unwetter in Weimar", "von einem Gedicht Goethes", "von Kants Aufsatz"], 0,
   "Klingers Stück hieß ursprünglich „Wirrwarr“. Der neue Titel wurde zum Namen der ganzen Bewegung.", "Ein Drama gab den Namen.")
mc("Welche Rolle spielte Johann Gottfried Herder für den Sturm und Drang?", ["Er begeisterte die jungen Dichter für Volkslieder, Shakespeare und ursprüngliche Sprache.",
   "Er schrieb Regeln gegen das Gefühl.", "Er gründete die Gruppe 47.", "Er war Herzog von Weimar."], 0,
   "Herder traf Goethe 1770 in Straßburg. Er sammelte Volkslieder vieler Völker und wurde später Generalsuperintendent in Weimar.")
mc("Mit welchen Worten beginnt Goethes Hymne „Prometheus“?", ["„Bedecke deinen Himmel, Zeus“", "„Edel sei der Mensch“",
   "„Es war, als hätt' der Himmel“", "„Freude, schöner Götterfunken“"], 0,
   "Prometheus verspottet Zeus und stellt den schaffenden Menschen gegen die Götter. Das ist das Selbstbild des Genies.",
   "Prometheus spricht Zeus direkt an.")
match("Ordne den Epochen ihr Menschenbild zu.",
      [["Aufklärung", "Der Mensch ist ein Vernunftwesen und kann sich durch Bildung verbessern."],
       ["Sturm und Drang", "Der Mensch ist ein fühlendes, schöpferisches Originalgenie."],
       ["Weimarer Klassik", "Der Mensch soll Verstand und Gefühl in Harmonie bringen."],
       ["Romantik", "Der Mensch sehnt sich nach dem Unendlichen und dem Geheimnisvollen."]],
      "Die Epochen reagieren aufeinander: Die Klassik versöhnt, was Aufklärung und Sturm und Drang gegeneinanderstellten.",
      "Die Klassik sucht die Mitte.")
mc("Was meinte Winckelmann mit „edle Einfalt und stille Größe“ (1755)?", ["das Schönheitsideal der griechischen Kunst, das die Klassik übernahm",
   "die Bescheidenheit der Bauern", "die Architektur Weimars", "eine Regel für Gedichte"], 0,
   "Johann Joachim Winckelmann prägte das Bild einer ruhigen, maßvollen Antike. Goethe und Schiller orientierten sich daran.",
   "Es geht um die Antike.")
mc("Wie reagierte die Weimarer Klassik auf die Französische Revolution (1789) mit ihren Gewaltexzessen?",
   ["Sie setzte auf die Veränderung des Menschen durch Bildung und Kunst statt durch Gewalt.", "Sie rief zur Revolution in Deutschland auf.",
    "Sie ignorierte sie völlig.", "Sie verbot alle Theaterstücke."], 0,
   "Schillers Briefe „Über die ästhetische Erziehung des Menschen“ (1795) sehen in der Kunst den Weg zur politischen Freiheit.")
mc("Was ist ein Blankvers?", ["ein reimloser fünfhebiger Jambus", "ein gereimter Sechsheber", "ein Vers mit genau drei Silben",
   "ein Vers ohne Metrum"], 0,
   "Mit Lessings „Nathan der Weise“ setzte er sich im deutschen Drama durch; Goethe und Schiller übernahmen ihn.", "Blank = ohne Reim.")
mc("Was ist ein Ideendrama?", ["ein Drama, in dem Figuren für Ideen wie Freiheit oder Humanität stehen", "ein Drama ohne Handlung",
   "ein Drama, das spontan improvisiert wird", "ein Hörspiel"], 0,
   "Schillers Dramen wie „Don Karlos“ oder „Wilhelm Tell“ verhandeln politische und moralische Ideen.")
tf("Schiller sah in seinem Aufsatz „Die Schaubühne als eine moralische Anstalt betrachtet“ (1784) das Theater als Ort der Erziehung.", True,
   "Richtig. Das Theater soll Laster zeigen, Tugend lehren und die Zuschauer menschlicher machen.")
mc("In welcher Thüringer Stadt trafen sich die Frühromantiker um 1798?", ["Jena", "Erfurt", "Gera", "Suhl"], 0,
   "Die Brüder Schlegel, Novalis, Tieck und Caroline Schlegel bildeten den Jenaer Kreis. Ihre Zeitschrift hieß „Athenaeum“.",
   "Universitätsstadt an der Saale.")
mc("Was verstand Friedrich Schlegel unter „progressiver Universalpoesie“?", ["eine Dichtung, die alle Gattungen, Kunst, Philosophie und Leben vereint und nie abgeschlossen ist",
   "eine Dichtung nur für Universitäten", "eine Dichtung mit festen Regeln", "eine Dichtung ausschließlich über Fortschritt und Technik"], 0,
   "Romantische Poesie ist nach Schlegel „ewig im Werden“. Darum lieben die Romantiker das Fragment.", "Universal = allumfassend.")
mc("Wie lautet ein bekanntes Fragment von Novalis über das romantische Programm?", ["„Die Welt muß romantisiert werden.“",
   "„Was darf die Satire? Alles.“", "„Sapere aude!“", "„Kunst = Natur – x“"], 0,
   "Romantisieren heißt für Novalis: dem Gewöhnlichen einen geheimnisvollen, dem Endlichen einen unendlichen Schein geben.",
   "Das Programm steckt im Namen der Epoche.")
match("Ordne den Phasen der Romantik ihre Zentren und Vertreter zu.",
      [["Frühromantik", "Jena: Schlegel, Novalis, Tieck"], ["Hochromantik", "Heidelberg: Arnim, Brentano"],
       ["Spätromantik", "Berlin und andere Orte: Eichendorff, E. T. A. Hoffmann"]],
      "Die Romantik dauerte etwa von 1795 bis 1835 und hatte mehrere Zentren.", "Die Frühromantik begann in Thüringen.")
mc("Lies die Strophe. Welche Stimmung prägt sie?", ["träumerische, zarte Verbundenheit von Himmel und Erde", "Wut und Empörung",
   "nüchterne Sachlichkeit", "Spott und Ironie"], 0,
   "Himmel und Erde berühren sich wie Liebende. Das ist ein Bild für die romantische Sehnsucht nach Einheit.", text=MONDNACHT)
mc("Lies die Strophe. Welches Stilmittel steckt in „als hätt' der Himmel / Die Erde still geküßt“?", ["Personifikation im irrealen Vergleich",
   "Anapher", "Alliteration", "Hyperbel"], 0,
   "Himmel und Erde handeln wie Menschen. Der Konjunktiv „als hätt'“ zeigt: Es scheint nur so, es ist ein Traumbild.",
   "Achte auf „als hätt'“.", text=MONDNACHT)
mc("Lies die Strophe. Welche Funktion hat der Konjunktiv („hätt'“, „müßt'“)?", ["Er macht deutlich, dass es um eine Ahnung oder Vorstellung geht, nicht um Wirklichkeit.",
   "Er zeigt eine Befehlsform.", "Er ist ein Fehler.", "Er drückt die Zukunft aus."], 0,
   "Die Einheit von Himmel und Erde ist nur ein Gefühl, eine Möglichkeit. Typisch romantisch ist diese Schwebe.", text=MONDNACHT)
tf("Lies die Strophe. Sie hat einen Kreuzreim.", True,
   "Richtig. Himmel – Blütenschimmer (unreiner Reim) und geküsst – müsst: abab.", "Vergleiche Vers 1 mit Vers 3.", text=MONDNACHT)
multi("Welche Motive sind typisch romantisch?", ["Nacht und Mondschein", "Wanderer und Fernweh", "Doppelgänger und Wahnsinn",
      "Fabrikarbeit und Großstadtlärm"], [0, 1, 2],
      "Fabrik und Großstadt gehören zum Naturalismus und Expressionismus.", "Eine Antwort ist viel später.")
mc("Was ist ein Kunstmärchen?", ["ein Märchen, das ein bekannter Autor bewusst erfunden hat", "ein Märchen über Künstler",
   "ein mündlich überliefertes Volksmärchen", "ein Märchen ohne Text"], 0,
   "Volksmärchen haben keinen bekannten Verfasser. Kunstmärchen schrieben z. B. Novalis, Tieck oder E. T. A. Hoffmann.",
   "Gegenteil: Volksmärchen.")
mc("Was ist romantische Ironie?", ["Der Autor durchbricht bewusst die Illusion seines Werkes und zeigt, dass es gemacht ist.",
   "Spott über Romantiker", "ein Liebesgedicht mit Witz", "eine falsche Rechtschreibung"], 0,
   "Die Kunst schwebt so über sich selbst. Das passt zur unabgeschlossenen „progressiven Universalpoesie“.")
mc("Worum geht es in E. T. A. Hoffmanns „Der Sandmann“?", ["Nathanael verfällt dem Wahn und verliebt sich in eine Automatenfrau, Olimpia.",
   "Ein Junge reist mit dem Sandmann zum Mond.", "Ein Bürger sucht die blaue Blume.", "Ein Kaufmann wird toleranter."], 0,
   "Die Erzählung spielt mit der Frage, was Einbildung und was Wirklichkeit ist. Sie gehört zur Schwarzen Romantik.",
   "Olimpia ist eine Puppe.")
mc("Wofür steht die „blaue Blume“ in Novalis' Roman „Heinrich von Ofterdingen“?", ["für die unstillbare Sehnsucht nach dem Unendlichen",
   "für eine seltene Pflanze aus Thüringen", "für die Französische Revolution", "für die Industrialisierung"], 0,
   "Heinrich sieht die Blume im Traum und sucht sie. Sie wurde zum Symbol der ganzen Romantik.")
mc("Warum interessierten sich die Romantiker für das Mittelalter?", ["Sie sahen darin eine verlorene Zeit der Einheit von Glauben, Kunst und Leben.",
   "Sie wollten Burgen kaufen.", "Sie lehnten jede Geschichte ab.", "Sie wollten den Adel abschaffen."], 0,
   "Die Verklärung der Vergangenheit war auch eine Reaktion auf die Gegenwart mit Krieg und Umbruch.")
match("Ordne die Werke ihrem Autor zu.",
      [["Aus dem Leben eines Taugenichts", "Eichendorff"], ["Hymnen an die Nacht", "Novalis"],
       ["Der Sandmann", "E. T. A. Hoffmann"], ["Nathan der Weise", "Lessing"]],
      "Alle diese Werke gehören zum Pflichtwissen der Oberstufe.", "Novalis feierte die Nacht.")
order("Bringe die Werke in die Reihenfolge ihres Erscheinens.",
      ["Minna von Barnhelm (1767)", "Die Leiden des jungen Werthers (1774)", "Nathan der Weise (1779)",
       "Maria Stuart (1800)", "Der Sandmann (1816)"],
      "Von der Aufklärung über Sturm und Drang und Klassik bis zur Romantik.", "Die Jahreszahlen helfen.")
order("Bringe die Strömungen in ihre zeitliche Reihenfolge nach ihrem Beginn.",
      ["Aufklärung", "Empfindsamkeit", "Sturm und Drang", "Weimarer Klassik", "Romantik"],
      "Die Strömungen überlappen sich: Die Empfindsamkeit entsteht innerhalb der Aufklärung, Klassik und Romantik laufen teilweise parallel.",
      "Die Empfindsamkeit wurzelt in der Aufklärung.")
tf("Klassik und Romantik liefen zeitweise parallel.", True,
   "Richtig. Während Goethe und Schiller in Weimar wirkten, schrieben die Frühromantiker im nahen Jena.")
tf("Die Romantik lehnte Fantasie und Gefühl ab und vertraute nur der Vernunft.", False,
   "Falsch. Das beschreibt eher eine einseitige Aufklärung. Die Romantik feiert Fantasie, Traum und Gefühl.")
cloze("Kant definiert Aufklärung als „Ausgang des Menschen aus seiner selbstverschuldeten ___“.", [["Unmündigkeit"]],
      "Mündig ist, wer selbst denkt und entscheidet.", "Gegenteil von Mündigkeit.")
cloze("Das Sinnbild der Romantik ist die blaue ___ aus dem Roman „Heinrich von ___“.", [["Blume"], ["Ofterdingen"]],
      "Novalis' Roman erschien 1802 als Fragment.", "Der Held heißt Heinrich.")
cloze("Mit „Nathan der Weise“ verhalf Lessing dem reimlosen fünfhebigen ___ im deutschen Drama zum Durchbruch.", [["Jambus", "Blankvers"]],
      "Der Blankvers kam aus dem englischen Drama, besonders von Shakespeare.", "Unbetont – betont.")
short("Wer schrieb „Die Leiden des jungen Werthers“ und „Iphigenie auf Tauris“? (Nachname)", ["Goethe"],
      "Goethe prägte sowohl den Sturm und Drang als auch die Klassik.")
short("Welcher romantische Dichter schrieb „Mondnacht“ und „Aus dem Leben eines Taugenichts“? (Nachname)", ["Eichendorff", "von Eichendorff"],
      "Joseph von Eichendorff (1788–1857) gilt als wichtigster Lyriker der Spätromantik.")
mc("Was verbindet Sturm und Drang und Romantik?", ["Beide betonen Gefühl und Natur gegenüber der reinen Vernunft.",
   "Beide entstanden nach 1900.", "Beide lehnten Volkslieder ab.", "Beide schrieben nur Komödien."], 0,
   "Doch der Sturm und Drang rebelliert gegen Autorität, die Romantik sucht eher das Unendliche und Wunderbare.")
mc("Welche Schriftstellerin gehört zur Romantik?", ["Bettina von Arnim", "Anna Seghers", "Ingeborg Bachmann", "Annette von Droste-Hülshoff"], 0,
   "Bettina von Arnim (1785–1859) gehörte zum Kreis um ihren Bruder Clemens Brentano. Droste-Hülshoff wird meist dem Biedermeier zugerechnet, Seghers und Bachmann dem 20. Jahrhundert.",
   "Ihr Bruder war Clemens Brentano.")
free("Vergleiche in drei bis vier Sätzen das Menschenbild der Aufklärung mit dem der Romantik.",
     "Die Aufklärung sieht den Menschen als Vernunftwesen, das sich durch Bildung und eigenes Denken aus der Unmündigkeit "
     "befreien soll. Die Romantik betont dagegen Gefühl, Fantasie und Sehnsucht nach dem Unendlichen; sie interessiert sich für "
     "Traum, Nacht und das Unbewusste. Während die Aufklärung die Welt erklären will, will die Romantik sie „romantisieren“, "
     "also ihr das Geheimnis zurückgeben.",
     ["Aufklärung: Vernunft und Mündigkeit", "Romantik: Gefühl, Fantasie, Sehnsucht", "Vergleich ausdrücklich formuliert"])


# ------------------------------------------------------------------ Vormärz bis Gegenwart (11/12)
VERWANDLUNG = ("Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett zu einem "
               "ungeheueren Ungeziefer verwandelt.\n\n(Franz Kafka: Die Verwandlung, 1915, erster Satz; gemeinfrei)")
topic("vormaerz_gegenwart")
for werk, autor, ep, info in [
    ("Woyzeck", "Georg Büchner", "Vormärz",
     "Das Dramenfragment (entstanden 1836/37) zeigt einen einfachen Soldaten, der von Gesellschaft und Wissenschaft ausgenutzt wird."),
    ("Der Hessische Landbote", "Georg Büchner und Friedrich Ludwig Weidig", "Vormärz",
     "Die Flugschrift (1834) mit dem Motto „Friede den Hütten! Krieg den Palästen!“ rief die Landbevölkerung zum Widerstand auf."),
    ("Kleider machen Leute", "Gottfried Keller", "Realismus",
     "Die Novelle (1874) erzählt humorvoll, wie ein armer Schneider wegen seines Mantels für einen Grafen gehalten wird."),
    ("Bahnwärter Thiel", "Gerhart Hauptmann", "Naturalismus",
     "Die „novellistische Studie“ (1888) zeigt einen Menschen, der an Milieu und Trieb zerbricht, genau und fast wissenschaftlich beobachtet."),
    ("Vor Sonnenaufgang", "Gerhart Hauptmann", "Naturalismus",
     "Das soziale Drama (1889) über eine durch plötzlichen Reichtum verkommene Bauernfamilie löste bei der Uraufführung einen Skandal aus."),
    ("Der Gott der Stadt", "Georg Heym", "Expressionismus",
     "Das Gedicht (1910) zeigt die Großstadt als zerstörerischen Götzen: ein Kernmotiv des Expressionismus."),
    ("Das siebte Kreuz", "Anna Seghers", "Exilliteratur",
     "Seghers schrieb den Roman im Exil in Frankreich und Mexiko; er erschien 1942 zuerst in englischer Übersetzung in den USA."),
    ("Inventur", "Günter Eich", "Nachkriegsliteratur",
     "Das Gedicht (1945/47) zählt nur auf, was ein Gefangener besitzt. Es gilt als Muster der „Kahlschlag“-Lyrik."),
]:
    epoche_mc(f"Ordne „{werk}“ ({autor}) einer Epoche oder Strömung zu.", ep, info, "Achte auf Entstehungszeit und Thema.")
mc("Was ist mit „Vormärz“ gemeint?", ["die politisch engagierte Literatur zwischen etwa 1830 und der Märzrevolution 1848",
   "die Literatur jedes Monats Februar", "die Literatur vor dem Ersten Weltkrieg", "die Literatur des Mittelalters"], 0,
   "Heine, Büchner und das „Junge Deutschland“ kämpften gegen Zensur und für Freiheitsrechte.", "Märzrevolution 1848.")
mc("Welche Maßnahmen von 1819 schränkten die Literatur des Vormärz stark ein?", ["die Karlsbader Beschlüsse mit Pressezensur",
   "die Erfindung des Buchdrucks", "das Bürgerliche Gesetzbuch", "die Gründung der Gruppe 47"], 0,
   "Bücher unter 20 Bogen mussten vor dem Druck der Zensur vorgelegt werden. Viele Autoren wichen ins Ausland oder in Andeutungen aus.")
mc("Was kennzeichnet das Biedermeier im Unterschied zum Vormärz?", ["Rückzug ins Private, Häusliche und Idyllische",
   "offener politischer Kampf", "Großstadtlärm und Weltuntergang", "Sekundenstil"], 0,
   "Eduard Mörike, Adalbert Stifter und Annette von Droste-Hülshoff stehen für das Biedermeier.", "Häuslichkeit.")
mc("Welches Motto steht über Büchners Flugschrift „Der Hessische Landbote“ (1834)?", ["„Friede den Hütten! Krieg den Palästen!“",
   "„Sapere aude!“", "„Kunst = Natur – x“", "„Freude, schöner Götterfunken“"], 0,
   "Büchner prangerte die Ausbeutung der armen Landbevölkerung durch Fürsten und Beamte an und musste fliehen.",
   "Hütten gegen Paläste.")
mc("Warum ist „Woyzeck“ ein offenes Drama?", ["Es besteht aus lose verbundenen Szenen ohne festen Akt-Aufbau und blieb Fragment.",
   "Es spielt unter freiem Himmel.", "Es hat fünf streng gebaute Akte.", "Jeder darf mitspielen."], 0,
   "Die Reihenfolge der Szenen ist bis heute umstritten. Das offene Drama passt zum zerrissenen Leben der Hauptfigur.")
mc("Was erfährt Woyzeck durch den Doktor?", ["Er dient als Versuchsperson und darf nur Erbsen essen.", "Er wird zum Arzt ausgebildet.",
   "Er wird befördert.", "Er erbt ein Vermögen."], 0,
   "Büchner kritisiert eine Wissenschaft, die den Menschen nur als Objekt sieht.", "Der Doktor macht ein Experiment.")
mc("Was ist typisch für den poetischen Realismus?", ["Die Wirklichkeit wird gezeigt, aber künstlerisch verklärt; Hässliches wird oft ausgespart.",
   "Die Wirklichkeit wird im Sekundenstil abgebildet.", "Nur Märchen und Traumwelten.", "Gedichte ohne Satzzeichen."], 0,
   "Fontane, Storm, Keller und Raabe zeigen bürgerliches Leben mit Humor und Distanz.", "Poetisch = künstlerisch gestaltet.")
mc("Welche Gattung war im Realismus besonders beliebt?", ["die Novelle", "das Sonett", "die Hymne", "das Hörspiel"], 0,
   "Storm nannte die Novelle die „Schwester des Dramas“. Sie erzählt eine „unerhörte Begebenheit“ (Goethe).")
mc("Worum geht es in Fontanes „Effi Briest“ (1896)?", ["Eine junge Frau wird jung verheiratet, ihre Affäre wird Jahre später entdeckt und ihr Leben zerstört.",
   "Ein Schneider wird für einen Grafen gehalten.", "Ein Bahnwärter verliert seinen Sohn.", "Ein Mann verwandelt sich in einen Käfer."], 0,
   "Der Roman kritisiert ein starres Ehr- und Gesellschaftsdenken im Kaiserreich. Effis Vater sagt oft: „Das ist ein zu weites Feld.“")
mc("Was bedeutet die Formel von Arno Holz „Kunst = Natur – x“?", ["Kunst soll die Natur möglichst genau abbilden; x ist der Rest, den die Mittel nicht erfassen.",
   "Kunst ist wichtiger als Natur.", "Natur kommt in der Kunst nicht vor.", "Kunst ist Mathematik."], 0,
   "Ziel ist, das x möglichst klein zu machen. Daraus entstand der Sekundenstil.", "x soll möglichst klein werden.")
mc("Welche Faktoren bestimmen nach naturalistischer Auffassung den Menschen?", ["Vererbung, Milieu und die Zeitumstände",
   "der freie Wille allein", "die Sterne", "die Götter der Antike"], 0,
   "Diese Sicht (Determinismus) geht auf Hippolyte Taine und Émile Zola zurück, beeinflusst von Darwin.", "Herkunft und Umgebung.")
mc("Welche Erfahrung drückt Hofmannsthals „Chandos-Brief“ (1902) aus?", ["eine Sprachkrise: Die Worte zerfallen und reichen nicht mehr aus, die Welt zu erfassen",
   "eine Liebeserklärung", "eine Reisebeschreibung", "eine politische Forderung"], 0,
   "Lord Chandos schreibt, dass ihm abstrakte Worte „im Munde wie modrige Pilze“ zerfielen. Die Sprachskepsis prägt die Moderne.",
   "Es geht um die Grenzen der Sprache.")
mc("Welche Erzähltechnik nutzt Arthur Schnitzler in „Leutnant Gustl“ (1900) durchgehend?", ["den inneren Monolog", "den Briefroman",
   "den auktorialen Erzähler", "die Teichoskopie"], 0,
   "Der Leser ist ganz in Gustls Kopf. Schnitzler war damit einer der Ersten in der deutschsprachigen Literatur.")
mc("Lies den Satz. Was ist an diesem Romananfang ungewöhnlich?", ["Das Unmögliche wird ganz sachlich und nüchtern berichtet.",
   "Er ist in Versen geschrieben.", "Er ist ein Dialog.", "Er nennt keine Figur."], 0,
   "Die Verwandlung wird nicht erklärt. Diese Mischung aus Albtraum und Alltagston nennt man „kafkaesk“.", text=VERWANDLUNG)
short("Lies den Satz. Wie heißt die Hauptfigur mit vollem Namen?", ["Gregor Samsa"],
      "Gregor ist Handlungsreisender und ernährt seine Familie. Nach der Verwandlung wird er für sie zur Last.", text=VERWANDLUNG)
mc("Was bedeutet „kafkaesk“?", ["rätselhaft-bedrohlich wie in einem Albtraum, in dem man einer undurchschaubaren Macht ausgeliefert ist",
   "lustig und leicht", "romantisch-verträumt", "sachlich-wissenschaftlich"], 0,
   "Kafkas Figuren stehen oft anonymen Mächten gegenüber, etwa im Roman „Der Process“.")
mc("Welche Merkmale hat expressionistische Lyrik?", ["Reihungsstil, grelle Farben, Großstadt, Zerfall, Pathos und Weltende",
   "Schäferidylle und Hofleben", "strenge Gelehrtendichtung", "Kinderreime"], 0,
   "Die Expressionisten wollten das Innere ausdrücken und die erstarrte Gesellschaft aufrütteln.")
mc("Welche Anthologie (1919/1920) sammelte expressionistische Lyrik?", ["„Menschheitsdämmerung“", "„Des Knaben Wunderhorn“",
   "„Kinder- und Hausmärchen“", "„Die Horen“"], 0,
   "Kurt Pinthus gab sie heraus. Der Titel meint Untergang und Aufbruch zugleich.", "Dämmerung kann Abend oder Morgen sein.")
mc("Was ist typisch für die Neue Sachlichkeit der 1920er Jahre?", ["nüchterne, beobachtende Sprache, Großstadt und Alltag, Gebrauchslyrik",
   "Gefühlsausbrüche und Weltuntergangsvisionen", "Märchen und Mittelalter", "Barocke Vergänglichkeit"], 0,
   "Erich Kästner, Irmgard Keun und Alfred Döblin gehören dazu. Man wandte sich gegen das Pathos des Expressionismus.")
mc("Welche Technik nutzt Döblins Roman „Berlin Alexanderplatz“ (1929) besonders?", ["Montage: Zeitungsmeldungen, Werbung, Lieder und Erzählung werden kombiniert",
   "Briefform", "Versform", "nur Dialoge"], 0,
   "Die Montage ahmt die Reizüberflutung der Großstadt nach, ähnlich wie ein Film.", "Wie ein Filmschnitt.")
mc("Was geschah am 10. Mai 1933 in vielen deutschen Universitätsstädten?", ["Bücher unerwünschter Autoren wurden öffentlich verbrannt.",
   "Die Gruppe 47 wurde gegründet.", "Goethe wurde geboren.", "Die Mauer fiel."], 0,
   "Werke von Heine, Kästner, Tucholsky, Brecht, Mann, Remarque und vielen anderen wurden verbrannt. Viele Autoren gingen ins Exil.")
mc("Was meint der Begriff „innere Emigration“?", ["Autoren blieben in Deutschland, zogen sich aber aus der NS-Öffentlichkeit zurück",
   "Auswanderung nach Amerika", "eine Reise ins eigene Bundesland", "das Schreiben in Geheimschrift"], 0,
   "Der Begriff ist umstritten, weil er Anpassung und Widerstand schwer unterscheidbar macht.")
match("Ordne die Werke der Exilliteratur ihren Autoren zu.",
      [["Das siebte Kreuz", "Anna Seghers"], ["Schachnovelle", "Stefan Zweig"], ["Mephisto", "Klaus Mann"],
       ["Mutter Courage und ihre Kinder", "Bertolt Brecht"]],
      "Alle vier Werke entstanden im Exil zwischen 1936 und 1942.", "Brecht schrieb Dramen.")
mc("Was meint der Begriff „Kahlschlag“ in der Nachkriegsliteratur?", ["einen sprachlichen Neuanfang mit einfacher, ungeschmückter Sprache",
   "das Abholzen von Wäldern", "das Verbot aller Bücher", "eine Haarmode"], 0,
   "Nach dem Missbrauch der Sprache durch die NS-Propaganda wollten Autoren die Sprache „reinigen“. Eichs „Inventur“ ist ein Beispiel.")
mc("Welcher Autor bekannte sich 1952 ausdrücklich zur „Trümmerliteratur“?", ["Heinrich Böll", "Theodor Fontane", "Novalis", "Arno Holz"], 0,
   "In seinem „Bekenntnis zur Trümmerliteratur“ verteidigte Böll das Schreiben über Krieg, Heimkehr und Trümmer.", "Nobelpreis 1972.")
mc("Was war der „Bitterfelder Weg“ (1959) in der DDR?", ["ein Programm, das Schriftsteller in die Betriebe und Arbeiter zum Schreiben bringen sollte",
   "ein Wanderweg", "ein Autobahnprojekt", "ein Rechtschreibbuch"], 0,
   "Literatur sollte die Arbeitswelt darstellen. Brigitte Reimann und Christa Wolf arbeiteten zeitweise in Betrieben.")
mc("Auf welches Werk bezieht sich Ulrich Plenzdorfs „Die neuen Leiden des jungen W.“ (1972)?", ["auf Goethes „Die Leiden des jungen Werthers“",
   "auf Schillers „Räuber“", "auf Kafkas „Verwandlung“", "auf Büchners „Woyzeck“"], 0,
   "Der Jugendliche Edgar Wibeau zitiert Werther. Solche Bezüge zwischen Texten nennt man Intertextualität.", "W wie Werther.")
mc("Was ist Intertextualität?", ["der Bezug eines Textes auf andere Texte, z. B. durch Zitat, Anspielung oder Parodie",
   "ein Text im Internet", "eine Übersetzung", "ein Text ohne Titel"], 0,
   "Wer die Bezüge erkennt, versteht mehr. Plenzdorf und Goethe sind ein Paradebeispiel.")
mc("Was versteht man unter Wendeliteratur?", ["Literatur über den Umbruch von 1989/90 und die Wiedervereinigung",
   "Literatur über Wendeltreppen", "Gedichte, die man rückwärts lesen kann", "Literatur der Romantik"], 0,
   "Thomas Brussig, Ingo Schulze und Uwe Tellkamp („Der Turm“) erzählen vom Leben in der DDR und von der Wendezeit.")
mc("Welcher Gegenwartsroman (2009) entwirft eine Gesundheitsdiktatur und wird oft im Abitur gelesen?", ["„Corpus Delicti“ von Juli Zeh",
   "„Effi Briest“ von Fontane", "„Der Sandmann“ von Hoffmann", "„Woyzeck“ von Büchner"], 0,
   "In der „Methode“ ist Gesundheit oberste Bürgerpflicht. Der Roman fragt nach Freiheit und Selbstbestimmung.", "Eine Dystopie.")
mc("Welche Erfahrung verarbeitet Wolfgang Herrndorfs Jugendroman „Tschick“ (2010)?", ["eine Sommerreise zweier Außenseiter in einem geliehenen Lada",
   "einen Krieg im Mittelalter", "eine Verwandlung in ein Insekt", "eine Ehe im Kaiserreich"], 0,
   "Der Roman ist ein Roadmovie und ein Coming-of-Age-Roman.")
match("Ordne den Strömungen um 1900 ihr Merkmal zu.",
      [["Impressionismus", "flüchtige Sinneseindrücke und Stimmungen"], ["Symbolismus", "Dichtung als reine, geheimnisvolle Kunst"],
       ["Naturalismus", "genaue Abbildung sozialer Not"]],
      "Um 1900 existierten viele Strömungen nebeneinander. Man spricht auch von der Literatur der Jahrhundertwende.",
      "Impression = Eindruck.")
order("Bringe die Strömungen in ihre zeitliche Reihenfolge.",
      ["Vormärz", "Realismus", "Naturalismus", "Expressionismus", "Neue Sachlichkeit", "Exilliteratur"],
      "Vom Vormärz (bis 1848) bis zum Exil (1933–1945).", "Die Neue Sachlichkeit gehört zur Weimarer Republik.")
order("Bringe die Werke in die Reihenfolge ihres Erscheinens.",
      ["Effi Briest (1896)", "Die Verwandlung (1915)", "Berlin Alexanderplatz (1929)", "Die neuen Leiden des jungen W. (1972)",
       "Corpus Delicti (2009)"],
      "Vom Realismus über Moderne und Weimarer Republik bis zur Gegenwart.", "Achte auf die Jahreszahlen.")
match("Ordne die Werke ihren Autorinnen und Autoren zu.",
      [["Effi Briest", "Theodor Fontane"], ["Der Schimmelreiter", "Theodor Storm"], ["Woyzeck", "Georg Büchner"],
       ["Der Process", "Franz Kafka"]],
      "Fontane und Storm waren beide Realisten. Kafka schrieb in Prag.", "Zwei Theodors.")
tf("Georg Büchner starb schon mit 23 Jahren.", True,
   "Richtig. Büchner (1813–1837) starb in Zürich an Typhus. Er hinterließ trotzdem Werke, die heute zum Kanon gehören.")
tf("Der Naturalismus vermied Dialekt und Umgangssprache, um die Wirklichkeit zu verschönern.", False,
   "Falsch. Gerade Dialekt und Alltagssprache sollten die Wirklichkeit genau wiedergeben, z. B. in Hauptmanns „Die Weber“.")
tf("Theodor Fontane begann seine großen Romane erst mit fast 60 Jahren.", True,
   "Richtig. Vorher war Fontane Journalist, Kriegsberichterstatter und Theaterkritiker. „Effi Briest“ schrieb er mit über 70.")
cloze("Arno Holz fasste das naturalistische Kunstprogramm in der Formel „Kunst = Natur – ___“ zusammen.", [["x"]],
      "Je kleiner das x, desto näher kommt die Kunst der Natur.", "Ein Buchstabe.")
cloze("Am 10. Mai ___ verbrannten Nationalsozialisten öffentlich Bücher.", [["1933"]],
      "Heinrich Heine hatte schon 1821 geschrieben: „Dort, wo man Bücher verbrennt, verbrennt man auch am Ende Menschen.“",
      "Das Jahr der Machtübernahme.")
cloze("Die Novelle erzählt nach Goethe eine „sich ereignete unerhörte ___“.", [["Begebenheit"]],
      "Goethe sagte das 1827 zu Eckermann. Die Novelle konzentriert sich auf ein besonderes Ereignis.", "Ein Ereignis.")
short("Wie heißt die Schriftstellervereinigung, die ab 1947 die westdeutsche Literatur prägte?", ["Gruppe 47", "die Gruppe 47"],
      "Hans Werner Richter lud zu den Treffen ein. Dort lasen Autoren aus unveröffentlichten Texten vor.")
short("Welcher Autor schrieb „Bahnwärter Thiel“ und „Die Weber“? (Nachname)", ["Hauptmann", "Gerhart Hauptmann"],
      "Gerhart Hauptmann erhielt 1912 den Literaturnobelpreis.")
multi("Welche Autorinnen und Autoren gehören zur Gegenwartsliteratur nach 2000?", ["Juli Zeh", "Wolfgang Herrndorf", "Saša Stanišić",
      "Theodor Storm"], [0, 1, 2],
      "Stanišić erhielt 2019 den Deutschen Buchpreis für „Herkunft“. Storm war ein Realist des 19. Jahrhunderts.", "Einer lebte im 19. Jahrhundert.")
free("Erkläre in drei bis vier Sätzen, wie die Nachkriegsliteratur auf die Zeit des Nationalsozialismus reagierte. Nenne ein Beispiel.",
     "Nach 1945 misstrauten viele Autoren der großen, pathetischen Sprache, weil die NS-Propaganda sie missbraucht hatte. "
     "Sie wollten mit einem „Kahlschlag“ neu beginnen und schrieben knapp, nüchtern und genau. Günter Eichs Gedicht „Inventur“ "
     "zählt nur die wenigen Dinge eines Gefangenen auf. Außerdem setzten sich Autoren wie Borchert und Böll mit Krieg, Schuld und Heimkehr auseinander.",
     ["Bezug auf Sprachmissbrauch oder Neuanfang", "Merkmal der Sprache genannt", "passendes Beispiel"])


# ------------------------------------------------------------------ Epik, Drama und Lyrik interpretieren (11/12)
TUER = ("Ben hatte sich vorgenommen, es heute zu sagen. Er stand vor der Tür seines Vaters und zählte die Linien im Holz, "
        "siebzehn, achtzehn. Drinnen lief der Fernseher, wie jeden Abend seit dem Frühjahr. Was, wenn er gar nicht zuhörte? "
        "Was, wenn doch? Ben hob die Hand. Dann ließ er sie wieder sinken. Später, viel später, würde er oft an diesen Abend "
        "denken und daran, wie leicht es gewesen wäre, einfach zu klopfen.")
topic("interpretation")
mc("Lies den Auszug. Aus wessen Sicht wird überwiegend erzählt?", ["aus Bens Sicht in der Er-Form (personales Erzählen, interne Fokalisierung)",
   "aus der Sicht des Vaters", "in der Ich-Form", "aus der Sicht einer Kamera ohne Innensicht"], 0,
   "Wir erfahren Bens Gedanken und Wahrnehmungen, aber nicht, was der Vater denkt.", "Wessen Gedanken kennst du?", text=TUER)
mc("Lies den Auszug. Wie nennt man die Darstellung „Was, wenn er gar nicht zuhörte? Was, wenn doch?“?",
   ["erlebte Rede", "direkte Rede", "Botenbericht", "Erzählerkommentar"], 0,
   "Bens Gedanken stehen in der 3. Person und im Präteritum, aber ohne Anführungszeichen oder „dachte er“.",
   "Gedanken in der Er-Form ohne Redezeichen.", text=TUER)
mc("Lies den Auszug. Was ist „Später, viel später, würde er oft an diesen Abend denken“?", ["eine Vorausdeutung (Prolepse)",
   "eine Rückblende (Analepse)", "zeitdeckendes Erzählen", "ein innerer Monolog"], 0,
   "Der Erzähler greift in die Zukunft voraus. Das zeigt, dass er mehr weiß als Ben im Moment.", "Es geht um die Zukunft.", text=TUER)
mc("Lies den Auszug. Welche Wirkung hat das Zählen der Holzlinien („siebzehn, achtzehn“)?",
   ["Es dehnt die Zeit und zeigt Bens Nervosität und sein Zögern.", "Es zeigt, dass Ben gut rechnen kann.",
    "Es rafft die Zeit.", "Es beschreibt die Möbel des Vaters."], 0,
   "Ein unwichtiges Detail wird genau erzählt: Die Erzählzeit wird länger als die erzählte Zeit. Das macht die Anspannung spürbar.",
   text=TUER)
mc("Lies den Auszug. Welche symbolische Bedeutung kann die geschlossene Tür haben?", ["eine Grenze zwischen Vater und Sohn, die Ben nicht überwindet",
   "Sie zeigt, dass das Haus neu ist.", "Sie hat keine Bedeutung.", "Sie steht für Reichtum."], 0,
   "Räume und Gegenstände können semantisiert sein: Sie tragen Bedeutung über das Wörtliche hinaus.", text=TUER)
mc("Lies den Auszug. Was zeigt „wie jeden Abend seit dem Frühjahr“?", ["Etwas hat sich im Frühjahr verändert; der Fernseher steht für eine Gewohnheit, vielleicht für Rückzug.",
   "Der Vater mag Sport.", "Es ist Frühling.", "Ben schaut auch fern."], 0,
   "Iteratives Erzählen (was sich wiederholt) deutet hier auf eine länger andauernde Lage hin. Der Grund bleibt offen.",
   "Was ist seit dem Frühjahr anders?", text=TUER)
tf("Lies den Auszug. Man erfährt, was Ben seinem Vater sagen will.", False,
   "Falsch. Das „es“ bleibt offen. Solche Leerstellen regen den Leser zum Deuten an.", text=TUER)
match("Ordne die Begriffe der Erzähltextanalyse zu.",
      [["Erzählerbericht", "Der Erzähler schildert Handlung und Umgebung."], ["Figurenrede", "Die Figur spricht selbst, meist in Anführungszeichen."],
       ["erlebte Rede", "Gedanken in 3. Person und Präteritum ohne Redezeichen"], ["innerer Monolog", "Gedanken in 1. Person und Präsens ohne Redezeichen"]],
      "Je nach Darstellungsform rückt man näher an die Figur heran oder bleibt auf Distanz.", "Innerer Monolog: ich, Präsens.")
match("Ordne die Erzählsituationen nach Stanzel zu.",
      [["auktoriale Erzählsituation", "allwissender, kommentierender Erzähler außerhalb der Handlung"],
       ["personale Erzählsituation", "Erzählen aus der Wahrnehmung einer Figur ohne hörbaren Erzähler"],
       ["Ich-Erzählsituation", "der Erzähler ist selbst eine Figur der Handlung"]],
      "Franz K. Stanzel entwickelte dieses Modell. Daneben gibt es das genauere Modell von Gérard Genette.", "Auktor = Urheber.")
match("Ordne die Begriffe nach Genette zu.",
      [["Nullfokalisierung", "Der Erzähler weiß mehr als die Figuren."], ["interne Fokalisierung", "Der Erzähler weiß so viel wie eine Figur."],
       ["externe Fokalisierung", "Der Erzähler weiß weniger als die Figuren und beschreibt nur das Äußere."]],
      "Fokalisierung fragt: Wer nimmt wahr? Davon getrennt fragt man: Wer erzählt?", "Extern = von außen.")
match("Ordne die Begriffe zu.",
      [["homodiegetischer Erzähler", "ist Teil der erzählten Welt"], ["heterodiegetischer Erzähler", "ist nicht Teil der erzählten Welt"]],
      "Diegese ist die erzählte Welt. Ein Ich-Erzähler ist homodiegetisch.", "Homo- heißt gleich, hetero- heißt anders.")
mc("Was ist ein unzuverlässiger Erzähler?", ["ein Erzähler, dessen Darstellung der Leser aufgrund von Widersprüchen nicht trauen kann",
   "ein Erzähler, der zu spät kommt", "ein auktorialer Erzähler", "ein Erzähler ohne Namen"], 0,
   "Hinweise sind Widersprüche, Selbstrechtfertigungen oder Lücken. Der Leser muss die „wahre“ Geschichte rekonstruieren.")
mc("Was ist der Bewusstseinsstrom (stream of consciousness)?", ["eine radikale Form des inneren Monologs, die Gedanken assoziativ und oft ohne Satzordnung wiedergibt",
   "ein Fluss in einem Roman", "eine Form des Botenberichts", "ein auktorialer Kommentar"], 0,
   "Berühmt ist das Ende von James Joyces „Ulysses“. Im Deutschen nutzte Schnitzler den inneren Monolog.")
match("Ordne die Begriffe der Zeitgestaltung zu.",
      [["Analepse", "Rückwendung in die Vergangenheit"], ["Prolepse", "Vorgriff auf die Zukunft"],
       ["iteratives Erzählen", "einmal erzählt, was sich oft wiederholt"], ["Zeitsprung (Ellipse)", "ein Zeitraum wird ausgelassen"]],
      "Genette unterscheidet Ordnung (Reihenfolge), Dauer (Tempo) und Frequenz (Häufigkeit).", "Ana- heißt zurück.")
match("Ordne die Begriffe der Figurenanalyse zu.",
      [["statische Figur", "verändert sich im Verlauf der Handlung nicht"], ["dynamische Figur", "entwickelt sich im Verlauf der Handlung"],
       ["typisierte Figur", "verkörpert vor allem einen Typ, z. B. den Geizhals"], ["komplexe Figur", "hat viele, teils widersprüchliche Eigenschaften"]],
      "Diese Begriffe gehören zur Figurenkonzeption. Die Figurenkonstellation beschreibt dagegen die Beziehungen.", "Dynamisch = in Bewegung.")
mc("Was ist ein semantisierter Raum?", ["ein Schauplatz, der eine über das Wörtliche hinausgehende Bedeutung trägt",
   "ein Raum ohne Fenster", "das Klassenzimmer, in dem man liest", "ein Raum, der genau vermessen ist"], 0,
   "Beispiel: Die Enge einer Wohnung kann für die Enge einer Beziehung stehen.")
mc("Was ist eine Leerstelle in einem literarischen Text?", ["eine bewusst offen gelassene Information, die der Leser selbst füllen muss",
   "eine leere Seite", "ein Druckfehler", "ein fehlender Titel"], 0,
   "Der Literaturwissenschaftler Wolfgang Iser beschrieb, wie Leerstellen den Leser aktiv beteiligen.")
mc("Was ist eine Deutungshypothese in einer Interpretation?", ["eine begründete Annahme über die zentrale Aussage des Textes, die im Hauptteil geprüft wird",
   "die Nacherzählung des Textes", "die Meinung über den Autor", "eine Liste der Stilmittel"], 0,
   "Beispiel: „Der Auszug zeigt, wie Sprachlosigkeit zwischen Vater und Sohn eine Annäherung verhindert.“", "Hypothese = Vermutung.")
order("Bringe den Aufbau eines Interpretationsaufsatzes in eine sinnvolle Reihenfolge.",
      ["Einleitung mit Basissatz und Deutungshypothese", "knappe Inhaltswiedergabe und Einordnung", "Analyse von Inhalt, Form und Sprache",
       "Deutung im Zusammenhang", "Schluss: Ergebnis, Bezug zur Hypothese, ggf. Wertung"],
      "Analyse und Deutung werden im Hauptteil eng verknüpft.", "Die Hypothese steht vorne.")
mc("Was gehört in den Basissatz einer Interpretation?", ["Autor, Titel, Textsorte, Erscheinungsjahr und Thema", "die Lieblingsstelle",
   "das Ende der Handlung", "die eigene Meinung"], 0,
   "Der Basissatz informiert knapp über das Wichtigste. Danach folgt die Deutungshypothese.")
match("Ordne die Vorgehensweisen im Hauptteil zu.",
      [["lineares (textchronologisches) Vorgehen", "Man folgt dem Text Abschnitt für Abschnitt."],
       ["aspektorientiertes Vorgehen", "Man ordnet nach Gesichtspunkten wie Figuren, Raum, Sprache."]],
      "Aspektorientiert wirkt oft geordneter, linear ist bei kurzen Texten übersichtlich.", "Aspekt = Gesichtspunkt.")
mc("Welcher Satz verbindet Analyse und Deutung gelungen?", ["„Die erlebte Rede (Z. 3 f.) rückt Bens Zweifel nah an den Leser und zeigt seine Unsicherheit.“",
   "„In Zeile 3 steht eine erlebte Rede.“", "„Ben ist halt unsicher.“", "„Der Text ist gut geschrieben.“"], 0,
   "Gute Interpretationen benennen ein Mittel, belegen es und erklären seine Funktion.", "Mittel + Beleg + Funktion.")
mc("Wie zitiert man eine Textstelle, die über zwei Zeilen geht?", ["„Was, wenn er gar nicht zuhörte?“ (Z. 3 f.)",
   "Was, wenn er gar nicht zuhörte? (irgendwo)", "„Was, wenn er gar nicht zuhörte?“ (Seite?)", "(Z. 3 f.) ohne Zitat"], 0,
   "„f.“ steht für „folgende Zeile“, „ff.“ für mehrere folgende Zeilen.", "f. = folgende.")
mc("Was macht man, wenn man in einem Zitat etwas auslässt?", ["Man kennzeichnet die Auslassung mit […].", "Man lässt es unbemerkt weg.",
   "Man schreibt das Wort „Lücke“.", "Man setzt drei Ausrufezeichen."], 0,
   "Auslassungen und eigene Ergänzungen stehen in eckigen Klammern, damit das Zitat korrekt bleibt.")
match("Ordne die Interpretationsansätze zu.",
      [["werkimmanent", "nur der Text selbst wird gedeutet"], ["biografisch", "Leben des Autors wird einbezogen"],
       ["literaturhistorisch", "Epoche und Entstehungszeit werden einbezogen"], ["psychoanalytisch", "unbewusste Wünsche und Ängste werden gedeutet"]],
      "Jeder Ansatz beleuchtet andere Seiten. In der Schule verbindet man meist werkimmanente und historische Zugänge.", "Immanent = innewohnend.")
mc("Was ist der hermeneutische Zirkel?", ["Man versteht das Ganze aus den Teilen und die Teile aus dem Ganzen und vertieft so schrittweise das Verständnis.",
   "ein Kreis aus Stühlen im Unterricht", "eine Zeichenregel", "ein Reimschema"], 0,
   "Vorverständnis und genaue Lektüre verändern sich gegenseitig. Hermeneutik ist die Lehre vom Verstehen.")
tf("Literarische Texte haben genau eine richtige Deutung.", False,
   "Falsch. Mehrdeutigkeit gehört zur Literatur. Eine Deutung muss aber am Text begründet und nachvollziehbar sein.",
   "Plausibel statt eindeutig.")
tf("In einer Interpretation steht die Inhaltswiedergabe im Präsens.", True,
   "Richtig. Auch Analyse und Deutung schreibt man im Präsens.")
mc("Was untersucht man bei der Analyse einer Dramenszene besonders?", ["Gesprächsverlauf, Redeanteile, Sprechhandlungen und Figurenbeziehungen",
   "die Schriftart der Ausgabe", "den Preis der Eintrittskarte", "die Länge des Vorhangs"], 0,
   "Man fragt auch, welche Funktion die Szene für das ganze Drama hat (z. B. Exposition, Wendepunkt).")
mc("Was ist eine Sprechhandlung (Sprechakt)?", ["das, was jemand mit einer Äußerung tut, z. B. drohen, bitten, versprechen",
   "eine laute Rede", "eine Regieanweisung", "ein Bühnenumbau"], 0,
   "John L. Austin und John Searle beschrieben Sprechakte. In der Szenenanalyse zeigen sie Machtverhältnisse.")
mc("Welche Frage gehört zum Gedichtvergleich?", ["Wie gestalten zwei Gedichte das gleiche Motiv unterschiedlich, und wie hängt das mit ihrer Zeit zusammen?",
   "Welches Gedicht ist länger?", "Welches Gedicht hat das schönere Papier?", "Welcher Dichter war älter?"], 0,
   "Beim Vergleich stellt man Gemeinsamkeiten und Unterschiede heraus und deutet sie, oft vor dem Epochenhintergrund.")
order("Bringe die Schritte eines Gedichtvergleichs in eine sinnvolle Reihenfolge.",
      ["Einleitung mit beiden Gedichten und Vergleichsaspekt", "Interpretation des ersten Gedichts", "Interpretation des zweiten Gedichts mit Bezügen zum ersten",
       "Vergleich von Gemeinsamkeiten und Unterschieden", "Fazit"],
      "Alternativ kann man beide Gedichte auch direkt Aspekt für Aspekt vergleichen.", "Zuerst stellt man beide vor.")
mc("Was ist eine gestaltende Interpretation?", ["ein eigener Text (z. B. Brief, innerer Monolog), der eine Deutung kreativ umsetzt",
   "eine Interpretation mit vielen Farben", "eine Abschrift des Originals", "eine Zusammenfassung"], 0,
   "Sie muss zur Figur, zur Situation und zur Sprache des Ausgangstextes passen.")
mc("Was ist das Motiv eines Textes?", ["ein wiederkehrendes, inhaltliches Element wie Abschied, Reise oder Tür", "der Grund des Autors zu schreiben",
   "die Seitenzahl", "das Versmaß"], 0,
   "Motive gibt es über Epochen hinweg. Das Thema ist allgemeiner, z. B. Einsamkeit.")
mc("Was unterscheidet Thema und Motiv?", ["Das Thema ist der allgemeine Gegenstand (z. B. Sprachlosigkeit), das Motiv ein konkretes Element (z. B. die geschlossene Tür).",
   "Es gibt keinen Unterschied.", "Das Motiv ist immer der Titel.", "Das Thema ist immer eine Person."], 0,
   "Im Auszug ist das Thema die Sprachlosigkeit zwischen Vater und Sohn; die Tür ist ein Motiv.")
mc("Was ist eine Novelle im engeren Sinn?", ["eine Erzählung mittlerer Länge um ein unerhörtes Ereignis mit Wendepunkt",
   "ein Roman mit vielen Handlungssträngen", "ein Gedicht", "eine Zeitungsmeldung"], 0,
   "Häufig hat sie ein Dingsymbol, etwa den Falken (Falkentheorie nach Paul Heyse).")
short("Wie nennt man die Lehre vom Verstehen und Auslegen von Texten?", ["Hermeneutik", "die Hermeneutik"],
      "Der Begriff kommt vom griechischen Götterboten Hermes, der Botschaften überbrachte und erklärte.", "Benannt nach einem Götterboten.")
short("Wie heißt ein Vorgriff auf ein späteres Geschehen in einer Erzählung (Fachbegriff nach Genette)?", ["Prolepse", "Vorausdeutung"],
      "Das Gegenteil ist die Analepse (Rückblende).")
cloze("Die Wiedergabe von Gedanken in der 1. Person und im Präsens ohne Anführungszeichen heißt ___ ___.", [["innerer"], ["Monolog"]],
      "Im Unterschied dazu steht erlebte Rede in der 3. Person und im Präteritum.", "Ein Selbstgespräch im Kopf.")
cloze("Eine Auslassung im Zitat kennzeichnet man mit drei Punkten in ___ Klammern.", [["eckigen"]],
      "Beispiel: „Ben hob die Hand. […] Dann ließ er sie wieder sinken.“", "Nicht rund, sondern …")
multi("Welche Fragen helfen bei der Analyse eines Erzähltextes?", ["Wer erzählt, und wer nimmt wahr?", "Wie wird die Zeit gestaltet?",
      "Welche Bedeutung haben Räume und Gegenstände?", "Wie viel kostet das Buch?"], [0, 1, 2],
      "Erzählinstanz, Zeit und Raum sind zentrale Analysekategorien.", "Eine Frage hat nichts mit dem Text zu tun.")
mc("Was unterscheidet Autor und Erzähler?", ["Der Autor ist die reale Person, der Erzähler eine von ihm geschaffene Instanz im Text.",
   "Beide sind immer dieselbe Person.", "Der Erzähler schreibt das Buch, der Autor liest es vor.", "Der Autor kommt nur in Gedichten vor."], 0,
   "Darum schreibt man in einer Interpretation „der Erzähler berichtet“, nicht „Kafka berichtet“, wenn es um die Erzählinstanz geht.",
   "Wer ist real, wer erfunden?")
mc("Was ist ein Dingsymbol?", ["ein Gegenstand, der mehrfach auftaucht und symbolische Bedeutung für das Geschehen gewinnt",
   "ein Gegenstand auf dem Buchumschlag", "ein Requisit, das niemand bemerkt", "ein Zeichen für Satzende"], 0,
   "In Novellen ist das Dingsymbol oft zentral, nach Paul Heyse der „Falke“ der Geschichte.", "Ein Gegenstand mit Bedeutung.")
mc("Was ist ein Erzählerkommentar?", ["eine wertende oder erklärende Äußerung des Erzählers über das Geschehen",
   "eine Fußnote des Verlags", "die Figurenrede", "ein Klappentext"], 0,
   "Kommentare sind typisch für auktoriales Erzählen: „Er ahnte nicht, welchen Fehler er gerade beging.“")
tf("Eine Prolepse kann Spannung erzeugen, obwohl sie etwas vorwegnimmt.", True,
   "Richtig. Man weiß dann, was geschehen wird, und fragt sich umso mehr, wie und warum es dazu kommt.")
match("Ordne die Äußerungen dem Sprechakt zu.",
      [["„Wenn du das tust, erzähle ich alles.“", "Drohung"], ["„Könntest du mir kurz helfen?“", "Bitte"],
       ["„Ich komme morgen bestimmt.“", "Versprechen"], ["„Da hast du recht.“", "Zustimmung"]],
      "Was eine Äußerung bewirken soll, zeigt sich oft erst im Zusammenhang.", "Was tut der Sprecher mit dem Satz?")
mc("Welche Funktion haben Regieanweisungen für die Analyse einer Dramenszene?", ["Sie geben Hinweise auf Gefühle, Verhalten, Raum und Atmosphäre.",
   "Sie sind für die Analyse unwichtig.", "Sie enthalten immer die Lösung.", "Sie sind nur für Techniker gedacht."], 0,
   "Ein „(zögernd)“ oder „(wendet sich ab)“ kann die Bedeutung eines Satzes völlig verändern.")
cloze("Genette unterscheidet bei der Zeitgestaltung Ordnung, Dauer und ___.", [["Frequenz", "Häufigkeit"]],
      "Frequenz meint, wie oft ein Ereignis erzählt wird: einmal (singulativ), wiederholt (repetitiv) oder einmal für viele Male (iterativ).",
      "Wie oft?")
mc("Woran erkennt man einen Wendepunkt in einer Erzählung?", ["Die Lage oder Haltung einer Figur ändert sich entscheidend.",
   "Ein neues Kapitel beginnt.", "Der Erzähler macht eine Pause.", "Es kommt ein Dialog vor."], 0,
   "Im Auszug fehlt der Wendepunkt bewusst: Ben klopft nicht. Gerade das Ausbleiben ist bedeutsam.")
free("Formuliere eine Einleitung (Basissatz und Deutungshypothese) für eine Interpretation des Auszugs über Ben vor der Tür. Erfinde Autor und Titel nicht, sondern schreibe „im vorliegenden Auszug“.",
     "Im vorliegenden Auszug aus einer Erzählung zögert der Jugendliche Ben vor der Zimmertür seines Vaters, dem er etwas "
     "Wichtiges sagen will. Der Text zeigt, wie Sprachlosigkeit und Angst vor Zurückweisung eine Annäherung zwischen Vater und "
     "Sohn verhindern, und deutet durch eine Vorausdeutung an, dass Ben diese verpasste Chance später bereut.",
     ["Textsorte und Situation knapp benannt", "überzeugende Deutungshypothese", "Präsens und sachlicher Stil"], text=TUER)


# ------------------------------------------------------------------ Sachtextanalyse und materialgestütztes Schreiben (11/12)
LANGEWEILE = ("Lob der Leere\n\n"
              "Langeweile hat einen schlechten Ruf. Kaum entsteht eine Lücke im Tag, greifen wir zum Smartphone. Dabei spricht "
              "vieles dafür, die Leere auszuhalten. In einigen psychologischen Studien entwickelten Menschen nach einer "
              "langweiligen Aufgabe in Kreativtests mehr Ideen als andere. Das Gehirn nutzt Pausen offenbar, um Erfahrungen zu "
              "ordnen und neue Verbindungen zu knüpfen. Wer jede freie Minute mit Kurzvideos füllt, nimmt sich diese Chance. "
              "Natürlich ist nicht jede Langeweile fruchtbar; wer dauerhaft unterfordert ist, leidet. Doch ein Nachmittag ohne "
              "Programm ist kein verlorener Nachmittag. Vielleicht ist er sogar der Anfang von etwas Neuem.")
TABELLE = ("Erfundene Beispieldaten für eine Übung:\n"
           "Anteil der Befragten (14–19 Jahre), die mindestens einmal pro Woche ein gedrucktes Buch lesen\n"
           "2015: 40 %   |   2020: 36 %   |   2025: 30 %\n"
           "Befragte je Jahr: 500")
topic("sachtextanalyse")
mc("Lies den Text. Welche These vertritt der Text?", ["Langeweile auszuhalten kann sinnvoll sein und Kreativität fördern.",
   "Smartphones sollten verboten werden.", "Langeweile macht immer krank.", "Kurzvideos sind die beste Pause."], 0,
   "Die These steht im dritten Satz („Dabei spricht vieles dafür, die Leere auszuhalten.“) und wird danach begründet.",
   "Was soll der Leser am Ende glauben?", text=LANGEWEILE)
mc("Lies den Text. Um welche Textsorte handelt es sich am ehesten?", ["einen meinungsbildenden, essayistischen Sachtext",
   "eine Nachricht", "eine Gebrauchsanweisung", "ein Gesetz"], 0,
   "Der Text vertritt eine Position, argumentiert und endet offen-nachdenklich. Das spricht für einen Essay oder Kommentar.",
   "Gibt es eine Meinung?", text=LANGEWEILE)
mc("Lies den Text. Welche Funktion hat der Satz „Natürlich ist nicht jede Langeweile fruchtbar …“?", ["Er räumt eine Einschränkung ein (Konzession) und macht die Argumentation glaubwürdiger.",
   "Er widerspricht der These vollständig.", "Er ist ein Beispiel.", "Er nennt eine Quelle."], 0,
   "Wer Grenzen der eigenen Position zugibt, wirkt differenziert. Mit „Doch“ kehrt der Text zur These zurück.",
   "Achte auf „Natürlich“ und „Doch“.", text=LANGEWEILE)
mc("Lies den Text. Welcher Satz ist eine Sachinformation und keine Wertung?", ["„In einigen psychologischen Studien entwickelten Menschen nach einer langweiligen Aufgabe in Kreativtests mehr Ideen als andere.“",
   "„Langeweile hat einen schlechten Ruf.“", "„Ein Nachmittag ohne Programm ist kein verlorener Nachmittag.“",
   "„Vielleicht ist er sogar der Anfang von etwas Neuem.“"], 0,
   "Der Satz berichtet ein überprüfbares Ergebnis. Die anderen Sätze enthalten Einschätzungen.", "Welcher Satz ist überprüfbar?",
   text=LANGEWEILE)
mc("Lies den Text. Welche Wirkung hat das „wir“ in „greifen wir zum Smartphone“?", ["Es schließt Autor und Leser ein und schafft Nähe (inklusives Wir).",
   "Es meint nur den Autor.", "Es grenzt den Leser aus.", "Es ist ein Fehler."], 0,
   "Das inklusive Wir lädt den Leser ein, sich selbst wiederzuerkennen. So wirkt die Kritik weniger belehrend.", text=LANGEWEILE)
mc("Lies den Text. Was ist an der Belegführung kritisch zu sehen?", ["Die Studien werden nicht genau genannt, und „offenbar“ zeigt, dass die Erklärung nicht gesichert ist.",
   "Es gibt zu viele Quellenangaben.", "Der Text nennt nur Zahlen.", "Der Text hat keine These."], 0,
   "In einer Analyse darf man die Qualität der Belege beurteilen. Vorsichtige Wörter wie „offenbar“ verraten Unsicherheit.",
   text=LANGEWEILE)
mc("Lies den Text. Wie ist der Schluss gestaltet?", ["als offener, optimistischer Ausblick", "als Zusammenfassung aller Studien",
   "als Befehl an die Leser", "als Gegenthese"], 0,
   "„Vielleicht“ öffnet einen Denkraum. Typisch für den Essay ist dieser nachdenkliche, nicht abschließende Ton.", text=LANGEWEILE)
order("Lies den Text. Bringe die Schritte seines Gedankengangs in die richtige Reihenfolge.",
      ["Problem: Langeweile wird sofort vermieden", "These: Leere aushalten lohnt sich", "Beleg: Studien zur Kreativität",
       "Erklärung: Gehirn ordnet in Pausen", "Einschränkung: dauerhafte Unterforderung schadet", "Ausblick: Langeweile als Anfang"],
      "So erfasst man den Gedankengang eines Sachtextes: Abschnitt für Abschnitt nach seiner Funktion.", text=LANGEWEILE)
tf("Lies den Text. Der Text fordert, Smartphones ganz abzuschaffen.", False,
   "Falsch. Er kritisiert nur den Reflex, jede Lücke zu füllen. Man darf einem Text keine Position unterstellen, die er nicht vertritt.",
   text=LANGEWEILE)
mc("Lies die Tabelle. Welche Aussage trifft zu?", ["Der Anteil sinkt von 2015 bis 2025 um 10 Prozentpunkte.",
   "Der Anteil sinkt um 10 Prozent.", "Der Anteil steigt.", "Der Anteil bleibt gleich."], 0,
   "Von 40 % auf 30 % sind es 10 Prozentpunkte. Bezogen auf den Ausgangswert ist das ein Rückgang um 25 Prozent.",
   "Prozentpunkte sind nicht dasselbe wie Prozent.", text=TABELLE)
short("Lies die Tabelle. Um wie viel Prozent (bezogen auf 2015) ist der Anteil bis 2025 gesunken?", ["25", "25 %", "25 Prozent"],
      "(40 − 30) : 40 = 0,25, also 25 Prozent. Die Differenz der Anteile beträgt 10 Prozentpunkte.", "Teile die Differenz durch den Ausgangswert.",
      text=TABELLE)
mc("Lies die Tabelle. Was solltest du bei der Auswertung zusätzlich prüfen?", ["Quelle, Erhebungsmethode und Größe der Stichprobe",
   "die Schriftart", "die Farbe der Tabelle", "nichts, Zahlen sprechen für sich"], 0,
   "Zahlen brauchen Kontext: Wer hat wie viele Personen wie befragt? Hier sind es zudem erfundene Übungsdaten.", text=TABELLE)
tf("Lies die Tabelle. Aus den Zahlen folgt sicher, dass Jugendliche weniger lesen.", False,
   "Falsch. Erfasst ist nur das gedruckte Buch. Vielleicht lesen viele digital oder andere Textformen. Schlussfolgerungen müssen zur Datenlage passen.",
   text=TABELLE)
order("Bringe die Schritte einer Sachtextanalyse in eine sinnvolle Reihenfolge.",
      ["Einleitung: Autor, Titel, Textsorte, Quelle, Thema", "Kernaussage und These benennen", "Gedankengang und Argumentationsstruktur darstellen",
       "sprachliche Mittel und ihre Wirkung untersuchen", "Intention und Wirkung bewerten"],
      "Inhalt, Aufbau, Sprache und Intention werden im Zusammenhang betrachtet.", "Zuerst die Basisinformationen.")
match("Ordne den Textsorten ihr Merkmal zu.",
      [["Nachricht", "knappe, sachliche Information nach den W-Fragen"], ["Kommentar", "begründete Meinung zu einem aktuellen Thema"],
       ["Essay", "versuchsweises, persönliches Nachdenken über eine Frage"], ["Reportage", "anschaulicher Bericht mit Augenzeugenperspektive"]],
      "Essay kommt vom französischen essai: Versuch.", "Essai = Versuch.")
match("Ordne die redeeinleitenden Verben ihrer Funktion zu.",
      [["räumt ein", "gibt eine Einschränkung zu"], ["kritisiert", "bewertet negativ"], ["betont", "hebt hervor"],
       ["folgert", "zieht einen Schluss"]],
      "Präzise Verben zeigen, was der Autor mit einer Aussage tut. „Sagt“ ist meist zu ungenau.", "Einräumen = zugeben.")
mc("Wie gibt man eine Aussage des Autors in der Analyse korrekt wieder?", ["„Die Autorin betont, Langeweile könne kreativ machen.“",
   "„Die Autorin sagt: Langeweile macht kreativ, glaubt mir.“", "„Ich finde Langeweile auch gut.“", "„Langeweile macht kreativ.“"], 0,
   "Indirekte Rede mit Konjunktiv I und ein treffendes Verb zeigen, dass man die Position des Textes wiedergibt.", "Konjunktiv I.")
match("Ordne die Argumentationsstrategien zu.",
      [["Plausibilitätsargument", "beruft sich auf allgemein Einleuchtendes"], ["Faktenargument", "stützt sich auf Daten und Studien"],
       ["Analogie", "überträgt einen Vergleichsfall"], ["Konzession", "gesteht einen Einwand zu, um ihn dann einzuschränken"]],
      "In der Analyse fragt man, wie überzeugend die Strategie im konkreten Fall ist.", "Konzession = Zugeständnis.")
mc("Was ist eine rhetorische Strategie der Abwertung?", ["Die Gegenposition wird lächerlich gemacht, statt sie sachlich zu widerlegen.",
   "Man nennt eine Quelle.", "Man gibt ein Beispiel.", "Man fasst zusammen."], 0,
   "Abwertungen wirken stark, sind aber unfair. In einer Analyse sollte man sie benennen.")
mc("Was ist beim materialgestützten informierenden Schreiben zentral?", ["Informationen aus mehreren Materialien auswählen, ordnen und zu einem eigenen, adressatengerechten Text verbinden",
   "jedes Material der Reihe nach zusammenfassen", "nur die eigene Meinung schreiben", "die Materialien abschreiben"], 0,
   "Man gliedert nach Sachaspekten, nicht nach Materialien, und gibt die Herkunft der Informationen an.", "Synthese statt Reihung.")
mc("Woran richtet man einen materialgestützten Text vor allem aus?", ["an Schreibziel, Adressat und Textsorte, die die Aufgabe nennt",
   "an der Reihenfolge der Materialien", "an der Länge der Materialien", "an der Lieblingsfarbe"], 0,
   "Ein Artikel für die Schülerzeitung klingt anders als ein Lexikonbeitrag. Die Aufgabe legt die Situation fest.")
mc("Was unterscheidet materialgestütztes argumentierendes Schreiben vom informierenden?", ["Man entwickelt eine eigene begründete Position und nutzt das Material als Beleg.",
   "Man darf keine Materialien verwenden.", "Es gibt keinen Unterschied.", "Man schreibt nur Stichpunkte."], 0,
   "Typische Formen sind Kommentar, Essay oder Rede. Das Material stützt die eigenen Argumente.")
multi("Was gehört zu einem guten materialgestützten Text?", ["eine klare Gliederung nach Aspekten", "Belege aus dem Material mit Quellenhinweis",
      "eigene Formulierungen statt Abschreiben", "alle Materialien vollständig abgeschrieben"], [0, 1, 2],
      "Abschreiben ohne Kennzeichnung ist ein Plagiat.", "Eine Antwort beschreibt ein Plagiat.")
mc("Was ist ein Plagiat?", ["die Übernahme fremder Texte oder Gedanken ohne Angabe der Quelle", "ein korrekt gekennzeichnetes Zitat",
   "eine eigene Idee", "eine Paraphrase mit Quellenangabe"], 0,
   "Auch umformulierte Gedanken brauchen eine Quellenangabe.", "Fremdes als Eigenes ausgeben.")
mc("Was ist eine Paraphrase?", ["die Wiedergabe eines fremden Gedankens mit eigenen Worten, mit Quellenangabe", "ein wörtliches Zitat",
   "eine erfundene Quelle", "eine Überschrift"], 0, "Paraphrasieren ist oft besser als lange Zitate. Die Quelle nennt man trotzdem.")
mc("Wie prüft man die Verlässlichkeit einer Internetquelle?", ["Impressum, Autor, Datum, Belege und Absicht der Seite prüfen und mit anderen Quellen vergleichen",
   "Wenn sie oben in der Suchliste steht, stimmt sie.", "Viele Likes beweisen Richtigkeit.", "Je mehr Ausrufezeichen, desto glaubwürdiger."], 0,
   "Seriöse Quellen nennen Verantwortliche, belegen Aussagen und trennen Information von Werbung.")
mc("Worauf muss man bei KI-generierten Texten besonders achten?", ["Sie können flüssig klingen und trotzdem falsche Fakten oder erfundene Quellen enthalten.",
   "Sie sind immer fehlerfrei.", "Sie enthalten nie Wertungen.", "Sie dürfen nie gelesen werden."], 0,
   "Darum prüft man Aussagen an verlässlichen Quellen und kennzeichnet, wo man KI genutzt hat.", "Gut klingen heißt nicht richtig sein.")
match("Ordne die Arbeitsformen zu.",
      [["Exzerpt", "geordneter Auszug wichtiger Informationen aus einem Text"], ["Konspekt", "knappe Gliederung eines Textes in eigenen Worten"],
       ["Thesenpapier", "zentrale Thesen eines Vortrags zum Mitlesen"]],
      "Alle drei helfen beim Vorbereiten von Referaten und Klausuren.", "Thesenpapier = für Zuhörer.")
mc("Was ist ein Leitartikel?", ["ein Kommentar auf einer prominenten Seite, der die Haltung der Redaktion zu einem wichtigen Thema zeigt",
   "die erste Nachricht des Tages", "eine Anzeige", "ein Leserbrief"], 0,
   "Leitartikel stehen meist auf Seite 1 oder 2 und werden oft von leitenden Redakteuren geschrieben.")
mc("Was ist das Feuilleton?", ["der Kulturteil einer Zeitung", "der Sportteil", "der Wetterbericht", "die Werbebeilage"], 0,
   "Im Feuilleton stehen Rezensionen, Essays und Debatten über Kunst, Literatur und Gesellschaft.", "Kultur.")
tf("In einer Sachtextanalyse gibt man die Position des Autors wieder und beurteilt sie erst am Ende.", True,
   "Richtig. Zuerst wird beschrieben und analysiert, dann bewertet. So bleiben Darstellung und eigene Meinung getrennt.")
tf("Eine Wertung erkennt man oft an wertenden Adjektiven, Modalwörtern wie „leider“ oder an Forderungen.", True,
   "Richtig. Sachinformationen sind überprüfbar, Wertungen drücken eine Haltung aus.")
tf("Bei materialgestütztem Schreiben muss man jedes Material gleich ausführlich verwenden.", False,
   "Falsch. Man wählt aus, was für Schreibziel und Adressat wichtig ist. Nicht jedes Material ist gleich ergiebig.")
cloze("Die Differenz zwischen 40 % und 30 % beträgt 10 ___.", [["Prozentpunkte", "Prozentpunkten"]],
      "Prozentpunkte geben den Abstand zwischen zwei Prozentangaben an.", "Nicht „Prozent“.")
cloze("Fremde Gedanken mit eigenen Worten wiederzugeben, heißt ___. Wer dabei die Quelle verschweigt, begeht ein ___.",
      [["paraphrasieren", "Paraphrasieren"], ["Plagiat"]], "Quellenangaben gehören zu jeder Übernahme.", "Para- heißt neben.")
cloze("Die Absicht, die ein Autor mit seinem Text verfolgt, nennt man ___.", [["Intention", "Autorintention", "Absicht"]],
      "Typische Intentionen: informieren, überzeugen, unterhalten, appellieren.", "Lateinisch intendere.")
short("Wie heißt ein Zugeständnis an die Gegenseite, das man anschließend einschränkt („Zwar …, aber …“)?", ["Konzession", "Zugeständnis"],
      "Konzessive Konnektoren sind zwar, obwohl, zugegeben, natürlich.", "Lateinisch concedere.")
short("Wie nennt man die Gruppe, für die ein Text geschrieben ist?", ["Adressaten", "Adressat", "Zielgruppe", "Adressatenkreis"],
      "Der Adressatenbezug bestimmt Wortwahl, Satzbau und Auswahl der Informationen.")
mc("Welche Achsenbeschriftung fehlt, wenn ein Diagramm nur Zahlen ohne Einheit zeigt?", ["die Einheit (z. B. Prozent, Anzahl, Euro)",
   "die Farbe", "der Name des Lesers", "die Schriftgröße"], 0,
   "Ohne Einheit kann man Zahlen nicht deuten. Auch Zeitraum und Quelle gehören zu jeder Grafik.")
mc("Was ist ein typischer Fehler bei der Diagrammauswertung?", ["aus einem Zusammenhang (Korrelation) vorschnell eine Ursache abzuleiten",
   "die Überschrift zu lesen", "die Achsen zu beachten", "die Quelle zu prüfen"], 0,
   "Dass zwei Werte gleichzeitig steigen, heißt nicht, dass einer den anderen verursacht.")
mc("Lies den Text. Welche Wirkung hat die Überschrift „Lob der Leere“?", ["Die Alliteration macht neugierig und kündigt eine ungewöhnliche Position an.",
   "Sie fasst eine Studie zusammen.", "Sie ist eine neutrale Nachrichtenzeile.", "Sie hat keinen Bezug zum Text."], 0,
   "Wer etwas Ungeliebtes „lobt“, überrascht. Überschriften gehören zur Analyse der äußeren Gestaltung.", "Zweimal L.", text=LANGEWEILE)
mc("Was unterscheidet einen Essay von einer Erörterung?", ["Der Essay ist freier, persönlicher und muss nicht zu einem abschließenden Urteil kommen.",
   "Der Essay hat feste Gliederungspunkte.", "Der Essay enthält keine Gedanken.", "Es gibt keinen Unterschied."], 0,
   "Der Essay umkreist eine Frage, darf abschweifen und mit Bildern und Pointen arbeiten. Die Erörterung ist streng gegliedert.")
match("Ordne zu: linearer oder nichtlinearer Text?",
      [["Zeitungskommentar", "linearer Text"], ["Balkendiagramm", "nichtlinearer Text"]],
      "Lineare Texte liest man der Reihe nach, nichtlineare (Diagramme, Tabellen, Infografiken) erschließt man über ihre Anordnung.",
      "Wie liest man ein Diagramm?")
mc("Was gehört zu einer vollständigen Quellenangabe für einen Online-Zeitungsartikel?", ["Autor, Titel, Zeitung, Erscheinungsdatum, Internetadresse und Abrufdatum",
   "nur die Internetadresse", "nur der Titel", "der Name der Suchmaschine"], 0,
   "Das Abrufdatum ist wichtig, weil sich Internetseiten ändern können.")
tf("Zur Sachtextanalyse gehört auch die äußere Gestaltung, z. B. Überschrift, Absätze und Hervorhebungen.", True,
   "Richtig. Überschriften lenken die Erwartung, Absätze zeigen den Aufbau, Hervorhebungen die Schwerpunkte.")
mc("Welcher Satz gibt eine Meinung korrekt im Konjunktiv I wieder?", ["Der Autor meint, Pausen seien wichtig.",
   "Der Autor meint, Pausen sind wichtig.", "Der Autor meint, Pausen wären wichtig.", "Der Autor meint, Pausen würden wichtig sein."], 0,
   "„seien“ ist Konjunktiv I und unterscheidet sich vom Indikativ „sind“. Konjunktiv II nimmt man nur, wenn der Konjunktiv I wie der Indikativ klingt.",
   "Konjunktiv I von sein: sei, seien.")
match("Ordne die Textfunktionen nach Klaus Brinker einem Beispiel zu.",
      [["Informationsfunktion", "Nachricht"], ["Appellfunktion", "Werbeanzeige"], ["Obligationsfunktion", "Vertrag"],
       ["Kontaktfunktion", "Glückwunschkarte"], ["Deklarationsfunktion", "Testament"]],
      "Bei der Obligation verpflichtet sich der Emittent selbst, bei der Deklaration schafft der Text eine neue Wirklichkeit.",
      "Obligation = Verpflichtung.")
mc("Was bedeutet es, wenn ein Text vor allem appelliert?", ["Er will den Leser zu einer Einstellung oder Handlung bewegen.",
   "Er informiert nur neutral.", "Er erzählt eine Geschichte.", "Er stellt sich vor."], 0,
   "Appellierende Texte erkennt man an Aufforderungen, Fragen an den Leser und wertender Sprache.")
mc("Was unterscheidet Thema und These eines Sachtextes?", ["Das Thema sagt, worüber der Text spricht; die These, was er dazu behauptet.",
   "Beides ist dasselbe.", "Die These ist immer die Überschrift.", "Das Thema steht immer am Ende."], 0,
   "Thema: Langeweile. These: Langeweile auszuhalten lohnt sich.", "Worüber und was genau?")
tf("Ein Kommentar darf im Unterschied zur Nachricht wertende Sprache enthalten.", True,
   "Richtig. Kommentare sind als Meinung gekennzeichnet. Nachrichten sollen Information und Meinung trennen.")
free("Fasse den Text „Lob der Leere“ in drei bis vier Sätzen sachlich zusammen. Nenne Textsorte, These, ein Argument und die Einschränkung.",
     "Der essayistische Text „Lob der Leere“ vertritt die These, dass man Langeweile aushalten sollte, statt jede Lücke mit dem "
     "Smartphone zu füllen. Als Beleg verweist er auf Studien, in denen Menschen nach langweiligen Aufgaben kreativer waren, und "
     "erklärt dies damit, dass das Gehirn Pausen zum Ordnen nutze. Er räumt ein, dass dauerhafte Unterforderung schade, sieht "
     "einen Nachmittag ohne Programm aber als mögliche Quelle für Neues.",
     ["Textsorte und These", "Argument mit Beleg", "Einschränkung", "Präsens, indirekte Rede, sachlich"], text=LANGEWEILE)


# ------------------------------------------------------------------ Rhetorik und Redeanalyse (11/12)
REDE = ("Liebe Mitschülerinnen und Mitschüler, liebe Lehrkräfte,\n"
        "wir alle kennen den Hof hinter der Turnhalle: grau, leer, vergessen. Ist das der Ort, an dem wir unsere Pausen "
        "verbringen wollen? Ich sage: Nein! Wir können ihn verändern. Wir können pflanzen, bauen, gestalten. Drei Klassen "
        "haben schon 400 Euro gesammelt, der Förderverein legt noch einmal so viel dazu. Natürlich kostet das Mühe. Aber die "
        "Mühe von heute ist der Schatten von morgen, wenn unsere Bäume groß sind. Wer am Samstag mitmacht, pflanzt nicht nur "
        "einen Baum, er pflanzt ein Stück Schule, die uns gehört. Also: Kommt Samstag um neun. Bringt Handschuhe mit. Und gute Laune!")
topic("rhetorik")
mc("Lies die Rede. Welches Stilmittel ist „grau, leer, vergessen“?", ["Trikolon (Dreierfigur)", "Chiasmus", "Oxymoron", "Litotes"], 0,
   "Drei gleichrangige Glieder prägen sich gut ein und wirken abgeschlossen. Hier steigert sich die Trostlosigkeit.",
   "Zähle die Glieder.", text=REDE)
mc("Lies die Rede. Welches Stilmittel verbindet „Wir können ihn verändern. Wir können pflanzen …“?", ["Anapher", "Epipher", "Zeugma",
   "Metonymie"], 0,
   "Die Wiederholung am Satzanfang betont die Handlungsmöglichkeit und stärkt das Wir-Gefühl.", "Wiederholung am Anfang.", text=REDE)
mc("Lies die Rede. Welches Überzeugungsmittel nach Aristoteles nutzt die Rednerin mit „400 Euro gesammelt“?", ["Logos (Sachargument)",
   "Pathos (Gefühl)", "Ethos (Glaubwürdigkeit der Person)", "keines"], 0,
   "Zahlen und Fakten sprechen den Verstand an. Sie zeigen, dass das Projekt realistisch ist.", "Es geht um Fakten.", text=REDE)
mc("Lies die Rede. Welches Mittel ist „die Mühe von heute ist der Schatten von morgen“?", ["Metapher mit Antithese (heute – morgen)",
   "rhetorische Frage", "Euphemismus", "Ellipse"], 0,
   "Die heutige Arbeit wird bildlich zum späteren Schatten der Bäume. Der Gegensatz heute/morgen zeigt den Lohn der Mühe.",
   text=REDE)
mc("Lies die Rede. Welche Funktion hat „Natürlich kostet das Mühe. Aber …“?", ["Sie nimmt einen Einwand vorweg und entkräftet ihn.",
   "Sie gibt der Gegenseite recht.", "Sie beendet die Rede.", "Sie ist eine Begrüßung."], 0,
   "Diese Vorwegnahme (Prolepsis in der Rhetorik, auch Konzession) nimmt Kritikern den Wind aus den Segeln.", text=REDE)
mc("Lies die Rede. Wodurch erzeugt die Rednerin Gemeinschaftsgefühl?", ["durch das wiederholte „wir“ und „uns“",
   "durch viele Fremdwörter", "durch lange Zitate", "durch Fachbegriffe"], 0,
   "Das inklusive Wir macht die Zuhörer zu Beteiligten. Das ist ein Mittel des Pathos.", text=REDE)
mc("Lies die Rede. Welche Satzart dominiert im Schluss?", ["Aufforderungssätze (Imperative)", "Fragesätze", "Nebensätze", "Ausrufe ohne Verb"], 0,
   "„Kommt“, „Bringt“: Der Appell am Ende sagt genau, was zu tun ist.", text=REDE)
mc("Lies die Rede. Was ist „Ist das der Ort, an dem wir unsere Pausen verbringen wollen?“", ["eine rhetorische Frage",
   "eine echte Informationsfrage", "eine Ellipse", "ein Zitat"], 0,
   "Die Antwort „Nein“ liefert die Rednerin gleich selbst. Das bindet das Publikum ein.", text=REDE)
tf("Lies die Rede. „pflanzt nicht nur einen Baum, er pflanzt ein Stück Schule“ erweitert die wörtliche Handlung ins Übertragene.", True,
   "Richtig. Aus Gartenarbeit wird Mitgestaltung der Schulgemeinschaft. Die Wiederholung von „pflanzt“ verbindet beide Ebenen.",
   text=REDE)
order("Lies die Rede. Bringe ihren Aufbau in die richtige Reihenfolge.",
      ["Anrede des Publikums", "Problem: grauer Hof", "Lösungsangebot: verändern", "Beleg: Geld vorhanden", "Einwand und Entkräftung",
       "Appell mit konkreter Handlungsanweisung"],
      "Klassisch: Einleitung, Darlegung, Argumentation, Schluss mit Appell.", text=REDE)
match("Ordne die Überzeugungsmittel nach Aristoteles zu.",
      [["Ethos", "Glaubwürdigkeit und Charakter des Redners"], ["Pathos", "Gefühle und Stimmung des Publikums"],
       ["Logos", "Sachargumente und Logik"]],
      "Gute Reden verbinden alle drei. Aristoteles beschrieb sie in seiner „Rhetorik“.", "Logos = Wort, Vernunft.")
order("Bringe die Teile einer klassischen Rede in die richtige Reihenfolge.",
      ["Exordium (Einleitung, Zuhörer gewinnen)", "Narratio (Darlegung des Sachverhalts)",
       "Argumentatio (Beweisführung und Widerlegung)", "Peroratio (Schluss mit Zusammenfassung und Appell)"],
      "Diese Gliederung stammt aus der antiken Rhetorik (Cicero, Quintilian).", "Exordium = Anfang.")
match("Ordne die drei antiken Redegattungen zu.",
      [["Gerichtsrede", "Anklage oder Verteidigung über Vergangenes"], ["politische Rede (Beratungsrede)", "Rat für künftige Entscheidungen"],
       ["Lob- und Festrede", "Würdigung in der Gegenwart, z. B. Jubiläum"]],
      "Lateinisch: genus iudiciale, genus deliberativum, genus demonstrativum.", "Deliberare = beraten.")
match("Ordne die Stilfiguren den Beispielen zu.",
      [["Chiasmus", "„Die Kunst ist lang, und kurz ist unser Leben.“ (nach Goethe, Faust)"], ["Oxymoron", "bittersüß"],
       ["Litotes", "„Das war nicht ganz unklug.“"], ["Klimax", "„Er kam, er kämpfte, er gewann.“"]],
      "Chiasmus: Kreuzstellung (lang – kurz). Litotes: Verneinung des Gegenteils. Klimax: Steigerung.", "Chiasmus = Überkreuzung.")
match("Ordne die Stilfiguren den Beispielen zu.",
      [["Metonymie", "„Ich lese gerade Fontane.“"], ["Pars pro toto", "„ein Dach über dem Kopf haben“"],
       ["Zeugma", "„Er schlug die Tür und den Weg nach Hause ein.“"], ["Pleonasmus", "„weißer Schimmel“"]],
      "Metonymie ersetzt durch etwas Zusammengehöriges (Autor für Werk), Pars pro toto nennt einen Teil fürs Ganze.",
      "Ein Schimmel ist immer weiß.")
match("Ordne die Stilfiguren den Beispielen zu.",
      [["Epipher", "„Ich will Freiheit. Du willst Freiheit. Alle wollen Freiheit.“"], ["Parallelismus", "„Der Tag ist hell, die Nacht ist still.“"],
       ["Ellipse", "„Je früher, desto besser.“"], ["Parenthese", "„Das Ergebnis – und das überrascht – ist eindeutig.“"]],
      "Die Ellipse lässt Satzteile weg, die Parenthese schiebt einen Gedanken ein.", "Epipher: Wiederholung am Ende.")
mc("Welches Stilmittel liegt vor: „Die Axt im Haus erspart den Zimmermann.“ (Schiller, Wilhelm Tell)?", ["Sentenz (allgemeingültiger Satz)",
   "Oxymoron", "Synästhesie", "Neologismus"], 0,
   "Sentenzen fassen eine Lebensweisheit knapp zusammen. Viele Sätze Schillers wurden zu Sprichwörtern.", "Lebensweisheit.")
mc("Was ist eine Synästhesie?", ["die Verbindung verschiedener Sinneseindrücke, z. B. „schreiende Farben“", "eine Kreuzstellung",
   "eine Untertreibung", "eine Abkürzung"], 0,
   "Farben kann man eigentlich nicht hören. Synästhesien waren in Romantik und Symbolismus beliebt.", "Mehrere Sinne.")
mc("Was ist eine Correctio?", ["eine scheinbare Selbstkorrektur, die eine Aussage verstärkt: „Er war mutig, nein, tollkühn.“",
   "ein Rechtschreibfehler", "eine Fußnote", "eine Wiederholung am Versende"], 0,
   "Durch die „Verbesserung“ wird der zweite Ausdruck besonders hervorgehoben.")
mc("Was ist eine Praeteritio?", ["Man betont etwas, indem man vorgibt, es zu übergehen: „Ich will gar nicht erwähnen, dass …“",
   "eine Vergangenheitsform", "eine Zusammenfassung", "eine Gerichtsrede"], 0,
   "Gerade das angeblich Verschwiegene bleibt im Gedächtnis.", "Lateinisch praeterire = übergehen.")
mc("Was ist ein Euphemismus in der politischen Rede?", ["eine beschönigende Bezeichnung für etwas Unangenehmes, z. B. „Preisanpassung“ für Preiserhöhung",
   "eine übertriebene Kritik", "eine Frage an das Publikum", "ein lateinisches Zitat"], 0,
   "Euphemismen verschleiern. Das Gegenteil, eine abwertende Bezeichnung, heißt Dysphemismus.")
mc("Was ist ein Schlagwort in der Rhetorik?", ["ein einprägsamer, oft wertender Begriff, der komplexe Sachverhalte verkürzt",
   "ein Wort mit vielen Silben", "ein Schimpfwort im Sport", "ein Fachbegriff der Grammatik"], 0,
   "Schlagwörter wie „Zukunft“ oder „Sicherheit“ wecken Zustimmung, ohne Inhalte genau zu nennen. In der Redeanalyse benennt man sie kritisch.")
match("Ordne die Begriffe zu.",
      [["Asyndeton", "Reihung ohne Bindewörter: „Ich kam, ich sah, ich siegte.“"],
       ["Polysyndeton", "Reihung mit vielen Bindewörtern: „und es regnete und stürmte und blitzte“"]],
      "Das Asyndeton wirkt knapp und schnell, das Polysyndeton eindringlich oder überladen.", "Syndeton = Verbindung.")
mc("Was untersucht man bei der Redesituation?", ["Redner, Publikum, Anlass, Ort und Zeit", "nur die Länge der Rede", "nur die Stilmittel",
   "nur die Kleidung des Redners"], 0,
   "Ohne Situation kann man die Wirkung einer Rede nicht beurteilen. Eine Abiturrede wirkt anders als eine Gerichtsrede.")
order("Bringe die Schritte einer Redeanalyse in eine sinnvolle Reihenfolge.",
      ["Redesituation klären", "Thema und Intention bestimmen", "Aufbau und Argumentation untersuchen",
       "rhetorische Mittel und Strategien mit Wirkung beschreiben", "Wirkung und Angemessenheit bewerten"],
      "Am Ende steht ein begründetes Urteil, ob die Rede ihr Ziel erreicht.", "Zuerst die Situation.")
multi("Welche Strategien dienen in Reden der Aufwertung der eigenen Position?", ["Wir-Gefühl erzeugen", "Erfolge und Werte betonen",
      "positive Schlagwörter", "die Gegenseite ausführlich und fair würdigen"], [0, 1, 2],
      "Faire Würdigung der Gegenseite ist redlich, wertet aber nicht die eigene Position auf.", "Eine Strategie dient der Fairness.")
mc("Was ist die Captatio Benevolentiae?", ["das Werben um das Wohlwollen des Publikums am Anfang einer Rede", "die Schlussformel",
   "ein Gegenargument", "eine Statistik"], 0,
   "Beispiel: „Ich freue mich, vor so vielen engagierten Menschen zu sprechen.“", "Benevolentia = Wohlwollen.")
mc("Welche Aussage über Rhetorik ist richtig?", ["Rhetorik ist die Kunst der wirkungsvollen Rede; man kann sie zum Überzeugen, aber auch zum Manipulieren nutzen.",
   "Rhetorik ist immer Lüge.", "Rhetorik gibt es nur in der Politik.", "Rhetorik heißt, möglichst laut zu sprechen."], 0,
   "Wer rhetorische Mittel erkennt, kann Reden kritisch prüfen. Das ist ein Ziel der Redeanalyse.")
mc("Was unterscheidet Überzeugen von Überreden?", ["Überzeugen arbeitet mit nachvollziehbaren Gründen, Überreden setzt vor allem auf Druck oder Gefühle.",
   "Beides ist dasselbe.", "Überreden ist immer kürzer.", "Überzeugen geht nur schriftlich."], 0,
   "Überzeugen respektiert das Urteil des Publikums, Überreden umgeht es.")
mc("Welche paraverbalen Mittel unterstützen eine Rede?", ["Pausen, Betonung, Sprechtempo und Lautstärke", "Folien und Handouts",
   "Gestik und Mimik", "die Gliederung"], 0,
   "Gestik und Mimik sind nonverbal, Folien sind Medien. Paraverbal ist alles, was die Stimme betrifft.", "Para = neben dem Wort.")
mc("Was ist ein Neologismus?", ["eine Wortneuschöpfung", "ein altes Wort", "ein Fremdwort aus dem Latein", "ein Wortspiel mit Zahlen"], 0,
   "Neue Wörter entstehen ständig, z. B. „entfreunden“. Dichter schaffen sie oft bewusst, um Aufmerksamkeit zu erzeugen.")
mc("Was ist eine Apostrophe?", ["die feierliche Hinwendung zu einer abwesenden Person oder einer Sache: „O Freiheit, …“",
   "ein Auslassungszeichen beim Wort „geht's“", "eine Kreuzstellung", "ein Gedankenstrich"], 0,
   "Nicht zu verwechseln mit dem Apostroph, dem Auslassungszeichen.", "Hinwendung.")
mc("Was ist eine Allegorie?", ["ein bildhaft ausgestaltetes Sinnbild für einen abstrakten Begriff, z. B. die Justitia mit Waage und Augenbinde",
   "ein kurzer Vergleich mit „wie“", "eine Übertreibung", "eine Abkürzung"], 0,
   "Die Allegorie ist oft eine Personifikation eines Begriffs wie Tod, Gerechtigkeit oder Liebe.")
tf("Ein Trikolon besteht aus drei gleichrangigen Gliedern.", True, "Richtig. „Veni, vidi, vici“ ist das berühmteste Beispiel.")
tf("Eine Litotes übertreibt stark.", False,
   "Falsch. Die Litotes ist eine Untertreibung durch Verneinung des Gegenteils: „nicht schlecht“ für „gut“. Übertreibung ist die Hyperbel.")
tf("Ethos meint in der Rhetorik die Glaubwürdigkeit des Redners.", True,
   "Richtig. Wer kompetent, ehrlich und wohlwollend wirkt, überzeugt leichter.")
cloze("Die drei Überzeugungsmittel nach Aristoteles heißen Ethos, ___ und Logos.", [["Pathos"]],
      "Pathos spricht die Gefühle an.", "Gefühl.")
cloze("Die Kreuzstellung von Satzgliedern wie in „Die Kunst ist lang, und kurz ist unser Leben“ heißt ___.", [["Chiasmus"]],
      "Der Name kommt vom griechischen Buchstaben Chi (X).", "Griechischer Buchstabe X.")
cloze("Die Wiederholung desselben Wortes am Satzanfang heißt ___, am Satzende ___.", [["Anapher"], ["Epipher"]],
      "Beide verstärken die Aussage durch Wiederholung.", "Ana- = hinauf, epi- = darauf.")
short("Wie heißt eine Untertreibung durch Verneinung des Gegenteils, z. B. „nicht übel“?", ["Litotes", "die Litotes"],
      "Sie wirkt oft ironisch oder bescheiden.")
short("Wie heißt die Vereinigung zweier sich widersprechender Begriffe, z. B. „beredtes Schweigen“?", ["Oxymoron", "das Oxymoron"],
      "Griechisch: scharf-dumm. Das Wort ist selbst ein Oxymoron.")
mc("Lies die Rede. Wie nennt man es, dass die Rednerin eine Frage stellt und gleich selbst beantwortet („Ich sage: Nein!“)?",
   ["Subiectio (Frage und eigene Antwort)", "Litotes", "Zeugma", "Synekdoche"], 0,
   "Die Rednerin lenkt so das Denken des Publikums und gibt die gewünschte Antwort vor.", "Frage und Antwort aus einem Mund.", text=REDE)
mc("Welches Stilmittel steckt in „Das Rathaus hat die Pläne abgelehnt.“?", ["Metonymie (das Gebäude steht für die Verwaltung)",
   "Oxymoron", "Litotes", "Klimax"], 0,
   "Nicht das Gebäude entscheidet, sondern die Menschen darin. Die Metonymie ersetzt durch etwas sachlich Zusammengehöriges.",
   "Kann ein Gebäude entscheiden?")
mc("Welches Stilmittel ist „Sicher ist sicher.“?", ["Tautologie", "Chiasmus", "Synästhesie", "Apostrophe"], 0,
   "Dasselbe wird mit denselben Worten wiederholt. Das wirkt endgültig und duldet scheinbar keinen Widerspruch.", "Zweimal dasselbe.")
mc("Was ist ein Paradoxon?", ["eine scheinbar widersprüchliche Aussage, die einen tieferen Sinn hat, z. B. „Ich weiß, dass ich nichts weiß.“",
   "eine sachliche Feststellung", "eine Wiederholung am Satzende", "ein Wort aus einer anderen Sprache"], 0,
   "Der Satz wird Sokrates zugeschrieben: Wer seine Unwissenheit kennt, weiß mehr als der, der sich für klug hält.",
   "Scheinbar widersprüchlich.")
mc("Was ist eine Akkumulation?", ["eine Anhäufung von Begriffen, die einen Oberbegriff ausfalten: „Hefte, Bücher, Stifte, Zettel – alles lag am Boden.“",
   "eine Abkürzung", "eine Frage ohne Antwort", "eine Verneinung des Gegenteils"], 0,
   "Die Reihung erzeugt Fülle oder Chaos, je nach Zusammenhang.", "Akkumulieren = anhäufen.")
mc("Welche Wirkung hat ein Parallelismus in einer Rede meistens?", ["Er ordnet Gedanken, erzeugt Rhythmus und macht Aussagen einprägsam.",
   "Er macht die Rede unverständlich.", "Er verkürzt die Rede.", "Er verschleiert die Aussage."], 0,
   "Gleich gebaute Sätze lassen Unterschiede oder Steigerungen deutlich hervortreten.")
tf("Für freies Sprechen eignen sich Stichwortkarten besser als ein ausformulierter Text zum Ablesen.", True,
   "Richtig. Stichworte geben Halt und lassen Blickkontakt zu. Wichtige Zitate und Zahlen kann man ausschreiben.")
match("Ordne den Mitteln ihre typische Wirkung zu.",
      [["rhetorische Frage", "bezieht das Publikum ein und lenkt seine Antwort"], ["Hyperbel", "dramatisiert und verstärkt"],
       ["Euphemismus", "beschönigt und verharmlost"], ["Anapher", "betont durch Wiederholung am Anfang"]],
      "Wirkungen hängen immer vom Zusammenhang ab. Benenne sie in der Analyse konkret am Text.", "Euphemismus = Beschönigung.")
free("Analysiere in drei bis vier Sätzen, mit welchen Mitteln die Rede zum Mitmachen bewegen will. Nenne mindestens zwei Mittel und ihre Wirkung.",
     "Die Rednerin erzeugt mit dem wiederholten „wir“ und der Anapher „Wir können …“ ein starkes Gemeinschaftsgefühl. Mit der "
     "rhetorischen Frage und der eigenen Antwort „Nein!“ zieht sie das Publikum auf ihre Seite. Die Angabe der 400 Euro liefert "
     "ein Sachargument, und die Metapher vom „Schatten von morgen“ macht den Lohn der Mühe anschaulich. Der Schluss endet mit "
     "konkreten Aufforderungen und einem lockeren Ton.",
     ["mindestens zwei Mittel richtig benannt", "Wirkung jeweils erklärt", "Bezug zur Intention"], text=REDE)


# ------------------------------------------------------------------ Sprache, Denken und Wirklichkeit (11/12)
topic("sprachreflexion")
mc("Was besagt die Sapir-Whorf-Hypothese (linguistisches Relativitätsprinzip)?", ["Die Sprache, die wir sprechen, beeinflusst, wie wir die Welt wahrnehmen und denken.",
   "Alle Sprachen haben dieselben Wörter.", "Denken ist ohne Sprache unmöglich, deshalb denken Babys nicht.", "Sprache entsteht nur in der Schule."], 0,
   "Benannt nach Edward Sapir und Benjamin Lee Whorf. Heute wird vor allem eine schwache Form vertreten: Sprache beeinflusst das Denken, bestimmt es aber nicht vollständig.",
   "Relativ = abhängig von der Sprache.")
match("Ordne die Positionen zu.",
      [["starke Version (Determinismus)", "Sprache legt das Denken fest; was nicht benannt werden kann, kann nicht gedacht werden."],
       ["schwache Version (Relativismus)", "Sprache lenkt Aufmerksamkeit und erleichtert bestimmte Unterscheidungen."]],
      "Die starke Version gilt als widerlegt: Menschen können auch Dinge denken, für die ihnen Wörter fehlen.", "Determiniert = festgelegt.")
mc("Welcher Satz stammt aus Ludwig Wittgensteins „Tractatus logico-philosophicus“ (1921)?", ["„Die Grenzen meiner Sprache bedeuten die Grenzen meiner Welt.“",
   "„Man kann nicht nicht kommunizieren.“", "„Sapere aude!“", "„Was darf die Satire? Alles.“"], 0,
   "Wittgenstein (1889–1951) gehört zu den einflussreichsten Sprachphilosophen. Der Satz wird oft in Debatten über Sprache und Denken zitiert.",
   "Es geht um Grenzen.")
mc("Welche Auffassung vertrat Wilhelm von Humboldt über Sprachen?", ["Jede Sprache enthält eine eigene „Weltansicht“.",
   "Sprachen sind nur Werkzeuge ohne Einfluss auf das Denken.", "Es gibt nur eine richtige Sprache.", "Sprache ist reine Mathematik."], 0,
   "Humboldt (1767–1835) gilt als Vorläufer der Relativitätsthese. Er gründete auch die Berliner Universität mit.")
tf("Die oft wiederholte Behauptung, die Inuit hätten hunderte Wörter für Schnee, gilt in der Sprachwissenschaft als stark übertrieben.", True,
   "Richtig. Die Zahl wuchs durch ungenaues Weitererzählen. Das Beispiel zeigt, wie man Belege in Debatten prüfen sollte.")
mc("Was versteht man unter Framing?", ["Ein Sachverhalt wird durch Wortwahl in einen Deutungsrahmen gesetzt, der bestimmte Bewertungen nahelegt.",
   "das Einrahmen von Bildern", "das Übersetzen von Texten", "ein Fehler bei der Zeichensetzung"], 0,
   "Ob man „Steuererleichterung“ oder „Steuergeschenk“ sagt, lenkt die Bewertung in eine Richtung.", "Frame = Rahmen.")
mc("Welches Wortpaar zeigt, wie Wortwahl die Bewertung lenkt?", ["„Wohnungsnot“ – „angespannter Wohnungsmarkt“", "„Haus“ – „Häuser“",
   "„laufen“ – „lief“", "„schön“ – „schöner“"], 0,
   "Beide Ausdrücke beschreiben eine ähnliche Lage, aber „Not“ klingt dringlich, „angespannt“ nüchtern.", "Gleiche Sache, andere Wirkung.")
mc("Worum geht es in der Debatte über geschlechtergerechte Sprache?", ["ob und wie Sprache alle Geschlechter sichtbar machen soll, etwa durch Paarformen oder neutrale Formen",
   "ob man Wörter klein- oder großschreibt", "ob Dialekte verboten werden sollen", "ob es Konjunktive gibt"], 0,
   "Befürworter verweisen auf Studien zur Wahrnehmung, Kritiker auf Lesbarkeit und Sprachnormen. In einer Erörterung stellt man beide Seiten sachlich dar.",
   "Es geht um Sichtbarkeit in der Sprache.")
match("Ordne die Formen geschlechtergerechter Sprache zu.",
      [["Paarform", "Schülerinnen und Schüler"], ["neutrale Form", "Lehrkräfte"], ["generisches Maskulinum", "die Schüler (für alle gemeint)"]],
      "Paarformen und neutrale Formen entsprechen dem amtlichen Regelwerk. Sonderzeichen wie das Sternchen im Wortinneren gehören laut Rat für deutsche Rechtschreibung nicht zum Kernbestand der Rechtschreibung.",
      "Neutral = ohne Geschlechtsbezug.")
# Zeichen
match("Ordne die Begriffe nach Ferdinand de Saussure zu.",
      [["Signifikant", "die Lautgestalt oder Schreibung eines Wortes"], ["Signifikat", "die Vorstellung, der Begriff, der damit verbunden ist"]],
      "Beide zusammen bilden das sprachliche Zeichen. Saussure gilt als Begründer der modernen Sprachwissenschaft.", "Signifikant = das Bezeichnende.")
mc("Was bedeutet die Arbitrarität des sprachlichen Zeichens?", ["Die Verbindung zwischen Lautgestalt und Bedeutung ist willkürlich, also durch Konvention festgelegt.",
   "Jedes Wort klingt wie das Bezeichnete.", "Zeichen haben keine Bedeutung.", "Zeichen ändern sich nie."], 0,
   "Darum heißt der Baum im Deutschen „Baum“, im Englischen „tree“ und im Französischen „arbre“.", "Willkürlich.")
match("Ordne die Zeichenarten nach Charles S. Peirce zu.",
      [["Ikon", "beruht auf Ähnlichkeit, z. B. ein Piktogramm eines Fahrrads"], ["Index", "beruht auf Ursache oder Anzeichen, z. B. Rauch für Feuer"],
       ["Symbol", "beruht auf Vereinbarung, z. B. das Wort „Fahrrad“"]],
      "Wörter sind meist Symbole. Lautmalerei wie „Kuckuck“ hat ikonische Züge.", "Rauch zeigt Feuer an.")
# Spracherwerb
order("Bringe die Phasen des kindlichen Spracherwerbs in die richtige Reihenfolge.",
      ["Schreien und Gurren", "Lallphase (z. B. „babababa“)", "Einwortphase (um den 1. Geburtstag)", "Zweiwortphase (etwa 1,5 bis 2 Jahre)",
       "Mehrwortsätze und Grammatikerwerb"],
      "Die Altersangaben sind Durchschnittswerte. Kinder entwickeln sich unterschiedlich schnell.", "Zuerst kommen Laute ohne Wörter.")
match("Ordne die Spracherwerbstheorien zu.",
      [["Noam Chomsky", "angeborene Universalgrammatik (nativistischer Ansatz)"], ["Michael Tomasello", "gebrauchsbasiertes Lernen in sozialer Interaktion"],
       ["Behaviorismus (B. F. Skinner)", "Lernen durch Nachahmung und Verstärkung"]],
      "Heute verbinden viele Forscher angeborene Fähigkeiten mit sozialem Lernen.", "Nativ = angeboren.")
mc("Ein Kind sagt „Ich habe gegeht.“ Was zeigt dieser Fehler?", ["Es hat eine Regel (Partizip mit ge- und -t) erkannt und übergeneralisiert sie.",
   "Es hat gar nichts gelernt.", "Es spricht einen Dialekt.", "Es imitiert genau die Erwachsenen."], 0,
   "Solche Fehler sprechen gegen reine Nachahmung: Erwachsene sagen nie „gegeht“. Das Kind bildet selbst Regeln.", "Woher kommt „gegeht“?")
tf("Nach Chomsky ist der Mensch mit einer angeborenen Fähigkeit zum Spracherwerb ausgestattet.", True,
   "Richtig. Er sprach vom Spracherwerbsmechanismus (Language Acquisition Device) und einer Universalgrammatik.")
# Sprachgeschichte und Sprachwandel
order("Bringe die Sprachstufen des Deutschen in die zeitliche Reihenfolge.",
      ["Althochdeutsch (etwa 750–1050)", "Mittelhochdeutsch (etwa 1050–1350)", "Frühneuhochdeutsch (etwa 1350–1650)", "Neuhochdeutsch (ab etwa 1650)"],
      "Die Grenzen sind ungefähr. Das Nibelungenlied (um 1200) ist mittelhochdeutsch.", "Alt – Mittel – Frühneu – Neu.")
mc("In welcher Sprachstufe entstand das Nibelungenlied (um 1200)?", ["Mittelhochdeutsch", "Althochdeutsch", "Frühneuhochdeutsch", "Neuhochdeutsch"], 0,
   "Um 1200 blühte die mittelhochdeutsche Dichtung: Nibelungenlied, Walther von der Vogelweide, Wolfram von Eschenbach.", "Um 1200.")
mc("Warum ist Martin Luthers Bibelübersetzung für die deutsche Sprache so wichtig?", ["Sie verbreitete eine überregional verständliche Schriftsprache und prägte das Neuhochdeutsche.",
   "Sie führte das lateinische Alphabet ein.", "Sie erfand die Großschreibung.", "Sie schaffte alle Dialekte ab."], 0,
   "Luther orientierte sich an der sächsischen Kanzleisprache und „schaute dem Volk aufs Maul“. Der Buchdruck verbreitete sie. Er übersetzte das Neue Testament 1521/22 auf der Wartburg bei Eisenach.",
   "Wo übersetzte er das Neue Testament?")
match("Ordne die Wortpaare der zweiten (hochdeutschen) Lautverschiebung zu.",
      [["englisch apple", "Apfel"], ["englisch water", "Wasser"], ["englisch make", "machen"], ["englisch ten", "zehn"]],
      "Durch die zweite Lautverschiebung wurden p, t, k im Hochdeutschen zu pf/ff, z/ss und ch. Englisch und Niederdeutsch machten sie nicht mit.",
      "p → pf, t → ss oder z, k → ch.")
match("Ordne die Arten des Bedeutungswandels zu.",
      [["Bedeutungserweiterung", "„Sache“: früher Rechtsstreit, heute jeder Gegenstand"], ["Bedeutungsverengung", "„Hochzeit“: früher jedes Fest, heute die Heirat"],
       ["Bedeutungsverschlechterung", "„Weib“: früher neutral, heute abwertend"], ["Bedeutungsübertragung", "„Maus“: Tier und Computerzubehör"]],
      "Bedeutungen verändern sich durch Gebrauch, neue Dinge und gesellschaftliche Wertungen.", "Erweiterung = mehr Bedeutung.")
mc("Welches Beispiel zeigt eine Bedeutungsverbesserung?", ["„Marschall“: früher Pferdeknecht, später hoher militärischer Rang",
   "„Weib“: früher neutral, heute abwertend", "„Maus“ für ein Computergerät", "„Sache“ für alle Dinge"], 0,
   "Das Gegenteil der Verbesserung (Melioration) ist die Verschlechterung (Pejoration).", "Der Rang steigt.")
multi("Welche Ursachen hat Sprachwandel?", ["Kontakt mit anderen Sprachen", "technische und gesellschaftliche Neuerungen",
      "Sprachökonomie (Vereinfachung, Verkürzung)", "ein Gesetz, das jede Veränderung vorschreibt"], [0, 1, 2],
      "Sprache verändert sich von selbst durch ihre Sprecher. Gesetze regeln höchstens die Rechtschreibung in Schulen und Behörden.",
      "Wer verändert die Sprache?")
mc("Was ist ein Lehnwort?", ["ein Wort aus einer anderen Sprache, das sich in Laut und Schreibung angepasst hat, z. B. „Fenster“ aus lateinisch fenestra",
   "ein geliehenes Buch", "ein Wort, das nur Lehrer benutzen", "ein Wort, das aussterben wird"], 0,
   "Fremdwörter wie „Computer“ sind dagegen noch erkennbar fremd.", "Fenster kommt aus dem Latein.")
tf("Sprachwandel ist ein Zeichen für Sprachverfall.", False,
   "Falsch. Alle lebendigen Sprachen wandeln sich. Die Sprachwissenschaft beschreibt Wandel, ohne ihn pauschal als Verfall zu werten.")
# Varietäten
match("Ordne die Sprachvarietäten zu.",
      [["Dialekt", "regionale Sprachform, z. B. Thüringisch"], ["Soziolekt", "Sprache einer sozialen Gruppe"],
       ["Fachsprache", "präzise Sprache eines Fachgebiets"], ["Idiolekt", "die ganz persönliche Sprechweise eines Menschen"]],
      "Jugendsprache ist ein Beispiel für einen Soziolekt.", "Idio- heißt eigen.")
mc("Was bezeichnet man als Standardsprache?", ["die überregional gültige, normierte Form des Deutschen", "die Sprache der Jugendlichen",
   "jeden Dialekt", "die Sprache von Computern"], 0,
   "Sie wird in Schule, Medien und Verwaltung benutzt und ist in Wörterbüchern und Grammatiken beschrieben.")
mc("Was ist typisch für Jugendsprache?", ["Sie grenzt ab, stiftet Zugehörigkeit und erneuert sich schnell, oft mit Anglizismen und Kurzformen.",
   "Sie ist überall gleich und ändert sich nie.", "Sie ist eine Fachsprache für Mediziner.", "Sie wird in Gesetzen verwendet."], 0,
   "Was heute cool klingt, kann in wenigen Jahren altmodisch sein. Viele Ausdrücke wandern später in die Umgangssprache.")
mc("Was ist Code-Switching?", ["der Wechsel zwischen Sprachen oder Varietäten innerhalb eines Gesprächs", "das Umschalten am Computer",
   "ein Programmierfehler", "das Verschlüsseln von Nachrichten"], 0,
   "Mehrsprachige wechseln oft je nach Thema oder Gesprächspartner. Das ist eine Fähigkeit, kein Defizit.")
mc("Was ist Leichte Sprache?", ["eine stark vereinfachte, geregelte Form des Deutschen für Menschen mit Leseschwierigkeiten",
   "Umgangssprache unter Freunden", "die Sprache der Werbung", "ein Dialekt"], 0,
   "Kurze Sätze, bekannte Wörter, Erklärungen. Sie dient der Teilhabe, z. B. bei Behördentexten.")
match("Ordne nach dem Nähe-Distanz-Modell (Koch und Oesterreicher) zu.",
      [["Chatnachricht an eine Freundin", "konzeptionell mündlich (Sprache der Nähe), medial schriftlich"],
       ["Festrede, die vorgetragen wird", "konzeptionell schriftlich (Sprache der Distanz), medial mündlich"]],
      "Medial meint den Kanal (Schrift oder Laut), konzeptionell die Art der Sprache (vertraut oder förmlich).",
      "Ein Chat ist geschrieben, klingt aber wie gesprochen.")
mc("Welche Merkmale konzeptioneller Mündlichkeit findet man oft in Chats?", ["Ellipsen, Umgangssprache, Emojis, Gesprächspartikeln wie „na ja“",
   "lange Satzgefüge und Fachbegriffe", "Fußnoten", "Gliederung in Kapitel"], 0,
   "Chats sind geschrieben, imitieren aber die Spontaneität des Gesprächs.")
mc("Was ist Sprachkritik?", ["die kritische Prüfung von Sprachgebrauch, z. B. von verschleiernden Wörtern oder Phrasen", "das Korrigieren von Diktaten",
   "die Abschaffung von Fremdwörtern", "ein Wörterbuch"], 0,
   "Ein Beispiel ist die jährliche Wahl zum „Unwort des Jahres“, die auf problematischen Sprachgebrauch hinweist.")
mc("Welche Haltung zu Anglizismen ist sprachwissenschaftlich am ehesten haltbar?", ["Sie sind normale Folge von Sprachkontakt; man kann einzelne Fälle kritisch prüfen, ohne sie pauschal zu verurteilen.",
   "Anglizismen zerstören die deutsche Sprache vollständig.", "Anglizismen gibt es im Deutschen nicht.", "Alle deutschen Wörter sollten durch englische ersetzt werden."], 0,
   "Das Deutsche hat schon viele Wörter aus Latein, Französisch und anderen Sprachen aufgenommen.")
tf("Dialekte sind „falsches Deutsch“.", False,
   "Falsch. Dialekte sind eigenständige, regelhafte Varietäten. Je nach Situation passt die Standardsprache oder der Dialekt besser.")
tf("Mehrsprachigkeit kann das Nachdenken über Sprache (Sprachbewusstheit) fördern.", True,
   "Richtig. Wer Sprachen vergleicht, erkennt Regeln und Besonderheiten der eigenen Sprache leichter.")
cloze("Die Hypothese, dass Sprache das Denken beeinflusst, heißt nach zwei Forschern ___-___-Hypothese.", [["Sapir"], ["Whorf"]],
      "Edward Sapir und Benjamin Lee Whorf.", "Ein Lehrer und sein Schüler.")
cloze("Saussure nennt die Lautgestalt eines Zeichens ___ und die Vorstellung ___.", [["Signifikant", "signifiant"], ["Signifikat", "signifié"]],
      "Bezeichnendes und Bezeichnetes.", "Das Bezeichnende zuerst.")
cloze("Die Sprachstufe des Deutschen um 1200 heißt ___.", [["Mittelhochdeutsch"]],
      "Zeit der höfischen Dichtung und der Minnesänger.", "Zwischen Alt- und Frühneuhochdeutsch.")
short("Wie nennt man die regionale Sprachform, die z. B. in Thüringen gesprochen wird?", ["Dialekt", "Mundart", "der Dialekt", "die Mundart"],
      "Thüringisch gehört zu den mitteldeutschen Dialekten.")
short("Auf welcher Burg bei Eisenach übersetzte Luther das Neue Testament?", ["Wartburg", "die Wartburg", "auf der Wartburg"],
      "Luther lebte dort 1521/22 als „Junker Jörg“ versteckt.", "Thüringen.")
short("Wie heißt die Sprache einer sozialen Gruppe, etwa von Jugendlichen oder einer Berufsgruppe?", ["Soziolekt", "der Soziolekt", "Gruppensprache"],
      "Sozio- bezieht sich auf die Gesellschaft.")
mc("Welche Aussage zum Verhältnis von Sprache und Wirklichkeit passt zur konstruktivistischen Sicht?", ["Sprache bildet die Wirklichkeit nicht einfach ab, sondern ordnet und deutet sie mit.",
   "Sprache ist ein exakter Spiegel der Welt.", "Wirklichkeit gibt es nur in Büchern.", "Wörter haben keinen Bezug zur Welt."], 0,
   "Begriffe teilen die Welt ein, z. B. Farbwörter oder Verwandtschaftsbezeichnungen, die sich zwischen Sprachen unterscheiden.")
mc("Welches Beispiel zeigt, dass Sprachen die Welt unterschiedlich einteilen?", ["Manche Sprachen haben getrennte Grundwörter für Hellblau und Dunkelblau, das Deutsche nicht.",
   "Alle Sprachen zählen gleich.", "Das Deutsche hat keine Farbwörter.", "Jede Sprache hat genau drei Zeitformen."], 0,
   "Im Russischen sind „goluboj“ (hellblau) und „sinij“ (dunkelblau) eigene Grundfarbwörter. Studien zeigen leichte Unterschiede beim Unterscheiden dieser Farben.")
mc("Was ist ein Ethnolekt wie das sogenannte Kiezdeutsch?", ["eine regelhafte Sprechweise, die in mehrsprachigen Wohnvierteln entsteht",
   "fehlerhaftes Deutsch ohne Regeln", "eine Fachsprache der Polizei", "ein ausgestorbener Dialekt"], 0,
   "Die Sprachwissenschaftlerin Heike Wiese zeigte, dass Kiezdeutsch eigene Regeln hat, ähnlich wie ein Dialekt.", "Ethno- bezieht sich auf Herkunftsgruppen.")
mc("Welches Wort ist ein germanisches Erbwort?", ["Hand", "Fenster", "Computer", "Restaurant"], 0,
   "„Hand“ gibt es in ähnlicher Form in vielen germanischen Sprachen (englisch hand). „Fenster“ ist ein Lehnwort, „Computer“ und „Restaurant“ sind Fremdwörter.",
   "Vergleiche mit dem Englischen.")
mc("Was meint Sprachökonomie?", ["die Neigung, mit möglichst wenig Aufwand zu kommunizieren, z. B. durch Kurzwörter wie „Kita“ oder „Akku“",
   "die Sprache der Wirtschaft", "die Kosten eines Sprachkurses", "das Sparen von Papier"], 0,
   "Sprachökonomie ist eine wichtige Triebkraft des Sprachwandels.", "Ökonomie = sparsames Wirtschaften.")
mc("Was versteht man unter Sprachpurismus?", ["das Bestreben, Fremdwörter durch einheimische Wörter zu ersetzen",
   "das Putzen von Tafeln", "das Sprechen ohne Dialekt", "das Schreiben ohne Fehler"], 0,
   "Im 17. Jahrhundert schlug Philipp von Zesen z. B. „Anschrift“ für „Adresse“ vor. Manche Vorschläge setzten sich durch, viele nicht.",
   "Purus = rein.")
tf("Die amtliche Rechtschreibung ist für Schulen und Behörden verbindlich, nicht aber für private Texte.", True,
   "Richtig. Privat darf jeder schreiben, wie er will. Der Rat für deutsche Rechtschreibung beobachtet die Entwicklung und macht Vorschläge.")
free("Nimm in drei bis vier Sätzen Stellung zur These „Sprache bestimmt unser Denken“. Gehe auf die starke und die schwache Version ein.",
     "Die starke Version der Sapir-Whorf-Hypothese, nach der Sprache das Denken vollständig festlegt, gilt als widerlegt, "
     "denn Menschen können auch Dinge denken und unterscheiden, für die ihnen ein Wort fehlt. Überzeugender ist die schwache "
     "Version: Sprache lenkt unsere Aufmerksamkeit, etwa durch Farbwörter oder durch Framing. Deshalb lohnt es sich, Wortwahl "
     "bewusst zu prüfen, ohne Sprache für ein Gefängnis des Denkens zu halten.",
     ["starke und schwache Version unterschieden", "Beispiel oder Beleg", "begründete eigene Position"])


def main(out):
    pack = {"subject": "deutsch", "version": 2, "title": "Deutsch Klasse 5 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Deutsch Gymnasium Thüringen, Erprobungsfassung 2026/27 (Kl. 5–10); "
                      "Lehrplan für den Erwerb der allgemeinen Hochschulreife Deutsch 2016, Qualifikationsphase (Kl. 11/12)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
