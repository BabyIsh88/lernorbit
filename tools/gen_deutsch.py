"""Erzeugt mathewelt/backend/mathewelt/packs/deutsch.json (Deutsch, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_deutsch.py mathewelt/backend/mathewelt/packs/deutsch.json

Grundlage ist der Lehrplan Deutsch Gymnasium Thüringen (Erprobungsfassung 2026/27), Klassenstufen 7/8, mit den
Inhaltsübersichten in Abschnitt 3 (Lesen, Schreiben, Sprachreflexion). Grammatik aus Klasse 5/6, die der Plan in 7/8
festigt, steht als Wiederholung dabei. Alle Lesetexte und Gedichtzeilen sind für die Lernwelt selbst geschrieben.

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


# ================================================================== Lernwelt 0.1.13: Figuren charakterisieren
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


def main(out):
    pack = {"subject": "deutsch", "version": 2, "title": "Deutsch Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Deutsch Gymnasium Thüringen, Erprobungsfassung 2026/27; Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
