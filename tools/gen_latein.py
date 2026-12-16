"""Erzeugt mathewelt/backend/mathewelt/packs/latein.json (Latein, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_latein.py mathewelt/backend/mathewelt/packs/latein.json

Grundlage ist der Lehrplan Latein Gymnasium Thüringen (Erprobungsfassung, Stand 04.11.2026). Latein wird dort als
erste Fremdsprache ab Klasse 5 und als zweite Fremdsprache ab Klasse 6 bis Klasse 10 unterrichtet und in der
Qualifikationsphase (11/12) fortgeführt. Die Themen folgen Abschnitt 2.2/3.2 (Klassenstufen 7/8): Deklination der
Substantive, Adjektive und Pronomina, Adverbien, Numeralia, Verben in allen Tempora (Aktiv und Passiv), PPP und PPA,
AcI und Pc, verba anomala, Kasusfunktionen, Wortschatz (ca. 700 Einheiten), Fremd- und Lehnwörter sowie Kultur
(Republik und Kaiserzeit, Persönlichkeiten, Topografie des Imperium Romanum). Zwei Themen wiederholen Klasse 5/6
(a-, o- und konsonantische Deklination; Präsens, Imperativ und esse). Alle lateinischen Sätze sind für Lernorbit
selbst geschrieben.

Lateinische Formen nutzen exact=True (keine Tippfehler-Toleranz). Längenzeichen (Makrons) werden nicht verlangt.
variants() lässt den ersten Buchstaben groß oder klein zu. Übersetzungen ins Deutsche sind short ohne exact
(mehrere Varianten) oder mc.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def variants(answers):
    out = []
    for a in answers:
        a = a.strip()
        for f in (a, a[:1].upper() + a[1:], a[:1].lower() + a[1:]):
            if f and f not in out:
                out.append(f)
    return out


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", text=None, **kw):
    cur["n"] += 1
    t = {"id": f"lat-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


def form(q, answers, explain, hint=""):
    """Lateinische Form: genaue Schreibweise (ohne Längenzeichen), erster Buchstabe groß oder klein."""
    add("short", q, explain, hint, answers=variants(answers), exact=True)


def cloze(q, gaps, explain, hint="", exact=False):
    if exact:
        add("cloze", q, explain, hint, gaps=[variants(g) for g in gaps], exact=True)
    else:
        add("cloze", q, explain, hint, gaps=gaps)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"lat-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


W56 = "Wiederholung aus Klasse 5/6. Der Lehrplan setzt das in Klasse 7/8 voraus und baut darauf auf."
TOPICS = [
    {"id": "dekl56", "name": "Substantive: a-, o- und konsonantische Deklination", "grade": "5/6", "note": W56},
    {"id": "praesens56", "name": "Verben: Präsens, Imperativ und esse", "grade": "5/6", "note": W56},
    {"id": "deklination", "name": "e- und u-Deklination, Adjektive und Adverbien", "grade": "7/8"},
    {"id": "tempora", "name": "Imperfekt und Futur (auch esse, posse, ire)", "grade": "7/8"},
    {"id": "perfekt", "name": "Perfekt, Plusquamperfekt und Stammformen", "grade": "7/8"},
    {"id": "pronomen", "name": "Pronomen", "grade": "7/8"},
    {"id": "kasus", "name": "Kasusfunktionen und Präpositionen", "grade": "7/8"},
    {"id": "aci", "name": "AcI (Akkusativ mit Infinitiv)", "grade": "7/8"},
    {"id": "partizip", "name": "Passiv, Partizipien und Participium coniunctum", "grade": "7/8"},
    {"id": "wortschatz", "name": "Grundwortschatz, Fremd- und Lehnwörter", "grade": "7/8"},
    {"id": "geschichte", "name": "Rom: Republik, Kaiserzeit und Imperium", "grade": "7/8"},
    {"id": "alltag", "name": "Römischer Alltag, Religion und Mythen", "grade": "7/8"},
    {"id": "konjunktiv", "name": "Konjunktiv: Formen und Funktionen", "grade": "9"},
    {"id": "deponentien", "name": "Deponentien und Semideponentien", "grade": "9/10"},
    {"id": "ablativus", "name": "Ablativus absolutus, Partizip und Infinitiv Futur", "grade": "9/10"},
    {"id": "ndformen", "name": "nd-Formen: Gerundium und Gerundivum", "grade": "9"},
    {"id": "komparation", "name": "Steigerung und verba anomala (velle, nolle, malle, ferre, fieri, ire)", "grade": "9"},
]

CASES = ["Nominativ Singular", "Genitiv Singular", "Dativ Singular", "Akkusativ Singular", "Ablativ Singular",
         "Nominativ Plural", "Genitiv Plural", "Dativ Plural", "Akkusativ Plural", "Ablativ Plural"]
PERS = ["1. Person Singular", "2. Person Singular", "3. Person Singular",
        "1. Person Plural", "2. Person Plural", "3. Person Plural"]
DE_PERS = ["ich", "du", "er/sie/es", "wir", "ihr", "sie"]


def dec(nom, stem, kind):
    """Zehn Formen (Sg. N G D A Abl, Pl. N G D A Abl), ohne Längenzeichen."""
    s = stem
    if kind == "a":
        return [nom, s + "ae", s + "ae", s + "am", s + "a", s + "ae", s + "arum", s + "is", s + "as", s + "is"]
    if kind == "o":
        return [nom, s + "i", s + "o", s + "um", s + "o", s + "i", s + "orum", s + "is", s + "os", s + "is"]
    if kind == "on":
        return [nom, s + "i", s + "o", nom, s + "o", s + "a", s + "orum", s + "is", s + "a", s + "is"]
    if kind == "k":
        return [nom, s + "is", s + "i", s + "em", s + "e", s + "es", s + "um", s + "ibus", s + "es", s + "ibus"]
    if kind == "kn":
        return [nom, s + "is", s + "i", nom, s + "e", s + "a", s + "um", s + "ibus", s + "a", s + "ibus"]
    if kind == "e":
        return [nom, s + "ei", s + "ei", s + "em", s + "e", s + "es", s + "erum", s + "ebus", s + "es", s + "ebus"]
    if kind == "u":
        return [nom, s + "us", s + "ui", s + "um", s + "u", s + "us", s + "uum", s + "ibus", s + "us", s + "ibus"]
    raise ValueError(kind)


KIND_NAME = {"a": "a-Deklination", "o": "o-Deklination", "on": "o-Deklination (Neutrum)",
             "k": "konsonantische Deklination", "kn": "konsonantische Deklination (Neutrum)",
             "e": "e-Deklination", "u": "u-Deklination"}


def noun_tasks(nouns, picks):
    for (lex, de, nom, stem, kind), ps in zip(nouns, picks):
        forms = dec(nom, stem, kind)
        for p in ps:
            same = [CASES[i] for i in range(10) if forms[i] == forms[p] and i != p]
            extra = f" Dieselbe Form ist auch {', '.join(same)}." if same else ""
            form(f"Bilde von „{lex}“ ({de}) den {CASES[p]}.", [forms[p]],
                 f"{KIND_NAME[kind]}: {CASES[p]} = {forms[p]}.{extra} "
                 f"Alle Formen im Plural: {', '.join(forms[5:])}.",
                 f"Stamm: {stem}-")


def conj(stem_forms):
    return stem_forms.split()


def verb_tasks(verbs, tense_name, picks, rule):
    for (inf, de, forms), ps in zip(verbs, picks):
        fs = forms.split()
        for p in ps:
            form(f"Bilde von „{inf}“ ({de}) die {PERS[p]} {tense_name}.", [fs[p]],
                 f"{tense_name} von {inf}: {', '.join(fs)}. {rule}",
                 "Personalendungen: -o/-m, -s, -t, -mus, -tis, -nt")


# ================================================================== a-, o-, kons. Deklination (5/6)
topic("dekl56")
N56 = [
    ("puella, puellae f.", "Mädchen", "puella", "puell", "a"),
    ("via, viae f.", "Weg, Straße", "via", "vi", "a"),
    ("servus, servi m.", "Sklave", "servus", "serv", "o"),
    ("dominus, domini m.", "Herr", "dominus", "domin", "o"),
    ("templum, templi n.", "Tempel", "templum", "templ", "on"),
    ("donum, doni n.", "Geschenk", "donum", "don", "on"),
    ("puer, pueri m.", "Junge", "puer", "puer", "o"),
    ("ager, agri m.", "Acker, Feld", "ager", "agr", "o"),
    ("mercator, mercatoris m.", "Kaufmann", "mercator", "mercator", "k"),
    ("rex, regis m.", "König", "rex", "reg", "k"),
    ("homo, hominis m.", "Mensch", "homo", "homin", "k"),
    ("corpus, corporis n.", "Körper", "corpus", "corpor", "kn"),
    ("nomen, nominis n.", "Name", "nomen", "nomin", "kn"),
]
noun_tasks(N56, [[3, 6], [8], [1, 8], [6], [5, 6], [8], [3, 7], [1, 8], [3, 9], [1, 6], [3, 5], [1, 5], [6]])
mc("In welchem Fall steht „puellarum“?", ["Genitiv Plural", "Akkusativ Plural", "Dativ Plural", "Nominativ Plural"], 0,
   "Die Endung -arum zeigt den Genitiv Plural der a-Deklination: der Mädchen.")
mc("In welchem Fall steht „mercatorem“?", ["Akkusativ Singular", "Genitiv Singular", "Ablativ Singular", "Nominativ Plural"], 0,
   "-em ist die Endung des Akkusativ Singular in der konsonantischen Deklination: den Kaufmann.")
mc("In welchem Fall steht „servorum“?", ["Genitiv Plural", "Dativ Plural", "Akkusativ Plural", "Genitiv Singular"], 0,
   "-orum ist der Genitiv Plural der o-Deklination: der Sklaven.")
mc("In welchem Fall steht „regi“?", ["Dativ Singular", "Nominativ Plural", "Genitiv Singular", "Ablativ Singular"], 0,
   "In der konsonantischen Deklination endet der Dativ Singular auf -i: regi = dem König.",
   "rex, regis: Der Genitiv endet auf -is.")
multi("Welche Fälle kann „servis“ sein?", ["Dativ Plural", "Ablativ Plural", "Akkusativ Plural", "Genitiv Singular"], [0, 1],
      "Dativ und Ablativ Plural sind im Lateinischen immer gleich: -is (a/o-Deklination) oder -ibus (konsonantisch).")
multi("Welche Fälle kann „puellae“ sein?", ["Genitiv Singular", "Dativ Singular", "Nominativ Plural", "Akkusativ Singular"], [0, 1, 2],
      "-ae ist mehrdeutig: Genitiv Singular, Dativ Singular oder Nominativ Plural. Der Satzzusammenhang entscheidet.")
multi("Welche Fälle kann „templa“ sein?", ["Nominativ Plural", "Akkusativ Plural", "Ablativ Singular", "Genitiv Plural"], [0, 1],
      "Neutrum-Regel: Nominativ und Akkusativ sind gleich, im Plural enden sie auf -a.")
multi("Welche Fälle kann „mercatores“ sein?", ["Nominativ Plural", "Akkusativ Plural", "Genitiv Singular", "Dativ Plural"], [0, 1],
      "In der konsonantischen Deklination enden Nominativ und Akkusativ Plural (m./f.) auf -es.")
match("Ordne die Endung der a-Deklination dem Fall zu.",
      [["-am", "Akkusativ Singular"], ["-arum", "Genitiv Plural"], ["-as", "Akkusativ Plural"], ["-a", "Nominativ Singular"]],
      "a-Deklination: -a, -ae, -ae, -am, -a | -ae, -arum, -is, -as, -is.")
match("Ordne die Endung der o-Deklination (Maskulinum) dem Fall zu.",
      [["-us", "Nominativ Singular"], ["-um", "Akkusativ Singular"], ["-orum", "Genitiv Plural"], ["-os", "Akkusativ Plural"]],
      "o-Deklination: -us, -i, -o, -um, -o | -i, -orum, -is, -os, -is.")
match("Ordne die Endung der konsonantischen Deklination dem Fall zu.",
      [["-is", "Genitiv Singular"], ["-em", "Akkusativ Singular"], ["-e", "Ablativ Singular"], ["-ibus", "Dativ oder Ablativ Plural"]],
      "Konsonantische Deklination: -, -is, -i, -em, -e | -es, -um, -ibus, -es, -ibus.")
match("Ordne jedem Substantiv seine Deklination zu.",
      [["amica, amicae", "a-Deklination"], ["equus, equi", "o-Deklination"], ["labor, laboris", "konsonantische Deklination"]],
      "Am Genitiv Singular erkennt man die Deklination: -ae (a), -i (o), -is (konsonantisch).",
      "Schau auf den Genitiv.")
match("Ordne jedem Fall seine deutsche Frage zu.",
      [["Nominativ", "Wer oder was?"], ["Genitiv", "Wessen?"], ["Dativ", "Wem?"], ["Akkusativ", "Wen oder was?"],
       ["Ablativ", "Womit? Wodurch? Wo? Wann?"]],
      "Den Ablativ gibt es im Deutschen nicht. Man übersetzt ihn meist mit einer Präposition: mit, durch, in, von.")
tf("Am Genitiv Singular erkennt man, zu welcher Deklination ein Substantiv gehört.", True,
   "Richtig. Deshalb lernt man Vokabeln immer mit dem Genitiv: servus, servi; rex, regis.")
tf("Bei Neutra sind Nominativ und Akkusativ immer gleich.", True,
   "Richtig. Das gilt in allen Deklinationen: templum – templum, corpus – corpus; im Plural templa, corpora.")
tf("Die Substantive der a-Deklination sind alle Maskulina.", False,
   "Falsch. Die meisten sind Feminina (puella, via). Ausnahmen sind Männerbezeichnungen wie agricola (Bauer) oder nauta (Seemann): Sie sind maskulin.")
tf("Dativ Plural und Ablativ Plural haben in jeder Deklination dieselbe Form.", True,
   "Richtig: -is in der a- und o-Deklination, -ibus in der konsonantischen Deklination.")
mc("Welches Geschlecht hat „corpus, corporis“?", ["Neutrum", "Maskulinum", "Femininum", "Das kann man nicht wissen."], 0,
   "corpus ist Neutrum. Die Endung -us täuscht hier: Der Genitiv -oris zeigt die konsonantische Deklination.",
   "Im Wörterbuch steht n.")
mc("Was ist der Wortstamm von „rex, regis“?", ["reg-", "rex-", "re-", "regi-"], 0,
   "Den Stamm findet man, indem man vom Genitiv Singular die Endung -is abtrennt: reg-is → reg-.")
mc("Was ist der Wortstamm von „ager, agri“?", ["agr-", "ager-", "ag-", "agri-"], 0,
   "Bei ager fällt das e weg: agr-i, agr-o, agr-um. Bei puer bleibt es dagegen: puer-i.")
mc("Welche Übersetzung passt zu „Servus domino aquam dat.“?",
   ["Der Sklave gibt dem Herrn Wasser.", "Der Herr gibt dem Sklaven Wasser.", "Die Sklaven geben dem Herrn Wasser.",
    "Der Sklave gibt den Herren Wasser."], 0,
   "servus = Nominativ (Subjekt), domino = Dativ Singular (wem?), aquam = Akkusativ (was?).")
mc("Welche Übersetzung passt zu „Puellae amicum vident.“?",
   ["Die Mädchen sehen den Freund.", "Das Mädchen sieht den Freund.", "Der Freund sieht die Mädchen.",
    "Die Mädchen sehen die Freunde."], 0,
   "vident (sie sehen) zeigt: Das Subjekt steht im Plural, also puellae = Nominativ Plural. amicum ist Akkusativ Singular.")
mc("Welche Übersetzung passt zu „Rex mercatores laudat.“?",
   ["Der König lobt die Kaufleute.", "Die Kaufleute loben den König.", "Der König lobt den Kaufmann.",
    "Des Königs Kaufleute loben."], 0,
   "laudat steht im Singular, also ist rex das Subjekt. mercatores ist hier Akkusativ Plural.")
mc("Welche Übersetzung passt zu „Filius senatoris in agris laborat.“?",
   ["Der Sohn des Senators arbeitet auf den Feldern.", "Der Senator arbeitet mit dem Sohn auf dem Feld.",
    "Die Söhne des Senators arbeiten auf den Feldern.", "Der Sohn arbeitet für den Senator auf dem Feld."], 0,
   "senatoris ist Genitiv (wessen Sohn?), in agris ist Ablativ Plural nach in (wo?).")
short("Übersetze ins Deutsche: „dona amicorum“", ["die Geschenke der Freunde", "Geschenke der Freunde"],
      "dona = Nominativ/Akkusativ Plural von donum, amicorum = Genitiv Plural: der Freunde.")
short("Übersetze ins Deutsche: „nomen regis“", ["der Name des Königs", "Name des Königs"],
      "regis ist der Genitiv Singular von rex: des Königs.")
cloze("Ergänze die Endungen: Domin___ (Nom. Sg.) serv___ (Akk. Pl.) vocat.", [["us"], ["os"]],
      "Der Herr ruft die Sklaven: dominus (Subjekt, Nominativ), servos (Objekt, Akkusativ Plural).", exact=True)
cloze("Ergänze die Endung: Puellae in templ___ (Abl. Sg.) sunt.", [["o"]],
      "in + Ablativ (wo?): in templo = im Tempel.", exact=True)
cloze("Ergänze die Endung: Mercator reg___ (Dat. Sg.) donum dat.", [["i"]],
      "Wem gibt der Kaufmann ein Geschenk? Dem König: regi.", exact=True)
cloze("Ergänze: Das Subjekt steht im ___, das direkte Objekt im ___.", [["Nominativ"], ["Akkusativ"]],
      "Wie im Deutschen: Wer oder was? (Nominativ) – Wen oder was? (Akkusativ).")
order("Ordne die Fälle in der Reihenfolge, in der man sie im Lateinunterricht meist lernt.",
      ["Nominativ", "Genitiv", "Dativ", "Akkusativ", "Ablativ"],
      "Die übliche Reihenfolge in Tabellen: Nominativ, Genitiv, Dativ, Akkusativ, Ablativ (manchmal noch Vokativ).")
order("Ordne die Formen von „amicus“ im Singular: Nominativ, Genitiv, Dativ, Akkusativ.",
      ["amicus", "amici", "amico", "amicum"],
      "o-Deklination: -us, -i, -o, -um. Der Ablativ Singular (amico) gleicht dem Dativ.")
mc("Wie lautet der Vokativ (Anrede) von „Marcus“?", ["Marce", "Marcus", "Marci", "Marcum"], 0,
   "Bei Wörtern auf -us endet der Vokativ auf -e: Marce! Bei Namen auf -ius auf -i: Gai! Sonst gleicht der Vokativ dem Nominativ.")
tf("„Amice, veni!“ – Hier steht „amice“ im Vokativ.", True,
   "Richtig. Der Vokativ ist der Anredefall: Freund, komm!")
mc("Welches Wort gehört NICHT zur konsonantischen Deklination?", ["dominus, domini", "labor, laboris", "pater, patris", "uxor, uxoris"], 0,
   "dominus hat den Genitiv domini und gehört zur o-Deklination. Die anderen haben den Genitiv auf -is.")
mc("Welches Wort ist ein Femininum der a-Deklination?", ["villa, villae", "agricola, agricolae", "nauta, nautae", "poeta, poetae"], 0,
   "agricola (Bauer), nauta (Seemann) und poeta (Dichter) bezeichnen Männer und sind deshalb maskulin.")
multi("Welche Formen stehen im Akkusativ?", ["viam", "servos", "regem", "agri"], [0, 1, 2],
      "-am, -os, -em sind Akkusativendungen. agri ist Genitiv Singular oder Nominativ Plural.")
multi("Welche Formen stehen im Genitiv Plural?", ["dominorum", "puellarum", "hominum", "nomina"], [0, 1, 2],
      "-orum, -arum, -um sind Genitiv-Plural-Endungen. nomina ist Nominativ oder Akkusativ Plural.")
mc("Welche Form ist Nominativ Plural von „nomen“?", ["nomina", "nomines", "nomini", "nominum"], 0,
   "nomen ist Neutrum. Neutra haben im Nominativ und Akkusativ Plural immer -a.")
free("Erkläre einem Mitschüler, warum man lateinische Substantive immer mit Genitiv und Geschlecht lernt. Nenne ein Beispiel.",
     "Am Genitiv erkennt man die Deklination und den Stamm, z. B. rex, regis: Stamm reg-, konsonantische Deklination. "
     "Das Geschlecht braucht man, damit Adjektive richtig angepasst werden, z. B. rex bonus, corpus magnum.",
     ["Genitiv zeigt die Deklination", "Genitiv zeigt den Stamm", "Geschlecht für die Anpassung von Adjektiven",
      "passendes Beispiel"])

# ================================================================== Präsens, Imperativ, esse (5/6)
topic("praesens56")
V56 = [
    ("vocare", "rufen", "voco vocas vocat vocamus vocatis vocant"),
    ("laudare", "loben", "laudo laudas laudat laudamus laudatis laudant"),
    ("monere", "ermahnen", "moneo mones monet monemus monetis monent"),
    ("videre", "sehen", "video vides videt videmus videtis vident"),
    ("audire", "hören", "audio audis audit audimus auditis audiunt"),
    ("venire", "kommen", "venio venis venit venimus venitis veniunt"),
    ("mittere", "schicken", "mitto mittis mittit mittimus mittitis mittunt"),
    ("ducere", "führen", "duco ducis ducit ducimus ducitis ducunt"),
    ("capere", "fangen, nehmen", "capio capis capit capimus capitis capiunt"),
    ("esse", "sein", "sum es est sumus estis sunt"),
]
verb_tasks(V56, "im Präsens", [[1, 4], [5], [0, 3], [5], [2, 5], [3], [1, 4], [5], [0, 5], [1, 3, 4]],
           "Präsens = Präsensstamm + Personalendung.")
mc("Welche Person ist „laudamus“?", ["1. Person Plural (wir loben)", "3. Person Plural (sie loben)", "2. Person Plural (ihr lobt)",
   "1. Person Singular (ich lobe)"], 0, "-mus ist die Endung der 1. Person Plural: wir.")
mc("Welche Person ist „monetis“?", ["2. Person Plural (ihr ermahnt)", "3. Person Singular (er ermahnt)", "1. Person Plural (wir ermahnen)",
   "2. Person Singular (du ermahnst)"], 0, "-tis ist die Endung der 2. Person Plural: ihr.")
mc("Zu welcher Konjugation gehört „audire“?", ["i-Konjugation", "a-Konjugation", "e-Konjugation", "konsonantische Konjugation"], 0,
   "Der Infinitiv endet auf -ire, der Stamm auf -i: audi-re.")
mc("Zu welcher Konjugation gehört „mittere“?", ["konsonantische Konjugation", "e-Konjugation", "a-Konjugation", "i-Konjugation"], 0,
   "Bei mittere endet der Stamm auf einen Konsonanten (mitt-). Das e im Infinitiv ist ein Bindevokal; es wird kurz gesprochen.",
   "Vergleiche mit der 1. Person: mitto, aber moneo.")
match("Ordne jedem Verb seine Konjugation zu.",
      [["amare", "a-Konjugation"], ["tenere", "e-Konjugation"], ["dormire", "i-Konjugation"], ["legere", "konsonantische Konjugation"]],
      "amare (lieben), tenere (halten), dormire (schlafen), legere (lesen). Bei legere ist das e kurz: Man sagt legere, nicht legēre.")
match("Ordne die Personalendung der Person zu.",
      [["-o", "ich"], ["-s", "du"], ["-t", "er/sie/es"], ["-mus", "wir"], ["-tis", "ihr"], ["-nt", "sie (Plural)"]],
      "Im Lateinischen zeigt die Endung die Person. Ein Personalpronomen braucht man deshalb meist nicht.")
match("Ordne die Formen von „esse“ zu.",
      [["sum", "ich bin"], ["es", "du bist"], ["est", "er/sie/es ist"], ["sumus", "wir sind"], ["estis", "ihr seid"], ["sunt", "sie sind"]],
      "esse ist unregelmäßig und muss auswendig gelernt werden.")
form("Bilde den Imperativ Singular von „vocare“ (Ruf!).", ["voca"], "Imperativ Singular = reiner Präsensstamm: voca! Plural: vocate!")
form("Bilde den Imperativ Plural von „audire“ (Hört!).", ["audite"], "Imperativ Plural = Stamm + -te: audite! Singular: audi!")
form("Bilde den Imperativ Singular von „monere“ (Ermahne!).", ["mone"], "e-Konjugation: mone! – monete!")
form("Bilde den Imperativ Plural von „mittere“ (Schickt!).", ["mittite"],
     "Konsonantische Konjugation: Bindevokal i vor -te: mittite! Singular: mitte!")
form("Bilde den Imperativ Singular von „ducere“ (Führe!).", ["duc"],
     "duc! ist eine Kurzform wie dic! (sag!) und fac! (mach!). Plural: ducite!")
form("Bilde den Infinitiv Präsens zu „laboro“ (ich arbeite).", ["laborare"], "a-Konjugation: labora-re.")
form("Bilde den Infinitiv Präsens zu „sedeo“ (ich sitze).", ["sedere"], "e-Konjugation: sede-re.")
mc("Was bedeutet „Tacete!“?", ["Schweigt!", "Schweig!", "Ihr schweigt.", "Wir schweigen."], 0,
   "tacere = schweigen. -te am Stamm ist der Imperativ Plural: Schweigt!")
mc("Was bedeutet „Specta!“?", ["Schau!", "Schaut!", "Er schaut.", "Schauen"], 0, "spectare = schauen, betrachten. specta! ist der Imperativ Singular.")
mc("Welche Übersetzung passt zu „Amici in foro sunt.“?", ["Die Freunde sind auf dem Forum.", "Der Freund ist auf dem Forum.",
   "Wir sind die Freunde auf dem Forum.", "Die Freunde gehen zum Forum."], 0,
   "sunt = sie sind; amici ist hier Nominativ Plural. in foro (Ablativ) antwortet auf: wo?")
mc("Welche Übersetzung passt zu „Cur non venitis?“?", ["Warum kommt ihr nicht?", "Warum kommen sie nicht?", "Warum kommst du nicht?",
   "Kommt nicht!"], 0, "cur = warum, venitis = ihr kommt (2. Person Plural).")
mc("Welche Übersetzung passt zu „Quintus et Lucius clamant.“?", ["Quintus und Lucius schreien.", "Quintus schreit Lucius an.",
   "Quintus und Lucius schrien.", "Quintus ruft Lucius."], 0,
   "clamant ist 3. Person Plural Präsens: sie schreien. Zwei Subjekte → Prädikat im Plural.")
short("Übersetze: „audimus“", ["wir hören"], "-mus = wir. audire = hören.")
short("Übersetze: „ridetis“", ["ihr lacht"], "ridere = lachen; -tis = ihr.")
short("Übersetze: „sumus“", ["wir sind"], "sum, es, est, sumus, estis, sunt.")
short("Übersetze: „dormis“", ["du schläfst"], "dormire = schlafen; -s = du.")
tf("Im Lateinischen muss man vor ein Verb immer ein Personalpronomen setzen, z. B. „ego voco“.", False,
   "Falsch. Die Endung zeigt die Person schon: voco = ich rufe. ego setzt man nur zur Betonung.")
tf("„Est“ kann auch „es gibt“ bedeuten.", True,
   "Richtig. „In foro est templum.“ = Auf dem Forum gibt es einen Tempel (ist ein Tempel).")
tf("Bei der i-Konjugation lautet die 3. Person Plural auf -iunt, z. B. „audiunt“.", True,
   "Richtig. Wie bei capere (capiunt) steht vor -unt ein i: audiunt, veniunt.")
cloze("Ergänze die Endung: Servi in villa labora___ (sie arbeiten).", [["nt"]], "-nt = 3. Person Plural: laborant.", exact=True)
cloze("Ergänze die Endung: Tu cur non ride___? (Warum lachst du nicht?)", [["s"]], "-s = 2. Person Singular: rides.", exact=True)
cloze("Ergänze die Form von esse: Nos amici ___. (Wir sind Freunde.)", [["sumus"]], "sumus = wir sind.", exact=True)
cloze("Ergänze die Form von esse: Ubi ___, Marce? (Wo bist du, Marcus?)", [["es"]], "es = du bist.", exact=True)
cloze("Der lateinische Infinitiv Präsens endet auf ___. Im Deutschen endet er meist auf -en.", [["-re", "re"]],
      "vocare, monere, audire, mittere, esse (Ausnahme: esse endet auf -se).")
order("Ordne die Formen von „vocare“ im Präsens: ich, du, er, wir, ihr, sie.",
      ["voco", "vocas", "vocat", "vocamus", "vocatis", "vocant"], "Bei voco ist das a des Stammes mit dem -o verschmolzen.")
order("Ordne die Formen von „capere“ im Präsens: ich, du, er, wir, ihr, sie.",
      ["capio", "capis", "capit", "capimus", "capitis", "capiunt"],
      "capere gehört zur konsonantischen Konjugation mit i-Erweiterung: capio, capiunt.")
multi("Welche Formen sind Imperative?", ["Veni!", "Laudate!", "Mitte!", "Laudat."], [0, 1, 2],
      "veni, laudate, mitte sind Befehlsformen. laudat ist 3. Person Singular: er lobt.")
multi("Welche Formen stehen in der 3. Person Plural?", ["sunt", "dicunt", "vocant", "vocat"], [0, 1, 2],
      "Die 3. Person Plural endet auf -nt.")
mc("Welche Form passt? „Marcus et Iulia in horto ___.“", ["sunt", "est", "sumus", "estis"], 0,
   "Zwei Personen sind das Subjekt, also 3. Person Plural: sunt.")
mc("Welche Form passt? „Ego Marcus ___.“", ["sum", "est", "es", "sunt"], 0, "ego = ich → sum.")
mc("Was ist ein Prädikatsnomen?", ["ein Nomen oder Adjektiv, das mit „esse“ zusammen das Prädikat bildet",
   "ein Objekt im Akkusativ", "eine Zeitangabe", "der Name des Verbs"], 0,
   "In „Marcus est servus.“ ist servus das Prädikatsnomen: Es steht wie das Subjekt im Nominativ.")
mc("Was bedeutet „Salvete!“?", ["Seid gegrüßt! / Hallo (zu mehreren)!", "Leb wohl!", "Danke!", "Komm her!"], 0,
   "salvere = gesund sein. Salve! sagt man zu einer Person, Salvete! zu mehreren.")
mc("Was bedeutet „Valete!“?", ["Lebt wohl!", "Seid gegrüßt!", "Kommt!", "Schweigt!"], 0,
   "valere = gesund sein, stark sein. Vale! / Valete! sagt man zum Abschied.")
free("Bilde zwei kurze lateinische Sätze mit „esse“ und übersetze sie (z. B. über deine Familie oder Schule).",
     "Beispiel: „Mia amica est.“ – Mia ist eine Freundin. „Nos discipuli sumus.“ – Wir sind Schüler.",
     ["zwei Sätze", "richtige Form von esse passend zum Subjekt", "Prädikatsnomen im Nominativ", "richtige Übersetzung"])

# ================================================================== e-/u-Deklination, Adjektive, Adverbien
topic("deklination")
NEU = [
    ("res, rei f.", "Sache, Ding", "res", "r", "e"),
    ("dies, diei m.", "Tag", "dies", "di", "e"),
    ("manus, manus f.", "Hand; Schar", "manus", "man", "u"),
    ("exercitus, exercitus m.", "Heer", "exercitus", "exercit", "u"),
]
noun_tasks(NEU, [[1, 6, 7], [3, 6, 4], [2, 6, 7], [3, 4, 6]])
form("Bilde von „spes, spei f.“ (Hoffnung) den Akkusativ Singular.", ["spem"], "e-Deklination: spes, spei, spei, spem, spe.")
form("Bilde von „senatus, senatus m.“ (Senat) den Dativ Singular.", ["senatui"], "u-Deklination: senatus, senatus, senatui, senatum, senatu.")
mc("In welchem Fall steht „rerum“?", ["Genitiv Plural", "Akkusativ Singular", "Genitiv Singular", "Dativ Plural"], 0,
   "-erum ist der Genitiv Plural der e-Deklination: der Dinge.")
mc("In welchem Fall steht „exercituum“?", ["Genitiv Plural", "Akkusativ Singular", "Nominativ Plural", "Ablativ Singular"], 0,
   "-uum ist der Genitiv Plural der u-Deklination: der Heere.")
multi("Welche Fälle kann „manus“ sein?", ["Nominativ Singular", "Genitiv Singular", "Nominativ Plural", "Akkusativ Plural", "Dativ Singular"],
      [0, 1, 2, 3], "In der u-Deklination ist -us vierdeutig: Nom. Sg., Gen. Sg., Nom. Pl. und Akk. Pl. Der Dativ Singular ist manui.")
multi("Welche Fälle kann „res“ sein?", ["Nominativ Singular", "Nominativ Plural", "Akkusativ Plural", "Genitiv Singular"], [0, 1, 2],
      "res ist Nominativ Singular, Nominativ Plural oder Akkusativ Plural. Der Genitiv Singular heißt rei.")
tf("„manus“ ist ein Femininum, obwohl es auf -us endet.", True,
   "Richtig. Die meisten Wörter der u-Deklination sind maskulin, manus (Hand) und domus (Haus) sind feminin.")
tf("„res publica“ bedeutet wörtlich „die öffentliche Sache“ und meint den Staat.", True,
   "Richtig. Von res publica kommt unser Wort Republik.")
mc("Welches Wort gehört zur e-Deklination?", ["fides, fidei", "manus, manus", "pater, patris", "fides, fidis"], 0,
   "Am Genitiv auf -ei erkennt man die e-Deklination: fides, fidei (Treue, Vertrauen).")
match("Ordne den Genitiv Singular der Deklination zu.",
      [["-ae", "a-Deklination"], ["-i", "o-Deklination"], ["-is", "konsonantische Deklination"], ["-ei", "e-Deklination"],
       ["-us", "u-Deklination"]], "Die Genitivendung ist der Schlüssel zur Deklination.")
# Adjektive (KNG-Kongruenz)
form("Setze „bonus, -a, -um“ passend ein: puellam ___", ["bonam"], "puellam ist Femininum Akkusativ Singular → bonam.",
     "Adjektive richten sich nach Kasus, Numerus und Genus (KNG).")
form("Setze „magnus, -a, -um“ passend ein: templa ___ (Nominativ Plural)", ["magna"], "templum ist Neutrum. Nom. Pl. Neutrum → magna.")
form("Setze „miser, misera, miserum“ passend ein: servo ___ (Dativ)", ["misero"], "servus ist maskulin; Dativ Sg. → misero (das e bleibt).")
form("Setze „pulcher, pulchra, pulchrum“ passend ein: villam ___", ["pulchram"], "Bei pulcher fällt das e weg: pulchra, pulchrum, pulchram.")
form("Setze „fortis, forte“ passend ein: milites ___ (Nominativ Plural)", ["fortes"],
     "fortis gehört zur i-Deklination (3. Deklination): m./f. Nom. Pl. → fortes.")
form("Setze „fortis, forte“ passend ein: corpus ___", ["forte"], "corpus ist Neutrum (Nom./Akk. Sg.) → forte.")
form("Setze „omnis, omne“ passend ein: ___ (Nominativ Plural Neutrum: alles, alle Dinge)", ["omnia"],
     "Adjektive der 3. Deklination haben im Neutrum Plural -ia: omnia, fortia.")
form("Setze „fortis, forte“ passend ein: militum ___ (Genitiv Plural)", ["fortium"],
     "Adjektive der 3. Deklination bilden den Genitiv Plural auf -ium: fortium.")
form("Setze „felix, felicis“ passend ein: cum amicis ___ (Ablativ Plural)", ["felicibus"],
     "felix ist einendig: felix, felicis. Dat./Abl. Pl. → felicibus.")
mc("Welche Verbindung ist richtig (KNG-Kongruenz)?", ["agricolae boni", "agricolae bonae", "agricolae bona", "agricolae bonum"], 0,
   "agricola (Bauer) ist maskulin. Also braucht das Adjektiv die maskuline Form: agricolae boni (die guten Bauern). "
   "Die Endungen müssen nicht gleich aussehen, aber KNG muss stimmen.", "Welches Geschlecht hat agricola?")
mc("Welches Adjektiv passt zu „corpus“?", ["corpus magnum", "corpus magnus", "corpus magna", "corpus magni"], 0,
   "corpus ist Neutrum → magnum. Die gleiche Endung -us bedeutet nicht gleiches Genus.")
mc("Welches Adjektiv passt zu „mercatori“ (Dativ)?", ["mercatori felici", "mercatori felice", "mercatoris felicem", "mercatori felix"], 0,
   "Dativ Singular → felici. Adjektive der 3. Deklination enden im Dativ und Ablativ Singular auf -i.")
tf("Ein Adjektiv muss mit seinem Bezugswort immer dieselbe Endung haben.", False,
   "Falsch. Es muss in Kasus, Numerus und Genus übereinstimmen (KNG), die Endungen können verschieden aussehen: nauta bonus, rex magnus.")
match("Ordne die Adjektive ihrer Art zu.",
      [["bonus, bona, bonum", "a-/o-Deklination"], ["acer, acris, acre", "dreiendig (3. Dekl.)"], ["fortis, forte", "zweiendig (3. Dekl.)"],
       ["felix, felicis", "einendig (3. Dekl.)"]],
      "Einendig: eine Nominativform für alle Genera. Zweiendig: m./f. gleich, Neutrum eigen. Dreiendig: drei Formen.")
# Steigerung und Adverbien
form("Bilde das Adverb zu „laetus“ (fröhlich).", ["laete"], "a-/o-Adjektive bilden das Adverb auf -e: laete.")
form("Bilde das Adverb zu „liber“ (frei).", ["libere"], "liber, libera, liberum → libere (Stamm liber-).")
form("Bilde das Adverb zu „fortis“ (tapfer).", ["fortiter"], "Adjektive der 3. Deklination bilden das Adverb meist auf -iter: fortiter.")
form("Bilde das Adverb zu „celer“ (schnell).", ["celeriter"], "celer, celeris, celere → celeriter.")
form("Bilde das Adverb zu „diligens“ (sorgfältig).", ["diligenter"], "Adjektive auf -ns bilden das Adverb auf -nter: diligenter.")
mc("Wie heißt das Adverb zu „bonus“?", ["bene", "bone", "boniter", "bonum"], 0, "bonus → bene (gut) ist unregelmäßig, ebenso malus → male.")
mc("Was bedeutet „Marcus celeriter currit.“?", ["Marcus läuft schnell.", "Der schnelle Marcus läuft.", "Marcus läuft schneller.",
   "Marcus ist schnell."], 0, "celeriter ist ein Adverb und beschreibt, wie Marcus läuft.")
mc("Wie heißt der Komparativ von „longus“ (lang) im Maskulinum?", ["longior", "longissimus", "longius", "longe"], 0,
   "Komparativ: -ior (m./f.), -ius (n.). Superlativ: -issimus. longior = länger.")
mc("Was bedeutet „altissimus“?", ["der höchste / sehr hoch", "höher", "hoch", "zu hoch"], 0,
   "-issimus ist der Superlativ (Elativ): der höchste oder sehr hoch.")
match("Ordne die unregelmäßige Steigerung zu.",
      [["bonus – melior", "gut – besser"], ["malus – peior", "schlecht – schlechter"], ["magnus – maior", "groß – größer"],
       ["parvus – minor", "klein – kleiner"]], "Diese Formen leben in Fremdwörtern weiter: Melioration, Majorität, Minorität.")
# Numeralia
match("Ordne die Zahlwörter zu.",
      [["unus", "1"], ["duo", "2"], ["tres", "3"], ["quinque", "5"], ["decem", "10"], ["centum", "100"]],
      "Viele Wörter kommen davon: Duett, Trio, Dezimal, Zentimeter.")
match("Ordne die Ordnungszahlen zu.", [["primus", "der erste"], ["secundus", "der zweite"], ["tertius", "der dritte"],
      ["decimus", "der zehnte"]], "Ordnungszahlen werden wie bonus, -a, -um dekliniert.")
mc("Welche Zahl ist „mille“?", ["1000", "100", "1 000 000", "50"], 0, "mille = tausend. Daher kommt Millimeter (ein Tausendstel Meter).")
tf("Die römische Zahl XIV bedeutet 14.", True, "X = 10, IV = 4 (5 minus 1). Zusammen 14.")
short("Welche Zahl ist MMXXVI?", ["2026"], "M = 1000, MM = 2000, XX = 20, VI = 6 → 2026.")
cloze("Bonus, bona, bonum hat drei Endungen. Man sagt: Das Adjektiv richtet sich nach ___, Numerus und ___ seines Bezugswortes.",
      [["Kasus", "Fall"], ["Genus", "Geschlecht"]], "Kurz: KNG-Kongruenz.")
order("Ordne die Steigerungsstufen von „clarus“ (berühmt).", ["clarus", "clarior", "clarissimus"],
      "Positiv – Komparativ – Superlativ.")
free("Beschreibe eine Person oder ein Tier mit drei lateinischen Adjektiven in einem kurzen Satz (z. B. mit esse) und übersetze.",
     "Beispiel: „Ben amicus bonus et fortis et laetus est.“ – Ben ist ein guter, tapferer und fröhlicher Freund.",
     ["drei Adjektive", "KNG-Kongruenz stimmt", "sinnvoller Satz mit Prädikat", "richtige Übersetzung"])

# ================================================================== Imperfekt und Futur
topic("tempora")
IMPF = [
    ("vocare", "rufen", "vocabam vocabas vocabat vocabamus vocabatis vocabant"),
    ("monere", "ermahnen", "monebam monebas monebat monebamus monebatis monebant"),
    ("audire", "hören", "audiebam audiebas audiebat audiebamus audiebatis audiebant"),
    ("mittere", "schicken", "mittebam mittebas mittebat mittebamus mittebatis mittebant"),
    ("capere", "fangen, nehmen", "capiebam capiebas capiebat capiebamus capiebatis capiebant"),
    ("esse", "sein", "eram eras erat eramus eratis erant"),
    ("posse", "können", "poteram poteras poterat poteramus poteratis poterant"),
    ("ire", "gehen", "ibam ibas ibat ibamus ibatis ibant"),
]
verb_tasks(IMPF, "im Imperfekt", [[2], [5], [0], [3], [5], [1, 3], [2], [4]],
           "Imperfekt: Präsensstamm + -ba- (bei i-Konj. und konsonantischer Konj. -eba-) + Endung.")
FUT = [
    ("vocare", "rufen", "vocabo vocabis vocabit vocabimus vocabitis vocabunt"),
    ("monere", "ermahnen", "monebo monebis monebit monebimus monebitis monebunt"),
    ("audire", "hören", "audiam audies audiet audiemus audietis audient"),
    ("mittere", "schicken", "mittam mittes mittet mittemus mittetis mittent"),
    ("capere", "fangen, nehmen", "capiam capies capiet capiemus capietis capient"),
    ("esse", "sein", "ero eris erit erimus eritis erunt"),
    ("posse", "können", "potero poteris poterit poterimus poteritis poterunt"),
    ("ire", "gehen", "ibo ibis ibit ibimus ibitis ibunt"),
]
verb_tasks(FUT, "im Futur I", [[5], [2], [0], [1], [2], [0, 5], [3], [2]],
           "Futur I: a- und e-Konjugation mit -b- (-bo, -bis, -bunt), i- und konsonantische Konjugation mit -a-/-e- (-am, -es, -ent).")
form("Bilde von „posse“ die 2. Person Singular Präsens.", ["potes"], "possum, potes, potest, possumus, potestis, possunt.")
form("Bilde von „posse“ die 3. Person Plural Präsens.", ["possunt"], "pot- vor Vokal, pos- vor s: possunt.")
form("Bilde von „ire“ die 3. Person Plural Präsens.", ["eunt"], "eo, is, it, imus, itis, eunt.")
form("Bilde von „ire“ die 1. Person Singular Präsens.", ["eo"], "eo = ich gehe. Vor a, o, u steht e-, sonst i-.")
mc("Welche Form von „mittere“ steht im Futur?", ["mittet", "mittit", "mittebat", "mittat"], 0,
   "mittet = er wird schicken. mittit ist Präsens, mittebat Imperfekt.", "Konsonantische Konjugation: Futur mit -e-.")
mc("Welche Form von „laudare“ steht im Futur?", ["laudabit", "laudabat", "laudat", "laudavit"], 0,
   "-bit = Futur (er wird loben), -bat = Imperfekt (er lobte).")
mc("Welche Form ist 1. Person Singular Futur von „audire“?", ["audiam", "audiebam", "audio", "audibo"], 0,
   "i-Konjugation: audiam, audies, audiet. audibo gibt es nicht.")
mc("Was bedeutet „eramus“?", ["wir waren", "wir sind", "wir werden sein", "ihr wart"], 0, "eram, eras, erat, eramus … = Imperfekt von esse.")
mc("Was bedeutet „poterunt“?", ["sie werden können", "sie konnten", "sie können", "sie haben gekonnt"], 0,
   "potero, poteris, … poterunt = Futur von posse.")
mc("Was bedeutet „ibant“?", ["sie gingen", "sie gehen", "sie werden gehen", "ihr geht"], 0, "ibam … ibant = Imperfekt von ire.")
mc("Was bedeutet „eris“?", ["du wirst sein", "du warst", "du bist", "er ist"], 0, "ero, eris, erit = Futur von esse.")
mc("Welche Übersetzung passt zu „Cras in forum ibimus.“?", ["Morgen werden wir aufs Forum gehen.", "Gestern gingen wir aufs Forum.",
   "Morgen gehen sie aufs Forum.", "Heute sind wir auf dem Forum."], 0, "cras = morgen, ibimus = wir werden gehen (Futur).")
mc("Welche Übersetzung passt zu „Olim Romani reges habebant.“?", ["Einst hatten die Römer Könige.", "Einst werden die Römer Könige haben.",
   "Die Römer haben jetzt Könige.", "Einst hatte der Römer einen König."], 0, "olim = einst, habebant = sie hatten (Imperfekt).")
mc("Wofür verwendet man im Lateinischen oft das Imperfekt?", ["für Zustände, Gewohnheiten und Hintergrund in der Vergangenheit",
   "für einmalige Handlungen, die die Geschichte voranbringen", "für Zukünftiges", "nur für Befehle"], 0,
   "Imperfekt: Hintergrund, Dauer, Wiederholung („pflegte zu“). Perfekt: neue, einmalige Handlungen.")
tf("„Vocabis“ ist Futur, „vocabas“ ist Imperfekt.", True, "Achte auf den Vokal: -bi- (Futur) und -ba- (Imperfekt).")
tf("„Audies“ bedeutet „du hörst“.", False, "Falsch. audies ist Futur: du wirst hören. „du hörst“ heißt audis.")
tf("Das Futur von „esse“ lautet „ero, eris, erit, erimus, eritis, erunt“.", True, "Richtig. Es ist unregelmäßig und muss gelernt werden.")
tf("„Possum“ ist aus „pot-“ (fähig) und „sum“ zusammengesetzt.", True, "Richtig. Deshalb gleicht posse in allen Formen esse: pot-eram, pot-ero.")
match("Ordne jede Form von „clamare“ ihrem Tempus zu.", [["clamat", "Präsens"], ["clamabat", "Imperfekt"], ["clamabit", "Futur I"]],
      "-ba- = Imperfekt, -bi- = Futur in der a- und e-Konjugation.")
match("Ordne jede Form von „dicere“ ihrem Tempus zu.", [["dicit", "Präsens"], ["dicebat", "Imperfekt"], ["dicet", "Futur I"]],
      "Konsonantische Konjugation: Imperfekt mit -eba-, Futur mit -e- (1. Person: dicam).")
match("Ordne die Formen von „esse“ in Präsens, Imperfekt und Futur zu.", [["est", "er ist"], ["erat", "er war"], ["erit", "er wird sein"], ["sunt", "sie sind"],
      ["erant", "sie waren"], ["erunt", "sie werden sein"]], "Präsens: est, sunt; Imperfekt: erat, erant; Futur: erit, erunt.")
match("Ordne die Zeitadverbien zu.", [["heri", "gestern"], ["hodie", "heute"], ["cras", "morgen"], ["olim", "einst"], ["mox", "bald"]],
      "Zeitadverbien helfen beim Erkennen des Tempus.")
cloze("Ergänze die Imperfektform von „esse“: Ego tum puer ___. (Ich war damals ein Junge.)", [["eram"]], "eram = ich war.", exact=True)
cloze("Ergänze die Futurendung: Cras amicos vide___. (Morgen werde ich die Freunde sehen.)", [["bo"]],
      "videbo = ich werde sehen (e-Konjugation, Futur mit -b-).", exact=True)
cloze("Ergänze: Mia librum lege___ (Futur: sie wird lesen).", [["t"]], "Futur der konsonantischen Konjugation: legam, leges, leget.", exact=True,
      hint="")
cloze("Ergänze die Form von „posse“: Nos te iuvare non ___ (wir können nicht).", [["possumus"]], "possumus = wir können.", exact=True)
cloze("Im Imperfekt der a- und e-Konjugation steht das Kennzeichen ___, im Futur das Kennzeichen ___.",
      [["-ba-", "ba"], ["-bi-", "bi", "-b-", "b"]], "vocabat (Imperfekt), vocabit (Futur).")
order("Ordne die Formen von „ire“ im Präsens: ich, du, er, wir, ihr, sie.", ["eo", "is", "it", "imus", "itis", "eunt"],
      "ire ist unregelmäßig: Vor a, o, u wird der Stamm zu e-.")
order("Ordne die Formen von „posse“ im Präsens: ich, du, er, wir, ihr, sie.",
      ["possum", "potes", "potest", "possumus", "potestis", "possunt"], "pos- vor s, pot- vor Vokal.")
multi("Welche Formen stehen im Imperfekt?", ["dormiebant", "erat", "poteras", "dormient"], [0, 1, 2],
      "dormient ist Futur (sie werden schlafen).")
multi("Welche Formen stehen im Futur I?", ["veniet", "erunt", "laudabimus", "veniebat"], [0, 1, 2], "veniebat ist Imperfekt.")
short("Übersetze: „ridebatis“", ["ihr lachtet"], "ridere = lachen, -ba- = Imperfekt, -tis = ihr.")
short("Übersetze: „vocabo“", ["ich werde rufen"], "a-Konjugation, Futur: vocabo = ich werde rufen.")
short("Übersetze: „poteramus“", ["wir konnten"], "poteram … poteramus = Imperfekt von posse.")
mc("Welche Form passt? „Heri in villa ___ (wir waren).“", ["eramus", "erimus", "sumus", "estis"], 0, "heri = gestern → Vergangenheit: eramus.")
free("Schreibe zwei lateinische Sätze: einen über etwas, das du morgen tun wirst (Futur), und einen über etwas, das du früher oft getan hast (Imperfekt). Übersetze sie.",
     "Beispiel: „Cras in villam amici ibo.“ – Morgen werde ich zum Landhaus des Freundes gehen. "
     "„Olim saepe in horto ludebam.“ – Früher spielte ich oft im Garten.",
     ["ein Satz im Futur I", "ein Satz im Imperfekt", "richtige Personalendungen", "richtige Übersetzung"])

# ================================================================== Perfekt, Plusquamperfekt, Stammformen
topic("perfekt")
PERF = [
    ("vocare", "rufen", "vocavi vocavisti vocavit vocavimus vocavistis vocaverunt"),
    ("monere", "ermahnen", "monui monuisti monuit monuimus monuistis monuerunt"),
    ("audire", "hören", "audivi audivisti audivit audivimus audivistis audiverunt"),
    ("mittere", "schicken", "misi misisti misit misimus misistis miserunt"),
    ("venire", "kommen", "veni venisti venit venimus venistis venerunt"),
    ("esse", "sein", "fui fuisti fuit fuimus fuistis fuerunt"),
    ("posse", "können", "potui potuisti potuit potuimus potuistis potuerunt"),
]
verb_tasks(PERF, "im Perfekt", [[1, 5], [2], [4], [0, 5], [3], [1, 2], [5]],
           "Perfekt: Perfektstamm + -i, -isti, -it, -imus, -istis, -erunt.")
STAMM = [("ducere", "führen", "duxi"), ("dicere", "sagen", "dixi"), ("scribere", "schreiben", "scripsi"),
         ("videre", "sehen", "vidi"), ("facere", "machen, tun", "feci"), ("capere", "fangen, nehmen", "cepi"),
         ("legere", "lesen", "legi"), ("dare", "geben", "dedi"), ("habere", "haben", "habui"), ("manere", "bleiben", "mansi"),
         ("currere", "laufen", "cucurri"), ("agere", "handeln, tun", "egi")]
for inf, de, pf in STAMM:
    form(f"Wie lautet die 1. Person Singular Perfekt von „{inf}“ ({de})?", [pf],
         f"{inf} – {pf}. Die Perfektformen stehen im Wörterbuch bei den Stammformen und müssen gelernt werden.")
form("Bilde das Plusquamperfekt (3. Person Singular) von „vocare“: er hatte gerufen.", ["vocaverat"],
     "Plusquamperfekt: Perfektstamm + -eram, -eras, -erat …: vocav-erat.")
form("Bilde das Plusquamperfekt (3. Person Plural) von „esse“: sie waren gewesen.", ["fuerant"], "fu- + -erant = fuerant.")
form("Bilde das Plusquamperfekt (1. Person Singular) von „mittere“: ich hatte geschickt.", ["miseram"], "mis- + -eram = miseram.")
mc("Welche Form von „videre“ ist Perfekt?", ["vidit", "videt", "videbit", "videbat"], 0, "vidit = er hat gesehen / er sah (Dehnungsperfekt: vid-).")
mc("Welche Form von „ducere“ ist Perfekt?", ["duxerunt", "ducunt", "ducent", "ducebant"], 0, "Perfektstamm dux- + -erunt.")
mc("Welche Form ist Plusquamperfekt?", ["laudaverant", "laudaverunt", "laudabant", "laudabunt"], 0,
   "-erant am Perfektstamm = Plusquamperfekt: sie hatten gelobt. laudaverunt ist Perfekt.")
mc("Was bedeutet „venistis“?", ["ihr seid gekommen / ihr kamt", "ihr kommt", "ihr werdet kommen", "sie sind gekommen"], 0,
   "-istis ist die Perfektendung der 2. Person Plural.")
mc("Was bedeutet „fuerat“?", ["er war gewesen", "er ist gewesen", "er wird sein", "er war"], 0, "fu-erat = Plusquamperfekt von esse.")
mc("Wie heißt die Perfektbildung bei „vocavi“?", ["v-Perfekt", "u-Perfekt", "s-Perfekt", "Reduplikationsperfekt"], 0,
   "a-Konjugation: meist v-Perfekt (voca-v-i).")
mc("Wie heißt die Perfektbildung bei „dedi“ (von dare)?", ["Reduplikationsperfekt", "Dehnungsperfekt", "s-Perfekt", "v-Perfekt"], 0,
   "Bei der Reduplikation wird der Anfangslaut verdoppelt: d-ed-i, c-ucurr-i, st-eti.")
match("Ordne jedem Perfekt seine Bildungsart zu.",
      [["laudavi", "v-Perfekt"], ["tenui", "u-Perfekt"], ["scripsi", "s-Perfekt"], ["legi", "Dehnungsperfekt"], ["cucurri", "Reduplikationsperfekt"]],
      "Dehnungsperfekt: Der Stammvokal wird lang (lĕgo → lēgi), manchmal ändert er sich (capio → cepi).")
match("Ordne Präsens und Perfekt zu.", [["facio", "feci"], ["capio", "cepi"], ["video", "vidi"], ["venio", "veni"], ["do", "dedi"]],
      "Unregelmäßige Perfektformen lernt man mit den Stammformen.")
match("Ordne die Formen ihrem Tempus zu.", [["laudat", "Präsens"], ["laudavit", "Perfekt"], ["laudaverat", "Plusquamperfekt"],
      ["laudabat", "Imperfekt"]], "-vit Perfekt, -verat Plusquamperfekt, -bat Imperfekt.")
match("Ordne die Endungen des Perfekts der Person zu.", [["-i", "ich"], ["-isti", "du"], ["-it", "er/sie/es"], ["-imus", "wir"],
      ["-istis", "ihr"], ["-erunt", "sie (Plural)"]], "Die Perfektendungen gelten für alle Verben, auch für fui und potui.")
tf("Das lateinische Perfekt übersetzt man in Erzählungen meist mit dem deutschen Präteritum.", True,
   "Richtig. „Caesar venit, vidit, vicit.“ → Caesar kam, sah und siegte.")
tf("„Venit“ kann Präsens oder Perfekt sein.", True,
   "Richtig. Ohne Längen sieht man es nicht: vĕnit (er kommt) und vēnit (er kam). Der Zusammenhang entscheidet.")
tf("Das Plusquamperfekt zeigt eine Handlung, die vor einer anderen vergangenen Handlung geschah.", True,
   "Richtig. „Postquam cenaverat, dormivit.“ wäre: Nachdem er gegessen hatte, schlief er.")
tf("„Fuerunt“ ist das Perfekt von „ire“.", False, "Falsch. fuerunt ist das Perfekt von esse: sie sind gewesen / sie waren.")
mc("Welche Übersetzung passt zu „Servi villam diu purgaverunt.“?", ["Die Sklaven reinigten das Landhaus lange.",
   "Die Sklaven reinigen das Landhaus lange.", "Die Sklaven hatten das Landhaus gereinigt.", "Der Sklave reinigte das Landhaus lange."], 0,
   "purgaverunt = Perfekt, 3. Person Plural. diu = lange.")
mc("Welche Übersetzung passt zu „Lea epistulam iam scripserat.“?", ["Lea hatte den Brief schon geschrieben.", "Lea schrieb den Brief schon.",
   "Lea wird den Brief schon schreiben.", "Lea schreibt den Brief schon."], 0, "scrips-erat = Plusquamperfekt.")
mc("Welche Übersetzung passt zu „Heri amicos in foro vidimus.“?", ["Gestern sahen wir die Freunde auf dem Forum.",
   "Gestern sahen die Freunde uns auf dem Forum.", "Heute sehen wir die Freunde auf dem Forum.", "Gestern sah ich die Freunde auf dem Forum."], 0,
   "vidimus = wir sahen (Perfekt von videre).")
short("Übersetze: „dixisti“", ["du hast gesagt", "du sagtest"], "dicere – dixi; -isti = du.")
short("Übersetze: „cepimus“", ["wir haben gefangen", "wir fingen", "wir haben genommen", "wir nahmen", "wir haben ergriffen", "wir ergriffen"],
      "capere – cepi (Dehnungsperfekt mit Vokalwechsel).")
short("Übersetze: „fuistis“", ["ihr seid gewesen", "ihr wart"], "esse – fui; -istis = ihr.")
cloze("Ergänze die Perfektendung: Romani hostes vic___. (Die Römer besiegten die Feinde.)", [["erunt"]],
      "vincere – vici; 3. Person Plural Perfekt: vicerunt.", exact=True)
cloze("Ergänze die Perfektendung: Tu librum leg___? (Hast du das Buch gelesen?)", [["isti"]], "legisti = du hast gelesen.", exact=True)
cloze("Ergänze die Perfektform von esse: Ego in Graecia ___. (Ich bin in Griechenland gewesen.)", [["fui"]], "fui = ich bin gewesen / ich war.", exact=True)
cloze("Die Stammformen von „vocare“ lauten: voco, vocavi, ___.", [["vocatum"]],
      "Die Stammformen: Präsens, Perfekt, PPP (Supinum). vocatum braucht man für das Passiv und das Partizip.", exact=True)
order("Ordne die Stammformen von „mittere“.", ["mitto", "misi", "missum"], "Präsens – Perfekt – PPP. mittere, mitto, misi, missum.")
order("Ordne die Handlungen zeitlich: Was geschah zuerst?",
      ["Marcus cenaverat. (Plusquamperfekt)", "Tum dormivit. (Perfekt)", "Nunc ludit. (Präsens)", "Cras laborabit. (Futur)"],
      "Plusquamperfekt liegt vor dem Perfekt, dann folgen Gegenwart und Zukunft.")
multi("Welche Formen stehen im Perfekt?", ["fuit", "potuerunt", "audivisti", "audiebas"], [0, 1, 2], "audiebas ist Imperfekt.")
multi("Welche Verben haben ein u-Perfekt?", ["monere – monui", "habere – habui", "tenere – tenui", "venire – veni"], [0, 1, 2],
      "Viele Verben der e-Konjugation bilden das Perfekt auf -ui. veni ist ein Dehnungsperfekt.")
mc("Was bedeutet „veni, vidi, vici“ (nach Caesar)?", ["Ich kam, sah und siegte.", "Ich komme, sehe und siege.", "Er kam, sah und siegte.",
   "Wir kamen, sahen und siegten."], 0, "Drei Perfektformen der 1. Person Singular: veni (venire), vidi (videre), vici (vincere).")
free("Erzähle in zwei bis drei lateinischen Sätzen im Perfekt, was du gestern gemacht hast, und übersetze.",
     "Beispiel: „Heri in schola fui. Postea cum amicis lusi. Vesperi librum legi.“ – Gestern war ich in der Schule. "
     "Danach spielte ich mit Freunden. Am Abend las ich ein Buch.",
     ["mindestens zwei Sätze", "Perfektformen richtig gebildet", "passende Personalendung", "richtige Übersetzung"])

# ================================================================== Pronomen
topic("pronomen")
form("Wie lautet der Dativ von „ego“? (mir)", ["mihi"], "ego, mei, mihi, me, a me.")
form("Wie lautet der Dativ von „tu“? (dir)", ["tibi"], "tu, tui, tibi, te, a te.")
form("Wie lautet der Akkusativ von „tu“? (dich)", ["te"], "te = dich; mit Präposition: a te (von dir), tecum (mit dir).")
form("Wie lautet der Dativ von „nos“? (uns)", ["nobis"], "nos, nostri/nostrum, nobis, nos, nobis.")
form("Wie sagt man „mit mir“ auf Lateinisch (ein Wort)?", ["mecum"], "cum wird an das Pronomen angehängt: mecum, tecum, nobiscum, vobiscum.")
form("Bilde von „is, ea, id“ den Akkusativ Singular Maskulinum (ihn).", ["eum"], "is, eius, ei, eum, eo.")
form("Bilde von „is, ea, id“ den Akkusativ Singular Femininum (sie).", ["eam"], "ea, eius, ei, eam, ea.")
form("Bilde von „is, ea, id“ den Genitiv Singular (sein / ihr; dessen / deren).", ["eius"], "eius gilt für alle drei Genera.")
form("Bilde von „is, ea, id“ den Akkusativ Plural Maskulinum (sie).", ["eos"], "ii/ei, eorum, eis/iis, eos, eis/iis.")
form("Bilde von „is, ea, id“ den Genitiv Plural Femininum (ihrer, deren).", ["earum"], "eae, earum, eis, eas, eis.")
form("Wie lautet das Relativpronomen? „Servus, ___ video, laborat.“ (den)", ["quem"],
     "servus ist maskulin, Singular. Im Relativsatz ist es Objekt (Akkusativ) → quem.")
form("Wie lautet das Relativpronomen? „Puella, ___ librum do, Iulia est.“ (der)", ["cui"],
     "puella ist Singular; im Relativsatz Dativ (wem gebe ich?) → cui (für alle Genera gleich).")
form("Wie lautet das Relativpronomen? „Templum, ___ videtis, magnum est.“ (das)", ["quod"],
     "templum ist Neutrum Singular; im Relativsatz Akkusativ → quod.")
form("Wie lautet das Relativpronomen? „Amici, ___ in foro sunt, clamant.“ (die)", ["qui"],
     "amici ist maskulin Plural; im Relativsatz Subjekt (Nominativ) → qui.")
form("Wie lautet das Relativpronomen? „Mercator, ___ villa magna est, dives est.“ (dessen)", ["cuius"],
     "Genitiv Singular → cuius (für alle Genera).")
mc("Welche Übersetzung passt zu „Marcus amicum suum videt.“?", ["Marcus sieht seinen (eigenen) Freund.",
   "Marcus sieht den Freund von ihm (einem anderen).", "Marcus sieht euren Freund.", "Marcus sieht ihren Freund."], 0,
   "suus ist reflexiv: Es bezieht sich auf das Subjekt (Marcus).")
mc("Welche Übersetzung passt zu „Marcus Quintum et amicum eius videt.“?", ["Marcus sieht Quintus und dessen Freund.",
   "Marcus sieht Quintus und seinen eigenen Freund.", "Marcus sieht Quintus und ihren Freund.", "Quintus sieht Marcus und dessen Freund."], 0,
   "eius ist nicht reflexiv: Es bezieht sich nicht auf das Subjekt Marcus, sondern auf eine andere Person (Quintus).")
mc("Welche Übersetzung passt zu „Iulia se laudat.“?", ["Julia lobt sich.", "Julia lobt sie (eine andere).", "Julia lobt uns.", "Sie loben Julia."], 0,
   "se ist das Reflexivpronomen: sich.")
mc("Welche Übersetzung passt zu „Da mihi librum!“?", ["Gib mir das Buch!", "Gebt mir das Buch!", "Gib ihm das Buch!", "Er gibt mir das Buch."], 0,
   "da = gib! (Imperativ von dare), mihi = mir.")
mc("Was bedeutet „hic liber“?", ["dieses Buch (hier)", "jenes Buch (dort)", "sein Buch", "welches Buch"], 0,
   "hic, haec, hoc = dieser, diese, dieses (hier, nahe beim Sprecher).")
mc("Was bedeutet „illa urbs“?", ["jene Stadt", "diese Stadt", "ihre Stadt", "welche Stadt"], 0, "ille, illa, illud = jener, jene, jenes (dort).")
mc("Was bedeutet „Quis venit?“", ["Wer kommt?", "Was kommt?", "Wen siehst du?", "Wohin geht er?"], 0,
   "quis = wer, quid = was. Das sind Fragepronomen.")
match("Ordne die Formen von „ego“ zu.", [["ego", "ich"], ["mihi", "mir"], ["me", "mich"], ["mecum", "mit mir"]],
      "Personalpronomen stehen im Lateinischen nur zur Betonung als Subjekt.")
match("Ordne die Possessivpronomen zu.", [["meus", "mein"], ["tuus", "dein"], ["noster", "unser"], ["vester", "euer"],
      ["suus", "sein/ihr (eigener)"]], "Possessivpronomen werden wie Adjektive dekliniert: meus, mea, meum.")
match("Ordne die Formen von „qui, quae, quod“ zu (Nominativ Singular).", [["qui", "Maskulinum"], ["quae", "Femininum"], ["quod", "Neutrum"]],
      "Das Relativpronomen richtet sich in Genus und Numerus nach seinem Bezugswort.")
match("Ordne die Demonstrativpronomen zu.", [["hic, haec, hoc", "dieser (hier)"], ["ille, illa, illud", "jener (dort)"],
      ["is, ea, id", "er, sie, es / dieser"]], "is, ea, id ersetzt oft ein Nomen: eum = ihn.")
tf("Das Relativpronomen richtet sich im Kasus nach dem Bezugswort.", False,
   "Falsch. Genus und Numerus kommen vom Bezugswort, der Kasus hängt von der Aufgabe im Relativsatz ab.")
tf("„Eius“ kann „sein“ oder „ihr“ bedeuten.", True, "Richtig. eius heißt „von ihm“ oder „von ihr“, also sein, ihr, dessen, deren.")
tf("„Suus“ bezieht sich immer auf das Subjekt des Satzes.", True,
   "Richtig. suus ist reflexiv. Für eine andere Person steht eius (Sg.) oder eorum/earum (Pl.).")
tf("„Vos“ bedeutet „wir“.", False, "Falsch. vos = ihr / euch, nos = wir / uns.")
multi("Welche Formen sind Personalpronomen?", ["tibi", "nos", "vobis", "suus"], [0, 1, 2], "suus ist ein Possessivpronomen.")
multi("Welche Formen können Akkusativ sein?", ["me", "te", "se", "mihi"], [0, 1, 2], "mihi ist Dativ (mir).")
cloze("Ergänze das Possessivpronomen: Ego cum amico ___ ludo. (mit meinem Freund)", [["meo"]], "amico ist Ablativ Singular maskulin → meo.", exact=True)
cloze("Ergänze das Reflexivpronomen: Puer ___ in aqua videt. (sich)", [["se"]], "se = sich (Akkusativ).", exact=True)
cloze("Ergänze: Iulia amicam ___ (ihre eigene) exspectat.", [["suam"]], "amicam ist Akk. Sg. f., reflexiv → suam.", exact=True)
cloze("Ergänze: Libri, ___ (die: Akk. Pl.) legimus, boni sunt.", [["quos"]], "libri: maskulin Plural; Objekt im Relativsatz → quos.", exact=True)
short("Übersetze: „Ubi est pater eorum?“", ["Wo ist ihr Vater?", "Wo ist deren Vater?"], "eorum = ihr (von mehreren), deren.")
short("Übersetze: „Venite nobiscum!“", ["Kommt mit uns!"], "venite = kommt!, nobiscum = mit uns.")
mc("Welches Wort ist ein Relativpronomen in „Femina, quae ridet, mater mea est.“?", ["quae", "femina", "mea", "est"], 0,
   "quae leitet den Relativsatz ein: die Frau, die lacht.")
mc("Wie übersetzt man „qui“ in „Pueri, qui ludunt, laeti sunt.“?", ["die", "der", "wer", "was"], 0,
   "qui bezieht sich auf pueri (Plural): die Jungen, die spielen.")
order("Ordne die Formen von „is“ im Singular: Nominativ, Genitiv, Dativ, Akkusativ, Ablativ.", ["is", "eius", "ei (Dativ)", "eum", "eo (Ablativ)"],
      "is, eius, ei, eum, eo.")
order("Ordne die Personalpronomen: 1. Person Singular, 2. Person Singular, 1. Person Plural, 2. Person Plural.",
      ["ego", "tu", "nos", "vos"], "ego (ich), tu (du), nos (wir), vos (ihr).")
mc("Was bedeutet „ipse“ in „Imperator ipse venit.“?", ["selbst", "jener", "dieser", "derselbe"], 0,
   "ipse, ipsa, ipsum = selbst: Der Feldherr kommt selbst.")
form("Bilde von „hic, haec, hoc“ den Ablativ Singular Femininum.", ["hac"], "hic, haec, hoc; huius; huic; hunc, hanc, hoc; hoc, hac, hoc.")
form("Bilde von „ille, illa, illud“ den Genitiv Singular.", ["illius"], "ille, illius, illi, illum, illo. Der Genitiv auf -ius gilt für alle Genera.")
tf("Der Genitiv Singular von „hic, haec, hoc“ lautet „huius“.", True, "Richtig. Wie eius, illius und cuius hat er die Endung -ius.")
mc("Was bedeutet „Quem vides?“", ["Wen siehst du?", "Wer sieht dich?", "Was siehst du?", "Wem gibst du etwas?"], 0,
   "quem ist der Akkusativ von quis (wer): wen?")
mc("Was bedeutet „idem“ in „Idem puer iterum venit.“?", ["derselbe", "dieser", "jener", "selbst"], 0,
   "idem, eadem, idem = derselbe, dieselbe, dasselbe.")
multi("Welche Fälle kann „quibus“ sein?", ["Dativ Plural", "Ablativ Plural", "Genitiv Plural", "Nominativ Plural"], [0, 1],
      "quibus ist Dativ oder Ablativ Plural des Relativpronomens (allen Genera). Der Genitiv Plural ist quorum/quarum.")
free("Schreibe einen lateinischen Satz mit einem Relativsatz und übersetze ihn. Erkläre, warum das Relativpronomen in diesem Kasus steht.",
     "Beispiel: „Amicus, quem saepe video, Ben est.“ – Der Freund, den ich oft sehe, ist Ben. quem ist Akkusativ, weil es im "
     "Relativsatz Objekt ist; maskulin Singular wegen amicus.",
     ["Satz mit Relativsatz", "Genus und Numerus passen zum Bezugswort", "Kasus aus dem Relativsatz erklärt", "richtige Übersetzung"])

# ================================================================== Kasusfunktionen und Präpositionen
topic("kasus")
match("Ordne die Präposition dem Kasus zu, den sie verlangt.", [["ad", "Akkusativ"], ["cum", "Ablativ"], ["in (wohin?)", "Akkusativ (Richtung)"],
      ["in (wo?)", "Ablativ (Ort)"]], "in steht mit dem Akkusativ bei Richtung (wohin?) und mit dem Ablativ beim Ort (wo?).")
match("Ordne die Präpositionen mit Akkusativ ihrer Bedeutung zu.", [["ad", "zu, bei, an"], ["per", "durch"], ["post", "nach, hinter"],
      ["ante", "vor"], ["trans", "über … hinüber, jenseits"], ["propter", "wegen"]], "Diese Präpositionen stehen alle mit dem Akkusativ.")
match("Ordne die Präpositionen mit Ablativ ihrer Bedeutung zu.", [["a / ab", "von, von … her"], ["e / ex", "aus, heraus"], ["de", "von … herab; über"],
      ["sine", "ohne"], ["pro", "für, vor"], ["cum", "mit"]], "Diese Präpositionen stehen alle mit dem Ablativ.")
for prep, case, ex in [("per", "Akkusativ", "per vias (durch die Straßen)"), ("sine", "Ablativ", "sine amicis (ohne Freunde)"),
                       ("propter", "Akkusativ", "propter pericula (wegen der Gefahren)"), ("ex", "Ablativ", "ex villa (aus dem Landhaus)"),
                       ("apud", "Akkusativ", "apud amicum (beim Freund)"), ("de", "Ablativ", "de muro (von der Mauer herab)"),
                       ("inter", "Akkusativ", "inter amicos (unter Freunden)"), ("pro", "Ablativ", "pro patria (für das Vaterland)")]:
    other = "Ablativ" if case == "Akkusativ" else "Akkusativ"
    mc(f"Mit welchem Kasus steht die Präposition „{prep}“?", [case, other, "Dativ", "Genitiv"], 0, f"{prep} + {case}: {ex}.")
form("Setze die passende Form ein: in ___ (forum, Akk.) – auf das Forum", ["forum"], "in + Akkusativ = Richtung: in forum (aufs Forum).")
form("Setze die passende Form ein: in ___ (forum, Abl.) – auf dem Forum", ["foro"], "in + Ablativ = Ort: in foro (auf dem Forum).")
form("Setze die passende Form ein: cum ___ (amicus, Plural) – mit den Freunden", ["amicis"], "cum + Ablativ: cum amicis.")
form("Setze die passende Form ein: ad ___ (porta, Singular) – zum Tor", ["portam"], "ad + Akkusativ: ad portam.")
form("Setze die passende Form ein: ex ___ (urbs, urbis f., Singular) – aus der Stadt", ["urbe"], "ex + Ablativ: ex urbe.")
form("Setze die passende Form ein: post ___ (cena, Singular) – nach dem Essen", ["cenam"], "post + Akkusativ: post cenam.")
mc("Welche Funktion hat der Ablativ in „Milites gladiis pugnant.“?", ["Ablativ des Mittels (womit?)", "Ablativ der Zeit (wann?)",
   "Ablativ der Trennung (wovon?)", "Ablativ des Ortes (wo?)"], 0, "Womit kämpfen die Soldaten? Mit Schwertern: Ablativus instrumentalis.")
mc("Welche Funktion hat der Ablativ in „Prima luce Marcus surgit.“?", ["Ablativ der Zeit (wann?)", "Ablativ des Mittels (womit?)",
   "Ablativ des Grundes (warum?)", "Ablativ der Art und Weise (wie?)"], 0, "Wann steht Marcus auf? Bei Tagesanbruch: Ablativus temporis.")
mc("Welche Funktion hat der Ablativ in „Mia gaudio clamat.“?", ["Ablativ des Grundes (warum?)", "Ablativ des Ortes (wo?)",
   "Ablativ der Zeit (wann?)", "Ablativ der Begleitung (mit wem?)"], 0, "Warum schreit Mia? Vor Freude: Ablativus causae.")
mc("Welche Funktion hat der Ablativ in „Ben cum fratre ludit.“?", ["Ablativ der Begleitung (mit wem?)", "Ablativ des Mittels (womit?)",
   "Ablativ der Zeit (wann?)", "Ablativ des Grundes (warum?)"], 0, "cum + Ablativ bei Personen: mit wem? Ablativus sociativus.")
mc("Welche Funktion hat der Ablativ in „Hostes ab urbe discedunt.“?", ["Ablativ der Trennung (woher? wovon?)", "Ablativ des Mittels",
   "Ablativ der Zeit", "Ablativ des Vergleichs"], 0, "discedere ab = weggehen von: Ablativus separativus.")
mc("Welche Funktion hat der Ablativ in „Magna voce clamat.“?", ["Ablativ der Art und Weise (wie?)", "Ablativ der Zeit (wann?)",
   "Ablativ der Trennung (wovon?)", "Ablativ des Ortes (wo?)"], 0, "Wie ruft er? Mit lauter Stimme: Ablativus modi.")
mc("Welche Funktion hat der Genitiv in „pars militum“?", ["Genitiv der Teilung (Genitivus partitivus)", "Genitiv des Besitzes",
   "Genitiv der Eigenschaft", "Genitiv als Objekt"], 0, "Ein Teil von einem Ganzen: ein Teil der Soldaten.")
mc("Welche Funktion hat der Genitiv in „villa senatoris“?", ["Genitiv des Besitzes (Genitivus possessivus)", "Genitiv der Teilung",
   "Genitiv als Objekt", "Genitiv der Zeit"], 0, "Wem gehört das Landhaus? Dem Senator: das Landhaus des Senators.")
mc("Wie übersetzt man „Mihi est equus.“ am besten?", ["Ich habe ein Pferd.", "Mir ist ein Pferd.", "Ich bin ein Pferd.", "Das Pferd ist bei mir."], 0,
   "Dativus possessivus: Dativ + esse zeigt den Besitzer. Auf Deutsch mit „haben“ übersetzen.")
mc("Wie übersetzt man „Romam“ in „Marcus Romam it.“?", ["nach Rom", "in Rom", "aus Rom", "von Rom"], 0,
   "Bei Städtenamen zeigt der bloße Akkusativ die Richtung: Romam = nach Rom.")
mc("Wie übersetzt man „multos annos“ in „Multos annos in Gallia vixit.“?", ["viele Jahre lang", "vor vielen Jahren",
   "in vielen Jahren", "nach vielen Jahren"], 0, "Akkusativ der zeitlichen Ausdehnung: wie lange?")
mc("Welche Übersetzung passt zu „Agricola equo in oppidum venit.“?", ["Der Bauer kommt mit dem Pferd in die Stadt.",
   "Der Bauer kommt mit dem Pferd aus der Stadt.", "Das Pferd des Bauern kommt in die Stadt.", "Der Bauer kommt in der Stadt zum Pferd."], 0,
   "equo = Ablativ des Mittels (womit?), in oppidum = in + Akkusativ (wohin?).")
mc("Welche Übersetzung passt zu „Liberi sine periculo in horto ludunt.“?", ["Die Kinder spielen ohne Gefahr im Garten.",
   "Die Kinder spielen gefährlich im Garten.", "Die Kinder spielen ohne Garten.", "Das Kind spielt ohne Gefahr im Garten."], 0,
   "sine + Ablativ = ohne; in horto = in + Ablativ (wo?).")
tf("Der Ablativ hat im Deutschen keinen eigenen Fall und wird oft mit einer Präposition übersetzt.", True,
   "Richtig: mit, durch, von, in, an, wegen … je nach Funktion.")
tf("„in“ steht immer mit dem Ablativ.", False, "Falsch. in + Akkusativ = wohin?, in + Ablativ = wo?")
tf("„sub“ kann mit dem Akkusativ und mit dem Ablativ stehen.", True,
   "Richtig. Wie in: sub arborem (unter den Baum, wohin?), sub arbore (unter dem Baum, wo?).")
tf("Bei Städtenamen steht für „wohin?“ meist keine Präposition: „Romam“ = nach Rom.", True,
   "Richtig. Ebenso Athenas (nach Athen), domum (nach Hause).")
multi("Welche Präpositionen verlangen den Ablativ?", ["a / ab", "cum", "sine", "per", "ad"], [0, 1, 2], "per und ad stehen mit dem Akkusativ.")
multi("Welche Präpositionen verlangen den Akkusativ?", ["ante", "post", "contra", "de", "ex"], [0, 1, 2], "de und ex stehen mit dem Ablativ.")
match("Ordne die Ablativfunktion der Frage zu.", [["Ablativus instrumentalis", "Womit? Wodurch?"], ["Ablativus temporis", "Wann?"],
      ["Ablativus causae", "Warum? Weshalb?"], ["Ablativus separativus", "Woher? Wovon?"], ["Ablativus loci", "Wo?"]],
      "Die Funktion bestimmt die Übersetzung.")
match("Ordne die Beispiele der Kasusfunktion zu.", [["pater Iuliae", "Genitiv des Besitzes"], ["Mihi est soror.", "Dativ des Besitzers"],
      ["gladio", "Ablativ des Mittels"], ["Romam", "Akkusativ der Richtung"]], "Mit Fragen findet man die Funktion heraus.")
cloze("Ergänze die Endung: Servi cum domin___ (Abl. Sg.) in villam veniunt.", [["o"]], "cum + Ablativ: cum domino.", exact=True)
cloze("Ergänze die Endung: Puellae per vi___ (Akk. Pl.) ambulant.", [["as"]], "per + Akkusativ: per vias = durch die Straßen.", exact=True)
cloze("Ergänze die Endung: Mercator ex port___ (Abl. Sg., porta) exit.", [["a"]], "ex + Ablativ: ex porta.", exact=True)
cloze("Die Frage „wo?“ beantwortet „in“ mit dem ___, die Frage „wohin?“ mit dem ___.", [["Ablativ"], ["Akkusativ"]],
      "in villa (im Landhaus) – in villam (ins Landhaus).")
short("Übersetze: „ante templum“", ["vor dem Tempel"], "ante + Akkusativ = vor.")
short("Übersetze: „propter pericula“", ["wegen der Gefahren"], "propter + Akkusativ = wegen.")
short("Übersetze: „sine pecunia“", ["ohne Geld"], "sine + Ablativ = ohne; pecunia = Geld.")
short("Übersetze: „trans flumen“", ["über den Fluss", "jenseits des Flusses", "über den Fluss hinüber"],
      "trans + Akkusativ = über … hinüber, jenseits.")
order("Ordne die Schritte beim Bestimmen eines Ablativs ohne Präposition.", ["Form als Ablativ erkennen",
      "Frage stellen (womit? wann? warum? …)", "Funktion bestimmen", "passende deutsche Präposition wählen"],
      "Erst die Form, dann die Funktion, dann die Übersetzung.")
mc("Welche Präposition passt? „___ Tiberim“ (über den Tiber hinüber)", ["trans", "sine", "de", "cum"], 0, "trans + Akkusativ: trans Tiberim.")
free("Bilde einen lateinischen Satz mit einem Ablativ ohne Präposition. Bestimme seine Funktion und übersetze.",
     "Beispiel: „Lea stilo epistulam scribit.“ – Lea schreibt mit dem Griffel einen Brief. stilo ist Ablativ des Mittels (womit?).",
     ["Satz mit Ablativ ohne Präposition", "Funktion richtig benannt", "passende Frage", "richtige Übersetzung"])

# ================================================================== AcI
topic("aci")
mc("Was bedeutet „AcI“?", ["Accusativus cum Infinitivo (Akkusativ mit Infinitiv)", "Ablativus cum Imperativo",
   "Accusativus contra Infinitivum", "Adverbiale cum Indikativo"], 0,
   "Ein AcI besteht aus einem Akkusativ (Subjektsakkusativ) und einem Infinitiv (Prädikatsinfinitiv).")
mc("Wie übersetzt man einen AcI meist?", ["mit einem dass-Satz", "mit einem Relativsatz", "mit einem Imperativ", "mit einem Fragesatz"], 0,
   "Der Akkusativ wird zum Subjekt, der Infinitiv zum Prädikat des dass-Satzes.")
mc("Welche Übersetzung passt zu „Video amicum venire.“?", ["Ich sehe, dass der Freund kommt.", "Ich sehe den Freund und komme.",
   "Der Freund sieht, dass ich komme.", "Ich sehe, dass der Freund gekommen ist."], 0,
   "amicum = Subjektsakkusativ, venire = Infinitiv Präsens (gleichzeitig).")
mc("Welche Übersetzung passt zu „Scimus Romanos multa templa aedificavisse.“?", ["Wir wissen, dass die Römer viele Tempel gebaut haben.",
   "Wir wissen, dass die Römer viele Tempel bauen.", "Die Römer wissen, dass wir viele Tempel gebaut haben.",
   "Wir wissen, dass viele Tempel die Römer gebaut haben."], 0, "aedificavisse ist Infinitiv Perfekt: vorzeitig → „gebaut haben“.")
mc("Welche Übersetzung passt zu „Marcus dicit se fessum esse.“?", ["Marcus sagt, dass er (selbst) müde ist.",
   "Marcus sagt, dass ein anderer müde ist.", "Marcus sagt, dass sie müde sind.", "Marcus ist müde und sagt es."], 0,
   "Das Reflexivpronomen se im AcI bezieht sich auf das Subjekt des übergeordneten Satzes (Marcus).")
mc("Welche Übersetzung passt zu „Marcus dicit eum fessum esse.“?", ["Marcus sagt, dass er (ein anderer) müde ist.",
   "Marcus sagt, dass er selbst müde ist.", "Marcus sagt, dass ich müde bin.", "Marcus sagt, dass wir müde sind."], 0,
   "eum ist nicht reflexiv: Gemeint ist eine andere Person.")
mc("Welche Übersetzung passt zu „Audio puellas cantare.“?", ["Ich höre, dass die Mädchen singen.", "Ich höre die Mädchen und singe.",
   "Die Mädchen hören, dass ich singe.", "Ich höre, dass das Mädchen singt."], 0,
   "puellas (Akk. Pl.) ist der Subjektsakkusativ. Bei Wahrnehmungsverben geht auch: Ich höre die Mädchen singen.")
mc("Welche Übersetzung passt zu „Constat Caesarem Galliam vicisse.“?", ["Es steht fest, dass Caesar Gallien besiegt hat.",
   "Es steht fest, dass Gallien Caesar besiegt hat.", "Caesar steht fest und besiegt Gallien.", "Es steht fest, dass Caesar Gallien besiegt."], 0,
   "constat = es steht fest. vicisse = Infinitiv Perfekt (vorzeitig). Meist ist der erste Akkusativ das Subjekt.")
mc("Welche Übersetzung passt zu „Credo te verum dicere.“?", ["Ich glaube, dass du die Wahrheit sagst.", "Ich glaube dir und sage die Wahrheit.",
   "Du glaubst, dass ich die Wahrheit sage.", "Ich glaube, dass du die Wahrheit gesagt hast."], 0,
   "te = Subjektsakkusativ (du), dicere = Infinitiv Präsens (gleichzeitig).")
mc("Welcher Infinitiv drückt die Vorzeitigkeit aus?", ["Infinitiv Perfekt (z. B. vocavisse)", "Infinitiv Präsens (z. B. vocare)",
   "Imperativ (z. B. voca)", "Infinitiv Präsens Passiv (z. B. vocari)"], 0,
   "Infinitiv Präsens = gleichzeitig, Infinitiv Perfekt = vorzeitig zum Hauptverb.")
form("Bilde den Infinitiv Perfekt Aktiv von „vocare“.", ["vocavisse"], "Perfektstamm + -isse: vocav-isse (gerufen haben).")
form("Bilde den Infinitiv Perfekt Aktiv von „mittere“.", ["misisse"], "mis- + -isse = misisse (geschickt haben).")
form("Bilde den Infinitiv Perfekt Aktiv von „esse“.", ["fuisse"], "fu- + -isse = fuisse (gewesen sein).")
form("Bilde den Infinitiv Perfekt Aktiv von „videre“.", ["vidisse"], "vid- + -isse = vidisse (gesehen haben).")
form("Bilde den Infinitiv Perfekt Aktiv von „venire“.", ["venisse"], "ven- + -isse = venisse (gekommen sein).")
form("Bilde den Infinitiv Präsens Passiv von „vocare“.", ["vocari"], "a-, e-, i-Konjugation: -ri (vocari = gerufen werden).")
form("Bilde den Infinitiv Präsens Passiv von „mittere“.", ["mitti"], "Konsonantische Konjugation: nur -i (mitti = geschickt werden).")
form("Bilde den Infinitiv Präsens Passiv von „audire“.", ["audiri"], "audiri = gehört werden.")
form("Setze den Subjektsakkusativ ein: Puto ___ (Marcus) dormire.", ["Marcum"], "Im AcI steht das Subjekt im Akkusativ: Marcum.")
form("Setze den Subjektsakkusativ ein: Video ___ (servi, Plural) laborare.", ["servos"], "Akkusativ Plural: servos.")
multi("Nach welchen Verben steht oft ein AcI?", ["videre (sehen)", "audire (hören)", "scire (wissen)", "dicere (sagen)", "ire (gehen)"],
      [0, 1, 2, 3], "Verben des Wahrnehmens, Wissens, Denkens und Sagens (Kopfverben) lösen den AcI aus.")
multi("Welche Wörter bilden in „Scio amicos in foro esse.“ den AcI?", ["amicos", "esse", "scio", "in foro"], [0, 1],
      "amicos (Akkusativ) + esse (Infinitiv). in foro gehört in den AcI, ist aber nur eine Ortsangabe.")
tf("Im AcI wird der Akkusativ im Deutschen zum Subjekt des dass-Satzes.", True, "Richtig. „Video servum laborare.“ → dass der Sklave arbeitet.")
tf("Ein Infinitiv Präsens im AcI zeigt, dass die Handlung vor dem Hauptverb geschah.", False,
   "Falsch. Der Infinitiv Präsens zeigt Gleichzeitigkeit, der Infinitiv Perfekt Vorzeitigkeit.")
tf("„se“ im AcI bezieht sich auf das Subjekt des übergeordneten Verbs.", True, "Richtig. Man übersetzt meist mit „er/sie (selbst)“.")
tf("Ein AcI kann auch nach „constat“ (es steht fest) stehen.", True, "Richtig. Unpersönliche Ausdrücke wie constat, apparet lösen auch den AcI aus.")
match("Ordne die Infinitive zu.", [["laudare", "loben"], ["laudavisse", "gelobt haben"], ["laudari", "gelobt werden"],
      ["laudatum esse", "gelobt worden sein"]], "Präsens/Perfekt, Aktiv/Passiv: vier wichtige Infinitive.")
match("Ordne die AcI-Sätze der Übersetzung zu.", [["Scio te ridere.", "Ich weiß, dass du lachst."],
      ["Scio te risisse.", "Ich weiß, dass du gelacht hast."], ["Scio vos ridere.", "Ich weiß, dass ihr lacht."],
      ["Scio eos ridere.", "Ich weiß, dass sie lachen."]], "Achte auf den Akkusativ (te, vos, eos) und den Infinitiv (Präsens/Perfekt).")
match("Ordne die Kopfverben zu.", [["putare", "glauben, meinen"], ["scire", "wissen"], ["narrare", "erzählen"], ["sentire", "fühlen, merken"],
      ["gaudere", "sich freuen"]], "Nach all diesen Verben kann ein AcI folgen.")
cloze("Ergänze die Infinitivendung: Scio te heri in foro fu___. (dass du gestern auf dem Forum warst)", [["isse"]],
      "Vorzeitig → Infinitiv Perfekt: fuisse.", exact=True)
cloze("Ergänze die Endung: Video Mi___ (Mia, Akk.) ridere.", [["am"]], "Subjektsakkusativ: Miam (a-Deklination).", exact=True)
cloze("Ein AcI besteht aus einem ___ und einem ___.", [["Akkusativ", "Subjektsakkusativ"], ["Infinitiv"]], "Accusativus cum infinitivo.")
cloze("Der Infinitiv Präsens zeigt ___, der Infinitiv Perfekt ___.", [["Gleichzeitigkeit"], ["Vorzeitigkeit"]],
      "Das Zeitverhältnis gilt im Vergleich zum übergeordneten Verb.")
order("Ordne die Schritte beim Übersetzen eines AcI.", ["Kopfverb erkennen", "Infinitiv suchen", "Subjektsakkusativ suchen",
      "dass-Satz bilden: dass + Akkusativ als Subjekt + Infinitiv als Prädikat"],
      "Erst das Signalwort (Kopfverb), dann die beiden Teile des AcI, dann übersetzen.")
short("Übersetze: „Puto vos laetos esse.“", ["Ich glaube, dass ihr froh seid.", "Ich glaube, dass ihr fröhlich seid.",
      "Ich meine, dass ihr froh seid.", "Ich meine, dass ihr fröhlich seid.", "Ich glaube, ihr seid froh.", "Ich glaube, ihr seid fröhlich."],
      "vos = Subjektsakkusativ, laetos esse = Infinitiv mit Prädikatsnomen.")
short("Übersetze: „Scio eum venisse.“", ["Ich weiß, dass er gekommen ist.", "Ich weiß, dass er kam."],
      "eum = er (ein anderer), venisse = Infinitiv Perfekt (vorzeitig).")
mc("Welcher Satz über Lea und Ben enthält einen AcI?", ["Lea videt Benum currere.", "Lea currit.", "Lea Benum videt.", "Lea et Ben currunt."], 0,
   "Benum (Akkusativ) + currere (Infinitiv) nach dem Kopfverb videt.")
mc("Welcher dieser kurzen Sätze enthält einen AcI?", ["Gaudeo te venisse.", "Gaudeo, quod venis.", "Veni!", "Venire possum."], 0,
   "te + venisse nach gaudeo. „Venire possum“ ist ein Infinitiv als Ergänzung zu posse, kein AcI.")
mc("Wie lautet das Zeitverhältnis in „Narrat Romam olim parvam fuisse.“?", ["vorzeitig", "gleichzeitig", "nachzeitig", "kein Zeitverhältnis"], 0,
   "fuisse ist Infinitiv Perfekt → vorzeitig: Er erzählt, dass Rom einst klein gewesen sei / war.")
mc("Welche Übersetzung ist besonders flüssig für „Nuntius narrat hostes appropinquare.“?",
   ["Der Bote erzählt, die Feinde kämen näher.", "Der Bote erzählt die Feinde näherkommen.", "Die Feinde erzählen dem Boten.",
    "Der Bote nähert sich den Feinden."], 0,
   "Nach Verben des Sagens kann man statt „dass“ auch die indirekte Rede mit Konjunktiv nehmen.")
form("Bilde den Infinitiv Perfekt Aktiv von „audire“.", ["audivisse"], "audiv- + -isse = audivisse (gehört haben).")
form("Bilde den Infinitiv Perfekt Aktiv von „dicere“.", ["dixisse"], "dix- + -isse = dixisse (gesagt haben).")
mc("Welche Übersetzung passt zu „Magister vos tacere iubet.“?", ["Der Lehrer befiehlt euch zu schweigen.", "Der Lehrer schweigt und befiehlt euch.",
   "Ihr befehlt dem Lehrer zu schweigen.", "Der Lehrer befiehlt uns zu schweigen."], 0,
   "Nach iubere (befehlen) steht ein AcI. Man übersetzt ihn am besten mit „jemandem befehlen, etwas zu tun“.")
tf("Nach „videre“ und „audire“ kann man den AcI auch ohne „dass“ übersetzen: „Ich sehe den Freund kommen.“", True,
   "Richtig. Bei Wahrnehmungsverben geht im Deutschen auch Akkusativ + Infinitiv.")
multi("Welche Formen sind Infinitive Perfekt Aktiv?", ["cepisse", "fuisse", "dixisse", "capere", "esse"], [0, 1, 2],
      "Der Infinitiv Perfekt Aktiv endet auf -isse. capere und esse sind Infinitive Präsens.")
short("Übersetze: „Gaudeo te adesse.“", ["Ich freue mich, dass du da bist.", "Ich freue mich, dass du anwesend bist.",
      "Ich freue mich, dass du hier bist."], "gaudere + AcI: sich freuen, dass … adesse = da sein, anwesend sein.")
mc("Welche Übersetzung passt zu „Lea putat Benum aegrotum esse.“?", ["Lea glaubt, dass Ben krank ist.", "Ben glaubt, dass Lea krank ist.",
   "Lea glaubt, dass sie krank ist.", "Lea glaubte, dass Ben krank war."], 0,
   "putat = sie glaubt (Präsens); Benum = Subjektsakkusativ; aegrotum esse = krank sein.")
free("Bilde einen lateinischen Satz mit AcI (z. B. mit video, scio oder puto) und übersetze ihn mit einem dass-Satz.",
     "Beispiel: „Scio Benum amicum bonum esse.“ – Ich weiß, dass Ben ein guter Freund ist.",
     ["Kopfverb vorhanden", "Subjektsakkusativ und Infinitiv richtig", "Übersetzung mit dass-Satz"])

# ================================================================== Passiv, Partizipien, Pc
topic("partizip")
for inf, de, ppp in [("vocare", "rufen", "vocatus"), ("monere", "ermahnen", "monitus"), ("audire", "hören", "auditus"),
                     ("mittere", "schicken", "missus"), ("capere", "fangen", "captus"), ("ducere", "führen", "ductus"),
                     ("videre", "sehen", "visus"), ("facere", "machen", "factus"), ("scribere", "schreiben", "scriptus")]:
    form(f"Bilde das PPP (Nominativ Singular Maskulinum) von „{inf}“ ({de}).", [ppp],
         f"{inf} → {ppp}, {ppp[:-2]}a, {ppp[:-2]}um. Das PPP steht als 4. Stammform im Wörterbuch (Supinum auf -um).")
for inf, de, ppa, gen in [("vocare", "rufen", "vocans", "vocantis"), ("monere", "ermahnen", "monens", "monentis"),
                          ("audire", "hören", "audiens", "audientis"), ("mittere", "schicken", "mittens", "mittentis")]:
    form(f"Bilde das PPA (Nominativ Singular) von „{inf}“ ({de}).", [ppa],
         f"PPA: Präsensstamm + -ns, Genitiv -ntis: {ppa}, {gen}. Bei i- und konsonantischer Konjugation mit -e-: audiens, mittens.")
form("Bilde die 3. Person Singular Präsens Passiv von „laudare“ (er wird gelobt).", ["laudatur"], "Passivendungen: -or, -ris, -tur, -mur, -mini, -ntur.")
form("Bilde die 3. Person Plural Präsens Passiv von „monere“ (sie werden ermahnt).", ["monentur"], "mone- + -ntur.")
form("Bilde die 3. Person Plural Präsens Passiv von „audire“ (sie werden gehört).", ["audiuntur"], "Wie audiunt im Aktiv: audi-u-ntur.")
form("Bilde die 3. Person Singular Präsens Passiv von „mittere“ (er wird geschickt).", ["mittitur"], "mitt-i-tur.")
form("Bilde die 1. Person Singular Präsens Passiv von „vocare“ (ich werde gerufen).", ["vocor"], "-or ist die Endung der 1. Person Singular Passiv.")
form("Bilde die 3. Person Singular Imperfekt Passiv von „vocare“ (er wurde gerufen).", ["vocabatur"], "Imperfekt-Kennzeichen -ba- + -tur.")
form("Bilde die 3. Person Singular Futur Passiv von „laudare“ (er wird gelobt werden).", ["laudabitur"], "Futur-Kennzeichen -bi- + -tur.")
form("Übersetze ins Lateinische (Perfekt Passiv): „Marcus ist gerufen worden.“ – Marcus ___", ["vocatus est", "est vocatus"],
     "Perfekt Passiv = PPP + Form von esse. Das PPP richtet sich nach dem Subjekt: Marcus vocatus est.")
form("Übersetze ins Lateinische (Perfekt Passiv): „Iulia ist gelobt worden.“ – Iulia ___", ["laudata est", "est laudata"],
     "Iulia ist feminin, also laudata est.")
mc("Was bedeutet „vocatur“?", ["er wird gerufen", "er ruft", "er wurde gerufen", "er ist gerufen worden"], 0, "-tur = 3. Person Singular Präsens Passiv.")
mc("Was bedeutet „laudati sunt“?", ["sie sind gelobt worden / sie wurden gelobt", "sie werden gelobt", "sie loben", "sie hatten gelobt"], 0,
   "PPP + sunt = Perfekt Passiv.")
mc("Was bedeutet „audiebamini“?", ["ihr wurdet gehört", "ihr hörtet", "ihr werdet gehört", "wir wurden gehört"], 0,
   "-eba- = Imperfekt, -mini = 2. Person Plural Passiv.")
mc("Welches Zeitverhältnis drückt das PPP aus?", ["vorzeitig (und passiv)", "gleichzeitig (und aktiv)", "nachzeitig", "keines"], 0,
   "PPP: vorzeitig, passiv (vocatus = gerufen worden). PPA: gleichzeitig, aktiv (vocans = rufend).")
mc("Welches Zeitverhältnis drückt das PPA aus?", ["gleichzeitig (und aktiv)", "vorzeitig (und passiv)", "nachzeitig", "keines"], 0,
   "Das PPA (Partizip Präsens Aktiv) beschreibt eine Handlung, die zur gleichen Zeit wie das Prädikat geschieht.")
mc("Welche Übersetzung passt zu „Servus a domino vocatus venit.“?", ["Nachdem der Sklave vom Herrn gerufen worden war, kam er.",
   "Der Sklave ruft den Herrn und kommt.", "Der Sklave kommt, während er den Herrn ruft.", "Der Herr kommt und ruft den Sklaven."], 0,
   "vocatus ist PPP (vorzeitig, passiv) und bezieht sich auf servus. a domino = vom Herrn (Urheber).")
mc("Welche Übersetzung passt zu „Puellam ridentem video.“?", ["Ich sehe das Mädchen, das lacht.", "Ich sehe das Mädchen, das gelacht hat.",
   "Das Mädchen sieht mich lachen.", "Ich lache und sehe das Mädchen."], 0,
   "ridentem ist PPA (gleichzeitig, aktiv) und bezieht sich auf puellam (KNG-Kongruenz). Übersetzung als Relativsatz.")
mc("Welche Übersetzung passt zu „Milites urbem captam deleverunt.“?", ["Die Soldaten zerstörten die Stadt, nachdem sie sie erobert hatten.",
   "Die Soldaten zerstörten die Stadt und wurden gefangen.", "Die Soldaten wurden in der Stadt gefangen.",
   "Die Stadt zerstörte die gefangenen Soldaten."], 0,
   "captam (PPP) bezieht sich auf urbem: die eroberte Stadt. Vorzeitig → nachdem … erobert hatten.")
mc("Worauf bezieht sich das Partizip in „Marcus amicum clamantem audit.“?", ["auf amicum", "auf Marcus", "auf audit", "auf nichts"], 0,
   "clamantem ist Akkusativ Singular wie amicum: KNG-Kongruenz zeigt das Bezugswort.")
mc("Was ist ein Participium coniunctum (Pc)?", ["ein Partizip, das mit einem Bezugswort im Satz verbunden ist (KNG-Kongruenz)",
   "ein Partizip ohne Bezugswort", "ein Infinitiv mit Akkusativ", "ein Verb im Imperativ"], 0,
   "coniunctum = verbunden. Das Partizip richtet sich in Kasus, Numerus und Genus nach seinem Bezugswort.")
tf("Ein Partizip richtet sich in Kasus, Numerus und Genus nach seinem Bezugswort.", True, "Richtig. Partizipien werden wie Adjektive dekliniert.")
tf("„vocatus“ bedeutet „rufend“.", False, "Falsch. vocatus (PPP) = gerufen (worden). rufend heißt vocans (PPA).")
tf("Das Perfekt Passiv bildet man mit dem PPP und einer Form von „esse“.", True, "Richtig: laudatus sum, laudata es, laudatum est …")
tf("Im Passiv gibt „a/ab + Ablativ“ bei Personen an, von wem etwas getan wird.", True,
   "Richtig. „Servus a domino laudatur.“ = Der Sklave wird vom Herrn gelobt.")
multi("Welche Formen sind PPP?", ["missus", "dictum", "capta", "mittens"], [0, 1, 2], "mittens ist ein PPA.")
multi("Welche Formen stehen im Passiv?", ["laudantur", "vocabatur", "auditus est", "laudant"], [0, 1, 2], "laudant ist Aktiv.")
match("Ordne die Passivendungen der Person zu.", [["-or", "ich"], ["-ris", "du"], ["-tur", "er/sie/es"], ["-mur", "wir"], ["-mini", "ihr"],
      ["-ntur", "sie (Plural)"]], "Im Imperfekt und Futur der a-/e-Konjugation heißt die 1. Person -r: vocabar, vocabor.")
match("Ordne die Formen zu.", [["vocat", "er ruft"], ["vocatur", "er wird gerufen"], ["vocatus est", "er ist gerufen worden"],
      ["vocans", "rufend"]], "Aktiv, Passiv, Perfekt Passiv, PPA.")
match("Ordne die Übersetzungsmöglichkeiten des Pc zu.", [["Relativsatz", "der Sklave, der gerufen worden war"],
      ["Temporalsatz", "nachdem der Sklave gerufen worden war"], ["Kausalsatz", "weil der Sklave gerufen worden war"],
      ["Beiordnung", "der Sklave war gerufen worden und …"]], "Der Zusammenhang entscheidet, welche Übersetzung am besten passt.")
cloze("Ergänze die Endung des PPP: Epistul___ (Nom. Sg.) a Lea scripta est.", [["a"]],
      "epistula ist feminin; scripta (PPP) passt dazu. Der Brief ist von Lea geschrieben worden.", exact=True)
cloze("Ergänze die Endung des PPA: Video servos labor___ (arbeitend, Akk. Pl.).", [["antes"]],
      "PPA im Akkusativ Plural maskulin: laborantes (3. Deklination).", exact=True)
cloze("Ergänze die Passivendung: Pueri a magistro lauda___ (sie werden gelobt).", [["ntur"]], "laudantur.", exact=True)
cloze("Das PPP drückt ___ und Passiv aus, das PPA Gleichzeitigkeit und ___.", [["Vorzeitigkeit"], ["Aktiv"]],
      "PPP: vorzeitig, passiv. PPA: gleichzeitig, aktiv.")
order("Ordne die Schritte beim Übersetzen eines Participium coniunctum.", ["Partizip erkennen", "Bezugswort über KNG suchen",
      "Zeitverhältnis bestimmen (PPP vorzeitig, PPA gleichzeitig)", "passende Übersetzung wählen (Relativsatz, Adverbialsatz …)"],
      "Bezugswort und Partizip bilden eine Klammer: servum a domino vocatum.")
short("Übersetze: „mercator clamans“", ["der rufende Kaufmann", "der schreiende Kaufmann", "der Kaufmann, der ruft", "der Kaufmann, der schreit"],
      "clamans ist PPA: rufend, schreiend.")
short("Übersetze: „Laudamur.“", ["Wir werden gelobt."], "-mur = wir (Passiv).")
mc("Welches Wort ist das Bezugswort in „Puellae a matre vocatae in villam currunt.“?", ["puellae", "matre", "villam", "currunt"], 0,
   "vocatae: Nom. Pl. f. wie puellae. Die Mädchen laufen ins Haus, nachdem sie von der Mutter gerufen worden sind.")
free("Übersetze den Satz auf zwei Arten (als Relativsatz und als Temporalsatz): „Mercator a latronibus captus clamat.“",
     "Relativsatz: Der Kaufmann, der von Räubern gefangen worden ist, schreit. Temporalsatz: Nachdem der Kaufmann von Räubern gefangen "
     "worden ist, schreit er.",
     ["Relativsatz richtig", "Temporalsatz richtig", "Vorzeitigkeit und Passiv beachtet", "a latronibus = von Räubern"])

# ================================================================== Grundwortschatz, Fremd- und Lehnwörter
topic("wortschatz")
for lat, des, ex in [("aqua, aquae f.", ["Wasser"], "Aquarium, Aquädukt"), ("liber, libri m.", ["Buch"], "Libretto (Textbuch einer Oper)"),
                     ("urbs, urbis f.", ["Stadt"], "urban"), ("bellum, belli n.", ["Krieg"], "Rebell"),
                     ("pax, pacis f.", ["Frieden"], "Pazifist"), ("tempus, temporis n.", ["Zeit"], "Tempo, temporär"),
                     ("mater, matris f.", ["Mutter"], "maternal, Matrone"), ("terra, terrae f.", ["Erde", "Land"], "Terrarium, Territorium"),
                     ("navis, navis f.", ["Schiff"], "Navigation"), ("vox, vocis f.", ["Stimme"], "Vokal"),
                     ("timere", ["fürchten", "sich fürchten", "Angst haben"], "Timidität (Schüchternheit)"),
                     ("scribere", ["schreiben"], "Skript, Manuskript"), ("currere", ["laufen", "rennen", "eilen"], "Kurier, Kurs"),
                     ("pugnare", ["kämpfen"], "Pugilist (Faustkämpfer)"), ("amare", ["lieben"], "Amateur"),
                     ("magnus, -a, -um", ["groß", "bedeutend"], "Magnum, Magnat"), ("novus, -a, -um", ["neu"], "Novität, Novelle"),
                     ("semper", ["immer"], ""), ("saepe", ["oft"], ""), ("nunc", ["jetzt", "nun"], "")]:
    short(f"Was bedeutet „{lat}“?", des, f"{lat} = {', '.join(des)}." + (f" Davon kommt: {ex}." if ex else ""))
for de, lat, ex in [("Freund", ["amicus"], "amicus, amici m."), ("Vater", ["pater"], "pater, patris m."),
                    ("Weg, Straße", ["via"], "via, viae f."), ("Feind (Kriegsgegner, meist Plural)", ["hostis"], "hostis, hostis m."),
                    ("Herr", ["dominus"], "dominus, domini m."), ("arbeiten", ["laborare"], "laborare, laboro (Labor)"),
                    ("sehen", ["videre"], "videre, video (Video)"), ("gut", ["bonus"], "bonus, bona, bonum (Bonus)")]:
    form(f"Wie heißt „{de}“ auf Lateinisch? (Nominativ Singular bzw. Infinitiv)", lat, f"{ex}.")
match("Ordne die lateinischen Wörter (Stadt und Haus) ihrer Bedeutung zu.", [["villa", "Landhaus"], ["forum", "Marktplatz"], ["templum", "Tempel"],
      ["porta", "Tor"], ["murus", "Mauer"]], "Sachfeld Stadt und Haus.")
match("Ordne die lateinischen Wörter (Krieg und Militär) ihrer Bedeutung zu.", [["miles", "Soldat"], ["dux", "Anführer"], ["gladius", "Schwert"],
      ["castra", "Lager"], ["victoria", "Sieg"]], "Sachfeld Krieg und Militär. castra ist ein Pluralwort: das Lager.")
match("Ordne die kleinen lateinischen Wörter ihrer Bedeutung zu.", [["et", "und"], ["sed", "aber, sondern"], ["quod", "weil"], ["cum", "als, wenn (mit Verb)"],
      ["sed etiam", "sondern auch"]], "Konjunktionen und Subjunktionen verbinden Sätze. cum ist als Präposition „mit“.")
match("Ordne die Fragewörter zu.", [["cur", "warum"], ["ubi", "wo"], ["quis", "wer"], ["quid", "was"], ["quando", "wann"], ["quo", "wohin"]],
      "Fragewörter stehen meist am Satzanfang.")
match("Ordne die Gegensätze zu.", [["magnus", "parvus"], ["bonus", "malus"], ["laetus", "tristis"], ["dies", "nox"], ["pax", "bellum"]],
      "Gegensatzpaare helfen beim Vokabellernen.")
mc("Von welchem lateinischen Wort kommt „Aquarium“?", ["aqua (Wasser)", "aquila (Adler)", "aequus (gleich)", "ager (Acker)"], 0,
   "aqua = Wasser. Ein Aquarium ist ein Wasserbehälter.")
mc("Von welchem lateinischen Wort kommt „Fenster“?", ["fenestra", "ferrum", "femina", "festus"], 0,
   "Fenster ist ein Lehnwort: Die Germanen übernahmen fenestra von den Römern und passten es an.")
mc("Von welchem lateinischen Wort kommt „Mauer“?", ["murus", "mare", "mors", "mos"], 0, "murus = Mauer. Lehnwort aus der Römerzeit.")
mc("Von welchem lateinischen Wort kommt „Wein“?", ["vinum", "venire", "vincere", "ventus"], 0, "vinum = Wein. Die Römer brachten den Weinbau an Rhein und Mosel.")
mc("Was bedeutet „Fremdwort“ im Unterschied zu „Lehnwort“?", ["Ein Fremdwort sieht noch fremd aus (z. B. Video), ein Lehnwort ist eingedeutscht (z. B. Fenster).",
   "Fremdwörter sind immer englisch.", "Lehnwörter sind nur geliehen und werden zurückgegeben.", "Es gibt keinen Unterschied."], 0,
   "Lehnwörter wurden früh übernommen und an das Deutsche angepasst: fenestra → Fenster, murus → Mauer, vinum → Wein.")
mc("Welches deutsche Wort kommt von „scribere“ (schreiben)?", ["Skript", "Skelett", "Spritze", "Skala"], 0, "Skript, Manuskript, Postskriptum.")
mc("Was bedeutet „Multiplikation“ wörtlich?", ["Vervielfältigung (multus = viel)", "Teilung", "Zusammenzählen", "Abziehen"], 0,
   "multus = viel, plicare = falten. Viele Fachbegriffe in Mathe kommen aus dem Lateinischen.")
mc("Was bedeutet das Fachwort „Subjekt“ wörtlich?", ["das Daruntergeworfene / Zugrundeliegende", "das Darübergestellte", "das Weggeworfene",
   "das Ausgesagte"], 0, "sub-icere = darunterwerfen, zugrunde legen. Das Subjekt ist die Grundlage der Aussage.")
mc("Was bedeutet „Prädikat“ wörtlich?", ["das Ausgesagte", "das Vorhergehende", "das Gefundene", "das Gelobte"], 0,
   "praedicare = aussagen, verkünden.")
match("Ordne den Fachbegriffen ihren lateinischen Ursprung zu.", [["Addition", "addere (hinzufügen)"], ["Insekt", "insectum (eingeschnitten)"],
      ["Vokal", "vox (Stimme)"], ["Konsonant", "consonare (mitklingen)"], ["Fraktion", "frangere (brechen)"]],
      "Lateinische Fachbegriffe findet man in Mathe, Biologie, Deutsch und Politik.")
match("Ordne die Wörter der Sprache zu, in der lateinische Wurzeln weiterleben.", [["Familie", "Deutsch (familia)"], ["family", "Englisch"],
      ["famille", "Französisch"], ["familia", "Spanisch"], ["famiglia", "Italienisch"]],
      "Französisch, Italienisch und Spanisch sind romanische Sprachen: Sie haben sich aus dem Lateinischen entwickelt.")
tf("Italienisch, Französisch und Spanisch haben sich aus dem Lateinischen entwickelt.", True,
   "Richtig. Man nennt sie romanische Sprachen (von Roma).")
tf("„Computer“ kommt über das Englische vom lateinischen „computare“ (berechnen).", True, "Richtig. Viele englische Wörter haben lateinische Wurzeln.")
tf("„Bonus“ und „Bon“ haben nichts mit dem Lateinischen zu tun.", False, "Falsch. Beide kommen von bonus (gut).")
tf("„Ubi“ bedeutet „warum“.", False, "Falsch. ubi = wo; warum = cur.")
multi("Welche deutschen Wörter kommen von lateinischen Wörtern?", ["Keller (cellarium)", "Straße (via strata)", "Ziegel (tegula)", "Brot"],
      [0, 1, 2], "Keller, Straße und Ziegel sind Lehnwörter aus der Römerzeit. Brot ist ein germanisches Erbwort.")
multi("Welche Wörter gehören zum Sachfeld „Familie“?", ["pater", "mater", "filius", "gladius"], [0, 1, 2], "gladius = Schwert.")
cloze("Wörter mit gleichem Stamm bilden eine Wortfamilie: amare (lieben), ___ (Freund), amicitia (Freundschaft).", [["amicus"]],
      "am- ist der gemeinsame Stamm.", exact=True)
cloze("Lateinische Substantive lernt man mit ___ Singular und Geschlecht, Verben mit den ___.", [["Genitiv"], ["Stammformen"]],
      "Beispiel: rex, regis m.; mittere, mitto, misi, missum.")
order("Ordne die Wörter nach der Uhrzeit des Tages.", ["mane (früh am Morgen)", "meridie (mittags)", "vesperi (abends)", "nocte (nachts)"],
      "Von meridies kommt das englische a. m./p. m. (ante/post meridiem).")
short("Was bedeutet die Abkürzung „p. m.“ bei Uhrzeiten wörtlich (post meridiem)?", ["nach Mittag", "nachmittags", "nach dem Mittag"],
      "post meridiem = nach Mittag. a. m. = ante meridiem = vor Mittag.")
free("Wähle drei lateinische Wörter und nenne zu jedem ein deutsches oder englisches Wort, das davon abstammt. Erkläre kurz den Zusammenhang.",
     "Beispiel: aqua → Aquarium (Behälter mit Wasser); navis → Navigation (Schiffe lenken); tempus → temporär (zeitweise).",
     ["drei passende Wortpaare", "Bedeutung der lateinischen Wörter richtig", "Zusammenhang erklärt"])

# ================================================================== Rom: Republik, Kaiserzeit, Imperium
topic("geschichte")
mc("Wann wurde Rom der Sage nach gegründet?", ["753 v. Chr.", "509 v. Chr.", "44 v. Chr.", "476 n. Chr."], 0,
   "Merkspruch: „Sieben – fünf – drei, Rom schlüpft aus dem Ei.“")
mc("Wer gründete Rom der Sage nach?", ["Romulus", "Remus", "Aeneas", "Caesar"], 0,
   "Romulus tötete der Sage nach seinen Zwillingsbruder Remus und gab der Stadt seinen Namen.")
mc("Wer war der letzte König Roms?", ["Tarquinius Superbus", "Romulus", "Numa Pompilius", "Augustus"], 0,
   "Nach der Vertreibung des Tarquinius Superbus (der Hochmütige) 509 v. Chr. begann die Republik.")
mc("Wie viele Konsuln standen in der Republik an der Spitze des Staates?", ["zwei", "einer", "drei", "zehn"], 0,
   "Zwei Konsuln, jedes Jahr neu gewählt: So sollte niemand zu viel Macht bekommen (Annuität und Kollegialität).")
mc("Wie lange dauerte das Amt eines Konsuls?", ["ein Jahr", "fünf Jahre", "lebenslang", "sechs Monate"], 0, "Prinzip der Annuität: Ämter galten ein Jahr.")
mc("Welche Aufgabe hatte der Volkstribun?", ["die Plebejer schützen; er konnte Einspruch (Veto) einlegen", "das Heer führen",
   "die Tempel bewachen", "Steuern in den Provinzen eintreiben"], 0, "veto = ich verbiete. Die Volkstribunen waren unverletzlich (sacrosanct).")
mc("Was war der Senat?", ["der Rat erfahrener ehemaliger Amtsträger", "die Leibwache des Kaisers", "das Gericht der Sklaven", "ein Tempel auf dem Forum"], 0,
   "senex = alter Mann. Der Senat beriet die Beamten und hatte großen Einfluss.")
mc("Wofür steht SPQR?", ["Senatus Populusque Romanus", "Sumus Populi Quirites Romani", "Senatus Pro Quinto Rege", "Signum Publicum Quod Romanum"], 0,
   "„Der Senat und das Volk von Rom“ – so bezeichnete sich der römische Staat.")
mc("Wer war Hannibal?", ["ein Feldherr aus Karthago, der mit Elefanten über die Alpen zog", "der erste römische Kaiser",
   "ein griechischer Philosoph", "ein römischer Dichter"], 0, "Im Zweiten Punischen Krieg (218–201 v. Chr.) bedrohte Hannibal Rom.")
mc("Wann wurde Gaius Iulius Caesar ermordet?", ["an den Iden des März 44 v. Chr.", "753 v. Chr.", "79 n. Chr.", "27 v. Chr."], 0,
   "Am 15. März 44 v. Chr. ermordeten Senatoren um Brutus und Cassius Caesar im Senat.")
mc("Wer war der erste römische Kaiser?", ["Augustus", "Caesar", "Nero", "Romulus"], 0,
   "Octavian erhielt 27 v. Chr. den Ehrennamen Augustus. Mit ihm beginnt die Kaiserzeit (Prinzipat).")
mc("Welches Land eroberte Caesar zwischen 58 und 50 v. Chr.?", ["Gallien", "Ägypten", "Britannien", "Germanien bis zur Elbe"], 0,
   "Darüber schrieb er selbst: „De bello Gallico“ (Über den Gallischen Krieg).")
mc("Was geschah 9 n. Chr. in Germanien?", ["Die Römer unter Varus verloren drei Legionen gegen Arminius.", "Caesar eroberte Germanien.",
   "Augustus wurde geboren.", "Rom wurde von Germanen zerstört."], 0,
   "Nach der Varusschlacht gaben die Römer Pläne auf, Germanien bis zur Elbe zu erobern.")
mc("Was war der Limes?", ["eine befestigte Grenze des Römischen Reiches", "ein Fluss in Rom", "eine Straße nach Neapel", "ein Tempel"], 0,
   "Der obergermanisch-raetische Limes ist heute UNESCO-Welterbe.")
mc("Welche Stadt wurde 79 n. Chr. beim Ausbruch des Vesuvs verschüttet?", ["Pompeji", "Ostia", "Karthago", "Athen"], 0,
   "Unter der Asche blieben Häuser, Wandbilder und Alltagsgegenstände erhalten.")
mc("Welcher Fluss fließt durch Rom?", ["Tiber", "Rhein", "Nil", "Po"], 0, "Der Tiber (lat. Tiberis) mündet bei Ostia ins Meer.")
mc("Wie nannten die Römer das Mittelmeer?", ["mare nostrum (unser Meer)", "mare magnum", "mare rubrum", "oceanus"], 0,
   "Zur Kaiserzeit lagen alle Küsten des Mittelmeers im Römischen Reich.")
mc("Welche Stadt in Deutschland war eine römische Gründung (Augusta Treverorum)?", ["Trier", "Berlin", "Erfurt", "Hamburg"], 0,
   "Trier hat noch die Porta Nigra. Auch Köln, Mainz, Augsburg und Regensburg gehen auf die Römer zurück.")
mc("Wer war Marcus Tullius Cicero?", ["ein berühmter Redner, Politiker und Schriftsteller", "ein Gladiator", "ein Kaiser", "ein Gott"], 0,
   "Cicero war 63 v. Chr. Konsul. Seine Reden und Briefe liest man bis heute.")
mc("Wer führte 73 v. Chr. einen großen Sklavenaufstand an?", ["Spartacus", "Hannibal", "Brutus", "Vercingetorix"], 0,
   "Der Gladiator Spartacus besiegte mehrere römische Heere, bevor er 71 v. Chr. fiel.")
mc("Welcher Grieche eroberte ein Reich bis nach Indien?", ["Alexander der Große", "Sokrates", "Homer", "Perikles"], 0,
   "Alexander (356–323 v. Chr.) war König von Makedonien. Die griechische Kultur breitete sich dadurch weit aus.")
match("Ordne die Ereignisse den Jahren zu.", [["753 v. Chr.", "Gründung Roms (Sage)"], ["509 v. Chr.", "Beginn der Republik"],
      ["44 v. Chr.", "Ermordung Caesars"], ["27 v. Chr.", "Augustus wird Princeps"], ["79 n. Chr.", "Ausbruch des Vesuvs"]],
      "Königszeit – Republik – Kaiserzeit.")
match("Ordne die Ämter ihren Aufgaben zu.", [["Konsul", "höchster Beamter, Heerführer"], ["Prätor", "Rechtsprechung"],
      ["Ädil", "Märkte, Straßen, Spiele"], ["Quästor", "Staatskasse"], ["Volkstribun", "Schutz der Plebejer"]],
      "Die Ämterlaufbahn hieß cursus honorum.")
match("Ordne die lateinischen Namen den heutigen Ländern bzw. Regionen zu.", [["Gallia", "Frankreich"], ["Hispania", "Spanien"],
      ["Britannia", "Großbritannien"], ["Aegyptus", "Ägypten"], ["Graecia", "Griechenland"]], "Topografie des Imperium Romanum.")
match("Ordne die Personen zu.", [["Caesar", "eroberte Gallien"], ["Augustus", "erster Kaiser"], ["Hannibal", "Feldherr Karthagos"],
      ["Cicero", "berühmter Redner"], ["Spartacus", "Anführer eines Sklavenaufstands"]], "Zentrale Persönlichkeiten der Antike.")
order("Ordne die Epochen der römischen Geschichte.", ["Königszeit", "Republik", "Kaiserzeit"], "753–509 v. Chr. Könige, dann Republik, ab 27 v. Chr. Kaiser.")
order("Ordne die Ereignisse zeitlich.", ["Gründung Roms", "Vertreibung des letzten Königs", "Kriege gegen Karthago", "Ermordung Caesars",
      "Augustus wird erster Kaiser", "Ausbruch des Vesuvs"], "Von 753 v. Chr. bis 79 n. Chr.")
order("Ordne die Ämter des cursus honorum vom niedrigsten zum höchsten.", ["Quästor", "Ädil", "Prätor", "Konsul"],
      "Man musste die Ämter nacheinander durchlaufen und ein Mindestalter haben.")
tf("In der Republik wurden die Konsuln vom Volk gewählt.", True, "Richtig. In der Volksversammlung wählten die Bürger jedes Jahr zwei Konsuln.")
tf("Frauen durften in Rom wählen und Ämter übernehmen.", False, "Falsch. Frauen hatten kein Wahlrecht und durften keine politischen Ämter bekleiden.")
tf("Ein Diktator wurde in der Republik in Notzeiten für höchstens sechs Monate ernannt.", True,
   "Richtig. Erst Caesar ließ sich zum Diktator auf Lebenszeit machen.")
tf("Karthago lag in Nordafrika.", True, "Richtig, im heutigen Tunesien. Rom zerstörte die Stadt 146 v. Chr.")
tf("Die Patrizier waren die einfachen Bürger, die Plebejer die Adligen.", False,
   "Falsch, umgekehrt: Patrizier waren die alten Adelsfamilien, Plebejer die übrigen freien Bürger.")
tf("Köln war eine römische Stadt.", True, "Richtig. Colonia Claudia Ara Agrippinensium; daher der Name Köln (colonia).")
multi("Welche Städte in Deutschland gehen auf römische Gründungen zurück?", ["Köln", "Trier", "Mainz", "Leipzig"], [0, 1, 2],
      "Leipzig liegt weit außerhalb des Limes und entstand erst im Mittelalter.")
multi("Welche Prinzipien galten für die Ämter der Republik?", ["Annuität (ein Jahr)", "Kollegialität (mindestens zwei)", "Erblichkeit", "Lebenszeit"],
      [0, 1], "Ämter wurden nicht vererbt und waren zeitlich begrenzt.")
cloze("Die Römer nannten ihren Staat „res ___“, die öffentliche Sache.", [["publica"]], "Davon kommt das Wort Republik.", exact=True)
cloze("Augustus hieß vorher ___. Er war der Großneffe und Adoptivsohn Caesars.", [["Octavian", "Octavianus", "Oktavian"]],
      "Der Name Augustus bedeutet „der Erhabene“.")
cloze("Die befestigte Grenze in Germanien hieß ___.", [["Limes"]], "limes = Grenzweg, Grenze.")
short("Welches Land gehörte als Provinz „Germania“ teilweise zum Römischen Reich? Nenne das heutige Land.", ["Deutschland"],
      "Die Provinzen Germania superior und inferior lagen links des Rheins.")
short("Wie hieß der Hafen Roms an der Tibermündung?", ["Ostia"], "ostium = Mündung. Dort kamen Getreide und Waren aus dem ganzen Reich an.")
short("Wie heißt der berühmte Satz, den Caesar nach einem schnellen Sieg geschrieben haben soll (drei Wörter)?", ["veni vidi vici", "veni, vidi, vici"],
      "Ich kam, sah und siegte (47 v. Chr., Sieg bei Zela).")
mc("Auf welchem Hügel stand der wichtigste Tempel Roms (für Iuppiter)?", ["Kapitol", "Palatin", "Aventin", "Vatikan"], 0,
   "Vom Kapitol kommt das Wort Kapitol (z. B. in Washington). Auf dem Palatin wohnten die Kaiser (→ Palast).")
mc("Was bedeutet „Imperium Romanum“?", ["das Römische Reich", "der römische Kaiser", "die Stadt Rom", "das römische Heer"], 0,
   "imperium = Befehlsgewalt, Herrschaft, Reich.")
mc("Was bedeutet „Pax Romana“?", ["die lange Friedenszeit im Römischen Reich ab Augustus", "ein römisches Kriegsschiff",
   "der Friedensvertrag mit Karthago", "ein Tempel des Mars"], 0, "Etwa 200 Jahre lang gab es im Inneren des Reiches kaum Kriege.")
mc("Wie hießen die Kriege zwischen Rom und Karthago?", ["Punische Kriege", "Gallische Kriege", "Bürgerkriege", "Trojanische Kriege"], 0,
   "Poeni = Punier, so nannten die Römer die Karthager.")
tf("Die Via Appia war eine wichtige römische Fernstraße von Rom nach Süditalien.", True,
   "Richtig. Sie wurde 312 v. Chr. begonnen. Römische Straßen verbanden das ganze Reich.")
multi("Welche Gebiete gehörten in der Kaiserzeit zum Römischen Reich?", ["Ägypten", "Gallien", "Hispanien", "Skandinavien"], [0, 1, 2],
      "Skandinavien wurde nie von den Römern erobert.")
free("Erkläre in drei bis vier Sätzen, wie die Römer in der Republik verhindern wollten, dass ein Einzelner zu viel Macht bekommt.",
     "Die wichtigsten Ämter waren auf ein Jahr begrenzt (Annuität) und immer mit mindestens zwei Personen besetzt (Kollegialität), "
     "die sich gegenseitig kontrollieren konnten. Die Volkstribunen konnten Einspruch einlegen. Ein Diktator durfte nur in Notzeiten "
     "und höchstens sechs Monate regieren.",
     ["Annuität", "Kollegialität", "Veto der Volkstribunen oder Begrenzung der Diktatur", "verständliche Erklärung"])

# ================================================================== Alltag, Religion und Mythen
topic("alltag")
match("Ordne die römischen Götter den griechischen zu.", [["Iuppiter", "Zeus"], ["Iuno", "Hera"], ["Minerva", "Athene"], ["Neptunus", "Poseidon"],
      ["Venus", "Aphrodite"], ["Mars", "Ares"]], "Die Römer übernahmen viele griechische Götter und gaben ihnen römische Namen.")
match("Ordne die Götter ihrem Zuständigkeitsbereich zu.", [["Mercurius", "Handel, Bote der Götter"], ["Vulcanus", "Feuer, Schmiede"],
      ["Diana", "Jagd"], ["Ceres", "Getreide, Ackerbau"], ["Vesta", "Herdfeuer"]], "Von Ceres kommt das englische Wort cereal.")
match("Ordne die Teile des römischen Hauses zu.", [["atrium", "Eingangshalle mit Öffnung im Dach"], ["impluvium", "Becken für Regenwasser"],
      ["peristylium", "Säulengarten"], ["culina", "Küche"], ["cubiculum", "Schlafzimmer"]], "Reiche Familien wohnten in einer domus.")
match("Ordne die Kleidungsstücke zu.", [["toga", "Obergewand des römischen Bürgers"], ["tunica", "Untergewand für alle"],
      ["stola", "Kleid der verheirateten Frau"], ["bulla", "Amulett freigeborener Kinder"]], "Die toga durften nur römische Bürger tragen.")
mc("Wo wohnten die meisten armen Römer?", ["in einer insula (Mietshaus)", "in einer villa (Landhaus)", "in einer domus (Stadtvilla)", "im Tempel"], 0,
   "insulae waren mehrstöckige Mietshäuser. Sie waren eng, und es gab oft Brände.")
mc("Wie hieß das Familienoberhaupt?", ["pater familias", "dominus servorum", "consul", "patronus"], 0,
   "Der pater familias hatte große Macht über alle Familienmitglieder und Sklaven.")
mc("Was war ein „libertus“?", ["ein freigelassener Sklave", "ein freier Bauer", "ein Kind", "ein Priester"], 0,
   "liber = frei. Freigelassene blieben ihrem früheren Herrn (Patron) verpflichtet.")
mc("Was war die Aufgabe eines Patrons?", ["seine Klienten schützen und unterstützen", "die Sklaven freilassen", "Gesetze beschließen",
   "das Herdfeuer hüten"], 0, "Die Klienten begrüßten ihn morgens (salutatio) und unterstützten ihn z. B. bei Wahlen.")
mc("Wo fanden in Rom Wagenrennen statt?", ["im Circus Maximus", "im Kolosseum", "in den Thermen", "im Pantheon"], 0,
   "Im Circus Maximus fanden über 150 000 Menschen Platz. Die Fahrer gehörten zu Rennställen (die Grünen, Blauen …).")
mc("Wofür wurde das Kolosseum (Amphitheatrum Flavium) vor allem genutzt?", ["Gladiatorenkämpfe und Tierhetzen", "Wagenrennen", "Theaterstücke",
   "Senatssitzungen"], 0, "Es wurde 80 n. Chr. eingeweiht und bot etwa 50 000 Zuschauern Platz.")
mc("Was waren Thermen?", ["öffentliche Badeanlagen", "Tempel für Iuppiter", "Schulen", "Wasserleitungen"], 0,
   "In den Thermen badete man warm (caldarium), lau (tepidarium) und kalt (frigidarium), traf Freunde und trieb Sport.")
mc("Was ist ein Aquädukt?", ["eine Wasserleitung", "ein Theater", "eine Straße", "ein Hafen"], 0,
   "aqua = Wasser, ducere = führen. Aquädukte brachten frisches Wasser in die Städte.")
mc("Wer unterrichtete die Kinder in der ersten Schule (ludus)?", ["der ludi magister", "der Konsul", "der pater familias im Senat", "eine Vestalin"], 0,
   "Beim ludi magister lernten Kinder ab etwa sieben Jahren Lesen, Schreiben und Rechnen.")
mc("Worauf schrieben römische Schüler meist?", ["auf Wachstafeln mit einem Griffel (stilus)", "auf Papier mit Kugelschreiber",
   "auf Schiefertafeln mit Kreide", "auf Leinwand"], 0, "Mit dem stumpfen Ende des stilus konnte man das Wachs wieder glätten.")
mc("Was waren die Laren?", ["Schutzgötter des Hauses", "Gladiatoren", "römische Münzen", "Wahlbeamte"], 0,
   "Im lararium, einem kleinen Hausaltar, opferte die Familie den Laren und Penaten.")
mc("Welche Aufgabe hatten die Vestalinnen?", ["das heilige Feuer der Vesta hüten", "Kinder unterrichten", "Wagen lenken", "Gesetze schreiben"], 0,
   "Das Feuer im Vestatempel durfte nie ausgehen. Es stand für den Bestand Roms.")
mc("Wer wurde der Sage nach von einer Wölfin gesäugt?", ["Romulus und Remus", "Castor und Pollux", "Daedalus und Ikarus", "Aeneas und Ascanius"], 0,
   "Die Zwillinge wurden am Tiber ausgesetzt, eine Wölfin fand und nährte sie.")
mc("Woher kam Aeneas, der Stammvater der Römer?", ["aus Troja", "aus Athen", "aus Karthago", "aus Sparta"], 0,
   "Aeneas floh aus dem brennenden Troja nach Italien. Der Dichter Vergil erzählt das in der Aeneis.")
mc("Womit eroberten die Griechen Troja?", ["mit einem hölzernen Pferd", "mit Elefanten", "mit einer Brücke", "mit einem Tunnel"], 0,
   "Im Bauch des Pferdes versteckten sich Krieger. Die List stammte von Odysseus (lat. Ulixes).")
mc("Warum stürzte Ikarus ab?", ["Er flog zu nah an die Sonne, und das Wachs seiner Flügel schmolz.", "Ein Sturm zerbrach seine Flügel.",
   "Iuppiter traf ihn mit einem Blitz.", "Er schlief beim Fliegen ein."], 0,
   "Sein Vater Daedalus hatte ihn gewarnt. Der Mythos warnt vor Übermut.")
mc("Was durfte Orpheus beim Aufstieg aus der Unterwelt nicht tun?", ["sich nach Eurydike umsehen", "singen", "sprechen", "essen"], 0,
   "Er drehte sich doch um, und Eurydike musste in die Unterwelt zurück.")
mc("Wie viele Aufgaben (Arbeiten) musste Herkules erfüllen?", ["zwölf", "sieben", "drei", "zehn"], 0,
   "Darunter der Kampf mit dem Nemeischen Löwen und der Hydra.")
mc("Wie heißt der griechische Held, der zehn Jahre lang nach Hause irrte (lat. Ulixes)?", ["Odysseus", "Achilles", "Herkules", "Perseus"], 0,
   "Davon kommt das Wort Odyssee für eine lange Irrfahrt.")
tf("Bei den Römern lagen reiche Leute beim Essen auf Speisesofas.", True, "Richtig. Das Speisezimmer hieß triclinium (drei Liegen).")
tf("Die Hauptmahlzeit der Römer war die cena am Nachmittag oder Abend.", True, "Richtig. Frühstück (ientaculum) und Mittagessen (prandium) waren klein.")
tf("Sklaven hatten in Rom dieselben Rechte wie Bürger.", False, "Falsch. Sklaven galten rechtlich als Besitz. Sie konnten aber freigelassen werden.")
tf("Gladiatoren waren immer Freiwillige.", False, "Falsch. Die meisten waren Sklaven, Kriegsgefangene oder Verurteilte; nur wenige meldeten sich freiwillig.")
tf("Der Monat Juli ist nach Gaius Iulius Caesar benannt.", True, "Richtig. Der August ist nach Kaiser Augustus benannt.")
tf("Der Monat März ist nach dem Kriegsgott Mars benannt.", True, "Richtig. Mit dem März begann ursprünglich das römische Jahr.")
multi("Welche Wochentage oder Monate erinnern an römische Götter?", ["März (Mars)", "Juni (Iuno)", "Januar (Ianus)", "Dezember"], [0, 1, 2],
      "December kommt von decem (zehn): Er war im alten römischen Kalender der zehnte Monat.")
multi("Welche Bauwerke gab es in einer römischen Stadt?", ["Forum", "Thermen", "Amphitheater", "Burg mit Zugbrücke"], [0, 1, 2],
      "Burgen mit Zugbrücke gehören ins Mittelalter.")
cloze("Der Hausaltar für die Schutzgötter hieß ___.", [["lararium", "Lararium"]], "Dort standen kleine Figuren der Laren.")
cloze("Der Göttervater der Römer hieß ___, seine Frau ___.", [["Iuppiter", "Jupiter"], ["Iuno", "Juno"]], "Griechisch: Zeus und Hera.")
cloze("Die öffentlichen Badeanlagen mit caldarium (Warmbad) und frigidarium (Kaltbad) hießen ___.",
      [["Thermen", "thermae"]], "Die Thermen waren ein Treffpunkt für alle Schichten.")
order("Ordne die Räume, durch die man in einer domus vom Eingang nach hinten geht.", ["fauces (Eingang)", "atrium", "tablinum (Arbeitszimmer)",
      "peristylium (Garten)"], "Das atrium war der Mittelpunkt des Hauses.")
order("Ordne die Mahlzeiten des Tages.", ["ientaculum (Frühstück)", "prandium (Mittagessen)", "cena (Hauptmahlzeit)"],
      "Die cena begann am Nachmittag und konnte lange dauern.")
order("Ordne die Ereignisse im Mythos von Daedalus und Ikarus.", ["Daedalus und Ikarus sind auf Kreta gefangen.",
      "Daedalus baut Flügel aus Federn und Wachs.", "Beide fliegen los.", "Ikarus fliegt zu hoch, das Wachs schmilzt.", "Ikarus stürzt ins Meer."],
      "Der Mythos steht u. a. bei dem Dichter Ovid in den Metamorphosen.")
short("Wie hieß das Untergewand, das Römer und Römerinnen trugen?", ["Tunika", "tunica"], "Die tunica war ein knielanges Hemd aus Wolle oder Leinen.")
short("Wie hieß der griechische Gott, den die Römer Mercurius nannten?", ["Hermes"], "Hermes/Mercurius: Götterbote mit Flügelschuhen.")
mc("Wie heißt der Kriegsgott der Römer?", ["Mars", "Neptunus", "Apollo", "Vulcanus"], 0, "Mars galt auch als Vater von Romulus und Remus.")
mc("Wie hieß der Marktplatz und Mittelpunkt einer römischen Stadt?", ["Forum", "Circus", "Atrium", "Limes"], 0,
   "Auf dem Forum standen Tempel, Basiliken (Markt- und Gerichtshallen) und die Rednerbühne.")
mc("Was bedeutet der Gruß „Ave!“?", ["Sei gegrüßt!", "Leb wohl!", "Hilfe!", "Danke!"], 0, "Ave! oder Salve! sagte man zur Begrüßung.")
mc("Welcher Gott hat zwei Gesichter und gab dem Januar seinen Namen?", ["Ianus", "Iuppiter", "Apollo", "Saturnus"], 0,
   "Ianus war der Gott der Türen und Anfänge. Ein Gesicht schaut nach vorne, eins nach hinten.")
tf("Die Römer verehrten viele Götter (Polytheismus).", True, "Richtig. Neben den großen Göttern gab es Haus- und Ortsgötter.")
tf("Ein „augur“ deutete den Willen der Götter, z. B. aus dem Vogelflug.", True, "Richtig. Ohne günstige Vorzeichen begann man nichts Wichtiges.")
match("Ordne die Mythenfiguren zu.", [["Daedalus", "baute Flügel aus Wachs und Federn"], ["Orpheus", "Sänger, der in die Unterwelt stieg"],
      ["Herkules", "Held mit zwölf Arbeiten"], ["Aeneas", "floh aus Troja nach Italien"]], "Diese Mythen erzählen u. a. Ovid und Vergil.")
multi("Womit spielten römische Kinder?", ["Nüsse", "Puppen", "Reifen", "Videospiele"], [0, 1, 2], "Videospiele gibt es erst seit dem 20. Jahrhundert.")
short("Wie hieß das Landhaus reicher Römer auf dem Land (ein Wort)?", ["villa", "Villa"], "villa rustica = Landgut. Davon kommt das Wort Villa.")
free("Vergleiche den Alltag eines römischen Kindes mit deinem eigenen Alltag. Nenne zwei Gemeinsamkeiten und zwei Unterschiede.",
     "Gemeinsamkeiten: Kinder lernten Lesen, Schreiben und Rechnen; sie spielten mit Bällen, Nüssen oder Puppen. Unterschiede: "
     "Nur wohlhabende Kinder gingen zur Schule; man schrieb auf Wachstafeln; viele Kinder mussten früh arbeiten; Mädchen heirateten sehr jung.",
     ["zwei Gemeinsamkeiten", "zwei Unterschiede", "Wissen über römischen Alltag", "verständlich formuliert"])


# ================================================================== Klasse 9/10 (ab 0.1.50)
# Lehrplan Abschnitt 2.3/2.4: Deponentien und Semideponentien, nd-Formen, Komparation, verba anomala,
# ablativus absolutus, Konjunktiv (Formen und Funktionen), Partizip und Infinitiv Futur, Übergangs- und
# Originallektüre mit Rhetorik und Metrik, Kultur (griechische und etruskische Wurzeln, Christentum).

def vtask(lex, de, label, ans, explain, hint=""):
    form(f"Bilde von „{lex}“ ({de}) {label}.", [ans], explain, hint)


topic("konjunktiv")
KONJ = [  # Infinitiv, Deutsch, Konj. Präsens (6), Konj. Imperfekt (6), Perfektstamm
    ("laudare", "loben", "laudem laudes laudet laudemus laudetis laudent", "lauda", "laudav"),
    ("monere", "mahnen", "moneam moneas moneat moneamus moneatis moneant", "mone", "monu"),
    ("regere", "lenken", "regam regas regat regamus regatis regant", "rege", "rex"),
    ("audire", "hören", "audiam audias audiat audiamus audiatis audiant", "audi", "audiv"),
    ("esse", "sein", "sim sis sit simus sitis sint", "es", "fu"),
]
END_IMPF = ["rem", "res", "ret", "remus", "retis", "rent"]
END_PF = ["erim", "eris", "erit", "erimus", "eritis", "erint"]
END_PQ = ["issem", "isses", "isset", "issemus", "issetis", "issent"]
for i, (inf, de, praes, istem, pstem) in enumerate(KONJ):
    pr = praes.split()
    impf = [("es" if inf == "esse" else istem) + ("sem sses sset ssemus ssetis ssent".split()[k] if inf == "esse" else END_IMPF[k])
            for k in range(6)]
    p1, p2 = i % 6, (i + 3) % 6
    vtask(inf, de, f"die {PERS[p1]} Konjunktiv Präsens", pr[p1],
          f"Konjunktiv Präsens von {inf}: {', '.join(pr)}.",
          "a-Konjugation: -e-; sonst meist -a-" if inf != "esse" else "esse: sim, sis, sit …")
    vtask(inf, de, f"die {PERS[p2]} Konjunktiv Imperfekt", impf[p2],
          f"Konjunktiv Imperfekt = Infinitiv Präsens + Personalendung: {', '.join(impf)}.", "Infinitiv + -m, -s, -t …")
    p3 = (i + 2) % 6
    vtask(inf, de, f"die {PERS[p3]} Konjunktiv Perfekt", pstem + END_PF[p3],
          f"Konjunktiv Perfekt = Perfektstamm {pstem}- + -erim, -eris, -erit, -erimus, -eritis, -erint.", "Perfektstamm + -erim …")
    p4 = (i + 4) % 6
    vtask(inf, de, f"die {PERS[p4]} Konjunktiv Plusquamperfekt", pstem + END_PQ[p4],
          f"Konjunktiv Plusquamperfekt = Perfektstamm {pstem}- + -issem, -isses, -isset, -issemus, -issetis, -issent.",
          "Perfektstamm + -issem …")
mc("Welche Form ist Konjunktiv Präsens von „vocare“?", ["vocet", "vocat", "vocabit", "vocavit"], 0,
   "In der a-Konjugation zeigt -e- den Konjunktiv Präsens an: vocem, voces, vocet.", "a-Konjugation: -e- statt -a-")
mc("Welche Form ist Konjunktiv Präsens von „mittere“?", ["mittat", "mittit", "mittet", "misit"], 0,
   "Konsonantische Konjugation: Konjunktiv Präsens mit -a-: mittam, mittas, mittat. „mittet“ ist Futur.", "Achtung: -e- ist hier Futur")
mc("Woran erkennt man den Konjunktiv Imperfekt?", ["Infinitiv Präsens + Personalendung", "Perfektstamm + -issem",
                                                   "Präsensstamm + -ba-", "Präsensstamm + -e- oder -a-"], 0,
   "Beispiel: laudare + -t = laudaret. -issem gehört zum Plusquamperfekt, -ba- zum Indikativ Imperfekt.", "laudare-t")
match("Ordne die Form ihrem Modus und Tempus zu.", [["laudet", "Konjunktiv Präsens"], ["laudaret", "Konjunktiv Imperfekt"],
                                                     ["laudaverit", "Konjunktiv Perfekt"], ["laudavisset", "Konjunktiv Plusquamperfekt"]],
      "Präsens: -e-; Imperfekt: Infinitiv + Endung; Perfekt: -eri-; Plusquamperfekt: -isse-.", "Kennzeichen -e-, -re-, -eri-, -isse-")
mc("„Utinam pater veniat!“ Wie übersetzt man den Konjunktiv hier?", ["Hoffentlich kommt der Vater!", "Der Vater kam.",
                                                                     "Der Vater wird kommen.", "Komm, Vater!"], 0,
   "utinam + Konjunktiv Präsens = erfüllbarer Wunsch (Optativ): „Hoffentlich …“ oder „Möge …“.", "utinam = wenn doch")
mc("„Utinam pater adesset!“ Was drückt der Satz aus?", ["einen unerfüllbaren Wunsch in der Gegenwart", "einen erfüllbaren Wunsch",
                                                        "einen Befehl", "eine Tatsache in der Vergangenheit"], 0,
   "utinam + Konjunktiv Imperfekt = unerfüllbarer Wunsch der Gegenwart: „Wenn doch der Vater da wäre!“", "Imperfekt = irreal Gegenwart")
mc("„Si me audires, felix esses.“ Wie lautet die beste Übersetzung?", ["Wenn du auf mich hörtest, wärst du glücklich.",
                                                                     "Wenn du auf mich hörst, bist du glücklich.",
                                                                     "Wenn du auf mich gehört hättest, wärst du glücklich gewesen.",
                                                                     "Du hörst mich, weil du glücklich bist."], 0,
   "si + Konjunktiv Imperfekt = Irrealis der Gegenwart: „Wenn …, würde/wäre …“.", "Imperfekt → Gegenwart, irreal")
mc("„Si me audivisses, felix fuisses.“ Welche Art von Bedingungssatz ist das?", ["Irrealis der Vergangenheit", "Irrealis der Gegenwart",
                                                                                 "Realis", "Potentialis"], 0,
   "Konjunktiv Plusquamperfekt im si-Satz = Irrealis der Vergangenheit: „Wenn du gehört hättest, wärst du glücklich gewesen.“",
   "Plusquamperfekt → Vergangenheit")
mc("„Laboremus!“ Wie übersetzt man diesen Hauptsatz?", ["Lasst uns arbeiten!", "Wir arbeiteten.", "Wir haben gearbeitet.",
                                                        "Wir werden gearbeitet."], 0,
   "Konjunktiv Präsens in der 1. Person Plural = Aufforderung (Hortativ): „Lasst uns …!“", "Hortativ")
mc("„Ne desperaveris!“ Was bedeutet der Satz?", ["Verzweifle nicht!", "Du hast nicht verzweifelt.", "Damit du nicht verzweifelst.",
                                                 "Du wirst verzweifeln."], 0,
   "ne + Konjunktiv Perfekt (2. Person) = verneinter Befehl (Prohibitiv).", "Prohibitiv")
mc("„Magister imperat, ut discipuli taceant.“ Was bedeutet „ut“ hier?", ["dass", "wie", "als", "obwohl"], 0,
   "Nach Verben des Befehlens leitet ut + Konjunktiv einen Begehrsatz ein: „…, dass die Schüler schweigen.“", "Begehrsatz")
mc("„Laborat, ut pecuniam paret.“ Welche Funktion hat der ut-Satz?", ["Zweck (final): damit", "Folge (konsekutiv): sodass",
                                                                      "Zeit: als", "Vergleich: wie"], 0,
   "ut + Konjunktiv nach einem Handlungsverb ohne Vorankündigung = Finalsatz: „Er arbeitet, um Geld zu beschaffen / damit er …“.",
   "Wozu arbeitet er?")
mc("„Tam fortis erat, ut nemo eum vinceret.“ Welche Funktion hat der ut-Satz?", ["Folge (konsekutiv)", "Zweck (final)",
                                                                                  "Bedingung", "Einräumung"], 0,
   "Vorankündigung tam (so) + ut + Konjunktiv = Konsekutivsatz: „…, dass/sodass ihn niemand besiegte.“", "tam … ut")
mc("„Cum Caesar venisset, hostes fugerunt.“ Wie übersetzt man „cum“ mit Konjunktiv Plusquamperfekt?", ["als / nachdem", "weil nie",
                                                                                                         "obwohl nie", "wie"], 0,
   "cum historicum: cum + Konjunktiv Plusquamperfekt = vorzeitig: „Als/Nachdem Caesar gekommen war, flohen die Feinde.“",
   "cum historicum")
mc("„Cum aegrotus esset, domi mansit.“ Welche Sinnrichtung passt am besten?", ["kausal: da/weil", "temporal: sobald",
                                                                              "final: damit", "konzessiv: obwohl"], 0,
   "cum causale: „Da er krank war, blieb er zu Hause.“ Der Zusammenhang entscheidet über die Sinnrichtung.", "Warum blieb er zu Hause?")
mc("„Rogo, quid facias.“ Warum steht „facias“ im Konjunktiv?", ["Es ist eine indirekte Frage.", "Es ist ein Wunsch.",
                                                               "Es ist ein Befehl.", "Es ist ein Irrealis."], 0,
   "Indirekte Fragesätze stehen im Lateinischen immer im Konjunktiv: „Ich frage, was du tust.“", "abhängige Frage")
mc("„Timeo, ne veniat.“ Was bedeutet der Satz?", ["Ich fürchte, dass er kommt.", "Ich fürchte, dass er nicht kommt.",
                                                  "Ich fürchte ihn nicht.", "Er kommt nicht, weil ich mich fürchte."], 0,
   "Nach Verben des Fürchtens heißt ne „dass“: timeo, ne = ich fürchte, dass.", "ne nach timere")
tf("Im Lateinischen steht die indirekte Frage im Indikativ.", False,
   "Falsch. Indirekte Fragen stehen im Konjunktiv, z. B. nescio, ubi sit (ich weiß nicht, wo er ist).", "abhängige Frage")
tf("„laudet“ kann Konjunktiv Präsens sein, „regat“ ebenfalls.", True,
   "Richtig. a-Konjugation: -e- (laudet), konsonantische Konjugation: -a- (regat).", "Kennvokale")
cloze("Konjunktiv Imperfekt von esse: ___ (ich wäre), ___ (wir wären).", [["essem"], ["essemus"]],
      "esse: essem, esses, esset, essemus, essetis, essent.", "Infinitiv esse + -m", exact=True)
order("Bringe die Personen des Konjunktiv Präsens von „monere“ in die richtige Reihenfolge (ich … sie).",
      ["moneam", "moneas", "moneat", "moneamus", "moneatis", "moneant"],
      "e-Konjugation: Präsensstamm mone- + -a- + Personalendung.", "-am, -as, -at …")
match("Ordne die Konjunktion ihrer Bedeutung zu.", [["ut (mit Konj.)", "damit / dass / sodass"], ["ne (mit Konj.)", "damit nicht / dass nicht"],
                                                    ["cum (mit Konj.)", "als / da / obwohl"], ["utinam", "wenn doch"]],
      "Diese Wörter leiten typischerweise Sätze mit Konjunktiv ein.", "Konjunktiv-Signalwörter")
short("Übersetze: „Nescio, ubi Marcus sit.“", ["Ich weiß nicht, wo Marcus ist", "ich weiß nicht wo Marcus ist", "Ich weiß nicht, wo Marcus sei"],
      "Indirekte Frage: Im Deutschen meist mit Indikativ übersetzt.", "nescire = nicht wissen")
mc("Welche Form ist KEIN Konjunktiv?", ["amabat", "amet", "amaret", "amavisset"], 0,
   "amabat ist Indikativ Imperfekt (-ba-). Die anderen sind Konjunktiv Präsens, Imperfekt und Plusquamperfekt.", "-ba- ist Indikativ")
mc("Welche Zeitstufe hat „cum + Konjunktiv Imperfekt“ im Verhältnis zum Hauptsatz (Vergangenheit)?", ["gleichzeitig", "vorzeitig",
                                                                                                       "nachzeitig", "zeitlos"], 0,
   "Consecutio temporum: Konjunktiv Imperfekt = gleichzeitig, Konjunktiv Plusquamperfekt = vorzeitig zur Vergangenheit.", "consecutio temporum")
free("Erkläre an einem selbst gewählten lateinischen Beispielsatz, wie sich ein Finalsatz von einem Konsekutivsatz unterscheidet.",
     "Finalsatz (Zweck): Venit, ut amicum videat – Er kommt, um den Freund zu sehen. Konsekutivsatz (Folge) mit Vorankündigung: "
     "Tam celeriter cucurrit, ut omnes vinceret – Er lief so schnell, dass er alle besiegte. Verneinung: final ne, konsekutiv ut non.",
     ["Beispiel für beide Satzarten", "Zweck vs. Folge erklärt", "Signalwörter (tam, ita) oder Verneinung genannt", "richtige Übersetzung"])

mc("„Si tacuisses, philosophus mansisses.“ Welcher Bedingungssatz liegt vor?", ["Irrealis der Vergangenheit", "Realis", "Irrealis der Gegenwart", "Finalsatz"], 0,
   "Konjunktiv Plusquamperfekt: „Wenn du geschwiegen hättest, wärst du ein Philosoph geblieben.“ (nach Boethius)", "Plusquamperfekt")
form("Bilde die 3. Person Plural Konjunktiv Präsens von „esse“.", ["sint"], "esse: sim, sis, sit, simus, sitis, sint.", "sim, sis …")

topic("deponentien")
DEP = [  # Lexikonform, Deutsch, 3. Sg. Präs., 3. Pl. Präs., Infinitiv, Perfekt 3. Sg. m.
    ("hortari, hortor", "ermahnen", "hortatur", "hortantur", "hortari", "hortatus est"),
    ("conari, conor", "versuchen", "conatur", "conantur", "conari", "conatus est"),
    ("vereri, vereor", "fürchten", "veretur", "verentur", "vereri", "veritus est"),
    ("loqui, loquor", "sprechen", "loquitur", "loquuntur", "loqui", "locutus est"),
    ("sequi, sequor", "folgen", "sequitur", "sequuntur", "sequi", "secutus est"),
    ("proficisci, proficiscor", "aufbrechen", "proficiscitur", "proficiscuntur", "proficisci", "profectus est"),
    ("pati, patior", "erleiden, zulassen", "patitur", "patiuntur", "pati", "passus est"),
    ("mentiri, mentior", "lügen", "mentitur", "mentiuntur", "mentiri", "mentitus est"),
]
for lex, de, s3, p3, inf, pf in DEP:
    form(f"Deponens „{lex}“ ({de}): Bilde die 3. Person Singular Präsens.", [s3],
         f"Deponentien haben passive Formen, aber aktive Bedeutung: {s3} = er/sie spricht aktiv übersetzt ({de}).", "passive Endung -tur")
    form(f"Deponens „{lex}“ ({de}): Bilde die 3. Person Plural Präsens.", [p3],
         f"Passive Endung -ntur: {p3}. Übersetzung aktiv: sie {de.split(',')[0]}.", "-ntur")
    short(f"Übersetze das Deponens „{pf}“ (von {lex.split(',')[0]}, {de.split(',')[0]}).",
          {"hortatus est": ["er hat ermahnt", "er ermahnte"], "conatus est": ["er hat versucht", "er versuchte"],
           "veritus est": ["er hat gefürchtet", "er fürchtete"], "locutus est": ["er hat gesprochen", "er sprach"],
           "secutus est": ["er ist gefolgt", "er folgte"], "profectus est": ["er ist aufgebrochen", "er brach auf"],
           "passus est": ["er hat erlitten", "er erlitt", "er hat zugelassen", "er ließ zu"],
           "mentitus est": ["er hat gelogen", "er log"]}[pf],
          "Perfekt der Deponentien: PPP + esse, aber aktive Bedeutung.", "aktiv übersetzen!")
mc("Was ist ein Deponens?", ["ein Verb mit passiven Formen und aktiver Bedeutung", "ein Verb ohne Perfekt",
                             "ein Verb, das nur im Passiv übersetzt wird", "ein unregelmäßiges Substantiv"], 0,
   "deponere = ablegen: Das Verb hat seine aktiven Formen „abgelegt“, bedeutet aber aktiv. Beispiel: loquitur = er spricht.", "Formen vs. Bedeutung")
mc("Wie übersetzt man „Marcus amicum hortatur“?", ["Marcus ermahnt den Freund.", "Marcus wird vom Freund ermahnt.",
                                                   "Der Freund ermahnt Marcus.", "Marcus wurde ermahnt."], 0,
   "hortari ist Deponens: passive Form, aktive Bedeutung.", "Deponens = aktiv übersetzen")
mc("Was ist ein Semideponens?", ["ein Verb, das nur im Perfektstamm passive Formen mit aktiver Bedeutung hat",
                                 "ein Verb, das nur im Präsens passiv ist", "ein halbes Substantiv", "ein Verb ohne Infinitiv"], 0,
   "Beispiele: audere, audeo, ausus sum (wagen); gaudere, gaudeo, gavisus sum (sich freuen); confidere, confisus sum (vertrauen).",
   "semi = halb")
match("Ordne das Semideponens seiner Bedeutung zu.", [["audere, ausus sum", "wagen"], ["gaudere, gavisus sum", "sich freuen"],
                                                       ["confidere, confisus sum", "vertrauen"], ["solere, solitus sum", "gewohnt sein, pflegen"]],
      "Im Präsensstamm aktiv, im Perfektstamm passive Formen – Bedeutung immer aktiv.", "Semideponentien")
mc("Wie übersetzt man „gavisus est“?", ["er hat sich gefreut", "er wurde gefreut", "er wird sich freuen", "er freut sich"], 0,
   "gaudere ist Semideponens: Perfekt gavisus est = er hat sich gefreut.", "Perfekt, aktiv")
mc("Welche Form ist ein Partizip Perfekt eines Deponens mit aktiver Bedeutung?", ["locutus (der gesprochen hat)", "laudatus (gelobt)",
                                                                                   "missus (geschickt)", "captus (gefangen)"], 0,
   "PPP von Deponentien ist aktiv und vorzeitig: locutus = nachdem er gesprochen hatte.", "Deponens!")
tf("„sequitur“ heißt „er wird verfolgt“.", False,
   "Falsch. sequi ist Deponens: sequitur = er folgt.", "Deponens")
tf("Der Infinitiv Präsens von „loqui“ endet auf -i, weil es ein Deponens der konsonantischen Konjugation ist.", True,
   "Richtig. Konsonantische Deponentien haben den Infinitiv auf -i (loqui, sequi), die anderen auf -ri (hortari, vereri, mentiri).", "-i oder -ri")
cloze("Ergänze die Übersetzung: „Milites duci secuti sunt.“ = Die Soldaten ___ dem Anführer ___.", [["sind"], ["gefolgt"]],
      "secuti sunt ist Perfekt des Deponens sequi: sie sind gefolgt.", "Perfekt, aktiv")
short("Übersetze: „Caesar cum militibus profectus est.“", ["Caesar ist mit den Soldaten aufgebrochen", "Caesar brach mit den Soldaten auf"],
      "proficisci = aufbrechen (Deponens). Perfekt: profectus est.", "proficisci = aufbrechen")
mc("Welches Verb ist KEIN Deponens?", ["laudare", "hortari", "loqui", "vereri"], 0,
   "laudare (loben) hat aktive Formen. Die anderen haben passive Formen mit aktiver Bedeutung.", "Infinitiv auf -ri/-i?")
match("Ordne die Deponens-Form ihrer Übersetzung zu.", [["loquimur", "wir sprechen"], ["sequebantur", "sie folgten"],
                                                         ["hortabor", "ich werde ermahnen"], ["conatus sum", "ich habe versucht"]],
      "Passive Endungen, aktive Bedeutung: -mur (wir), -ntur (sie), -bor (Futur ich), PPP + sum (Perfekt).", "Endungen beachten")
mc("„Hostes urbem aggressi sunt.“ Was bedeutet „aggredi“?", ["angreifen", "verlassen", "bauen", "loben"], 0,
   "aggredi, aggredior, aggressus sum = angreifen (Deponens).", "ad-gredi: herangehen")
mc("„Mortem non veremur.“ Wie übersetzt man das?", ["Wir fürchten den Tod nicht.", "Wir werden vom Tod nicht gefürchtet.",
                                                      "Der Tod fürchtet uns nicht.", "Wir fürchteten den Tod nicht."], 0,
   "vereri = fürchten (Deponens), veremur = wir fürchten.", "-mur = wir")
mc("„Utor libro.“ In welchem Kasus steht das Objekt bei „uti“ (benutzen)?", ["Ablativ", "Akkusativ", "Dativ", "Genitiv"], 0,
   "uti, frui, fungi, potiri, vesci stehen mit Ablativ: libro uti = ein Buch benutzen.", "Merkvers: utor, fruor …")
order("Bringe die Stammformen von „loqui“ in die richtige Reihenfolge.", ["loquor", "loqui", "locutus sum"],
      "1. Person Präsens, Infinitiv, Perfekt.", "Präsens – Infinitiv – Perfekt")
free("Erkläre einer Mitschülerin, warum „hortatus“ nicht „ermahnt worden“ heißt, und gib eine richtige Übersetzung von „Pater filium hortatus discessit.“",
     "hortari ist ein Deponens: passive Formen, aktive Bedeutung. Das Partizip hortatus ist deshalb aktiv und vorzeitig: "
     "„Nachdem der Vater den Sohn ermahnt hatte, ging er weg.“ / „Der Vater ermahnte den Sohn und ging weg.“",
     ["Deponens erklärt", "PPP aktiv und vorzeitig", "korrekte Übersetzung", "verständlich"])

for q, a, ex in [("Übersetze: „Pueri magistrum imitantur.“", ["Die Jungen ahmen den Lehrer nach", "Die Kinder ahmen den Lehrer nach"], "imitari = nachahmen (Deponens)."),
                 ("Übersetze: „Nemo nascitur sapiens.“", ["Niemand wird weise geboren", "Keiner wird weise geboren"], "nasci = geboren werden (Deponens mit deutschem Passiv)."),
                 ("Übersetze: „Multa experti sumus.“", ["Wir haben vieles erfahren", "Wir haben viel erfahren", "Wir erfuhren vieles"], "experiri = erfahren, versuchen; Perfekt experti sumus.")]:
    short(q, a, ex, "Deponens: aktiv übersetzen")
mc("Welche Form gehört NICHT zu „loqui“?", ["locavit", "loquitur", "locuti sunt", "loquens"], 0,
   "locavit gehört zu locare (stellen). loqui bildet loquitur, locuti sunt, loquens.", "Stammformen")
mc("Welche Bedeutung hat „mori“?", ["sterben", "bleiben", "warten", "spielen"], 0, "mori, morior, mortuus sum = sterben (Deponens).", "mortuus")
mc("Welche Bedeutung hat „oriri“?", ["sich erheben, entstehen", "beten", "reden", "fliehen"], 0,
   "oriri, orior, ortus sum = sich erheben, entstehen; sol oriens = die aufgehende Sonne (Orient).", "Orient")
tf("Deponentien haben ein aktives Partizip Präsens, z. B. „loquens“ (sprechend).", True,
   "Richtig. PPA, PFA, Gerundium und Gerundivum werden mit aktiven Formen gebildet.", "loquens")

topic("ablativus")
mc("Woraus besteht ein ablativus absolutus?", ["Substantiv/Pronomen im Ablativ + Partizip im Ablativ", "Akkusativ + Infinitiv",
                                               "Nominativ + Partizip im Nominativ", "Dativ + Gerundium"], 0,
   "Beispiel: urbe capta = nachdem die Stadt erobert worden war. Der Ausdruck ist grammatisch vom Satz „losgelöst“ (absolutus).", "Ablativ + Partizip")
AA = [
    ("Urbe capta milites praedam fecerunt.", ["Nachdem die Stadt erobert worden war, machten die Soldaten Beute",
                                              "Nach der Eroberung der Stadt machten die Soldaten Beute"],
     "urbe capta: PPP = vorzeitig, passiv."),
    ("Sole oriente pueri surrexerunt.", ["Während die Sonne aufging, standen die Jungen auf", "Bei Sonnenaufgang standen die Jungen auf",
                                         "Als die Sonne aufging, standen die Jungen auf"], "sole oriente: PPA = gleichzeitig."),
    ("Hostibus victis Caesar Romam rediit.", ["Nachdem die Feinde besiegt worden waren, kehrte Caesar nach Rom zurück",
                                             "Nach dem Sieg über die Feinde kehrte Caesar nach Rom zurück"], "hostibus victis: PPP = vorzeitig."),
    ("Cicerone consule coniuratio patefacta est.", ["Unter dem Konsulat Ciceros wurde die Verschwörung aufgedeckt",
                                                    "Als Cicero Konsul war, wurde die Verschwörung aufgedeckt"],
     "Nominaler ablativus absolutus: Substantiv + Substantiv, das Partizip „seiend“ fehlt."),
    ("Signo dato milites impetum fecerunt.", ["Nachdem das Zeichen gegeben worden war, griffen die Soldaten an",
                                              "Auf das Zeichen hin griffen die Soldaten an"], "signo dato: PPP = vorzeitig."),
    ("Me invito frater abiit.", ["Gegen meinen Willen ging der Bruder weg", "Obwohl ich nicht wollte, ging der Bruder weg"],
     "Nominaler ablativus absolutus: me invito = gegen meinen Willen."),
]
for s, ans, ex in AA:
    short(f"Übersetze: „{s}“", ans, f"{ex} Man kann mit Nebensatz oder mit Präpositionalausdruck übersetzen.", "Ablativ + Partizip suchen")
for s, sol, wrong in [("Urbe capta", "vorzeitig", "gleichzeitig"), ("Sole oriente", "gleichzeitig", "vorzeitig"),
                      ("Duce adveniente", "gleichzeitig", "vorzeitig"), ("Litteris acceptis", "vorzeitig", "gleichzeitig")]:
    mc(f"Welches Zeitverhältnis drückt „{s}“ aus?", [sol, wrong, "nachzeitig"], 0,
       "PPA (-ns, -ntis) = gleichzeitig, PPP (-tus, -sus) = vorzeitig.", "Partizip bestimmen")
mc("Welche Sinnrichtung passt zu „Hostibus appropinquantibus cives fugerunt“?", ["temporal oder kausal: als/weil die Feinde sich näherten",
                                                                                  "konzessiv: obwohl die Feinde sich näherten",
                                                                                  "final: damit sich die Feinde näherten",
                                                                                  "konditional: falls die Feinde …"], 0,
   "Der Zusammenhang entscheidet: Die Bürger fliehen, weil/als die Feinde näherkommen.", "Warum fliehen sie?")
mc("„Multis hominibus adiuvantibus opus perfectum non est.“ Welche Sinnrichtung passt?", ["konzessiv: obwohl", "kausal: weil",
                                                                                           "temporal: nachdem", "final: damit"], 0,
   "Obwohl viele halfen, wurde das Werk nicht fertig – das „non“ zeigt den Gegensatz.", "Gegensatz?")
tf("Im ablativus absolutus darf das Bezugswort zugleich Subjekt oder Objekt des Hauptsatzes sein.", False,
   "Falsch. Der Ablativus absolutus ist vom Hauptsatz unabhängig. Bezieht sich das Partizip auf ein Satzglied, liegt ein Participium coniunctum vor.",
   "absolutus = losgelöst")
match("Ordne den nominalen ablativus absolutus seiner Übersetzung zu.", [["Augusto imperatore", "unter Kaiser Augustus"],
                                                                         ["me duce", "unter meiner Führung"],
                                                                         ["patre vivo", "zu Lebzeiten des Vaters"],
                                                                         ["Caesare consule", "im Konsulatsjahr Caesars"]],
      "Beim nominalen Abl. abs. fehlt das Partizip „seiend“; man übersetzt frei mit „unter, bei, zu …“.", "„seiend“ ergänzen")
mc("Wie lautet das Partizip Futur Aktiv (PFA) von „venire“?", ["venturus", "veniens", "ventus", "veniendus"], 0,
   "PFA = Stamm des PPP + -urus: ventum → venturus (einer, der kommen wird).", "-urus")
mc("Was bedeutet „moriturus“?", ["einer, der sterben wird", "gestorben", "sterbend", "einer, der getötet wurde"], 0,
   "PFA drückt Nachzeitigkeit oder Absicht aus: Ave, Caesar, morituri te salutant.", "-urus = nachzeitig")
mc("Wie lautet der Infinitiv Futur Aktiv von „laudare“?", ["laudaturum esse", "laudavisse", "laudari", "laudare"], 0,
   "Infinitiv Futur Aktiv = PFA + esse: laudaturum (-am, -os …) esse. Im AcI zeigt er Nachzeitigkeit.", "PFA + esse")
mc("„Dicit se venturum esse.“ Was bedeutet der Satz?", ["Er sagt, dass er kommen werde.", "Er sagt, dass er gekommen sei.",
                                                         "Er sagt, dass er komme.", "Er sagt, dass er gerufen worden sei."], 0,
   "AcI mit Infinitiv Futur = nachzeitig: „…, dass er kommen werde“.", "Infinitiv Futur")
match("Ordne den Infinitiv seinem Zeitverhältnis im AcI zu.", [["laudare", "gleichzeitig (Präsens aktiv)"],
                                                                ["laudavisse", "vorzeitig (Perfekt aktiv)"],
                                                                ["laudaturum esse", "nachzeitig (Futur aktiv)"],
                                                                ["laudatum esse", "vorzeitig (Perfekt passiv)"]],
      "Infinitiv Präsens = gleichzeitig, Perfekt = vorzeitig, Futur = nachzeitig.", "Zeitverhältnisse")
mc("„Credo te verum dixisse.“ Welches Zeitverhältnis liegt vor?", ["vorzeitig", "gleichzeitig", "nachzeitig", "keines"], 0,
   "dixisse ist Infinitiv Perfekt: „Ich glaube, dass du die Wahrheit gesagt hast.“", "Infinitiv Perfekt")
cloze("Ergänze: PPA = ___zeitig, PPP = ___zeitig, PFA = ___zeitig.", [["gleich"], ["vor"], ["nach"]],
      "Partizip Präsens Aktiv, Perfekt Passiv, Futur Aktiv.", "Zeitverhältnisse der Partizipien")
mc("„Caesar copias in castris retinuit, hostibus nondum visis.“ Wie übersetzt man den Ablativ hier am besten?",
   ["weil die Feinde noch nicht gesehen worden waren", "als die Feinde gesehen wurden", "damit die Feinde nicht gesehen würden",
    "obwohl man die Feinde sah"], 0,
   "PPP = vorzeitig, nondum = noch nicht; kausale Sinnrichtung passt.", "nondum = noch nicht")
short("Übersetze mit Präpositionalausdruck: „Pace facta“", ["nach dem Friedensschluss", "nach Abschluss des Friedens", "nach Friedensschluss"],
      "pace facta = nachdem Frieden geschlossen worden war → nach dem Friedensschluss.", "Substantivierung")
short("Übersetze mit Präpositionalausdruck: „Caesare duce“", ["unter Caesars Führung", "unter der Führung Caesars", "unter Führung Caesars"],
      "Nominaler Ablativus absolutus: dux = Anführer.", "dux = Anführer")
mc("Was ist der Unterschied zwischen „urbem captam“ und „urbe capta“?", ["Akkusativ-Pc (Teil des Satzes) gegenüber Abl. abs. (losgelöst)",
                                                                        "Es gibt keinen Unterschied.", "Das eine ist Futur, das andere Perfekt.",
                                                                        "Das eine ist Deponens."], 0,
   "urbem captam diripuerunt = sie plünderten die eroberte Stadt (Pc, Objekt). urbe capta … = nach der Eroberung der Stadt (Abl. abs.).",
   "Kasus des Bezugsworts")
tf("„Dux militibus hortatis …“ kann ein ablativus absolutus sein, wenn „hortatis“ ein normales PPP wäre; da hortari ein Deponens ist, wäre es aktiv.", True,
   "Richtig. Deponentien bilden kaum Abl. abs. mit passivem Sinn; das Partizip ist aktiv („nachdem er ermahnt hatte“).", "Deponens")
order("Bringe die Schritte beim Übersetzen eines Abl. abs. in eine sinnvolle Reihenfolge.",
      ["Ablativ und Partizip finden", "Partizip bestimmen (Zeitverhältnis)", "wörtlich als Nebensatz übersetzen",
       "passende Sinnrichtung wählen", "freier oder mit Präposition übersetzen"],
      "So geht man sicher von der Form zur guten deutschen Übersetzung.", "erst finden, dann bestimmen")
free("Übersetze „Romanis victoribus Galli pacem petiverunt“ auf zwei Arten (Nebensatz und Präpositionalausdruck) und begründe die Sinnrichtung.",
     "Nebensatz: „Weil/Nachdem die Römer Sieger waren, baten die Gallier um Frieden.“ Präposition: „Nach dem Sieg der Römer baten die Gallier um Frieden.“ "
     "Nominaler Abl. abs.; kausal/temporal, da die Bitte um Frieden aus dem Sieg folgt.",
     ["nominalen Abl. abs. erkannt", "zwei Übersetzungen", "Sinnrichtung begründet", "korrektes Deutsch"])

for q, a, ex in [("Übersetze: „Pompeio mortuo Caesar dominus erat.“", ["Nach dem Tod des Pompeius war Caesar Herr", "Nachdem Pompeius gestorben war, war Caesar der Herr", "Nach dem Tod des Pompeius war Caesar der Herr"], "Pompeio mortuo: Deponens-PPP, vorzeitig."),
                 ("Übersetze: „Clamore audito milites arma ceperunt.“", ["Als man den Lärm gehört hatte, griffen die Soldaten zu den Waffen", "Nachdem das Geschrei gehört worden war, ergriffen die Soldaten die Waffen", "Als sie das Geschrei gehört hatten, ergriffen die Soldaten die Waffen"], "clamore audito: PPP, vorzeitig."),
                 ("Übersetze: „Nave parata nautae navigaverunt.“", ["Nachdem das Schiff vorbereitet worden war, segelten die Seeleute", "Als das Schiff bereit war, segelten die Seeleute los", "Nachdem das Schiff vorbereitet worden war, segelten die Seeleute los"], "nave parata: PPP, vorzeitig.")]:
    short(q, a, ex, "Ablativ + Partizip")
for frm, inf in [("laudaturus", "laudare"), ("moniturus", "monere"), ("scripturus", "scribere"), ("auditurus", "audire"), ("futurus", "esse")]:
    form(f"Bilde das Partizip Futur Aktiv (Nom. Sg. m.) von „{inf}“.", [frm],
         f"PFA: {frm} (einer, der … wird). esse bildet futurus – daher Futur.", "-urus")
for a, b in [("Urbe capta", "ablativus absolutus"), ("urbem captam", "Participium coniunctum (Akkusativ)"), ("urbem capere", "Infinitiv"),
             ("ad urbem capiendam", "Gerundivum")]:
    mc(f"Was liegt bei „{a}“ vor?", [b] + [x for x in ["ablativus absolutus", "Participium coniunctum (Akkusativ)", "Infinitiv", "Gerundivum"] if x != b], 0,
       "Abl. abs.: Ablativ + Partizip losgelöst; Pc: Partizip passt zu Satzglied; Gerundivum: -nd- mit Bezugswort.", "Kasus und Endung")
short("Übersetze: „Rege mortuo filius regnum accepit.“", ["Nach dem Tod des Königs übernahm der Sohn die Herrschaft", "Nachdem der König gestorben war, übernahm der Sohn die Herrschaft", "Nach dem Tod des Königs erhielt der Sohn das Königreich", "Nachdem der König gestorben war, erhielt der Sohn das Königreich"],
      "rege mortuo: Deponens-PPP mortuus, vorzeitig.", "mori = sterben")
tf("„Caesare vivo“ ist ein ablativus absolutus.", True, "Richtig: nominal bzw. mit Adjektiv: „zu Lebzeiten Caesars“.", "Ablativ + Adjektiv")
tf("PFA und Infinitiv Futur gibt es nur im Aktiv, nicht bei Deponentien.", False,
   "Falsch. Auch Deponentien bilden PFA: locuturus (einer, der sprechen wird).", "locuturus")
mc("„Gladiatores pugnaturi Caesarem salutaverunt.“ Was drückt „pugnaturi“ aus?", ["Absicht/Nachzeitigkeit: im Begriff zu kämpfen", "Vorzeitigkeit", "Gleichzeitigkeit", "Befehl"], 0,
   "PFA: die Gladiatoren, die kämpfen wollten / im Begriff waren zu kämpfen.", "-urus")
mc("„Speramus vos venturos esse.“ Was bedeutet das?", ["Wir hoffen, dass ihr kommen werdet.", "Wir hoffen, dass ihr gekommen seid.", "Wir hoffen zu kommen.", "Wir kommen."], 0,
   "sperare + AcI mit Infinitiv Futur.", "Infinitiv Futur")
mc("Was bedeutet „non dubito, quin“ + Konjunktiv?", ["ich zweifle nicht, dass", "ich weiß nicht, ob", "ich fürchte, dass", "obwohl"], 0,
   "non dubito, quin verum dicas = Ich zweifle nicht, dass du die Wahrheit sagst.", "quin")
cloze("Ergänze: Ablativus absolutus mit PPA übersetzt man meist mit „___“ oder „während“, mit PPP meist mit „___“.", [["als", "während", "weil"], ["nachdem", "als"]],
      "PPA = gleichzeitig (als, während), PPP = vorzeitig (nachdem).", "Zeitverhältnis")

topic("ndformen")
mc("Was ist ein Gerundium?", ["ein substantivierter Infinitiv (z. B. ars scribendi = die Kunst des Schreibens)",
                              "ein Partizip Futur", "ein Konjunktiv", "ein Imperativ"], 0,
   "Das Gerundium dekliniert den Infinitiv: Genitiv scribendi, Dativ scribendo, ad scribendum, Ablativ scribendo.", "nd-Form als Substantiv")
GER = [("scribere", "schreiben", "scribendi", "scribendo", "ad scribendum"), ("legere", "lesen", "legendi", "legendo", "ad legendum"),
       ("discere", "lernen", "discendi", "discendo", "ad discendum"), ("pugnare", "kämpfen", "pugnandi", "pugnando", "ad pugnandum"),
       ("videre", "sehen", "videndi", "videndo", "ad videndum"), ("audire", "hören", "audiendi", "audiendo", "ad audiendum")]
for inf, de, g, ab, ad in GER:
    form(f"Bilde den Genitiv des Gerundiums von „{inf}“ ({de}).", [g],
         f"Gerundium: Präsensstamm + -nd- + Endung: {g} (des {de.capitalize()}s).", "-ndi")
    form(f"Bilde den Ablativ des Gerundiums von „{inf}“ ({de}), z. B. „durch das {de.capitalize()}“.", [ab],
         f"Ablativ: {ab} = durch das {de.capitalize()}. „{ad}“ = zum {de.capitalize()}.", "-ndo")
mc("„Discimus legendo.“ Wie übersetzt man das?", ["Wir lernen durch das Lesen.", "Wir lernen, um zu lesen.",
                                                    "Wir müssen lesen.", "Wir lesen beim Lernen."], 0,
   "Ablativ des Gerundiums = Mittel: durch Lesen.", "Ablativus instrumentalis")
mc("„Cupidus discendi“ bedeutet …", ["begierig zu lernen / lernbegierig", "gezwungen zu lernen", "durch Lernen", "beim Lernen"], 0,
   "cupidus + Genitiv; discendi ist Genitiv des Gerundiums.", "Genitiv nach cupidus")
mc("„Ad pacem petendam legati venerunt.“ Welche nd-Form liegt vor?", ["Gerundivum (attributiv)", "Gerundium", "PPA", "Infinitiv"], 0,
   "petendam richtet sich nach pacem (Akk. Sg. f.) – also Gerundivum: „um den Frieden zu erbitten“.", "Kongruenz mit Substantiv")
mc("„Carthago delenda est.“ Wie übersetzt man das prädikative Gerundivum?", ["Karthago muss zerstört werden.", "Karthago ist zerstört.",
                                                                              "Karthago wird zerstören.", "Karthago zerstört."], 0,
   "Gerundivum + esse = Notwendigkeit: „muss … werden“. Ein bekannter Ausspruch Catos des Älteren.", "Gerundivum + esse")
mc("„Mihi laborandum est.“ Was bedeutet das?", ["Ich muss arbeiten.", "Ich arbeite gern.", "Ich habe gearbeitet.", "Man arbeitet für mich."], 0,
   "Unpersönliches Gerundivum + Dativ des Urhebers (dativus auctoris): Ich muss arbeiten.", "Dativ = wer muss?")
match("Ordne die Form richtig zu.", [["ars scribendi", "Gerundium (Genitiv)"], ["libri legendi", "Gerundivum (attributiv)"],
                                     ["Liber legendus est.", "Gerundivum (prädikativ, Notwendigkeit)"], ["legens", "Partizip Präsens Aktiv"]],
      "Gerundium = Substantiv ohne Bezugswort; Gerundivum = Adjektiv, das sich nach einem Bezugswort richtet.", "Bezugswort?")
short("Übersetze: „Haec epistula tibi scribenda est.“", ["Dieser Brief muss von dir geschrieben werden", "Du musst diesen Brief schreiben"],
      "Gerundivum + esse = Notwendigkeit; tibi = dativus auctoris.", "Wer muss?")
short("Übersetze: „Tempus legendi non habeo.“", ["Ich habe keine Zeit zum Lesen", "Ich habe keine Zeit zu lesen"],
      "legendi = Genitiv des Gerundiums, abhängig von tempus.", "Genitiv des Gerundiums")
tf("Ein Gerundivum richtet sich in Kasus, Numerus und Genus nach seinem Bezugswort.", True,
   "Richtig. Es ist ein Verbaladjektiv: libros legendos, epistulam scribendam.", "Adjektiv")
tf("„Ars amandi“ heißt „die geliebte Kunst“.", False,
   "Falsch. amandi ist Genitiv des Gerundiums: „die Kunst des Liebens“ – so heißt ein Werk Ovids.", "Gerundium")
cloze("Ergänze: „Ad urbem ___ (zum Verteidigen der Stadt) milites convenerunt.“", [["defendendam"]],
      "Gerundivum: urbem defendendam (Akk. Sg. f.) = um die Stadt zu verteidigen.", "Bezugswort urbem", exact=True)
mc("Welche Form ist ein Gerundivum im Akkusativ Plural maskulin?", ["laudandos", "laudandum", "laudandi", "laudantes"], 0,
   "laudandus, -a, -um → Akkusativ Plural maskulin laudandos.", "o-Deklination")
mc("Woran erkennt man nd-Formen?", ["am Kennzeichen -nd- (bei i-/kons. Konjugation -end-)", "am -ba-", "am -isse-", "am -urus"], 0,
   "laudandum, monendum, regendum, audiendum.", "-nd-")
mc("„Hominum causa“ und „pugnandi causa“: Was bedeutet causa mit Genitiv?", ["wegen / um … zu", "mit", "gegen", "ohne"], 0,
   "causa (nachgestellt) + Genitiv = wegen: pugnandi causa = um zu kämpfen, des Kämpfens wegen.", "causa nachgestellt")
order("Bringe die Kasus des Gerundiums von „legere“ in die Reihenfolge Genitiv – Dativ – Akkusativ (mit ad) – Ablativ.",
      ["legendi", "legendo (Dativ)", "ad legendum", "legendo (Ablativ)"], "Das Gerundium hat keinen Nominativ; dafür steht der Infinitiv.", "kein Nominativ")
free("Erkläre den Unterschied zwischen Gerundium und Gerundivum an „cupidus videndi“ und „cupidus urbis videndae“.",
     "cupidus videndi: Gerundium, substantivierter Infinitiv ohne Bezugswort (begierig zu sehen). cupidus urbis videndae: Gerundivum, "
     "richtet sich nach urbis (Gen. Sg. f.) – begierig, die Stadt zu sehen. Gleiche Bedeutung, Gerundivum ersetzt Gerundium mit Objekt.",
     ["Gerundium erkannt", "Gerundivum mit Bezugswort", "Übersetzungen", "Unterschied klar"])

for inf, de, g in [("legere", "lesen", "legendus"), ("defendere", "verteidigen", "defendendus"), ("laudare", "loben", "laudandus"),
                   ("audire", "hören", "audiendus"), ("monere", "mahnen", "monendus")]:
    form(f"Bilde das Gerundivum (Nom. Sg. m.) von „{inf}“ ({de}).", [g],
         f"Gerundivum: Präsensstamm + -nd- + -us, -a, -um: {g} (einer, der {de.split(',')[0]} werden muss).", "-ndus")
for q, a, ex in [("Übersetze: „Libri legendi sunt.“", ["Die Bücher müssen gelesen werden", "Man muss die Bücher lesen"], "Gerundivum + esse."),
                 ("Übersetze: „Nobis pugnandum est.“", ["Wir müssen kämpfen"], "unpersönliches Gerundivum + dativus auctoris."),
                 ("Übersetze: „Venimus ad te salutandum.“", ["Wir sind gekommen, um dich zu begrüßen", "Wir kamen, um dich zu begrüßen"], "ad + Gerundivum = Zweck."),
                 ("Übersetze: „In legendo multa didici.“", ["Beim Lesen habe ich viel gelernt", "Beim Lesen lernte ich vieles", "Beim Lesen habe ich vieles gelernt"], "in + Ablativ des Gerundiums = beim.")]:
    short(q, a, ex, "nd-Form bestimmen")
mc("„Consilium urbis capiendae“ bedeutet …", ["der Plan, die Stadt einzunehmen", "die eingenommene Stadt", "die Stadt nimmt einen Plan", "der Plan der Stadt"], 0,
   "Gerundivum im Genitiv: urbis capiendae.", "Gerundivum attributiv")
mc("Wie heißt der Dativ, der beim Gerundivum + esse die handelnde Person nennt?", ["dativus auctoris", "dativus finalis", "dativus possessivus", "dativus commodi"], 0,
   "Mihi legendum est = Ich muss lesen (wörtlich: Von mir muss gelesen werden).", "auctor = Urheber")
tf("„Agenda“ (Tagesordnung) ist eigentlich ein lateinisches Gerundivum.", True, "Richtig: agenda = Dinge, die getan werden müssen.", "agere")
tf("„Memorandum“ bedeutet wörtlich „etwas, an das man sich erinnern muss“.", True, "Richtig: Gerundivum von memorare.", "Gerundivum")
mc("Welcher Name ist ein Gerundivum?", ["Amanda (die geliebt werden muss)", "Julia", "Claudia", "Marcus"], 0,
   "Amanda kommt von amare: „die Liebenswerte“.", "-nd-")
match("Ordne das Fremdwort dem Gerundivum zu.", [["Agenda", "agere"], ["Referendum", "referre"], ["Dividende", "dividere"], ["Addendum", "addere"]],
      "Viele Fremdwörter stammen von Gerundiven.", "-nd-")
order("Ordne die Übersetzungsschritte bei „Haec verba memoria tenenda sunt.“", ["Prädikat suchen: tenenda sunt", "Gerundivum + esse erkennen = müssen",
                                                                               "Subjekt: haec verba", "übersetzen: Diese Wörter müssen im Gedächtnis behalten werden"],
      "Erst Prädikat, dann Konstruktion, dann Satzglieder.", "Prädikat zuerst")
mc("„Natura non facit saltus.“ – Was bedeutet „facit“ hier?", ["macht", "wird gemacht", "hat gemacht", "soll machen"], 0,
   "facere, facio, feci, factum = machen; die Natur macht keine Sprünge.", "Präsens aktiv")
mc("„Docendo discimus.“ Was bedeutet das?", ["Durch Lehren lernen wir.", "Wir lernen, um zu lehren.", "Wir müssen lehren.", "Wir haben gelehrt."], 0,
   "docendo = Ablativ des Gerundiums (Mittel). Spruch nach Seneca.", "Ablativ des Gerundiums")
cloze("„Sapere aude!“ – Ergänze die Übersetzung: ___ es, dich deines eigenen ___ zu bedienen!", [["Wage"], ["Verstandes"]],
      "Horaz; Kant machte den Satz zum Wahlspruch der Aufklärung.", "audere = wagen")

topic("komparation")
COMP = [("longus", "lang", "longior", "longissimus"), ("fortis", "tapfer", "fortior", "fortissimus"),
        ("felix", "glücklich", "felicior", "felicissimus"), ("pulcher", "schön", "pulchrior", "pulcherrimus"),
        ("facilis", "leicht", "facilior", "facillimus"), ("altus", "hoch", "altior", "altissimus")]
for pos, de, kp, sp in COMP:
    form(f"Bilde den Komparativ (Nom. Sg. m.) von „{pos}“ ({de}).", [kp], f"Komparativ: Stamm + -ior: {kp}. Superlativ: {sp}.", "-ior")
    form(f"Bilde den Superlativ (Nom. Sg. m.) von „{pos}“ ({de}).", [sp],
         f"Superlativ meist -issimus; auf -er: -errimus; facilis/similis …: -illimus. Hier: {sp}.", "-issimus / -errimus / -illimus")
match("Ordne die unregelmäßige Steigerung zu.", [["bonus – melior", "optimus"], ["malus – peior", "pessimus"],
                                                  ["magnus – maior", "maximus"], ["parvus – minor", "minimus"]],
      "Diese Adjektive steigern unregelmäßig (Fremdwörter: Optimist, Pessimist, Maximum, Minimum).", "Fremdwörter helfen")
mc("Wie lautet das Adverb im Positiv zu „celer“ (schnell)?", ["celeriter", "celere", "celerius", "celerrime"], 0,
   "Adjektive der 3. Deklination bilden das Adverb meist mit -iter: celeriter. Komparativ celerius, Superlativ celerrime.", "-iter")
mc("„Marcus maior est quam Quintus.“ Was bedeutet das?", ["Marcus ist größer/älter als Quintus.", "Marcus ist der größte.",
                                                          "Marcus ist sehr groß.", "Marcus ist so groß wie Quintus."], 0,
   "Komparativ + quam = Vergleich: „größer als“.", "quam = als")
mc("„Marcus maior Quinto est.“ In welchem Kasus steht Quinto?", ["Ablativ (ablativus comparationis)", "Dativ", "Genitiv", "Akkusativ"], 0,
   "Statt quam kann der Vergleichsablativ stehen: maior Quinto = größer als Quintus.", "Vergleichsablativ")
mc("Was kann „altissimus“ bedeuten?", ["der höchste oder sehr hoch", "höher", "zu hoch", "ziemlich hoch"], 0,
   "Der Superlativ steht auch als Elativ: sehr hoch.", "Elativ")
mc("Was kann der Komparativ ohne Vergleich bedeuten, z. B. „senior“?", ["ziemlich alt / zu alt", "der älteste", "sehr jung", "gleich alt"], 0,
   "Absoluter Komparativ: ziemlich, allzu. Senior = der Ältere, auch ein „ziemlich Alter“.", "absoluter Komparativ")
cloze("Ergänze die Adverbien: bene – ___ – optime; male – peius – ___.", [["melius"], ["pessime"]],
      "Adverb-Steigerung: bene, melius, optime; male, peius, pessime.", "zum Adjektiv bonus/malus", exact=True)
tf("„multi“ (viele) steigert zu „plures – plurimi“.", True, "Richtig. Daher kommt das Wort Plural.", "plus")
mc("„Quam celerrime“ bedeutet …", ["so schnell wie möglich", "schneller als", "sehr langsam", "wie schnell?"], 0,
   "quam + Superlativ = möglichst: quam celerrime = so schnell wie möglich.", "quam + Superlativ")

ANOM = [("velle", "wollen", "volo vis vult volumus vultis volunt"), ("nolle", "nicht wollen", "nolo non vis non vult nolumus non vultis nolunt"),
        ("ferre", "tragen, bringen", "fero fers fert ferimus fertis ferunt"), ("ire", "gehen", "eo is it imus itis eunt")]
for inf, de, frm in ANOM:
    f = frm.split() if inf != "nolle" else ["nolo", "non vis", "non vult", "nolumus", "non vultis", "nolunt"]
    for p in (0, 2, 4, 5):
        form(f"Bilde von „{inf}“ ({de}) die {PERS[p]} Präsens Indikativ.", [f[p]],
             f"{inf} ist unregelmäßig (verbum anomalum): {', '.join(f)}.", "Formen auswendig lernen")
match("Ordne die Stammformen dem Verb zu.", [["fero, ferre, tuli, latum", "tragen, bringen"], ["volo, velle, volui", "wollen"],
                                             ["malo, malle, malui", "lieber wollen"], ["fio, fieri, factus sum", "werden, geschehen"]],
      "Verba anomala haben besondere Stammformen; ferre ist besonders unregelmäßig.", "tuli, latum")
mc("„Quid fit?“ Was bedeutet das?", ["Was geschieht?", "Was machst du?", "Wer ist da?", "Wohin gehst du?"], 0,
   "fieri = werden, geschehen; es dient auch als Passiv zu facere.", "fieri")
mc("Welche Form ist Passiv Präsens von „ferre“ (3. Sg.)?", ["fertur", "fert", "feretur", "latus est"], 0,
   "fertur = er wird getragen; auch „man sagt, er …“ (fertur + NcI).", "-tur")
mc("„Noli me tangere!“ Was bedeutet das?", ["Berühre mich nicht!", "Ich will dich berühren.", "Er berührt mich nicht.",
                                            "Du hast mich nicht berührt."], 0,
   "noli/nolite + Infinitiv = verneinter Befehl. Der Satz stammt aus der lateinischen Bibel (Vulgata, Johannes 20,17).", "noli + Infinitiv")
mc("Was bedeutet „malle“?", ["lieber wollen", "schlecht sein", "nicht wollen", "müssen"], 0,
   "malle = magis velle (lieber wollen): malo pacem quam bellum.", "magis velle")
short("Übersetze: „Pacem quam bellum malumus.“", ["Wir wollen lieber Frieden als Krieg", "Wir wollen den Frieden lieber als den Krieg"],
      "malumus = wir wollen lieber; quam = als.", "malle")
tf("„tulit“ ist eine Form von „ferre“.", True, "Richtig. Stammformen: fero, ferre, tuli, latum. tulit = er trug / hat getragen.", "tuli")
cloze("Ergänze die Komposita von ferre: af-ferre = herbei___; ef-ferre = hinaus___.", [["bringen", "tragen"], ["tragen", "bringen"]],
      "Viele Komposita: afferre, efferre, conferre, referre, offerre.", "ad + ferre, ex + ferre")
mc("Welche Bedeutung hat „referre“?", ["zurückbringen; berichten", "verlieren", "hassen", "schlafen"], 0,
   "re-ferre = zurückbringen, berichten. Daher: Referat.", "Referat")

mc("Welche Form ist der Superlativ von „similis“ (ähnlich)?", ["simillimus", "similissimus", "similior", "simile"], 0,
   "Adjektive wie facilis, difficilis, similis bilden den Superlativ auf -illimus.", "-illimus")
tf("„Citius, altius, fortius“ sind Komparative von Adverbien.", True, "Richtig: schneller, höher, stärker – das olympische Motto.", "-ius")


def main(out):
    pack = {"subject": "latein", "version": 1, "title": "Latein Klasse 5 bis 10 (Gymnasium Thüringen)",
            "source": "Lehrplan Latein Gymnasium Thüringen, Erprobungsfassung (Stand 04.11.2026), Klassenstufen 7/8 und 9; "
                      "Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
