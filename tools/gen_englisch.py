"""Erzeugt mathewelt/backend/mathewelt/packs/englisch.json (Englisch, Gymnasium Thüringen, Klasse 7 bis 12).

Aufruf: python tools/gen_englisch.py mathewelt/backend/mathewelt/packs/englisch.json

Grundlage ist der Lehrplan Englisch Gymnasium Thüringen (Erprobungsfassung 2026), erste Fremdsprache ab Klasse 5,
Abschnitt 2.5.2 „Sprachliche Mittel“, Tabelle Klassenstufen 7/8 (passive voice, Zeitformen mit past perfect und
Verlaufsformen, question tags, conditional clauses I/II, relative clauses, indirekte Rede mit backshift,
Adverbien auf -ly, Modalverben mit Ersatzformen, Gerundium und present participle) sowie die Themenfelder
(Schule, Medien, Natur und Umwelt, Wohn- und Lebensraum UK/USA). Zwei Themen wiederholen Klasse 5/6.

Klassenstufen 9/10: Tabellen „Klassenstufe 9“ und „Klassenstufe 10“ in 2.5.2 (present perfect progressive, passive voice,
conditional clauses III, participle clauses, adverbial clauses, preposition + gerund, Konstruktionen mit dem Infinitiv,
direkte und indirekte Rede) und Themenfelder (Schule und Ausbildung/Bewerbung, Medien, Werte und Normen, Geschichte).
Klassenstufen 11/12: Kapitel 5 „Qualifikationsphase“ (Textanalyse, Textsorten und Operatoren, Mediation, gefestigte und
vertiefte sprachliche Mittel; Themenfelder The individual and society, USA, UK und ein weiteres englischsprachiges Land,
The Media, The world of work, Global chances and challenges, Science and technology).
Alle Sätze und Texte sind für Lernorbit selbst geschrieben; Zitate nur aus gemeinfreien Texten mit Quelle.

Wo die Schreibweise zählt (Verbformen, Vokabeln), steht exact=True: Dann zählt Groß- und Kleinschreibung, und es gibt
keine Tippfehler-Toleranz. Kurzformen und Langformen (don't / do not) sowie gerade und typografische Apostrophe
(' und ’) werden automatisch als erlaubte Antworten ergänzt (siehe variants()).
"""
import json
import re
import sys

T = []
cur = {"topic": None, "n": 0}

# Kurzform -> Langformen. Nur eindeutige Fälle; 's und 'd sind mehrdeutig (is/has, would/had) und werden
# bei Bedarf in der Aufgabe selbst angegeben. Langform -> Kurzform nur bei Verneinungen (sonst entstünde z. B.
# „we've to“ oder „Yes, I'm.“).
CONTRACTIONS = {
    "don't": ["do not"], "doesn't": ["does not"], "didn't": ["did not"],
    "isn't": ["is not"], "aren't": ["are not"], "wasn't": ["was not"], "weren't": ["were not"],
    "haven't": ["have not"], "hasn't": ["has not"], "hadn't": ["had not"],
    "won't": ["will not"], "wouldn't": ["would not"], "can't": ["cannot", "can not"],
    "couldn't": ["could not"], "shouldn't": ["should not"], "mustn't": ["must not"],
    "needn't": ["need not"],
    "I'm": ["I am"], "you're": ["you are"], "we're": ["we are"], "they're": ["they are"],
    "I've": ["I have"], "you've": ["you have"], "we've": ["we have"], "they've": ["they have"],
    "I'll": ["I will"], "you'll": ["you will"], "he'll": ["he will"], "she'll": ["she will"],
    "it'll": ["it will"], "we'll": ["we will"], "they'll": ["they will"],
}


def _swap(text, a, b):
    """Ersetzt a durch b (ganze Wörter), erhält einen großen Anfangsbuchstaben."""
    def rep(m):
        s = m.group(0)
        return b[0].upper() + b[1:] if s[0].isupper() and not b[0].isupper() else b
    return re.sub(r"(?<![\w'])" + re.escape(a) + r"(?![\w'])", rep, text, flags=re.I)


def variants(answers):
    """Ergänzt Kurz-/Langformen und beide Apostroph-Zeichen. Reihenfolge: das Original zuerst."""
    out = []
    if cur["topic"] == "tags":
        # Bei question tags gibt es keine Langform („isn't it“ ≠ „is not it“), nur beide Apostrophe.
        for a in answers:
            for x in (a, a.replace("’", "'"), a.replace("'", "’")):
                if x not in out:
                    out.append(x)
        return out

    def push(x):
        if x not in out:
            out.append(x)

    for a in answers:
        push(a)
        base = a.replace("’", "'")
        forms = {base}
        for short_f, longs in CONTRACTIONS.items():
            for f in list(forms):
                if re.search(r"(?<![\w'])" + re.escape(short_f) + r"(?![\w'])", f, flags=re.I):
                    for lf in longs:
                        forms.add(_swap(f, short_f, lf))
                for lf in longs:
                    if "n't" in short_f and re.search(r"(?<![\w'])" + re.escape(lf) + r"(?![\w'])", f, flags=re.I):
                        forms.add(_swap(f, lf, short_f))
        for f in sorted(forms):
            push(f)
            if "'" in f:
                push(f.replace("'", "’"))
    return out


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", text=None, **kw):
    cur["n"] += 1
    t = {"id": f"eng-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


# Ab Klasse 9: Bei Satzumformungen und Übersetzungen zur Grammatik entscheidet oft ein Buchstabe (plays/played,
# had/has), darum dort keine Tippfehler-Toleranz (strict). Satzzeichen und Groß-/Kleinschreibung zählen weiter nicht.
STRICT_TOPICS = {"tenses9", "passive9", "cond3", "participle", "infinitive", "reported9", "linking", "advgram", "correcting"}


def short(q, answers, explain, hint="", text=None, exact=False, strict=None):
    kw = {"exact": True} if exact else {}
    if strict is None:
        strict = cur["topic"] in STRICT_TOPICS
    if strict and not exact:
        kw["strict"] = True
    add("short", q, explain, hint, text, answers=variants(answers), **kw)


def spell(q, answers, explain, hint="", text=None):
    """Schreibweise zählt: genau so geschrieben, auch groß und klein."""
    short(q, answers, explain, hint, text, exact=True)


def cloze(q, gaps, explain, hint="", exact=False, text=None):
    kw = {"exact": True} if exact else {}
    add("cloze", q, explain, hint, text, gaps=[variants(g) for g in gaps], **kw)


def gap(q, answers, explain, hint=""):
    """Eine Lücke, Schreibweise zählt (Verbformen)."""
    cloze(q, [answers], explain, hint, exact=True)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"eng-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


W56 = "Wiederholung aus Klasse 5/6. Der Lehrplan baut in Klasse 7/8 darauf auf."
TOPICS = [
    {"id": "present", "name": "Simple present und present progressive", "grade": "5/6", "note": W56},
    {"id": "comparison", "name": "Adjektive und Steigerung (comparison)", "grade": "5/6", "note": W56},
    {"id": "past", "name": "Simple past und past progressive", "grade": "7/8"},
    {"id": "perfect", "name": "Present perfect und past perfect", "grade": "7/8"},
    {"id": "future", "name": "Zukunft: will-future und going to-future", "grade": "7/8"},
    {"id": "passive", "name": "Passiv (passive voice)", "grade": "7/8"},
    {"id": "conditionals", "name": "Bedingungssätze (if-clauses Typ I und II)", "grade": "7/8"},
    {"id": "relative", "name": "Relativsätze (relative clauses)", "grade": "7/8"},
    {"id": "reported", "name": "Indirekte Rede (reported speech)", "grade": "7/8"},
    {"id": "adverbs", "name": "Adjektiv oder Adverb (adverbs of manner)", "grade": "7/8"},
    {"id": "modals", "name": "Modalverben und Ersatzformen", "grade": "7/8"},
    {"id": "tags", "name": "Frageanhängsel (question tags)", "grade": "7/8"},
    {"id": "gerund", "name": "-ing-Formen: Gerund und present participle", "grade": "7/8"},
    {"id": "vocab", "name": "Wortschatz: Schule, Medien, Umwelt, UK und USA", "grade": "7/8"},
    # Klassenstufen 9/10 (Lehrplan 2.5.2, Tabellen Klassenstufe 9 und Klassenstufe 10)
    {"id": "pictures", "name": "Describing pictures: Bilder beschreiben", "grade": "7/8"},
    {"id": "restaurant", "name": "At the restaurant: Dialoge führen", "grade": "7/8"},
    {"id": "fitness", "name": "Fitness and sports: Texte lesen und Wortschatz", "grade": "7/8"},
    {"id": "correcting", "name": "Correcting mistakes: Fehler finden und verbessern", "grade": "7/8"},
    {"id": "tenses9", "name": "Zeitformen: present perfect progressive und past perfect (progressive)", "grade": "9"},
    {"id": "passive9", "name": "Passiv in allen Zeitformen, mit Modalverben und have something done", "grade": "9"},
    {"id": "cond3", "name": "Bedingungssätze Typ III, Mischformen und wish", "grade": "9"},
    {"id": "participle", "name": "Partizipialkonstruktionen und Präposition + Gerund", "grade": "9"},
    {"id": "infinitive", "name": "Infinitivkonstruktionen: to-infinitive, Infinitiv ohne to oder -ing", "grade": "9/10"},
    {"id": "reported9", "name": "Indirekte Rede: Fragen, Aufforderungen und reporting verbs", "grade": "9/10"},
    {"id": "linking", "name": "Adverbialsätze und Konnektoren (linking words)", "grade": "9/10"},
    {"id": "vocab910", "name": "Wortschatz: Bewerbung, Arbeitswelt, Medien und Gesellschaft", "grade": "9/10"},
    # Qualifikationsphase 11/12 (Lehrplan Kapitel 5)
    {"id": "stylistic", "name": "Textanalyse: Stilmittel (stylistic devices) und ihre Wirkung", "grade": "11/12"},
    {"id": "literature", "name": "Literarische Texte: Erzähltechnik, Figuren, Drama und Lyrik", "grade": "11/12"},
    {"id": "writing12", "name": "Operatoren, Textsorten, Register und Mediation", "grade": "11/12"},
    {"id": "advgram", "name": "Grammatik vertieft: modal perfect, future perfect, Inversion, cleft sentences", "grade": "11/12"},
    {"id": "usa", "name": "USA: American ideals and realities (Geschichte und Politik)", "grade": "11/12"},
    {"id": "uk", "name": "Großbritannien: Elizabethan Age, Empire, Commonwealth und Politik", "grade": "11/12"},
    {"id": "media12", "name": "The Media: Medienlandschaft, Fake News, KI und Werbung", "grade": "11/12"},
    {"id": "society12", "name": "Individuum, Arbeitswelt und globale Herausforderungen", "grade": "11/12"},
]

# ================================================================== present (5/6)
topic("present")
gap("Fill in the simple present: Mia ___ (play) the guitar every day.", ["plays"],
    "Bei he/she/it hängt man im simple present ein -s an: she plays.", "he, she, it – das s muss mit!")
gap("Fill in the simple present: My brother ___ (watch) TV after school.", ["watches"],
    "Nach -ch, -sh, -s, -x und -o hängt man -es an: watches, washes, goes.", "Endet das Verb auf -ch?")
gap("Fill in the simple present: Ben ___ (study) English at school.", ["studies"],
    "Konsonant + y wird zu -ies: study – studies, fly – flies.", "Was passiert mit dem y nach einem Konsonanten?")
gap("Fill in the simple present: Lea ___ (go) to bed at nine.", ["goes"],
    "go – goes, do – does: Nach -o hängt man -es an.")
gap("Fill in the simple present: Our cat ___ (have) a red collar.", ["has"],
    "have ist unregelmäßig: he/she/it has.")
gap("Fill in the simple present: Jonas ___ (play) football on Saturdays.", ["plays"],
    "Vokal + y bleibt: play – plays, buy – buys.", "Steht vor dem y ein Vokal?")
gap("Fill in the present progressive: Look! The children ___ (swim) in the lake.", ["are swimming", "'re swimming"],
    "Signalwort „Look!“: Es passiert gerade. Form: am/is/are + -ing. Kurzer Vokal + ein Konsonant: Konsonant verdoppeln (swimming).",
    "am/is/are + Verb mit -ing")
gap("Fill in the present progressive: Psst! The baby ___ (sleep).", ["is sleeping", "'s sleeping"],
    "„Psst!“ zeigt: Das passiert genau jetzt. the baby = it → is sleeping.")
gap("Fill in the present progressive: I ___ (write) a message right now.", ["am writing", "'m writing"],
    "right now = gerade jetzt. Stummes -e fällt weg: write – writing.", "Was passiert mit dem e am Ende?")
gap("Fill in the present progressive: We ___ (sit) in the garden at the moment.", ["are sitting", "'re sitting"],
    "sit – sitting: kurzer betonter Vokal + ein Konsonant, also wird das t verdoppelt.")
mc("Which sentence is correct?", ["She doesn't like spinach.", "She don't like spinach.", "She doesn't likes spinach.",
                                  "She not like spinach."], 0,
   "Verneinung bei he/she/it: doesn't + Grundform (ohne -s). Das -s steckt schon in does.", "Nach doesn't kommt die Grundform.")
mc("Which question is correct?", ["Does your dad work in Erfurt?", "Do your dad work in Erfurt?", "Does your dad works in Erfurt?",
                                  "Works your dad in Erfurt?"], 0,
   "Fragen im simple present bildet man mit do/does. Bei he/she/it: does + Grundform.")
mc("Choose the right form: Every morning Lea ___ the bus to school.", ["takes", "is taking", "take", "taking"], 0,
   "„Every morning“ zeigt eine Gewohnheit. Dafür nimmt man das simple present.", "Signalwort: every morning")
mc("Choose the right form: Listen! Somebody ___ at the door.", ["is knocking", "knocks", "knock", "knocking"], 0,
   "„Listen!“ ist ein Signalwort für das present progressive: Es passiert gerade.")
mc("Choose the right form: Water ___ at 100 degrees Celsius.", ["boils", "is boiling", "boil", "are boiling"], 0,
   "Allgemeine Tatsachen stehen im simple present.")
mc("Choose the right form: I ___ the answer. Can you help me?", ["don't know", "am not knowing", "doesn't know", "not know"], 0,
   "know gehört zu den Zustandsverben (state verbs). Sie stehen normalerweise nicht in der Verlaufsform.",
   "know, like, want, need … haben meist keine -ing-Form.")
mc("Choose the right form: Ben usually ___ his bike, but today he ___ the bus.", ["rides – is taking", "is riding – takes",
   "rides – takes", "is riding – is taking"], 0,
   "usually → Gewohnheit (simple present); today → Ausnahme, die gerade passiert (present progressive).")
multi("Which words are signal words for the simple present?", ["always", "often", "every day", "at the moment", "now"], [0, 1, 2],
      "always, often, usually, never, every day … zeigen Gewohnheiten. at the moment und now gehören zum present progressive.")
multi("Which words are signal words for the present progressive?", ["now", "Look!", "at the moment", "never", "on Mondays"], [0, 1, 2],
      "now, Look!, Listen!, at the moment, right now zeigen: Es passiert gerade.")
match("Match the verbs with their -ing forms.", [["swim", "swimming"], ["make", "making"], ["lie", "lying"], ["play", "playing"],
      ["run", "running"]],
      "Konsonant verdoppeln (swim, run), stummes e weg (make), ie wird zu y (lie), sonst nur -ing (play).")
match("Match the subjects with the right verb form.", [["I", "am"], ["she", "is"], ["they", "are"]],
      "to be im simple present: I am, you/we/they are, he/she/it is.")
tf("„He can swims.“ is correct.", False,
   "Falsch. Nach can steht immer die Grundform: He can swim.")
tf("„I'm liking this song.“ is the usual way to say that you like a song.", False,
   "Falsch. like ist ein Zustandsverb und steht normalerweise im simple present: I like this song.")
tf("In „She always forgets her keys.“ the verb is in the simple present.", True,
   "Richtig. always + forgets: eine Gewohnheit im simple present.")
spell("Write the -ing form of „dance“.", ["dancing"], "Stummes -e fällt weg: dance – dancing.")
spell("Write the -ing form of „stop“.", ["stopping"], "Kurzer Vokal + ein Konsonant: Konsonant verdoppeln: stop – stopping.")
spell("Write the -ing form of „die“.", ["dying"], "ie wird vor -ing zu y: die – dying, lie – lying, tie – tying.")
spell("Write the he/she/it form of „fly“.", ["flies"], "Konsonant + y → -ies: fly – flies.")
spell("Write the he/she/it form of „wash“.", ["washes"], "Nach -sh hängt man -es an: wash – washes.")
spell("Write the he/she/it form of „fix“.", ["fixes"], "Nach -x hängt man -es an: fix – fixes.")
short("Make the sentence negative: „Jonas likes fish.“", ["Jonas doesn't like fish."],
      "Verneinung bei he/she/it: doesn't + Grundform. Das -s von likes fällt weg.", "doesn't + like")
short("Make a question: „They live in London.“ (Begin with Do …)", ["Do they live in London?"],
      "Ja/Nein-Fragen im simple present: Do/Does + Subjekt + Grundform.")
short("Make the sentence negative: „We are watching a film.“", ["We aren't watching a film.", "We're not watching a film."],
      "Verneinung im present progressive: am/is/are + not + -ing-Form.")
short("Ask a question: „Mia is reading a book.“ (Begin with Is …)", ["Is Mia reading a book?"],
      "Im present progressive tauscht man Subjekt und am/is/are: Is Mia reading …?")
cloze("Complete: Ben ___ (not / like) cold weather, but today he ___ (enjoy) the snow.", [["doesn't like"], ["is enjoying", "'s enjoying"]],
      "Was er allgemein (nicht) mag: simple present. Was heute gerade passiert: present progressive.", exact=True)
cloze("Complete: ___ (you / speak) French? – No, I ___ (not).", [["Do you speak"], ["don't"]],
      "Frage mit Do + Subjekt + Grundform. Kurzantwort: No, I don't.", exact=True)
cloze("Complete the short answer: Is it raining? – Yes, it ___.", [["is"]],
      "Kurzantworten wiederholen das Hilfsverb: Yes, it is. (Bei Ja-Antworten keine Kurzform.)", exact=True)
cloze("Complete the short answer: Does Lea have a pet? – No, she ___.", [["doesn't"]],
      "Die Frage beginnt mit Does, also: No, she doesn't.", exact=True)
order("Put the words in the right order.", ["Ben", "often", "plays", "computer games", "."],
      "Häufigkeitsadverbien wie often, always, never stehen vor dem Vollverb.", "often steht vor dem Verb.")
order("Put the words in the right order.", ["Where", "does", "your", "aunt", "live", "?"],
      "W-Frage im simple present: Fragewort + does + Subjekt + Grundform.")
order("Put the words in the right order.", ["What", "are", "you", "doing", "now", "?"],
      "Fragen im present progressive: Fragewort + am/is/are + Subjekt + -ing-Form.")
order("Put the words in the right order.", ["Mia", "is", "always", "late", "."],
      "Bei be steht das Häufigkeitsadverb hinter dem Verb: is always late.", "Achtung: be ist anders als andere Verben.")
mc("Where does „never“ go? „Lea ___ eats ___ meat ___.“", ["Lea never eats meat.", "Lea eats never meat.",
   "Lea eats meat never.", "Never Lea eats meat."], 0,
   "Häufigkeitsadverbien stehen vor dem Vollverb: Lea never eats meat.")
mc("What does „I'm meeting Ben tonight.“ mean?", ["Ich treffe Ben heute Abend (es ist schon verabredet).",
   "Ich treffe Ben jeden Abend.", "Ich habe Ben gestern getroffen.", "Ich will Ben nie treffen."], 0,
   "Das present progressive kann auch einen festen Plan für die Zukunft ausdrücken.")
mc("Which verb is a state verb (normally no -ing form)?", ["believe", "run", "cook", "write"], 0,
   "believe beschreibt einen Zustand im Kopf. Weitere: know, understand, want, need, like, love, hate.")
tf("„Does she plays tennis?“ is correct.", False,
   "Falsch. Das -s steckt schon in does: Does she play tennis?")
tf("You use the present progressive for things that are happening right now.", True,
   "Richtig. Signalwörter sind now, at the moment, Look!, Listen!.")
mc("Choose the right form: The shop ___ at 9 o'clock every day.", ["opens", "is opening", "open", "opening"], 0,
   "Fahrpläne, Öffnungszeiten und Gewohnheiten: simple present.")
mc("Choose the right form: Why ___ you ___ a coat? It's so hot today!", ["are – wearing", "do – wear", "does – wear", "is – wearing"], 0,
   "Es geht um genau jetzt (heute, in diesem Moment): present progressive.")
free("Write three sentences about your typical Saturday (simple present) and two sentences about what your family is doing right now (present progressive).",
     "On Saturdays I usually get up at nine. I often play football with my friends. In the evening we watch a film. "
     "Right now my mum is reading a book, and my brother is playing a computer game.",
     ["drei Sätze im simple present mit Signalwörtern wie usually, often", "zwei Sätze im present progressive",
      "he/she/it mit -s, richtige -ing-Formen"])

# ================================================================== comparison (5/6)
topic("comparison")
spell("Write the comparative of „tall“.", ["taller"], "Kurze Adjektive (eine Silbe) bekommen -er: tall – taller – the tallest.")
spell("Write the superlative of „small“ (with „the“).", ["the smallest"], "Einsilbige Adjektive: the + -est: the smallest.")
spell("Write the comparative of „big“.", ["bigger"], "Kurzer Vokal + ein Konsonant: Konsonant verdoppeln: big – bigger – the biggest.")
spell("Write the comparative of „happy“.", ["happier"], "Konsonant + y → -ier: happy – happier – the happiest.")
spell("Write the superlative of „easy“ (with „the“).", ["the easiest"], "easy – easier – the easiest: y wird zu i.")
spell("Write the comparative of „nice“.", ["nicer"], "Endet das Adjektiv auf -e, hängt man nur -r an: nice – nicer – the nicest.")
spell("Write the comparative of „good“.", ["better"], "good ist unregelmäßig: good – better – the best.")
spell("Write the superlative of „bad“ (with „the“).", ["the worst"], "bad ist unregelmäßig: bad – worse – the worst.")
spell("Write the comparative of „interesting“.", ["more interesting"],
      "Lange Adjektive (drei oder mehr Silben) steigert man mit more und most.", "zwei Wörter")
spell("Write the superlative of „expensive“ (with „the“).", ["the most expensive"], "Lange Adjektive: the most + Adjektiv.")
spell("Write the comparative of „hot“.", ["hotter"], "hot – hotter – the hottest: Das t wird verdoppelt.")
spell("Write the superlative of „funny“ (with „the“).", ["the funniest"], "Zweisilbige Adjektive auf -y bekommen -er/-est: funny – funnier – the funniest.")
spell("Write the comparative of „far“.", ["further", "farther"], "far – further/farther – the furthest/farthest. Beides ist richtig.")
spell("Write the comparative of „careful“.", ["more careful"], "Zweisilbige Adjektive auf -ful steigert man mit more/most.")
match("Match the adjectives with their superlatives.", [["good", "the best"], ["bad", "the worst"], ["many", "the most"],
      ["little", "the least"]], "Diese Adjektive sind unregelmäßig. Man muss sie auswendig lernen.")
match("Match the adjective with its comparative.", [["thin", "thinner"], ["pretty", "prettier"], ["large", "larger"],
      ["modern", "more modern"], ["cheap", "cheaper"]],
      "Verdoppeln (thin), y→i (pretty), nur -r (large), more (modern), einfach -er (cheap).")
mc("Choose the right form: London is ___ than Erfurt.", ["bigger", "more big", "biggest", "the biggest"], 0,
   "Vergleich von zwei Dingen mit than: Komparativ. big → bigger.", "than = als")
mc("Choose the right form: The Nile is ___ river in the world.", ["the longest", "the longer", "longest", "the most long"], 0,
   "Das Höchste von allen: Superlativ mit the.")
mc("Choose the right form: This test was ___ than the last one.", ["more difficult", "difficulter", "most difficult",
   "the more difficult"], 0, "difficult hat drei Silben, also: more difficult.")
mc("Choose the right form: Lea is as ___ as her sister.", ["tall", "taller", "tallest", "more tall"], 0,
   "as … as (genauso … wie) steht immer mit der Grundform.", "as … as = genauso … wie")
mc("Choose the right form: My bike isn't as fast ___ yours.", ["as", "than", "like", "then"], 0,
   "not as … as = nicht so … wie.")
mc("Which sentence is correct?", ["Ben is older than me.", "Ben is older then me.", "Ben is more old than me.",
   "Ben is oldest than me."], 0, "Komparativ + than (als). „then“ heißt „dann“.", "than oder then?")
mc("Which sentence is correct?", ["It is the most beautiful beach I know.", "It is the beautifulest beach I know.",
   "It is the more beautiful beach I know.", "It is most beautifulest beach I know."], 0,
   "beautiful ist lang: the most beautiful.")
mc("What does „the more, the better“ mean?", ["je mehr, desto besser", "mehr ist schlechter", "am meisten am besten",
   "nicht mehr besser"], 0, "the + Komparativ, the + Komparativ = je …, desto …")
mc("Choose the right form: It's getting ___ and ___.", ["colder – colder", "cold – cold", "coldest – coldest",
   "more cold – more cold"], 0, "Komparativ + and + Komparativ = immer … (It's getting colder and colder = Es wird immer kälter).")
mc("Choose the right form: This is ___ film I have ever seen!", ["the worst", "the baddest", "the worse", "worst"], 0,
   "bad – worse – the worst. Nach „ever seen“ steht oft ein Superlativ.")
multi("Which adjectives form the comparative with „more“?", ["exciting", "dangerous", "famous", "cold", "young"], [0, 1, 2],
      "exciting, dangerous und famous sind mehrsilbig (famous auf -ous). cold und young sind kurz: colder, younger.")
multi("Which comparatives are spelled correctly?", ["sadder", "easier", "wetter", "biger", "funnyer"], [0, 1, 2],
      "big – bigger (Doppel-g), funny – funnier (y → i).")
tf("„more good“ is the correct comparative of „good“.", False, "Falsch. Richtig ist better: good – better – the best.")
tf("You use „than“ after a comparative.", True, "Richtig: Ben is taller than Jonas.")
tf("„as big as“ means „größer als“.", False, "Falsch. as big as heißt „genauso groß wie“. Größer als = bigger than.")
tf("„the most cheap“ is correct English.", False, "Falsch. cheap ist kurz: cheap – cheaper – the cheapest.")
cloze("Complete: An elephant is ___ (heavy) than a horse. The blue whale is ___ (heavy) animal of all.",
      [["heavier"], ["the heaviest"]], "heavy: y → i. Vergleich mit than: Komparativ, „of all“: Superlativ.", exact=True)
cloze("Complete: Maths is ___ (important) than art, says Jonas. But Lea thinks art is ___ (good) subject.",
      [["more important"], ["the best"]], "important ist lang (more), good ist unregelmäßig (the best).", exact=True)
cloze("Complete: My room is not as ___ (tidy) as my sister's room.", [["tidy"]],
      "Nach as … as steht immer die Grundform des Adjektivs.", exact=True)
cloze("Complete: The weather today is ___ (bad) than yesterday.", [["worse"]], "bad – worse – the worst.", exact=True)
order("Put the adjectives in order: from the smallest to the biggest animal.", ["a mouse", "a cat", "a horse", "an elephant"],
      "Die Maus ist kleiner als die Katze, die Katze kleiner als das Pferd, das Pferd kleiner als der Elefant.")
order("Put the forms in the right order (positive – comparative – superlative).", ["little", "less", "the least"],
      "little ist unregelmäßig: little – less – the least.")
order("Put the words in the right order.", ["Ben", "is", "the", "fastest", "runner", "in", "our", "class", "."],
      "Superlativ mit the vor dem Nomen: the fastest runner. Ort am Ende.")
order("Put the words in the right order.", ["My", "dog", "is", "smaller", "than", "your", "dog", "."],
      "Subjekt – be – Komparativ – than – Vergleich.")
short("Translate: „Mein Rucksack ist schwerer als deiner.“", ["My backpack is heavier than yours.", "My rucksack is heavier than yours.",
      "My schoolbag is heavier than yours.", "My school bag is heavier than yours.", "My bag is heavier than yours."],
      "heavy – heavier; deiner = yours.", "schwer = heavy")
short("Translate: „Das ist das beste Buch.“", ["This is the best book.", "That is the best book.", "It is the best book.", "That's the best book.",
      "It's the best book."], "gut – besser – am besten: good – better – the best.")
mc("Which adjective has an irregular comparison?", ["little", "small", "nice", "quiet"], 0,
   "little – less – the least. small, nice, quiet sind regelmäßig.")
mc("Choose the right form: Of all my friends, Mia is ___.", ["the funniest", "the funnyest", "funnier", "the most funny"], 0,
   "funny endet auf Konsonant + y: funniest. Es geht um alle Freunde: Superlativ.")
mc("Complete: Today is ___ day of the year – it's 35 degrees!", ["the hottest", "the hotest", "hotter", "the most hot"], 0,
   "hot – hotter – the hottest (Doppel-t).")
mc("What is the opposite of „cheaper“?", ["more expensive", "more cheap", "expensiver", "less expensive"], 0,
   "cheap ↔ expensive. Der Komparativ von expensive: more expensive.")
match("Match the opposites.", [["older", "younger"], ["bigger", "smaller"], ["more difficult", "easier"], ["better", "worse"]],
      "Gegenteile im Komparativ.")
spell("Write the comparative of „thin“.", ["thinner"], "thin – thinner – the thinnest: n verdoppeln.")
spell("Write the superlative of „young“ (with „the“).", ["the youngest"], "young – younger – the youngest.")
free("Compare two animals or two cities. Write three sentences with a comparative, a superlative and „as … as“.",
     "A cheetah is faster than a lion. The blue whale is the biggest animal in the world. A dog is not as big as a horse.",
     ["ein Satz mit Komparativ und than", "ein Satz mit Superlativ und the", "ein Satz mit as … as oder not as … as",
      "richtige Steigerungsformen"])

# ================================================================== past (7/8)
topic("past")
for inf, past, de in [("go", "went", "gehen"), ("see", "saw", "sehen"), ("buy", "bought", "kaufen"), ("think", "thought", "denken"),
                      ("catch", "caught", "fangen"), ("write", "wrote", "schreiben"), ("eat", "ate", "essen"),
                      ("take", "took", "nehmen"), ("bring", "brought", "bringen"), ("teach", "taught", "unterrichten"),
                      ("leave", "left", "verlassen"), ("swim", "swam", "schwimmen")]:
    spell(f"Write the simple past of „{inf}“ ({de}).", [past],
          f"{inf} ist unregelmäßig: {inf} – {past}. Unregelmäßige Verben lernt man am besten in Listen.")
spell("Write the simple past of „stop“.", ["stopped"], "Kurzer Vokal + ein Konsonant: verdoppeln: stop – stopped.")
spell("Write the simple past of „try“.", ["tried"], "Konsonant + y → -ied: try – tried.")
spell("Write the simple past of „plan“.", ["planned"], "plan – planned: Das n wird verdoppelt.")
spell("Write the simple past of „live“.", ["lived"], "Endet das Verb auf -e, hängt man nur -d an: live – lived.")
gap("Fill in the simple past: Yesterday Jonas ___ (visit) his grandma.", ["visited"],
    "Signalwort yesterday: simple past. Regelmäßige Verben bekommen -ed.", "yesterday")
gap("Fill in the simple past: Last summer we ___ (fly) to Scotland.", ["flew"], "fly – flew – flown ist unregelmäßig.")
gap("Fill in the simple past: Mia ___ (not / come) to school yesterday.", ["didn't come"],
    "Verneinung im simple past: didn't + Grundform. Für alle Personen gleich.", "didn't + Grundform")
cloze("Fill in the simple past: ___ you ___ (enjoy) the party?", [["Did"], ["enjoy"]],
      "Fragen im simple past: Did + Subjekt + Grundform.", exact=True)
gap("Fill in the past progressive: At 8 o'clock last night I ___ (watch) a film.", ["was watching"],
    "Zu einem bestimmten Zeitpunkt in der Vergangenheit lief eine Handlung gerade: was/were + -ing.",
    "was/were + Verb mit -ing")
gap("Fill in the past progressive: The children ___ (play) in the garden when it started to rain.", ["were playing"],
    "Die längere Handlung, die gerade lief, steht im past progressive. Die neue, kurze Handlung (started) im simple past.")
gap("Fill in the simple past: While Ben was cooking, the phone ___ (ring).", ["rang"],
    "Die kurze Handlung, die dazwischenkommt, steht im simple past. ring – rang – rung.")
cloze("Fill in the past progressive: What ___ you ___ (do) at 6 pm yesterday?", [["were"], ["doing"]],
      "Frage im past progressive: was/were + Subjekt + -ing-Form.", exact=True)
mc("Choose the right form: I ___ my homework when my friend called.", ["was doing", "did", "am doing", "were doing"], 0,
   "Die lange Handlung (homework) lief gerade, als etwas Kurzes passierte (called). I → was.")
mc("Choose the right form: Lea ___ her leg when she was skiing.", ["broke", "was breaking", "breaks", "has broken"], 0,
   "Das plötzliche Ereignis steht im simple past, die Hintergrundhandlung (was skiing) im past progressive.")
mc("Choose the right form: Two years ago we ___ in Leipzig.", ["lived", "have lived", "live", "were live"], 0,
   "„ago“ ist ein Signalwort für das simple past.", "ago = vor")
mc("Which sentence is correct?", ["Did you see the match?", "Did you saw the match?", "Saw you the match?", "Do you saw the match?"], 0,
   "Nach did kommt die Grundform. Die Vergangenheit steckt schon in did.")
mc("Which sentence is correct?", ["We didn't go out.", "We didn't went out.", "We not went out.", "We wasn't go out."], 0,
   "didn't + Grundform: didn't go.")
mc("Which is the simple past of „be“ for „they“?", ["were", "was", "been", "are"], 0,
   "I/he/she/it was, you/we/they were.")
mc("Choose the right form: While Mia ___ to music, her brother was reading.", ["was listening", "listened", "is listening",
   "were listening"], 0, "while + zwei gleichzeitig laufende Handlungen: beide im past progressive.")
mc("Which signal word goes with the simple past?", ["last week", "now", "since", "every day"], 0,
   "last week, yesterday, ago, in 2020 gehören zum simple past.")
multi("Which signal words go with the simple past?", ["yesterday", "three days ago", "in 2019", "at the moment", "already"], [0, 1, 2],
      "Ein abgeschlossener Zeitpunkt in der Vergangenheit: simple past. already gehört eher zum present perfect.")
multi("Which verbs are irregular?", ["go", "drink", "find", "work", "play"], [0, 1, 2],
      "go – went, drink – drank, find – found sind unregelmäßig. work – worked und play – played sind regelmäßig.")
match("Match the infinitive and the simple past.", [["drink", "drank"], ["find", "found"], ["give", "gave"], ["know", "knew"],
      ["sit", "sat"]], "Alle diese Verben sind unregelmäßig.")
match("Match the infinitive and the simple past.", [["feel", "felt"], ["meet", "met"], ["pay", "paid"], ["say", "said"],
      ["sell", "sold"]], "Achte auf die Schreibung: paid und said mit -id.")
tf("„When I came home, my parents were having dinner.“ means: The dinner had already started when I came home.", True,
   "Richtig. Das past progressive (were having) beschreibt eine Handlung, die schon lief.")
tf("„Did she went to the cinema?“ is correct.", False, "Falsch. Nach did steht die Grundform: Did she go …?")
tf("The simple past of „read“ is written „read“ but pronounced like „red“.", True,
   "Richtig. read [riːd] – read [red] – read [red].")
tf("You use „was“ with „we“: „We was at home.“", False, "Falsch. we → were: We were at home.")
cloze("Complete: I ___ (walk) home when I ___ (see) an accident.", [["was walking"], ["saw"]],
      "Hintergrund (was walking) + plötzliches Ereignis (saw).", exact=True)
cloze("Complete: Ben ___ (get) up, ___ (have) breakfast and ___ (leave) the house.", [["got"], ["had"], ["left"]],
      "Handlungen, die nacheinander passierten, stehen im simple past.", exact=True)
cloze("Complete: When the teacher came in, the students ___ (talk) loudly.", [["were talking"]],
      "Die Schüler redeten gerade, als die Lehrerin hereinkam: past progressive.", exact=True)
cloze("Complete: Where ___ you ___ (spend) your holidays last year?", [["did"], ["spend"]],
      "W-Frage im simple past: Fragewort + did + Subjekt + Grundform.", exact=True)
short("Make the sentence negative: „Jonas found his keys.“", ["Jonas didn't find his keys."],
      "didn't + Grundform: find, nicht found.", "found → find")
short("Ask a question: „They won the game.“ (Begin with Did …)", ["Did they win the game?"],
      "Did + Subjekt + Grundform: win.")
short("Translate: „Gestern habe ich einen Film gesehen.“", ["Yesterday I saw a film.", "I saw a film yesterday.",
      "Yesterday I watched a film.", "I watched a film yesterday.", "Yesterday I saw a movie.", "I saw a movie yesterday.",
      "Yesterday I watched a movie.", "I watched a movie yesterday."],
      "Im Deutschen sagt man oft Perfekt. Im Englischen steht mit yesterday immer das simple past.")
order("Put the words in the right order.", ["What", "were", "you", "doing", "at", "nine", "?"],
      "Frage im past progressive: Fragewort + were + Subjekt + -ing.")
order("Put the events in the right order (story).", ["Mia was walking through the park.", "Suddenly she heard a noise.",
      "She turned around.", "She saw a small dog behind a tree."],
      "Erst der Hintergrund (past progressive), dann die Ereignisse nacheinander im simple past.")
order("Put the words in the right order.", ["We", "didn't", "have", "time", "for", "lunch", "."],
      "Aussagesatz: Subjekt – didn't + Grundform – Objekt.")
mc("What does „I was having a shower when the doorbell rang.“ mean?",
   ["Ich war gerade unter der Dusche, als es klingelte.", "Ich duschte, nachdem es geklingelt hatte.",
    "Es klingelte, weil ich duschte.", "Ich dusche immer, wenn es klingelt."], 0,
   "past progressive = gerade dabei sein; das simple past (rang) unterbricht.")
mc("Choose the right form: She ___ the window because it was cold.", ["closed", "closeed", "was close", "closing"], 0,
   "close endet auf -e: nur -d anhängen: closed.")
spell("Write the simple past of „cry“.", ["cried"], "cry – cried: Konsonant + y → -ied.")
free("Write a short story (4–5 sentences) about something surprising that happened on your way to school. Use the simple past and the past progressive.",
     "Last Monday I was walking to school with Ben. It was raining and we were talking about the weekend. "
     "Suddenly a small dog ran across the street. It stopped in front of us and barked. We took it to the school office, "
     "and later its owner picked it up.",
     ["mindestens ein Satz im past progressive (Hintergrund)", "Ereignisse im simple past", "richtige unregelmäßige Formen"])

# ================================================================== perfect (7/8)
topic("perfect")
for inf, pp in [("go", "gone"), ("see", "seen"), ("write", "written"), ("eat", "eaten"), ("take", "taken"), ("be", "been"),
                ("do", "done"), ("speak", "spoken"), ("forget", "forgotten"), ("break", "broken")]:
    spell(f"Write the past participle (3rd form) of „{inf}“.", [pp],
          f"{inf} ist unregelmäßig. Die dritte Form (past participle) ist „{pp}“. Man braucht sie für das present perfect: have/has + {pp}.")
gap("Fill in the present perfect: I ___ (already / finish) my homework.", ["have already finished", "'ve already finished"],
    "already steht zwischen have/has und dem past participle.", "have + already + 3. Form")
gap("Fill in the present perfect: Lea ___ (never / be) to America.", ["has never been", "'s never been"],
    "never steht zwischen has und been. he/she/it → has.")
cloze("Fill in the present perfect: ___ you ever ___ (eat) sushi?", [["Have"], ["eaten"]],
      "Fragen im present perfect beginnen mit Have/Has. eat – ate – eaten.", exact=True)
gap("Fill in the present perfect: We ___ (not / see) the new film yet.", ["haven't seen"],
    "Verneinung: haven't/hasn't + past participle. yet steht am Satzende.")
gap("Fill in the present perfect: Ben ___ (live) in Jena since 2020.", ["has lived", "'s lived", "has been living", "'s been living"],
    "since + Zeitpunkt: Die Handlung begann früher und dauert bis jetzt. Deutsch: „Ben wohnt seit 2020 in Jena.“")
gap("Fill in: I have known Mia ___ five years. (for / since)", ["for"],
    "for + Zeitraum (five years, two weeks), since + Zeitpunkt (2019, Monday).", "Zeitraum oder Zeitpunkt?")
gap("Fill in: We have been friends ___ primary school. (for / since)", ["since"],
    "since + Zeitpunkt: seit der Grundschule.")
gap("Fill in the past perfect: When we arrived at the station, the train ___ (already / leave).", ["had already left"],
    "Das past perfect zeigt, was vor einem anderen Ereignis in der Vergangenheit schon passiert war: had + past participle.",
    "had + 3. Form")
gap("Fill in the past perfect: Jonas was tired because he ___ (not / sleep) well.", ["hadn't slept"],
    "Der Grund liegt noch weiter in der Vergangenheit: had not (hadn't) + slept.")
gap("Fill in the past perfect: After Mia ___ (finish) her homework, she went out.", ["had finished"],
    "after + past perfect: Zuerst war die Hausaufgabe fertig, dann ging sie raus.")
mc("Choose the right form: I ___ my keys! I can't open the door.", ["have lost", "lost", "lose", "had lost"], 0,
   "Das Ergebnis ist jetzt wichtig (ich kann nicht aufschließen): present perfect.", "Wirkt es bis jetzt?")
mc("Choose the right form: I ___ my keys yesterday.", ["lost", "have lost", "has lost", "had lose"], 0,
   "yesterday ist ein abgeschlossener Zeitpunkt: simple past.")
mc("Choose the right form: ___ you ever ___ a snake?", ["Have – touched", "Did – touched", "Have – touch", "Has – touched"], 0,
   "ever = jemals: present perfect. you → have.")
mc("Choose the right form: She ___ to London last year.", ["went", "has gone", "has been", "goes"], 0,
   "last year ist ein abgeschlossener Zeitpunkt: simple past.")
mc("Choose the right form: Ben isn't here. He ___ to the dentist.", ["has gone", "has been", "goes", "had been"], 0,
   "has gone = er ist hingegangen und noch dort. has been = er war dort und ist wieder zurück.")
mc("Choose the right form: How long ___ you ___ your dog?", ["have – had", "did – have", "do – have", "are – having"], 0,
   "How long … ? fragt nach der Dauer bis jetzt: present perfect. Deutsch: „Wie lange hast du deinen Hund schon?“")
mc("Choose the right form: When I got to the cinema, the film ___.", ["had already started", "has already started",
   "already starts", "is already starting"], 0, "Erst begann der Film, dann kam ich an: past perfect.")
mc("Which word goes with the present perfect?", ["yet", "yesterday", "ago", "last week"], 0,
   "yet, already, ever, never, just, since, for gehören typisch zum present perfect.")
mc("Which sentence is correct?", ["I have just seen Ben.", "I have seen Ben yesterday.", "I have saw Ben.", "I just have seen Ben."], 0,
   "just steht zwischen have und dem past participle. Mit yesterday geht kein present perfect.")
mc("What does „Have you finished yet?“ mean?", ["Bist du schon fertig?", "Bist du immer noch fertig?", "Warst du gestern fertig?",
   "Wirst du fertig sein?"], 0, "yet in Fragen heißt „schon“.")
multi("Which signal words go with the present perfect?", ["already", "never", "since", "last Monday", "in 2018"], [0, 1, 2],
      "last Monday und in 2018 sind abgeschlossene Zeitpunkte: simple past.")
multi("Which sentences are correct?", ["She has written three emails today.", "We have met Mia two days ago.",
      "Have you ever been to Wales?", "He has went home."], [0, 2],
      "„ago“ geht nicht mit present perfect. went ist simple past, das past participle ist gone.")
match("Match the infinitive and the past participle.", [["buy", "bought"], ["give", "given"], ["know", "known"], ["drive", "driven"],
      ["begin", "begun"]], "Unregelmäßige Verben: infinitive – simple past – past participle.")
match("Match the beginnings and the ends.", [["I haven't finished", "yet."], ["Have you ever", "been to Ireland?"],
      ["She has lived here", "for ten years."], ["We have known each other", "since 2019."]],
      "yet am Ende; ever in Fragen; for + Zeitraum; since + Zeitpunkt.")
match("Match the tense and its use.", [["present perfect", "Ergebnis ist jetzt wichtig"], ["simple past", "abgeschlossen, mit Zeitangabe"],
      ["past perfect", "Vorvergangenheit"]], "Das past perfect liegt noch vor einem anderen Ereignis in der Vergangenheit.")
tf("„I have seen this film last week.“ is correct.", False,
   "Falsch. last week ist ein abgeschlossener Zeitpunkt: I saw this film last week.")
tf("„Ich lerne seit drei Jahren Englisch.“ in English is: „I have learned English for three years.“ or „I have been learning English for three years.“", True,
   "Richtig. Das deutsche „seit“ + Präsens wird im Englischen oft zum present perfect.")
tf("„has been“ and „has gone“ mean exactly the same.", False,
   "Falsch. been = hin und zurück. gone = hingegangen, noch nicht zurück.")
tf("The past perfect is formed with „had“ + past participle.", True, "Richtig, für alle Personen: I/you/she … had done.")
cloze("Complete: Mia ___ (just / buy) a new phone. She ___ (buy) it an hour ago.", [["has just bought", "'s just bought"], ["bought"]],
      "Erst die Neuigkeit (present perfect), dann die Einzelheit mit Zeitangabe (simple past).", exact=True)
cloze("Complete: ___ you ___ (ever / be) to Scotland?", [["Have"], ["ever been"]],
      "ever steht zwischen dem Subjekt und dem past participle.", exact=True)
cloze("Complete: The match ___ (already / begin) when we got there.", [["had already begun"]],
      "Vorvergangenheit: had + already + begun.", exact=True)
cloze("Complete with for or since: I have played the piano ___ six years and in the band ___ last summer.", [["for"], ["since"]],
      "for six years (Zeitraum), since last summer (Zeitpunkt).", exact=True)
short("Make a question: „Lea has finished her project.“ (Begin with Has …)", ["Has Lea finished her project?",
      "Has Lea finished her project yet?"], "Has + Subjekt + past participle.")
short("Make the sentence negative and add „yet“: „I have read the book.“", ["I haven't read the book yet."],
      "haven't + past participle, yet ans Ende.")
short("Translate: „Ich war noch nie in London.“", ["I have never been to London.", "I've never been to London."],
      "noch nie = never; „in London sein/gewesen sein“ = been to London.")
order("Put the words in the right order.", ["Have", "you", "ever", "seen", "a", "whale", "?"],
      "Have + Subjekt + ever + past participle.")
order("Put the words in the right order.", ["She", "has", "already", "packed", "her", "bag", "."],
      "already steht zwischen has und dem past participle.")
order("Put the events in the order they happened: „When Ben arrived at the party, Lea had already left. She had eaten a pizza before.“",
      ["Lea ate a pizza.", "Lea left the party.", "Ben arrived at the party."],
      "Beide Handlungen im past perfect (had eaten, had left) passierten vor Bens Ankunft. „before“ zeigt: die Pizza kam zuerst.")
free("Write four sentences about things you have done and have never done (e.g. been to …, eaten …, seen …). Use ever, never or already.",
     "I have already been to the Baltic Sea. I have never eaten frog legs. I have seen a real whale on holiday. "
     "Have you ever climbed a mountain?",
     ["present perfect: have/has + past participle", "ever, never oder already an der richtigen Stelle", "richtige dritte Formen"])

# ================================================================== future (7/8)
topic("future")
mc("Choose the right form: Look at those black clouds! It ___ rain.", ["is going to", "rained", "rains", "is raining to"], 0,
   "Man sieht schon Anzeichen (black clouds): going to-future.", "Gibt es ein sichtbares Anzeichen?")
mc("Choose the right form: I think Germany ___ the match tomorrow.", ["will win", "is winning", "wins", "is going win"], 0,
   "I think … = Vermutung ohne klares Anzeichen: will-future.", "I think → will")
mc("Choose the right form: We have bought the tickets. We ___ visit London in May.", ["are going to", "will", "visit", "are visit"], 0,
   "Ein fester Plan (Tickets sind gekauft): going to-future.")
mc("Choose the right form: The phone is ringing. – Don't worry, I ___ answer it.", ["will", "am going to", "answer", "am answering to"], 0,
   "Ein spontaner Entschluss im Moment des Sprechens: will (I'll answer it).")
mc("Choose the right form: In 2050 people ___ in flying cars – maybe.", ["will travel", "are travelling", "travel", "are going travel"], 0,
   "Vorhersagen über die ferne Zukunft: will-future.")
mc("Choose the right form: The train ___ at 7:15 tomorrow morning.", ["leaves", "will leaving", "is leave", "going to leave"], 0,
   "Fahrpläne und feste Zeiten stehen im simple present, auch wenn sie in der Zukunft liegen.")
mc("Choose the right form: I ___ Lea at the cinema tonight. We arranged it yesterday.", ["am meeting", "meet", "will meeting", "met"], 0,
   "Eine feste Verabredung: present progressive mit Zukunftsbedeutung.")
mc("Which sentence is a promise?", ["I'll help you with your homework, I promise.", "It's going to fall!", "The bus leaves at 8.",
   "I'm playing tennis on Friday."], 0, "Versprechen, Angebote und spontane Entschlüsse: will.")
mc("What does „Ben is going to buy a new bike.“ mean?", ["Ben hat vor, ein neues Rad zu kaufen.", "Ben kauft gerade ein Rad.",
   "Ben hat ein Rad gekauft.", "Ben kauft jeden Tag ein Rad."], 0, "going to drückt eine Absicht oder einen Plan aus.")
mc("Which question is correct?", ["Will you come to my party?", "Will you to come to my party?", "Do you will come to my party?",
   "Will you coming to my party?"], 0, "Fragen mit will: Will + Subjekt + Grundform.")
mc("Which question is correct?", ["What are you going to do?", "What you are going to do?", "What are you going do?",
   "What do you going to do?"], 0, "Fragewort + am/is/are + Subjekt + going to + Grundform.")
mc("Choose the right form: Careful! You ___ fall off the wall!", ["are going to", "will to", "are", "fall"], 0,
   "Gefahr ist sichtbar: going to.")
mc("Choose the right form: I'm hungry. – Wait, I ___ make you a sandwich.", ["'ll", "am going", "make", "'m making to"], 0,
   "Ein spontanes Angebot: I'll make you a sandwich.")
mc("Choose the right form: Maybe it ___ snow at Christmas.", ["will", "is going", "snows", "is snowing to"], 0,
   "maybe, perhaps, probably, I think → oft will-future (Vermutung).")
multi("Which sentences use the going to-future correctly?", ["I'm going to learn the guitar.", "She is going to visit her aunt.",
      "They going to play football.", "We are going to watch TV tonight.", "He is going to plays chess."], [0, 1, 3],
      "Form: am/is/are + going to + Grundform. Das be-Verb darf nicht fehlen.")
multi("Which words often go with the will-future?", ["probably", "I think", "perhaps", "Look!", "every day"], [0, 1, 2],
      "Vermutungen: probably, I think, perhaps, I'm sure.")
match("Match the situation and the best future form.", [["fester Plan, schon entschieden", "going to"],
      ["spontaner Entschluss", "will"], ["Fahrplan", "simple present"], ["feste Verabredung", "present progressive"]],
      "Im Englischen gibt es mehrere Arten, über die Zukunft zu sprechen.")
match("Match the beginnings and the ends.", [["Look at the sky!", "It's going to rain."], ["I'm thirsty.", "I'll get some water."],
      ["The film starts", "at 8 pm."], ["I promise", "I won't tell anyone."]],
      "Anzeichen → going to, spontan → will, Fahrplan → simple present, Versprechen → will.")
tf("„won't“ is the short form of „will not“.", True, "Richtig: I won't = I will not.")
tf("„She will goes to school tomorrow.“ is correct.", False, "Falsch. Nach will steht die Grundform: She will go.")
tf("You can use the simple present for timetables in the future.", True, "Richtig: The bus leaves at 10 tomorrow.")
tf("„I'm going to“ can never be used for plans.", False, "Falsch. going to ist genau für Pläne und Absichten da.")
gap("Fill in the will-future: I'm sure you ___ (pass) the test.", ["will pass", "'ll pass"],
    "I'm sure = Vermutung: will + Grundform.")
gap("Fill in the will-future (negative): Don't worry, it ___ (not / hurt).", ["won't hurt"],
    "will not = won't + Grundform.")
gap("Fill in the going to-future: Mia ___ (study) medicine after school.", ["is going to study", "'s going to study"],
    "Ein Plan für die Zukunft: is going to + Grundform.")
gap("Fill in the going to-future: We ___ (not / travel) this summer.", ["aren't going to travel", "'re not going to travel"],
    "Verneinung: am/is/are not + going to + Grundform.")
gap("Fill in the going to-future: Look at that car! It ___ (crash).", ["is going to crash", "'s going to crash"],
    "Das Anzeichen ist zu sehen: going to-future.")
gap("Fill in the will-future: In the future robots ___ (do) a lot of jobs.", ["will do", "'ll do"],
    "Vorhersage für die Zukunft: will.")
gap("Fill in the simple present (timetable): The concert ___ (begin) at 7 pm on Saturday.", ["begins"],
    "Termine und Programme: simple present.")
cloze("Complete: ___ you ___ (help) me with this box, please?", [["Will"], ["help"]],
      "Bitten mit will: Will you help me?", exact=True)
cloze("Complete: What ___ you ___ (do) after school today? I've got plans.", [["are"], ["going to do", "doing"]],
      "Nach Plänen fragt man mit going to oder dem present progressive.", exact=True)
cloze("Complete: I've decided. I ___ (become) a vet.", [["am going to become", "'m going to become"]],
      "Etwas ist schon entschieden: going to.", exact=True)
cloze("Complete: Oh no, I've forgotten my pencil! – No problem, I ___ (lend) you mine.", [["will lend", "'ll lend"]],
      "Spontanes Angebot: will.", exact=True)
short("Make the sentence negative: „We will be late.“", ["We won't be late."], "will not = won't.")
short("Make a question: „Ben is going to sell his bike.“ (Begin with Is …)", ["Is Ben going to sell his bike?"],
      "Is + Subjekt + going to + Grundform.")
short("Translate: „Ich denke, es wird morgen regnen.“", ["I think it will rain tomorrow.", "I think it'll rain tomorrow."],
      "Vermutung mit I think → will.")
short("Translate: „Ich werde dir helfen.“", ["I will help you.", "I'll help you."], "werden (Zukunft) = will. Achtung: „want“ heißt „wollen“!")
order("Put the words in the right order.", ["We", "are", "going", "to", "visit", "our", "grandparents", "."],
      "Subjekt + are + going to + Grundform + Objekt.")
order("Put the words in the right order.", ["I", "think", "it", "will", "be", "sunny", "tomorrow", "."],
      "I think + Satz mit will.")
order("Put the words in the right order.", ["When", "does", "the", "next", "bus", "leave", "?"],
      "Fahrplan-Frage im simple present: When does … leave?")
mc("False friend: What does „I will a pizza“ wrongly try to say?", ["Ich will eine Pizza. (richtig: I want a pizza.)",
   "Ich werde eine Pizza essen.", "Ich habe eine Pizza.", "Ich backe eine Pizza."], 0,
   "will (Englisch) = werden. want (Englisch) = wollen. Ein typischer Fehler deutscher Lernender.")
mc("Choose the right form: I'm sure Lea ___ the present.", ["will like", "is liking", "likes will", "is going like"], 0,
   "I'm sure → Vermutung: will.")
mc("Choose the right form: My sister ___ a baby in June. The doctor has told her.", ["is going to have", "will have to",
   "has", "had"], 0, "Es gibt ein klares Anzeichen (der Arzt hat es bestätigt): going to-future.")
spell("Write the short form of „will not“.", ["won't"], "Die Kurzform von will not ist won't, nicht „willn't“.")
mc("Choose the right form: It's very late. I think I ___ go to bed.", ["'ll", "'m going to to", "go", "'m go"], 0,
   "Ein Entschluss im Moment des Sprechens (I think I'll …).")
tf("„I'll call you later.“ is the same as „I will call you later.“", True, "Richtig. I'll ist die Kurzform von I will.")
tf("„Will“ in English means the same as „will“ (wollen) in German.", False,
   "Falsch. Das ist ein false friend: will = werden (Zukunft), want = wollen.")
gap("Fill in the will-future: Perhaps Jonas ___ (be) at the party.", ["will be", "'ll be"], "perhaps = vielleicht: Vermutung mit will.")
match("Match the German and the English.", [["Ich werde 14.", "I'll be 14."], ["Ich will 14 sein.", "I want to be 14."],
      ["Ich habe vor, zu reisen.", "I'm going to travel."]], "werden = will, wollen = want, vorhaben = be going to.")
free("Write about your plans for the next holidays (going to) and make two predictions about the future in 20 years (will).",
     "In the summer holidays I'm going to visit my cousins in Hamburg. We are going to go swimming every day. "
     "In 20 years people will probably have self-driving cars. I think I will live in a big city.",
     ["Pläne mit am/is/are going to + Grundform", "Vorhersagen mit will + Grundform", "zu jeder Form mindestens zwei Sätze"])

# ================================================================== passive (7/8)
topic("passive")
gap("Fill in the passive (simple present): English ___ (speak) in many countries.", ["is spoken"],
    "Passiv: Form von be + past participle. English → is spoken.", "is/are + 3. Form")
gap("Fill in the passive (simple present): Cars ___ (make) in this factory.", ["are made"],
    "Plural (cars) → are + past participle (made).")
gap("Fill in the passive (simple past): The bridge ___ (build) in 1890.", ["was built"],
    "Simple past passive: was/were + past participle. build – built – built.")
gap("Fill in the passive (simple past): The windows ___ (break) by the storm.", ["were broken"],
    "windows ist Plural → were broken. Der Verursacher steht nach by.")
gap("Fill in the passive (simple past): America ___ (discover) by Europeans in 1492.", ["was discovered"],
    "Regelmäßiges Verb: discover – discovered.")
gap("Fill in the passive (simple present): The rubbish ___ (collect) every Tuesday.", ["is collected"],
    "Etwas passiert regelmäßig: simple present passive.")
gap("Fill in the passive (simple past): The thief ___ (catch) by the police.", ["was caught"],
    "catch – caught – caught. Der Dieb wurde gefasst.")
gap("Fill in the passive (simple present): Our classroom ___ (clean) every day.", ["is cleaned"],
    "Wer putzt, ist hier unwichtig. Darum Passiv: is cleaned.")
gap("Fill in the passive (simple past): These photos ___ (take) in Scotland.", ["were taken"],
    "take – took – taken. Plural photos → were taken.")
gap("Fill in the passive (simple past, negative): The letter ___ (not / send).", ["wasn't sent"],
    "Verneinung: was not (wasn't) + past participle.")
mc("Choose the right form: The Harry Potter books ___ by J. K. Rowling.", ["were written", "wrote", "are writing", "was written"], 0,
   "Die Bücher (Plural) wurden geschrieben: were + written.")
mc("Choose the right form: Tea ___ in India and China.", ["is grown", "grows by", "is growing by", "are grown"], 0,
   "Tea ist unzählbar (Singular): is grown.")
mc("Which sentence is in the passive?", ["The cake was eaten by the children.", "The children ate the cake.",
   "The children are eating the cake.", "The children have eaten the cake."], 0,
   "Passiv: be-Form + past participle. Im Passiv steht das Objekt (the cake) vorne.")
mc("Which sentence is in the active?", ["Ben painted the fence.", "The fence was painted.", "The fence is painted every year.",
   "The fence was painted by Ben."], 0, "Im Aktiv steht der Handelnde (Ben) als Subjekt vorne.")
mc("Which word introduces the person who does the action in a passive sentence?", ["by", "from", "of", "with"], 0,
   "Der Urheber (agent) wird mit by angeschlossen: written by Rowling.")
mc("Choose the right form: Football ___ all over the world.", ["is played", "plays", "is playing", "are played"], 0,
   "Football ist Subjekt, wird aber gespielt: Passiv.")
mc("What is the passive of „Someone stole my bike.“?", ["My bike was stolen.", "My bike stole.", "My bike is stolen by someone.",
   "My bike were stolen."], 0, "Simple past → was + stolen. „by someone“ lässt man weg, weil es keine Information gibt.")
mc("When do you often use the passive?", ["wenn unwichtig oder unbekannt ist, wer etwas tut", "nur in Fragen",
   "nur in der Zukunft", "immer wenn eine Person handelt"], 0,
   "Im Passiv steht die Handlung oder das Objekt im Mittelpunkt, nicht der Handelnde.")
mc("Choose the right form: The Tower of London ___ by many tourists every year.", ["is visited", "visits", "was visit",
   "is visiting"], 0, "every year → simple present passive.")
mc("Choose the right form: When ___ the Eiffel Tower ___?", ["was – built", "did – built", "is – build", "was – build"], 0,
   "Frage im Passiv: was + Subjekt + past participle.")
multi("Which sentences are in the passive?", ["The song was sung by a choir.", "Rice is eaten in many countries.",
      "My mum is cooking dinner.", "Lea opened the door.", "The doors are locked at 6 pm."], [0, 1, 4],
      "Passiv = be-Form + past participle. „is cooking“ ist present progressive (Aktiv).")
match("Match the active and the passive sentences.", [["They speak English here.", "English is spoken here."],
      ["Mia wrote the poem.", "The poem was written by Mia."], ["People grow coffee in Brazil.", "Coffee is grown in Brazil."],
      ["The dog bit Ben.", "Ben was bitten by the dog."]], "Das Objekt des Aktivsatzes wird zum Subjekt im Passiv.")
match("Match the infinitive and the past participle.", [["build", "built"], ["sell", "sold"], ["find", "found"], ["choose", "chosen"],
      ["hide", "hidden"]], "Für das Passiv braucht man die dritte Form (past participle).")
tf("In a passive sentence you always have to say who did it.", False,
   "Falsch. Oft lässt man „by …“ weg, wenn es unwichtig oder klar ist.")
tf("„The cake was eat.“ is correct.", False, "Falsch. Man braucht das past participle: The cake was eaten.")
tf("The passive is formed with a form of „be“ + past participle.", True, "Richtig: is made, was built, are sold.")
tf("„Ich wurde gefragt.“ in English is „I was asked.“", True, "Richtig. „wurde“ im Passiv = was/were.")
tf("„I became a present.“ means „Ich bekam ein Geschenk.“", False,
   "Falsch! become = werden. Ich bekam ein Geschenk = I got / was given a present. Ein false friend.")
cloze("Complete: The museum ___ (open) in 1902. Today it ___ (visit) by thousands of people.", [["was opened"], ["is visited"]],
      "1902 → simple past passive; today → simple present passive.", exact=True)
cloze("Complete: Paper ___ (make) from wood. It ___ (use) for books and newspapers.", [["is made"], ["is used"]],
      "Allgemeine Tatsachen im Passiv: is + past participle.", exact=True)
cloze("Complete: The match ___ (cancel) because of the rain.", [["was cancelled", "was canceled"]],
      "Britisch cancelled, amerikanisch canceled – beides ist richtig.", exact=True)
cloze("Complete: Mobile phones ___ (not / allow) in our classroom.", [["aren't allowed"]],
      "Verneinung im Passiv: are not (aren't) + allowed.", exact=True)
short("Change into the passive: „They clean the streets every morning.“", ["The streets are cleaned every morning."],
      "Objekt (the streets) wird Subjekt; are + cleaned. „by them“ lässt man weg.", "The streets …")
short("Change into the passive: „Ben broke the vase.“", ["The vase was broken by Ben."],
      "Simple past → was + broken; der Handelnde mit by.")
short("Change into the passive: „Somebody invented the telephone in 1876.“", ["The telephone was invented in 1876."],
      "somebody lässt man weg. Simple past → was invented.")
short("Change into the active: „The window was opened by Lea.“", ["Lea opened the window."],
      "Der Handelnde (Lea) wird wieder Subjekt, das Verb steht im simple past.")
short("Translate: „Das Auto wurde in Deutschland gebaut.“", ["The car was built in Germany.", "The car was made in Germany."],
      "wurde gebaut = was built.")
order("Put the words in the right order.", ["The", "letter", "was", "written", "by", "my", "grandma", "."],
      "Subjekt + was + past participle + by + Handelnder.")
order("Put the words in the right order.", ["Where", "were", "these", "shoes", "made", "?"],
      "Frage im Passiv: Fragewort + were + Subjekt + past participle.")
order("Put the steps in order: How to make a passive sentence from „Mia feeds the cat.“",
      ["Take the object „the cat“ as the new subject.", "Add the right form of be: „is“.", "Add the past participle: „fed“.",
       "Add „by Mia“ if it is important."], "Ergebnis: The cat is fed by Mia.")
mc("Choose the right form: The new sports hall ___ last week.", ["was opened", "is opened", "has been opened", "were opened"], 0,
   "last week → simple past; the hall ist Singular → was.")
mc("Choose the right form: Thousands of trees ___ every year.", ["are cut down", "is cut down", "cut down", "are cutting down by"], 0,
   "trees (Plural) + every year → are cut down.")
spell("Write the past participle of „steal“.", ["stolen"], "steal – stole – stolen.")
spell("Write the past participle of „throw“.", ["thrown"], "throw – threw – thrown.")
mc("What does „Rome wasn't built in a day.“ mean?", ["Große Dinge brauchen Zeit.", "Rom wurde nie gebaut.", "Rom ist an einem Tag entstanden.",
   "Man soll nicht bauen."], 0, "Ein englisches Sprichwort im Passiv: Gut Ding will Weile haben.")
tf("„Shakespeare's plays are still performed today.“ is in the passive.", True, "Richtig: are + performed (past participle).")
gap("Fill in the passive (simple past): The first email ___ (send) in 1971.", ["was sent"], "send – sent – sent. Simple past passive: was sent.")
mc("Choose the right form: Breakfast ___ from 7 to 9 in our hotel.", ["is served", "serves", "is serving", "are served"], 0,
   "Das Frühstück wird serviert: Passiv, Singular → is served.")
free("Describe how chocolate or bread is made. Write four sentences in the passive (first …, then …).",
     "First the cocoa beans are picked. Then they are dried in the sun. After that the beans are roasted. "
     "Finally they are mixed with milk and sugar and the chocolate is sold in shops.",
     ["mindestens vier Sätze im Passiv (is/are + past participle)", "Reihenfolge mit first, then, after that, finally",
      "richtige dritte Formen"])

# ================================================================== conditionals (7/8)
topic("conditionals")
gap("Type I: If it ___ (rain) tomorrow, we will stay at home.", ["rains"],
    "if-Satz Typ I: Im if-Satz steht das simple present, im Hauptsatz will + Grundform.", "Kein will im if-Satz!")
gap("Type I: If you hurry, you ___ (catch) the bus.", ["will catch", "'ll catch"],
    "Typ I: Hauptsatz mit will + Grundform.")
gap("Type I: If Lea ___ (not / study), she will fail the test.", ["doesn't study"],
    "Im if-Satz simple present, auch verneint: doesn't + Grundform.")
gap("Type I: We ___ (not / go) to the beach if the weather is bad.", ["won't go"],
    "Hauptsatz verneint: won't + Grundform.")
gap("Type I: If Ben ___ (find) your phone, he will call you.", ["finds"], "Ben = he → finds (simple present mit -s).")
gap("Type II: If I ___ (have) a lot of money, I would buy a horse.", ["had"],
    "if-Satz Typ II: Im if-Satz steht das simple past, im Hauptsatz would + Grundform.", "simple past im if-Satz")
gap("Type II: If I were you, I ___ (tell) the teacher.", ["would tell", "'d tell"],
    "Ratschlag: If I were you, I would … Typ II: would + Grundform.")
gap("Type II: If we lived by the sea, we ___ (go) swimming every day.", ["would go", "'d go"],
    "Typ II: would + Grundform im Hauptsatz.")
gap("Type II: If Jonas ___ (know) the answer, he would tell us.", ["knew"],
    "know – knew. Im if-Satz Typ II steht das simple past.")
gap("Type II: If I ___ (be) a bird, I would fly around the world.", ["were", "was"],
    "Im if-Satz Typ II heißt es oft „If I were …“. „If I was …“ ist in der Alltagssprache auch möglich.")
gap("Type II: What would you do if you ___ (win) a million euros?", ["won"], "win – won. Typ II: simple past im if-Satz.")
gap("Type II: Mia ___ (not / be) so tired if she went to bed earlier.", ["wouldn't be"],
    "Hauptsatz verneint: wouldn't + Grundform.")
mc("Choose the right form: If you heat ice, it ___.", ["melts", "melted", "would melted", "is melt"], 0,
   "Bei allgemeinen Tatsachen (immer so) steht in beiden Satzteilen das simple present.")
mc("Choose the right form: If I ___ time tomorrow, I'll help you.", ["have", "will have", "had", "would have"], 0,
   "Typ I: Im if-Satz kein will, sondern simple present.")
mc("Choose the right form: If I had wings, I ___ to school.", ["would fly", "will fly", "fly", "flew"], 0,
   "Unmögliche Situation (Flügel) → Typ II: would + Grundform.")
mc("Which sentence is correct?", ["If it snows, we'll build a snowman.", "If it will snow, we build a snowman.",
   "If it snowed, we'll build a snowman.", "If it snows, we would built a snowman."], 0,
   "Typ I: if + simple present, will + Grundform.")
mc("Which sentence is correct?", ["If I were taller, I would play basketball.", "If I would be taller, I would play basketball.",
   "If I am taller, I would play basketball.", "If I were taller, I will play basketball."], 0,
   "Typ II: if + simple past (were), would + Grundform. Kein would im if-Satz.")
mc("What does Type II express?", ["etwas Unwahrscheinliches oder Ausgedachtes", "etwas, das sicher passieren wird",
   "etwas, das gestern passiert ist", "einen Fahrplan"], 0,
   "Typ II: Wenn ich … hätte/wäre, würde ich … (Gegenwart, unwahrscheinlich oder unmöglich).")
mc("What does Type I express?", ["etwas, das gut möglich ist", "etwas völlig Unmögliches", "etwas Vergangenes", "eine Gewohnheit in der Vergangenheit"],
   0, "Typ I: Wenn …, dann wird … (realistische Bedingung).")
mc("Choose the right form: If you ___ your homework, you can watch TV.", ["finish", "will finish", "would finish", "finished will"], 0,
   "Typ I: simple present im if-Satz. Im Hauptsatz kann auch can oder ein Imperativ stehen.")
mc("Choose the right form: If I were you, I ___ that jacket. It's too expensive.", ["wouldn't buy", "won't buy", "don't buy",
   "didn't buy"], 0, "Ratschlag mit If I were you: wouldn't + Grundform.")
mc("Choose the right form: Ben ___ happy if his team wins.", ["will be", "would be", "is being", "were"], 0,
   "Typ I (wins im if-Satz): Hauptsatz mit will.")
mc("Choose the right translation: „Wenn ich Zeit hätte, würde ich mitkommen.“", ["If I had time, I would come with you.",
   "If I have time, I will come with you.", "If I would have time, I would come with you.", "When I had time, I came with you."], 0,
   "hätte/würde → Typ II. Im if-Satz steht kein would.")
mc("Where do you put a comma?", ["If it rains, we stay inside.", "We stay inside, if it rains.", "If, it rains we stay inside.",
   "If it rains we, stay inside."], 0, "Steht der if-Satz vorne, setzt man ein Komma. Steht er hinten, meist nicht.")
multi("Which sentences are correct Type I sentences?", ["If you call me, I'll come.", "If she is late, we will wait.",
      "If you will call me, I come.", "If we leave now, we won't miss the train.", "If he will come, I'm happy."], [0, 1, 3],
      "Im if-Satz Typ I steht nie will.")
multi("Which sentences are correct Type II sentences?", ["If I knew his address, I would visit him.",
      "If we had a car, we would drive to the coast.", "If I would know it, I would tell you.", "If she were here, she'd help us.",
      "If I had a dog, I will walk it."], [0, 1, 3], "Typ II: if + simple past, Hauptsatz mit would. Kein would im if-Satz.")
match("Match the halves (Type I).", [["If you eat too much,", "you'll feel sick."], ["If it's sunny,", "we'll have a picnic."],
      ["If you don't hurry,", "you'll be late."], ["If Lea calls,", "tell her I'm out."]],
      "Im Hauptsatz kann will oder ein Imperativ stehen.")
match("Match the halves (Type II).", [["If I lived in London,", "I would visit the museums."], ["If I could fly,", "I wouldn't need a bike."],
      ["If we had more time,", "we would play another game."], ["If she spoke French,", "she would work in Paris."]],
      "Typ II: Ausgedachte Situationen in der Gegenwart.")
match("Match the type and the form.", [["Type I", "if + simple present, will + infinitive"],
      ["Type II", "if + simple past, would + infinitive"], ["general fact", "if + simple present, simple present"]],
      "Merke: Im if-Satz stehen weder will noch would.")
tf("In a Type I sentence, „will“ goes into the if-clause.", False, "Falsch. will steht im Hauptsatz, nicht im if-Satz.")
tf("„If I were rich, I would travel a lot.“ is a Type II sentence.", True, "Richtig: were (simple past) + would travel.")
tf("You can start a conditional sentence with the main clause: „I'll help you if I have time.“", True,
   "Richtig. Dann steht meist kein Komma.")
tf("„If I would have a cat, I would call it Max.“ is correct.", False, "Falsch. Kein would im if-Satz: If I had a cat, I would …")
cloze("Complete (Type I): If you ___ (not / water) the plants, they ___ (die).", [["don't water"], ["will die", "'ll die"]],
      "Typ I: if + simple present, will + Grundform.", exact=True)
cloze("Complete (Type II): If I ___ (can) choose, I ___ (live) in Canada.", [["could"], ["would live", "'d live"]],
      "can im simple past = could. Typ II: would + Grundform.", exact=True)
cloze("Complete (Type II): If my parents ___ (let) me, I ___ (get) a dog.", [["let"], ["would get", "'d get"]],
      "let – let – let: Die Form bleibt gleich.", exact=True)
short("Translate (Type I): „Wenn es morgen regnet, gehen wir ins Kino.“", ["If it rains tomorrow, we will go to the cinema.",
      "If it rains tomorrow, we'll go to the cinema.", "If it rains tomorrow, we will go to the movies.",
      "If it rains tomorrow, we'll go to the movies.", "If it rains tomorrow, we go to the cinema."],
      "Das deutsche Präsens im Hauptsatz wird im Englischen meist zu will.")
short("Translate (Type II): „Wenn ich du wäre, würde ich das nicht tun.“", ["If I were you, I wouldn't do that.",
      "If I were you, I wouldn't do it.", "If I was you, I wouldn't do that.", "If I was you, I wouldn't do it.",
      "If I were you, I would not do that.", "If I were you, I'd not do that."], "Ratschlag: If I were you, I wouldn't …")
short("Make a Type II sentence: „I don't have a bike. I can't ride to school.“ (If I …)", ["If I had a bike, I could ride to school.",
      "If I had a bike, I would ride to school.", "If I had a bike, I'd ride to school."],
      "Die Wirklichkeit ist anders, also Typ II: If I had …, I could/would …")
order("Put the words in the right order.", ["If", "you", "help", "me", ",", "I'll", "help", "you", "."],
      "Typ I: if-Satz vorne, dann Komma, dann Hauptsatz mit will.")
order("Put the words in the right order.", ["What", "would", "you", "do", "if", "you", "were", "invisible", "?"],
      "Frage im Typ II: What would you do if …?")
order("Put the parts in the right order.", ["If I had more pocket money,", "I would save it", "and buy a new phone."],
      "Erst die Bedingung, dann die Folge.")
mc("Choose the right form: Unless you hurry, you ___ the bus.", ["will miss", "would miss", "miss will", "missed"], 0,
   "unless = if not (wenn nicht). Es ist ein Satz vom Typ I.")
mc("What does „unless“ mean?", ["wenn nicht / es sei denn", "weil", "obwohl", "nachdem"], 0,
   "Unless you study, you won't pass. = If you don't study, you won't pass.")
spell("Write the simple past of „can“ (used in Type II).", ["could"], "can – could: If I could fly …")
tf("„If I had time, I will help you.“ is correct.", False, "Falsch. Typ II braucht im Hauptsatz would: I would help you.")
mc("Choose the right form: If Mia ___ the bus, she'll take a taxi.", ["misses", "will miss", "would miss", "missed"], 0,
   "Typ I: Im if-Satz steht das simple present (she misses).")
gap("Type I: If we ___ (leave) now, we'll be on time.", ["leave"], "Typ I: if + simple present. we → leave (ohne -s).")
free("What would you do if you were the head of your school for one day? Write three sentences (Type II).",
     "If I were the head of our school, I would start lessons at nine o'clock. I would give everybody a free ice cream. "
     "If I had more money for the school, I would build a swimming pool.",
     ["drei Sätze mit if + simple past und would + Grundform", "kein would im if-Satz", "sinnvolle Ideen"])

# ================================================================== relative (7/8)
topic("relative")
mc("Choose the right relative pronoun: The girl ___ lives next door is called Lea.", ["who", "which", "whose", "where"], 0,
   "who steht für Personen.", "Person oder Sache?")
mc("Choose the right relative pronoun: The book ___ I'm reading is very exciting.", ["which", "who", "whose", "where"], 0,
   "which steht für Sachen und Tiere.")
mc("Choose the right relative pronoun: That's the boy ___ dog bit me.", ["whose", "who", "which", "who's"], 0,
   "whose = dessen/deren: Es geht um Besitz (sein Hund).")
mc("Choose the right relative pronoun: This is the café ___ we met for the first time.", ["where", "which", "who", "whose"], 0,
   "where steht für Orte: der Ort, wo wir uns trafen.")
mc("Choose the right relative pronoun: I'll never forget the day ___ I got my first bike.", ["when", "where", "who", "whose"], 0,
   "when steht für Zeitangaben: der Tag, an dem …")
mc("Which relative pronoun can be used for people AND things?", ["that", "who", "which", "whose"], 0,
   "that ist für Personen und Sachen möglich (in notwendigen Relativsätzen).")
mc("In which sentence can you leave out the relative pronoun?", ["The film that we saw was great.",
   "The man who lives here is a doctor.", "The bus which goes to the station is late.", "The girl who called you is my sister."], 0,
   "Das Relativpronomen kann wegfallen, wenn es Objekt ist (we saw the film). Dann folgt direkt ein Subjekt (we). Satz ohne Pronomen: The film we saw was great.",
   "Folgt direkt ein neues Subjekt?")
mc("Choose the right sentence.", ["My uncle, who lives in Dublin, is a teacher.", "My uncle, that lives in Dublin, is a teacher.",
   "My uncle which lives in Dublin is a teacher.", "My uncle, whose lives in Dublin, is a teacher."], 0,
   "Zusätzliche Informationen in Kommas (non-defining): who/which, nie that.")
mc("What is a „contact clause“?", ["ein Relativsatz ohne Relativpronomen", "ein Satz mit Komma", "ein Fragesatz", "ein Satz im Passiv"], 0,
   "Beispiel: The cake (that) Mia made was delicious. Ohne that ist es ein contact clause.")
mc("Choose the right relative pronoun: Elephants are animals ___ never forget.", ["which", "who", "whose", "where"], 0,
   "Für Tiere nimmt man normalerweise which (oder that).")
mc("Choose the right relative pronoun: Do you know someone ___ can fix my laptop?", ["who", "which", "where", "whose"], 0,
   "someone ist eine Person: who.")
mc("Choose the right relative pronoun: The town ___ I was born is very small.", ["where", "which", "who", "when"], 0,
   "Ort + „wo“: where. (Auch möglich: the town which I was born in.)")
gap("Fill in who, which or whose: The teacher ___ helped me was very kind.", ["who", "that"],
    "Person → who (oder that).")
gap("Fill in who, which or whose: The phone ___ I bought last week is already broken.", ["which", "that"],
    "Sache → which (oder that).")
gap("Fill in who, which or whose: Lea is the girl ___ mother is a pilot.", ["whose"], "Besitz: whose mother = deren Mutter.")
gap("Fill in who, which or whose: I have a friend ___ speaks four languages.", ["who", "that"], "Person → who (oder that).")
gap("Fill in who, which or whose: The museum, ___ is in the city centre, is free.", ["which"],
    "Zusatzinfo in Kommas über eine Sache: which (hier kein that).")
gap("Fill in who, which or whose: Ben, ___ sister is in my class, plays the drums.", ["whose"], "Besitz: whose sister.")
gap("Fill in who, which or whose: Mr Smith, ___ is our English teacher, comes from Leeds.", ["who"],
    "Zusatzinfo in Kommas über eine Person: who.")
gap("Fill in where or when: Do you remember the summer ___ we went to Wales?", ["when"], "Zeit → when.")
gap("Fill in where or when: This is the park ___ we play football.", ["where"], "Ort → where.")
tf("You use „who“ for people and „which“ for things.", True, "Richtig. that geht für beide in notwendigen Relativsätzen.")
tf("„whose“ and „who's“ mean the same.", False, "Falsch. whose = dessen/deren; who's = who is oder who has.")
tf("In „The pizza I ordered was cold.“ a relative pronoun is missing, but the sentence is correct.", True,
   "Richtig. Es ist ein contact clause: The pizza (that/which) I ordered … Das Pronomen ist Objekt und darf wegfallen.")
tf("You can leave out „who“ in „The woman who called is my aunt.“", False,
   "Falsch. who ist hier Subjekt (who called). Subjekt-Pronomen darf man nicht weglassen.")
tf("Non-defining relative clauses are put between commas.", True, "Richtig. Sie geben nur Zusatzinformationen.")
multi("In which sentences can you leave out the relative pronoun?", ["The song that you like is on the radio.",
      "The boy who you met is my cousin.", "The dog which barks all night is ours.", "The girl who won the race is twelve.",
      "The presents which we got were great."], [0, 1, 4],
      "Wenn nach dem Pronomen ein neues Subjekt kommt (you, we), ist das Pronomen Objekt und kann wegfallen.")
multi("Which relative pronouns can you use for things?", ["which", "that", "who", "whom"], [0, 1],
      "who und whom stehen für Personen.")
match("Match the relative pronouns with their use.", [["who", "Personen"], ["which", "Sachen und Tiere"], ["whose", "Besitz"],
      ["where", "Orte"], ["when", "Zeitpunkte"]], "Diese Wörter leiten Relativsätze ein.")
match("Match the beginnings and the ends.", [["A baker is a person", "who makes bread."], ["A fridge is a machine", "which keeps food cold."],
      ["A library is a place", "where you can borrow books."], ["An orphan is a child", "whose parents are dead."]],
      "So kann man Wörter auf Englisch erklären (definitions).")
cloze("Complete with who, which or whose: The girl ___ is sitting next to me is Mia. Her bag, ___ is red, is new.",
      [["who", "that"], ["which"]], "Person → who; Zusatzinfo über eine Sache in Kommas → which.", exact=True)
cloze("Complete: I know a boy ___ father works at the zoo, and a girl ___ wants to be a vet.", [["whose"], ["who", "that"]],
      "Besitz → whose; Person als Subjekt → who.", exact=True)
short("Join the sentences with who: „I have a cousin. She lives in New York.“", ["I have a cousin who lives in New York.",
      "I have a cousin that lives in New York."], "She wird durch who ersetzt.", "She → who")
short("Join the sentences with which: „This is the bike. I got it for my birthday.“", ["This is the bike which I got for my birthday.",
      "This is the bike that I got for my birthday.", "This is the bike I got for my birthday."],
      "it wird durch which ersetzt und fällt im Relativsatz weg.")
short("Join the sentences with whose: „That's the man. His car was stolen.“", ["That's the man whose car was stolen.",
      "That is the man whose car was stolen."], "His wird zu whose.")
short("Explain the word in English with a relative clause: „A dentist is a person …“", ["A dentist is a person who looks after your teeth.",
      "who looks after your teeth", "who looks after people's teeth", "who repairs teeth", "who checks your teeth",
      "who takes care of your teeth", "who helps people with their teeth"],
      "Mit who-Sätzen kann man Berufe erklären, wenn ein Wort fehlt.")
order("Put the words in the right order.", ["The", "boy", "who", "won", "the", "prize", "is", "my", "friend", "."],
      "Der Relativsatz steht direkt hinter dem Nomen, das er erklärt.")
order("Put the words in the right order.", ["This", "is", "the", "house", "where", "I", "grew", "up", "."],
      "where + Subjekt + Verb.")
order("Put the words in the right order.", ["The", "cake", "Mia", "made", "was", "delicious", "."],
      "contact clause: The cake (that) Mia made …")
short("Translate: „Das ist der Junge, der mir geholfen hat.“", ["That's the boy who helped me.", "That is the boy who helped me.",
      "That's the boy that helped me.", "This is the boy who helped me.", "This is the boy that helped me."],
      "der (Person) = who. Kein Komma im Englischen bei notwendigen Relativsätzen!")
mc("Where do you need commas?", ["London, which is the capital of the UK, is very big.", "The book, which I read, was good.",
   "People, who smoke, live shorter.", "The girl, who you saw, is my sister."], 0,
   "Nur wenn der Relativsatz eine Zusatzinfo ist, setzt man Kommas. London ist schon eindeutig.")
mc("Choose the right form: Australia is a country ___ kangaroos live in the wild.", ["where", "which", "who", "whose"], 0,
   "Ort, an dem etwas passiert: where.")
mc("Choose the right form: The man ___ we saw in the shop was a famous actor.", ["– (no pronoun) or who", "whose", "which", "where"], 0,
   "Objekt-Pronomen (we saw him) kann wegfallen. Möglich: The man (who/that) we saw …")
tf("„The house which we live in is old.“ is correct.", True,
   "Richtig. Auch möglich: The house where we live is old. / The house we live in is old.")
spell("Write the relative pronoun for possession (dessen/deren).", ["whose"], "whose: The boy whose dog …")
free("Describe three people or things in your life with relative clauses (who, which, whose, where).",
     "My best friend is a girl who loves horses. Our town has a park where we often play basketball. "
     "I have a neighbour whose cat always sleeps on our car. My favourite book is one which my grandma gave me.",
     ["mindestens drei Relativsätze", "richtige Pronomen für Personen, Sachen, Orte und Besitz", "vollständige Sätze"])
mc("Choose the right relative pronoun: Is this the jacket ___ you lost at school?", ["which", "who", "whose", "where"], 0,
   "jacket ist eine Sache: which (oder that, oder ganz ohne Pronomen).")
gap("Fill in who, which or whose: The scientist ___ invented the World Wide Web is British.", ["who", "that"],
    "Person als Subjekt des Relativsatzes: who (oder that).")
gap("Fill in where or when: 1989 was the year ___ the Berlin Wall came down.", ["when"], "Zeitangabe (the year) → when.")
short("Join the sentences with which: „I've got a new bike. It is red and black.“", ["I've got a new bike which is red and black.",
      "I have got a new bike which is red and black.", "I've got a new bike that is red and black.",
      "I have got a new bike that is red and black.", "I've got a new bike, which is red and black."],
      "Das Pronomen it wird durch which ersetzt.")
match("Match the words and their explanations.", [["A pilot is a person", "who flies planes."], ["A kettle is a thing", "which boils water."],
      ["A stadium is a place", "where people watch sport."], ["A widow is a woman", "whose husband has died."]],
      "Mit Relativsätzen kann man Wörter auf Englisch umschreiben, wenn einem das Wort fehlt.")
tf("„This is the girl which won the race.“ is correct.", False, "Falsch. Für Personen nimmt man who (oder that): the girl who won …")

# ================================================================== reported (7/8)
topic("reported")
mc("Mia says: „I like pizza.“ → Mia says that she ___ pizza.", ["likes", "liked", "like", "has liked"], 0,
   "Steht das Einleitungsverb im Präsens (says), ändert sich die Zeitform nicht. Nur das Pronomen ändert sich: I → she.",
   "says oder said?")
mc("Ben said: „I am tired.“ → Ben said that he ___ tired.", ["was", "is", "were", "has been"], 0,
   "Nach said gilt der backshift: am/is → was.", "backshift: eine Zeitstufe zurück")
mc("Lea said: „I live in Erfurt.“ → Lea said that she ___ in Erfurt.", ["lived", "lives", "had live", "is living"], 0,
   "simple present → simple past: live → lived.")
mc("Jonas said: „We are playing chess.“ → Jonas said that they ___ chess.", ["were playing", "are playing", "played", "have played"], 0,
   "present progressive → past progressive: are playing → were playing.")
mc("Mia said: „I will call you.“ → Mia said that she ___ call me.", ["would", "will", "can", "shall"], 0,
   "will → would.")
mc("Ben said: „I can swim.“ → Ben said that he ___ swim.", ["could", "can", "would can", "may"], 0, "can → could.")
mc("Lea said: „I have finished my project.“ → Lea said that she ___ her project.", ["had finished", "has finished",
   "finished", "was finished"], 0, "present perfect → past perfect: have finished → had finished.")
mc("Jonas said: „I saw a fox.“ → Jonas said that he ___ a fox.", ["had seen", "has seen", "sees", "was see"], 0,
   "simple past → past perfect: saw → had seen.")
mc("Which word often changes in reported speech? „I'll do it tomorrow,“ he said.", ["tomorrow → the next day",
   "tomorrow → yesterday", "tomorrow → today", "tomorrow → last day"], 0,
   "Zeitangaben ändern sich: tomorrow → the next day / the following day.")
mc("What does „here“ often become in reported speech?", ["there", "where", "near", "this"], 0,
   "Der Ort hat sich oft geändert: here → there.")
mc("What does „now“ often become in reported speech?", ["then", "never", "soon", "ago"], 0, "now → then (at that time).")
mc("What does „yesterday“ become in reported speech after said?", ["the day before", "the next day", "today", "tomorrow"], 0,
   "yesterday → the day before / the previous day.")
mc("Choose the right reported question: Ben asked me: „Where do you live?“", ["Ben asked me where I lived.",
   "Ben asked me where did I live.", "Ben asked me where do you live.", "Ben asked me where I live?"], 0,
   "In indirekten Fragen steht die Wortstellung eines Aussagesatzes (Subjekt vor Verb), kein do/did und kein Fragezeichen.")
mc("Choose the right reported question: Mia asked: „Do you like music?“", ["Mia asked if I liked music.",
   "Mia asked do I like music.", "Mia asked that I liked music.", "Mia asked did I like music."], 0,
   "Ja/Nein-Fragen berichtet man mit if oder whether.")
mc("Choose the right reported command: The teacher said: „Open your books.“", ["The teacher told us to open our books.",
   "The teacher told us open our books.", "The teacher said us to open our books.", "The teacher told that we open our books."], 0,
   "Aufforderungen: tell somebody to + Grundform.")
mc("Choose the right reported command: Mum said: „Don't be late!“", ["Mum told me not to be late.", "Mum told me don't be late.",
   "Mum told me to not late.", "Mum said me not to be late."], 0, "Verneinte Aufforderung: tell somebody not to + Grundform.")
mc("Which verb needs an object (a person) directly after it?", ["tell", "say", "explain", "answer that"], 0,
   "tell somebody something: He told me … Bei say steht keine Person direkt dahinter: He said that …")
mc("Choose the right form: Lea ___ me that she was ill.", ["told", "said", "says", "spoke"], 0, "tell + Person: Lea told me …")
mc("Choose the right form: Lea ___ that she was ill.", ["said", "told", "tell", "talked"], 0, "say + that-Satz ohne Person: Lea said that …")
mc("Ben said: „My sister is in Spain.“ → Ben said that ___ sister was in Spain.", ["his", "my", "her", "your"], 0,
   "Die Pronomen ändern sich aus Sicht des Berichtenden: my → his.")
gap("Report: Mia said: „I am hungry.“ → Mia said that she ___ hungry.", ["was"], "am → was (backshift).")
gap("Report: Ben said: „I don't like tea.“ → Ben said that he ___ like tea.", ["didn't"], "don't → didn't.")
gap("Report: Lea said: „I'm reading a book.“ → Lea said that she ___ a book.", ["was reading"], "am reading → was reading.")
gap("Report: Jonas said: „I will help you.“ → Jonas said that he ___ help me.", ["would"], "will → would.")
gap("Report: Mia said: „I have lost my key.“ → Mia said that she ___ her key.", ["had lost"], "have lost → had lost.")
gap("Report: Ben said: „I bought a new game.“ → Ben said that he ___ a new game.", ["had bought"], "bought → had bought.")
gap("Report: The girls said: „We can't come.“ → The girls said that they ___ come.", ["couldn't"], "can't → couldn't.")
gap("Report: Lea said: „I must go.“ → Lea said that she ___ go.", ["had to", "must"],
    "must wird oft zu had to. Es darf aber auch must bleiben.")
cloze("Report the question: „Are you ready?“ → She asked me ___ I ___ ready.", [["if", "whether"], ["was"]],
      "Ja/Nein-Frage: if/whether + Aussagesatz mit backshift (are → was).", exact=True)
cloze("Report the question: „What are you doing?“ → He asked me what I ___ ___.", [["was"], ["doing"]],
      "Fragewort + Subjekt + Verb: what I was doing.", exact=True)
cloze("Report the question: „Where did you buy it?“ → She asked me where I ___ ___ it.", [["had"], ["bought"]],
      "did buy → had bought. Kein did in der indirekten Frage.", exact=True)
cloze("Report the command: „Sit down, please.“ → The teacher asked us ___ ___ down.", [["to"], ["sit"]],
      "ask/tell somebody to + Grundform.", exact=True)
cloze("Report the command: „Don't touch the dog!“ → He told me ___ ___ ___ the dog.", [["not"], ["to"], ["touch"]],
      "Verneinung: not to + Grundform.", exact=True)
short("Report: Ben said: „I am happy.“ (Ben said that …)", ["Ben said that he was happy.", "Ben said he was happy."],
      "am → was; I → he. that kann man weglassen.")
short("Report: Mia said: „I like horses.“ (Mia said that …)", ["Mia said that she liked horses.", "Mia said she liked horses."],
      "like → liked, I → she.")
short("Report the question: Lea asked: „Where is the station?“ (Lea asked …)", ["Lea asked where the station was.",
      "Lea asked me where the station was.", "Lea asked us where the station was."],
      "Indirekte Frage: Fragewort + Subjekt + Verb, backshift: is → was. Kein Fragezeichen.")
short("Report the question: Jonas asked: „Do you have a pen?“ (Jonas asked me …)", ["Jonas asked me if I had a pen.",
      "Jonas asked me whether I had a pen."], "if/whether + Aussagesatz: if I had a pen.")
short("Report the command: Dad said: „Tidy your room!“ (Dad told me …)", ["Dad told me to tidy my room."],
      "tell + Person + to + Grundform; your → my.")
tf("After „says“ (present) you need a backshift.", False,
   "Falsch. Nur nach einem Einleitungsverb in der Vergangenheit (said, told, asked) verschiebt man die Zeitform.")
tf("In reported questions you don't use a question mark.", True, "Richtig: She asked where I lived.")
tf("„He said me that he was ill.“ is correct.", False, "Falsch. Richtig: He told me that … oder He said that …")
tf("„if“ and „whether“ can both introduce a reported yes/no question.", True, "Richtig: She asked if/whether I was ready.")
tf("„could“, „would“ and „should“ stay the same in reported speech.", True,
   "Richtig. Diese Modalverben haben keine weitere Vergangenheitsform. Sie bleiben gleich.")
multi("Which verbs can introduce reported speech?", ["say", "tell", "ask", "explain", "eat"], [0, 1, 2, 3],
      "say, tell, ask, explain, answer, reply … leiten indirekte Rede ein.")
multi("Which reported questions are correct?", ["She asked where I lived.", "He asked if I was hungry.",
      "They asked what did I want.", "She asked me how old I was.", "He asked me where is the toilet."], [0, 1, 3],
      "In indirekten Fragen kein did und Subjekt vor dem Verb: what I wanted, where the toilet was.")
match("Match direct and reported speech (backshift).", [["am / is", "was"], ["will", "would"], ["can", "could"],
      ["have done", "had done"], ["saw", "had seen"]],
      "Jede Zeitform geht eine Stufe zurück. simple past und present perfect werden beide zum past perfect.")
match("Match the time expressions.", [["today", "that day"], ["tomorrow", "the next day"], ["yesterday", "the day before"],
      ["now", "then"], ["next week", "the following week"]], "Zeitangaben passen sich an die neue Zeit an.")
order("Put the words in the right order.", ["She", "asked", "me", "where", "I", "lived", "."],
      "Indirekte Frage: Fragewort + Subjekt + Verb.")
order("Put the words in the right order.", ["He", "told", "us", "not", "to", "run", "."],
      "tell + Person + not to + Grundform.")
order("Put the words in the right order.", ["Mia", "said", "that", "she", "had", "seen", "the", "film", "."],
      "say + that + Subjekt + had + past participle.")
mc("What is reported speech in German?", ["indirekte Rede", "wörtliche Rede", "Passiv", "Zukunft"], 0,
   "direct speech = wörtliche Rede, reported speech = indirekte Rede.")
free("Your friend told you about her holiday: „I am in London. The weather is great. I visited the Tower yesterday. I will send you a postcard.“ Report what she said (four sentences).",
     "She said that she was in London. She said that the weather was great. She told me that she had visited the Tower the day before. "
     "She said that she would send me a postcard.",
     ["backshift: am → was, is → was, visited → had visited, will → would", "Pronomen angepasst (I → she)",
      "yesterday → the day before"])

# ================================================================== adverbs (7/8)
topic("adverbs")
for adj, adv, note in [("quick", "quickly", "Meist hängt man einfach -ly an."),
                       ("careful", "carefully", "careful + ly = carefully (zwei l)."),
                       ("happy", "happily", "Konsonant + y → -ily: happy – happily."),
                       ("easy", "easily", "easy – easily: y wird zu i."),
                       ("terrible", "terribly", "Adjektive auf -le: e fällt weg, -ly: terrible – terribly."),
                       ("gentle", "gently", "gentle – gently: -le wird zu -ly."),
                       ("good", "well", "good ist unregelmäßig: Das Adverb heißt well."),
                       ("fast", "fast", "fast bleibt gleich: a fast car – he drives fast."),
                       ("hard", "hard", "hard bleibt gleich: a hard job – she works hard. hardly heißt etwas anderes (kaum)!"),
                       ("angry", "angrily", "angry – angrily: y wird zu i."),
                       ("loud", "loudly", "loud – loudly."),
                       ("polite", "politely", "polite – politely: Das e bleibt hier stehen."),
                       ("terrific", "terrifically", "Adjektive auf -ic bekommen -ally: terrific – terrifically.")]:
    spell(f"Write the adverb of „{adj}“.", [adv], note)
mc("Choose the right word: Lea is a ___ runner.", ["fast", "fastly", "faster than", "fasting"], 0,
   "Vor einem Nomen (runner) steht ein Adjektiv. fastly gibt es nicht.")
mc("Choose the right word: Ben speaks English very ___.", ["well", "good", "goodly", "best"], 0,
   "Das Verb (speaks) wird näher beschrieben: Adverb. good → well.", "Beschreibt das Wort ein Verb?")
mc("Choose the right word: Mia is a ___ singer.", ["good", "well", "goodly", "wells"], 0, "Ein Nomen (singer) beschreibt man mit einem Adjektiv: good.")
mc("Choose the right word: Please drive ___. The road is icy.", ["carefully", "careful", "carefull", "care"], 0,
   "Wie soll man fahren? Adverb: carefully.")
mc("Choose the right word: The soup tastes ___.", ["delicious", "deliciously", "delicious-ly", "deliciousness"], 0,
   "Nach taste, look, smell, sound, feel steht ein Adjektiv. Es beschreibt die Suppe, nicht das Schmecken.",
   "Sinnesverben wie look, smell, taste")
mc("Choose the right word: You look ___ today. Are you OK?", ["tired", "tiredly", "tiring", "tiredness"], 0,
   "look (aussehen) + Adjektiv: You look tired.")
mc("Choose the right word: The dog looked ___ at the cat.", ["angrily", "angry", "angrier", "anger"], 0,
   "look at = ansehen (eine Handlung). Wie sah er sie an? Adverb: angrily.")
mc("Choose the right word: I can ___ hear you. Please speak up.", ["hardly", "hard", "hardy", "harder"], 0,
   "hardly = kaum. hard = hart/fest.")
mc("Choose the right word: Jonas works very ___ for his exams.", ["hard", "hardly", "hardful", "hardily"], 0,
   "hard bleibt als Adverb gleich: work hard = fleißig arbeiten.")
mc("Choose the right word: The music is ___ loud.", ["extremely", "extreme", "extremly", "extremes"], 0,
   "Adverbien können auch ein Adjektiv näher bestimmen: extremely loud. Schreibung: extreme + ly.")
mc("Choose the right word: Ben was ___ late for school.", ["late", "lately", "lates", "lateful"], 0,
   "late ist auch als Adverb late. lately heißt „in letzter Zeit“.")
mc("What does „lately“ mean?", ["in letzter Zeit", "spät", "später", "langsam"], 0, "lately = recently = in letzter Zeit.")
mc("Choose the comparative of the adverb: Lea runs ___ than her brother.", ["faster", "more fast", "more faster", "fastlier"], 0,
   "Kurze Adverbien wie fast, hard, late: -er.")
mc("Choose the comparative of the adverb: Please speak ___.", ["more slowly", "slowlier", "more slow", "slowerly"], 0,
   "Adverbien auf -ly steigert man mit more und most: more slowly.")
mc("Choose the right form: Mia sings ___ of all the girls in the choir.", ["best", "goodest", "the well", "most well"], 0,
   "well – better – best.")
mc("Choose the right word: The children played ___ in the garden.", ["happily", "happy", "happyly", "happiness"], 0,
   "Wie spielten sie? Adverb: happily.")
mc("Which word is an adverb?", ["quietly", "friendly", "lovely", "lonely"], 0,
   "friendly, lovely und lonely enden auf -ly, sind aber Adjektive. Das Adverb von friendly heißt „in a friendly way“.",
   "Nicht jedes Wort auf -ly ist ein Adverb.")
mc("How do you say „Sie lächelte freundlich.“?", ["She smiled in a friendly way.", "She smiled friendly.", "She smiled friendlily.",
   "She smiled friend."], 0, "friendly ist ein Adjektiv. Als Umschreibung nimmt man: in a friendly way.")
mc("Where does the adverb of manner usually go? „Lea closed the door ___.“", ["after the object: Lea closed the door quietly.",
   "between verb and object: Lea closed quietly the door.", "before the subject: Quietly Lea the door closed.",
   "after the subject only: Lea quietly the door closed."], 0,
   "Adverbien der Art und Weise stehen meist am Ende, hinter dem Objekt. Nie zwischen Verb und Objekt!")
multi("Which sentences are correct?", ["She plays the piano beautifully.", "He is a careful driver.", "They talked quiet.",
      "The cake smells good.", "He did his homework good."], [0, 1, 3],
      "talked quietly (Adverb zum Verb). He did his homework well. smells good: Sinnesverb + Adjektiv.")
multi("Which words are adjectives, although they end in -ly?", ["friendly", "lovely", "ugly", "slowly", "badly"], [0, 1, 2],
      "slowly und badly sind Adverbien. friendly, lovely und ugly sind Adjektive.")
match("Match adjective and adverb.", [["good", "well"], ["fast", "fast"], ["simple", "simply"], ["full", "fully"], ["true", "truly"]],
      "Besonderheiten: good – well; fast bleibt; -le → -ly; full → fully; true → truly (e fällt weg).")
match("Match the words and meanings.", [["hard", "fleißig, hart"], ["hardly", "kaum"], ["late", "spät"], ["lately", "in letzter Zeit"]],
      "hard/hardly und late/lately bedeuten Verschiedenes.")
tf("Adjectives describe nouns, adverbs of manner describe verbs.", True, "Richtig: a quick runner (Adjektiv) – he runs quickly (Adverb).")
tf("„He drives very good.“ is correct.", False, "Falsch. Das Adverb von good ist well: He drives very well.")
tf("„She looks happy.“ is correct.", True, "Richtig. look (aussehen) + Adjektiv.")
tf("„hardly“ is the adverb of „hard“ and means „fleißig“.", False, "Falsch. hardly heißt kaum. Fleißig arbeiten: work hard.")
tf("The adverb of „fast“ is „fastly“.", False, "Falsch. fast bleibt fast.")
cloze("Adjective or adverb? Ben is ___ (quiet). He always speaks ___ (quiet).", [["quiet"], ["quietly"]],
      "Nach be steht ein Adjektiv (Ben is quiet). Zum Verb speaks gehört das Adverb quietly.", exact=True)
gap("Adjective or adverb? The test was ___ (easy).", ["easy"], "Nach was (be) steht ein Adjektiv.")
gap("Adjective or adverb? We won the match ___ (easy).", ["easily"], "Wie gewannen wir? Adverb: easily.")
gap("Adjective or adverb? The baby is sleeping ___ (peaceful).", ["peacefully"], "Wie schläft das Baby? peacefully.")
gap("Adjective or adverb? That sounds ___ (great)!", ["great"], "sound + Adjektiv: That sounds great.")
gap("Adjective or adverb? Mia answered the question ___ (correct).", ["correctly"], "Wie antwortete sie? correctly.")
gap("Adjective or adverb? I feel ___ (bad) about it.", ["bad"], "feel + Adjektiv: I feel bad.")
gap("Adjective or adverb? The team played ___ (bad) yesterday.", ["badly"], "Wie spielte das Team? badly.")
cloze("Complete: Jonas is a ___ (slow) reader. He reads very ___ (slow).", [["slow"], ["slowly"]],
      "Erst Adjektiv vor dem Nomen, dann Adverb zum Verb.", exact=True)
cloze("Complete: Lea is a ___ (good) swimmer. She swims ___ (good).", [["good"], ["well"]], "good (Adjektiv) – well (Adverb).", exact=True)
cloze("Complete: It was ___ (terrible) cold, so we walked ___ (quick).", [["terribly"], ["quickly"]],
      "terribly bestimmt das Adjektiv cold näher; quickly das Verb walked.", exact=True)
short("Translate: „Er fährt vorsichtig.“", ["He drives carefully."], "fahren (Auto) = drive. vorsichtig (Adverb) = carefully.")
short("Translate: „Sie singt gut.“", ["She sings well."], "gut als Adverb = well.")
short("Make an adverb sentence: „Mia is a beautiful dancer.“ → „Mia dances …“", ["Mia dances beautifully."],
      "Adjektiv + Nomen wird zu Verb + Adverb.")
order("Put the words in the right order.", ["Ben", "opened", "the", "box", "carefully", "."],
      "Adverb der Art und Weise am Satzende, hinter dem Objekt.")
order("Put the words in the right order.", ["She", "speaks", "English", "very", "well", "."],
      "Verb + Objekt + Adverb: speaks English very well.")
order("Put the adverbs in order from slow to fast: How fast do they run?", ["slowly", "quite quickly", "very quickly"],
      "very verstärkt das Adverb noch.")
free("Describe how three people in your family do things. Use adverbs (e.g. My dad cooks well.).",
     "My dad cooks very well. My little sister always talks loudly. My mum drives carefully, but my grandpa drives fast.",
     ["mindestens drei Adverbien der Art und Weise", "richtige Schreibung (-ly, well, fast, hard)", "Adverb hinter Verb/Objekt"])

# ================================================================== modals (7/8)
topic("modals")
mc("Choose the right form: I ___ swim when I was five.", ["could", "can", "am able", "must"], 0,
   "Fähigkeit in der Vergangenheit: could (oder was able to).")
mc("Choose the right form: Next year I ___ drive a moped.", ["will be able to", "can will", "could", "am able"], 0,
   "can hat keine Zukunftsform. Ersatzform: will be able to.", "Ersatzform von can")
mc("Choose the right form: We ___ wear a uniform at our school. It's a rule.", ["have to", "can", "needn't", "may"], 0,
   "Eine Pflicht (Regel): have to / must.")
mc("Choose the right form: Yesterday I ___ get up at 5 o'clock.", ["had to", "must", "musted", "have to"], 0,
   "must hat keine Vergangenheitsform. Ersatzform: had to.")
mc("Choose the right form: You ___ use your phone during the test. It's forbidden.", ["mustn't", "don't have to", "needn't", "can"], 0,
   "mustn't = darf nicht (Verbot).", "Verbot oder keine Pflicht?")
mc("Choose the right form: It's Saturday. You ___ get up early.", ["don't have to", "mustn't", "can't", "have to"], 0,
   "don't have to = muss nicht (keine Pflicht). mustn't hieße: darf nicht!")
mc("What does „You mustn't do that.“ mean?", ["Du darfst das nicht tun.", "Du musst das nicht tun.", "Du kannst das tun.",
   "Du solltest das tun."], 0, "mustn't = darf nicht. Achtung, typischer Fehler!")
mc("What does „You needn't do that.“ mean?", ["Du brauchst das nicht zu tun.", "Du darfst das nicht tun.", "Du musst das tun.",
   "Du wirst das tun."], 0, "needn't = don't have to = muss nicht / braucht nicht.")
mc("Choose the right form: ___ I open the window? – Yes, of course.", ["May", "Must", "Need", "Have"], 0,
   "Um Erlaubnis bitten: May I …? / Can I …?")
mc("Choose the right form: We ___ to stay up late last Saturday. Mum said yes.", ["were allowed", "may", "could allowed", "had"], 0,
   "may hat keine Vergangenheitsform. Ersatzform: be allowed to → were allowed to.")
mc("Choose the right form: You look ill. You ___ see a doctor.", ["should", "mustn't", "needn't", "can't"], 0,
   "Ratschlag: should = solltest.")
mc("Choose the right form: Ben ___ come to the party because he was ill.", ["couldn't", "can't", "mustn't", "needn't"], 0,
   "Vergangenheit + nicht können: couldn't (oder wasn't able to).")
mc("Which is the substitute form of „must“?", ["have to", "be able to", "be allowed to", "should"], 0,
   "must → have to, can → be able to, may → be allowed to.")
mc("Which is the substitute form of „can“?", ["be able to", "have to", "need to", "be allowed to must"], 0,
   "can (Fähigkeit) → be able to.")
mc("Which is the substitute form of „may“ (permission)?", ["be allowed to", "be able to", "have to", "must to"], 0,
   "may (Erlaubnis) → be allowed to.")
mc("Choose the right form: ___ you help me, please?", ["Could", "Must", "Need", "Have"], 0,
   "Höfliche Bitte: Could you …? (oder Can you …?)")
mc("Choose the right form: Mia ___ finish her homework before she can go out.", ["has to", "have to", "must to", "has"], 0,
   "he/she/it → has to.")
mc("Choose the right form: ___ we wear trainers in PE?", ["Do – have to", "Have – to", "Must – to", "Does – have to"], 0,
   "Fragen mit have to bildet man mit do/does: Do we have to …?")
mc("Which sentence is correct?", ["She can play the piano.", "She cans play the piano.", "She can plays the piano.",
   "She can to play the piano."], 0, "Modalverben: kein -s, danach Grundform ohne to.")
mc("Which sentence is correct?", ["I will have to work.", "I will must work.", "I must will work.", "I will musting work."], 0,
   "Zwei Modalverben gehen nicht zusammen. Zukunft von must: will have to.")
multi("Which sentences express an obligation (Pflicht)?", ["You must be quiet.", "We have to go now.", "You should eat more fruit.",
      "Can I go out?", "She had to wait."], [0, 1, 4],
      "must und have to (auch had to) drücken Pflicht aus. should ist ein Rat, can eine Bitte.")
multi("Which forms mean „nicht müssen / nicht brauchen“?", ["don't have to", "needn't", "mustn't", "can't"], [0, 1],
      "mustn't = nicht dürfen, can't = nicht können.")
match("Match the modal verb and its meaning.", [["can", "können"], ["must", "müssen"], ["mustn't", "nicht dürfen"],
      ["needn't", "nicht brauchen"], ["should", "sollten"]], "Achtung: mustn't heißt nicht „nicht müssen“.")
match("Match the modal verb and its substitute.", [["can", "be able to"], ["must", "have to"], ["may", "be allowed to"]],
      "Ersatzformen braucht man für andere Zeitformen: had to, will be able to, was allowed to.")
match("Match the present and past forms.", [["can", "could / was able to"], ["must", "had to"], ["may", "was allowed to"]],
      "Vergangenheit von Modalverben.")
tf("„must“ has a past form „musted“.", False, "Falsch. Die Vergangenheit bildet man mit had to.")
tf("After modal verbs you use the infinitive without „to“.", True, "Richtig: You must go. I can swim. (Aber: have to, be able to.)")
tf("„You mustn't“ and „You don't have to“ mean the same.", False,
   "Falsch. mustn't = Verbot (darf nicht). don't have to = keine Pflicht (muss nicht).")
tf("„I could ride a bike when I was six.“ talks about the past.", True, "Richtig. could = konnte.")
tf("„He musts go.“ is correct.", False, "Falsch. Modalverben bekommen kein -s: He must go.")
gap("Fill in the past form: When I was young, I ___ (can / not) read.", ["couldn't", "wasn't able to"],
    "can't → couldn't (oder wasn't able to).")
gap("Fill in the right form of have to (past): We ___ wait for an hour.", ["had to"], "Vergangenheit von have to: had to.")
gap("Fill in the right form of be allowed to (past): Lea ___ watch the film.", ["was allowed to"],
    "Vergangenheit: was/were allowed to.")
gap("Fill in the will-future of be able to: Soon you ___ speak English fluently.", ["will be able to", "'ll be able to"],
    "Zukunft von can: will be able to.")
gap("Fill in the right form of have to (negative, simple present): Ben ___ go to school today. It's a holiday.",
    ["doesn't have to"], "he → doesn't have to (keine Pflicht).")
gap("Fill in mustn't or needn't: You ___ cross the road when the light is red.", ["mustn't"], "Verbot → mustn't.")
gap("Fill in mustn't or needn't: You ___ bring a towel. We have lots of them.", ["needn't"], "keine Notwendigkeit → needn't.")
cloze("Complete with can, could or be able to: Mia ___ speak three languages now. When she was little, she ___ only speak German.",
      [["can", "is able to"], ["could", "was able to"]], "Gegenwart: can. Vergangenheit: could (oder was able to).", exact=True)
cloze("Complete: I'm sorry I ___ (must) leave early yesterday. I ___ (must) visit my grandma.", [["had to"], ["had to"]],
      "Vergangenheit von must: had to.", exact=True)
short("Make a question with have to: „She has to work on Sundays.“ (Begin with Does …)", ["Does she have to work on Sundays?"],
      "Does + Subjekt + have to + Grundform.")
short("Translate: „Du darfst hier nicht rauchen.“", ["You mustn't smoke here.", "You must not smoke here.", "You aren't allowed to smoke here.",
      "You are not allowed to smoke here.", "You can't smoke here.", "You cannot smoke here."],
      "nicht dürfen = mustn't (oder not be allowed to).")
short("Translate: „Du musst nicht kommen.“", ["You don't have to come.", "You needn't come.", "You don't need to come."],
      "nicht müssen = don't have to / needn't. Nicht mustn't!")
short("Translate: „Ich musste gestern lernen.“", ["I had to study yesterday.", "Yesterday I had to study.", "I had to learn yesterday.",
      "Yesterday I had to learn."], "musste = had to.")
order("Put the words in the right order.", ["You", "shouldn't", "eat", "so", "many", "sweets", "."],
      "Subjekt + Modalverb + Grundform + Objekt.")
order("Put the words in the right order.", ["Will", "you", "be", "able", "to", "come", "?"],
      "Frage mit will be able to.")
order("Put the words in the right order.", ["We", "weren't", "allowed", "to", "leave", "early", "."],
      "Verneinte Vergangenheit von be allowed to.")
mc("Choose the right form: You ___ be 18 to drive a car in Germany.", ["have to", "can", "may", "should not"], 0,
   "Ein Gesetz ist eine Pflicht: have to (must).")
free("Write about the rules at your school or at home: two things you have to do, two things you mustn't do and one thing you don't have to do.",
     "At school we have to be on time. We have to do our homework. We mustn't use our phones in lessons. "
     "We mustn't run in the corridors. We don't have to wear a uniform.",
     ["have to/must für Pflichten", "mustn't für Verbote", "don't have to für keine Pflicht", "Grundform nach dem Modalverb"])

# ================================================================== tags (7/8)
topic("tags")
for sent, tag, why in [
        ("It's cold today, ___?", "isn't it", "Positiver Satz mit is → verneinter tag: isn't it?"),
        ("You like chocolate, ___?", "don't you", "Simple present ohne Hilfsverb → do: don't you?"),
        ("Lea plays the violin, ___?", "doesn't she", "he/she/it im simple present → doesn't she?"),
        ("They aren't at home, ___?", "are they", "Verneinter Satz → positiver tag: are they?"),
        ("Ben can swim, ___?", "can't he", "Modalverb wird wiederholt: can't he?"),
        ("You didn't see the match, ___?", "did you", "Verneinter Satz im simple past → did you?"),
        ("Mia went to the cinema, ___?", "didn't she", "simple past ohne Hilfsverb → didn't she?"),
        ("You have finished your homework, ___?", "haven't you", "present perfect: Hilfsverb have wird wiederholt."),
        ("We will win, ___?", "won't we", "will → won't."),
        ("The children were tired, ___?", "weren't they", "the children → they; were → weren't."),
        ("Your sister doesn't eat meat, ___?", "does she", "Verneint → positiver tag mit does."),
        ("Jonas is coming tomorrow, ___?", "isn't he", "present progressive: is → isn't he?"),
        ("You won't tell anybody, ___?", "will you", "won't → will you?"),
        ("Lea has got a brother, ___?", "hasn't she", "has got → hasn't she?"),
        ("Your parents can't come, ___?", "can they", "can't → can they?"),
        ("The film was boring, ___?", "wasn't it", "the film → it; was → wasn't."),
        ("I'm late, ___?", "aren't I", "Besonderheit: I am → aren't I?"),
        ("Ben should go to bed, ___?", "shouldn't he", "should → shouldn't he?"),
        ("We had a great time, ___?", "didn't we", "had ist hier Vollverb (simple past) → didn't we?"),
        ("Nobody called, ___?", "did they", "nobody ist schon verneint → positiver tag. Für nobody/somebody nimmt man they.")]:
    gap("Add the question tag: " + sent, [tag], why, "positiv → verneint, verneint → positiv")
mc("Choose the right question tag: You are Ben's brother, ___?", ["aren't you", "are you", "don't you", "isn't it"], 0,
   "are → aren't you?")
mc("Choose the right question tag: She lives in Gera, ___?", ["doesn't she", "isn't she", "don't she", "does she"], 0,
   "lives (simple present, he/she/it) → doesn't she?")
mc("Choose the right question tag: They haven't got a car, ___?", ["have they", "haven't they", "do they", "are they"], 0,
   "Verneinter Satz → positiver tag: have they?")
mc("Choose the right question tag: Let's go to the park, ___?", ["shall we", "will we", "don't we", "let we"], 0,
   "Nach Let's … heißt der tag immer shall we?")
mc("Choose the right question tag: Open the window, ___?", ["will you", "do you", "don't you", "are you"], 0,
   "Nach einer Aufforderung oft: will you? oder can you?")
mc("Choose the right question tag: Mia never eats fish, ___?", ["does she", "doesn't she", "is she", "isn't she"], 0,
   "never macht den Satz negativ → positiver tag: does she?")
mc("Choose the right question tag: This is your bag, ___?", ["isn't it", "isn't this", "is it", "doesn't it"], 0,
   "this/that → it im tag: isn't it?")
mc("What is the job of a question tag?", ["Man will Zustimmung oder eine Bestätigung.", "Man stellt eine W-Frage.",
   "Man gibt einen Befehl.", "Man drückt die Zukunft aus."], 0,
   "Ein question tag ist wie das deutsche „…, oder?“ / „…, nicht wahr?“.")
mc("What does a falling intonation in a question tag show?", ["Man ist ziemlich sicher und will Zustimmung.",
   "Man weiß es wirklich nicht.", "Man ist wütend.", "Man stellt einen Befehl."], 0,
   "Fallend: Ich bin mir sicher. Steigend: Ich frage wirklich nach.")
mc("Choose the right answer: It's a nice day, isn't it? – ___", ["Yes, it is.", "Yes, it isn't.", "No, it is.", "Yes, is it."], 0,
   "Kurzantwort mit dem Hilfsverb: Yes, it is.")
mc("Choose the right question tag: You were at the party, ___?", ["weren't you", "wasn't you", "didn't you", "were you"], 0,
   "were → weren't you?")
multi("Which question tags are correct?", ["It's late, isn't it?", "You like tea, don't you?", "He can't swim, can't he?",
      "She was here, wasn't she?", "We don't know, don't we?"], [0, 1, 3],
      "He can't swim, can he? We don't know, do we? Verneint → positiv.")
match("Match the sentences and the tags.", [["You're new here,", "aren't you?"], ["He doesn't smoke,", "does he?"],
      ["They went home,", "didn't they?"], ["She'll help us,", "won't she?"], ["Let's start,", "shall we?"]],
      "Hilfsverb wiederholen, positiv ↔ verneint tauschen.")
tf("A positive sentence usually has a negative question tag.", True, "Richtig: It's nice, isn't it?")
tf("The question tag for „I am right“ is „amn't I“.", False, "Falsch. Es heißt aren't I?")
tf("„You played well, didn't you?“ is correct.", True, "Richtig. simple past ohne Hilfsverb → didn't you?")
tf("In „He has a dog, ___?“ the tag „doesn't he“ is correct.", True,
   "Richtig. has ist hier ein Vollverb (besitzen). Darum: doesn't he? (Bei has got: hasn't he?)")
tf("Question tags in German are like „…, oder?“ or „…, nicht wahr?“.", True, "Richtig. Im Englischen passt sich der tag an das Verb an.")
cloze("Complete the tags: You're 13, ___ ___? – Yes, I am.", [["aren't"], ["you"]], "are → aren't you?", exact=True)
cloze("Complete the tag: Ben didn't call you, ___ ___?", [["did"], ["he"]], "didn't → did he?", exact=True)
order("Put the words in the right order.", ["You", "like", "pizza", ",", "don't", "you", "?"], "Aussagesatz + Komma + tag.")
order("Put the words in the right order.", ["It", "isn't", "far", ",", "is", "it", "?"], "Verneinter Satz → positiver tag.")
short("Add a question tag and write the whole sentence: „Lea is your friend“", ["Lea is your friend, isn't she?",
      "Lea's your friend, isn't she?"], "Lea → she; is → isn't she?")
short("Add a question tag and write the whole sentence: „You can't drive“", ["You can't drive, can you?"],
      "can't → can you?")
short("Translate: „Das Wetter ist schön, oder?“", ["The weather is nice, isn't it?", "The weather's nice, isn't it?",
      "The weather is fine, isn't it?", "The weather is lovely, isn't it?", "The weather is beautiful, isn't it?"],
      "„…, oder?“ wird zum question tag: isn't it?")
mc("Choose the right question tag: Everybody knows the answer, ___?", ["don't they", "doesn't he", "isn't it", "do they"], 0,
   "Bei everybody, somebody, nobody nimmt man im tag they. knows (positiv) → don't they?")
mc("Choose the right question tag: Your brother has been to Canada, ___?", ["hasn't he", "isn't he", "doesn't he", "wasn't he"], 0,
   "has been (present perfect): Hilfsverb has wird wiederholt → hasn't he?")
mc("Choose the right question tag: Lea and Ben weren't at school, ___?", ["were they", "weren't they", "did they", "was she"], 0,
   "Verneinter Satz mit weren't → positiver tag: were they?")
tf("In a question tag you use a pronoun, not a name: „Mia is nice, isn't Mia?“ is wrong.", True,
   "Richtig. Im tag steht immer ein Pronomen: Mia is nice, isn't she?")
free("Write a short dialogue (4 lines) at a party: Use at least three different question tags.",
     "A: This music is great, isn't it? B: Yes, it is. You're Mia's cousin, aren't you? A: That's right. "
     "You didn't come by bus, did you? B: No, my dad drove me. Let's get something to drink, shall we?",
     ["mindestens drei verschiedene question tags", "positiv ↔ verneint richtig getauscht", "passende Kurzantworten"])

# ================================================================== gerund (7/8)
topic("gerund")
for verb, ing, note in [("swim", "swimming", "Kurzer Vokal + ein Konsonant: verdoppeln."),
                        ("ride", "riding", "Stummes e fällt weg."),
                        ("lie", "lying", "ie → y."),
                        ("travel", "travelling", "Britisches Englisch verdoppelt das l (amerikanisch: traveling).",),
                        ("begin", "beginning", "Betonung auf der letzten Silbe: n verdoppeln."),
                        ("see", "seeing", "ee bleibt: seeing."),
                        ("panic", "panicking", "Verben auf -ic bekommen ein k: panic – panicking.")]:
    answers = [ing, "traveling"] if verb == "travel" else [ing]
    spell(f"Write the -ing form of „{verb}“.", answers, note)
mc("Choose the right form: I enjoy ___ books.", ["reading", "to read", "read", "reads"], 0,
   "Nach enjoy steht immer die -ing-Form (Gerund).", "enjoy + -ing")
mc("Choose the right form: ___ is good for your health.", ["Swimming", "Swim", "Swims", "To swimming"], 0,
   "Das Gerund kann Subjekt sein: Swimming is good for you. (Deutsch: Das Schwimmen …)")
mc("Choose the right form: Ben is good at ___.", ["drawing", "draw", "to draw", "draws"], 0,
   "Nach einer Präposition (at, of, in, about …) steht das Gerund.", "Präposition + -ing")
mc("Choose the right form: Thank you for ___ me.", ["helping", "help", "to help", "helped"], 0, "for ist eine Präposition → helping.")
mc("Choose the right form: Mia finished ___ her room at six.", ["tidying", "to tidy", "tidy", "tidied"], 0,
   "finish + -ing: finish doing something.")
mc("Choose the right form: Would you mind ___ the door?", ["closing", "to close", "close", "closed"], 0, "mind + -ing: Würde es dir etwas ausmachen, …?")
mc("Choose the right form: I'm looking forward to ___ you.", ["seeing", "see", "saw", "be seeing"], 0,
   "look forward to: Hier ist to eine Präposition, also folgt das Gerund.", "Achtung, to ist hier eine Präposition!")
mc("Choose the right form: Jonas is interested in ___ old coins.", ["collecting", "collect", "to collect", "collected"], 0,
   "interested in + -ing.")
mc("Choose the right form: Lea wants ___ a vet.", ["to become", "becoming", "become", "becomes"], 0,
   "want + to + Grundform (kein Gerund!).", "Nicht jedes Verb hat danach -ing.")
mc("Choose the right form: Stop ___! I'm trying to sleep.", ["talking", "to talk", "talk", "talked"], 0,
   "stop + -ing = aufhören, etwas zu tun.")
mc("In which sentence is the -ing form a present participle (part of a tense)?", ["She is running to the bus.",
   "Running is fun.", "I like running.", "He is good at running."], 0,
   "is running = present progressive. In den anderen Sätzen ist running ein Gerund (wie ein Nomen).")
mc("In which sentence is the -ing form a gerund (used like a noun)?", ["Dancing makes me happy.", "They were dancing all night.",
   "Look at the dancing girl.", "We are dancing now."], 0,
   "Dancing ist hier Subjekt des Satzes, also ein Gerund.")
mc("Choose the right word: The film was really ___. I fell asleep.", ["boring", "bored", "bore", "boredom"], 0,
   "-ing-Adjektiv: Etwas ist langweilig (boring). -ed-Adjektiv: Jemand ist gelangweilt (bored).")
mc("Choose the right word: I was ___ because the film was so long.", ["bored", "boring", "bore", "bores"], 0,
   "Wie man sich fühlt: -ed (bored).")
mc("Choose the right word: The match was very ___!", ["exciting", "excited", "excite", "excitement"], 0,
   "Das Spiel ist spannend: exciting.")
mc("Choose the right word: We were ___ about the trip.", ["excited", "exciting", "excite", "excites"], 0,
   "Wie wir uns fühlten: excited (aufgeregt, gespannt).")
multi("Which verbs are followed by the -ing form?", ["enjoy", "finish", "avoid", "want", "decide"], [0, 1, 2],
      "enjoy, finish, avoid, mind, keep + -ing. want und decide + to + Grundform.")
multi("Which sentences are correct?", ["I'm tired of waiting.", "She is afraid of flying.", "He is good at to sing.",
      "We talked about going to London.", "They enjoy to play cards."], [0, 1, 3],
      "Nach Präpositionen und nach enjoy: -ing-Form.")
match("Match the beginnings and endings.", [["I'm afraid", "of spiders."], ["She is fond", "of dancing."],
      ["He's interested", "in history."], ["We're good", "at playing chess."]],
      "Adjektiv + Präposition: afraid of, fond of, interested in, good at.")
match("Match the adjectives and their meanings.", [["interesting", "interessant"], ["interested", "interessiert"],
      ["tiring", "anstrengend"], ["tired", "müde"]], "-ing beschreibt die Sache, -ed das Gefühl der Person.")
tf("After a preposition you use the -ing form.", True, "Richtig: before leaving, after eating, without asking.")
tf("„I'm interesting in music.“ means „Ich interessiere mich für Musik.“", False,
   "Falsch. Richtig: I'm interested in music. „I'm interesting“ hieße: Ich bin interessant.")
tf("„She is singing.“ contains a present participle.", True, "Richtig. is singing = present progressive (be + present participle).")
tf("„I want going home.“ is correct.", False, "Falsch. want + to: I want to go home.")
gap("Fill in the -ing form: ___ (read) comics is Ben's hobby.", ["Reading"], "Gerund als Subjekt, am Satzanfang groß.")
gap("Fill in the -ing form: Lea left without ___ (say) goodbye.", ["saying"], "without + -ing: ohne etwas zu tun.")
gap("Fill in the -ing form: After ___ (eat) lunch, we went for a walk.", ["eating"], "after + -ing.")
gap("Fill in the right form: Do you feel like ___ (go) to the cinema?", ["going"], "feel like + -ing = Lust haben, etwas zu tun.")
gap("Fill in the right form: I decided ___ (learn) Spanish.", ["to learn"], "decide + to + Grundform.")
gap("Fill in the right form: My dad has given up ___ (smoke).", ["smoking"], "give up + -ing = aufhören mit.")
cloze("Complete: Mia hates ___ (get) up early, but she loves ___ (watch) the sunrise.", [["getting", "to get"], ["watching", "to watch"]],
      "Nach love, like, hate geht -ing und to + Grundform.", exact=True)
short("Translate: „Ich schwimme gern.“", ["I like swimming.", "I like to swim.", "I love swimming.", "I enjoy swimming."],
      "gern tun = like doing (oder like to do).")
short("Translate: „Danke fürs Warten.“", ["Thanks for waiting.", "Thank you for waiting."], "for + -ing.")
order("Put the words in the right order.", ["Playing", "football", "is", "my", "favourite", "hobby", "."],
      "Das Gerund (Playing football) ist Subjekt.")
order("Put the words in the right order.", ["Ben", "is", "afraid", "of", "losing", "his", "phone", "."],
      "afraid of + -ing.")
mc("Choose the right form: Ben is used to ___ up early.", ["getting", "get", "got", "gets"], 0,
   "be used to = an etwas gewöhnt sein. to ist hier Präposition → getting.")
mc("Choose the right form: How about ___ a picnic on Sunday?", ["having", "have", "to have", "had"], 0,
   "How about / What about + -ing = Wie wäre es mit …?")
mc("Choose the right form: It started raining, so we stopped ___.", ["playing", "to playing", "play", "played"], 0,
   "stop + -ing: aufhören zu spielen.")
gap("Fill in the -ing form: Jonas is really good at ___ (tell) jokes.", ["telling"], "good at + -ing.")
gap("Fill in the -ing form: Before ___ (go) to bed, Mia brushes her teeth.", ["going"], "before + -ing.")
gap("Fill in the right form: Lea keeps ___ (forget) her PE kit.", ["forgetting"],
    "keep + -ing = etwas immer wieder tun. forget – forgetting (t verdoppeln, Betonung auf -get).")
tf("„I'm boring.“ means „Mir ist langweilig.“", False,
   "Falsch! I'm boring heißt: Ich bin langweilig. Mir ist langweilig = I'm bored.")
match("Match the sentence halves.", [["She avoided", "looking at him."], ["They kept", "laughing all evening."],
      ["We are tired of", "waiting for the bus."], ["Thanks for", "inviting me."]],
      "avoid, keep und Präpositionen werden von einer -ing-Form gefolgt.")
free("Write about your hobbies and feelings: Use at least two verbs + -ing (e.g. enjoy, love), one preposition + -ing and one pair of -ing/-ed adjectives.",
     "I really enjoy playing basketball and I love listening to music. I'm good at drawing comics. "
     "Last week we saw a boring film and I was so bored that I fell asleep.",
     ["mindestens zwei Verben mit -ing danach", "eine Präposition + -ing", "richtige -ing- und -ed-Adjektive"])

# ================================================================== vocab (7/8)
topic("vocab")
for de, en, note in [("Stundenplan", ["timetable", "schedule"], "britisch: timetable, amerikanisch: schedule."),
                     ("Hausaufgaben", ["homework"], "homework ist unzählbar: no homeworks!"),
                     ("Schulfach", ["subject", "school subject"], "Maths, Art, History … are subjects."),
                     ("Umwelt", ["environment"], "environment: Achte auf das n vor dem m: enviro-n-ment."),
                     ("Müll (britisch)", ["rubbish"], "rubbish (BE), garbage/trash (AE)."),
                     ("Klimawandel", ["climate change"], "climate change – zwei Wörter."),
                     ("Nachrichten", ["news", "the news"], "news ist unzählbar und steht mit Singular: The news is good."),
                     ("Werbung (Anzeige)", ["advertisement", "advert", "ad"], "advertisement, kurz advert oder ad."),
                     ("Bildschirm", ["screen"], "screen: computer screen, phone screen."),
                     ("Nachbarschaft", ["neighbourhood", "neighborhood"], "britisch neighbourhood, amerikanisch neighborhood."),
                     ("Wörterbuch", ["dictionary"], "dictionary – ein Wort mit -tion- wie im Deutschen."),
                     ("Pausenhof (britisch)", ["playground", "schoolyard", "school yard"], "playground ist in Großbritannien auch der Schulhof."),
                     ("wiederverwerten", ["recycle"], "recycle, recycling."),
                     ("Strom/Elektrizität", ["electricity", "power"], "electricity, umgangssprachlich auch power."),
                     ("Verschmutzung", ["pollution"], "pollution: air pollution, water pollution.")]:
    spell(f"Translate into English: „{de}“", en, note)
match("Match British and American English.", [["flat", "apartment"], ["autumn", "fall"], ["holiday", "vacation"],
      ["mobile phone", "cell phone"], ["underground", "subway"]], "Briten und Amerikaner nutzen oft verschiedene Wörter.")
match("Match British and American English.", [["biscuit", "cookie"], ["chips", "French fries"], ["crisps", "potato chips"],
      ["trousers", "pants"], ["lift", "elevator"]], "Vorsicht: chips heißt in GB Pommes, in den USA Kartoffelchips!")
match("Match the school words.", [["Pausenbrot", "packed lunch"], ["Klassenarbeit, Test", "test"], ["Zeugnis", "school report"],
      ["Schulleiter/in", "head teacher"], ["Unterrichtsstunde", "lesson"]], "Typische Wörter aus dem Schulalltag.")
match("Match the environment words.", [["save energy", "Energie sparen"], ["waste", "Abfall, Verschwendung"],
      ["plastic bag", "Plastiktüte"], ["renewable energy", "erneuerbare Energie"], ["protect", "schützen"]],
      "Wörter zum Thema Umwelt.")
match("Match the media words.", [["to download", "herunterladen"], ["to upload", "hochladen"], ["to post", "veröffentlichen, posten"],
      ["a follower", "ein Abonnent/eine Abonnentin"], ["a password", "ein Passwort"]], "Wörter zu sozialen Medien.")
mc("What is „Mülltonne“ in British English?", ["bin", "can", "box", "basket"], 0, "BE: bin (dustbin), AE: trash can / garbage can.")
mc("In the USA, „first floor“ means …", ["Erdgeschoss", "erster Stock", "Dachboden", "Keller"], 0,
   "AE first floor = BE ground floor = Erdgeschoss.")
mc("Which word is American English?", ["sidewalk", "pavement", "petrol", "queue"], 0,
   "sidewalk (AE) = pavement (BE) = Gehweg. petrol und queue sind britisch.")
mc("Which word is British English?", ["petrol", "gas", "truck", "candy"], 0, "petrol (BE) = gas/gasoline (AE) = Benzin.")
mc("What does „to waste water“ mean?", ["Wasser verschwenden", "Wasser sparen", "Wasser trinken", "Wasser kochen"], 0,
   "waste = verschwenden; save = sparen.")
mc("What is the opposite of „to switch on“?", ["to switch off", "to switch in", "to switch up", "to switch over"], 0,
   "switch on/off = einschalten/ausschalten. Wer den Strom ausschaltet, spart Energie.")
mc("False friend: What does „become“ mean?", ["werden", "bekommen", "kommen", "besuchen"], 0,
   "become = werden. bekommen = get / receive.")
mc("False friend: What does „chef“ mean?", ["Koch/Köchin", "Chef/Vorgesetzter", "Schäfer", "Kellner"], 0,
   "chef = Koch. Chef = boss.")
mc("False friend: What does „handy“ mean in English?", ["praktisch, nützlich", "Mobiltelefon", "Handschuh", "Handtasche"], 0,
   "handy = praktisch. Das Handy = mobile phone (BE) / cell phone (AE).")
mc("False friend: What does „gift“ mean?", ["Geschenk", "Gift", "Gitter", "Glück"], 0, "gift = Geschenk. Gift = poison.")
mc("What is the capital of Scotland?", ["Edinburgh", "Glasgow", "Cardiff", "Belfast"], 0,
   "Edinburgh ist die Hauptstadt Schottlands, Glasgow die größte Stadt. Cardiff: Wales, Belfast: Nordirland.")
mc("Which four countries form the United Kingdom?", ["England, Scotland, Wales, Northern Ireland",
   "England, Scotland, Ireland, Wales", "England, Wales, Ireland, Canada", "England, Scotland, Northern Ireland, Australia"], 0,
   "Die Republik Irland gehört nicht zum Vereinigten Königreich.")
mc("What is the capital of the USA?", ["Washington, D.C.", "New York", "Los Angeles", "Chicago"], 0,
   "New York ist die größte Stadt, aber Washington, D.C. ist die Hauptstadt.")
mc("How many states does the USA have?", ["50", "52", "48", "13"], 0, "Die USA haben 50 Bundesstaaten. Die 13 Streifen der Flagge stehen für die ersten 13 Kolonien.")
mc("Which word means „a person who writes a blog“?", ["blogger", "bloger", "blogist", "blogman"], 0,
   "blog – blogger: Das g wird verdoppelt.")
mc("What do you call the person who makes the rules in a school and leads it (BE)?", ["head teacher", "class teacher", "caretaker",
   "pupil"], 0, "head teacher (BE), principal (AE). caretaker = Hausmeister.")
multi("Which things are good for the environment?", ["taking the bus", "recycling paper", "using a reusable bottle",
      "leaving the lights on", "throwing litter on the street"], [0, 1, 2], "Wer Energie spart und Müll vermeidet, schützt die Umwelt.")
multi("Which words are uncountable (no plural with -s)?", ["homework", "information", "advice", "lesson", "website"], [0, 1, 2],
      "homework, information, advice haben keinen Plural. Man sagt: a piece of advice.")
tf("„homeworks“ is correct English.", False, "Falsch. homework ist unzählbar: I have a lot of homework.")
tf("In Britain, a „public school“ is often an expensive private school.", True,
   "Richtig. In England sind „public schools“ traditionell teure Privatschulen. Staatliche Schulen heißen state schools.")
tf("„Wales“ is part of the United Kingdom.", True, "Richtig. Wales gehört wie England, Schottland und Nordirland zum UK.")
tf("„eventually“ means „eventuell“.", False, "Falsch (false friend). eventually = schließlich, am Ende. eventuell = maybe / possibly.")
tf("„The news are good.“ is correct.", False, "Falsch. news ist singular: The news is good.")
cloze("Complete: We should ___ (sparen) energy and ___ (wiederverwerten) plastic bottles.", [["save"], ["recycle"]],
      "save energy, recycle bottles.", exact=True)
cloze("Complete: I watched a video on my phone and then I ___ (teilen) it with my friends.", [["shared"]],
      "share – shared: teilen.", exact=True)
cloze("Complete with the opposite: The test wasn't difficult. It was ___.", [["easy"]], "difficult ↔ easy.", exact=True)
cloze("Complete: In Britain they drive on the ___ side of the road.", [["left"]], "In Großbritannien herrscht Linksverkehr.", exact=True)
short("Word formation: Make a noun from „pollute“.", ["pollution"], "-ion macht aus Verben Nomen: pollute – pollution.")
short("Word formation: Make an adjective from „danger“.", ["dangerous"], "-ous: danger – dangerous.")
short("Word formation: Make a noun from „teach“ (a person).", ["teacher"], "-er für Personen: teach – teacher.")
short("Word formation: What is the opposite of „friendly“ with a prefix?", ["unfriendly"], "un- macht das Gegenteil: unfriendly.")
short("Word formation: Make an adjective from „use“ that means „nützlich“.", ["useful"], "-ful: use – useful (nützlich), useless (nutzlos).")
short("What is the English word for a place where you can borrow books?", ["library", "a library"],
      "library = Bücherei. False friend: Buchhandlung = bookshop!")
order("Put the words in the right order to make a tip for the environment.", ["Turn", "off", "the", "lights", "when", "you", "leave", "."],
      "Imperativ (Aufforderung) + when-Satz.")
order("Put the school day in order.", ["registration", "first lesson", "break", "lunch", "afternoon lessons"],
      "Ein typischer Schultag in Großbritannien beginnt mit der registration (Anwesenheitskontrolle).")
spell("What is the plural of „country“?", ["countries"], "Konsonant + y → -ies: country – countries.")
free("Write an email to a British pen friend: Tell them about your school day and your favourite subject (5 sentences).",
     "Hi Sam, school starts at 7:30 in Germany. We have six lessons a day, and each lesson is 45 minutes long. "
     "My favourite subject is Biology because I love animals. We don't wear school uniforms. What about your school? Best wishes, Ben",
     ["Anrede und Gruß", "Schultag und Lieblingsfach beschrieben", "Wortschatz zum Thema Schule richtig verwendet"])


# ################################################################## Klassenstufen 9/10
# Lehrplan 2.5.2, Tabellen Klassenstufe 9 und 10: Zeitformen mit Verlaufsformen (present perfect progressive),
# passive voice, conditional clauses I–III, participle clauses, adverbial clauses, preposition + gerund,
# Konstruktionen mit dem Infinitiv, direkte und indirekte Rede; Themenfelder Schule und Ausbildung (Bewerbung),
# Medien (KI, Werbung), Werte und Normen, Geschichte und Gegenwart (GB, USA).

# ================================================================== tenses9 (9)
topic("tenses9")
PPP = "has/have been + -ing: Die Handlung hat in der Vergangenheit begonnen und dauert bis jetzt an (Betonung der Dauer)."
for sent, ans, why in [
        ("Mia ___ (wait) for the bus for twenty minutes now.", ["has been waiting", "'s been waiting"], PPP),
        ("We ___ (learn) English since Year 5.", ["have been learning", "'ve been learning"], PPP + " since + Zeitpunkt."),
        ("Jonas is out of breath because he ___ (run).", ["has been running", "'s been running"],
         "Man sieht noch die Folge (außer Atem) einer Tätigkeit, die gerade erst aufgehört hat: present perfect progressive."),
        ("It ___ (rain) all day. The streets are completely wet.", ["has been raining", "'s been raining"], PPP),
        ("I ___ (read) this novel for weeks, but I still haven't finished it.", ["have been reading", "'ve been reading"],
         PPP + " for + Zeitraum."),
        ("Lea and Ben ___ (practise) for the concert since January.", ["have been practising", "have been practicing",
                                                                    "'ve been practising", "'ve been practicing"],
         PPP + " Britisch practise (Verb), amerikanisch practice."),
        ("Lea was exhausted because she ___ (jog) for an hour.", ["had been jogging", "'d been jogging"],
         "past perfect progressive (had been + -ing): Eine Tätigkeit dauerte bis zu einem Zeitpunkt in der Vergangenheit an."),
        ("When the bus finally came, we ___ (stand) in the rain for half an hour.", ["had been standing", "'d been standing"],
         "Die Dauer bis zu einem Punkt in der Vergangenheit (when the bus came) → had been + -ing."),
        ("The workers ___ (build) the bridge for three years when it finally opened.", ["had been building", "'d been building"],
         "had been + -ing: Dauer vor einem vergangenen Ereignis."),
        ("My grandparents ___ (live) in Erfurt since 1985.", ["have lived", "have been living", "'ve lived", "'ve been living"],
         "seit 1985 bis heute → present perfect. Bei live sind simple und progressive möglich."),
        ("I ___ (know) Ben since primary school.", ["have known", "'ve known"],
         "know ist ein Zustandsverb (state verb): keine Verlaufsform, also present perfect simple."),
        ("This bike ___ (belong) to my sister since her birthday.", ["has belonged"],
         "belong ist ein Zustandsverb: has belonged, nicht has been belonging."),
        ("Ben ___ (write) three emails this morning.", ["has written", "'s written"],
         "Es geht um das Ergebnis und eine Anzahl (three emails): present perfect simple."),
        ("Yesterday Mia ___ (meet) her old teacher in town.", ["met"],
         "yesterday = abgeschlossener Zeitpunkt in der Vergangenheit → simple past."),
        ]:
    gap("Fill in the right tense: " + sent, ans, why, "Signalwörter: for, since, all day, yesterday, by the time …")
cloze("Fill in the past perfect: By the time the film started, we ___ already ___ (eat) all the popcorn.",
      [["had"], ["eaten"]], "Was vor einem Zeitpunkt in der Vergangenheit schon passiert war: past perfect (had + 3. Form).",
      "had + past participle", exact=True)
cloze("Fill in the present perfect progressive: Look at your hands! What ___ you ___ (do)?",
      [["have"], ["been doing"]], "Man sieht das Ergebnis einer gerade beendeten Tätigkeit: What have you been doing?",
      "Frage: have + Subjekt + been + -ing", exact=True)
cloze("Complete the question: How long ___ you ___ (play) the drums?", [["have"], ["been playing"]],
      "How long …? fragt nach der Dauer bis jetzt: How long have you been playing …?", exact=True)
mc("Choose the right form: I ___ three chapters of the book so far.", ["have read", "have been reading", "had been reading",
   "am reading"], 0, "so far + Anzahl (three chapters) → present perfect simple. Die Verlaufsform betont die Dauer, nicht das Ergebnis.",
   "Ergebnis oder Dauer?")
mc("Choose the right form: She ___ for this company since 2019.", ["has been working", "is working", "works", "worked"], 0,
   "Deutsch: „Sie arbeitet seit 2019 …“. Englisch braucht hier das present perfect (progressive), nicht das present.",
   "Achtung, deutsches „seit“!")
mc("Choose the right form: When I arrived at the party, Mia ___.", ["had already left", "has already left", "already leaves",
   "have already left"], 0, "Sie war vor meiner Ankunft gegangen: past perfect.", hint="Was passierte zuerst?")
mc("Choose the right form: I ___ Lea for five years.", ["have known", "have been knowing", "know", "am knowing"], 0,
   "know ist ein Zustandsverb und steht nicht in der Verlaufsform.", "know, like, own, belong …")
mc("Choose the right form: ___ you ever ___ to New York?", ["Have – been", "Did – go", "Had – been", "Are – been"], 0,
   "ever fragt nach Erfahrungen bis jetzt: Have you ever been …?", hint="ever = jemals (bis jetzt)")
mc("Choose the right form: Ben ___ his homework. Now he can go out.", ["has finished", "has been finishing", "had finished",
   "is finishing"], 0, "Das Ergebnis zählt jetzt (Now he can go out): present perfect simple.")
mc("Choose the right form: We ___ for hours when we finally found the right street.", ["had been walking", "have been walking",
   "are walking", "walk"], 0, "Dauer bis zu einem Zeitpunkt in der Vergangenheit: past perfect progressive.", hint="Dauer bis zu einem Punkt in der Vergangenheit")
mc("Choose the right form: In 2015 my family ___ to Jena.", ["moved", "has moved", "has been moving", "moves"], 0,
   "Ein abgeschlossener Zeitpunkt (in 2015) verlangt das simple past.", hint="Ist der Zeitpunkt abgeschlossen?")
mc("Which sentence stresses how long an activity has lasted?", ["I've been painting the kitchen all morning.",
   "I've painted the kitchen.", "I painted the kitchen yesterday.", "I'll paint the kitchen."], 0,
   "all morning + present perfect progressive betont die Dauer.")
mc("Which sentence is correct?", ["I have been living here since three years.", "I have been living here for three years.",
   "I am living here for three years.", "I live here since three years."], 1,
   "for + Zeitraum (three years), since + Zeitpunkt (2022). Deutsches „seit“ → present perfect.",
   "for oder since?")
mc("Which time expression goes with the simple past?", ["two days ago", "since Monday", "so far", "lately"], 0,
   "ago, yesterday, last week, in 2010 → simple past.", hint="abgeschlossener Zeitpunkt")
mc("Which time expression goes with the present perfect?", ["so far", "last summer", "in 2018", "an hour ago"], 0,
   "so far, yet, already, ever, never, lately, since … → present perfect.", hint="Zeitraum bis jetzt")
multi("Which verbs are state verbs (usually no progressive form)?", ["know", "believe", "own", "run", "write"], [0, 1, 2],
      "Zustandsverben: know, believe, own, like, belong, understand. run und write sind Tätigkeitsverben.")
multi("Which sentences are correct?", ["She has been working here for two years.", "I have seen that film last week.",
      "They had left before we arrived.", "We know each other since 2020.", "How long have you been waiting?"], [0, 2, 4],
      "last week → simple past (I saw). seit 2020 bis heute → We have known each other since 2020.")
match("Match the tenses and the examples.", [["present perfect progressive", "She has been studying all day."],
      ["past perfect", "She had studied before the test."], ["past perfect progressive", "She had been studying for hours."],
      ["simple past", "She studied yesterday."], ["present perfect simple", "She has studied three units."]],
      "Achte auf has/had und auf been + -ing.")
match("Match the signal words and the tenses.", [["since 2010", "present perfect"], ["yesterday", "simple past"],
      ["by the time + past", "past perfect"], ["at the moment", "present progressive"]],
      "Signalwörter helfen, die Zeitform zu wählen.")
match("Match the German and English sentences.", [["Ich warte seit einer Stunde.", "I've been waiting for an hour."],
      ["Ich habe eine Stunde gewartet.", "I waited for an hour."], ["Ich hatte eine Stunde gewartet.", "I had waited for an hour."],
      ["Ich warte jeden Tag.", "I wait every day."]], "Deutsch „seit“ + Präsens → englisch present perfect (progressive).")
tf("„I am waiting here since ten o'clock.“ is correct English.", False,
   "Falsch. Richtig: I have been waiting here since ten o'clock.", hint="Wie übersetzt man deutsches „seit“?")
tf("The past perfect describes something that happened before another past event.", True,
   "Richtig: When we arrived, the film had started.")
tf("„for“ is used with a point in time, „since“ with a period of time.", False,
   "Umgekehrt: for + Zeitraum (for two weeks), since + Zeitpunkt (since Monday).", hint="for two weeks oder for Monday?")
tf("„She has been owning this car for years.“ is correct.", False,
   "Falsch. own ist ein Zustandsverb: She has owned this car for years.", hint="own ist ein Zustandsverb.")
tf("„How long have you lived here?“ and „How long have you been living here?“ are both correct.", True,
   "Richtig. Bei live, work, study, teach sind beide Formen möglich.")
short("Translate: „Ich lerne seit drei Jahren Gitarre.“", ["I've been learning the guitar for three years.",
      "I've been learning guitar for three years.", "I've been playing the guitar for three years.",
      "I've been playing guitar for three years."],
      "„seit“ + Dauer → present perfect (progressive) + for.", "for oder since? Und welche Zeitform?")
short("Translate: „Wir wohnen seit 2015 in Jena.“", ["We've lived in Jena since 2015.", "We've been living in Jena since 2015."],
      "„seit“ + Zeitpunkt → present perfect + since.")
short("Translate: „Als ich ankam, war der Zug schon abgefahren.“", ["When I arrived, the train had already left.",
      "When I arrived the train had already left.", "When I got there, the train had already left.",
      "The train had already left when I arrived."], "Vorvergangenheit → past perfect: had left.")
short("Ask for the duration: „Mia is learning Spanish.“ (Start with How long …)", ["How long has Mia been learning Spanish?"],
      "How long + has + Subjekt + been + -ing?")
order("Put the words in the right order.", ["She", "has", "been", "working", "on", "the", "project", "all", "week"],
      "Subjekt + has been + -ing + Objekt + Zeitangabe.")
order("Put the words in the right order.", ["How", "long", "have", "you", "been", "waiting"],
      "Fragewort + have + Subjekt + been + -ing.")
order("Put the events in the order they happened: „Before Ben went to bed, he had already packed his bag, but he had been watching TV first.“",
      ["Ben watched TV.", "Ben packed his bag.", "Ben went to bed."],
      "Das past perfect progressive (had been watching) liegt am weitesten zurück, dann past perfect, dann simple past.")
free("Write 4–5 sentences about a hobby you have been doing for a long time. Use the present perfect progressive, the present perfect simple and the simple past.",
     "I have been playing handball since I was eight. I have played in more than 100 matches so far. "
     "Last year our team won the regional cup. I have been training three times a week this season, so I'm quite fit.",
     ["present perfect progressive für die Dauer", "present perfect simple für Ergebnis/Anzahl",
      "simple past für abgeschlossene Zeitpunkte", "for/since richtig verwendet"])
mc("Choose the right form: Lea ___ in the garden all afternoon, so she is very tired now.", ["has been working", "works",
   "is working", "had worked"], 0, "Dauer bis jetzt + sichtbare Folge (tired now): present perfect progressive.")
mc("Choose the right form: How many pages ___ so far?", ["have you written", "have you been writing", "did you write",
   "are you writing"], 0, "How many …? fragt nach einer Anzahl/einem Ergebnis → present perfect simple.")
tf("„I've been reading your book. I'm on page 80.“ means that I have finished the book.", False,
   "Falsch. Die Verlaufsform zeigt: Die Tätigkeit ist noch nicht abgeschlossen.")
gap("Fill in the right tense: The ground was wet because it ___ (rain) all night.", ["had been raining", "'d been raining"],
    "Ursache in der Vergangenheit, die bis zu einem vergangenen Zeitpunkt andauerte: past perfect progressive.",
    "Die Ursache liegt vor einem Zeitpunkt in der Vergangenheit.")
gap("Fill in the right tense: Ben ___ (not / see) his cousin since Christmas.", ["hasn't seen"],
    "Verneintes present perfect mit since: hasn't seen.", "since → present perfect")
short("Translate: „Wie lange wartest du schon?“", ["How long have you been waiting?", "How long have you been waiting already?"],
      "„schon“ + Dauer bis jetzt → present perfect progressive.", "How long …?")

# ================================================================== passive9 (9)
topic("passive9")
PAS = "Passiv = Form von be + past participle (3. Form). Die Zeitform steckt in be."
for sent, ans, why in [
        ("The new sports hall ___ (open) next month.", ["will be opened", "is going to be opened"],
         "will-future im Passiv: will be + 3. Form."),
        ("Sorry, the road ___ (repair) at the moment.", ["is being repaired"],
         "present progressive im Passiv: is/are being + 3. Form."),
        ("Three new teachers ___ (employ) at our school this year.", ["have been employed"],
         "present perfect im Passiv: have/has been + 3. Form."),
        ("The castle ___ (build) in the 12th century.", ["was built"], "simple past im Passiv: was/were + 3. Form."),
        ("While our classroom ___ (paint), we had lessons in the library.", ["was being painted"],
         "past progressive im Passiv: was/were being + 3. Form."),
        ("English ___ (speak) in more than 50 countries.", ["is spoken"], "simple present im Passiv: am/is/are + 3. Form."),
        ("Phones must ___ (switch) off during the exam.", ["be switched"], "Modalverb im Passiv: must be + 3. Form."),
        ("This problem can't ___ (solve) in five minutes.", ["be solved"], "can't be + 3. Form."),
        ("Plastic bottles should ___ (recycle).", ["be recycled"], "should be + 3. Form."),
        ("The thief ___ (catch) by the police last night.", ["was caught"], "catch – caught – caught; last night → simple past."),
        ("When we got to the cinema, all the tickets ___ (sell).", ["had been sold"],
         "past perfect im Passiv: had been + 3. Form."),
        ("Our flat ___ (clean) every Friday.", ["is cleaned"], "every Friday → simple present: is cleaned."),
        ("The winners ___ (announce) tomorrow.", ["will be announced", "are going to be announced"],
         "Zukunft im Passiv: will be announced."),
        ("A lot of rainforest ___ (destroy) in the last 50 years.", ["has been destroyed"],
         "in the last 50 years (bis heute) → present perfect: has been destroyed."),
        ("The homework has to ___ (hand) in by Monday.", ["be handed"], "has to be + 3. Form.")]:
    gap("Fill in the passive: " + sent, ans, why + " " + PAS, "Welche Zeitform? Dann be in diese Zeitform setzen.")
mc("What is the passive of „They are building a new school.“?", ["A new school is being built.", "A new school is built.",
   "A new school was being built.", "A new school has been built."], 0, "present progressive → is being built.", hint="present progressive → is/are being + 3. Form")
mc("What is the passive of „Someone has stolen my bike.“?", ["My bike has been stolen.", "My bike was stolen by someone.",
   "My bike had been stolen.", "My bike is stolen."], 0,
   "present perfect → has been stolen. „by someone“ lässt man weg, weil es nichts Neues sagt.", hint="present perfect → has/have been + 3. Form")
mc("What is the passive of „They will finish the work soon.“?", ["The work will be finished soon.", "The work will finished soon.",
   "The work will been finished soon.", "The work is finished soon."], 0, "will be + 3. Form.", hint="will + be + 3. Form")
mc("What is the passive of „You must wear a helmet.“?", ["A helmet must be worn.", "A helmet must worn.",
   "A helmet must been worn.", "A helmet must be wear."], 0, "wear – wore – worn: must be worn.", hint="Modalverb + be + 3. Form")
mc("Choose the personal passive: „They gave Mia a prize.“", ["Mia was given a prize.", "Mia gave a prize.",
   "Mia was give a prize.", "Mia has given a prize."], 0,
   "Bei zwei Objekten wird im Englischen oft die Person Subjekt: Mia was given … (Deutsch: Mia bekam …).", hint="Die Person wird Subjekt.")
mc("Choose the right form: The pyramids ___ thousands of years ago.", ["were built", "are built", "have been built", "built"], 0,
   "thousands of years ago → simple past; die Pyramiden bauen nicht selbst → Passiv.", hint="Bauen die Pyramiden selbst?")
mc("When do you leave out the by-agent?", ["Wenn der Handelnde unbekannt oder unwichtig ist.", "Immer, wenn das Verb unregelmäßig ist.",
   "Nur im simple past.", "Nie, der by-agent ist Pflicht."], 0,
   "My bike was stolen. Wer es war, weiß man nicht. „by somebody“ wäre überflüssig.")
mc("Why is the passive often used in news reports and science texts?", ["Die Handlung oder das Ergebnis steht im Vordergrund.",
   "Es ist kürzer als das Aktiv.", "Es ist die einzige höfliche Form.", "Es zeigt immer die Zukunft."], 0,
   "Beispiel: The vaccine was tested on 2,000 people. Wer testete, ist weniger wichtig.")
mc("Choose the right form: Lea ___ her hair ___ yesterday.", ["had – cut", "has – cutted", "was – cut", "had – cutting"], 0,
   "have something done: Man lässt etwas machen. Lea had her hair cut = Lea ließ sich die Haare schneiden.",
   "jemand anders hat geschnitten")
mc("Choose the right form: We are going to ___ our kitchen ___ next week.", ["have – painted", "be – painted", "have – paint",
   "make – painted"], 0, "have + Objekt + 3. Form: have our kitchen painted (streichen lassen).")
mc("Choose the right form: The singer ___ to be very shy.", ["is said", "says", "is saying", "said"], 0,
   "be said to = Man sagt, dass … The singer is said to be shy.", hint="Man sagt, dass …")
mc("Choose the right form: The suspect ___ to have left the country.", ["is believed", "believes", "is believing", "believed"], 0,
   "be believed to have + 3. Form: Man glaubt, dass er … verlassen hat.", hint="Man glaubt, dass …")
multi("Which of these sentences are passive?", ["The letter was sent yesterday.", "The match is being shown on TV.",
      "Ben has sent the letter.", "The results will be published soon.", "They were watching TV."], [0, 1, 3],
      "Passiv erkennt man an be + past participle.")
multi("Which sentences are correct?", ["The car is being repaired.", "The car is repairing.", "The car has been repaired.",
      "The car was repair.", "The car will be repaired."], [0, 2, 4],
      "Das Auto repariert nicht selbst → Passiv mit be + repaired.")
match("Match the active tense and the passive form.", [["simple present", "is made"], ["simple past", "was made"],
      ["present perfect", "has been made"], ["will-future", "will be made"], ["present progressive", "is being made"]],
      "Im Passiv bekommt be die Zeitform, das Vollverb steht immer in der 3. Form.")
match("Match the verbs and their past participles.", [["steal", "stolen"], ["write", "written"], ["choose", "chosen"],
      ["forget", "forgotten"], ["break", "broken"]], "Unregelmäßige Verben: 3. Form lernen!")
match("Match the sentences and their meaning.", [["I cut my hair.", "Ich schneide mir selbst die Haare."],
      ["I had my hair cut.", "Ich habe mir die Haare schneiden lassen."], ["My hair was cut.", "Meine Haare wurden geschnitten."]],
      "have something done = etwas machen lassen.")
tf("In passive sentences the main verb is always in the past participle.", True, "Richtig: is spoken, was built, will be done.")
tf("„The window was broke by the ball.“ is correct.", False, "Falsch. 3. Form von break ist broken: The window was broken by the ball.", hint="3. Form von break?")
tf("„I was given a new phone for my birthday.“ is a correct passive sentence.", True,
   "Richtig. Persönliches Passiv: Die Person wird Subjekt.")
tf("„have something done“ means that you do it yourself.", False, "Falsch. Jemand anders macht es für dich: I had my bike repaired.", hint="Lea had her hair cut.")
tf("The passive of „Nobody has seen the film.“ is „The film hasn't been seen by anybody.“", True,
   "Richtig. Aus nobody wird eine Verneinung mit by anybody (oder man lässt es ganz weg).")
cloze("Complete the passive sentences: The museum ___ (visit) by thousands of tourists every year. It ___ (open) in 1902.",
      [["is visited"], ["was opened"]], "every year → simple present; in 1902 → simple past.", "Zwei verschiedene Zeitformen", exact=True)
cloze("Complete: The match ___ ___ (cancel) because of the storm last Saturday.", [["was"], ["cancelled", "canceled"]],
      "simple past Passiv. Britisch cancelled, amerikanisch canceled.", exact=True)
short("Rewrite in the passive: „The students organise the school party.“", ["The school party is organised by the students.",
      "The school party is organized by the students."], "Objekt wird Subjekt, be im simple present + 3. Form, by + Handelnde.", hint="Objekt nach vorne, is + 3. Form, by …")
short("Rewrite in the passive (leave out the agent): „Someone stole my wallet on the bus.“",
      ["My wallet was stolen on the bus."], "simple past: was stolen. „by someone“ fällt weg.", hint="simple past: was + 3. Form")
short("Rewrite in the passive: „They are going to build a new skate park.“",
      ["A new skate park is going to be built.", "A new skate park is going to be built by them."],
      "going to + be + 3. Form. „by them“ lässt man normalerweise weg.")
short("Rewrite in the personal passive: „They showed us the way to the station.“",
      ["We were shown the way to the station."], "Die Person (us) wird Subjekt: We were shown …", hint="We were …")
short("Rewrite with „be said to“: „People say that Lea is a great singer.“", ["Lea is said to be a great singer."],
      "People say that X is … → X is said to be …")
short("Translate: „Das Fenster wurde gestern repariert.“", ["The window was repaired yesterday.",
      "Yesterday the window was repaired.", "The window was fixed yesterday."], "wurde + Partizip → was + 3. Form.")
order("Put the words in the right order.", ["The", "results", "will", "be", "published", "next", "week"],
      "will be + 3. Form.")
order("Put the words in the right order.", ["Our", "car", "is", "being", "repaired", "at", "the", "moment"],
      "present progressive Passiv: is being + 3. Form.")
order("Put the steps in the right order to change an active sentence into the passive.",
      ["Find the object of the active sentence.", "Make it the subject.", "Put be into the tense of the active verb.",
       "Add the past participle.", "Add by + agent if it is important."], "So bildet man das Passiv Schritt für Schritt.")
free("Describe how something is made or done (e.g. chocolate, paper, a school newspaper). Write 4–5 sentences in the passive.",
     "First the cocoa beans are picked and dried. Then they are shipped to factories in Europe. There they are roasted and ground. "
     "After that, sugar and milk are added. Finally the chocolate is poured into moulds and packed.",
     ["mindestens vier Passivsätze", "be in der richtigen Zeitform", "richtige 3. Formen", "sinnvolle Reihenfolge (first, then, finally)"])
gap("Fill in the passive: Many new words ___ (add) to the dictionary every year.", ["are added"],
    "simple present Passiv (Plural): are + 3. Form.", "every year → simple present")
mc("Which sentence is NOT correct?", ["The letter was wrote by Ben.", "The letter was written by Ben.",
   "The letter has been written.", "The letter will be written tomorrow."], 0,
   "write – wrote – written: Im Passiv braucht man die 3. Form (written).", "Prüfe die 3. Form.")
tf("„It is said that …“ and „… is said to …“ can express the same idea.", True,
   "Richtig: It is said that Lea is rich. = Lea is said to be rich.")
short("Translate: „Mir wurde ein Job angeboten.“", ["I was offered a job."],
      "Persönliches Passiv: Die Person (I) wird Subjekt.", "Wer ist im Englischen das Subjekt?")

# ================================================================== cond3 (9)
topic("cond3")
C3 = "Typ III: If + past perfect, … would have + 3. Form. Es geht um die Vergangenheit, die man nicht mehr ändern kann."
for sent, ans, why in [
        ("If Ben had studied harder, he ___ (pass) the test.", ["would have passed", "'d have passed", "would've passed"], C3),
        ("If we ___ (leave) earlier, we wouldn't have missed the train.", ["had left", "'d left"], C3),
        ("If it hadn't rained, we ___ (have) a picnic.", ["would have had", "'d have had", "would've had"], C3),
        ("Mia ___ (not / get) lost if she had taken her phone with her.", ["wouldn't have got", "wouldn't have gotten"], C3),
        ("If I ___ (know) about the party, I would have come.", ["had known", "'d known"], C3),
        ("If Jonas ___ (not / break) his leg, he would have played in the final.", ["hadn't broken"], C3),
        ("The team ___ (win) if the goalkeeper hadn't made that mistake.", ["would have won", "'d have won", "would've won"], C3),
        ("If you ___ (ask) me, I would have helped you.", ["had asked", "'d asked"], C3),
        ("If Lea ___ (not / miss) the bus, she wouldn't have been late.", ["hadn't missed"], C3),
        ("If it ___ (rain) tomorrow, we will stay at home.", ["rains"],
         "Typ I: If + simple present, … will + Grundform (realistische Bedingung)."),
        ("If I ___ (be) you, I would say sorry to her.", ["were", "was"],
         "Typ II: If + simple past, … would + Grundform. Bei be oft were für alle Personen."),
        ("If Lea ___ (have) more free time, she would learn Japanese.", ["had"], "Typ II: unwirkliche Gegenwart → If + simple past."),
        ("If I had gone to bed earlier last night, I ___ (not / be) so tired now.", ["wouldn't be"],
         "Mischform: Bedingung in der Vergangenheit (Typ III), Folge in der Gegenwart (Typ II): wouldn't be … now."),
        ("If Ben were more careful, he ___ (not / lose) his keys yesterday.", ["wouldn't have lost"],
         "Mischform: Eigenschaft in der Gegenwart (were more careful), Folge in der Vergangenheit (wouldn't have lost)."),
        ("I wish I ___ (study) for the test last week.", ["had studied", "'d studied"],
         "I wish + past perfect: Bedauern über die Vergangenheit."),
        ("I wish I ___ (have) a dog.", ["had"], "I wish + simple past: Wunsch für die Gegenwart.")]:
    gap("Fill in the right form: " + sent, ans, why, "Typ I, II oder III? Schau auf die Zeitform im anderen Satzteil.")
mc("Choose the right form: If you had told me earlier, I ___ you.", ["would have helped", "would help", "will help", "had helped"], 0,
   C3, hint="had told → Typ III")
mc("Choose the right form: If I ___ the answer, I would have told you.", ["had known", "knew", "would have known", "know"], 0,
   "Im if-Satz steht bei Typ III das past perfect, nicht would.", "Kein would im if-Satz!")
mc("Which type is this sentence? „If I had more money, I would buy a new bike.“", ["Typ II", "Typ I", "Typ III", "Mischform"], 0,
   "If + simple past, would + Grundform = Typ II (unwirkliche Gegenwart).", hint="Welche Zeitform steht im if-Satz?")
mc("Which type is this sentence? „If you heat ice, it melts.“", ["Typ 0 (allgemeine Tatsache)", "Typ I", "Typ II", "Typ III"], 0,
   "Typ 0: If + present, present. Das gilt immer.", hint="Gilt das immer?")
mc("Which type is this sentence? „If she had called, I would have answered.“", ["Typ III", "Typ II", "Typ I", "Typ 0"], 0, C3, hint="had called = past perfect")
mc("What does this sentence mean? „If Ben had trained more, he would have won.“", ["Ben hat nicht genug trainiert und nicht gewonnen.",
   "Ben hat viel trainiert und gewonnen.", "Ben wird mehr trainieren und gewinnen.", "Ben trainiert jetzt mehr."], 0,
   "Typ III beschreibt das Gegenteil der Wirklichkeit in der Vergangenheit.", hint="Typ III beschreibt das Gegenteil der Wirklichkeit.")
mc("Choose the right word: We'll miss the bus ___ we hurry.", ["unless", "if", "when", "because"], 0,
   "unless = if not: wenn wir uns nicht beeilen.", hint="= if we don't hurry")
mc("Choose the right sentence.", ["If I had seen you, I would have said hello.", "If I would have seen you, I had said hello.",
   "If I saw you, I would have say hello.", "If I had seen you, I would said hello."], 0, C3)
mc("Choose the right form: Mia wishes she ___ more careful yesterday.", ["had been", "was", "would be", "is"], 0,
   "Wunsch über die Vergangenheit: wish + past perfect.", hint="yesterday → Vergangenheit")
mc("Choose the right form: If I ___ you, I'd talk to the teacher.", ["were", "am", "had been", "would be"], 0,
   "Ratschlag mit Typ II: If I were you, …", hint="Ratschlag: If I … you")
multi("Which sentences are correct type III sentences?", ["If we had hurried, we would have caught the train.",
      "If she had known, she would have come.", "If he would have asked, I had helped.", "If they had won, they would celebrate yesterday.",
      "Would you have come if I had invited you?"], [0, 1, 4],
      "Typ III: If + had + 3. Form, would have + 3. Form. Kein would im if-Satz.")
match("Match the conditional types and their forms.", [["Typ I", "If + present, will + Grundform"],
      ["Typ II", "If + past, would + Grundform"], ["Typ III", "If + past perfect, would have + 3. Form"],
      ["Typ 0", "If + present, present"]], "Die Zeitform im if-Satz bestimmt den Typ.")
match("Match the sentence halves.", [["If I had set my alarm,", "I wouldn't have overslept."],
      ["If it rains tomorrow,", "we'll go to the museum."], ["If I won the lottery,", "I would travel around the world."],
      ["If you mix blue and yellow,", "you get green."]], "Achte darauf, dass beide Satzhälften zum selben Typ passen.")
match("Match the conditional types and their meanings.", [["Typ I", "realistisch, kann passieren"],
      ["Typ II", "unwahrscheinlich oder unwirklich (Gegenwart)"], ["Typ III", "unwirklich, Vergangenheit, nicht mehr änderbar"]],
      "Je höher der Typ, desto weiter weg von der Wirklichkeit.")
tf("In type III conditional sentences, „would“ is used in the if-clause.", False,
   "Falsch. Im if-Satz steht das past perfect: If I had known …", hint="Steht would im if-Satz?")
tf("„If I had known, I would have come.“ means that I didn't know.", True, "Richtig. Typ III beschreibt das Gegenteil der Wirklichkeit.")
tf("„unless“ means „if … not“.", True, "Richtig: Unless you hurry = If you don't hurry.")
tf("You can start a conditional sentence with the main clause: „I would have helped if you had asked.“", True,
   "Richtig. Steht der if-Satz hinten, braucht man kein Komma.")
cloze("Complete the type III sentence: If Lea ___ ___ (take) the bus, she would have arrived on time.", [["had"], ["taken"]],
      "If + had + 3. Form.", exact=True)
cloze("Complete: If we ___ (not / forget) the map, we ___ (not / get) lost.", [["hadn't forgotten"],
      ["wouldn't have got", "wouldn't have gotten"]], C3, exact=True)
short("Rewrite as a type III sentence: „I didn't know the answer, so I didn't put up my hand.“ (Start with If …)",
      ["If I had known the answer, I would have put up my hand.", "If I'd known the answer, I would have put up my hand.",
       "If I had known the answer, I'd have put up my hand.", "If I had known the answer, I would have put my hand up.",
       "If I'd known the answer, I'd have put up my hand."], "Aus „didn't know“ wird „had known“, aus „didn't put“ wird „would have put“.", hint="If I had …, I would have …")
short("Rewrite as a type III sentence: „Ben forgot his ticket, so he couldn't get on the train.“ (Start with If Ben hadn't …)",
      ["If Ben hadn't forgotten his ticket, he could have got on the train.",
       "If Ben hadn't forgotten his ticket, he would have got on the train.",
       "If Ben hadn't forgotten his ticket, he could have gotten on the train.",
       "If Ben hadn't forgotten his ticket, he would have been able to get on the train."],
      "couldn't → could have + 3. Form (oder would have been able to).")
short("Translate: „Wenn ich das gewusst hätte, hätte ich dich angerufen.“", ["If I had known that, I would have called you.",
      "If I'd known that, I would have called you.", "If I had known that, I'd have called you.", "If I had known, I would have called you.",
      "If I had known that, I would have phoned you.", "If I had known that, I would have rung you."],
      "hätte gewusst → had known; hätte angerufen → would have called.")
short("Write a sentence with „I wish“: You are sorry that you didn't go to the concert.", ["I wish I had gone to the concert.",
      "I wish I'd gone to the concert."], "Bedauern über die Vergangenheit: I wish + past perfect.", hint="wish + past perfect")
order("Put the words in the right order.", ["If", "we", "had", "left", "earlier", "we", "would", "have", "caught", "the", "bus"],
      "If + past perfect, would have + 3. Form.")
order("Put the words in the right order.", ["She", "would", "have", "won", "if", "she", "had", "trained", "more"],
      "Hauptsatz zuerst, dann der if-Satz (ohne Komma).")
free("Think of a day that went wrong. Write 4 sentences about what would have happened if things had been different (type III).",
     "If my alarm had rung, I wouldn't have overslept. If I had got up on time, I would have caught the bus. "
     "If I had caught the bus, I wouldn't have been late for the test. If I had been on time, I would have finished all the tasks.",
     ["vier richtige Typ-III-Sätze", "past perfect im if-Satz", "would have + 3. Form im Hauptsatz", "sinnvoller Zusammenhang"])
gap("Fill in the right form: If the weather ___ (be) better yesterday, we would have gone to the lake.", ["had been", "'d been"],
    "Typ III: If + past perfect.", "yesterday → Vergangenheit")
gap("Fill in the right form: If you ___ (not / help) me, I would never have finished the project.", ["hadn't helped"],
    "Typ III, verneint: hadn't + 3. Form.", "Kein would im if-Satz!")
gap("Fill in the right form: We ___ (can / go) to the beach if the weather had been nicer.", ["could have gone"],
    "could have + 3. Form = hätten … können.", "could + have + 3. Form")
gap("Fill in the right form: If only I ___ (listen) to my parents!", ["had listened", "'d listened"],
    "If only + past perfect: Bedauern über die Vergangenheit.", "Wie bei I wish …")
mc("Choose the right form: If Mia hadn't missed the train, she ___ at the party now.", ["would be", "would have been", "will be",
   "had been"], 0, "Mischform: Vergangenheit im if-Satz, Folge jetzt (now): would be.", "Achte auf „now“!")
mc("What does „If I were rich, I would have bought that house.“ express?", [
   "a mixed conditional: a present situation with a result in the past", "a type I conditional", "a real future plan",
   "a general fact"], 0, "Mischform: unwirkliche Gegenwart (were rich) und Folge in der Vergangenheit (would have bought).")
tf("„I wish I had more time.“ refers to the present.", True, "Richtig. wish + simple past = Wunsch für die Gegenwart.")
tf("„If I would have known, I would have helped.“ is correct written English.", False,
   "Falsch. Im if-Satz: If I had known, I would have helped.")
short("Translate: „Wenn du früher gekommen wärst, hättest du Lea getroffen.“",
      ["If you had come earlier, you would have met Lea.", "If you'd come earlier, you would have met Lea.",
       "If you had come earlier, you'd have met Lea.", "If you had arrived earlier, you would have met Lea.",
       "If you had come earlier, you could have met Lea."], "wärst gekommen → had come; hättest getroffen → would have met.")

# ================================================================== participle (9)
topic("participle")
for sent, ans, why in [
        ("The girl ___ (sit) next to Ben is my cousin.", ["sitting"],
         "present participle (-ing) ersetzt einen aktiven Relativsatz: the girl who is sitting → the girl sitting."),
        ("Most of the cars ___ (produce) in this factory are electric.", ["produced"],
         "past participle (3. Form) ersetzt einen passiven Relativsatz: cars which are produced → cars produced."),
        ("___ (feel) tired, Lea went to bed early.", ["Feeling"], "present participle als Grund: Weil sie müde war, …"),
        ("___ (finish) her homework, Mia went out with her friends.", ["Having finished"],
         "perfect participle (having + 3. Form): Die Handlung war vorher abgeschlossen."),
        ("___ (not / know) what to do, Jonas called his dad.", ["Not knowing"], "Verneinung: not steht vor dem Partizip."),
        ("___ (see) from the hill, the town looks tiny.", ["Seen"],
         "past participle mit passiver Bedeutung: Wenn man sie vom Hügel aus sieht (die Stadt wird gesehen)."),
        ("People ___ (live) near the airport often complain about the noise.", ["living"],
         "People who live … → people living …"),
        ("The man ___ (arrest) yesterday has been released.", ["arrested"],
         "The man who was arrested → the man arrested (passiv)."),
        ("___ (walk) home from school, I met an old friend.", ["Walking"],
         "present participle für eine gleichzeitige Handlung: Als ich nach Hause ging, …"),
        ("___ (be) a good swimmer, Lea won the race easily.", ["Being"], "Being = Da sie … ist/war (Grund)."),
        ("___ (lose) his key, Jonas couldn't get into the house.", ["Having lost"],
         "Er hatte den Schlüssel vorher verloren: Having lost."),
        ("The books ___ (write) by this author are very popular.", ["written"], "write – wrote – written; passive Bedeutung."),
        ("Ben hurt his knee while ___ (play) football.", ["playing"],
         "Konjunktion + -ing: while playing = während er spielte."),
        ("You can improve your English by ___ (watch) films in English.", ["watching"],
         "Präposition + gerund: by watching = indem man … anschaut."),
        ("Mia left the room without ___ (say) a word.", ["saying"], "without + -ing = ohne etwas zu tun."),
        ("After ___ (read) the instructions, we started the experiment.", ["reading", "having read"],
         "after + -ing (oder after having + 3. Form)."),
        ("Instead of ___ (take) the car, we went by bike.", ["taking"], "instead of + -ing = statt … zu.")]:
    gap("Fill in the right form: " + sent, ans, why, "aktiv → -ing, passiv → 3. Form, vorher abgeschlossen → having + 3. Form")
mc("Which participle clause can replace the relative clause? „The boy who is talking to Mia is new.“",
   ["The boy talking to Mia is new.", "The boy talked to Mia is new.", "The boy having talked to Mia is new.",
    "The boy to talk to Mia is new."], 0, "Aktiver Relativsatz → present participle (talking).", hint="aktiv → -ing")
mc("Which participle clause can replace the relative clause? „The pictures which were taken on holiday are great.“",
   ["The pictures taken on holiday are great.", "The pictures taking on holiday are great.",
    "The pictures having taken on holiday are great.", "The pictures take on holiday are great."], 0,
   "Passiver Relativsatz → past participle (taken).", hint="passiv → 3. Form")
mc("Which participle clause can replace the adverbial clause? „Because he was ill, Ben stayed at home.“",
   ["Being ill, Ben stayed at home.", "Been ill, Ben stayed at home.", "Having ill, Ben stayed at home.", "Be ill, Ben stayed at home."],
   0, "Grund im Aktiv → Being …", hint="Grund: Being …")
mc("Which participle clause can replace: „After she had packed her bag, Lea left.“?", ["Having packed her bag, Lea left.",
   "Packed her bag, Lea left.", "Being packed her bag, Lea left.", "Have packed her bag, Lea left."], 0,
   "Vorzeitigkeit → perfect participle: Having + 3. Form.", hint="vorzeitig: Having + 3. Form")
mc("Which sentence is correct?", ["Walking along the beach, we saw a dolphin.", "Walking along the beach, a dolphin swam past us.",
   "Walked along the beach, we saw a dolphin.", "Walking along the beach, the sun was shining on us."], 0,
   "Das Partizip bezieht sich auf das Subjekt des Hauptsatzes. Im zweiten und vierten Satz würden der Delfin bzw. die Sonne spazieren gehen (dangling participle).",
   "Wer macht die Handlung des Partizips?")
mc("What does the participle clause express? „Not having any money, Jonas couldn't buy a ticket.“",
   ["einen Grund", "eine Bedingung", "einen Gegensatz", "einen Zweck"], 0, "Weil er kein Geld hatte, … → Grund.", hint="Warum konnte er kein Ticket kaufen?")
mc("What does the participle clause express? „Opening the door, she saw a big parcel.“",
   ["eine Handlung zur gleichen Zeit", "einen Gegensatz", "einen Zweck", "eine Bedingung"], 0,
   "Als sie die Tür öffnete, … → gleichzeitige Handlung.")
mc("Choose the right form: The students ___ in the competition will get a certificate.", ["taking part", "taken part",
   "take part", "having been taken part"], 0, "The students who take part → the students taking part.")
mc("Choose the right form: The language ___ in Brazil is Portuguese.", ["spoken", "speaking", "speaks", "having spoken"], 0,
   "The language which is spoken → the language spoken (passiv).", hint="Die Sprache wird gesprochen.")
mc("Choose the right form: She succeeded in ___ the exam.", ["passing", "pass", "to pass", "passed"], 0,
   "succeed in + -ing: Präposition + gerund.")
multi("Which sentences contain a participle clause?", ["Feeling hungry, Ben made a sandwich.", "The photos taken by Lea are amazing.",
      "Ben felt hungry.", "Having finished, we went home.", "Lea took the photos."], [0, 1, 3],
      "Participle clauses verkürzen Neben- oder Relativsätze.")
multi("Which prepositions are often followed by a gerund in adverbial phrases?", ["after", "before", "by", "without", "because"],
      [0, 1, 2, 3], "after/before/by/without/instead of + -ing. because ist eine Konjunktion (because of + -ing geht aber).")
match("Match the participle forms and their use.", [["present participle (writing)", "aktive Bedeutung, gleichzeitig"],
      ["past participle (written)", "passive Bedeutung"], ["perfect participle (having written)", "Handlung vorher abgeschlossen"]],
      "Drei Partizipformen, drei Aufgaben.")
match("Match the long and the short versions.", [["the man who is standing there", "the man standing there"],
      ["the car which was stolen", "the car stolen"], ["After he had eaten, …", "Having eaten, …"],
      ["Because she was afraid, …", "Being afraid, …"]], "Participle clauses machen Texte kürzer und eleganter.")
match("Match the prepositions + gerund and the German meanings.", [["by working hard", "indem man hart arbeitet"],
      ["without asking", "ohne zu fragen"], ["instead of waiting", "statt zu warten"], ["before leaving", "bevor man geht"]],
      "Präposition + -ing ersetzt oft einen deutschen Nebensatz oder eine Infinitivgruppe.")
tf("A participle clause must refer to the subject of the main clause.", True,
   "Richtig. Sonst entsteht ein „dangling participle“, und der Satz wird unlogisch.")
tf("„Having finished“ shows that the action happened before the action in the main clause.", True,
   "Richtig: perfect participle = vorzeitig.")
tf("„The film showing yesterday was great.“ is correct.", False,
   "Falsch. Der Film wurde gezeigt (passiv): The film shown yesterday was great.", hint="Zeigt der Film selbst etwas?")
tf("Participle clauses are more typical of written English than of spoken English.", True,
   "Richtig. In Texten wirken sie knapp und elegant; im Gespräch nutzt man eher Nebensätze.")
short("Shorten with a participle clause: „The woman who is wearing a red coat is our new teacher.“",
      ["The woman wearing a red coat is our new teacher."], "who is wearing → wearing.", hint="who is wearing → …")
short("Shorten with a participle clause: „Because he didn't feel well, Ben left early.“",
      ["Not feeling well, Ben left early.", "Not feeling well Ben left early."], "Verneinung: Not + -ing.", hint="Not + -ing")
short("Shorten with a participle clause: „After Lea had finished her essay, she went to bed.“",
      ["Having finished her essay, Lea went to bed."], "Vorzeitigkeit: Having + 3. Form.", hint="Having + 3. Form")
short("Shorten with a participle clause: „The houses which were built in 1900 are protected.“",
      ["The houses built in 1900 are protected."], "Passiver Relativsatz → past participle.", hint="passiv → 3. Form")
order("Put the words in the right order.", ["Having", "missed", "the", "bus", "Mia", "walked", "to", "school"],
      "Having + 3. Form, dann der Hauptsatz.")
order("Put the words in the right order.", ["The", "boy", "playing", "the", "guitar", "is", "my", "brother"],
      "Partizip direkt nach dem Nomen, auf das es sich bezieht.")
free("Describe a photo from a holiday or school trip in 4 sentences. Use at least three participle clauses.",
     "Standing on the bridge, we could see the whole city. The boat passing under the bridge was full of tourists. "
     "Having walked for hours, we were really tired. The photo taken by my friend shows us laughing.",
     ["mindestens drei participle clauses", "richtige Partizipform (aktiv/passiv/vorzeitig)", "Partizip bezieht sich auf das Subjekt"])
gap("Fill in the right form: The bus ___ (leave) at 7:15 is always full.", ["leaving"], "The bus which leaves → the bus leaving.",
    "aktiv → -ing")
gap("Fill in the right form: ___ (shock) by the news, Lea couldn't say a word.", ["Shocked"],
    "past participle: Sie wurde von der Nachricht geschockt (passiv).", "Wurde sie geschockt oder schockte sie?")
gap("Fill in the right form: ___ (live) in London for years, Ben knows the city very well.", ["Having lived"],
    "Having + 3. Form: Weil er jahrelang dort gelebt hat …", "vorher und über längere Zeit")
mc("Choose the right form: The money ___ last week has not been found.", ["stolen", "stealing", "stole", "having stolen"], 0,
   "Das Geld wurde gestohlen: past participle.")
mc("Choose the right form: ___ the answer, Jonas put up his hand.", ["Knowing", "Known", "Know", "To knowing"], 0,
   "Knowing = Da er die Antwort wusste …")
mc("Which conjunction can be used together with a participle?", ["while", "despite", "because of", "during"], 0,
   "while/when/after/before + -ing: while waiting, when leaving.")
tf("„Seen from space, the earth looks blue.“ is correct.", True, "Richtig. Die Erde wird gesehen: past participle.")
tf("„Having eaten“ and „After eating“ can have the same meaning.", True, "Richtig. Beide zeigen eine vorher abgeschlossene Handlung.")
cloze("Complete with participles: The students ___ (wait) outside were cold. The door ___ (lock) by the caretaker didn't open.",
      [["waiting"], ["locked"]], "aktiv → waiting; passiv → locked.", "aktiv oder passiv?", exact=True)

# ================================================================== infinitive (9/10)
topic("infinitive")
for sent, ans, why in [
        ("My parents want me ___ (help) in the garden.", ["to help"], "want + Objekt + to-Infinitiv: want somebody to do something."),
        ("The teacher made us ___ (write) the text again.", ["write"], "make + Objekt + Infinitiv ohne to: make somebody do something."),
        ("Mia's parents let her ___ (go) to the concert.", ["go"], "let + Objekt + Infinitiv ohne to: let somebody do something."),
        ("Do you know how ___ (use) this app?", ["to use"], "Fragewort + to-Infinitiv: how to use = wie man … benutzt."),
        ("The water is too cold ___ (swim) in.", ["to swim"], "too + Adjektiv + to-Infinitiv: zu kalt, um darin zu schwimmen."),
        ("Ben isn't old enough ___ (drive) a car.", ["to drive"], "Adjektiv + enough + to-Infinitiv."),
        ("I remember ___ (visit) London when I was little.", ["visiting"],
         "remember + -ing = sich an etwas erinnern, das man früher gemacht hat."),
        ("Please remember ___ (lock) the door when you leave.", ["to lock"],
         "remember + to-Infinitiv = daran denken, etwas (später) zu tun."),
        ("On the way home we stopped ___ (buy) some bread.", ["to buy"],
         "stop + to-Infinitiv = anhalten, um etwas zu tun."),
        ("Jonas stopped ___ (eat) sweets because of his teeth.", ["eating"], "stop + -ing = mit etwas aufhören."),
        ("I'll never forget ___ (meet) my favourite singer last summer.", ["meeting"],
         "forget + -ing = ein Erlebnis aus der Vergangenheit vergessen."),
        ("Lea forgot ___ (call) her grandma, so she called her the next morning.", ["to call"],
         "forget + to-Infinitiv = vergessen, etwas zu tun (es wurde nicht gemacht)."),
        ("We can't afford ___ (buy) a new car this year.", ["to buy"], "afford + to-Infinitiv."),
        ("They are planning ___ (travel) to Ireland in the summer.", ["to travel"], "plan + to-Infinitiv."),
        ("Ben suggested ___ (go) to the cinema.", ["going"], "suggest + -ing (oder suggest that …), nie suggest to go."),
        ("I'd like you ___ (meet) my friend Lea.", ["to meet"], "would like + Objekt + to-Infinitiv."),
        ("It's important for young people ___ (learn) how to manage money.", ["to learn"],
         "It's + Adjektiv + for somebody + to-Infinitiv."),
        ("Lea saved money in order ___ (buy) a new bike.", ["to buy"], "in order to = um … zu (Zweck)."),
        ("Mia avoided ___ (answer) the question.", ["answering"], "avoid + -ing."),
        ("They agreed ___ (meet) at six.", ["to meet"], "agree + to-Infinitiv."),
        ("My brother keeps ___ (borrow) my headphones.", ["borrowing"], "keep + -ing = etwas immer wieder tun."),
        ("The test was easy ___ (understand).", ["to understand"], "Adjektiv + to-Infinitiv: easy to understand."),
        ("Ben was the first student ___ (finish) the test.", ["to finish"], "the first/last/only + to-Infinitiv: der Erste, der …")]:
    gap("Fill in the right form (to-infinitive, infinitive without to or -ing): " + sent, ans, why,
        "Welches Verb steht davor? Manche Verben verlangen -ing, andere to + Grundform.")
mc("Which sentence is correct?", ["She made me laugh.", "She made me to laugh.", "She made me laughing.", "She made to me laugh."], 0,
   "make + Objekt + Grundform ohne to.")
mc("Which sentence is correct?", ["I'd like you to help me.", "I'd like that you help me.", "I'd like you help me.",
   "I'd like you helping me."], 0, "Deutsch „Ich möchte, dass du …“ → I'd like you to … (kein that-Satz).", "Kein „that“!")
mc("Which sentence is correct?", ["My mum wants me to tidy my room.", "My mum wants that I tidy my room.",
   "My mum wants me tidy my room.", "My mum wants I tidy my room."], 0, "want somebody to do something.")
mc("Choose the right form: I used to ___ in Erfurt, but now I live in Gera.", ["live", "living", "lived", "to live"], 0,
   "used to + Grundform = früher (aber heute nicht mehr).", hint="used to + Grundform")
mc("What does „I stopped to talk to Lea.“ mean?", ["Ich blieb stehen, um mit Lea zu sprechen.", "Ich hörte auf, mit Lea zu sprechen.",
   "Ich wollte nie mit Lea sprechen.", "Ich spreche oft mit Lea."], 0, "stop + to-Infinitiv = anhalten, um …", hint="stop + to = anhalten, um …")
mc("What does „I remember locking the door.“ mean?", ["Ich erinnere mich, dass ich die Tür abgeschlossen habe.",
   "Ich denke daran, die Tür abzuschließen.", "Ich habe vergessen, die Tür abzuschließen.", "Ich schließe nie die Tür ab."], 0,
   "remember + -ing = Erinnerung an etwas Vergangenes.", hint="remember + -ing = Erinnerung")
mc("Choose the right form: Lea didn't know what ___.", ["to say", "saying", "say", "said"], 0, "Fragewort + to-Infinitiv: what to say.")
mc("Choose the right form: This box is too heavy for me ___.", ["to carry", "carrying", "carry", "for carrying it"], 0,
   "too + Adjektiv + for + Person + to-Infinitiv.")
mc("Choose the right form: We went to the library ___ for the test.", ["to study", "for studying", "for study", "studying"], 0,
   "Zweck: to-Infinitiv (um zu). Nicht: for + -ing bei einem Zweck einer Person.", "Deutsch: um zu lernen")
mc("Choose the right form: Would you mind ___ the window?", ["opening", "to open", "open", "to opening"], 0,
   "mind + -ing.")
mc("Choose the right form: The police officer let us ___.", ["go", "to go", "going", "went"], 0, "let + Objekt + Grundform ohne to.")
mc("Choose the right form: Mia was made ___ the classroom.", ["to clean", "clean", "cleaning", "cleaned"], 0,
   "Im Passiv bekommt make das to zurück: She was made to clean …", hint="Im Passiv kommt das to zurück.")
multi("Which verbs are followed by the to-infinitive?", ["decide", "hope", "refuse", "enjoy", "avoid"], [0, 1, 2],
      "decide, hope, refuse, promise, agree + to-Infinitiv. enjoy, avoid, mind, suggest + -ing.")
multi("Which verbs are followed by an object + infinitive without „to“?", ["make", "let", "want", "ask", "tell"], [0, 1],
      "make und let + Grundform ohne to. want, ask, tell + Objekt + to-Infinitiv.")
match("Match the sentences and their meanings.", [["I stopped smoking.", "Ich habe mit dem Rauchen aufgehört."],
      ["I stopped to smoke.", "Ich habe angehalten, um zu rauchen."], ["I remember posting the letter.", "Ich weiß noch, dass ich den Brief eingeworfen habe."],
      ["Remember to post the letter.", "Denk daran, den Brief einzuwerfen."]],
      "Bei stop, remember, forget, try ändert sich die Bedeutung je nach Form.")
match("Match the verbs and the forms that follow.", [["enjoy", "+ -ing"], ["decide", "+ to-infinitive"],
      ["let", "+ object + infinitive without to"], ["want", "+ object + to-infinitive"]], "Diese Muster muss man mit dem Verb lernen.")
tf("After „make“ and „let“ you use the infinitive without „to“.", True, "Richtig: They made us wait. Let me help you.")
tf("„I suggest to go home.“ is correct.", False, "Falsch. suggest + -ing: I suggest going home (oder I suggest that we go home).", hint="suggest + -ing")
tf("„I forgot to feed the cat.“ means that the cat wasn't fed.", True, "Richtig. forget + to = es wurde nicht gemacht.")
tf("„Ben is the youngest player to score in this league.“ is correct.", True,
   "Richtig. Nach the first/last/youngest/only folgt oft ein to-Infinitiv.")
cloze("Complete: Lea asked her brother ___ ___ (not / tell) anyone.", [["not"], ["to tell"]],
      "Verneinter Infinitiv: not to + Grundform.", "not steht vor to", exact=True)
cloze("Complete: Ben is saving money ___ ___ he can buy a new laptop.", [["so"], ["that"]],
      "so that + Satz: damit (Zweck mit eigenem Subjekt).", exact=True)
short("Translate: „Meine Eltern wollen, dass ich Medizin studiere.“", ["My parents want me to study medicine."],
      "wollen, dass → want somebody to do something.", hint="want + Person + to")
short("Translate: „Ich weiß nicht, was ich tun soll.“", ["I don't know what to do."], "Fragewort + to-Infinitiv.")
short("Translate: „Der Lehrer ließ uns früher gehen.“", ["The teacher let us go early.", "The teacher let us leave early.",
      "The teacher let us go earlier.", "The teacher let us leave earlier."], "let + Objekt + Grundform ohne to.", hint="let + Person + Grundform")
short("Combine with „too … to“: „The film was very scary. Mia couldn't watch it.“", ["The film was too scary for Mia to watch.",
      "The film was too scary for Mia to watch it."], "too + Adjektiv + for + Person + to-Infinitiv. Das it am Ende fällt meist weg.")
order("Put the words in the right order.", ["Could", "you", "tell", "me", "how", "to", "get", "to", "the", "station"],
      "tell somebody how to do something.")
order("Put the words in the right order.", ["Her", "parents", "didn't", "let", "her", "stay", "out", "late"],
      "let + Objekt + Grundform.")
free("Give advice to a new student at your school: Write 4 sentences using „remember to“, „make sure to“, „how to“ and „let“.",
     "Remember to bring your PE kit on Tuesdays. Make sure to check the timetable every morning. "
     "Ask a classmate how to use the school app. The teachers usually let you sit with your friends.",
     ["remember to / make sure to richtig", "how to + Grundform", "let + Objekt + Grundform ohne to"])
tf("„She let me to use her laptop.“ is correct.", False, "Falsch. let + Grundform ohne to: She let me use her laptop.")
mc("Choose the right form: I'm not sure ___.", ["what to do", "what doing", "what do", "to what do"], 0,
   "Fragewort + to-Infinitiv.")

# ================================================================== reported9 (9/10)
topic("reported9")
for sent, ans, why in [
        ("„Where do you live?“ → She asked me where I ___.", ["lived"],
         "Indirekte Frage: Fragewort + Subjekt + Verb (ohne do), Zeitform eine Stufe zurück: live → lived."),
        ("„Are you hungry?“ → He asked me ___ I was hungry.", ["if", "whether"], "Ja/Nein-Frage → if oder whether."),
        ("„Close the window, please.“ → The teacher asked Ben ___ close the window.", ["to"],
         "Bitten und Aufforderungen: ask/tell + Person + to-Infinitiv."),
        ("„Have you seen my keys?“ → Lea asked me if I ___ her keys.", ["had seen"],
         "present perfect → past perfect."),
        ("„What will you do after school?“ → She asked me what I ___ do after school.", ["would"], "will → would."),
        ("„I'm sorry I lied.“ → Jonas admitted ___ (lie).", ["lying", "having lied"], "admit + -ing."),
        ("„I'll help you with the project.“ → Mia promised ___ (help) me with the project.", ["to help"],
         "promise + to-Infinitiv."),
        ("„I didn't take the money.“ → The boy denied ___ (take) the money.", ["taking", "having taken"], "deny + -ing."),
        ("„Why don't we go to the beach?“ → Ben suggested ___ (go) to the beach.", ["going"], "suggest + -ing."),
        ("„You should see a doctor.“ → My friend advised me ___ (see) a doctor.", ["to see"], "advise + Person + to-Infinitiv."),
        ("„Shall I carry your bag?“ → He offered ___ (carry) my bag.", ["to carry"], "offer + to-Infinitiv."),
        ("„I won't wear that jacket!“ → Lea refused ___ (wear) that jacket.", ["to wear"], "refuse + to-Infinitiv."),
        ("„Be careful, the floor is wet.“ → She warned us that the floor ___ wet.", ["was"], "is → was (backshift)."),
        ("„We met here yesterday.“ → She said that they had met there ___.", ["the day before", "the previous day"],
         "yesterday → the day before / the previous day."),
        ("„I'm leaving tomorrow.“ → He said he was leaving ___.", ["the next day", "the following day"],
         "tomorrow → the next day / the following day."),
        ("„Can you swim?“ → The coach asked me if I ___ swim.", ["could"], "can → could."),
        ("„When did the film start?“ → Ben wanted to know when the film ___.", ["had started", "started"],
         "simple past → past perfect (in der gesprochenen Sprache bleibt oft das simple past).")]:
    gap("Complete the reported speech: " + sent, ans, why, "backshift: eine Zeitform zurück; Ort und Zeit anpassen")
cloze("Complete: „Don't touch the cake!“ → Mum told us ___ ___ touch the cake.", [["not"], ["to"]],
      "Verneinte Aufforderung: tell somebody not to do something.", exact=True)
cloze("Complete: „Why are you crying?“ → She asked me why I ___ ___.", [["was"], ["crying"]],
      "present progressive → past progressive; Wortstellung wie im Aussagesatz.", exact=True)
mc("Which reported question is correct?", ["She asked me where I was going.", "She asked me where was I going.",
   "She asked me where did I go.", "She asked me where am I going."], 0,
   "In indirekten Fragen steht das Subjekt vor dem Verb, wie im Aussagesatz.", "Keine Fragewortstellung!")
mc("Which reported question is correct?", ["He wanted to know if I liked pizza.", "He wanted to know did I like pizza.",
   "He wanted to know if did I like pizza.", "He wanted to know do I like pizza."], 0, "if + Subjekt + Verb, ohne do/did.")
mc("„I didn't do it!“ said Tom. → Tom ___ breaking the window.", ["denied", "admitted", "suggested", "promised"], 0,
   "deny = abstreiten.", hint="abstreiten")
mc("„Yes, it was me. I ate the last biscuit.“ → Ben ___ eating the last biscuit.", ["admitted", "denied", "refused", "offered"], 0,
   "admit = zugeben.", hint="zugeben")
mc("„Don't go near the edge!“ → The guide ___ us not to go near the edge.", ["warned", "suggested", "admitted", "offered"], 0,
   "warn somebody not to do something = jemanden warnen.")
mc("„Let's order pizza.“ → Lea ___ ordering pizza.", ["suggested", "told", "asked", "promised"], 0, "Let's … → suggest + -ing.", hint="vorschlagen")
mc("„I'll be there at eight.“ → He ___ to be there at eight.", ["promised", "suggested", "denied", "admitted"], 0,
   "Ein Versprechen: promise + to-Infinitiv.", hint="versprechen")
mc("„The earth goes round the sun.“ → The teacher explained that the earth ___ round the sun.", ["goes", "has gone", "had gone",
   "is going"], 0, "Allgemeine Wahrheiten müssen nicht zurückversetzt werden.", "Ist es immer noch wahr?")
mc("„I live in Gera.“ (Mia said this five minutes ago and still lives there.) → Mia said she ___ in Gera.",
   ["lives", "will live", "had lived", "has lived"], 0,
   "Ist die Aussage noch aktuell und das Einleitungsverb im past, kann die Zeitform bleiben (lives); lived wäre auch möglich.")
mc("Which word do you use for a reported yes/no question?", ["if", "that", "what", "which"], 0, "if oder whether.")
multi("Which reporting verbs are followed by „to“ + infinitive?", ["promise", "refuse", "offer", "suggest", "deny"], [0, 1, 2],
      "promise/refuse/offer/agree + to. suggest/deny/admit + -ing.")
multi("Which sentences are correct?", ["She told me to wait.", "She said me to wait.", "She asked me where I lived.",
      "He said that he was tired.", "He told that he was tired."], [0, 2, 3],
      "tell + Person (told me), say ohne Person (said that). „said me“ und „told that“ sind falsch.")
match("Match the direct and the reported time and place expressions.", [["now", "then"], ["today", "that day"],
      ["yesterday", "the day before"], ["tomorrow", "the next day"], ["here", "there"], ["ago", "before"]],
      "Wenn man später berichtet, passt man Zeit und Ort an.")
match("Match the direct and reported tenses.", [["simple present", "simple past"], ["present perfect", "past perfect"],
      ["will", "would"], ["can", "could"], ["present progressive", "past progressive"]], "backshift of tenses.")
match("Match the direct speech and the reporting verb.", [["„Sorry, I broke it.“", "apologise"], ["„Watch out!“", "warn"],
      ["„I'll call you.“", "promise"], ["„No, I won't do it.“", "refuse"]], "Reporting verbs fassen zusammen, wie etwas gesagt wurde.")
tf("In reported questions you don't use do, does or did.", True, "Richtig: He asked where I lived (nicht: where did I live).")
tf("„She said me that she was tired.“ is correct.", False, "Falsch. say ohne Person: She said that … oder She told me that …", hint="say oder tell?")
tf("After „ask“ in reported commands you use the to-infinitive: „He asked me to help.“", True, "Richtig.")
tf("„tomorrow“ always changes to „the next day“, even if you report it on the same day.", False,
   "Falsch. Berichtet man noch am selben Tag, bleibt tomorrow tomorrow. Die Änderung hängt von der Situation ab.")
short("Report the question: „Do you play an instrument?“ Lea asked Ben …", ["Lea asked Ben if he played an instrument.",
      "Lea asked Ben whether he played an instrument."], "Ja/Nein-Frage → if/whether, do play → played.", hint="if/whether + Subjekt + Verb")
short("Report the question: „Where have you been?“ Mum asked me …", ["Mum asked me where I had been."],
      "present perfect → past perfect; Subjekt vor dem Verb.")
short("Report the command: „Put your phones away!“ The teacher told us …", ["The teacher told us to put our phones away.",
      "The teacher told us to put away our phones."], "tell + Person + to-Infinitiv; your → our.", hint="told us to …")
short("Report: „I can't come to the party.“ Jonas said …", ["Jonas said that he couldn't come to the party.",
      "Jonas said he couldn't come to the party."], "can't → couldn't; I → he.", hint="can't → couldn't")
order("Put the words in the right order.", ["She", "asked", "me", "what", "time", "the", "train", "left"],
      "Fragewort, dann Subjekt + Verb.")
order("Put the words in the right order.", ["The", "doctor", "advised", "him", "not", "to", "eat", "so", "much", "sugar"],
      "advise + Person + not to + Grundform.")
free("You interviewed a classmate about their plans for the future. Report the interview in 4–5 sentences (questions and answers).",
     "I asked Ben what he wanted to do after school. He said that he wanted to become a nurse. I asked him if he had already done "
     "work experience. He told me that he had worked in a hospital for two weeks. He promised to send me some photos.",
     ["indirekte Fragen mit richtiger Wortstellung", "backshift der Zeitformen", "Pronomen angepasst", "verschiedene reporting verbs"])
gap("Complete the reported speech: „I have finished my essay.“ → Mia said that she ___ her essay.", ["had finished"],
    "present perfect → past perfect.", "backshift")
gap("Complete the reported speech: „I'm working on a project.“ → Ben said that he ___ on a project.", ["was working"],
    "present progressive → past progressive.", "am working → …")
gap("Complete the reported speech: „We went to Rome last summer.“ → They said they had been to Rome ___.",
    ["the summer before", "the previous summer"], "last summer → the summer before / the previous summer.", "Zeitangabe anpassen")
mc("„Could you lend me your bike?“ → Lea asked me ___ her my bike.", ["to lend", "lend", "lending", "if lend"], 0,
   "Bitte: ask somebody to do something.")
mc("„Where is the station?“ → The tourist asked ___.", ["where the station was", "where was the station",
   "where the station is it", "where did the station be"], 0, "Indirekte Frage: Subjekt + Verb.")
mc("„You broke my phone!“ → She ___ me of breaking her phone.", ["accused", "suggested", "promised", "offered"], 0,
   "accuse somebody of + -ing = beschuldigen.")
tf("„He asked me where did I live.“ is correct.", False, "Falsch. Richtig: He asked me where I lived.")
short("Report: „I will call you tomorrow.“ (reported a week later) Ben said …", ["Ben said that he would call me the next day.",
      "Ben said he would call me the next day.", "Ben said that he would call me the following day.",
      "Ben said he would call me the following day."], "will → would, tomorrow → the next day, you → me.")

# ================================================================== linking (9/10)
topic("linking")
for sent, ans, why in [
        ("___ it was raining, we went for a walk.", ["Although", "Even though", "Though"],
         "Gegensatz mit Nebensatz: although/even though + Subjekt + Verb."),
        ("We went for a walk ___ the rain.", ["despite", "in spite of"], "Gegensatz mit Nomen: despite / in spite of + Nomen."),
        ("___ having a cold, Jonas played in the match.", ["Despite", "In spite of"], "despite / in spite of + -ing."),
        ("The match was cancelled ___ the storm.", ["because of", "due to"], "Grund mit Nomen: because of / due to + Nomen."),
        ("Lea saved money ___ she could buy a new phone.", ["so that"], "so that + Subjekt + Verb = damit (Zweck)."),
        ("Take an umbrella ___ it rains.", ["in case"], "in case = für den Fall, dass."),
        ("You can borrow my bike ___ you bring it back tonight.", ["as long as", "if", "provided that", "providing that", "provided"],
         "Bedingung: as long as / provided that = vorausgesetzt, dass."),
        ("I'll call you ___ I get home.", ["as soon as", "when", "once", "after"], "Zeit: as soon as = sobald."),
        ("The film was very long. ___, it was never boring.", ["However", "Nevertheless", "Nonetheless", "Still"],
         "Gegensatz zum vorigen Satz: However, … (mit Komma am Satzanfang)."),
        ("Ben missed the bus. ___, he was late for school.", ["Therefore", "As a result", "Consequently", "So"],
         "Folge: therefore / as a result / consequently."),
        ("Mia loves maths, ___ her brother prefers languages.", ["whereas", "while", "but"],
         "Vergleich mit Gegensatz: whereas / while."),
        ("The hotel was cheap. ___, it was close to the beach.", ["Moreover", "Furthermore", "In addition", "What's more", "Also"],
         "Zusätzliches Argument: moreover / furthermore / in addition."),
        ("We stayed inside ___ it was too hot.", ["because", "as", "since"], "Grund mit Nebensatz: because / as / since + Subjekt + Verb."),
        ("You won't pass the test ___ you study.", ["unless"], "unless = if not."),
        ("___ I was waiting for the bus, I read the news.", ["While", "As", "When"], "Gleichzeitigkeit: while + Verlaufsform."),
        ("Many people use social media every day. ___, Lea spends three hours a day on her phone.", ["For example", "For instance"],
         "Ein Beispiel anführen: for example / for instance."),
        ("___, I think school uniforms have more advantages than disadvantages.", ["In conclusion", "To sum up", "All in all",
                                                                                   "To conclude", "Overall"],
         "Schlussfolgerung am Ende eines Textes.")]:
    cloze("Fill in a suitable linking word: " + sent, [ans], why, "Gegensatz, Grund, Folge, Zweck, Zeit oder Bedingung?")
mc("Which linking word expresses a contrast?", ["although", "because", "so that", "as soon as"], 0, "although = obwohl (Gegensatz).", hint="obwohl")
mc("Which linking word expresses a result?", ["therefore", "although", "whereas", "in case"], 0, "therefore = deshalb (Folge).", hint="deshalb")
mc("Which linking word expresses a purpose?", ["so that", "despite", "however", "whereas"], 0, "so that = damit (Zweck).", hint="damit")
mc("Which sentence is correct?", ["Despite the bad weather, we had fun.", "Despite the weather was bad, we had fun.",
   "Although the bad weather, we had fun.", "Despite of the bad weather, we had fun."], 0,
   "despite + Nomen (ohne of); although + Satz.", "despite oder although?")
mc("Which sentence is correct?", ["Although it was late, we kept talking.", "Despite it was late, we kept talking.",
   "In spite it was late, we kept talking.", "However it was late, we kept talking."], 0, "although + Subjekt + Verb.")
mc("Which sentence is correct?", ["The trip was cancelled because of the strike.", "The trip was cancelled because the strike.",
   "The trip was cancelled because of there was a strike.", "The trip was cancelled due the strike."], 0,
   "because of + Nomen; because + Satz.")
mc("Which sentence is correct?", ["I'll text you as soon as I arrive.", "I'll text you as soon as I will arrive.",
   "I text you as soon as I will arrive.", "I'll text you as soon I arrive."], 0,
   "Nach Zeitkonjunktionen (when, as soon as, before, after) steht kein will.")
mc("Where does „however“ usually stand when it links two sentences?", ["Am Anfang des zweiten Satzes, gefolgt von einem Komma.",
   "Immer am Ende des ersten Satzes.", "Zwischen Subjekt und Verb ohne Komma.", "Nur in Fragen."], 0,
   "Phones are useful. However, they can be distracting.")
mc("What does „whereas“ mean?", ["während, wohingegen", "weil", "obwohl", "sobald"], 0, "whereas stellt zwei Dinge gegenüber.")
mc("What does „in case“ mean?", ["für den Fall, dass", "im Fall von Regen", "auf jeden Fall", "trotzdem"], 0,
   "Take some money in case you need a taxi.")
mc("Which word introduces an additional argument in a formal text?", ["furthermore", "but", "though", "unless"], 0,
   "furthermore / moreover / in addition = außerdem.")
multi("Which words and phrases express a contrast?", ["however", "although", "whereas", "therefore", "in addition"], [0, 1, 2],
      "therefore = Folge, in addition = Ergänzung.")
multi("Which words and phrases can introduce a reason?", ["because", "as", "since", "unless", "in order to"], [0, 1, 2],
      "as und since können auch „weil, da“ bedeuten. unless = Bedingung, in order to = Zweck.")
match("Match the linking words and their functions.", [["however", "Gegensatz"], ["therefore", "Folge"], ["so that", "Zweck"],
      ["unless", "Bedingung"], ["moreover", "Ergänzung"], ["as soon as", "Zeit"]], "Linking words zeigen, wie Gedanken zusammenhängen.")
match("Match the English and German linking words.", [["although", "obwohl"], ["despite", "trotz"], ["whereas", "wohingegen"],
      ["consequently", "folglich"], ["meanwhile", "inzwischen"]], "Gute Texte brauchen abwechslungsreiche Verbindungswörter.")
tf("„despite“ is followed by a noun or an -ing form, not by a full clause.", True,
   "Richtig: despite the rain / despite being tired. Mit Satz: although it rained.")
tf("„In spite of“ and „despite“ mean the same.", True, "Richtig. Aber: in spite of (mit of), despite (ohne of).")
tf("„Therefore“ introduces a reason.", False, "Falsch. therefore führt eine Folge ein (deshalb). Grund: because.", hint="therefore = deshalb")
tf("You can use „although“ and „but“ in the same sentence: „Although it was cold, but we swam.“", False,
   "Falsch. Im Englischen nur eins von beiden: Although it was cold, we swam. / It was cold, but we swam.")
short("Combine with „although“: „Ben was tired. He finished his homework.“", ["Although Ben was tired, he finished his homework.",
      "Ben finished his homework although he was tired.", "Although he was tired, Ben finished his homework."],
      "although + Satz; mit Komma, wenn der Nebensatz vorne steht.", hint="although + Satz")
short("Combine with „despite“: „It was raining. The match went on.“", ["Despite the rain, the match went on.",
      "The match went on despite the rain.", "Despite the rain the match went on."], "despite + Nomen: despite the rain.", hint="despite + Nomen")
short("Combine with „so that“: „Lea spoke slowly. Everyone could understand her.“",
      ["Lea spoke slowly so that everyone could understand her.", "Lea spoke slowly, so that everyone could understand her."],
      "so that = damit.", hint="so that + Subjekt + could")
order("Put the parts of an argumentative text in the right order.", ["introduction", "first argument", "second argument",
      "counter-argument", "conclusion"], "Einleitung, Argumente, Gegenargument, Schluss.")
order("Put the linking words in the typical order of an argument.", ["First of all", "Secondly", "Moreover", "On the other hand",
      "In conclusion"], "Aufzählung, Ergänzung, Gegenposition, Fazit.")
order("Put the words in the right order.", ["We", "stayed", "at", "home", "because", "of", "the", "storm"],
      "because of + Nomen.")
free("Should mobile phones be allowed in class? Write a short argumentative paragraph (5–6 sentences) with at least five different linking words.",
     "First of all, phones can be useful for research in class. Moreover, many apps help students to learn vocabulary. "
     "However, phones can also be very distracting. Some students chat with friends instead of listening, so they miss important information. "
     "In conclusion, I think phones should only be allowed when the teacher says so.",
     ["mindestens fünf verschiedene linking words", "klarer Aufbau mit Argumenten und Gegenargument", "Fazit am Ende"])
mc("Choose the right word: ___ the fact that it was expensive, Mia bought the jacket.", ["Despite", "Although", "However", "Because"],
   0, "despite the fact that + Satz (aber: although + Satz direkt).")
mc("Choose the right word: Lea studied hard. ___, she passed the exam with an A.", ["As a result", "Although", "Despite", "Unless"],
   0, "Folge: As a result / Therefore.")
mc("Choose the right word: I'll lend you the book ___ you give it back next week.", ["provided that", "although", "whereas",
   "despite"], 0, "provided that = vorausgesetzt, dass (Bedingung).")
mc("Choose the right word: ___ Ben loves football, his sister can't stand it.", ["While", "Because", "So that", "In case"], 0,
   "while kann auch einen Gegensatz ausdrücken (= whereas).")
tf("„Due to“ is followed by a noun: „due to the weather“.", True, "Richtig. Mit Satz: because it rained.")
tf("„Furthermore“ introduces a contrast.", False, "Falsch. furthermore führt ein weiteres Argument ein (außerdem).")
short("Combine with „because of“: „The roads were icy. The bus was late.“", ["Because of the icy roads, the bus was late.",
      "The bus was late because of the icy roads.", "Because of the ice on the roads, the bus was late.",
      "The bus was late because of the ice on the roads."], "because of + Nomen (the icy roads).")
short("Combine with „whereas“: „Ben likes summer. Lea prefers winter.“", ["Ben likes summer, whereas Lea prefers winter.",
      "Ben likes summer whereas Lea prefers winter.", "Whereas Ben likes summer, Lea prefers winter."], "whereas stellt gegenüber.")
match("Match the sentence halves.", [["Take a jacket", "in case it gets cold."], ["I passed the test", "although I was nervous."],
      ["She whispered", "so that nobody could hear her."], ["We'll go out", "as soon as the rain stops."]],
      "Achte auf die Bedeutung der Konnektoren.")

# ================================================================== vocab910 (9/10)
topic("vocab910")
for de, en, note in [("Bewerbung", ["application", "job application"], "to apply for a job – an application."),
                     ("Lebenslauf (britisch)", ["CV", "curriculum vitae"], "britisch CV (curriculum vitae), amerikanisch résumé."),
                     ("Vorstellungsgespräch", ["job interview", "interview"], "interview = Vorstellungsgespräch oder Interview."),
                     ("Schülerpraktikum (britisch)", ["work experience"], "In Großbritannien heißt das Schülerpraktikum work experience."),
                     ("Ausbildung (Lehre)", ["apprenticeship", "vocational training"], "an apprentice = ein Auszubildender."),
                     ("Arbeitgeber", ["employer"], "employer (Arbeitgeber) – employee (Arbeitnehmer)."),
                     ("arbeitslos", ["unemployed", "jobless", "out of work"], "unemployment = Arbeitslosigkeit."),
                     ("Gehalt", ["salary"], "salary (Monatsgehalt), wage(s) (Lohn, oft pro Stunde)."),
                     ("Fähigkeit, Fertigkeit", ["skill", "ability"], "language skills, computer skills."),
                     ("Gesellschaft", ["society"], "society – social – sociology."),
                     ("Menschenrechte", ["human rights"], "the Universal Declaration of Human Rights (1948)."),
                     ("Einwanderung", ["immigration"], "immigration (Einwanderung), emigration (Auswanderung), migration."),
                     ("Wahl (politisch)", ["election"], "general election = Parlamentswahl; to vote = wählen."),
                     ("Künstliche Intelligenz", ["artificial intelligence", "AI"], "artificial intelligence, kurz AI."),
                     ("Vorurteil", ["prejudice"], "prejudice: Achte auf die Schreibung pre-ju-dice."),
                     ("Gleichberechtigung", ["equality", "equal rights", "gender equality"], "equal = gleich, equality = Gleichheit."),
                     ("ehrenamtliche Arbeit", ["voluntary work", "volunteering", "volunteer work"], "a volunteer = ein Freiwilliger."),
                     ("Werbung (allgemein)", ["advertising"], "advertising (Werbung allgemein), an advertisement (eine Anzeige).")]:
    spell(f"Translate into English: „{de}“", en, note, "Achte auf die genaue Schreibweise.")
match("Match the formal and informal expressions.", [["Dear Sir or Madam", "Hi there"], ["I would like to apply for", "I want"],
      ["I look forward to hearing from you.", "Write back soon!"], ["Yours faithfully", "Love"], ["receive", "get"]],
      "Formelle Briefe und Bewerbungen brauchen formelle Sprache.")
match("Match the collocations.", [["make", "a decision"], ["do", "research"], ["take", "responsibility"], ["gain", "experience"],
      ["raise", "awareness"]], "Kollokationen: Wörter, die oft zusammen vorkommen.")
match("Match the words and definitions.", [["employee", "a person who works for a company"],
      ["employer", "a person or company that gives people work"], ["applicant", "a person who applies for a job"],
      ["colleague", "a person you work with"], ["customer", "a person who buys goods or services"]], "Wortschatz Arbeitswelt.")
match("Match the media words and their meanings.", [["fake news", "false information presented as news"],
      ["algorithm", "rules a computer uses to choose content"], ["influencer", "a person paid to promote products online"],
      ["privacy", "the right to keep personal data to yourself"]], "Wortschatz Medien.")
mc("How do you end a formal letter that begins with „Dear Sir or Madam“ (British English)?", ["Yours faithfully", "Yours sincerely",
   "Love", "Cheers"], 0, "Name unbekannt (Dear Sir or Madam) → Yours faithfully. Name bekannt (Dear Ms Smith) → Yours sincerely.",
   "Kennst du den Namen?")
mc("How do you end a formal letter that begins with „Dear Mr Brown“ (British English)?", ["Yours sincerely", "Yours faithfully",
   "Best wishes, mate", "See you"], 0, "Name bekannt → Yours sincerely.", hint="Kennst du den Namen?")
mc("Which sentence is suitable for a job application?", ["I am writing to apply for the position of trainee.",
   "Hey, I want that job!", "Gimme the job, please.", "Your job looks cool, so here I am."], 0,
   "In Bewerbungen schreibt man formell und ohne Kurzformen.", hint="formell, ohne Umgangssprache")
mc("Where does the UK Parliament meet?", ["in the Palace of Westminster", "in Buckingham Palace", "in the Tower of London",
   "in Downing Street"], 0, "Das Parlament tagt im Palace of Westminster. 10 Downing Street ist der Amtssitz des Premierministers.")
mc("What are the two houses of the US Congress?", ["the Senate and the House of Representatives", "the House of Commons and the House of Lords",
   "the White House and the Senate", "the Supreme Court and the Senate"], 0,
   "Congress = Senate + House of Representatives. House of Commons/Lords gibt es in Großbritannien.")
mc("Who is the head of government in the United Kingdom?", ["the Prime Minister", "the King", "the President", "the Speaker"], 0,
   "Der Monarch ist Staatsoberhaupt; die Regierung führt der Prime Minister.")
mc("What does „unemployment rate“ mean?", ["Arbeitslosenquote", "Arbeitszeit", "Einstellungsquote", "Stundenlohn"], 0,
   "rate = Quote, Rate; unemployment = Arbeitslosigkeit.")
mc("False friend: What does „undertaker“ mean?", ["Bestatter(in)", "Unternehmer(in)", "Unterhändler(in)", "Untermieter(in)"], 0,
   "undertaker = Bestatter; Unternehmer = entrepreneur / business owner.", "Nicht „Unternehmer“!")
mc("False friend: What does „sensible“ mean?", ["vernünftig", "sensibel", "empfindlich", "sinnlos"], 0,
   "sensible = vernünftig; sensibel = sensitive.", hint="Nicht „sensibel“!")
mc("False friend: What does „actual“ mean?", ["tatsächlich, eigentlich", "aktuell", "aktiv", "alt"], 0,
   "actual = tatsächlich; aktuell = current, up-to-date.", hint="Nicht „aktuell“!")
mc("False friend: What does „brave“ mean?", ["mutig", "brav", "braun", "breit"], 0, "brave = mutig; brav = good, well-behaved.", hint="Nicht „brav“!")
mc("Which word describes a person who can work well with others?", ["a team player", "a lone wolf", "a couch potato",
   "a know-all"], 0, "team player = teamfähig – wichtig in Bewerbungen.")
multi("Which skills are often called „soft skills“?", ["teamwork", "communication", "reliability", "typing speed", "driving licence"],
      [0, 1, 2], "Soft skills sind persönliche und soziale Fähigkeiten; typing speed und ein Führerschein sind eher hard skills.")
multi("Which documents are usually part of a job application in the UK?", ["a covering letter", "a CV", "references",
      "a school timetable", "a passport photo on every page"], [0, 1, 2],
      "covering letter (Anschreiben), CV, references (Referenzen). Ein Foto ist in GB und den USA unüblich.")
tf("In British and American job applications, a photo is usually expected.", False,
   "Falsch. Fotos sind dort unüblich, um Diskriminierung zu vermeiden.")
tf("„Yours faithfully“ is used when you know the name of the person you are writing to.", False,
   "Falsch. Name bekannt → Yours sincerely; Name unbekannt → Yours faithfully.")
tf("Contractions like „I'm“ or „don't“ should be avoided in formal letters.", True,
   "Richtig. In formellen Texten schreibt man I am, do not.")
tf("The King is the head of state in the United Kingdom.", True, "Richtig. Seit 2022 ist Charles III. König und Staatsoberhaupt.")
short("Word formation: Make a noun from „apply“.", ["application"], "apply – application (Bewerbung) – applicant (Bewerber).", exact=True, hint="-ation")
short("Word formation: Make a noun from „responsible“.", ["responsibility"], "-ible → -ibility: responsible – responsibility.", exact=True, hint="-ibility")
short("Word formation: Make an adjective from „reliability“.", ["reliable"], "reliable = zuverlässig.", exact=True, hint="-able")
short("Word formation: Make the opposite of „employed“ with a prefix.", ["unemployed"], "un- + employed.", exact=True)
short("Word formation: Make a noun from „discriminate“.", ["discrimination"], "-ate → -ation.", exact=True, hint="-ation")
cloze("Complete the sentence from a job application: I am writing to ___ for the position of sales assistant which was ___ on your website.",
      [["apply"], ["advertised"]], "apply for a position; advertised = ausgeschrieben.", exact=True)
order("Put the parts of a covering letter in the right order.", ["your address and the date", "Dear Ms Taylor",
      "reason for writing", "your skills and experience", "I look forward to hearing from you.", "Yours sincerely"],
      "Adresse/Datum, Anrede, Anlass, Qualifikationen, Schlusssatz, Grußformel.")
free("Write a short covering letter (5–6 sentences) for a summer job in a café in Brighton.",
     "Dear Sir or Madam, I am writing to apply for the summer job in your café which I saw on your website. I am 16 years old and I "
     "go to a grammar school in Germany. Last year I did work experience in a bakery, so I am used to serving customers. "
     "I am friendly, reliable and I enjoy working in a team. I look forward to hearing from you. Yours faithfully, Lea Schmidt",
     ["formelle Anrede und Grußformel passend", "Anlass, Qualifikationen und Schlusssatz", "formelle Sprache ohne Kurzformen"])
mc("What does „to apply for a job“ mean?", ["sich um eine Stelle bewerben", "eine Stelle kündigen", "eine Stelle anbieten",
   "befördert werden"], 0, "apply for = sich bewerben um.")
mc("What does „to be promoted“ mean?", ["befördert werden", "entlassen werden", "beworben werden", "versetzt werden"], 0,
   "promotion = Beförderung. to be fired / dismissed = entlassen werden.")
tf("A „trainee“ is a person who is learning a job.", True, "Richtig. trainee = Auszubildende(r), Praktikant(in).")
match("Match the job words.", [["full-time", "Vollzeit"], ["part-time", "Teilzeit"], ["shift", "Schicht"], ["deadline", "Abgabetermin"],
      ["overtime", "Überstunden"]], "Wortschatz Arbeitswelt.")

# ################################################################## Qualifikationsphase 11/12
# Lehrplan Kapitel 5 (Qualifikationsphase, gA/eA, Niveau B2/punktuell C1): Textanalyse (Gestaltungsmerkmale, Erzähltechniken,
# Personencharakterisierung), Textsorten und Schreibformen (informierend, argumentierend, analysierend), Mediation,
# sprachliche Mittel gefestigt und vertieft; Themenfelder 1–8 (The individual and society; USA; UK; ein weiteres
# englischsprachiges Land; The Media; The world of work; Global chances and challenges; Science and technology).

# ================================================================== stylistic (11/12)
topic("stylistic")
SD_HINT = "Achte auf Klang, Wiederholung, Vergleich oder Übertreibung."
for ex, opts, why in [
        ("„Peter's purple parrot packed a picnic.“", ["alliteration", "metaphor", "rhetorical question", "hyperbole"],
         "alliteration: Mehrere Wörter beginnen mit demselben Laut (p). Wirkung: einprägsamer Klang, typisch für Slogans."),
        ("„We will fight for our parks. We will fight for our schools. We will fight for our future.“",
         ["anaphora", "simile", "oxymoron", "euphemism"],
         "anaphora: Wiederholung am Anfang aufeinanderfolgender Sätze. Wirkung: Nachdruck, Rhythmus, Wiedererkennung."),
        ("„Her smile was as bright as the sun.“", ["simile", "metaphor", "personification", "anaphora"],
         "simile: Vergleich mit as … as oder like."),
        ("„Time is a thief.“", ["metaphor", "simile", "alliteration", "onomatopoeia"],
         "metaphor: Gleichsetzung ohne like/as – die Zeit „stiehlt“ uns Jahre."),
        ("„The wind whispered through the empty streets.“", ["personification", "simile", "anaphora", "rhetorical question"],
         "personification: Dinge oder Naturerscheinungen bekommen menschliche Eigenschaften (whisper)."),
        ("„I've told you a million times to tidy your room!“", ["hyperbole", "understatement", "simile", "anaphora"],
         "hyperbole: starke Übertreibung, um etwas zu betonen."),
        ("„Do we really want our children to grow up in a polluted world?“", ["rhetorical question", "simile", "oxymoron",
                                                                              "onomatopoeia"],
         "rhetorical question: Eine Frage, auf die keine Antwort erwartet wird. Sie lenkt das Publikum zur gewünschten Meinung."),
        ("„The old door creaked, and somewhere a dog went woof.“", ["onomatopoeia", "metaphor", "rhetorical question", "euphemism"],
         "onomatopoeia: Wörter ahmen Geräusche nach (creak, woof, buzz, bang)."),
        ("„There was a deafening silence in the room.“", ["oxymoron", "simile", "anaphora", "rhetorical question"],
         "oxymoron: zwei Wörter mit gegensätzlicher Bedeutung direkt zusammen (deafening + silence)."),
        ("„Her grandfather passed away last spring.“", ["euphemism", "hyperbole", "alliteration", "simile"],
         "euphemism: Beschönigung eines unangenehmen Themas (passed away statt died)."),
        ("„It's just a scratch,“ said the knight after the battle, with his arm in a sling.",
         ["understatement", "hyperbole", "simile", "anaphora"],
         "understatement: Etwas Ernstes wird absichtlich verharmlost – oft mit humorvoller Wirkung."),
        ("„Wonderful! My train is late again,“ Ben said, rolling his eyes.", ["irony", "simile", "onomatopoeia", "anaphora"],
         "irony: Man sagt das Gegenteil von dem, was man meint."),
        ("„Ask not what your country can do for you – ask what you can do for your country.“ (John F. Kennedy, 1961)",
         ["chiasmus", "simile", "onomatopoeia", "euphemism"],
         "chiasmus: Satzglieder werden über Kreuz wiederholt (country – you / you – country)."),
        ("„It was the best of times, it was the worst of times …“ (Charles Dickens, A Tale of Two Cities, 1859)",
         ["antithesis", "simile", "onomatopoeia", "euphemism"],
         "antithesis: Gegensätze werden in gleich gebauten Satzteilen gegenübergestellt (best – worst)."),
        ("„… government of the people, by the people, for the people …“ (Abraham Lincoln, Gettysburg Address, 1863)",
         ["tricolon", "simile", "euphemism", "onomatopoeia"],
         "tricolon (rule of three): drei gleich gebaute Glieder. Wirkung: rhythmisch, vollständig, leicht zu merken."),
        ("„All the world's a stage …“ (William Shakespeare, As You Like It)", ["metaphor", "simile", "onomatopoeia", "understatement"],
         "metaphor: Die Welt wird mit einer Bühne gleichgesetzt, ohne like oder as."),
        ("„We need doctors, nurses, teachers, engineers, bus drivers and cleaners.“", ["enumeration", "simile", "oxymoron",
                                                                                       "rhetorical question"],
         "enumeration: Aufzählung. Wirkung: zeigt Fülle und Vielfalt."),
        ("„First they ignored the problem, then they argued about it, and in the end they paid the price for it.“",
         ["climax", "simile", "onomatopoeia", "euphemism"],
         "climax: Steigerung von schwächeren zu stärkeren Aussagen."),
        ("„He's a real Romeo – every week he's in love with someone new.“", ["allusion", "simile", "onomatopoeia", "understatement"],
         "allusion: Anspielung auf eine bekannte Figur, Geschichte oder ein Ereignis (Shakespeares Romeo)."),
        ("„Work, work, work – that's all he ever does.“", ["repetition", "simile", "oxymoron", "euphemism"],
         "repetition: dasselbe Wort wird wiederholt, um es zu betonen."),
        ("„Together we can make a difference – all of us, you and me.“", ["inclusive „we“ (personal pronouns)", "simile",
                                                                         "onomatopoeia", "oxymoron"],
         "Das inklusive „we“ schafft Nähe und Gemeinschaft zwischen Redner und Publikum."),
        ("„Shall I compare thee to a summer's day?“ (William Shakespeare, Sonnet 18)", ["rhetorical question", "onomatopoeia",
                                                                                       "euphemism", "understatement"],
         "Der Sprecher stellt eine Frage, auf die er selbst antwortet – sie leitet den Vergleich im Gedicht ein.")]:
    mc("Which stylistic device is used here? " + ex, opts, 0, why, SD_HINT)
for de, en, note in [("Übertreibung", ["hyperbole"], "hyperbole – Betonung auf der zweiten Silbe: hy-PER-bo-le."),
                     ("Vergleich mit „like“ oder „as“", ["simile"], "simile: Her eyes were like stars."),
                     ("Lautmalerei", ["onomatopoeia"], "onomatopoeia – schwierige Schreibung: o-no-ma-to-poe-ia."),
                     ("Wiederholung am Satz- oder Versanfang", ["anaphora"], "anaphora: I have … I have … I have …"),
                     ("Vermenschlichung", ["personification"], "personification: The sun smiled at us."),
                     ("Beschönigung", ["euphemism"], "euphemism: to pass away statt to die."),
                     ("Stabreim (gleicher Anfangslaut)", ["alliteration"], "alliteration: Coca-Cola, Mickey Mouse.")]:
    spell(f"Write the English term for the stylistic device: {de}", en, note, "Ein Fachbegriff, klein geschrieben.")
match("Match the stylistic devices and their typical effects.", [["rhetorical question", "makes the audience think and agree"],
      ["hyperbole", "exaggerates to emphasise a point"], ["euphemism", "makes something unpleasant sound milder"],
      ["alliteration", "creates a catchy sound"], ["enumeration", "shows the number or variety of things"]],
      "In einer Analyse nennt man das Stilmittel, zitiert ein Beispiel und erklärt die Wirkung.")
match("Match the devices and the examples.", [["simile", "as cold as ice"], ["metaphor", "a heart of stone"],
      ["oxymoron", "bittersweet"], ["onomatopoeia", "the clock ticked"], ["personification", "the city never sleeps"]],
      "Vergleich (simile) hat like/as, Metapher nicht.")
match("Match the English terms and the German terms.", [["simile", "Vergleich"], ["metaphor", "Metapher"],
      ["understatement", "Untertreibung"], ["antithesis", "Gegenüberstellung"], ["allusion", "Anspielung"]], "Fachbegriffe der Textanalyse.")
mc("What is the difference between a simile and a metaphor?", ["A simile uses „like“ or „as“, a metaphor doesn't.",
   "A metaphor uses „like“ or „as“, a simile doesn't.", "A simile is always about animals.", "There is no difference."], 0,
   "simile: as brave as a lion; metaphor: He is a lion.", hint="Welches Stilmittel nutzt like oder as?")
mc("Why do politicians often use the rule of three (tricolon)?", ["It sounds complete and is easy to remember.",
   "It makes the speech shorter.", "It hides the speaker's opinion.", "It is required by law."], 0,
   "Drei Glieder wirken rhythmisch und abgeschlossen.")
mc("Which sentence is a correct way to analyse a device?", [
   "The speaker uses a rhetorical question (l. 4) to make the audience think about their own behaviour.",
   "There is a rhetorical question in the text.", "Line 4 is nice.", "The text has many stylistic devices, which is good."], 0,
   "Gute Analyse: Stilmittel benennen + Beleg (Zeile) + Wirkung erklären.", "Benennen, belegen, Wirkung erklären")
mc("Which device is typical of advertising slogans because it is easy to remember?", ["alliteration", "understatement",
   "flashback", "stage direction"], 0, "Alliterationen klingen eingängig: „Best Burgers in Brighton“.")
multi("Which devices work mainly with sound?", ["alliteration", "onomatopoeia", "rhyme", "metaphor", "euphemism"], [0, 1, 2],
      "Klangfiguren: alliteration, onomatopoeia, rhyme, assonance.")
multi("Which devices are based on comparison or imagery?", ["simile", "metaphor", "personification", "anaphora", "enumeration"],
      [0, 1, 2], "Bildliche Sprache (imagery): simile, metaphor, personification.")
tf("A simile compares two things using „like“ or „as“.", True, "Richtig: He runs like the wind.")
tf("„Euphemism“ means making something sound worse than it is.", False,
   "Falsch. Ein euphemism beschönigt. Etwas schlimmer darstellen ist eher hyperbole.")
tf("In a text analysis it is enough to list the stylistic devices you find.", False,
   "Falsch. Man muss auch Belege (Zitat, Zeile) nennen und die Wirkung erklären.")
tf("A rhetorical question expects an answer from the audience.", False, "Falsch. Die Antwort ist schon klar oder wird mitgedacht.", hint="Wird wirklich eine Antwort erwartet?")
SPEECH = ("Friends, look around you. Our river is dying. Our forests are dying. Our future is dying. "
          "Do we really want to tell our grandchildren that we did nothing? The companies say the pollution is “a minor issue”. "
          "A minor issue? Tell that to the fish! Together we can change this – today, tomorrow and every day after.")
mc("Which stylistic device is used in „Our river is dying. Our forests are dying. Our future is dying.“?",
   ["anaphora and personification", "simile and onomatopoeia", "euphemism and understatement", "chiasmus and oxymoron"], 0,
   "Our … is dying wird wiederholt (anaphora), Fluss und Wälder „sterben“ (personification).", text=SPEECH)
mc("What is the function of „Do we really want to tell our grandchildren that we did nothing?“", [
   "It is a rhetorical question that appeals to the audience's sense of responsibility.",
   "It asks the audience for information.", "It is a euphemism to hide the problem.", "It is an understatement to calm the audience."],
   0, "Die rhetorische Frage soll Schuldgefühle und Verantwortung wecken.", text=SPEECH)
mc("How does the speaker treat the companies' words „a minor issue“?", ["He repeats them ironically and rejects them.",
   "He agrees with them.", "He uses them as a simile.", "He ignores them."], 0,
   "Die Wiederholung als Frage („A minor issue?“) zeigt Ironie und Ablehnung.", text=SPEECH)
mc("Which device is „today, tomorrow and every day after“?", ["tricolon (climax)", "oxymoron", "euphemism", "simile"], 0,
   "Drei Glieder mit Steigerung: tricolon / climax.", text=SPEECH)
free("Analyse two stylistic devices in this extract: name them, quote them and explain their effect (4–5 sentences).",
     "The speaker uses an anaphora („Our river is dying. Our forests are dying. Our future is dying.“) to emphasise how serious the "
     "situation is. The repetition creates a strong rhythm and builds up to the most important point, the future. Furthermore, "
     "he asks a rhetorical question („Do we really want …?“), which makes the audience feel responsible and leads them to agree with him.",
     ["zwei Stilmittel richtig benannt", "mit Zitat belegt", "Wirkung erklärt", "Analysesprache (uses … to …, emphasises, creates)"],
     text=SPEECH)
mc("Which stylistic device is used here? „The classroom was a zoo.“", ["metaphor", "simile", "onomatopoeia", "euphemism"], 0,
   "metaphor: Das Klassenzimmer wird mit einem Zoo gleichgesetzt (laut, chaotisch).", SD_HINT)
mc("Which stylistic device is used here? „He was as busy as a bee.“", ["simile", "metaphor", "oxymoron", "anaphora"], 0,
   "simile mit as … as.", SD_HINT)
mc("Which stylistic device is used here? „an open secret“", ["oxymoron", "simile", "anaphora", "rhetorical question"], 0,
   "oxymoron: open und secret widersprechen sich.", SD_HINT)
tf("An anaphora is the repetition of words at the end of sentences.", False,
   "Falsch. Anaphora = Wiederholung am Anfang; Wiederholung am Ende heißt epiphora.")
tf("Personification gives human qualities to animals, objects or ideas.", True, "Richtig: The camera loves her.")
order("Put the steps of analysing a stylistic device in the right order.", ["name the device", "quote the example with the line",
      "explain the effect on the reader", "link it to the intention of the text"], "Benennen – belegen – Wirkung – Absicht.")

# ================================================================== literature (11/12)
topic("literature")
mc("A story is told by a narrator who is a character in it and uses „I“. What type of narrator is this?",
   ["first-person narrator", "third-person omniscient narrator", "third-person limited narrator", "chorus"], 0,
   "first-person narrator: Ich-Erzähler, kennt nur die eigenen Gedanken.", "Wer spricht – mit „I“ oder „he/she“?")
mc("A narrator knows the thoughts and feelings of all the characters. What type of narrator is this?",
   ["omniscient narrator", "first-person narrator", "unreliable narrator", "limited narrator"], 0,
   "omniscient = allwissend.", hint="omni = alles, science = Wissen")
mc("A third-person narrator only knows the thoughts of one character. What is this called?",
   ["third-person limited narrator", "omniscient narrator", "first-person narrator", "objective chorus"], 0,
   "limited point of view: Die Leser sehen die Welt aus der Sicht einer Figur.", hint="Die Sicht ist auf eine Figur begrenzt.")
mc("What is an „unreliable narrator“?", ["a narrator whose version of events cannot be fully trusted",
   "a narrator who knows everything", "a narrator who never uses „I“", "a narrator who only describes the setting"], 0,
   "Der Erzähler lügt, irrt sich oder sieht die Dinge sehr einseitig.", hint="reliable = zuverlässig")
mc("What is „stream of consciousness“?", ["a technique that presents a character's flow of thoughts and feelings directly",
   "a long description of a river", "a dialogue between two characters", "a summary at the end of a novel"], 0,
   "Bewusstseinsstrom: Gedanken springen ungeordnet wie im Kopf der Figur.", hint="consciousness = Bewusstsein")
mc("„Lea slammed the door and didn't say a word all evening.“ What kind of characterisation is this?",
   ["indirect characterisation", "direct characterisation", "stage direction", "foreshadowing"], 0,
   "Indirekt: Man schließt aus Handlungen und Verhalten auf den Charakter (Lea ist wütend).", hint="Nennt der Erzähler die Eigenschaft oder zeigt er sie?")
mc("„Ben was a selfish and lazy young man.“ What kind of characterisation is this?",
   ["direct characterisation", "indirect characterisation", "flashback", "dramatic irony"], 0,
   "Direkt: Der Erzähler nennt die Eigenschaften ausdrücklich.", hint="Nennt der Erzähler die Eigenschaft oder zeigt er sie?")
mc("What is a „round character“?", ["a complex character who has many traits and often develops",
   "a character who never changes and has one main trait", "the narrator of a poem", "a character who only appears once"], 0,
   "round = vielschichtig; flat = eindimensional.", hint="Gegenteil: flat character")
mc("What is the „protagonist“?", ["the main character of a story", "the opponent of the main character", "the author",
   "the place where the story happens"], 0, "protagonist = Hauptfigur; antagonist = Gegenspieler.", hint="griechisch protos = der Erste")
mc("What is the „setting“ of a story?", ["the time and place in which the story happens", "the main conflict",
   "the last sentence", "the title"], 0, "setting = Ort und Zeit der Handlung (und die Atmosphäre).")
mc("What is a „flashback“?", ["a scene that interrupts the story to show earlier events", "a hint at future events",
   "the turning point of the plot", "a list of characters"], 0, "flashback = Rückblende.", hint="back = zurück")
mc("What is „foreshadowing“?", ["hints at what will happen later in the story", "a scene from the past", "the title of a chapter",
   "a description of the weather only"], 0, "foreshadowing = Vorausdeutung.", hint="fore = vorher, shadow = Schatten")
mc("Which part of the plot is the point of highest tension?", ["climax", "exposition", "falling action", "resolution"], 0,
   "climax = Höhepunkt; danach folgen falling action und resolution.", hint="Denk an den Spannungsbogen.")
mc("What does the „exposition“ of a story do?", ["It introduces characters, setting and the situation.",
   "It solves the conflict.", "It shows the highest point of tension.", "It is always written as a poem."], 0,
   "exposition = Einführung.")
mc("Which feature is typical of a short story?", ["an open ending and a sudden beginning", "many subplots and hundreds of characters",
   "a list of stage directions", "a fixed rhyme scheme"], 0,
   "Kurzgeschichten: wenige Figuren, kurze Zeitspanne, unvermittelter Anfang, oft offenes Ende.")
mc("What is „dramatic irony“?", ["The audience knows something that a character does not know.",
   "A character tells a joke.", "The play has a happy ending.", "The actors speak in rhyme."], 0,
   "Beispiel: Die Zuschauer wissen, dass Julia nur schläft – Romeo nicht.", hint="Wer weiß mehr – das Publikum oder die Figur?")
mc("What is a „soliloquy“?", ["a speech in which a character, alone on stage, speaks their thoughts aloud",
   "a conversation between two characters", "the list of characters", "a song at the end of the play"], 0,
   "Monolog allein auf der Bühne, z. B. Hamlets „To be, or not to be“.", hint="lateinisch solus = allein")
mc("What is an „aside“ in a play?", ["a short remark to the audience that the other characters on stage cannot hear",
   "a scene change", "the setting of the play", "a long speech in Act 5"], 0, "aside = Beiseitesprechen.", hint="aside = zur Seite")
mc("What are „stage directions“?", ["instructions in a play about movements, setting or tone of voice",
   "the lines spoken by the actors", "the reviews of a play", "the ticket prices"], 0,
   "Bühnenanweisungen stehen meist kursiv oder in Klammern.")
mc("What is a „stanza“?", ["a group of lines in a poem", "a single word that rhymes", "a chapter of a novel", "a scene in a play"], 0,
   "stanza = Strophe; line = Vers/Zeile.")
mc("A poem has the rhyme scheme AABB. What is this called?", ["rhyming couplets", "cross rhyme", "blank verse", "free verse"], 0,
   "AABB = Paarreim (couplets); ABAB = Kreuzreim (alternate rhyme).", hint="couple = Paar")
mc("How many lines does a sonnet have?", ["14", "12", "10", "16"], 0, "Ein Sonett hat 14 Zeilen, z. B. Shakespeares Sonette.")
mc("What is „enjambment“?", ["A sentence runs on from one line of a poem into the next without a pause.",
   "Two lines rhyme.", "A poem has no title.", "A word is repeated at the start of each line."], 0, "enjambment = Zeilensprung.", hint="französisch enjamber = überschreiten")
mc("What is „blank verse“?", ["unrhymed lines in iambic pentameter", "a poem without words", "free verse without rhythm",
   "a poem with only one stanza"], 0, "Shakespeare schrieb viele Dialoge in blank verse.")
mc("What is a „dystopia“?", ["an imagined society in which life is very bad, often controlled and unfree",
   "a perfect society", "a true story about a famous person", "a funny play"], 0,
   "dystopia ↔ utopia. Beispiele: Nineteen Eighty-Four (George Orwell), Brave New World (Aldous Huxley).", hint="Gegenteil von utopia")
mc("In which period did William Shakespeare live?", ["in the Elizabethan and Jacobean age (1564–1616)",
   "in the Victorian age (1837–1901)", "in the Middle Ages (around 1200)", "in the 20th century"], 0,
   "Shakespeare lebte 1564–1616, unter Elizabeth I. und James I.")
mc("Which of these plays was written by Shakespeare?", ["Macbeth", "Pygmalion", "Death of a Salesman", "The Crucible"], 0,
   "Macbeth (um 1606). Pygmalion: G. B. Shaw; Death of a Salesman und The Crucible: Arthur Miller.", hint="Eine schottische Tragödie um einen ehrgeizigen König")
for de, en, note in [("Erzähler", ["narrator"], "narrator – narrate – narrative."), ("Handlung (einer Geschichte)", ["plot"],
                      "plot = Handlung; subplot = Nebenhandlung."), ("Hauptfigur", ["protagonist", "main character"],
                      "protagonist ↔ antagonist."), ("Strophe", ["stanza", "verse"], "Im Englischen meist stanza."),
                     ("Bühnenanweisung", ["stage direction"], "stage directions stehen im Dramentext."),
                     ("Wendepunkt", ["turning point"], "turning point: Die Handlung nimmt eine neue Richtung.")]:
    spell(f"Write the English literary term: „{de}“", en, note, "Fachbegriff, klein geschrieben")
match("Match the parts of a plot and their descriptions.", [["exposition", "introduction of characters and setting"],
      ["rising action", "the conflict develops and tension grows"], ["climax", "the moment of highest tension"],
      ["falling action", "events after the climax"], ["resolution", "the conflict ends or is solved"]],
      "Klassisches Handlungsschema (Freytag's pyramid).")
match("Match the genres and their features.", [["novel", "long prose text with many characters"],
      ["short story", "short prose text, few characters, often open ending"], ["drama", "text written to be performed on stage"],
      ["poem", "text in lines and stanzas, often with rhythm or rhyme"]], "Gattungen (genres).")
match("Match the terms and their German equivalents.", [["point of view", "Erzählperspektive"], ["characterisation", "Charakterisierung"],
      ["setting", "Schauplatz"], ["foreshadowing", "Vorausdeutung"], ["atmosphere", "Stimmung"]], "Begriffe für die Textanalyse.")
multi("Which elements belong to drama?", ["act", "scene", "stage directions", "stanza", "chapter"], [0, 1, 2],
      "Drama: acts, scenes, dialogue, stage directions. stanza → Lyrik, chapter → Roman.")
multi("Which techniques can a writer use to characterise a figure indirectly?", ["the character's actions",
      "the way the character speaks", "what other characters say about them", "the narrator saying „she was kind“",
      "the page number"], [0, 1, 2], "Indirekt: Handlungen, Sprache, Aussehen, Reaktionen anderer.")
tf("A first-person narrator can know exactly what all other characters think.", False,
   "Falsch. Ein Ich-Erzähler kann nur vermuten, was andere denken.")
tf("In a play, an aside is heard by the audience but not by the other characters.", True, "Richtig.")
tf("A flat character usually develops a lot during the story.", False, "Falsch. Flat characters bleiben meist gleich; round characters entwickeln sich.")
tf("The narrator and the author of a novel are always the same person.", False,
   "Falsch. Der Erzähler ist eine Figur bzw. Instanz des Textes, nicht der Autor selbst.")
order("Put the parts of the plot in the right order.", ["exposition", "rising action", "climax", "falling action", "resolution"],
      "Spannungsbogen einer klassischen Geschichte.")
free("Characterise the main character of a story or novel you read in class (4–5 sentences). Use direct and indirect characterisation and quote one example.",
     "Mia, the protagonist, is a 16-year-old girl who has just moved to a new town. The narrator describes her as „shy and careful“ "
     "(direct characterisation). Her actions show that she is also brave: she stands up for a classmate who is being bullied. "
     "At the end of the story she has changed and become more self-confident, so she is a round character.",
     ["direkte und indirekte Charakterisierung", "Beleg/Zitat", "Entwicklung der Figur", "Analysesprache im simple present"])
mc("What is the „theme“ of a story?", ["the central idea or message, e.g. friendship or loss", "the title of the story",
   "the place where it happens", "the name of the narrator"], 0, "theme = Leitgedanke, zentrales Thema.")
mc("What is the „atmosphere“ of a text?", ["the mood or feeling that the text creates", "the weather in the text",
   "the number of characters", "the length of the text"], 0, "atmosphere / mood = Stimmung.")
mc("What is an „open ending“?", ["an ending that leaves important questions unanswered", "a happy ending",
   "an ending with a wedding", "a summary at the end"], 0, "Typisch für Kurzgeschichten: Die Leser sollen weiterdenken.")
mc("What is „iambic pentameter“?", ["a line of five pairs of syllables, each unstressed–stressed", "a poem with five stanzas",
   "a play with five acts", "a rhyme scheme ABABA"], 0, "da-DUM × 5 – typisch für Shakespeare.")
mc("What is „interior monologue“?", ["a character's thoughts presented directly, as if we were inside their head",
   "a dialogue on stage", "a description of a house", "a newspaper interview"], 0,
   "Innerer Monolog: Gedanken in der 1. Person und im Präsens.")
mc("A story is told from the perspective of a character, but in the third person („she thought …“). What is this?",
   ["third-person limited point of view", "first-person point of view", "omniscient point of view", "dramatic monologue"], 0,
   "Personaler Erzähler: Er/sie-Form, aber nur die Innensicht einer Figur.")
tf("A soliloquy is spoken by a character who is alone on stage.", True, "Richtig.")
tf("An antagonist is the main character's best friend.", False, "Falsch. Der antagonist ist der Gegenspieler.")
match("Match the narrative techniques and their German terms.", [["flashback", "Rückblende"], ["foreshadowing", "Vorausdeutung"],
      ["interior monologue", "innerer Monolog"], ["dialogue", "Dialog"]], "Erzähltechniken.")

# ================================================================== writing12 (11/12)
topic("writing12")
for op, opts, why in [
        ("summarise", ["Give the main points of a text in your own words, briefly and without your opinion.",
                       "Give your personal opinion on the text.", "Describe the stylistic devices in detail.",
                       "Translate the text word by word."], "summarise = zusammenfassen: Hauptaussagen, eigene Worte, keine Meinung."),
        ("analyse", ["Examine parts of a text (e.g. structure, language, devices) and explain how they work and what effect they have.",
                     "Retell the story.", "Write a letter to the author.", "Give only your personal opinion."],
         "analyse = untersuchen: Teile + Wirkung, mit Belegen."),
        ("comment", ["State your opinion on a topic and support it with arguments and examples.",
                     "List the facts without any opinion.", "Retell the text in the past tense.", "Copy quotations from the text."],
         "comment = Stellung nehmen: Meinung + Begründung."),
        ("outline", ["Give the main features or structure of something in a short, clear way.",
                     "Give a detailed analysis of the language.", "Write a creative text.", "Compare two texts in detail."],
         "outline = in Grundzügen darstellen."),
        ("characterise", ["Describe a character's traits and support them with evidence from the text.",
                          "Describe only what the character looks like.", "Write the story from the character's point of view.",
                          "List all the characters of the text."], "characterise = charakterisieren: Eigenschaften + Belege."),
        ("discuss", ["Look at arguments for and against something and come to a conclusion.",
                     "Give only arguments for something.", "Describe a picture.", "Summarise the text in three sentences."],
         "discuss = erörtern: Pro und Contra abwägen, Fazit ziehen."),
        ("evaluate", ["Judge something carefully, look at its strengths and weaknesses and give a reasoned opinion.",
                      "Repeat the facts.", "Translate a text.", "List words from the text."],
         "evaluate / assess = bewerten, beurteilen."),
        ("compare", ["Point out similarities and differences.", "Describe only one text.", "Give a summary of one text.",
                     "Write a poem about two texts."], "compare = vergleichen: Gemeinsamkeiten und Unterschiede."),
        ("explain", ["Make clear why or how something happens, with reasons.", "Give your personal feelings only.",
                     "Write a dialogue.", "Repeat the question."], "explain = erklären, erläutern."),
        ("mediate", ["Pass on the relevant information from a text in the other language, adapted to the situation and addressee.",
                     "Translate every word exactly.", "Write a summary of your own opinion.", "Analyse the stylistic devices."],
         "mediate = sprachmitteln: sinngemäß, adressatengerecht, nur das Wichtige.")]:
    mc(f"What do you have to do when the task says „{op}“?", opts, 0, why, "Operatoren sagen, was genau verlangt ist.")
mc("Which tense do you normally use in a summary?", ["simple present", "simple past", "past perfect", "will-future"], 0,
   "Zusammenfassungen und Analysen stehen im simple present.", hint="Wie bei Inhaltsangaben im Deutschen")
mc("Which sentence is a good topic sentence for a summary?", [
   "In the article „Screens at School“, published in The Daily Courier in 2025, Jonas Miller argues that tablets should replace books.",
   "I think this article is very interesting.", "The article is about stuff.", "Once upon a time there was an article about tablets."], 0,
   "Einleitungssatz: Textsorte, Titel, Autor, Quelle/Datum, Hauptthema.", "TAG: text type, author, title, date + topic")
mc("What does NOT belong in a summary?", ["your own opinion", "the main ideas", "the topic of the text", "the author and title"], 0,
   "In eine summary gehören keine eigene Meinung, keine Zitate, keine Details.", hint="Eine summary ist objektiv.")
mc("Which sentence is written in a formal register?", ["Furthermore, the government should invest in public transport.",
   "Plus, the government's gotta pay for buses.", "Also the guys in charge should, like, pay for buses.",
   "Buses! Government! Pay up!"], 0, "Formell: vollständige Formen, sachliche Wörter, Konnektoren wie furthermore.")
mc("How do you correctly refer to a line in a text?", ["(l. 12)", "(line twelve!)", "(Zeile 12)", "(page)"], 0,
   "l. = line, ll. = lines: (ll. 12–15).")
mc("Which phrase is typical of a comment?", ["In my opinion, …", "The text is divided into three parts.",
   "The author uses a metaphor in l. 5.", "The article was published in 2024."], 0,
   "Ein comment äußert und begründet die eigene Meinung.")
mc("Which phrase is typical of an analysis?", ["The author uses … to emphasise …", "I totally love this!",
   "Dear Sir or Madam, …", "Once upon a time …"], 0, "Analysesprache verbindet Mittel und Wirkung.")
mc("What is the main aim of mediation (Sprachmittlung)?", ["to pass on the relevant content in a way that fits the situation and the reader",
   "to translate every single word", "to give your own opinion on the topic", "to correct the grammar of the original text"], 0,
   "Mediation ist sinngemäß, nicht wörtlich.")
mc("In a mediation task, an English exchange student wants to know what a German article says about school lunches. What should you do?",
   ["Explain the main points in English and add short explanations of German terms if necessary.",
    "Translate the whole article word by word.", "Write your opinion about German food.", "Copy the German article."], 0,
   "Adressatengerecht: Was braucht die Person? Ggf. kulturelle Erklärungen (z. B. Mensa, Ganztagsschule).")
mc("What is an „editorial“?", ["an article in which a newspaper gives its own opinion on a topic", "an advertisement",
   "a letter from a reader", "a weather report"], 0, "editorial = Leitartikel (Meinung der Redaktion).", hint="editor = Redakteur")
mc("What is a „feature article“?", ["a longer article that explores a topic in depth, often with personal stories",
   "a short news item of two lines", "a list of TV programmes", "a crossword puzzle"], 0, "feature = Reportage, Hintergrundbericht.")
mc("Which text type is usually written to persuade an audience face to face?", ["a speech", "a summary", "a dictionary entry",
   "a timetable"], 0, "Reden (speeches) sollen überzeugen und nutzen rhetorische Mittel.")
mc("What is the best way to start a formal email to a person whose name you know?", ["Dear Ms Lewis,", "Hey Lewis!",
   "Yo Ms Lewis,", "To whom it concerns: hi"], 0, "Dear + Titel + Nachname.")
for de, en, note in [("Zusammenfassung", ["summary"], "to summarise (BE) / summarize (AE) – a summary."),
                     ("Analyse", ["analysis"], "Plural: analyses. Verb: analyse (BE) / analyze (AE)."),
                     ("Stellungnahme, Kommentar", ["comment", "commentary"], "to comment on something."),
                     ("Leserbrief", ["letter to the editor"], "letter to the editor = Brief an die Redaktion."),
                     ("Schlussfolgerung", ["conclusion"], "In conclusion, …"),
                     ("Gegenargument", ["counter-argument", "counterargument"], "counter-argument, mit oder ohne Bindestrich.")]:
    spell(f"Translate into English: „{de}“", en, note, "Achte auf die Schreibweise.")
match("Match the operators and their German meanings.", [["outline", "in Grundzügen darstellen"], ["analyse", "untersuchen"],
      ["assess", "beurteilen"], ["illustrate", "veranschaulichen"], ["point out", "herausstellen, aufzeigen"]],
      "Operatoren gehören zu den Anforderungsbereichen I–III.")
match("Match the operators and the levels of difficulty (Anforderungsbereiche).", [["summarise", "AFB I (Reproduktion)"],
      ["analyse", "AFB II (Reorganisation, Transfer)"], ["evaluate", "AFB III (Werten, Beurteilen)"]],
      "AFB I: wiedergeben; AFB II: untersuchen, erklären; AFB III: beurteilen, Stellung nehmen, gestalten.")
match("Match the informal and formal words.", [["get", "obtain"], ["show", "demonstrate"], ["a lot of", "a considerable number of"],
      ["think about", "consider"], ["kids", "children"]], "Formelle Texte brauchen ein höheres Register.")
match("Match the text types and their purpose.", [["news report", "to inform objectively"], ["comment", "to give an opinion"],
      ["advertisement", "to make people buy something"], ["short story", "to entertain and make readers think"]],
      "Textsorten haben unterschiedliche Absichten (intentions).")
multi("Which rules apply to a summary?", ["use the simple present", "use your own words", "leave out details and examples",
      "add your opinion at the end", "use lots of quotations"], [0, 1, 2],
      "Keine Meinung, keine wörtlichen Zitate in der summary.")
multi("Which phrases introduce a counter-argument?", ["On the other hand, …", "However, …", "Critics claim that …",
      "Furthermore, …", "To sum up, …"], [0, 1, 2], "furthermore = Ergänzung, to sum up = Schluss.")
tf("You should use direct speech and many quotations in a summary.", False,
   "Falsch. Direkte Rede wird in indirekte Rede bzw. eigene Worte umgewandelt.")
tf("In formal writing, contractions like „isn't“ should be avoided.", True, "Richtig: is not, do not, cannot.")
tf("In mediation, cultural explanations can be added if the reader needs them.", True,
   "Richtig. Begriffe wie „Abitur“ oder „Mensa“ kann man kurz erklären.")
tf("A comment always ends without any conclusion.", False, "Falsch. Ein comment endet mit einem klaren Fazit (conclusion).")
order("Put the parts of a text analysis in the right order.", ["introduction with author, title, text type and topic",
      "thesis or main question of the analysis", "main part with analysis of content, structure and language",
      "conclusion summing up the results"], "Einleitung – These – Hauptteil – Schluss.")
order("Put the steps of writing a comment in the right order.", ["collect ideas and arguments", "decide on your opinion",
      "make an outline", "write the text", "check language and spelling"], "Planen – schreiben – überarbeiten.")
free("Write a topic sentence and two more sentences of a summary of a text you know (e.g. a newspaper article from class).",
     "In the article „Too Much Screen Time?“, published on a British news website in 2025, the journalist Sarah Hill discusses how "
     "smartphones affect teenagers' sleep. She explains that many young people use their phones late at night. According to the "
     "article, this leads to tiredness and worse results at school.",
     ["Einleitungssatz mit Textsorte, Titel, Autor/Quelle und Thema", "simple present", "eigene Worte, keine Meinung"])
mc("Which sentence is suitable for a summary?", ["The author claims that school should start later.",
   "„School should start later,“ the author says (l. 3).", "I agree that school should start later.",
   "School should start later!!!"], 0, "Eigene Worte, keine Zitate, keine Meinung.")
mc("Which phrase introduces a quotation correctly?", ["As the author points out, „…“ (l. 7).", "Quote: …", "Here comes a quote:",
   "Look at this: …"], 0, "Zitate werden in den Satz eingebettet und belegt.")
mc("What should the conclusion of a comment contain?", ["a summary of your opinion based on the strongest arguments",
   "a completely new argument", "a list of all quotations", "a question to the teacher"], 0, "Fazit: Meinung noch einmal klar.")
mc("What does „register“ mean in language?", ["the level of formality of language", "a list of students", "a type of text",
   "the speed of speaking"], 0, "Register: formal, neutral, informal.")
mc("Which word is the most formal?", ["purchase", "buy", "get", "grab"], 0, "purchase ist formell; grab ist umgangssprachlich.")
mc("Which word is the most formal?", ["assist", "help out", "give a hand", "lend a hand"], 0, "assist = formell für help.")
tf("In an analysis you should support your statements with evidence from the text.", True, "Richtig: Zitate oder Zeilenangaben.")
tf("A summary is usually longer than the original text.", False, "Falsch. Eine summary ist deutlich kürzer.")
short("Replace the informal word with a formal one: „The results were really good.“ (really → ?)", ["extremely",
      "highly", "exceptionally", "remarkably", "particularly"], "Formeller: extremely, remarkably.")
cloze("Complete the introduction of an analysis: The ___ (Rede) was given by the mayor and ___ (zielt darauf ab) to convince young people to vote.",
      [["speech"], ["aims"]], "speech = Rede; aim to = darauf abzielen.", exact=True)

# ================================================================== advgram (11/12)
topic("advgram")
for sent, ans, why in [
        ("Ben isn't answering. He ___ (must / fall) asleep.", ["must have fallen"],
         "must have + 3. Form = Vermutung über die Vergangenheit (Er muss eingeschlafen sein)."),
        ("Lea ___ (can't / see) the film yesterday – she was with me all evening.", ["can't have seen", "couldn't have seen"],
         "can't have + 3. Form = Das kann nicht sein (Ausschluss)."),
        ("You ___ (should / tell) me earlier! Now it's too late.", ["should have told"],
         "should have + 3. Form = Kritik/Bedauern: Du hättest … sollen."),
        ("I'm not sure where my keys are. I ___ (might / leave) them at school.", ["might have left", "may have left", "could have left"],
         "might/may/could have + 3. Form = vielleicht (Vergangenheit)."),
        ("We ___ (needn't / hurry) – the train was late anyway.", ["needn't have hurried"],
         "needn't have + 3. Form = Man hat es getan, aber es war unnötig."),
        ("By the end of next year, Mia ___ (finish) school.", ["will have finished"],
         "future perfect (will have + 3. Form): bis zu einem Zeitpunkt in der Zukunft abgeschlossen."),
        ("This time tomorrow, we ___ (fly) to Canada.", ["will be flying"],
         "future progressive (will be + -ing): Handlung läuft zu einem Zeitpunkt in der Zukunft."),
        ("By 2030, scientists ___ (develop) new kinds of batteries.", ["will have developed"], "future perfect: By 2030 …"),
        ("Never ___ I seen such a beautiful sunset.", ["have"],
         "Inversion nach negativen Ausdrücken am Satzanfang: Never have I seen … (formell, betont)."),
        ("Not only ___ she speak English, but she also speaks Chinese.", ["does"],
         "Not only + Hilfsverb + Subjekt: Not only does she speak …"),
        ("Hardly ___ we arrived when it started to rain.", ["had"], "Hardly had … when …: Kaum waren wir angekommen, als …"),
        ("No sooner ___ the match started than the lights went out.", ["had"], "No sooner had … than …"),
        ("Only then ___ I realise what had happened.", ["did"], "Only then + did + Subjekt + Grundform."),
        ("Under no circumstances ___ you open this door.", ["should", "must"], "Under no circumstances + Hilfsverb + Subjekt."),
        ("It was Jonas ___ broke the window, not Ben.", ["who", "that"],
         "cleft sentence: It was X who/that … betont X."),
        ("___ I need now is a cup of tea.", ["What", "All"], "cleft sentence mit What: What I need is … (Das, was ich brauche, …)."),
        ("I'd rather you ___ (not / tell) anyone about this.", ["didn't tell"],
         "would rather + Person + simple past: Mir wäre lieber, du würdest es niemandem sagen."),
        ("You ___ better leave now, or you'll miss the bus.", ["had", "'d"], "had better + Grundform = Du solltest besser …"),
        ("It's high time we ___ (do) something about climate change.", ["did"],
         "It's (high) time + simple past: Es ist höchste Zeit, dass …")]:
    gap("Fill in the right form: " + sent, ans, why, "Achte auf Signalwörter und auf die Wortstellung.")
mc("What does „She must have forgotten our meeting.“ mean?", ["Sie hat unser Treffen sicher vergessen.",
   "Sie musste unser Treffen vergessen.", "Sie darf unser Treffen nicht vergessen.", "Sie wird unser Treffen vergessen."], 0,
   "must have + 3. Form = logische Schlussfolgerung über die Vergangenheit.", hint="must have = Schlussfolgerung")
mc("What does „You shouldn't have bought that phone.“ express?", ["criticism of a past action", "a plan for the future",
   "a permission", "an ability"], 0, "shouldn't have + 3. Form = Kritik: Das hättest du nicht tun sollen.")
mc("Which sentence means „Es war unnötig, aber wir haben es getan.“?", ["We needn't have taken a taxi.", "We didn't need to take a taxi.",
   "We mustn't take a taxi.", "We can't have taken a taxi."], 0,
   "needn't have + 3. Form: getan, aber unnötig. didn't need to: war unnötig (und meist nicht getan).")
mc("Which sentence is correct (inversion)?", ["Rarely do we see such talent.", "Rarely we see such talent.",
   "Rarely see we such talent.", "Rarely we do see such talent."], 0, "Negativer Ausdruck vorne → Hilfsverb vor das Subjekt.")
mc("Which sentence is correct?", ["Not until I got home did I notice the hole in my bag.",
   "Not until I got home I noticed the hole in my bag.", "Not until did I get home I noticed the hole.",
   "Not until I got home noticed I the hole in my bag."], 0, "Not until … + Inversion im Hauptsatz.")
mc("Which sentence emphasises „the music“?", ["It was the music that made the evening special.", "The music made the evening special.",
   "The evening was special.", "Music is special."], 0, "It was … that … (cleft sentence) hebt einen Satzteil hervor.", hint="It was … that …")
mc("What is the function of „do“ in „I do understand your point, but …“?", ["It adds emphasis.", "It forms a question.",
   "It shows the past tense.", "It makes the sentence negative."], 0, "Emphatic do betont: Ich verstehe dich wirklich, aber …")
mc("Choose the right form: By the time you read this letter, I ___ the country.", ["will have left", "will leave", "am leaving",
   "have left"], 0, "Abgeschlossen vor einem Zeitpunkt in der Zukunft → future perfect.", hint="Vor einem Zeitpunkt in der Zukunft abgeschlossen")
mc("Choose the right form: Don't call me at eight – I ___ dinner then.", ["will be having", "will have had", "have", "had had"], 0,
   "Handlung, die zu einem Zeitpunkt in der Zukunft gerade läuft → future progressive.")
mc("Choose the right form: The minister is ___ visit Edinburgh next week.", ["to", "for", "going", "about"], 0,
   "be to + Grundform: offizieller Plan (Der Minister soll … besuchen).")
mc("Which sentence uses a nominal style typical of formal texts?", ["The reduction of emissions is essential.",
   "We really need to reduce emissions.", "Let's cut emissions!", "Emissions? Cut them!"], 0,
   "Nominalstil: Verben werden zu Nomen (reduce → reduction) – sachlich und formell.")
multi("Which sentences contain correct inversion?", ["Seldom have I felt so tired.", "Never I have felt so tired.",
      "Only later did she understand.", "Not only he is clever, but also kind.", "Little did they know about the plan."],
      [0, 2, 4], "Inversion: Hilfsverb + Subjekt. Not only is he clever, but he is also kind.")
multi("Which modal perfect forms express a deduction (Schlussfolgerung) about the past?", ["must have done", "can't have done",
      "might have done", "should have done", "needn't have done"], [0, 1, 2],
      "should have = Kritik/Bedauern; needn't have = unnötig.")
match("Match the modal perfect forms and their meanings.", [["must have done", "sicher getan (Schluss)"],
      ["can't have done", "sicher nicht getan"], ["might have done", "vielleicht getan"], ["should have done", "hätte tun sollen"],
      ["needn't have done", "getan, aber unnötig"]], "Modalverb + have + 3. Form bezieht sich auf die Vergangenheit.")
match("Match the future forms and their uses.", [["will have finished", "abgeschlossen bis zu einem Zeitpunkt in der Zukunft"],
      ["will be working", "läuft gerade zu einem Zeitpunkt in der Zukunft"], ["is going to rain", "Vorhersage aufgrund von Anzeichen"],
      ["is meeting", "fest verabredet (Termin)"]], "Verschiedene Zukunftsformen haben verschiedene Funktionen.")
match("Match the verbs and the nouns (nominal style).", [["decide", "decision"], ["fail", "failure"], ["develop", "development"],
      ["analyse", "analysis"], ["refuse", "refusal"]], "Nominalisierung ist typisch für formelle, sachliche Texte.")
tf("„Never have I been so happy.“ is correct English.", True, "Richtig. Inversion nach never am Satzanfang (formell, betont).")
tf("„You should have came earlier.“ is correct.", False, "Falsch. should have + 3. Form: should have come.")
tf("„I'd rather stay at home“ means „Ich würde lieber zu Hause bleiben“.", True, "Richtig. would rather + Grundform.")
tf("Cleft sentences are used to emphasise a part of the sentence.", True, "Richtig: What I love about London is the parks.")
short("Rewrite with inversion: „I have never seen so many people.“ (Start with Never …)",
      ["Never have I seen so many people.", "Never have I seen so many people before."], "Never + have + I + 3. Form.", hint="Never + have + I …")
short("Rewrite as a cleft sentence: „Lea found the solution.“ (Start with It was …)", ["It was Lea who found the solution.",
      "It was Lea that found the solution."], "It was + betonter Teil + who/that …", hint="It was … who …")
short("Rewrite with a modal perfect: „I'm sure he didn't steal the money.“ (He can't …)", ["He can't have stolen the money.",
      "He couldn't have stolen the money."], "Sicher nicht → can't have + 3. Form.")
short("Rewrite in a nominal style: „Because it rained heavily, the festival was cancelled.“ (Start with Due to …)",
      ["Due to heavy rain, the festival was cancelled.", "Due to the heavy rain, the festival was cancelled.",
       "Due to heavy rainfall, the festival was cancelled.", "Due to the heavy rainfall, the festival was cancelled."],
      "due to + Nomen (heavy rain) statt Nebensatz.")
order("Put the words in the right order.", ["Not", "only", "did", "they", "lose", "but", "they", "also", "played", "badly"],
      "Not only + did + Subjekt + Grundform, but … also …")
free("Write 4 sentences about a mistake you or a famous person made in the past. Use should have, could have, must have and might have.",
     "I should have checked the weather before the trip. We could have taken the train instead of the bike. "
     "My friend must have been really cold because she only had a T-shirt. We might have reached the hut earlier if we had left at eight.",
     ["vier verschiedene modal perfects", "have + 3. Form korrekt", "Bedeutungen passend (Kritik, Möglichkeit, Schluss)"])
gap("Fill in the right form: Seldom ___ we had such a good time.", ["have"], "Seldom + have + Subjekt + 3. Form.",
    "Inversion")
gap("Fill in the right form: Mia looks happy. She ___ (must / pass) her driving test.", ["must have passed"],
    "must have + 3. Form = Schlussfolgerung.", "Vermutung über die Vergangenheit")
mc("Choose the right form: By the end of 2030, I ___ my studies.", ["will have completed", "have completed",
   "am completing", "completed"], 0, "By + Zeitpunkt in der Zukunft, dann abgeschlossen → future perfect.")
mc("Choose the right form: She ___ (= hätte) helped us, but she was ill.", ["would have", "will have", "had have", "would"], 0,
   "would have + 3. Form = hätte … (getan).")
tf("„What annoys me is the noise.“ is a cleft sentence.", True, "Richtig. What … is … betont „the noise“.")
short("Rewrite with „had better“: „It would be a good idea for you to take an umbrella.“",
      ["You had better take an umbrella.", "You'd better take an umbrella."], "had better + Grundform.")
match("Match the beginnings and endings (inversion).", [["No sooner had we arrived", "than the phone rang."],
      ["Hardly had the film started", "when the power went off."], ["Not only did she win,", "but she also broke the record."]],
      "Feste Paare: No sooner … than, Hardly … when, Not only … but also.")

# ================================================================== usa (11/12)
topic("usa")
DOI = ("“We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with "
       "certain unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness.” "
       "(Declaration of Independence, 1776)")
mc("When was the Declaration of Independence adopted?", ["on 4 July 1776", "on 4 July 1789", "in 1620", "in 1865"], 0,
   "Am 4. Juli 1776 erklärten die 13 Kolonien ihre Unabhängigkeit von Großbritannien – heute Independence Day.", hint="Independence Day wird am 4. Juli gefeiert.")
mc("Who was the main author of the Declaration of Independence?", ["Thomas Jefferson", "Abraham Lincoln", "George Washington",
   "Benjamin Franklin"], 0, "Thomas Jefferson schrieb den Entwurf; Franklin und Adams arbeiteten mit.", hint="Er wurde später der dritte Präsident.")
mc("Which three rights does the Declaration name as examples of „unalienable Rights“?", ["Life, Liberty and the pursuit of Happiness",
   "Freedom, Wealth and Power", "Speech, Religion and Press", "Land, Work and Family"], 0,
   "Diese Ideale prägen bis heute das Selbstverständnis der USA (American ideals).", text=DOI)
mc("What does „self-evident“ mean in the Declaration?", ["so obvious that no proof is needed", "written by oneself",
   "secret", "only true for some people"], 0, "self-evident = selbstverständlich, offensichtlich.", text=DOI)
mc("What is the „Bill of Rights“?", ["the first ten amendments to the US Constitution", "a list of taxes",
   "the Declaration of Independence", "a law that ended the Civil War"], 0,
   "Die Bill of Rights (1791) schützt Grundrechte wie Rede-, Presse- und Religionsfreiheit.", hint="amendment = Zusatzartikel")
mc("Which freedoms does the First Amendment protect?", ["religion, speech, press, assembly and petition",
   "the right to free healthcare", "the right to vote at 16", "the right to a job"], 0,
   "First Amendment: Religions-, Meinungs-, Presse- und Versammlungsfreiheit, Petitionsrecht.", hint="Es geht um Grundfreiheiten der Bürger.")
mc("What is meant by „checks and balances“?", ["The three branches of government control and limit each other.",
   "The government checks people's bank accounts.", "The President controls all courts.", "States can leave the Union at any time."],
   0, "Gewaltenteilung mit gegenseitiger Kontrolle, damit keine Gewalt zu mächtig wird.", hint="check = kontrollieren, balance = Gleichgewicht")
mc("Which branch of government makes the laws in the USA?", ["Congress", "the President", "the Supreme Court", "the Cabinet"], 0,
   "Legislative: Congress (Senate + House of Representatives).", hint="legislative = gesetzgebend")
mc("How many senators does each US state have?", ["two", "one", "depends on the population", "ten"], 0,
   "Jeder Bundesstaat hat zwei Senatoren, also 100 insgesamt. Im House of Representatives zählt die Einwohnerzahl.", hint="Im Senat sind alle Staaten gleich stark vertreten.")
mc("How long is the term of a US President?", ["four years", "five years", "six years", "two years"], 0,
   "Vier Jahre, höchstens zwei Amtszeiten (22nd Amendment).", hint="Gewählt wird im Schaltjahr.")
mc("How is the US President elected?", ["indirectly, through the Electoral College", "directly by Congress",
   "by the Supreme Court", "by the governors of the states"], 0,
   "Die Wähler bestimmen in jedem Bundesstaat Wahlleute (electors), die dann den Präsidenten wählen.", hint="electors = Wahlleute")
mc("Who appoints the judges of the Supreme Court?", ["the President, with the approval of the Senate", "the voters",
   "the House of Representatives alone", "the governors"], 0, "Supreme Court justices werden auf Lebenszeit ernannt.")
mc("Which ship brought the Pilgrims to America in 1620?", ["the Mayflower", "the Titanic", "the Endeavour", "the Windrush"], 0,
   "Die Pilgrims gründeten Plymouth Colony; daran erinnert Thanksgiving.", hint="Ein Blumenname im Monat Mai")
mc("When did the American Civil War take place?", ["1861–1865", "1775–1783", "1914–1918", "1812–1815"], 0,
   "Union (Norden) gegen Confederacy (Süden); zentrale Frage war die Sklaverei.", hint="Lincoln war damals Präsident (ab 1861).")
mc("Which amendment abolished slavery in the USA?", ["the 13th Amendment (1865)", "the 1st Amendment (1791)",
   "the 19th Amendment (1920)", "the 22nd Amendment (1951)"], 0, "Das 13th Amendment schaffte die Sklaverei 1865 ab.", hint="Es wurde am Ende des Bürgerkriegs beschlossen.")
mc("Who was President during the Civil War?", ["Abraham Lincoln", "George Washington", "Thomas Jefferson", "Franklin D. Roosevelt"],
   0, "Lincoln erließ 1863 die Emancipation Proclamation.", hint="Er hielt 1863 die Gettysburg Address.")
mc("What did Rosa Parks do in Montgomery, Alabama, in 1955?", ["She refused to give up her bus seat to a white passenger.",
   "She became the first female senator.", "She founded a university.", "She wrote the Constitution."], 0,
   "Ihre Verhaftung löste den Montgomery Bus Boycott aus – ein Meilenstein der Bürgerrechtsbewegung.", hint="Es geht um einen Sitzplatz im Bus.")
mc("Which law of 1964 banned discrimination based on race, colour, religion, sex or national origin?", ["the Civil Rights Act",
   "the Bill of Rights", "the Emancipation Proclamation", "the Homestead Act"], 0, "Civil Rights Act von 1964.")
mc("What was Ellis Island?", ["the main immigration station in New York (1892–1954)", "a prison for soldiers",
   "the first English colony", "the home of the President"], 0, "Millionen Einwanderer kamen über Ellis Island in die USA.", hint="Die Insel liegt neben der Freiheitsstatue.")
mc("What does the „melting pot“ metaphor suggest?", ["Immigrants blend into one common American culture.",
   "Every group keeps its culture completely separate.", "America is a very hot country.", "Only one group may live in the USA."], 0,
   "Gegenbild: salad bowl – die Gruppen behalten ihre Eigenheiten und ergeben zusammen ein Ganzes.", hint="to melt = schmelzen")
mc("What is the „American Dream“?", ["the idea that anyone can succeed through hard work, whatever their background",
   "a famous Hollywood film", "a law about immigration", "the name of the national anthem"], 0,
   "Ein zentrales, aber auch kritisch diskutiertes Ideal (ideals vs. realities).", hint="from rags to riches")
mc("What does the US motto „E pluribus unum“ mean?", ["Out of many, one", "In God we trust", "Freedom for all", "One nation, one language"],
   0, "Lateinisch: Aus vielen eines – die vielen Staaten (und Menschen) bilden eine Nation.", hint="Latein: unum = eins")
mc("What was „Manifest Destiny“?", ["the 19th-century belief that the USA was meant to expand across North America",
   "a peace treaty with Canada", "the name of a ship", "a civil rights law"], 0,
   "Die Westexpansion hatte schwere Folgen für die Native Americans (z. B. Trail of Tears).", hint="destiny = Schicksal; Richtung Westen")
mc("Which event in 1941 led the USA to enter the Second World War?", ["the attack on Pearl Harbor", "the moon landing",
   "the Boston Tea Party", "the fall of the Berlin Wall"], 0, "Japan griff am 7. Dezember 1941 Pearl Harbor (Hawaii) an.", hint="Ein Hafen auf Hawaii")
mc("Which war divided American society deeply in the 1960s and early 1970s?", ["the Vietnam War", "the Civil War",
   "the War of Independence", "the First World War"], 0, "Gegen den Vietnamkrieg gab es große Proteste, besonders an Universitäten.")
match("Match the branches of US government and their institutions.", [["legislative", "Congress"], ["executive", "the President"],
      ["judicial", "the Supreme Court"]], "separation of powers (Gewaltenteilung).")
match("Match the dates and events.", [["1620", "arrival of the Mayflower"], ["1776", "Declaration of Independence"],
      ["1787", "Constitution written in Philadelphia"], ["1861", "beginning of the Civil War"], ["1964", "Civil Rights Act"]],
      "Wichtige Daten der US-Geschichte.")
match("Match the terms and their meanings.", [["amendment", "change or addition to the Constitution"],
      ["segregation", "separation of people by race"], ["Founding Fathers", "leaders who created the new nation"],
      ["immigrant", "a person who comes to live in a new country"], ["civil rights", "rights of citizens to equal treatment"]],
      "Wortschatz zur US-Geschichte.")
match("Match the institutions and the numbers.", [["Senate", "100 members"], ["House of Representatives", "435 members"],
      ["Supreme Court", "9 justices"], ["states", "50"]], "Zahlen zum politischen System der USA.")
multi("Which of these were Founding Fathers?", ["George Washington", "Benjamin Franklin", "James Madison", "Abraham Lincoln",
      "Martin Luther King Jr."], [0, 1, 2], "Lincoln (Präsident 1861–1865) und King (Bürgerrechtsbewegung) lebten später.")
multi("Which were goals of the Civil Rights Movement?", ["an end to segregation", "equal voting rights", "equal access to education",
      "independence from Britain", "the abolition of the Senate"], [0, 1, 2],
      "Die Bewegung kämpfte gegen Rassentrennung und für gleiche Rechte.")
tf("The US Constitution is one of the oldest written national constitutions still in use.", True,
   "Richtig. Sie trat 1789 in Kraft und wurde seitdem durch 27 Amendments ergänzt.")
tf("The President of the USA can make laws without Congress.", False,
   "Falsch. Gesetze beschließt der Congress; der Präsident kann sie unterschreiben oder ein Veto einlegen.")
tf("When the Declaration of Independence said „all men are created equal“, slavery still existed in the colonies.", True,
   "Richtig. Dieser Widerspruch zwischen Ideal und Wirklichkeit prägte die US-Geschichte (ideals vs. realities).")
tf("Martin Luther King Jr. gave his famous „I Have a Dream“ speech in Washington, D.C., in 1963.", True,
   "Richtig. Beim March on Washington am 28. August 1963.")
tf("The USA has an official national language written into the Constitution.", False,
   "Falsch. Die Verfassung nennt keine Amtssprache; Englisch ist aber die mit Abstand verbreitetste Sprache.")
for de, en, note in [("Verfassung", ["constitution", "Constitution"], "the Constitution (der USA) – groß, weil Eigenname."),
                     ("Sklaverei", ["slavery"], "slave – slavery; abolition = Abschaffung."),
                     ("Rassentrennung", ["segregation"], "segregation ↔ integration."),
                     ("Bürgerkrieg", ["civil war", "Civil War"], "the Civil War (USA, 1861–1865)."),
                     ("Einwanderer", ["immigrant", "immigrants"], "immigrant – immigration – to immigrate.")]:
    spell(f"Translate into English: „{de}“", en, note, "Achte auf die Schreibweise.")
short("What is the name of the official residence of the US President?", ["the White House", "White House"],
      "Das Weiße Haus in Washington, D.C.")
short("In which city were the Declaration of Independence and the Constitution signed?", ["Philadelphia", "in Philadelphia"],
      "Beide Dokumente wurden in der Independence Hall in Philadelphia (Pennsylvania) unterzeichnet.", "Stadt in Pennsylvania")
order("Put the events in chronological order.", ["arrival of the Pilgrims", "Declaration of Independence", "Civil War",
      "attack on Pearl Harbor", "Civil Rights Act"], "1620 – 1776 – 1861–65 – 1941 – 1964.")
order("Put the steps of a US presidential election in the right order.", ["primaries and caucuses in the states",
      "national party conventions", "election day in November", "the Electoral College votes", "inauguration in January"],
      "Vorwahlen, Parteitage, Wahltag, Wahlleute, Amtseinführung.")
free("„All men are created equal“ – explain in 4–5 sentences to what extent American ideals and American realities have differed in history. Give two examples.",
     "The Declaration of Independence promised that all men are created equal. However, at that time slavery was legal and women "
     "could not vote. After the Civil War slavery was abolished, but segregation continued in the South for almost 100 years. "
     "The Civil Rights Movement fought for equal rights, which led to the Civil Rights Act of 1964. So the ideal was an important "
     "goal, but it took a long time to make it more real.",
     ["zwei passende historische Beispiele", "Ideal und Wirklichkeit gegenübergestellt", "sachlich und ausgewogen formuliert"],
     text=DOI)
mc("What is the national anthem of the USA called?", ["The Star-Spangled Banner", "America the Beautiful", "God Save the King",
   "Yankee Doodle"], 0, "The Star-Spangled Banner ist seit 1931 offiziell die Nationalhymne.")
mc("Which group lived in North America long before European settlers arrived?", ["Native Americans", "the Pilgrims",
   "the Founding Fathers", "the Puritans"], 0, "Native Americans (American Indians) lebten seit Jahrtausenden dort.")
mc("Which event in 1969 is seen as a highlight of the space race?", ["the first moon landing", "the first satellite",
   "the first space station", "the first flight to Mars"], 0, "Apollo 11 – Neil Armstrong betrat am 20. Juli 1969 den Mond.")
tf("The Statue of Liberty was a gift from France.", True, "Richtig. Sie wurde 1886 im Hafen von New York eingeweiht.")
tf("Members of the House of Representatives are elected every two years.", True, "Richtig. Senatoren dagegen für sechs Jahre.")
tf("Washington, D.C. is part of the state of Washington.", False,
   "Falsch. D.C. (District of Columbia) ist ein eigener Bundesdistrikt an der Ostküste; der Staat Washington liegt im Nordwesten.")
match("Match the people and what they are known for.", [["Abraham Lincoln", "President during the Civil War"],
      ["Rosa Parks", "Montgomery Bus Boycott"], ["Thomas Jefferson", "main author of the Declaration of Independence"],
      ["George Washington", "first President of the USA"]], "Wichtige Personen der US-Geschichte.")

# ================================================================== uk (11/12)
topic("uk")
mc("When did Elizabeth I reign?", ["1558–1603", "1837–1901", "1485–1509", "1952–2022"], 0,
   "Elizabeth I. regierte 1558–1603 (Elizabethan Age). 1837–1901: Victoria; 1952–2022: Elizabeth II.", hint="Sie starb 1603; Shakespeare schrieb in ihrer Zeit.")
mc("Which famous victory in 1588 strengthened England under Elizabeth I?", ["the defeat of the Spanish Armada",
   "the Battle of Waterloo", "the Battle of Hastings", "the Battle of Britain"], 0,
   "Der Sieg über die spanische Flotte 1588 machte England zu einer wichtigen Seemacht.", hint="armada = Flotte (spanisch)")
mc("Why is the Elizabethan Age often called a „Golden Age“?", ["because of flourishing literature, theatre, exploration and trade",
   "because England found a lot of gold", "because there were no wars at all", "because the Queen wore golden clothes"], 0,
   "Shakespeare, Marlowe, Entdeckungsfahrten (Drake) und Handel prägten diese Zeit.", hint="Denk an Kunst, Theater und Entdeckungen.")
mc("Which American state was named after Elizabeth I, the „Virgin Queen“?", ["Virginia", "Georgia", "Maryland", "Carolina"], 0,
   "Virginia; Georgia wurde nach George II benannt, Maryland nach Königin Henrietta Maria, Carolina nach Charles I.", hint="virgin = Jungfrau")
mc("In which theatre were many of Shakespeare's plays performed?", ["the Globe Theatre", "the Royal Albert Hall",
   "the Old Vic", "Covent Garden Opera House"], 0, "Das Globe (1599) in London; ein Nachbau steht heute an der Themse.", hint="globe = Erdkugel")
mc("What was meant by „the empire on which the sun never sets“?", ["The British Empire was so large that it was always daytime somewhere in it.",
   "Britain has very long summer days.", "The Queen never slept.", "The Empire only existed in summer."], 0,
   "Um 1920 umfasste das Empire etwa ein Viertel der Landfläche der Erde.", hint="Denk an Zeitzonen.")
mc("Which colony was often called the „jewel in the crown“ of the British Empire?", ["India", "Canada", "Australia", "Jamaica"], 0,
   "Indien war die wirtschaftlich wichtigste Kolonie.", hint="die wirtschaftlich wichtigste Kolonie in Asien")
mc("When did India become independent?", ["1947", "1918", "1960", "1901"], 0,
   "Am 15. August 1947, verbunden mit der Teilung (partition) in Indien und Pakistan.", hint="kurz nach dem Zweiten Weltkrieg")
mc("Which method did Mahatma Gandhi use in the struggle for Indian independence?", ["non-violent resistance",
   "military attacks", "a royal marriage", "buying the country"], 0, "Gewaltfreier Widerstand, z. B. der Salzmarsch 1930.", hint="Gandhi lehnte Gewalt ab.")
mc("What is the Commonwealth of Nations today?", ["a voluntary association of more than 50 countries, most of them former British colonies",
   "a British company", "a military alliance led by the USA", "a part of the European Union"], 0,
   "Die Mitglieder arbeiten freiwillig zusammen; der britische Monarch ist Oberhaupt des Commonwealth.", hint="Die Mitgliedschaft ist freiwillig.")
mc("What does the „Windrush generation“ refer to?", ["people who came from the Caribbean to Britain between 1948 and the 1970s",
   "British soldiers in the Second World War", "the first settlers in Australia", "sailors in the Elizabethan Age"], 0,
   "Benannt nach dem Schiff HMT Empire Windrush, das 1948 Menschen aus der Karibik nach Großbritannien brachte.", hint="Windrush war der Name eines Schiffes (1948).")
mc("What is special about the British constitution?", ["It is not written down in one single document.",
   "It was written by Shakespeare.", "It is the same as the US Constitution.", "It can only be changed by the King."], 0,
   "Uncodified constitution: Gesetze, Gerichtsurteile und Konventionen bilden die Verfassung.", hint="uncodified = nicht in einem Dokument zusammengefasst")
mc("Which house of the UK Parliament is elected by the people?", ["the House of Commons", "the House of Lords",
   "both houses", "neither house"], 0, "Die Members of Parliament (MPs) im House of Commons werden gewählt; die Lords nicht.", hint="commons = das einfache Volk")
mc("What is the voting system for UK general elections called?", ["first past the post", "proportional representation only",
   "Electoral College", "two-round system"], 0,
   "Mehrheitswahlrecht: In jedem Wahlkreis gewinnt der Kandidat mit den meisten Stimmen.", hint="Wer zuerst die Ziellinie überquert, gewinnt.")
mc("Who usually becomes Prime Minister in the UK?", ["the leader of the party with a majority in the House of Commons",
   "the oldest member of the House of Lords", "the person chosen by the King without an election", "the Mayor of London"], 0,
   "Der König ernennt formell den Führer der Mehrheitspartei.", hint="Es zählt die Mehrheit im House of Commons.")
mc("What does „devolution“ mean in the UK?", ["the transfer of some powers to Scotland, Wales and Northern Ireland",
   "leaving the European Union", "the end of the monarchy", "the independence of India"], 0,
   "Seit 1999 haben Schottland, Wales und Nordirland eigene Parlamente bzw. Versammlungen.", hint="Macht wird abgegeben – an wen?")
mc("In which year did the UK hold the referendum on leaving the EU?", ["2016", "2010", "2020", "1973"], 0,
   "Referendum 2016; der Austritt (Brexit) erfolgte am 31. Januar 2020. 1973 trat das UK der EG bei.", hint="Der Austritt selbst war erst 2020.")
mc("What was the result of the Scottish independence referendum in 2014?", ["A majority voted to stay in the UK.",
   "A majority voted for independence.", "The referendum was cancelled.", "Scotland joined Ireland."], 0,
   "Rund 55 % stimmten gegen die Unabhängigkeit.")
mc("Which agreement of 1998 helped bring peace to Northern Ireland?", ["the Good Friday Agreement", "the Treaty of Versailles",
   "the Magna Carta", "the Paris Agreement"], 0, "Das Karfreitagsabkommen beendete weitgehend den Nordirlandkonflikt (the Troubles).", hint="Es wurde an einem Feiertag vor Ostern geschlossen.")
mc("Which document of 1215 limited the power of the English king?", ["Magna Carta", "the Bill of Rights", "the Act of Union",
   "the Good Friday Agreement"], 0, "Die Magna Carta gilt als frühes Dokument zur Begrenzung königlicher Macht.", hint="Latein: die große Urkunde")
mc("Where did the Industrial Revolution begin in the 18th century?", ["in Britain", "in the USA", "in India", "in Australia"], 0,
   "Dampfmaschine, Textilfabriken und Eisenbahn veränderten zuerst Großbritannien.")
mc("Australia: When did the First Fleet arrive and start British colonisation?", ["1788", "1620", "1901", "1947"], 0,
   "1788 in Sydney Cove. Die Aboriginal and Torres Strait Islander peoples lebten schon zehntausende Jahre dort.")
mc("South Africa: What was apartheid?", ["a system of racial segregation that lasted until the early 1990s",
   "a trade agreement with Britain", "a type of government in which the King rules alone", "a sports competition"], 0,
   "1994 fanden die ersten freien Wahlen statt; Nelson Mandela wurde Präsident.", hint="Afrikaans apart = getrennt")
mc("Which two languages are official at the federal level in Canada?", ["English and French", "English and Spanish",
   "English and German", "only English"], 0, "Kanada ist offiziell zweisprachig.")
match("Match the dates and events in British history.", [["1215", "Magna Carta"], ["1588", "defeat of the Spanish Armada"],
      ["1947", "independence of India"], ["1948", "arrival of the Empire Windrush"], ["2020", "the UK leaves the EU"]],
      "Wichtige Daten von der Tudor-Zeit bis heute.")
match("Match the countries and their capitals.", [["Scotland", "Edinburgh"], ["Wales", "Cardiff"], ["Northern Ireland", "Belfast"],
      ["Australia", "Canberra"], ["Canada", "Ottawa"]], "Hauptstädte im Vereinigten Königreich und im Commonwealth.")
match("Match the terms and their meanings.", [["colony", "a country ruled by another country"],
      ["independence", "freedom from control by another country"], ["partition", "division of a country into separate states"],
      ["postcolonial", "after the end of colonial rule"], ["MP", "Member of Parliament"]], "Wortschatz Empire und Politik.")
multi("Which parts of the UK have their own parliament or assembly?", ["Scotland", "Wales", "Northern Ireland", "Cornwall",
      "Yorkshire"], [0, 1, 2], "Devolution betrifft Schottland, Wales und Nordirland; England hat kein eigenes Parlament.")
multi("Which countries were once British colonies?", ["India", "Australia", "Kenya", "Germany", "Brazil"], [0, 1, 2],
      "Deutschland und Brasilien gehörten nie zum British Empire.")
tf("The House of Lords is elected by the British people.", False,
   "Falsch. Die Lords werden ernannt oder erben (zum Teil) ihren Sitz; gewählt wird nur das House of Commons.")
tf("The British monarch is the head of state, but the government is led by the Prime Minister.", True,
   "Richtig: konstitutionelle Monarchie.")
tf("All former British colonies are members of the Commonwealth today.", False,
   "Falsch. Die Mitgliedschaft ist freiwillig; die USA z. B. gehören nicht dazu.")
tf("English is one of the official languages used by India's central government.", True,
   "Richtig. Neben Hindi wird Englisch als Amtssprache der Zentralregierung verwendet.")
tf("William Shakespeare lived during the reign of Queen Victoria.", False, "Falsch. Er lebte 1564–1616, unter Elizabeth I. und James I.")
for de, en, note in [("Weltreich", ["empire"], "the British Empire."), ("Kolonialismus", ["colonialism"], "colony – colonial – colonialism."),
                     ("Unabhängigkeit", ["independence"], "Endung -ence: independence."),
                     ("Unterhaus", ["House of Commons", "the House of Commons"], "House of Commons ↔ House of Lords (Oberhaus)."),
                     ("Premierminister", ["Prime Minister", "prime minister"], "the Prime Minister (PM).")]:
    spell(f"Translate into English: „{de}“", en, note, "Achte auf die Schreibweise.")
short("What is the address of the British Prime Minister's official residence?", ["10 Downing Street", "Ten Downing Street",
      "Number 10 Downing Street", "No. 10 Downing Street"], "10 Downing Street in London.")
order("Put the events in chronological order.", ["Magna Carta", "defeat of the Spanish Armada", "Industrial Revolution begins",
      "independence of India", "Brexit referendum"], "1215 – 1588 – 18. Jh. – 1947 – 2016.")
free("Explain in 4–5 sentences how the history of the British Empire still shapes Britain today.",
     "Because of the Empire, many people from former colonies such as India, Pakistan and the Caribbean came to Britain after 1945. "
     "Today Britain is a multicultural society, and you can see this in food, music and language. The Commonwealth still connects "
     "Britain with many former colonies. At the same time, people discuss the negative sides of colonialism, for example in museums "
     "and schools.",
     ["Bezug zwischen Geschichte und Gegenwart", "mindestens zwei konkrete Beispiele", "ausgewogen und sachlich"])
mc("Which royal house ruled England during the Elizabethan Age?", ["the Tudors", "the Windsors", "the Stuarts", "the Normans"], 0,
   "Elizabeth I. war die letzte Tudor-Monarchin.")
mc("Who is the current monarch of the United Kingdom?", ["King Charles III", "Queen Elizabeth II", "King George VI",
   "King William V"], 0, "Charles III. ist seit September 2022 König.")
mc("What is the official name of the clock tower at the Palace of Westminster?", ["Elizabeth Tower", "Tower Bridge", "the Shard",
   "Marble Arch"], 0, "Seit 2012 heißt der Turm Elizabeth Tower; Big Ben ist eigentlich der Name der großen Glocke.")
mc("What is the capital of India?", ["New Delhi", "Mumbai", "Kolkata", "Chennai"], 0,
   "New Delhi ist Hauptstadt; Mumbai ist die größte Stadt. Kolkata (Kalkutta) war bis 1911 Hauptstadt von Britisch-Indien.")
mc("What is the „Union Jack“?", ["the flag of the United Kingdom", "a British ship", "a famous sailor", "a royal crown"], 0,
   "Die Flagge vereint die Kreuze von England, Schottland und (Nord-)Irland.")
mc("Who was the first Black President of South Africa (1994)?", ["Nelson Mandela", "Mahatma Gandhi", "Desmond Tutu",
   "Kofi Annan"], 0, "Mandela war 27 Jahre in Haft und wurde 1994 Präsident.")
tf("The United Kingdom joined the European Economic Community in 1973.", True, "Richtig; 2020 trat es aus der EU aus.")
tf("Scotland has its own parliament in Edinburgh.", True, "Richtig. Seit 1999 (devolution).")
tf("The Commonwealth is a military alliance.", False, "Falsch. Es ist eine freiwillige Gemeinschaft von Staaten.")
match("Match the words and their meanings.", [["monarchy", "a country ruled by a king or queen"],
      ["referendum", "a vote by the people on one political question"], ["MP", "an elected member of the House of Commons"],
      ["coalition", "a government formed by two or more parties"]], "Wortschatz britische Politik.")
cloze("Complete: The UK is a constitutional ___ (Monarchie). The head of government is the Prime ___.", [["monarchy"], ["Minister"]],
      "constitutional monarchy; Prime Minister.", exact=True)

# ================================================================== media12 (11/12)
topic("media12")
for word, opts, why in [
        ("filter bubble", ["a situation in which algorithms mainly show you content that fits your existing views",
                           "a soap bubble used in film effects", "a type of water filter", "a password manager"],
         "filter bubble: Algorithmen zeigen vor allem, was zu den eigenen Interessen und Meinungen passt."),
        ("echo chamber", ["an online space where people mostly hear opinions that repeat and confirm their own",
                          "a room for recording music", "a radio station", "a cave in the mountains"],
         "In der Echokammer verstärken sich gleiche Meinungen gegenseitig."),
        ("clickbait", ["headlines or pictures designed to make people click, often misleading",
                       "a fishing tool", "a computer mouse", "a secure payment method"],
         "clickbait: reißerische Überschriften für möglichst viele Klicks."),
        ("disinformation", ["false information that is spread on purpose to deceive people",
                            "false information spread by mistake", "information about the weather", "correct but boring news"],
         "disinformation = absichtlich falsch; misinformation = unabsichtlich falsch."),
        ("misinformation", ["false information that is spread without the intention to deceive",
                            "false information spread on purpose", "a secret message", "an official government statement"],
         "misinformation: Jemand teilt etwas Falsches, glaubt es aber selbst."),
        ("deepfake", ["a video, picture or audio file manipulated with AI so that it looks or sounds real",
                      "a very deep swimming pool", "a fake diving licence", "a sad film"],
         "Deepfakes zeigen Menschen bei Dingen, die sie nie gesagt oder getan haben."),
        ("data mining", ["analysing large amounts of data to find patterns, e.g. about users' behaviour",
                         "digging for coal", "deleting data", "buying a new hard drive"],
         "Unternehmen werten Nutzerdaten aus, z. B. für personalisierte Werbung."),
        ("surveillance", ["close observation of people, often by the state or companies", "a holiday camp",
                          "a type of TV show", "a school subject"], "surveillance = Überwachung."),
        ("fact-checking", ["checking whether claims in the media are true", "writing a fictional story",
                           "counting the words in an article", "designing a website"],
         "Faktenchecker prüfen Aussagen anhand verlässlicher Quellen."),
        ("bias", ["a one-sided view that favours one side unfairly", "a neutral report", "a type of camera",
                  "a long article"], "bias = Voreingenommenheit, Einseitigkeit."),
        ("tabloid", ["a popular newspaper with short articles, big headlines and many celebrity stories",
                     "a serious newspaper with long analyses", "a scientific journal", "a TV channel for children"],
         "tabloid (Boulevardzeitung) ↔ quality paper / broadsheet."),
        ("public service broadcasting", ["radio and TV meant to serve the public, e.g. the BBC, financed by a licence fee",
                                         "private TV that only shows adverts", "a streaming service for films",
                                         "a social media platform"],
         "Die BBC wird in Großbritannien hauptsächlich über die licence fee finanziert."),
        ("algorithm", ["a set of rules a computer follows, e.g. to decide which posts you see", "a kind of music",
                       "a type of newspaper", "a law about data"], "Algorithmen steuern, was in Feeds erscheint."),
        ("generative AI", ["artificial intelligence that creates new texts, images or sounds from prompts",
                           "a robot that cleans the house", "a calculator", "a search engine that only lists links"],
         "Generative KI erzeugt Inhalte – die man kritisch prüfen muss."),
        ("AI hallucination", ["an answer from an AI that sounds convincing but is false or invented",
                              "a dream that a robot has", "a very fast computer", "a video game"],
         "KI-Antworten können falsche Fakten oder erfundene Quellen enthalten – deshalb prüfen!")]:
    mc(f"What does „{word}“ mean?", opts, 0, why, "Begriffe aus der Mediendiskussion (media literacy)")
mc("Which advertising strategy uses a famous person to recommend a product?", ["testimonial / celebrity endorsement",
   "bandwagon", "scarcity", "plain folks"], 0, "Ein Star empfiehlt das Produkt – die Sympathie soll sich übertragen.")
mc("„Everyone is wearing them – don't be the only one without!“ Which strategy is this?", ["bandwagon", "testimonial",
   "scarcity", "facts and figures"], 0, "bandwagon: Alle machen mit, also du auch (Gruppendruck).")
mc("„Only 3 left in stock – order now!“ Which strategy is this?", ["scarcity", "bandwagon", "testimonial", "humour"], 0,
   "scarcity: künstliche Knappheit erzeugt Kaufdruck.")
mc("What does the AIDA model describe?", ["the steps of advertising: Attention, Interest, Desire, Action",
   "a type of opera", "the parts of a newspaper", "rules for data protection"], 0,
   "Werbung soll Aufmerksamkeit wecken, Interesse erzeugen, den Wunsch auslösen und zum Kauf führen.")
mc("What is „sponsored content“ or an „ad“ label in an influencer's post supposed to show?", [
   "that the influencer was paid or got something for the post", "that the post is a joke", "that the post is very old",
   "that the photo was taken by a professional"], 0, "Werbung muss als solche erkennbar sein.")
mc("Which source is usually the most reliable for checking a news story?", ["several independent, reputable news outlets",
   "a single anonymous post", "a meme shared by a friend", "the comments under a video"], 0,
   "Mehrere seriöse Quellen vergleichen (lateral reading).")
mc("What is „lateral reading“?", ["leaving a website to check what other sources say about it and its claims",
   "reading a text from right to left", "reading only the headlines", "reading very fast"], 0,
   "Faktenprüfer öffnen neue Tabs, um eine Quelle von außen zu prüfen.")
mc("What is a „broadsheet“?", ["a quality newspaper (originally printed on large paper)", "a tabloid", "a magazine for children",
   "an online forum"], 0, "broadsheet = Qualitätszeitung; tabloid = Boulevardzeitung.")
mc("Which phrase is typical of a neutral news report?", ["According to the police, …", "This is the most shocking thing ever!",
   "Obviously, the minister is a fool.", "You won't believe this!"], 0, "Neutrale Berichte nennen Quellen und vermeiden Wertungen.")
mc("Which of these is a „primary source“?", ["an interview with an eyewitness", "a summary of an article on a blog",
   "a review of a book about the event", "a school textbook chapter"], 0,
   "Primärquelle = direkt vom Ereignis; Sekundärquelle = Bericht darüber.")
multi("Which questions help you check whether an online source is trustworthy?", ["Who is the author or organisation?",
      "Do other reliable sources report the same?", "Is there a date and are sources given?", "Does it have many likes?",
      "Is the headline very emotional?"], [0, 1, 2, 4],
      "Likes sagen nichts über die Wahrheit; sehr emotionale Überschriften sind ein Warnsignal.")
multi("Which are risks of social media?", ["cyberbullying", "addiction-like behaviour", "loss of privacy",
      "access to information", "staying in touch with friends"], [0, 1, 2],
      "Zugang zu Informationen und Kontakt mit Freunden sind Chancen.")
match("Match the advertising strategies and the examples.", [["humour", "a funny talking dog sells crisps"],
      ["facts and figures", "„9 out of 10 dentists recommend …“"], ["scarcity", "„Limited edition – only today!“"],
      ["emotional appeal", "a family laughing together at dinner"]], "Werbestrategien erkennen.")
match("Match the English and German terms.", [["press freedom", "Pressefreiheit"], ["privacy", "Privatsphäre"],
      ["censorship", "Zensur"], ["source", "Quelle"], ["headline", "Schlagzeile"]], "Wortschatz Medien.")
match("Match the media and their typical features.", [["tabloid", "sensational headlines, gossip"],
      ["quality paper", "detailed background reports"], ["podcast", "audio programme you can listen to any time"],
      ["social network", "user-generated content and sharing"]], "Medienlandschaft: traditionell und modern.")
tf("Misinformation and disinformation mean exactly the same.", False,
   "Falsch. Disinformation wird absichtlich verbreitet, misinformation nicht.")
tf("AI tools can produce answers that sound convincing but are wrong.", True,
   "Richtig. Deshalb muss man KI-Ergebnisse mit verlässlichen Quellen prüfen.")
tf("The BBC is mainly financed by advertising.", False,
   "Falsch. Die BBC wird in Großbritannien hauptsächlich über die licence fee finanziert.")
tf("A filter bubble can make people think that everybody shares their opinion.", True,
   "Richtig. Man sieht kaum Gegenpositionen.")
for de, en, note in [("Überwachung", ["surveillance"], "surveillance – Achte auf -ei- und -ance."),
                     ("Datenschutz", ["data protection", "privacy"], "data protection (rechtlich), privacy (Privatsphäre)."),
                     ("Meinungsfreiheit", ["freedom of speech", "freedom of expression"], "freedom of speech / freedom of expression."),
                     ("Zensur", ["censorship"], "censor – censorship."),
                     ("zuverlässig", ["reliable", "trustworthy"], "reliable source = verlässliche Quelle.")]:
    spell(f"Translate into English: „{de}“", en, note, "Achte auf die Schreibweise.")
order("Put the steps of checking a viral post in a sensible order.", ["stop and don't share immediately", "check who posted it",
      "search for the claim in reliable sources", "check the date and the original context", "decide whether to share it"],
      "Erst innehalten, dann Quelle und Inhalt prüfen, dann entscheiden.")
free("Should schools teach media literacy as a separate subject? Write a short comment (5–6 sentences).",
     "In my opinion, media literacy is so important today that it should be taught regularly. Young people get most of their "
     "information from social media, where fake news and deepfakes spread quickly. A separate subject would give students time to "
     "practise checking sources. On the other hand, the timetable is already full, so it could also be part of other subjects. "
     "All in all, I think a separate subject in Years 9 and 10 would be the best solution.",
     ["klare Meinung mit Begründung", "Gegenargument berücksichtigt", "Fachwortschatz (fake news, sources …)", "Fazit"])
mc("What does „to go viral“ mean?", ["to spread very quickly on the internet", "to get a virus on your computer",
   "to delete a post", "to become ill"], 0, "viral = sich rasend schnell verbreiten.")
mc("What is an „op-ed“?", ["an opinion article written by a guest author", "a type of video game", "an advert on TV",
   "a weather forecast"], 0, "op-ed = opposite the editorial page: Meinungsbeitrag eines Gastautors.")
mc("What is the „fourth estate“?", ["the press and the media as a control of political power", "a large farm",
   "the fourth floor of a building", "the House of Lords"], 0, "Die Medien als „vierte Gewalt“ im Staat.")
mc("What does „personalised advertising“ use?", ["data about a person's behaviour and interests", "only the weather",
   "random numbers", "television schedules"], 0, "Daten aus Suchen, Likes und Käufen werden genutzt.")
mc("Which headline is most likely clickbait?", ["You won't believe what this teenager found in her garden!",
   "Council approves new cycle lanes", "Inflation rate falls to 2.1 per cent", "School year starts on 1 September"], 0,
   "Clickbait macht neugierig, verrät aber nichts.")
mc("What does „citizen journalism“ mean?", ["ordinary people collecting and spreading news, e.g. with their phones",
   "news written only by politicians", "news for children", "a newspaper paid by the state"], 0,
   "Bürgerjournalismus – schnell, aber nicht immer geprüft.")
tf("Influencers must make clear when a post is paid advertising.", True, "Richtig. Werbung muss gekennzeichnet sein.")
tf("A deepfake is always easy to recognise.", False, "Falsch. Gute Deepfakes sind kaum zu erkennen; Quellen prüfen hilft.")
tf("Tabloids usually report in a calmer and more detailed way than quality papers.", False,
   "Falsch. Tabloids sind reißerischer und kürzer; quality papers ausführlicher.")
match("Match the terms and their German meanings.", [["media literacy", "Medienkompetenz"], ["algorithm", "Algorithmus"],
      ["misinformation", "Falschinformation"], ["eyewitness", "Augenzeuge"], ["broadcast", "Sendung, senden"]], "Medienwortschatz.")
cloze("Complete: Before you share a post, you should check the ___ (Quelle) and whether the information is ___ (zuverlässig).",
      [["source"], ["reliable", "trustworthy"]], "source = Quelle; reliable = zuverlässig.", exact=True)

# ================================================================== society12 (11/12)
topic("society12")
for word, opts, why in [
        ("generation gap", ["differences in values and attitudes between younger and older people",
                            "a gap in a fence", "a break between two lessons", "a missing page in a book"],
         "generation gap = Generationenkonflikt, -kluft."),
        ("peer pressure", ["influence from people of your own age to behave like them",
                           "pressure from teachers", "air pressure in a tyre", "a type of exam"],
         "peers = Gleichaltrige."),
        ("gender roles", ["expectations about how women and men should behave", "parts in a play", "jobs in a hospital",
                          "rules of a game"], "Geschlechterrollen ändern sich im Lauf der Zeit."),
        ("multiculturalism", ["the coexistence of different cultures in one society", "a type of music", "learning many languages at school",
                              "travelling to many countries"], "multicultural society = multikulturelle Gesellschaft."),
        ("mental health", ["a person's emotional and psychological well-being", "the size of the brain", "a type of medicine",
                           "physical fitness only"], "mental health = psychische Gesundheit."),
        ("automation", ["the use of machines and computers to do work that people used to do", "a car factory", "a robot film",
                        "a job interview"], "Automatisierung verändert die Arbeitswelt."),
        ("gig economy", ["a labour market with many short-term, flexible jobs, often via apps", "the music industry",
                         "a market for concert tickets", "a government department"],
         "Beispiele: Essenslieferanten oder Fahrdienste über Apps."),
        ("lingua franca", ["a language used for communication between people with different first languages",
                           "the language of France", "a dead language", "a secret code"],
         "Englisch ist heute die wichtigste lingua franca weltweit."),
        ("remote work", ["working from home or another place outside the office, often online", "working far away in a mine",
                         "a job without pay", "working at night"], "remote work / working from home."),
        ("globalisation", ["the growing connection of economies, cultures and people around the world",
                           "the study of maps", "the production of globes", "travelling around the world once"],
         "globalisation (BE) / globalization (AE)."),
        ("sustainability", ["meeting the needs of today without harming the chances of future generations",
                            "making things as cheap as possible", "using as much energy as possible", "staying at home"],
         "sustainable = nachhaltig."),
        ("carbon footprint", ["the amount of greenhouse gases caused by a person, product or activity",
                              "a footprint in the snow", "a type of shoe", "black marks on the floor"],
         "CO₂-Fußabdruck."),
        ("refugee", ["a person who has been forced to leave their country because of war, persecution or disaster",
                     "a tourist", "a person who moves for a better job only", "a soldier"],
         "refugee = Flüchtling; migrant ist der allgemeinere Begriff."),
        ("autocracy", ["a system in which one person or a small group has almost unlimited power",
                       "a system with free elections and independent courts", "a car company", "a type of school"],
         "autocracy ↔ democracy."),
        ("peacekeeping", ["international efforts, e.g. by the UN, to keep peace in conflict areas", "a police TV series",
                          "a sports competition", "a holiday programme"], "UN peacekeepers (Blauhelme)."),
        ("genetic engineering", ["changing the genes of living things with scientific methods", "building engines",
                                 "studying family trees", "repairing computers"], "Gentechnik – ein Thema der ethics of science."),
        ("utopia", ["an imagined perfect society", "a very bad society", "a country in Africa", "a computer game"],
         "utopia ↔ dystopia.")]:
    mc(f"What does „{word}“ mean?", opts, 0, why, "Wortschatz der Themenfelder in der Qualifikationsphase")
mc("How many Sustainable Development Goals (SDGs) did the United Nations adopt in 2015?", ["17", "10", "12", "25"], 0,
   "Die 17 Ziele der Agenda 2030, z. B. SDG 13: Climate Action.")
mc("What is the main aim of the Paris Agreement (2015)?", ["to limit global warming to well below 2 °C, ideally 1.5 °C",
   "to build more airports", "to end all trade between countries", "to create a world government"], 0,
   "Das Pariser Klimaabkommen begrenzt die Erderwärmung im Vergleich zum vorindustriellen Niveau.")
mc("Which word describes a job that you do in addition to your main job?", ["a side job", "a career path", "a pension", "a salary"], 0,
   "side job / side hustle = Nebenjob.")
mc("What does „life-long learning“ mean?", ["continuing to learn new skills throughout your whole life", "studying until you are 18",
   "learning only at university", "learning one job for life"], 0, "Wegen des technischen Wandels muss man ständig dazulernen.")
mc("Which statement about English as a global language is true?", ["Many more people speak English as a second or foreign language than as a first language.",
   "English is the first language of most people in the world.", "English is only spoken in the UK and the USA.",
   "English is not used in international business."], 0,
   "Englisch als lingua franca: Die meisten Sprecher sind Nicht-Muttersprachler.")
mc("Which of these is an example of „fair trade“?", ["paying producers in poorer countries a fair price for their products",
   "selling products as cheaply as possible", "banning all imports", "trading only with neighbouring countries"], 0,
   "Fairer Handel soll faire Löhne und Arbeitsbedingungen sichern.")
mc("Which feature is typical of a democracy?", ["free and fair elections", "one party with unlimited power", "no free press",
   "courts controlled by the government"], 0, "Demokratie: freie Wahlen, Gewaltenteilung, Presse- und Meinungsfreiheit.")
mc("In a dystopian novel, which situation is most typical?", ["a state that controls and watches its citizens",
   "a happy village where everyone is free", "a love story without any conflict", "a travel guide to Scotland"], 0,
   "Dystopien warnen vor Überwachung und Unfreiheit, z. B. in George Orwells Nineteen Eighty-Four (1949).")
multi("Which developments are changing the world of work?", ["automation", "digitalisation", "artificial intelligence",
      "the invention of the printing press", "the Elizabethan Age"], [0, 1, 2],
      "Heutige Veränderungen: Automatisierung, Digitalisierung, KI, Globalisierung.")
multi("Which actions are part of a sustainable lifestyle?", ["using public transport", "repairing things instead of buying new ones",
      "eating more seasonal and local food", "taking short-haul flights for weekend trips", "throwing away working phones every year"],
      [0, 1, 2], "Nachhaltig: weniger Ressourcen verbrauchen und Emissionen vermeiden.")
match("Match the global challenges and the SDGs.", [["climate change", "Climate Action"], ["poverty", "No Poverty"],
      ["unequal opportunities for women", "Gender Equality"], ["dirty water", "Clean Water and Sanitation"]],
      "Die SDGs nennen konkrete Ziele für globale Herausforderungen.")
match("Match the words and their German meanings.", [["identity", "Identität"], ["diversity", "Vielfalt"],
      ["prejudice", "Vorurteil"], ["integration", "Integration"], ["discrimination", "Benachteiligung, Diskriminierung"]],
      "Wortschatz: The individual and society.")
match("Match the words and their opposites.", [["democracy", "autocracy"], ["utopia", "dystopia"], ["employed", "unemployed"],
      ["conformity", "individualism"], ["cooperation", "conflict"]], "Gegensatzpaare helfen beim Argumentieren.")
tf("A migrant and a refugee are always the same thing.", False,
   "Falsch. Refugees fliehen vor Krieg oder Verfolgung; migrant ist der allgemeinere Begriff für Menschen, die ihr Land verlassen.")
tf("The Sustainable Development Goals are meant to be reached by 2030.", True, "Richtig: Agenda 2030 der Vereinten Nationen.")
tf("Automation only affects factory jobs, not office jobs.", False,
   "Falsch. Auch Büroarbeit, Übersetzung oder Kundenservice werden durch Software und KI verändert.")
tf("„Conformity“ means behaving in the same way as most other people in a group.", True, "Richtig. Gegenteil: individualism.")
for de, en, note in [("Nachhaltigkeit", ["sustainability"], "sustainable – sustainability."),
                     ("Vielfalt", ["diversity"], "diverse – diversity."),
                     ("Erderwärmung", ["global warming"], "global warming – Erderwärmung."),
                     ("Gleichaltrige", ["peers"], "peer pressure = Gruppendruck."),
                     ("Arbeitsmarkt", ["job market", "labour market", "labor market"], "labour (BE) / labor (AE).")]:
    spell(f"Translate into English: „{de}“", en, note, "Achte auf die Schreibweise.")
cloze("Complete: Many young people feel ___ (Druck) to look perfect on social media, which can affect their mental ___ (Gesundheit).",
      [["pressure"], ["health"]], "pressure = Druck; mental health = psychische Gesundheit.", exact=True)
free("„Artificial intelligence will create more jobs than it destroys.“ Discuss this statement in 5–6 sentences.",
     "Some experts believe that AI will create many new jobs, for example in programming, data analysis and the care sector. "
     "AI can also take over boring tasks, so people have more time for creative work. On the other hand, many routine jobs in "
     "offices and call centres could disappear. Workers will have to learn new skills, which is not easy for everyone. "
     "In conclusion, I think AI will change most jobs, and life-long learning will be the key to keeping up.",
     ["Pro- und Contra-Argumente", "Beispiele aus der Arbeitswelt", "Verknüpfung mit linking words", "begründetes Fazit"])
mc("What does „to make ends meet“ mean?", ["gerade so mit dem Geld auskommen", "einen Streit beenden", "zwei Straßen verbinden",
   "eine Arbeit abschließen"], 0, "Viele Menschen mit niedrigem Einkommen müssen schauen, wie sie über die Runden kommen.")
mc("What is a „work-life balance“?", ["a healthy balance between working time and free time", "a type of salary",
   "a scale at work", "a job in a gym"], 0, "Gleichgewicht zwischen Beruf und Privatleben.")
mc("What is the „glass ceiling“?", ["an invisible barrier that stops some groups, e.g. women, from reaching top positions",
   "a modern office roof", "a window cleaner's job", "a rule against glass bottles"], 0, "Unsichtbare Barriere beim Aufstieg.")
mc("What does „brain drain“ mean?", ["highly qualified people leaving their country to work abroad", "forgetting things",
   "a medical condition", "a type of exam"], 0, "Abwanderung von Fachkräften.")
mc("What is „renewable energy“?", ["energy from sources that do not run out, e.g. wind and sun", "energy from coal",
   "energy from oil", "energy that is stored in batteries only"], 0, "erneuerbare Energien.")
mc("What is a „dystopian“ novel by George Orwell?", ["Nineteen Eighty-Four", "Pride and Prejudice", "Oliver Twist", "Macbeth"], 0,
   "Nineteen Eighty-Four (1949): Big Brother überwacht alle.")
tf("„Diversity“ means variety of people, e.g. of different backgrounds, cultures and ages.", True, "Richtig.")
tf("The United Nations peacekeepers are sometimes called „blue helmets“.", True, "Richtig. Wegen ihrer blauen Helme.")
tf("„Brain drain“ means that a country gains many qualified workers.", False,
   "Falsch. Brain drain = Abwanderung; der Gewinn heißt brain gain.")
order("Put the parts of a discussion in the right order.", ["introduce the topic", "arguments for", "arguments against",
      "weigh the arguments", "give your conclusion"], "Aufbau einer Erörterung (discussion).")
short("Word formation: Make a noun from „equal“.", ["equality"], "equal – equality.", exact=True)

# 0.1.53: Themen aus dem Unterricht (Klassenbuch), Szenen aus tools/gen_schulstoff_bilder.py
def scene(name, fn, *a, **k):
    """Aufgabe mit Bild: scene("szene_park", mc, frage, …)."""
    fn(*a, **k)
    T[-1]["image"] = name


topic("pictures")
PARK, BEACH, ROOM, STREET = "szene_park", "szene_strand", "szene_zimmer", "szene_strasse"
gap("Fill in the preposition: „___ the foreground there is a dog.“", ["In", "in"], "Man sagt in the foreground (im Vordergrund) und in the background (im Hintergrund).", "Im Deutschen heißt es auch „im“ Vordergrund.")
gap("Fill in the preposition: „There is a tree ___ the left.“", ["on"], "on the left = links, on the right = rechts. Im Deutschen gibt es hier keine Präposition.", "Nicht „in“, nicht „at“.")
gap("Fill in the preposition: „There is a lamp ___ the middle of the room.“", ["in"], "in the middle of = in der Mitte von.", "Genau wie im Deutschen „in der Mitte“.")
gap("Fill in the preposition: „___ the top of the picture you can see the sky.“", ["At", "at"], "at the top = oben, at the bottom = unten.", "Bei oben und unten im Bild steht dieselbe Präposition wie in „at the bottom“.")
match("Match the phrases with their German meaning.", [["in the foreground", "im Vordergrund"], ["in the background", "im Hintergrund"], ["on the left", "links"], ["on the right", "rechts"], ["in the middle", "in der Mitte"]], "Mit diesen Angaben weiß jeder, wo er im Bild suchen muss.", "back = hinten")
match("Match the prepositions of place.", [["next to", "neben"], ["behind", "hinter"], ["in front of", "vor"], ["between", "zwischen"], ["under", "unter"]], "Mit Präpositionen beschreibst du, wo etwas ist.", "in front of besteht aus drei Wörtern, die deutsche Übersetzung ist kurz.")
mc("Which tense do you use to say what people are doing in a picture?", ["present progressive", "simple past", "will-future", "past perfect"], 0, "Auf einem Bild passiert etwas gerade: The girl is running. Dafür nimmt man das present progressive.", "Es passiert „gerade jetzt“ im Bild.")
mc("Which sentence describes a picture correctly?", ["The man is reading a newspaper.", "The man reads yesterday a newspaper.", "The man reading a newspaper.", "The man is read a newspaper."], 0, "Das present progressive bildet man mit am/is/are + Verb mit -ing.", "Du brauchst eine Form von be und -ing.")
gap("Put the verb into the present progressive: „The children ___ (play) football.“", ["are playing", "'re playing"], "children ist Mehrzahl, deshalb are + playing.", "Mehrzahl: are")
gap("Put the verb into the present progressive: „A girl ___ (ride) her bike.“", ["is riding", "'s riding"], "Bei ride fällt das stumme -e weg: riding.", "Das stumme -e fällt vor -ing weg.")
gap("Put the verb into the present progressive: „The boy ___ (sit) on the wall.“", ["is sitting", "'s sitting"], "Nach kurzem Vokal wird der Konsonant verdoppelt: sitting.", "Denke an die Verdopplung.")
gap("„There ___ two birds in the sky.“ (is/are)", ["are"], "two birds ist Mehrzahl: There are two birds.", "Wie viele Vögel sind es?")
gap("„There ___ a cat on the bed.“ (is/are)", ["is", "'s"], "a cat ist Einzahl: There is a cat.", "Wie viele Katzen sind es?")
mc("How do you start a picture description?", ["The picture shows a park.", "The picture is showing me yesterday.", "In the end there is a park.", "Dear picture,"], 0, "Zuerst sagst du in einem Satz, was insgesamt zu sehen ist: The picture shows …", "Der erste Satz gibt den Überblick.")
order("Put the steps of a picture description in the right order.", ["Say what the picture shows in general.", "Describe the foreground, the middle and the background.", "Say what the people are doing and how they may feel.", "Give your own opinion about the picture."], "Vom Allgemeinen zum Einzelnen. Die eigene Meinung kommt zum Schluss.", "Die Meinung steht am Ende.")
mc("You are not sure what the man's job is. What do you say?", ["He might be a teacher.", "He must to be a teacher.", "He is never a teacher.", "He be a teacher."], 0, "might be = könnte sein. So drückst du eine Vermutung aus.", "Suche den Ausdruck für „könnte“.")
multi("Which phrases show that you are guessing?", ["Perhaps …", "Maybe …", "I think …", "There are two …", "On the left …"], [0, 1, 2], "Perhaps, maybe und I think zeigen eine Vermutung. Die anderen beschreiben, was man sieht.", "Zwei Ausdrücke sagen nur, wo oder wie viel.")
short("What is the English word for „Vordergrund“?", ["foreground"], "foreground = Vordergrund, background = Hintergrund.", "fore… + ground")
short("What is the English word for „Hintergrund“?", ["background"], "background = Hintergrund. back heißt hinten.", "back… + ground")
tf("„In the picture there is a girl who wears a red jacket now.“ This is the best way to say what she has on.", False, "Falsch. Besser: She is wearing a red jacket. Für das, was jemand gerade anhat, steht das present progressive.", "Was sie gerade trägt: is wearing.")
gap("„The woman is ___ (wear) a blue dress.“", ["wearing"], "is wearing = trägt gerade (Kleidung).", "is + -ing")
scene(PARK, mc, "Look at the picture. What can you see in the foreground?", ["a dog with a ball", "a bench", "mountains", "a church"], 0, "Im Vordergrund, also ganz vorne, sind der Hund und der Ball: In the foreground there is a dog with a ball.", "foreground = vorne im Bild")
scene(PARK, mc, "Look at the picture. What is the man doing?", ["He is reading a newspaper.", "He is sleeping under a tree.", "He is playing with the dog.", "He is riding a bike."], 0, "The man is sitting on the bench and reading a newspaper.", "Schau rechts auf die Bank.")
scene(PARK, mc, "Look at the picture. Where is the tree?", ["on the left", "on the right", "in the sky", "behind the mountains"], 0, "The tree is on the left. Das heißt: links.", "left = links")
scene(PARK, tf, "Look at the picture. „There are mountains in the background.“", True, "Richtig. Die Berge sind hinten: in the background.", "background = hinten")
scene(PARK, gap, "Look at the picture. „The girl is ___ (fly) a kite.“", ["flying"], "to fly a kite = einen Drachen steigen lassen. fly wird zu flying.", "Nur -ing anhängen, das y bleibt.")
scene(PARK, short, "Look at the picture. What colour is the ball?", ["red", "it's red", "it is red"], "The ball is red.", "Auf Deutsch: rot")
scene(PARK, tf, "Look at the picture. „The man is standing next to the bench.“", False, "Falsch. He is sitting on the bench. sit = sitzen, stand = stehen.", "Steht oder sitzt er?")
scene(BEACH, mc, "Look at the picture. What is the boy doing?", ["He is building a sandcastle.", "He is swimming in the sea.", "He is eating ice cream.", "He is sailing a boat."], 0, "to build a sandcastle = eine Sandburg bauen.", "Was steht neben dem Jungen im Sand?")
scene(BEACH, mc, "Look at the picture. What can you see in the background?", ["a sailing boat on the sea", "a crab", "a beach umbrella", "a sandcastle"], 0, "In the background there is a sailing boat. Der Krebs ist im Vordergrund.", "Schau auf das Meer.")
scene(BEACH, gap, "Look at the picture. „The umbrella is ___ the left.“", ["on"], "on the left = links.", "Dieselbe Präposition wie bei „___ the right“.")
scene(BEACH, tf, "Look at the picture. „There is a crab in the foreground.“", True, "Richtig. Der Krebs (crab) ist ganz vorne im Bild.", "crab = Krebs")
scene(BEACH, tf, "Look at the picture. „It is raining at the beach.“", False, "Falsch. The sun is shining. Man sieht die Sonne am Himmel.", "Schau an den Himmel.")
scene(BEACH, mc, "Look at the picture. What is lying under the umbrella?", ["a towel", "a dog", "a book", "a boat"], 0, "There is a towel under the umbrella. towel = Handtuch.", "Man trocknet sich damit ab.")
scene(ROOM, mc, "Look at the picture. Where is the cat?", ["It is on the bed.", "It is under the desk.", "It is in front of the window.", "It is behind the door."], 0, "The cat is on the bed. on = auf.", "Schau links im Bild.")
scene(ROOM, mc, "Look at the picture. What is on the desk?", ["a laptop and a lamp", "a cat", "a skateboard", "a football"], 0, "There is a laptop and a lamp on the desk.", "Der Schreibtisch (desk) steht rechts.")
scene(ROOM, gap, "Look at the picture. „The skateboard is in the ___.“ (Vordergrund)", ["foreground"], "in the foreground = im Vordergrund.", "Vorne: fore…")
scene(ROOM, tf, "Look at the picture. „The window is between the bed and the desk.“", True, "Richtig. between = zwischen. Links steht das Bett, rechts der Schreibtisch.", "between = zwischen")
scene(ROOM, short, "Look at the picture. What is the cat doing? „It is …“ (one word)", ["sleeping", "asleep"], "The cat is sleeping. Ihre Augen sind geschlossen.", "schlafen = sleep")
scene(ROOM, mc, "Look at the picture. What is the weather like outside?", ["It is raining.", "It is snowing.", "The sun is shining.", "It is very windy."], 0, "Man sieht Regentropfen im Fenster: It is raining.", "Schau durch das Fenster.")
scene(STREET, mc, "Look at the picture. What can you see in the middle?", ["a red bus", "a green car", "a blue train", "a yellow taxi"], 0, "In the middle of the picture there is a red bus.", "Es ist ein großes Fahrzeug.")
scene(STREET, mc, "Look at the picture. What is the boy in the foreground doing?", ["He is riding a skateboard.", "He is waiting for the bus.", "He is buying a newspaper.", "He is carrying an umbrella."], 0, "The boy is riding a skateboard. to ride a skateboard = Skateboard fahren.", "Was hat er unter den Füßen?")
scene(STREET, gap, "Look at the picture. „The woman on the right is ___ (hold) an umbrella.“", ["holding"], "is holding = hält gerade.", "hold + -ing")
scene(STREET, tf, "Look at the picture. „There are tall buildings in the background.“", True, "Richtig. Hinter dem Bus stehen hohe Häuser: tall buildings.", "tall = hoch")
scene(STREET, mc, "Look at the picture. What colour is the traffic light?", ["green", "red", "yellow", "blue"], 0, "The traffic light is green. traffic light = Ampel.", "Welches Licht leuchtet, oben oder unten?")
mc("What does „The people look happy“ mean?", ["Die Leute sehen glücklich aus.", "Die Leute schauen nach Glück.", "Die Leute suchen etwas.", "Die Leute sind Schauspieler."], 0, "look + Adjektiv = aussehen: They look happy / tired / surprised.", "look hat hier nichts mit „hinschauen“ zu tun.")
mc("Which sentence is correct?", ["She looks tired.", "She looks tiredly.", "She look tired.", "She is look tired."], 0, "Nach look (aussehen) steht ein Adjektiv, kein Adverb. Bei she kommt ein -s dazu.", "Adjektiv oder Adverb?")
short("Translate into English: „Auf der linken Seite gibt es ein Haus.“ Begin with „On the left …“", ["On the left there is a house", "On the left there's a house", "On the left is a house", "On the left, there is a house"], "On the left there is a house. „Es gibt“ heißt there is.", "es gibt (Einzahl) = there is")
order("Put the words in the right order.", ["In the background", "there", "are", "two", "trees", "."], "Erst die Ortsangabe, dann there are, dann die Sache.", "Der Satz beginnt mit der Ortsangabe.")
scene(PARK, free, "Describe the picture in five sentences. Say what is in the foreground, in the background, on the left and on the right and what the people are doing.", "The picture shows a park. In the foreground there is a dog with a red ball. On the left there is a big tree. On the right an old man is sitting on a bench and reading a newspaper. In the middle a girl is flying a kite, and in the background you can see mountains.", ["at least five sentences", "in the foreground/background, on the left/right are used correctly", "present progressive for what the people are doing"])
scene(STREET, free, "Describe the picture in five sentences. Say how the people may feel and give a reason.", "The picture shows a street in a big city. In the middle there is a red bus. In the foreground a boy is riding a skateboard. On the right a woman is holding a green umbrella. I think the boy is happy because he is smiling.", ["at least five sentences", "present progressive", "one guess with I think, maybe or perhaps and a reason"])

topic("restaurant")
MENU = "THE GREEN APPLE\n\nStarters\nTomato soup £3.50\nGarlic bread £2.80\n\nMain courses\nFish and chips £8.90\nVegetable pizza £7.50\nChicken curry with rice £9.20\n\nDesserts\nApple pie with cream £3.90\nIce cream (two scoops) £2.60\n\nDrinks\nOrange juice £2.20\nMineral water £1.50"
DIAL = "Waiter: Good evening. Do you have a reservation?\nMia: Yes, a table for two. The name is Miller.\nWaiter: This way, please. Here is the menu.\n(five minutes later)\nWaiter: Are you ready to order?\nMia: Yes, I'd like the vegetable pizza, please.\nBen: And I'll have the chicken curry. Is it very spicy?\nWaiter: No, it's quite mild. Anything to drink?\nBen: Two orange juices, please."
gap("Du möchtest zahlen: „Could I have the ___, please?“", ["bill", "check"], "the bill = die Rechnung (in den USA: the check).", "Vier Buchstaben, beginnt mit b.")
gap("„Could I see the ___, please?“ (Speisekarte)", ["menu"], "menu = Speisekarte. Vorsicht: Das deutsche „Menü“ heißt set meal.", "Es klingt ähnlich wie „Menü“.")
gap("„I'd ___ the soup, please.“", ["like"], "I'd like = I would like = ich hätte gern.", "Ich hätte gern: I'd …")
gap("„I'll ___ the fish and chips, please.“", ["have", "take", "try"], "Beim Bestellen sagt man I'll have …", "Wörtlich: „Ich werde … haben.“")
mc("Which sentence is the most polite?", ["Could I have some water, please?", "Give me water!", "I want water.", "Water, now."], 0, "Mit Could I have … please? bestellst du höflich. I want klingt unhöflich.", "Achte auf please und could.")
match("Who says it?", [["Are you ready to order?", "the waiter: He asks for the order."], ["I'd like the soup, please.", "the guest: He orders food."]], "Der Kellner (waiter) nimmt die Bestellung auf, der Gast (guest) bestellt.", "ready to order = bereit zu bestellen")
match("Match the parts of a meal.", [["starter", "Vorspeise"], ["main course", "Hauptgericht"], ["dessert", "Nachtisch"], ["drink", "Getränk"]], "Diese Überschriften stehen auf fast jeder englischen Speisekarte.", "start = anfangen")
match("Match the people and things.", [["waiter", "Kellner"], ["waitress", "Kellnerin"], ["bill", "Rechnung"], ["tip", "Trinkgeld"], ["order", "Bestellung"]], "Mit diesen Wörtern verstehst du jeden Restaurantdialog.", "-ess ist oft die weibliche Form.")
order("Put the dialogue in the right order.", ["Good evening. A table for two, please.", "Of course. Here is the menu.", "I'd like the chicken curry, please.", "Could I have the bill, please?"], "Erst der Tisch, dann die Karte, dann die Bestellung und zum Schluss die Rechnung.", "Wann bezahlt man?")
order("Put the steps of a visit to a restaurant in the right order.", ["You sit down at a table.", "You read the menu.", "You order your meal.", "You eat.", "You pay the bill."], "sit down, read the menu, order, eat, pay.", "Zuerst brauchst du einen Platz.")
mc("The waiter says: „Anything to drink?“ What do you answer?", ["An orange juice, please.", "Yes, I am hungry.", "The bill is on the table.", "I'm from Germany."], 0, "Er fragt, ob du etwas trinken möchtest.", "drink = trinken")
mc("The waiter says: „Here you are.“ What does he mean?", ["Bitte schön, hier ist es.", "Hier bist du.", "Wo sind Sie?", "Sie müssen gehen."], 0, "Here you are sagt man, wenn man jemandem etwas gibt.", "Er stellt gerade das Essen auf den Tisch.")
mc("What do you say when somebody says „Thank you“?", ["You're welcome.", "Please.", "Here is please.", "Thanks you too."], 0, "„Bitte“ nach einem Danke heißt You're welcome. please steht nur bei Bitten.", "Nicht „please“.")
mc("What do you say before a meal?", ["Enjoy your meal!", "Good appetite meal!", "Have a good eat!", "Cheers to food!"], 0, "Enjoy your meal! = Guten Appetit!", "enjoy = genießen")
tf("In English you say „I become a pizza“ when you order.", False, "Falsch. become heißt „werden“. Richtig: I'd like a pizza oder Can I have a pizza?", "become ist ein falscher Freund.")
mc("What does „I become a soup“ really mean?", ["Ich werde eine Suppe.", "Ich bekomme eine Suppe.", "Ich bestelle eine Suppe.", "Ich mag Suppe."], 0, "become = werden. „bekommen“ heißt get oder beim Bestellen have.", "become ist nicht „bekommen“.")
mc("Look at the menu. How much is the tomato soup?", ["£3.50", "£2.80", "£3.90", "£7.50"], 0, "Tomato soup steht bei den starters und kostet £3.50.", "Suche unter Starters.", text=MENU)
mc("Look at the menu. Which main course has no meat and no fish?", ["vegetable pizza", "fish and chips", "chicken curry with rice", "apple pie"], 0, "Vegetable pizza ist die Pizza mit Gemüse. Apple pie ist kein Hauptgericht, sondern ein Nachtisch.", "vegetable = Gemüse", text=MENU)
short("Look at the menu. You order fish and chips and a mineral water. How much is it? (£…)", ["£10.40", "10.40 £", "10.40 pounds"], "£8.90 + £1.50 = £10.40.", "Addiere £8.90 und £1.50.", text=MENU, strict=True)
mc("Look at the menu. Which dessert is cheaper?", ["ice cream", "apple pie with cream", "garlic bread", "tomato soup"], 0, "Ice cream kostet £2.60, apple pie £3.90. Die anderen beiden sind keine desserts.", "cheaper = billiger", text=MENU)
tf("Look at the menu. „You can get the apple pie with cream.“", True, "Richtig. Auf der Karte steht: Apple pie with cream. cream = Sahne.", "Suche unter Desserts.", text=MENU)
multi("Look at the menu. Which dishes are starters?", ["tomato soup", "garlic bread", "chicken curry", "ice cream"], [0, 1], "Starters sind Vorspeisen. Curry ist ein Hauptgericht, Eis ein Nachtisch.", "Suche die Überschrift Starters.", text=MENU)
mc("Read the dialogue. How many people want to eat?", ["two", "one", "three", "five"], 0, "Mia sagt: a table for two.", "Lies Mias ersten Satz.", text=DIAL)
mc("Read the dialogue. What does Mia order?", ["the vegetable pizza", "the chicken curry", "the soup", "nothing"], 0, "Mia: I'd like the vegetable pizza, please.", "Suche den Satz mit „I'd like“.", text=DIAL)
tf("Read the dialogue. „The curry is very spicy.“", False, "Falsch. Der Kellner sagt: No, it's quite mild. mild ist das Gegenteil von spicy (scharf).", "Was antwortet der Kellner Ben?", text=DIAL)
short("Read the dialogue. What do they want to drink? (two words)", ["orange juice", "orange juices", "two orange juices"], "Ben bestellt two orange juices.", "Lies die letzte Zeile.", text=DIAL)
mc("Read the dialogue. Why does the waiter ask for the name?", ["Because they have a reservation.", "Because he knows Mia.", "Because it is Mia's birthday.", "Because the restaurant is closed."], 0, "Mia hat einen Tisch reserviert. reservation = Reservierung.", "Was fragt der Kellner ganz am Anfang?", text=DIAL)
gap("„A table ___ four, please.“", ["for"], "a table for four = ein Tisch für vier Personen.", "für = …")
gap("„Are you ready ___ order?“", ["to"], "ready to + Verb: bereit, etwas zu tun.", "ready + … + Verb")
gap("„What ___ you like to drink?“", ["would"], "What would you like? = Was möchten Sie? would you like ist höflicher als do you want.", "Höfliche Form: … you like")
gap("„Can I ___ your order?“", ["take"], "to take an order = eine Bestellung aufnehmen.", "Der Kellner „nimmt“ sie auf.")
match("Match the questions and answers.", [["How would you like your steak?", "Medium, please."], ["Still or sparkling water?", "Sparkling, please."], ["Would you like a dessert?", "No, thank you. I'm full."], ["Can I pay by card?", "Yes, of course."]], "still = ohne Kohlensäure, sparkling = mit Kohlensäure.", "Achte auf das Stichwort in jeder Frage.")
mc("You can't eat nuts. What do you say?", ["I'm allergic to nuts.", "I'm nuts.", "I like nuts very much.", "Nuts are allergic to me."], 0, "to be allergic to = allergisch sein gegen. I'm nuts bedeutet „Ich bin verrückt“.", "allergisch gegen = allergic to")
mc("The soup is cold. What do you say politely?", ["Excuse me, I'm afraid my soup is cold.", "Hey, cold soup!", "You are a bad cook.", "I don't pay, bye."], 0, "Mit Excuse me und I'm afraid klingt eine Beschwerde höflich. I'm afraid heißt hier „leider“.", "Höflich beginnt man mit Excuse me.")
mc("What does „I'm afraid we don't have any pizza today“ mean?", ["Leider haben wir heute keine Pizza.", "Ich habe Angst vor Pizza.", "Wir haben heute nur Pizza.", "Die Pizza ist gefährlich."], 0, "I'm afraid leitet eine schlechte Nachricht höflich ein: leider.", "Der Kellner hat keine Angst.")
mc("What is a vegetarian?", ["a person who doesn't eat meat", "a person who sells vegetables", "a doctor for animals", "a kind of soup"], 0, "Vegetarier essen kein Fleisch und keinen Fisch. Ein Tierarzt ist ein vet.", "vegetable = Gemüse")
multi("Which sentences does a guest say?", ["Could we have the bill, please?", "Is there any meat in this dish?", "We'd like a table by the window.", "May I take your order?", "Here is your menu, sir."], [0, 1, 2], "May I take your order? und Here is your menu sagt der Kellner.", "guest = Gast")
gap("Fill in some or any: „Would you like ___ bread with your soup?“", ["some"], "Bei höflichen Angeboten steht some, auch in einer Frage.", "Es ist ein Angebot.")
gap("Fill in some or any: „We don't have ___ fish today.“", ["any"], "In verneinten Sätzen steht any.", "Der Satz ist verneint.")
gap("Fill in much or many: „How ___ is the pizza?“", ["much"], "Nach dem Preis fragt man mit How much.", "Frage nach dem Preis")
short("Translate into English: „Ich hätte gern eine Suppe, bitte.“", ["I'd like a soup, please", "I would like a soup, please", "I'd like some soup, please", "I would like some soup, please", "I'd like soup, please"], "ich hätte gern = I'd like (I would like).", "Beginne mit I'd …")
short("Translate into English: „Die Rechnung, bitte.“", ["The bill, please", "The check, please", "Could I have the bill, please", "Can I have the bill, please"], "Rechnung = bill (britisch) oder check (amerikanisch).", "Rechnung = b…")
mc("In Britain you see „Service not included“ on the bill. What does it mean?", ["Das Trinkgeld ist noch nicht im Preis enthalten.", "Es gibt keine Bedienung.", "Das Essen ist kostenlos.", "Man darf nicht mit Karte zahlen."], 0, "service = Bedienung, included = enthalten. Oft gibt man dann etwa 10 Prozent tip.", "not included = nicht enthalten")
match("Match the opposites.", [["hot", "cold"], ["sweet", "sour"], ["cheap", "expensive"], ["full", "hungry"]], "Diese Adjektive brauchst du, um Essen und Preise zu beschreiben.", "cheap = billig")
mc("What does „What do you recommend?“ mean?", ["Was empfehlen Sie?", "Was kostet das?", "Was ist das?", "Wann öffnen Sie?"], 0, "to recommend = empfehlen. So fragst du nach einem Tipp des Kellners.", "Man fragt nach einem Tipp.")
order("Put the words in the right order.", ["Could", "we", "have", "a table", "by the window", "?"], "Bei Fragen mit could steht could am Anfang, dann das Subjekt.", "Es ist eine Frage.")
free("Write a dialogue at a restaurant: The waiter says hello, you order a meal and a drink, and you pay at the end. Write at least eight lines.", "Waiter: Good evening. Can I help you?\nMe: A table for one, please.\nWaiter: Here is the menu.\nMe: Thank you. I'd like the fish and chips, please.\nWaiter: Anything to drink?\nMe: A mineral water, please.\nWaiter: Here you are. Enjoy your meal!\nMe: Thank you. Could I have the bill, please?", ["at least eight lines", "polite phrases (I'd like, Could I have, please)", "greeting, order and bill are there"])
free("Something is wrong with your meal. Write what you say and what the waiter answers (at least four lines). Be polite.", "Me: Excuse me, I'm afraid this is the wrong meal. I ordered the vegetable pizza.\nWaiter: Oh, I'm very sorry. I'll change it at once.\nMe: Thank you very much.\nWaiter: You're welcome. Would you like a free drink?", ["the problem is clear", "polite phrases like Excuse me, I'm afraid, sorry", "at least four lines"])

topic("fitness")
TOM = "Tom is thirteen and loves sports. On Mondays and Thursdays he goes swimming before school. On Wednesdays he plays basketball with his friends in the park. He doesn't do any sport on Fridays because he has guitar lessons. At the weekend he sometimes goes running with his mum. „I always sleep well after training,“ he says."
GYM = "FIT4TEENS – the youth gym\n\nOpen: Monday to Friday 2 pm – 8 pm, Saturday 10 am – 4 pm, closed on Sundays\nAge: 12 to 17\nPrice: £15 a month, first visit free\nCourses: yoga (Tuesday), climbing (Wednesday), dance (Friday)\nPlease bring clean trainers, a towel and a bottle of water."
ZOE = "Zoe used to spend every afternoon on the sofa. Last year her friend Amy took her to a climbing hall. At first Zoe was scared and her arms hurt the next day. But she went back every week. Now she can climb a wall of twelve metres. „I'm stronger, but the best thing is that I believe in myself,“ Zoe says. Next month she will take part in her first competition."
mc("How often does Tom go swimming?", ["twice a week", "once a week", "three times a week", "every day"], 0, "On Mondays and Thursdays, das sind zwei Tage: twice a week.", "Zähle die Tage im zweiten Satz.", text=TOM)
mc("When does Tom go swimming?", ["before school", "after school", "at the weekend", "at night"], 0, "Im Text steht: he goes swimming before school. before = vor.", "Suche „swimming“ im Text.", text=TOM)
mc("Why doesn't Tom do sport on Fridays?", ["He has guitar lessons.", "He is tired.", "He plays basketball.", "The pool is closed."], 0, "because he has guitar lessons. Nach because steht der Grund.", "Suche das Wort because.", text=TOM)
tf("Tom goes running every weekend.", False, "Falsch. Im Text steht sometimes (manchmal), nicht every weekend.", "Achte auf das Häufigkeitswort.", text=TOM)
short("Who does Tom go running with? (with his …)", ["mum", "his mum", "with his mum", "mother"], "He sometimes goes running with his mum.", "Lies den vorletzten Satz über das Wochenende.", text=TOM)
short("Where does Tom play basketball? (in the …)", ["park", "in the park", "the park"], "He plays basketball with his friends in the park.", "Suche „basketball“ im Text.", text=TOM)
order("Put Tom's week in the right order.", ["swimming (first time)", "basketball", "swimming (second time)", "guitar lessons", "running with his mum"], "Montag, Mittwoch, Donnerstag, Freitag, Wochenende.", "Schreibe dir die Wochentage dazu.", text=TOM)
mc("What does Tom say about his sleep?", ["He sleeps well after training.", "He can't sleep after training.", "He sleeps in the park.", "He never sleeps well."], 0, "I always sleep well after training. well = gut.", "Lies den letzten Satz.", text=TOM)
mc("When is the gym closed?", ["on Sundays", "on Saturdays", "on Mondays", "on Fridays"], 0, "closed on Sundays = sonntags geschlossen.", "closed = geschlossen", text=GYM)
mc("Can a ten-year-old join the gym?", ["No, you must be at least twelve.", "Yes, everybody can join.", "Yes, but only on Tuesdays.", "No, you must be eighteen."], 0, "Age: 12 to 17. Mit zehn Jahren ist man zu jung.", "Suche die Zeile Age.", text=GYM)
short("How much is one month at the gym? (£…)", ["£15", "15 £", "15 pounds"], "£15 a month = 15 Pfund im Monat.", "Suche die Zeile Price.", text=GYM, strict=True)
tf("You have to pay for your first visit.", False, "Falsch. first visit free = der erste Besuch ist kostenlos.", "free = kostenlos", text=GYM)
mc("On which day can you go climbing?", ["Wednesday", "Tuesday", "Friday", "Saturday"], 0, "climbing (Wednesday). climbing = Klettern.", "Suche die Zeile Courses.", text=GYM)
multi("What should you bring?", ["a towel", "clean trainers", "a bottle of water", "a yoga mat", "your school bag"], [0, 1, 2], "Please bring clean trainers, a towel and a bottle of water.", "Lies die letzte Zeile.", text=GYM)
mc("What are „trainers“ in this text?", ["sports shoes", "people who train you", "trains", "towels"], 0, "trainers sind im britischen Englisch Turnschuhe. Den Trainer nennt man coach.", "Man soll sie „clean“ mitbringen.", text=GYM)
mc("What did Zoe do before she started climbing?", ["She spent her afternoons on the sofa.", "She played football.", "She went swimming.", "She worked in a climbing hall."], 0, "used to spend = verbrachte früher immer. Früher saß Zoe jeden Nachmittag auf dem Sofa.", "Lies den ersten Satz.", text=ZOE)
mc("How did Zoe feel at first?", ["She was scared.", "She was bored.", "She was angry.", "She was proud."], 0, "At first Zoe was scared. scared = ängstlich.", "at first = zuerst", text=ZOE)
tf("Zoe gave up after the first time.", False, "Falsch. But she went back every week. Sie ging jede Woche wieder hin. to give up = aufgeben.", "Was tat sie jede Woche?", text=ZOE)
short("How high is the wall Zoe can climb now? (… metres)", ["12", "12 metres", "twelve", "twelve metres", "12 m"], "a wall of twelve metres = eine zwölf Meter hohe Wand.", "Suche eine Zahl im Text.", text=ZOE, strict=True)
mc("What is the best thing for Zoe?", ["She believes in herself.", "She has a new sofa.", "She has won a competition.", "Her arms hurt."], 0, "the best thing is that I believe in myself = Sie glaubt an sich.", "Lies, was Zoe selbst sagt.", text=ZOE)
mc("What will happen next month?", ["Zoe will take part in a competition.", "Zoe will stop climbing.", "Amy will move away.", "The hall will close."], 0, "to take part in = teilnehmen an, competition = Wettkampf.", "Lies den letzten Satz.", text=ZOE)
order("Put the events in the right order.", ["Zoe spent every afternoon on the sofa.", "Amy took her to a climbing hall.", "Her arms hurt the next day.", "Zoe can climb a wall of twelve metres.", "Zoe will take part in a competition."], "Früher, letztes Jahr, am nächsten Tag, jetzt, nächsten Monat.", "Achte auf last year, next day, now und next month.", text=ZOE)
match("Match the sports with their German names.", [["swimming", "Schwimmen"], ["climbing", "Klettern"], ["rowing", "Rudern"], ["cycling", "Radfahren"], ["horse riding", "Reiten"]], "Viele Sportarten enden im Englischen auf -ing.", "horse = Pferd")
match("Match the equipment with the sport.", [["racket", "tennis"], ["goggles", "swimming"], ["helmet", "cycling"], ["boxing gloves", "boxing"]], "racket = Schläger, goggles = Schwimmbrille, helmet = Helm, gloves = Handschuhe.", "goggles schützen die Augen.")
mc("Which word fits: „Let's ___ judo.“?", ["do", "play", "go", "make"], 0, "do steht bei Kampfsport und Übungen: do judo, do yoga, do gymnastics.", "Weder ein Ballspiel noch ein Wort auf -ing.")
gap("play, do or go? „They ___ football every Tuesday.“", ["play"], "play steht bei Ballspielen und Spielen mit Mannschaften.", "Es ist ein Ballspiel.")
gap("play, do or go? „I ___ swimming on Mondays.“", ["go"], "go steht bei Sportarten auf -ing: go swimming, go running, go climbing.", "Achte auf die Endung -ing.")
gap("play, do or go? „We ___ yoga in the morning.“", ["do"], "do yoga. do steht bei Übungen ohne Ball und ohne -ing.", "Wie bei gymnastics.")
match("play, do or go? Match the sports.", [["play", "basketball"], ["do", "gymnastics"], ["go", "skiing"]], "play + Ballspiel, do + Übung oder Kampfsport, go + -ing-Form.", "Welches Wort endet auf -ing?")
short("What is the English word for „Mannschaft“?", ["team"], "team = Mannschaft. to be in a team = in einer Mannschaft sein.", "Das Wort benutzt man auch im Deutschen.")
short("What is the English word for „gesund“?", ["healthy"], "healthy = gesund, unhealthy = ungesund. health = Gesundheit.", "Beginnt mit h.")
mc("Which breakfast is the healthiest?", ["muesli with fruit and milk", "crisps and cola", "three chocolate bars", "nothing at all"], 0, "Müsli mit Obst gibt lange Energie und enthält Vitamine. healthiest = am gesündesten.", "fruit = Obst")
multi("What is good for your fitness?", ["getting enough sleep", "drinking water", "taking the stairs", "sitting all day", "skipping breakfast every day"], [0, 1, 2], "Schlaf, Wasser und Bewegung helfen. to take the stairs = die Treppe nehmen, to skip = auslassen.", "Womit bewegst du dich oder erholst dich?")
order("Put the parts of a training in the right order.", ["warm up", "do the main exercises", "cool down and stretch", "have a shower"], "Zuerst aufwärmen (warm up), dann die Übungen, dann abkühlen und dehnen (stretch).", "Was macht man, bevor man richtig anfängt?")
mc("Why should you warm up before sport?", ["You don't get hurt so easily.", "You sleep better in the lesson.", "You are faster at home.", "You don't need water."], 0, "Warme Muskeln verletzen sich nicht so leicht. to get hurt = sich verletzen.", "Denke an deine Muskeln.")
match("Match the body parts.", [["knee", "Knie"], ["shoulder", "Schulter"], ["stomach", "Bauch, Magen"], ["ankle", "Fußgelenk"], ["wrist", "Handgelenk"]], "Bei knee spricht man das k nicht aus.", "Beginne mit dem Wort, das fast wie im Deutschen klingt.")
mc("What does „to work out“ mean?", ["trainieren", "draußen arbeiten", "Hausaufgaben machen", "ausgehen"], 0, "to work out = trainieren, a workout = eine Trainingseinheit.", "Das macht man im Fitnessstudio.")
gap("Fill in the comparative: „Running is ___ (tiring) than walking.“", ["more tiring"], "Längere Adjektive steigert man mit more.", "more oder -er?")
gap("Fill in the superlative: „She is the ___ (fast) runner in our class.“", ["fastest"], "Kurze Adjektive: fast, faster, the fastest.", "the + -est")
mc("„He plays football very well.“ Why „well“ and not „good“?", ["because it describes how he plays (adverb)", "because football is a noun", "because he is a boy", "good is always wrong"], 0, "well ist das Adverb zu good. Es beschreibt das Verb plays.", "Wie spielt er? Das fragt nach einem Adverb.")
gap("Put in the adverb: „She swims ___ (quick).“", ["quickly"], "Das Adverb bildet man meist mit -ly: quick wird zu quickly.", "Adjektiv + -ly")
mc("What is a „referee“?", ["the person who makes sure everyone follows the rules", "the best player", "a kind of ball", "a person who watches the match at home"], 0, "referee = Schiedsrichter.", "Diese Person hat eine Pfeife.")
match("Match win, beat, lose and draw.", [["to win a match", "ein Spiel gewinnen"], ["to beat a team", "eine Mannschaft besiegen"], ["to lose a match", "ein Spiel verlieren"], ["to draw", "unentschieden spielen"]], "win + Spiel oder Preis, beat + Gegner.", "beat steht mit dem Gegner.")
mc("Which sentence is correct?", ["We beat the other team 3–1.", "We won the other team 3–1.", "We winned the other team.", "We did beat to the other team."], 0, "Einen Gegner „besiegt“ man: beat. Ein Spiel „gewinnt“ man: win a match.", "win a match, beat a …")
cloze("Fill in the missing words: „I go ___ (laufen) three ___ a week.“", [["running", "jogging"], ["times"]], "go running und three times a week = dreimal pro Woche.", "dreimal = three …")
mc("How do you find information quickly in a text?", ["You look for key words like names, numbers and days.", "You translate every word.", "You read only the title.", "You start to guess."], 0, "Das heißt scanning: den Text gezielt nach Stichwörtern absuchen.", "Du musst nicht jedes Wort verstehen.")
free("Write a short text (at least six sentences) about your sports week or about a sport you would like to try.", "I like sports. On Tuesdays I go swimming with my friend. We always warm up before we start. On Saturdays I sometimes play badminton with my dad. He plays better than me, but I'm faster. Next year I would like to try climbing because it looks exciting.", ["at least six sentences", "play, do and go are used correctly", "at least two time phrases like on Tuesdays, sometimes, twice a week"])
free("Give a friend five tips for a fit and healthy life. Use should or shouldn't.", "You should sleep at least nine hours. You should drink enough water. You should go to school by bike. You shouldn't eat too many sweets. You shouldn't look at your phone in bed.", ["five tips", "should or shouldn't + infinitive"])

topic("correcting")
short("Correct the sentence: „She don't like pizza.“", ["She doesn't like pizza", "She does not like pizza"], "Bei he, she, it steht doesn't, nicht don't.", "he, she, it: das s muss mit.")
short("Correct the sentence: „He go to school by bus.“", ["He goes to school by bus"], "he + Verb mit -s: goes (bei go mit -es).", "Schau dir das Verb an.")
short("Correct the sentence: „I am going to school yesterday.“", ["I went to school yesterday", "Yesterday I went to school"], "yesterday verlangt das simple past: went.", "yesterday = gestern")
short("Correct the sentence: „We was at home.“", ["We were at home"], "we, you, they + were. was steht nur bei I, he, she, it.", "was oder were?")
short("Correct the sentence: „There is three cats.“", ["There are three cats"], "three cats ist Mehrzahl: There are.", "Einzahl oder Mehrzahl?")
short("Correct the sentence: „He can to swim.“", ["He can swim"], "Nach can steht die Grundform ohne to.", "Ein kleines Wort ist zu viel.")
short("Correct the sentence: „Does he plays tennis?“", ["Does he play tennis?"], "Das -s steckt schon in does. Danach kommt die Grundform.", "Das -s darf nur einmal vorkommen.")
short("Correct the sentence: „I didn't saw him.“", ["I didn't see him", "I did not see him"], "Nach didn't steht die Grundform: see.", "Die Vergangenheit steckt schon in didn't.")
short("Correct the sentence: „She is more older than me.“", ["She is older than me", "She's older than me", "She is older than I am"], "older ist schon gesteigert. more und -er zusammen ist doppelt.", "Ein Wort ist zu viel.")
short("Correct the sentence: „My brother is taller then me.“", ["My brother is taller than me", "My brother is taller than I am"], "than = als (Vergleich), then = dann.", "Ein Buchstabe ist falsch.")
short("Correct the sentence: „They are play football now.“", ["They are playing football now", "They're playing football now"], "now verlangt das present progressive: are + playing.", "Es fehlt eine Endung.")
short("Correct the sentence: „I have a informations for you.“ Begin with „I have some …“", ["I have some information for you"], "information hat im Englischen keine Mehrzahl und kein a.", "information bleibt immer in der Einzahl.")
short("Correct the plural: „two childs“", ["two children", "children"], "child, children ist eine unregelmäßige Mehrzahl.", "Die Mehrzahl ist unregelmäßig.")
short("Correct the spelling: „I recieve a letter.“", ["I receive a letter"], "receive schreibt man mit ei nach dem c.", "Vertausche zwei Buchstaben.")
short("Correct the spelling: „tommorow“", ["tomorrow"], "tomorrow: ein m, zwei r.", "Ein m, zwei r.")
short("Correct the spelling: „becouse“", ["because"], "because schreibt man mit au.", "be + cause")
mc("Find the mistake: „My sister like chocolate.“", ["like muss likes heißen.", "My muss I heißen.", "chocolate muss chocolates heißen.", "Der Satz ist richtig."], 0, "my sister = she, also likes.", "Ersetze my sister durch she.")
mc("Find the mistake: „Yesterday we go to the cinema.“", ["go muss went heißen.", "cinema muss cinemas heißen.", "we muss us heißen.", "Der Satz ist richtig."], 0, "Yesterday zeigt die Vergangenheit: went.", "Achte auf das Zeitwort am Anfang.")
mc("Which sentence is correct?", ["I don't have any money.", "I don't have no money.", "I haven't no money.", "I no have money."], 0, "Eine Verneinung reicht. Nach don't steht any.", "Im Englischen verneint man nur einmal.")
mc("Which sentence is correct?", ["He is good at maths.", "He is good in maths.", "He is well at maths.", "He goods maths."], 0, "good at = gut in.", "Die Präposition ist anders als im Deutschen.")
mc("Which sentence is correct?", ["I have been to London.", "I have be to London.", "I has been to London.", "I have went to London."], 0, "present perfect: have + 3. Form. be, was/were, been.", "Die dritte Form von be ist gesucht.")
mc("Which sentence is correct?", ["She speaks English very well.", "She speaks very well English.", "She very well speaks English.", "She speak English very well."], 0, "Zwischen Verb und Objekt darf nichts stehen: speaks English. Die Angabe „wie“ kommt danach.", "Verb und Objekt bleiben zusammen.")
mc("Which sentence is correct?", ["We often play tennis.", "We play often tennis.", "Often play we tennis.", "We tennis often play."], 0, "often steht vor dem Vollverb.", "Häufigkeitswörter stehen vor dem Verb.")
mc("Which sentence has a mistake?", ["He doesn't likes milk.", "He doesn't like milk.", "He likes milk.", "Does he like milk?"], 0, "Nach doesn't steht die Grundform: like.", "Zähle, wie oft das -s vorkommt.")
tf("This sentence is correct: „I'm agree with you.“", False, "Falsch. agree ist ein Verb: I agree with you.", "„zustimmen“ ist ein Verb.")
tf("This sentence is correct: „There are a lot of people.“", True, "Richtig. people ist Mehrzahl, deshalb there are.", "people = Leute")
tf("This sentence is correct: „She has got a new bike.“", True, "Richtig. she + has got.", "she has, I have")
tf("This sentence is correct: „How old have you?“", False, "Falsch. Das Alter fragt man mit be: How old are you?", "Man sagt auch I am twelve.")
gap("Make it negative: „I like fish.“ „I ___ like fish.“", ["don't", "do not"], "Bei I, you, we, they verneint man mit don't.", "do + not")
gap("Make it negative: „He plays chess.“ „He ___ play chess.“", ["doesn't", "does not"], "Bei he, she, it verneint man mit doesn't. Das Verb verliert sein -s.", "does + not")
gap("Make it negative: „They went home.“ „They ___ go home.“", ["didn't", "did not"], "Im simple past verneint man mit didn't + Grundform.", "did + not")
gap("Make it negative: „She is happy.“ „She ___ happy.“", ["isn't", "is not"], "Bei be hängt man not direkt an: isn't.", "Kein do bei be.")
gap("Make it negative: „We can come.“ „We ___ come.“", ["can't", "cannot", "can not"], "can verneint man mit can't (cannot), ohne do.", "Kein do bei can.")
short("Make this sentence negative: „Mia plays the piano.“", ["Mia doesn't play the piano", "Mia does not play the piano"], "doesn't + Grundform: Mia doesn't play the piano.", "Das -s wandert vom Verb zu does.")
short("Make this sentence negative: „They were late.“", ["They weren't late", "They were not late"], "were + not = weren't. Bei be braucht man kein didn't.", "Kein did bei were.")
short("Make this sentence positive: „He doesn't eat meat.“", ["He eats meat"], "Ohne doesn't kommt das -s zurück ans Verb: eats.", "he, she, it: das s muss mit.")
match("Positive or negative? Match.", [["I have never been to Rome.", "negative statement"], ["We always eat at six.", "positive statement"]], "never (nie) macht einen Satz negativ, auch ohne not.", "never = nie")
match("Match the mistakes with the rules.", [["He play football.", "he/she/it braucht ein -s"], ["Yesterday I see him.", "yesterday braucht das simple past"], ["two mouses", "unregelmäßige Mehrzahl"], ["bigger then you", "than statt then"]], "Wer die Regel kennt, findet den Fehler schneller.", "Suche zuerst das Zeitwort yesterday.")
match("Match the false friends with their real meaning.", [["become", "werden"], ["gift", "Geschenk"], ["chef", "Koch"], ["handy", "praktisch"]], "Falsche Freunde sehen aus wie deutsche Wörter, bedeuten aber etwas anderes.", "Ein chef arbeitet in der Küche.")
short("Correct the false friend: „My chef is angry.“ (Gemeint ist: Mein Vorgesetzter ist wütend.)", ["My boss is angry"], "chef = Koch. Der Vorgesetzte heißt boss.", "Vorgesetzter = b…")
short("Correct the false friend: „I lost my handy.“ (Gemeint ist: Ich habe mein Handy verloren.)", ["I lost my mobile phone", "I lost my phone", "I lost my mobile", "I lost my cell phone", "I lost my smartphone"], "handy heißt „praktisch“. Das Handy ist ein mobile phone oder phone.", "Mit einem … ruft man an.")
multi("Which words are spelled correctly?", ["friend", "Wednesday", "beautiful", "definitly", "writting"], [0, 1, 2], "Richtig wären definitely und writing (nur ein t).", "Zwei Wörter sind falsch geschrieben.")
multi("Which sentences are correct?", ["She isn't here.", "Do you like tea?", "It rained last night.", "He don't know.", "I seen it."], [0, 1, 2], "Richtig wären: He doesn't know. I saw it. oder I have seen it.", "Prüfe das Verb in jedem Satz.")
mc("„its“ or „it's“? „The dog is looking for ___ ball.“", ["its", "it's", "its'", "it is"], 0, "its = sein (Besitz). it's = it is.", "Kannst du „it is“ einsetzen?")
mc("„your“ or „you're“? „___ very funny!“", ["You're", "Your", "Yours", "You"], 0, "You're = You are. your = dein.", "Setze „you are“ ein und prüfe, ob es passt.")
mc("„there“, „their“ or „they're“? „The girls forgot ___ books.“", ["their", "there", "they're", "them"], 0, "their = ihre (Besitz), there = dort, they're = they are.", "Wem gehören die Bücher?")
order("How do you check your own text? Put the steps in the right order.", ["Write your text.", "Leave it for some minutes.", "Read it again and look for one kind of mistake at a time.", "Write down the corrected sentences."], "Mit etwas Abstand und Schritt für Schritt findest du mehr Fehler.", "Eine kleine Pause hilft.")
multi("What should you check in an English text?", ["the -s with he, she and it", "the tense", "the spelling", "the colour of your pen"], [0, 1, 2], "Eine Checkliste mit typischen Fehlern hilft beim Verbessern.", "Was verändert die Sprache?")
free("Find and correct the five mistakes: „My name is Ben. I has two sisters. Yesterday we go to the zoo. There was many animals. My sister don't like snakes. We was very tired.“", "I have two sisters. Yesterday we went to the zoo. There were many animals. My sister doesn't like snakes. We were very tired.", ["have statt has", "went statt go", "were statt was (zweimal)", "doesn't statt don't"])


def main(out):
    pack = {"subject": "englisch", "version": 1, "title": "Englisch Klasse 7 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Englisch Gymnasium Thüringen (erste Fremdsprache), Erprobungsfassung 2026, Klassenstufen 7/8, "
                      "9, 10 und Qualifikationsphase; Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/englisch.json")
