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


def main(out):
    pack = {"subject": "deutsch", "version": 1, "title": "Deutsch Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Deutsch Gymnasium Thüringen, Erprobungsfassung 2026/27; Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
