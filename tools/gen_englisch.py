"""Erzeugt mathewelt/backend/mathewelt/packs/englisch.json (Englisch, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_englisch.py mathewelt/backend/mathewelt/packs/englisch.json

Grundlage ist der Lehrplan Englisch Gymnasium Thüringen (Erprobungsfassung 2026), erste Fremdsprache ab Klasse 5,
Abschnitt 2.5.2 „Sprachliche Mittel“, Tabelle Klassenstufen 7/8 (passive voice, Zeitformen mit past perfect und
Verlaufsformen, question tags, conditional clauses I/II, relative clauses, indirekte Rede mit backshift,
Adverbien auf -ly, Modalverben mit Ersatzformen, Gerundium und present participle) sowie die Themenfelder
(Schule, Medien, Natur und Umwelt, Wohn- und Lebensraum UK/USA). Zwei Themen wiederholen Klasse 5/6.
Alle Sätze und Texte sind für Lernorbit selbst geschrieben.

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


def short(q, answers, explain, hint="", text=None, exact=False):
    kw = {"exact": True} if exact else {}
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


def main(out):
    pack = {"subject": "englisch", "version": 1, "title": "Englisch Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Englisch Gymnasium Thüringen (erste Fremdsprache), Erprobungsfassung 2026, Klassenstufen 7/8; "
                      "Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/englisch.json")
