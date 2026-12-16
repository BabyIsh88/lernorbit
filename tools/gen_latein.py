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


# ================================================================== Klasse 11/12 (Qualifikationsphase)
# Lehrplan Abschnitt 5.2: alle Konjugationen (Tempora, Modi, Diathesen), ausgewählte verba anomala und Deponentien,
# Partizip Präsens Aktiv, PFA und Infinitiv Futur, ablativus absolutus, Komparation, Funktionen des Konjunktivs,
# nd-Formen; Text und Literatur (Autorenvorschläge), Kultur, Sprachreflexion.
TOPICS += [
    {"id": "qkonj", "name": "Konjunktiv im Haupt- und Nebensatz", "grade": "11/12"},
]

topic("qkonj")
mc("„Pacem petamus!“ Welche Funktion hat der Konjunktiv?", ["Hortativ (Aufforderung an die 1. Person Plural)", "Prohibitiv", "Deliberativ",
                                                              "Irrealis der Gegenwart"], 0,
   "Konjunktiv Präsens, 1. Person Plural, als Aufforderung: „Lasst uns um Frieden bitten!“ (Hortativ, eine Form des Iussivs).", "1. Person Plural")
mc("„Ne hoc feceris!“ Was bedeutet der Satz?", ["Tu das nicht!", "Hättest du das doch nicht getan!", "Soll ich das nicht tun?",
                                                "Du hast das nicht getan."], 0,
   "ne + Konjunktiv Perfekt (2. Person) ist die klassische Form des Verbots (Prohibitiv).", "ne + Konjunktiv Perfekt")
mc("„Utinam veniat!“ Welche Funktion hat der Konjunktiv?", ["erfüllbarer Wunsch (Optativ der Gegenwart)", "Hortativ", "Deliberativ",
                                                              "Potentialis der Vergangenheit"], 0,
   "utinam + Konjunktiv Präsens drückt einen erfüllbaren Wunsch aus: „Möge er doch kommen!“", "utinam")
mc("„Utinam adesses!“ Was bedeutet der Satz?", ["Wärst du doch hier! (unerfüllbarer Wunsch der Gegenwart)", "Mögest du kommen!",
                                                "Du warst hier.", "Sei doch hier!"], 0,
   "utinam + Konjunktiv Imperfekt = nicht erfüllbarer Wunsch in der Gegenwart.", "Imperfekt = Gegenwart")
mc("„Utinam ne venisset!“ Was bedeutet der Satz?", ["Wäre er doch nicht gekommen!", "Er soll nicht kommen!", "Er möge nicht kommen!",
                                                    "Kommt er etwa nicht?"], 0,
   "utinam + Konjunktiv Plusquamperfekt = nicht erfüllbarer Wunsch in der Vergangenheit.", "Plusquamperfekt = Vergangenheit")
mc("„Quid faciam?“ Welche Funktion hat der Konjunktiv?", ["Deliberativ (Frage der Überlegung)", "Hortativ", "Optativ", "Irrealis"], 0,
   "Der Deliberativ steht in Überlegungsfragen: „Was soll ich tun?“", "Was soll ich …?")
short("Übersetze: „Quo eamus?“", ["Wohin sollen wir gehen", "Wohin wollen wir gehen"],
      "eamus ist Konjunktiv Präsens von ire; in der Frage ein Deliberativ: „Wohin sollen wir gehen?“", "ire")
mc("„Dixerit aliquis …“ Was bedeutet der Konjunktiv Perfekt hier?", ["Jemand könnte sagen … (Potentialis der Gegenwart)",
                                                                     "Jemand hat gesagt …", "Jemand soll sagen …", "Hätte jemand doch gesagt …"], 0,
   "Der Konjunktiv Perfekt (oder Präsens) kann eine Möglichkeit in der Gegenwart ausdrücken (Potentialis). Er wird oft mit „könnte“ übersetzt.", "Möglichkeit")
mc("„Diceres eum insanire.“ Was bedeutet der Satz am besten?", ["Man hätte meinen können, dass er verrückt ist.", "Du sagst, dass er verrückt ist.",
                                                              "Sage doch, er sei verrückt!", "Sollst du sagen, er sei verrückt?"], 0,
   "Der Konjunktiv Imperfekt in der 2. Person (generell „man“) bezeichnet in der Vergangenheit eine Möglichkeit (Potentialis der Vergangenheit).", "Imperfekt, 2. Person generell")
match("Ordne die Konjunktivfunktion dem Beispiel zu.",
      [["Hortativ: „Vivamus atque amemus.“", "Lasst uns leben und lieben."], ["Prohibitiv: „Ne timueris!“", "Fürchte dich nicht!"],
       ["Optativ: „Utinam sis felix!“", "Mögest du glücklich sein!"], ["Deliberativ: „Quid agam?“", "Was soll ich tun?"]],
      "Hortativ (1. Pl.), Prohibitiv (ne + Konj. Perf.), Optativ (utinam), Deliberativ (Frage). Der Satz „Vivamus, mea Lesbia, atque amemus“ stammt von Catull (carmen 5).", "Funktion und Übersetzung zusammen")
mc("„Si venisses, laetus fuissem.“ Welcher Fall liegt vor?", ["Irrealis der Vergangenheit", "Irrealis der Gegenwart", "Realis", "Potentialis der Gegenwart"], 0,
   "Konjunktiv Plusquamperfekt in beiden Teilen: „Wenn du gekommen wärst, hätte ich mich gefreut.“", "Plusquamperfekt")
mc("„Si adesses, gauderem.“ Wie wird der Satz übersetzt?", ["Wenn du da wärst, würde ich mich freuen.", "Wenn du da gewesen wärst, hätte ich mich gefreut.",
                                                           "Wenn du da bist, freue ich mich.", "Wenn du da sein wirst, werde ich mich freuen."], 0,
   "Konjunktiv Imperfekt in beiden Teilen = Irrealis der Gegenwart.", "Imperfekt = Gegenwart")
tf("Der Irrealis der Gegenwart steht in beiden Satzteilen im Konjunktiv Imperfekt.", True,
   "Richtig: si adesses, gauderem. Der Irrealis der Vergangenheit dagegen steht im Konjunktiv Plusquamperfekt.", "Imperfekt")
tf("Der Irrealis der Vergangenheit steht im Konjunktiv Perfekt.", False,
   "Falsch. Er steht im Konjunktiv Plusquamperfekt: si venisses, laetus fuissem.", "Plusquamperfekt")
cloze("Ergänze das bekannte Sprichwort (Boethius zugeschrieben): Si tacuisses, philosophus ___.", [["mansisses"]],
      "Irrealis der Vergangenheit: „Wenn du geschwiegen hättest, wärst du ein Philosoph geblieben.“ mansisses = Konjunktiv Plusquamperfekt von manere.",
      "manere, 2. Sg. Plusquamperfekt", exact=True)
mc("Welche Form passt: „Si hoc scirem, tibi ___.“ (Irrealis der Gegenwart: dann würde ich es dir sagen)", ["dicerem", "dixissem", "dicam", "dixi"], 0,
   "Der Irrealis der Gegenwart verlangt den Konjunktiv Imperfekt: dicerem.", "Imperfekt")
short("Übersetze: „Si pecuniam haberem, libros emerem.“", ["Wenn ich Geld hätte, würde ich Bücher kaufen", "Wenn ich Geld hätte, würde ich Bücher erwerben"],
      "Irrealis der Gegenwart: beide Verben im Konjunktiv Imperfekt (haberem, emerem).", "Imperfekt")
short("Übersetze: „Si tacuisses, nemo te audivisset.“", ["Wenn du geschwiegen hättest, hätte dich niemand gehört"],
      "Irrealis der Vergangenheit: Konjunktiv Plusquamperfekt in beiden Teilen.", "Plusquamperfekt")
mc("„Venio, ut te videam.“ Was drückt der ut-Satz aus?", ["Zweck (final): um dich zu sehen", "Folge (konsekutiv): so dass ich dich sehe",
                                                          "Vergleich: wie ich dich sehe", "Zeit: sobald ich dich sehe"], 0,
   "ut + Konjunktiv nach einem Verb der Bewegung nennt den Zweck: „Ich komme, um dich zu sehen.“", "Zweck")
mc("„Fugit, ne capiatur.“ Wie wird der Nebensatz übersetzt?", ["damit er nicht gefangen wird", "dass er gefangen wird", "weil er nicht gefangen wird",
                                                              "obwohl er gefangen wird"], 0,
   "ne + Konjunktiv ist der verneinte Finalsatz: „Er flieht, um nicht gefangen zu werden.“", "ne = damit nicht")
mc("„Tam fessus erat, ut dormiret.“ Was drückt der ut-Satz aus?", ["Folge (konsekutiv): so dass er schlief", "Zweck: damit er schläft",
                                                                  "Vergleich: wie er schlief", "Grund: weil er schlief"], 0,
   "Das Signalwort tam („so“) im Hauptsatz weist auf einen konsekutiven ut-Satz hin („so dass“).", "tam, ita, tantus, adeo")
mc("Woran erkennt man meist einen konsekutiven ut-Satz?", ["an Signalwörtern wie tam, ita, tantus, adeo im Hauptsatz",
                                                          "an dem Wort ne", "an einem Partizip im Ablativ", "an einem Verb im Imperativ"], 0,
   "Finalsätze haben kein Signalwort im Hauptsatz; Konsekutivsätze werden durch tam, ita, tantus, sic, adeo angekündigt.", "Signalwörter")
mc("„Tantus timor erat, ut nemo loqueretur.“ Wie übersetzt man am besten?", ["Die Angst war so groß, dass niemand sprach.",
                                                                          "Die Angst war groß, damit niemand sprach.", "Wenn die Angst groß war, sprach niemand.",
                                                                          "Weil die Angst groß war, sprach niemand."], 0,
   "tantus … ut + Konjunktiv = „so groß … dass“. Verneint wird mit ut nemo, ut nihil, ut numquam, nicht mit ne.", "so groß … dass")
mc("Wie wird ein verneinter Konsekutivsatz eingeleitet?", ["ut non (ut nemo, ut nihil …)", "ne", "quod non", "si non"], 0,
   "Verneinter Zweck: ne. Verneinte Folge: ut non, ut nemo, ut nihil, ut numquam.", "ne ist für den Zweck")
mc("„Cum Caesar Rhenum transisset, Germani fugerunt.“ Wie wird cum hier übersetzt?", ["als (temporal, vorzeitig)", "weil", "obwohl", "wenn immer"], 0,
   "Cum historicum / temporale + Konjunktiv Plusquamperfekt: „Als Caesar den Rhein überschritten hatte, flohen die Germanen.“", "Plusquamperfekt = vorzeitig")
mc("„Cum Cornelia hoc sciret, tamen tacuit.“ Wie wird cum hier übersetzt?", ["obwohl (konzessiv)", "als", "weil", "nachdem"], 0,
   "Das tamen im Hauptsatz verrät den konzessiven Sinn: „Obwohl Cornelia das wusste, schwieg sie dennoch.“", "tamen")
mc("„Cum nihil sciat, tamen loquitur.“ Wie wird der Satz richtig übersetzt?", ["Obwohl er nichts weiß, redet er dennoch.", "Als er nichts wusste, redete er.",
                                                                        "Weil er nichts weiß, redet er.", "Wenn er nichts weiß, redet er."], 0,
   "Der Konjunktiv im cum-Satz und das tamen zeigen: konzessiv.", "tamen")
mc("Welche Konjunktion steht bei einem Gegensatz mit dem Konjunktiv?", ["quamvis", "quamquam", "postquam", "dum"], 0,
   "quamvis (wie auch immer, obwohl) steht in der Regel mit Konjunktiv, quamquam mit Indikativ.", "quamvis + Konjunktiv")
mc("Welche Aussage über quamquam ist richtig?", ["Es steht mit dem Indikativ.", "Es steht immer mit dem Konjunktiv Imperfekt.",
                                                "Es leitet einen Finalsatz ein.", "Es heißt „sobald“."], 0,
   "quamquam = obwohl, mit Indikativ. quamvis = wie sehr auch, mit Konjunktiv.", "quamquam + Indikativ")
tf("„Cum“ mit Indikativ kann „immer wenn“ (cum iterativum) bedeuten.", True,
   "Richtig: cum iterativum + Indikativ = „(jedes Mal) wenn“. Mit Konjunktiv ist cum meist erzählend (als), kausal (da) oder konzessiv (obwohl).", "Indikativ")
mc("„Rogo, quis venerit.“ Wie wird der Satz übersetzt?", ["Ich frage, wer gekommen ist.", "Ich frage, wer kommen wird.", "Ich frage: Wer kommt?", "Ich fragte, wer gekommen war."], 0,
   "Indirekte Frage: Konjunktiv. venerit (Perfekt) nach Hauptsatz im Präsens = vorzeitig.", "Konjunktiv Perfekt = vorzeitig")
short("Übersetze: „Nescio, quid facias.“", ["Ich weiß nicht, was du tust", "Ich weiß nicht, was du machst"],
      "Indirekte Frage mit Konjunktiv Präsens (gleichzeitig). Im Deutschen steht meist der Indikativ.", "Konjunktiv der indirekten Frage")
mc("Welche Funktion hat der Relativsatz in „Caesar legatos misit, qui pacem peterent.“?", ["final (um … zu bitten)", "konsekutiv", "konzessiv", "rein beschreibend"], 0,
   "Ein Relativsatz mit Konjunktiv kann einen Zweck nennen: „Caesar schickte Gesandte, die um Frieden bitten sollten.“", "Zweck")
mc("„Non dubito, quin Marcus verum dicat.“ Wie wird quin übersetzt?", ["dass", "warum nicht", "ob nicht", "obwohl"], 0,
   "Nach verneintem dubitare steht quin + Konjunktiv: „Ich zweifle nicht daran, dass Marcus die Wahrheit sagt.“", "non dubito quin")
mc("„Timeo, ne hostes veniant.“ Wie wird der Satz übersetzt?", ["Ich fürchte, dass die Feinde kommen.", "Ich fürchte, dass die Feinde nicht kommen.",
                                                               "Ich fürchte die Feinde nicht.", "Ich fürchte, weil die Feinde kommen."], 0,
   "Bei Verben des Fürchtens ist ne = „dass“ (Befürchtung, dass etwas eintritt), ut = „dass nicht“.", "ne = dass")
mc("„Timeo, ut amicus veniat.“ Was bedeutet das?", ["Ich fürchte, dass der Freund nicht kommt.", "Ich fürchte, dass der Freund kommt.",
                                                  "Ich komme, um den Freund zu fürchten.", "Ich fürchte, damit der Freund kommt."], 0,
   "Nach Verben des Fürchtens steht ut für „dass nicht“, ne für „dass“ – das ist umgekehrt zum Deutschen.", "ut = dass nicht")
mc("„Peto, ut maneas.“ Wie wird der ut-Satz übersetzt?", ["dass du bleibst", "damit du nicht bleibst", "obwohl du bleibst", "wie du bleibst"], 0,
   "Nach Verben des Bittens, Befehlens und Strebens steht ut + Konjunktiv als Objektsatz: „Ich bitte (dich), dass du bleibst.“", "Bitten + ut")
mc("„Fit, ut errem.“ Was bedeutet der Satz?", ["Es kommt vor, dass ich mich irre.", "Er wird, damit ich mich irre.", "Ich irre mich, damit es geschieht.", "Es ist, wie ich mich irre."], 0,
   "fit, accidit, evenit + ut + Konjunktiv bezeichnen ein Geschehen: „Es kommt vor / geschieht, dass …“", "fit ut")
tf("Nach postquam steht im Lateinischen in der Regel der Konjunktiv.", False,
   "Falsch. postquam steht mit Indikativ (meist Perfekt): postquam venit = nachdem er gekommen war.", "postquam + Indikativ")
mc("Welcher Modus steht nach „quod“ und „quia“ (weil), wenn der Grund als Tatsache genannt wird?", ["Indikativ", "Konjunktiv Imperfekt", "Imperativ", "Gerundivum"], 0,
   "quod und quia stehen bei einem objektiven Grund mit Indikativ. Steht der Konjunktiv, wird der Grund als fremde Meinung wiedergegeben.", "Tatsache")
mc("Welche Aussage über „priusquam“ ist richtig?", ["Es kann mit Indikativ oder Konjunktiv stehen.", "Es steht nie mit einem Verb.",
                                                   "Es steht nur mit Gerundivum.", "Es heißt „nachdem“."], 0,
   "antequam und priusquam („bevor“) stehen mit Indikativ bei einer Tatsache, mit Konjunktiv bei beabsichtigtem oder erwartetem Geschehen.", "bevor")
form("Bilde den Konjunktiv Perfekt Aktiv, 3. Person Singular, von „laudare“.", ["laudaverit"],
     "Perfektstamm laudav- + -erit.", "Perfektstamm + -erim, -eris, -erit")
form("Bilde den Konjunktiv Plusquamperfekt Aktiv, 2. Person Plural, von „venire“.", ["venissetis"],
     "Perfektstamm ven- + -isse- + -tis: venissetis. Der Konjunktiv Plusquamperfekt entspricht Perfektinfinitiv + Personalendung.", "venisse + Endung")
form("Bilde den Konjunktiv Imperfekt, 1. Person Plural, von „esse“.", ["essemus"],
     "Konjunktiv Imperfekt von esse: essem, esses, esset, essemus, essetis, essent.", "esse + Endung")
form("Bilde den Konjunktiv Präsens Passiv, 3. Person Singular, von „monere“.", ["moneatur"],
     "Konjunktiv Präsens Passiv der e-Konjugation: monear, monearis, moneatur … (mit -ea-).", "-ea- + -tur")
form("Bilde den Konjunktiv Präsens, 2. Person Singular, von „velle“.", ["velis"],
     "velle: velim, velis, velit, velimus, velitis, velint.", "-i-")
form("Bilde den Konjunktiv Präsens, 3. Person Singular, von „fieri“.", ["fiat"],
     "fieri: fiam, fias, fiat, … „Fiat lux“ (Vulgata) = Es werde Licht.", "fiat lux")
form("Bilde den Konjunktiv Imperfekt, 3. Person Singular, von „posse“.", ["posset"],
     "posse: possem, posses, posset, possemus, possetis, possent.", "pos- + esse")
form("Bilde den Konjunktiv Plusquamperfekt Passiv, 3. Person Plural, von „capere“ (Maskulinum).", ["capti essent"],
     "Partizip Perfekt Passiv + Konjunktiv Imperfekt von esse: capti essent.", "PPP + essent")
free("Erkläre den Unterschied zwischen Irrealis der Gegenwart und Irrealis der Vergangenheit und gib je einen Beispielsatz mit Übersetzung an.",
     "Irrealis der Gegenwart: Konjunktiv Imperfekt in beiden Satzteilen, z. B. „Si adesses, gauderem.“ = Wenn du da wärst, würde ich mich freuen. "
     "Irrealis der Vergangenheit: Konjunktiv Plusquamperfekt in beiden Teilen, z. B. „Si adfuisses, gavisus essem.“ = Wenn du da gewesen wärst, hätte ich mich gefreut.",
     ["Konjunktiv Imperfekt für die Gegenwart", "Konjunktiv Plusquamperfekt für die Vergangenheit", "zwei passende Beispielsätze", "sinnvolle Übersetzungen"])
free("Übersetze den Satz und bestimme die Funktion jedes Konjunktivs: „Cum Cornelia, quae sapiens esset, tacuisset, amici non intellexerunt, quid cogitaret.“",
     "Als Cornelia, die weise war, geschwiegen hatte, verstanden die Freunde nicht, was sie dachte. Cum + Konjunktiv Plusquamperfekt: temporal-erzählend (als); "
     "esset im Relativsatz: Begründung bzw. Charakterisierung; cogitaret: indirekte Frage.",
     ["richtige Übersetzung", "cum-Satz als temporal bestimmt", "indirekte Frage erkannt", "Relativsatz mit Konjunktiv erklärt"])


TOPICS += [
    {"id": "qcons", "name": "Consecutio temporum und Oratio obliqua", "grade": "11/12"},
]

topic("qcons")
match("Ordne die Konjunktivform dem Zeitverhältnis nach Haupttempus zu.",
      [["Konjunktiv Präsens (facias)", "gleichzeitig"], ["Konjunktiv Perfekt (feceris)", "vorzeitig"],
       ["Konjunktiv Futur-Umschreibung (facturus sis)", "nachzeitig"]],
      "Nach Haupttempus (Präsens, Futur, Perfekt mit „habe“) steht im abhängigen Konjunktivsatz: Präsens = gleichzeitig, Perfekt = vorzeitig, -urus sit/sim = nachzeitig.", "Haupttempus")
match("Ordne die Konjunktivform dem Zeitverhältnis nach Nebentempus zu.",
      [["Konjunktiv Imperfekt (faceres)", "gleichzeitig"], ["Konjunktiv Plusquamperfekt (fecisses)", "vorzeitig"],
       ["-urus essem (facturus esses)", "nachzeitig"]],
      "Nach Nebentempus (Imperfekt, Perfekt als Erzählzeit, Plusquamperfekt) steht Konjunktiv Imperfekt = gleichzeitig, Plusquamperfekt = vorzeitig, -urus essem = nachzeitig.", "Nebentempus")
mc("Welche Tempora des Hauptsatzes gelten als Haupttempora?", ["Präsens, Futur I und II, Perfekt mit „habe“ (Resultativ)", "Imperfekt und Plusquamperfekt",
                                                               "nur das Futur", "Perfekt als Erzählzeit und Imperfekt"], 0,
   "Haupttempora beziehen sich auf die Gegenwart oder Zukunft. Imperfekt, Plusquamperfekt und das erzählende Perfekt sind Nebentempora.", "Gegenwart oder Zukunft")
mc("„Rogat, quid faciam.“ Welcher Zeitbezug liegt im Nebensatz vor?", ["gleichzeitig: „Er fragt, was ich tue.“", "vorzeitig: „Er fragt, was ich getan habe.“",
                                                                      "nachzeitig: „Er fragt, was ich tun werde.“", "irreal: „Er fragt, was ich tun würde.“"], 0,
   "Haupttempus Präsens + Konjunktiv Präsens = Gleichzeitigkeit.", "Präsens + Präsens")
mc("„Rogat, quid fecerim.“ Wie übersetzt man?", ["Er fragt, was ich getan habe.", "Er fragt, was ich tue.", "Er fragt, was ich tun werde.", "Er fragte, was ich getan hatte."], 0,
   "Haupttempus + Konjunktiv Perfekt = Vorzeitigkeit.", "Perfekt = vorzeitig")
mc("„Rogavit, quid facerem.“ Wie übersetzt man?", ["Er fragte, was ich tue (täte).", "Er fragte, was ich getan hatte.", "Er fragt, was ich getan habe.", "Er fragte, was ich tun würde."], 0,
   "Nebentempus + Konjunktiv Imperfekt = Gleichzeitigkeit; im Deutschen genügt Indikativ oder Konjunktiv I/II.", "Imperfekt = gleichzeitig")
mc("„Rogavit, quid fecissem.“ Wie übersetzt man?", ["Er fragte, was ich getan hatte.", "Er fragte, was ich tat.", "Er fragte, was ich tun würde.", "Er fragt, was ich getan habe."], 0,
   "Nebentempus + Konjunktiv Plusquamperfekt = Vorzeitigkeit.", "Plusquamperfekt = vorzeitig")
short("Übersetze: „Rogat, quid facturus sim.“", ["Er fragt, was ich tun werde", "Er fragt, was ich tun will", "Er fragt, was ich zu tun beabsichtige"],
      "Der Konjunktiv der Futur-Umschreibung (facturus sim) drückt die Nachzeitigkeit aus.", "-urus sim")
short("Übersetze: „Rogavit, quid facturus essem.“", ["Er fragte, was ich tun würde", "Er fragte, was ich tun werde", "Er fragte, was ich tun wollte"],
      "Nach Nebentempus steht für die Nachzeitigkeit -urus essem.", "-urus essem")
cloze("Ergänze nach Nebentempus (vorzeitig): „Scivi, quis hoc ___ (facere).“", [["fecisset"]],
      "Vorzeitigkeit nach Nebentempus: Konjunktiv Plusquamperfekt. Scivi, quis hoc fecisset = Ich wusste, wer das getan hatte.", "Plusquamperfekt", exact=True)
cloze("Ergänze nach Haupttempus (gleichzeitig): „Quaero, cur amici non ___ (venire).“", [["veniant"]],
      "Gleichzeitigkeit nach Haupttempus: Konjunktiv Präsens. Quaero, cur amici non veniant.", "Präsens", exact=True)
cloze("Ergänze nach Haupttempus (nachzeitig): „Nescio, quis ___ ___ (venire, 3. Sg. m.).“", [["venturus"], ["sit"]],
      "Nachzeitigkeit: Partizip Futur Aktiv + Konjunktiv Präsens von esse: venturus sit.", "-urus + sit", exact=True)
form("Bilde die Konjunktiv-Umschreibung für die Nachzeitigkeit nach Nebentempus, 1. Person Singular maskulin, von „laudare“.", ["laudaturus essem"],
     "Partizip Futur Aktiv + Konjunktiv Imperfekt von esse: laudaturus essem.", "-urus essem")
form("Bilde den Konjunktiv Perfekt Passiv, 3. Person Singular maskulin, von „laudare“.", ["laudatus sit"],
     "PPP + Konjunktiv Präsens von esse: laudatus sit.", "PPP + sit")
mc("Was gilt für das Perfekt als Erzählzeit (z. B. „venit“ = er kam) bei der Zeitenfolge?", ["Es zählt als Nebentempus.", "Es zählt als Haupttempus.",
                                                                                         "Es verlangt immer den Konjunktiv Perfekt.", "Es hat keinen Einfluss."], 0,
   "Das historische Perfekt (er kam) verhält sich wie ein Nebentempus. Das Resultativperfekt (er ist gekommen und ist jetzt da) wie ein Haupttempus.", "erzählend")
mc("„Scio, quid dixeris.“ Wie lautet die Übersetzung?", ["Ich weiß, was du gesagt hast.", "Ich weiß, was du sagst.", "Ich wusste, was du gesagt hattest.", "Ich weiß, was du sagen wirst."], 0,
   "Haupttempus + Konjunktiv Perfekt: vorzeitig.", "Perfekt = vorzeitig")
tf("Nach einem Nebentempus im Hauptsatz steht im abhängigen Konjunktivsatz niemals der Konjunktiv Präsens.", True,
   "Richtig als Grundregel: Nach Nebentempus folgen Imperfekt und Plusquamperfekt. Nur wenige Ausnahmen (z. B. allgemeingültige Aussagen) gibt es.", "Zeitenfolge")
tf("Die Zeitenfolge gilt im Lateinischen auch für finale und konsekutive Nebensätze mit Konjunktiv.", True,
   "Richtig: Venit, ut videat. – Venit, ut videret (nach Nebentempus). Zweck-, Folge- und Fragesätze richten sich nach dem Tempus des Hauptsatzes.", "Zeitenfolge")
mc("„Legatos misit, ut pacem peterent.“ Warum steht peterent im Konjunktiv Imperfekt?", ["Das Prädikat misit ist ein Nebentempus (erzählendes Perfekt).",
                                                                                           "Weil ut immer Imperfekt verlangt.", "Weil der Satz irreal ist.", "Weil legatos Akkusativ ist."], 0,
   "Nach dem erzählenden Perfekt (Nebentempus) steht im Nebensatz Konjunktiv Imperfekt bei Gleichzeitigkeit.", "misit = Nebentempus")
mc("Welche Konstruktion steht in der Oratio obliqua für eine Aussage der Oratio recta?", ["AcI", "Konjunktiv im Hauptsatz", "Gerundivum", "ut-Satz"], 0,
   "Aussagesätze der Oratio recta werden in der Oratio obliqua zum AcI: „Venio.“ wird zu „Dixit se venire.“", "dicere + AcI")
mc("„Imperavit, ut venirent.“ Welche Aufforderung stand ursprünglich in der direkten Rede?", ["„Venite!“", "„Venietis.“", "„Venerunt.“", "„Veniamus?“"], 0,
   "Befehle werden in der Oratio obliqua durch Konjunktiv (oft mit ut/ne oder ohne) wiedergegeben: Imperativ „Venite!“ → venirent.", "Imperativ")
mc("Wie steht der Hauptsatz einer direkten Frage („Quid vultis?“) in der Oratio obliqua?", ["im Konjunktiv (quid vellent?)", "im AcI", "im Gerundivum", "im Indikativ Futur"], 0,
   "Echte Fragen stehen in der Oratio obliqua im Konjunktiv: „Quid vellent?“ = Was sie wollten?", "Konjunktiv")
mc("Wie werden rhetorische Fragen in der Oratio obliqua meist wiedergegeben?", ["als AcI", "als Konjunktiv", "als Imperativ", "gar nicht"], 0,
   "Rhetorische Fragen sind inhaltlich Aussagen und stehen deshalb als AcI: „Quis dubitat?“ → „neminem dubitare“.", "Aussage in Frageform")
mc("Welches Reflexivum nutzt man in der Oratio obliqua für die 1. Person der direkten Rede („ich“)?", ["se", "me", "eum", "ipse"], 0,
   "Die 1. und 2. Person der direkten Rede werden in der indirekten Rede zur 3. Person. Bezieht sie sich auf das Subjekt des Hauptsatzes, steht se/suus.", "Rückbezug auf das Subjekt")
mc("„Dixit se amicos suos visurum esse.“ Worauf bezieht sich „suos“?", ["auf das Subjekt „er“", "auf die Freunde", "auf eine dritte Person", "auf den Sprecher des Textes"], 0,
   "suus bezieht sich als direktes Reflexivum auf das Subjekt: Er sagte, er werde seine (eigenen) Freunde besuchen.", "suus = zurück zum Subjekt")
mc("Wie wird „eius“ im Gegensatz zu „suus“ verwendet?", ["eius = von ihm/ihr (nicht reflexiv)", "eius = sein eigener", "eius = von uns", "eius = von dir"], 0,
   "eius, eorum verweisen auf eine andere Person als das Subjekt, suus auf das Subjekt selbst.", "andere Person")
tf("In der Oratio obliqua stehen Nebensätze im Indikativ.", False,
   "Falsch. Nebensätze in der Oratio obliqua stehen im Konjunktiv, auch wenn sie in der direkten Rede im Indikativ standen.", "Konjunktiv")
mc("Welcher Satz zeigt einen Nebensatz in der Oratio obliqua?", ["Dixit se, quod vellet, facturum esse.", "Dixit se venire.", "Venit, ut videat.", "Venimus, quia vidimus."], 0,
   "Hier steht der Nebensatz (quod vellet) im Konjunktiv, abhängig vom AcI: Er sagte, er werde tun, was er wolle.", "Nebensatz mit Konjunktiv")
order("Bringe die Schritte der Umformung von der Oratio recta zur Oratio obliqua in eine sinnvolle Reihenfolge.",
      ["Verbum dicendi bestimmen", "Aussagesätze in den AcI setzen", "Fragen und Befehle in den Konjunktiv setzen",
       "Personalpronomen auf die 3. Person umstellen", "Nebensätze in den Konjunktiv setzen"],
      "Zuerst das Verbum dicendi, dann AcI, dann Konjunktiv für Fragen/Befehle, dann Personen und Nebensätze.", "Einleitung zuerst")
short("Wie lautet die Oratio obliqua zu „Veniam.“ (Caesar sagt: Ich werde kommen) mit dixit? Schreibe den AcI mit „se“ ab (Infinitiv Futur).",
      ["se venturum esse", "Se venturum esse"],
      "Aussage der 1. Person Futur wird zu se + Infinitiv Futur: Dixit se venturum esse.", "venturum esse", )
short("Übersetze: „Dixit se nihil timere.“", ["Er sagte, er fürchte nichts", "Er sagte, dass er nichts fürchte", "Er sagte, er fürchte sich vor nichts", "Er sagte, dass er nichts fürchtet"],
      "AcI mit se als Akkusativsubjekt und Infinitiv Präsens (gleichzeitig).", "se = er selbst")
short("Übersetze: „Respondit se hostes non timuisse.“", ["Er antwortete, er habe die Feinde nicht gefürchtet", "Er antwortete, dass er die Feinde nicht gefürchtet habe",
                                                       "Er antwortete, er habe die Feinde nicht gefürchtet.", "Er antwortete, dass er die Feinde nicht gefürchtet hat"],
      "AcI mit Infinitiv Perfekt = vorzeitig. se bezieht sich auf das Subjekt von respondit.", "Infinitiv Perfekt")
short("Übersetze: „Quaesivit, ubi esset.“", ["Er fragte, wo er sei", "Er fragte, wo er war", "Er fragte, wo er ist", "Er fragte, wo er wäre", "Er fragte, wo sie sei", "Er fragte, wo sie war"],
      "Indirekte Frage mit Konjunktiv Imperfekt, gleichzeitig. Im Deutschen Indikativ oder Konjunktiv I.", "Imperfekt")
mc("Welche Funktion hat der Konjunktiv in „Quaero, num veniat.“?", ["indirekte Frage (Entscheidungsfrage mit num: „ob“)", "Wunsch", "Befehl", "Folge"], 0,
   "num leitet in der indirekten Frage „ob“ ein. Auch -ne und an können „ob“ bedeuten.", "ob")
mc("„Rogavit, num amicus venisset.“ Welche Übersetzung ist richtig?", ["Er fragte, ob der Freund gekommen war.", "Er fragte, ob der Freund kommen werde.", "Er fragt, ob der Freund gekommen ist.",
                                                                       "Er fragte, wenn der Freund käme."], 0,
   "num = ob; Konjunktiv Plusquamperfekt nach Nebentempus = vorzeitig.", "num = ob")
mc("Welche Konjunktion leitet eine Doppelfrage („ob … oder ob“) ein?", ["utrum … an", "ut … ne", "cum … tum … non", "quod … quia"], 0,
   "utrum … an bzw. -ne … an: „ob … oder“. Beide Fragen stehen im Konjunktiv.", "ob … oder")
mc("Wann kann der Konjunktiv des Nebensatzes in der Zeitenfolge ausnahmsweise vom Schema abweichen?", ["Bei allgemeingültigen Aussagen oder wenn der Nebensatz in die Gegenwart reicht.",
                                                                                                         "Nie.", "Bei jedem Perfekt.", "Nur bei Fragen."], 0,
   "Aussagen, die auch jetzt noch gelten, stehen oft im Konjunktiv Präsens trotz Nebentempus (z. B. Sokrates docebat, virtutem esse scientiam).", "Gültigkeit bis jetzt")
mc("Welches ist ein Beispiel für einen Nebensatz, der nicht zum Konjunktiv der Zeitenfolge gehört?", ["Postquam venit, laetus erat.", "Rogavit, quid faceret.", "Venit, ut videret.", "Tam fessus erat, ut dormiret."], 0,
   "Nach postquam steht der Indikativ; die Zeitenfolge der Konjunktivsätze gilt dort nicht.", "postquam")
mc("„Credo eum venturum esse.“ Wie lautet die Übersetzung?", ["Ich glaube, dass er kommen wird.", "Ich glaube, dass er gekommen ist.", "Ich glaube, dass er kommt.", "Ich glaubte, dass er kommen werde."], 0,
   "Infinitiv Futur (PFA + esse) = nachzeitig zum Hauptsatz.", "venturum esse")
tf("Die Futur-Umschreibung -urus sim/essem kann auch im Hauptsatz stehen, z. B. „venturus sum“ = ich will kommen.", True,
   "Richtig. -urus sum + Indikativ heißt „ich bin im Begriff zu …“ oder „ich werde …“.", "-urus sum")
cloze("Setze die richtige Form ein: „Cum Caesar domum rediisset, senatus eum ___ (laudare).“", [["laudavit"]],
      "Der Hauptsatz steht im erzählenden Perfekt: laudavit. Der cum-Satz hat den Konjunktiv Plusquamperfekt (rediisset).", "Perfekt", exact=True)
cloze("Setze die richtige Form ein: „Nescio, ubi ___ (esse, 3. Sg., gleichzeitig).“", [["sit"]],
      "Indirekte Frage nach Haupttempus, Gleichzeitigkeit: Konjunktiv Präsens von esse = sit.", "Präsens", exact=True)
cloze("Ergänze: „Epistulam scripsit, ne amicus ___ (timere, Konj. Imperfekt, 3. Sg.).“", [["timeret"]],
      "Finalsatz nach Nebentempus (scripsit): Konjunktiv Imperfekt = timeret.", "Imperfekt", exact=True)
mc("Welche Form drückt nach Haupttempus die Nachzeitigkeit in einer indirekten Frage aus?", ["venturus sit", "veniat", "venerit", "venisset"], 0,
   "Nachzeitigkeit: Partizip Futur Aktiv + Konjunktiv Präsens von esse (nach Haupttempus).", "-urus + sit")
tf("Der Konjunktiv Plusquamperfekt kann nach einem Haupttempus die Vorzeitigkeit in einer indirekten Frage ausdrücken.", False,
   "Falsch. Nach Haupttempus steht für die Vorzeitigkeit der Konjunktiv Perfekt (Scio, quid fecerit). Das Plusquamperfekt folgt auf Nebentempora.", "Perfekt")
short("Übersetze: „Scio, quid facturus sis.“", ["Ich weiß, was du tun wirst", "Ich weiß, was du tun willst", "Ich weiß, was du zu tun beabsichtigst"],
      "facturus sis: Konjunktiv der Futur-Umschreibung nach Haupttempus = nachzeitig.", "-urus sis")
mc("„Narravit, quae vidisset.“ Wie übersetzt man?", ["Er erzählte, was er gesehen hatte.", "Er erzählt, was er gesehen hat.", "Er erzählte, was er sehen würde.", "Er erzählte, was er sah."], 0,
   "Indirekte Frage (quae = was), Konjunktiv Plusquamperfekt nach Nebentempus: vorzeitig.", "Plusquamperfekt")
form("Bilde den Konjunktiv Plusquamperfekt Aktiv, 3. Person Singular, von „facere“.", ["fecisset"],
     "Perfektstamm fec- + -isset: fecisset.", "Perfektstamm + isset")
match("Ordne die direkte Rede der indirekten Rede zu (Verbum dicendi im Nebentempus).",
      [["„Venio.“", "Dixit se venire."], ["„Venite!“", "Imperavit, ut venirent."], ["„Quid vis?“", "Rogavit, quid vellet."], ["„Quis dubitat?“", "Dixit neminem dubitare."]],
      "Aussage → AcI, Befehl → Konjunktiv, echte Frage → Konjunktiv, rhetorische Frage → AcI.", "Aussage, Befehl, Frage")
free("Wandle die direkte Rede in die indirekte Rede um: Caesar sagt: „Ich komme mit meinen Soldaten, weil ihr uns Hilfe schuldet.“ (Verbum dicendi: dixit)",
     "Dixit se cum militibus suis venire, quod illi sibi auxilium deberent. Hauptsatz: AcI (se … venire), suis (Reflexiv), Nebensatz im Konjunktiv (deberent) nach Nebentempus.",
     ["AcI im Hauptsatz", "Reflexivpronomen se/suus", "Konjunktiv im Nebensatz", "Zeitenfolge beachtet"])
free("Erkläre mit einem Beispiel, wie die Zeitenfolge (consecutio temporum) bei Vorzeitigkeit nach Haupt- und Nebentempus funktioniert.",
     "Nach Haupttempus steht der Konjunktiv Perfekt (Rogat, quid fecerim), nach Nebentempus der Konjunktiv Plusquamperfekt (Rogavit, quid fecissem). "
     "Gleichzeitigkeit: Präsens bzw. Imperfekt; Nachzeitigkeit: -urus sim bzw. -urus essem.",
     ["Unterscheidung Haupt-/Nebentempus", "Konjunktiv Perfekt vs. Plusquamperfekt", "Beispielsatz", "verständliche Erklärung"])


TOPICS += [
    {"id": "qnd", "name": "Partizipialkonstruktionen, Infinitiv Futur und nd-Formen", "grade": "11/12"},
]

topic("qnd")
form("Bilde das Partizip Präsens Aktiv (Nominativ Singular) von „audire“.", ["audiens"],
     "PPA: Stamm + -ns, bei i-Konjugation -iens: audiens, audientis.", "-iens")
form("Bilde den Genitiv Singular des Partizips Präsens Aktiv von „laudare“.", ["laudantis"],
     "PPA wird wie ein Adjektiv der 3. Deklination (einendig) dekliniert: laudans, laudantis.", "-ntis")
form("Bilde den Genitiv Singular des Partizips Präsens Aktiv von „ire“.", ["euntis"],
     "ire: iens, euntis (im Nominativ i-, sonst eunt-).", "eunt-")
form("Bilde das Partizip Futur Aktiv (Nominativ Singular maskulin) von „venire“.", ["venturus"],
     "PFA: Stamm des PPP + -urus: venturus, -a, -um (von ventum).", "-urus")
form("Bilde den Infinitiv Futur Aktiv von „laudare“.", ["laudaturum esse"],
     "Infinitiv Futur Aktiv: PFA im Akkusativ + esse: laudaturum esse.", "-urum esse")
form("Bilde den Infinitiv Futur Passiv von „amare“.", ["amatum iri"],
     "Infinitiv Futur Passiv: Supinum auf -um + iri: amatum iri.", "Supinum + iri")
form("Bilde den Infinitiv Perfekt Passiv von „capere“ (Maskulinum Singular).", ["captum esse"],
     "Infinitiv Perfekt Passiv: PPP im Akkusativ + esse: captum esse.", "PPP + esse")
form("Bilde das Partizip Perfekt Passiv (Nominativ Singular maskulin) von „ducere“.", ["ductus"],
     "dux, duco, duxi, ductum: PPP ductus, -a, -um.", "vierte Stammform")
mc("Welches Zeitverhältnis drückt das Partizip Präsens Aktiv zum Prädikat aus?", ["Gleichzeitigkeit", "Vorzeitigkeit", "Nachzeitigkeit", "gar keines"], 0,
   "Das PPA bezeichnet das gleichzeitige Geschehen: milites cantantes = Soldaten, die singen / während sie singen.", "gleichzeitig")
mc("Welches Zeitverhältnis drückt das PPP in einem Participium coniunctum meist aus?", ["Vorzeitigkeit", "Gleichzeitigkeit", "Nachzeitigkeit", "Möglichkeit"], 0,
   "Das PPP ist vorzeitig: milites victi = die besiegten Soldaten / nachdem sie besiegt worden waren.", "vorzeitig")
mc("Welches Zeitverhältnis drückt das PFA aus?", ["Nachzeitigkeit", "Vorzeitigkeit", "Gleichzeitigkeit", "Irrealität"], 0,
   "PFA = im Begriff zu, beabsichtigend, künftig: Caesar profecturus = Caesar, der aufbrechen will.", "nachzeitig")
mc("„Caesar milites ex castris exeuntes vidit.“ Welche Funktion hat „exeuntes“?", ["Participium coniunctum (PPA, gleichzeitig)", "Ablativus absolutus", "Gerundivum", "Infinitiv"], 0,
   "exeuntes ist PPA und bezieht sich als Participium coniunctum auf das Akkusativobjekt milites: „Caesar sah die Soldaten das Lager verlassen.“", "Bezugswort im Satz")
mc("Woran erkennt man einen Ablativus absolutus?", ["Ein Partizip und ein Substantiv im Ablativ, das nicht Satzglied des Hauptsatzes ist.",
                                                   "Ein Verb im Konjunktiv mit ut.", "Ein Gerundivum mit esse.", "Ein Infinitiv mit Akkusativ."], 0,
   "Der Abl. abs. besteht aus einem Bezugswort im Ablativ und einem Partizip (oder Adjektiv/Substantiv) im Ablativ; das Bezugswort ist sonst im Satz nicht vertreten.", "satzwertig")
mc("„Hostibus victis Caesar in Galliam rediit.“ Wie wird der Ablativus absolutus am besten übersetzt?", ["Nachdem die Feinde besiegt worden waren, kehrte Caesar nach Gallien zurück.",
                                                                                                  "Während die Feinde siegten, kehrte Caesar zurück.", "Obwohl die Feinde siegen, kehrte Caesar zurück.",
                                                                                                  "Damit die Feinde besiegt werden, kehrte Caesar zurück."], 0,
   "PPP im Abl. abs. = vorzeitig, hier temporal: „Nachdem die Feinde besiegt waren …“", "PPP = vorzeitig")
mc("„Sole oriente profecti sumus.“ Wie wird der Ablativus absolutus am besten übersetzt?", ["Bei Sonnenaufgang (als die Sonne aufging) brachen wir auf.",
                                                                                          "Nachdem die Sonne aufgegangen war, werden wir aufbrechen.", "Weil die Sonne nicht aufging, brachen wir auf.",
                                                                                          "Obwohl die Sonne aufging, brachen wir nicht auf."], 0,
   "PPA im Abl. abs. = gleichzeitig: „Als die Sonne aufging, …“", "PPA = gleichzeitig")
mc("„Marco duce hostes victi sunt.“ Wie wird der nominale Ablativus absolutus übersetzt?", ["Unter der Führung von Marcus wurden die Feinde besiegt.", "Marcus führte die Feinde.",
                                                                                        "Die Feinde besiegten den Führer Marcus.", "Marcus, der Führer, besiegt die Feinde."], 0,
   "Der nominale Abl. abs. enthält kein Partizip, sondern ein Substantiv oder Adjektiv als Prädikat: Marco duce = unter Marcus als Führer.", "dux = Führer")
mc("„Cicerone consule coniuratio patefacta est.“ Wie wird der Ablativus absolutus übersetzt?", ["Unter dem Konsulat Ciceros (als Cicero Konsul war) wurde die Verschwörung aufgedeckt.",
                                                                                              "Weil Cicero die Verschwörung aufdeckte, wurde er Konsul.", "Obwohl Cicero Konsul war, …",
                                                                                              "Die Verschwörung deckte den Konsul Cicero auf."], 0,
   "Nominaler Abl. abs. mit consule: temporale Angabe „unter dem Konsulat“, Cicero war 63 v. Chr. Konsul (Catilinarische Verschwörung).", "Zeitangabe")
mc("„Hostibus armis positis se dediderunt.“ In welchem Sinn ist der Abl. abs. wahrscheinlich gemeint?", ["modal/temporal: indem sie die Waffen niederlegten bzw. nachdem sie …",
                                                                                                       "konzessiv: obwohl sie die Waffen niederlegten", "final: um die Waffen niederzulegen",
                                                                                                       "konditional: wenn sie die Waffen niederlegen würden"], 0,
   "Der Abl. abs. kann temporal, kausal, konzessiv, konditional oder modal übersetzt werden. Entscheidend ist der Sinn des Textes.", "Sinn prüfen")
mc("„Nobis invitis ille discessit.“ Was bedeutet der Ablativus absolutus?", ["gegen unseren Willen", "mit unserer Hilfe", "weil wir eingeladen waren", "obwohl wir ihn riefen"], 0,
   "invitus = unwillig; me invito = gegen meinen Willen; vgl. Abl. abs. mit Pronomen.", "invitus")
tf("Im Ablativus absolutus darf das Bezugswort zugleich Subjekt des Hauptsatzes sein.", False,
   "Falsch. Ist das Bezugswort im Hauptsatz vertreten, wird ein Participium coniunctum verwendet („Caesar, hostibus victis, rediit“ ist ein Abl. abs.; „Caesar hostes victos vidit“ enthält ein Pc).", "Bezugswort")
mc("Welche Konstruktion passt: „Ich sah Mia, die nach Hause ging.“", ["Miam domum euntem vidi (Pc)", "Mia domum eunte vidi (Abl. abs.)", "Miam domum eundum vidi (Gerundivum)", "Miae domum euntis vidi"], 0,
   "Mia ist Objekt des Hauptsatzes: Das Partizip richtet sich im Kasus nach dem Bezugswort (Pc, Akkusativ).", "Bezugswort Objekt")
mc("„Dicitur Romulus urbem condidisse.“ Was ist das für eine Konstruktion?", ["NcI (Nominativ mit Infinitiv)", "AcI", "Abl. abs.", "Gerundium"], 0,
   "Bei dicitur, videtur, putatur, traditur steht der NcI: „Man sagt, Romulus habe die Stadt gegründet.“ oder „Romulus soll …“", "Passiv von dicere")
mc("Wie lautet der Gerundivum-Ausdruck für „Karthago muss zerstört werden“?", ["Carthago delenda est.", "Carthago delens est.", "Carthago deletura est.", "Carthago deleri est."], 0,
   "Gerundivum + esse = Notwendigkeit (passivisch): Carthago delenda est (Cato, nach Plutarch und Florus).", "Cato")
mc("Wie wird „Epistola mihi scribenda est.“ übersetzt?", ["Ich muss den Brief schreiben.", "Ich schreibe den Brief gerade.", "Der Brief ist geschrieben worden.", "Der Brief schreibt mich."], 0,
   "Gerundivum + esse + Dativ der Person (Dativus auctoris): „Der Brief muss von mir geschrieben werden.“", "Dativus auctoris")
short("Übersetze: „Nunc est bibendum.“ (Horaz, Carmina I,37)", ["Jetzt muss getrunken werden", "Jetzt muss man trinken", "Jetzt ist zu trinken", "Jetzt ist zu trinken."],
      "Gerundivum im unpersönlichen Gebrauch: bibendum est = man muss trinken.", "bibendum est")
short("Übersetze: „Hic liber legendus est.“", ["Dieses Buch muss gelesen werden", "Dieses Buch ist zu lesen", "Dieses Buch sollte gelesen werden"],
      "legendus est = muss gelesen werden. Das Gerundivum gleicht sich in KNG an liber an.", "KNG")
short("Übersetze: „Ad urbem condendam Romulus montem Palatium elegit.“", ["Zur Gründung der Stadt wählte Romulus den Palatin", "Um die Stadt zu gründen, wählte Romulus den Palatin",
                                                                          "Zur Gründung der Stadt wählte Romulus den Palatinischen Hügel", "Um die Stadt zu gründen, wählte Romulus den Palatinischen Hügel"],
      "ad + Gerundivum in Attraktion: ad urbem condendam = zur Gründung der Stadt / um die Stadt zu gründen.", "ad + Akk. + Gerundivum")
mc("Welche Funktion hat „legendi“ in „studium legendi“?", ["Gerundium im Genitiv (Eifer beim Lesen)", "Gerundivum im Genitiv", "PPA im Genitiv", "Infinitiv"], 0,
   "Das Gerundium ist ein Verbalsubstantiv (neutral, nur Singular, ohne Nominativ). studium legendi = Eifer zu lesen.", "Substantiv")
tf("Das Gerundium hat keinen Nominativ; dafür steht der Infinitiv.", True,
   "Richtig: legere ist utile (Nom. = Infinitiv), legendi (Gen.), legendo (Dat./Abl.), ad legendum (Akk.).", "Infinitiv als Nominativ")
form("Bilde den Ablativ des Gerundiums von „scribere“ (durch Schreiben).", ["scribendo"],
     "Gerundium: scribendi (Gen.), scribendo (Dat./Abl.), scribendum (Akk. nach Präposition).", "-ndo")
form("Bilde den Akkusativ des Gerundiums von „audire“ (zum Hören; ad ___).", ["audiendum"],
     "i-Konjugation: -iendum. ad audiendum = zum Hören.", "-iendum")
form("Bilde das Gerundivum im Nominativ Singular maskulin von „laudare“.", ["laudandus"],
     "Gerundivum: Präsensstamm + -ndus, -nda, -ndum: laudandus.", "-ndus")
form("Bilde das Gerundivum im Nominativ Singular neutrum von „agere“.", ["agendum"],
     "e-Konjugation (konsonantisch): -endus, -a, -um: agendum.", "-endum")
mc("Was ist der Unterschied zwischen Gerundium und Gerundivum?", ["Das Gerundium ist ein Substantiv, das Gerundivum ein Adjektiv (passivisch).", "Das Gerundium ist passivisch, das Gerundivum aktivisch.",
                                                                  "Es gibt keinen Unterschied.", "Das Gerundivum hat keinen Nominativ."], 0,
   "Gerundium: Verbalsubstantiv (aktiv), Gerundivum: Verbaladjektiv mit passivischer Bedeutung; es richtet sich in KNG nach dem Bezugswort.", "Substantiv / Adjektiv")
mc("„Consilium urbis delendae“ bedeutet …", ["der Plan, die Stadt zu zerstören", "der Plan der zerstörenden Stadt", "der Plan einer zerstörten Stadt", "der Plan, dass die Stadt zerstört wurde"], 0,
   "Gerundivum in Attraktion: urbis delendae (Gen. Fem.) = „die Stadt zu zerstören“. Die wörtliche Deutung „der zu zerstörenden Stadt“ ist möglich.", "Gerundivum im Genitiv")
mc("„Pacis petendae causa legatos misit.“ Wie wird das übersetzt?", ["Um Frieden zu erbitten, schickte er Gesandte.", "Wegen der Bitte des Friedens schickte er Gesandte.",
                                                                    "Er schickte Gesandte, die den Frieden zerstörten.", "Er schickte Gesandte, weil er Frieden erbat."], 0,
   "causa / gratia + Genitiv des Gerundiums oder Gerundivums drückt den Zweck aus.", "causa = um zu")
mc("Welche Konstruktion nutzt man, um Zweck mit nd-Form auszudrücken?", ["ad + Akkusativ oder Genitiv + causa", "cum + Ablativ", "dum + Indikativ", "quamquam + Konjunktiv"], 0,
   "Zweck: ad legendum / ad libros legendos oder legendi causa / librorum legendorum causa.", "ad / causa")
mc("Welcher Ausdruck bedeutet „zum Lesen der Bücher“ (mit Gerundivum)?", ["ad libros legendos", "ad librorum legendi", "ad legendum libri", "legendi libros ad"], 0,
   "Gerundivum in Attraktion: ad libros legendos (Akkusativ Plural, KNG).", "Attraktion")
mc("Wie nennt man das Phänomen, dass bei transitiven Verben statt des Gerundiums + Objekt Gerundivum + Substantiv gebraucht wird?", ["Gerundivattraktion", "Participium coniunctum", "Attraktion des Relativs", "Prolepse"], 0,
   "Statt „legendi libros“ steht „librorum legendorum“ (Gerundivattraktion).", "Attraktion")
mc("„Ars bene vivendi“ ist …", ["die Kunst, gut zu leben", "die Kunst des gut Lebenden", "das gut gelebte Leben", "die Kunst, gut gelebt zu werden"], 0,
   "bene vivendi ist Gerundium im Genitiv, abhängig von ars.", "Gerundium")
mc("„Hoc dicens abiit.“ Wie wird das Participium coniunctum am besten übersetzt?", ["Indem er das sagte, ging er weg.", "Nachdem er das sagte, ging er weg.", "Weil er das sagen musste, ging er weg.", "Um das zu sagen, ging er weg."], 0,
   "PPA = gleichzeitig, modal: „Während/indem er das sagte, …“ (Pc, Bezugswort ist das Subjekt).", "dicens = indem er sagte")
mc("„Caesar, hostibus victis, in Galliam rediit.“ Ist das ein Pc oder ein Abl. abs.?", ["Abl. abs.; hostibus ist im Hauptsatz sonst nicht vertreten.", "Pc; hostibus ist Objekt.",
                                                                                      "Gerundivum.", "Dativus auctoris."], 0,
   "Das Bezugswort hostibus steht im Ablativ und ist im Hauptsatz nicht Satzglied: also Ablativus absolutus.", "Bezugswort")
short("Übersetze: „Caesar, Alesiam obsidens, auxilium exspectavit.“", ["Caesar erwartete Hilfe, während er Alesia belagerte", "Caesar erwartete, während er Alesia belagerte, Hilfe",
                                                                       "Caesar erwartete Hilfe, indem er Alesia belagerte", "Während Caesar Alesia belagerte, erwartete er Hilfe"],
      "Pc im PPA: obsidens bezieht sich auf das Subjekt Caesar und ist gleichzeitig.", "Pc")
short("Übersetze: „Marco absente nihil factum est.“", ["Als Marcus abwesend war, wurde nichts getan", "Während Marcus abwesend war, geschah nichts", "In Marcus' Abwesenheit wurde nichts getan",
                                                      "In Abwesenheit des Marcus wurde nichts getan", "Weil Marcus abwesend war, wurde nichts getan"],
      "Abl. abs. mit absens: „in Abwesenheit des Marcus“ oder temporal/kausal.", "absens")
tf("Ein Gerundivum kann auch ohne esse als Attribut („Dinge, die getan werden müssen“) verwendet werden.", True,
   "Richtig: res gerendae = Dinge, die getan werden müssen. Mit esse drückt es die Notwendigkeit/Verpflichtung als Prädikat aus.", "res gerendae")
mc("Was unterscheidet „res gestae“ von „res gerendae“?", ["res gestae = Taten, die getan wurden (PPP); res gerendae = Dinge, die getan werden müssen (Gerundivum)",
                                                                                      "beide bedeuten dasselbe", "res gestae = künftige Taten", "res gerendae = vergangene Taten"], 0,
   "PPP gestus = getan (vorzeitig); Gerundivum gerendus = zu tun, notwendig. Res gestae Divi Augusti = Tatenbericht des Augustus.", "Vergangenheit vs. Notwendigkeit")
cloze("Ergänze die richtige nd-Form: „Mia studium ___ (legere, Genitiv Gerundium) habet.“", [["legendi"]],
      "Gerundium im Genitiv, abhängig von studium: legendi.", "Genitiv", exact=True)
cloze("Ergänze die richtige nd-Form: „Libri ___ (legere, Gerundivum Nom. Pl. m.) sunt.“", [["legendi"]],
      "Gerundivum + sunt: Die Bücher müssen gelesen werden. libri legendi (Nom. Pl. m.).", "KNG", exact=True)
cloze("Ergänze die Konstruktion: „Hostes arma ___ (ponere, PPP Abl. Pl. n.), pacem petiverunt.“ (Abl. abs.)", [["positis"]],
      "armis positis = nachdem die Waffen niedergelegt worden waren (PPP, Abl. Pl. n.).", "PPP", exact=True)
order("Ordne die Schritte beim Übersetzen eines Ablativus absolutus.",
      ["Partizip und Bezugswort im Ablativ erkennen", "prüfen, ob das Bezugswort im Hauptsatz fehlt", "Zeitverhältnis des Partizips bestimmen",
       "Sinnrichtung wählen (temporal, kausal, konzessiv, modal)", "als Nebensatz oder Präpositionalausdruck übersetzen"],
      "Erkennen, absolut? Zeitverhältnis, Sinnrichtung, Übersetzung.", "Erkennen vor Übersetzen")
free("Übersetze und erkläre: „Mia, libro lecto, de Romanis multa didicit.“ Handelt es sich um ein Participium coniunctum oder einen Ablativus absolutus? Begründe.",
     "Nachdem das Buch gelesen worden war (Nachdem Mia das Buch gelesen hatte), lernte Mia vieles über die Römer. libro lecto ist ein Abl. abs., "
     "denn libro ist im Hauptsatz nicht Satzglied; das PPP lecto ist vorzeitig.",
     ["Abl. abs. erkannt", "Begründung (Bezugswort nicht im Hauptsatz)", "Vorzeitigkeit des PPP", "sinnvolle Übersetzung"])
free("Erkläre den Unterschied zwischen Participium coniunctum und Ablativus absolutus an je einem eigenen Beispielsatz.",
     "Pc: Das Partizip bezieht sich auf ein Satzglied, z. B. „Caesar milites exeuntes vidit.“ Abl. abs.: Bezugswort steht nur im Ablativ, z. B. „Hostibus victis Caesar rediit.“ "
     "Der Abl. abs. ist ein satzwertiger Ausdruck; das Bezugswort kommt im Hauptsatz nicht vor.",
     ["Pc bezieht sich auf ein Satzglied", "Abl. abs. ist unabhängig vom Hauptsatz", "zwei korrekte Beispielsätze"])


TOPICS += [
    {"id": "qformen", "name": "Deponentien, verba anomala, Pronomina und Komparation", "grade": "11/12"},
]

topic("qformen")
match("Ordne dem Deponens die Bedeutung zu.",
      [["loqui (loquor)", "sprechen"], ["sequi (sequor)", "folgen"], ["conari (conor)", "versuchen"], ["proficisci (proficiscor)", "aufbrechen"],
       ["pati (patior)", "erleiden, zulassen"]],
      "Deponentien haben passive Formen, aber aktive Bedeutung.", "passive Form, aktive Bedeutung")
match("Ordne die Stammformen dem Deponens zu.",
      [["hortor, hortari, hortatus sum", "ermahnen"], ["morior, mori, mortuus sum", "sterben"], ["utor, uti, usus sum", "benutzen"], ["nascor, nasci, natus sum", "geboren werden"]],
      "Das Perfekt wird mit dem PPP und sum gebildet, bedeutet aber aktiv (z. B. hortatus sum = ich habe ermahnt).", "PPP + sum")
mc("Wie wird „Marcus amicos hortatus est.“ übersetzt?", ["Marcus hat seine Freunde ermahnt.", "Marcus wurde von den Freunden ermahnt.", "Marcus wird die Freunde ermahnen.", "Marcus ermahnte sich selbst."], 0,
   "hortatus est ist Perfekt eines Deponens: passive Form, aktive Bedeutung.", "Deponens")
mc("„Mia amicam secuta est.“ Wie wird das Perfekt übersetzt?", ["Mia ist ihrer Freundin gefolgt.", "Mia wurde von der Freundin verfolgt.", "Mia folgt der Freundin.", "Mia wird der Freundin folgen."], 0,
   "sequi ist Deponens; secuta est (Fem.) = ist gefolgt.", "Deponens")
mc("Welcher Kasus steht nach „uti“ (benutzen)?", ["Ablativ", "Akkusativ", "Genitiv", "Dativ"], 0,
   "utor, fruor, fungor, vescor und potior verlangen den Ablativ: Marcus gladio utitur.", "Ablativ")
mc("Welche Deponentien verlangen den Ablativ?", ["uti, frui, fungi, vesci, potiri", "loqui, sequi, pati", "hortari, conari, mirari", "nasci, mori, proficisci"], 0,
   "Merkvers: utor, fruor, fungor, potior, vescor + Ablativ.", "utor, fruor, fungor, potior, vescor")
mc("Welches Verb ist ein Semideponens?", ["audere (audeo, ausus sum)", "loqui", "sequi", "uti"], 0,
   "Semideponentien haben im Präsensstamm aktive, im Perfekt passive Formen mit aktiver Bedeutung: audeo, ausus sum; gaudeo, gavisus sum; soleo, solitus sum; fido, fisus sum.", "Perfekt passiv")
tf("Das Perfekt von „sequi“ lautet „sequi sum“.", False,
   "Falsch. Das Perfekt wird aus dem PPP und sum gebildet: secutus sum (ich bin gefolgt).", "PPP + sum")
form("Bilde die 3. Person Plural Präsens von „sequi“.", ["sequuntur"],
     "sequor, sequeris, sequitur, sequimur, sequimini, sequuntur.", "wie regere (Passiv)")
form("Bilde die 3. Person Singular Imperfekt von „loqui“.", ["loquebatur"],
     "loquebar, loquebaris, loquebatur …", "-ebatur")
form("Bilde die 1. Person Singular Futur von „hortari“.", ["hortabor"],
     "a-Konjugation: hortabor, hortaberis, hortabitur …", "-bor")
form("Bilde die 3. Person Singular Perfekt von „conari“ (Maskulinum).", ["conatus est"],
     "PPP + est: conatus est.", "PPP + sum")
form("Bilde den Imperativ Singular von „sequi“.", ["sequere"],
     "Imperativ der Deponentien: sequere (Sg.), sequimini (Pl.).", "-re")
form("Bilde den Infinitiv Perfekt von „sequi“ (Maskulinum Singular, Akkusativ).", ["secutum esse"],
     "Infinitiv Perfekt des Deponens: PPP + esse: secutum esse.", "PPP + esse")
form("Bilde das Partizip Perfekt (Nominativ Singular maskulin) von „loqui“.", ["locutus"],
     "loquor, loqui, locutus sum. Das Partizip Perfekt der Deponentien hat aktive Bedeutung: „(nachdem er) gesprochen (hatte)“.", "dritte Stammform")
form("Bilde die 3. Person Singular Konjunktiv Imperfekt von „uti“.", ["uteretur"],
     "Konjunktiv Imperfekt: Infinitiv + Endung: uteretur.", "Infinitiv + -tur")
form("Bilde das Partizip Präsens Aktiv (Nominativ Singular) von „sequi“.", ["sequens"],
     "Deponentien haben ein PPA mit aktiver Bedeutung: sequens, sequentis.", "-ens")
form("Bilde die 3. Person Plural Imperfekt von „ire“.", ["ibant"],
     "ire: ibam, ibas, ibat, ibamus, ibatis, ibant.", "-ib-")
form("Bilde die 3. Person Singular Futur von „ire“.", ["ibit"],
     "ire: ibo, ibis, ibit, ibimus, ibitis, ibunt.", "-bo")
form("Bilde die 3. Person Singular Perfekt von „velle“.", ["voluit"],
     "velle: volo, velle, volui.", "volui")
form("Bilde den Imperativ Plural von „nolle“ (verneinter Befehl: „Habt keine Angst!“, nolite timere).", ["nolite"],
     "noli (Sg.), nolite (Pl.) + Infinitiv bilden das Verbot.", "noli-")
form("Bilde die 3. Person Singular Imperfekt von „ferre“.", ["ferebat"],
     "ferre: ferebam, ferebas, ferebat … (regelmäßig im Imperfekt).", "-ebat")
form("Bilde die 3. Person Singular Perfekt von „fieri“ (Maskulinum).", ["factus est"],
     "fieri: fio, fieri, factus sum.", "factus sum")
form("Bilde die 1. Person Plural Präsens von „posse“.", ["possumus"],
     "posse: possum, potes, potest, possumus, potestis, possunt.", "pot- + sum")
mc("Welche Form ist „fit“?", ["3. Person Singular Präsens von fieri (er wird, es geschieht)", "3. Person Singular Präsens von facere", "Infinitiv von fieri",
                              "3. Person Singular Perfekt von ferre"], 0,
   "fieri ist Passiv zu facere im Präsens-, Imperfekt- und Futurstamm: fit = es geschieht, es wird gemacht.", "fieri")
mc("Was bedeutet „volumus“?", ["wir wollen", "wir wollen lieber", "wir wollen nicht", "wir fliegen"], 0,
   "velle: volo, vis, vult, volumus, vultis, volunt.", "velle")
mc("Was bedeutet „nolumus“?", ["wir wollen nicht", "wir wollen", "wir wollen lieber", "wir können nicht"], 0,
   "nolle = non velle: nolo, non vis, non vult, nolumus, non vultis, nolunt.", "non velle")
mc("Welche Bedeutung hat „fertur“ in „Fertur Romulus urbem condidisse.“?", ["Man sagt, Romulus habe die Stadt gegründet.", "Romulus trägt die Stadt.", "Romulus wird die Stadt bringen.", "Romulus ist getragen worden."], 0,
   "fertur (+ NcI) = man erzählt, es heißt. Passiv von ferre: ferre, ferri.", "NcI")
mc("Welches Stammformenpaar stimmt für „ire“?", ["eo, ire, ii (ivi), itum", "eo, ire, eui, etum", "eo, esse, fui", "eo, eri, itus sum"], 0,
   "ire: eo, ire, ii (selten ivi), itum. Komposita: abire, exire, redire, transire.", "Perfekt ii")
mc("Wie lautet der Imperativ Singular von „ire“?", ["i", "ite", "ito", "ei"], 0,
   "ire: i (Sg.), ite (Pl.). Bekannt: „Ite, missa est.“", "i")
mc("Wie lautet der Genitiv Singular von „ille“?", ["illius", "illi", "illis", "illorum"], 0,
   "Pronomen: Genitiv Singular auf -ius für alle Geschlechter (illius, huius, eius, ipsius, ...).", "-ius")
mc("Wie lautet der Dativ Singular von „hic, haec, hoc“?", ["huic", "hui", "huius", "hunc"], 0,
   "hic: huius (Gen.), huic (Dat.), hunc/hanc/hoc (Akk.).", "huic")
form("Bilde den Genitiv Singular von „ipse“.", ["ipsius"],
     "ipse, ipsa, ipsum: Genitiv ipsius, Dativ ipsi.", "-ius")
form("Bilde den Nominativ Singular feminin von „idem“ (dieselbe).", ["eadem"],
     "idem, eadem, idem.", "eadem")
form("Bilde den Genitiv Singular von „qui, quae, quod“.", ["cuius"],
     "qui: cuius (Gen.), cui (Dat.), quem/quam/quod (Akk.), quo/qua/quo (Abl.).", "cuius")
mc("Was bedeutet „quidam“?", ["ein gewisser, irgendein (bestimmter)", "jeder", "niemand", "keiner von beiden"], 0,
   "quidam, quaedam, quoddam = ein gewisser. aliquis = irgendeiner. quisque = jeder. uterque = jeder von beiden.", "ein gewisser")
mc("Was bedeutet „quisque“?", ["jeder (einzelne)", "irgendeiner", "niemand", "keiner von beiden"], 0,
   "quisque steht oft beim Superlativ („optimus quisque = gerade die Besten“) oder mit Reflexivum (suum cuique).", "suum cuique")
mc("Welches Pronomen steht in „si ___ venerit“ (wenn jemand kommt)?", ["quis", "aliquis", "quidam", "quisque"], 0,
   "Nach si, nisi, ne, num steht quis statt aliquis: „Si quis venerit …“ (Wenn jemand kommt …).", "nach si")
mc("Welche Form passt: „Ne ___ hoc audiat!“ (damit niemand das hört)", ["quis", "aliquis", "nemo", "quidam"], 0,
   "Auch nach ne steht quis: ne quis = damit niemand.", "ne quis")
mc("Wie lautet der Genitiv Singular von „nemo“?", ["nullius", "nemonis", "neminis", "nemini"], 0,
   "nemo hat keinen eigenen Genitiv; man verwendet nullius (Gen.), nemini (Dat.), neminem (Akk.), nullo (Abl.).", "nullius")
form("Bilde den Komparativ (Nominativ Singular maskulin) von „dulcis“.", ["dulcior"],
     "Komparativ: Stamm + -ior: dulcior, dulcius (n.).", "-ior")
form("Bilde den Superlativ (Nominativ Singular maskulin) von „facilis“.", ["facillimus"],
     "facilis, difficilis, similis, dissimilis, gracilis, humilis bilden den Superlativ auf -limus.", "-illimus")
form("Bilde den Superlativ (Nominativ Singular maskulin) von „miser“.", ["miserrimus"],
     "Adjektive auf -er bilden den Superlativ mit -rimus: miserrimus, pulcherrimus, acerrimus.", "-rimus")
form("Bilde den Superlativ (Nominativ Singular maskulin) von „bonus“.", ["optimus"],
     "bonus – melior – optimus; malus – peior – pessimus; magnus – maior – maximus; parvus – minor – minimus.", "unregelmäßig")
form("Bilde den Genitiv Singular von „melior“.", ["melioris"],
     "Komparative werden nach der 3. Deklination dekliniert: melior, melioris.", "-oris")
form("Bilde das Adverb im Superlativ von „fortis“.", ["fortissime"],
     "fortiter – fortius – fortissime. Adverb im Superlativ endet auf -e.", "-e")
mc("Wie lautet der Komparativ des Adverbs „male“?", ["peius", "pessime", "peior", "malius"], 0,
   "male – peius – pessime.", "male-peius")
mc("Welche Bedeutung hat „plus“ im Komparativ von „multus“ (Neutrum Singular)?", ["mehr", "am meisten", "viel", "weniger"], 0,
   "multus – plus (Neutr.) – plurimus. plus steht meist mit dem Genitiv: plus pecuniae = mehr Geld.", "plus + Genitiv")
tf("„Quam“ + Superlativ bedeutet „so … wie möglich“.", True,
   "quam celerrime = so schnell wie möglich; quam plurimi = möglichst viele.", "quam + Superlativ")
cloze("Ergänze die Steigerung: magnus – ___ – maximus; parvus – minor – ___.", [["maior"], ["minimus"]],
      "Unregelmäßige Steigerung: magnus – maior – maximus; parvus – minor – minimus.", "Komparativ, Superlativ", exact=True)
free("Erkläre, warum „loqui“ ein Deponens heißt und worauf man beim Übersetzen des Perfekts achten muss. Bilde ein Beispiel mit „hortari“.",
     "Deponentien haben passive Formen, aber aktive Bedeutung (sie haben das Passiv „abgelegt“, lat. deponere). Das Perfekt wird mit dem PPP und sum gebildet und aktiv übersetzt: "
     "„Marcus amicos hortatus est“ = Marcus hat seine Freunde ermahnt (nicht: wurde ermahnt).",
     ["passive Form, aktive Bedeutung", "Perfekt = PPP + sum, aktive Übersetzung", "korrekter Beispielsatz"])
free("Übersetze: „Quisque suo modo, sed omnes uno consensu laudaverunt, quod amicus, qui paucis verbis usus erat, tamen multa dixerat.“ Erkläre dabei quisque und den Kasus nach usus erat.",
     "Jeder auf seine Weise, aber alle lobten einmütig, dass der Freund, der nur wenige Worte gebraucht hatte, dennoch vieles gesagt hatte. quisque = jeder (einzelne); "
     "usus erat steht von uti + Ablativ (paucis verbis).",
     ["Übersetzung sinnvoll", "quisque erklärt", "Ablativ nach uti erkannt", "Plusquamperfekt eines Deponens richtig übersetzt"])


TOPICS += [
    {"id": "qstil", "name": "Stilmittel, Rhetorik und Metrik", "grade": "11/12"},
]

topic("qstil")
match("Ordne dem Stilmittel das passende Beispiel zu.",
      [["Alliteration", "Fortes fortuna adiuvat. (Terenz)"], ["Asyndeton und Trikolon", "Veni, vidi, vici. (Caesar, nach Sueton)"],
       ["Anapher", "O tempora, o mores! (Cicero)"], ["Rhetorische Frage", "Quo usque tandem abutere, Catilina, patientia nostra? (Cicero)"]],
      "Alliteration: gleicher Anlaut (f). Asyndeton: Aufzählung ohne Konjunktion; Trikolon: dreigliedrig. Anapher: Wiederholung am Satzanfang (o … o …). Rhetorische Frage: Frage ohne Antwortabsicht.", "Anlaut, Wiederholung, Frage")
match("Ordne den Fachbegriff der Definition zu.",
      [["Polysyndeton", "Verbindung mit gehäuftem „et … et … et“"], ["Asyndeton", "Aufzählung ohne Konjunktion"], ["Chiasmus", "Überkreuzstellung (A B B A)"],
       ["Parallelismus", "gleiche Satzgliedfolge (A B A B)"], ["Hyperbaton", "Trennung zusammengehöriger Wörter"]],
      "Wichtige Begriffe der Stilistik; die Struktur lässt sich oft mit Buchstaben darstellen (A B B A).", "Struktur")
mc("Welches Stilmittel liegt in „Pacem amamus, timemus bellum.“ vor?", ["Chiasmus", "Parallelismus", "Anapher", "Hendiadyoin"], 0,
   "Objekt (pacem) – Verb (amamus) – Verb (timemus) – Objekt (bellum): A B B A, also Überkreuzstellung.", "A B B A")
mc("Welches Stilmittel liegt in „Ars longa, vita brevis.“ vor?", ["Parallelismus (und Antithese longa/brevis)", "Chiasmus", "Hyperbaton", "Ellipse"], 0,
   "ars longa / vita brevis: Substantiv + Adjektiv in gleicher Reihenfolge, inhaltlich ein Gegensatz.", "A B A B")
mc("Welches Stilmittel liegt in „Veni, vidi, vici.“ vor?", ["Asyndeton und Trikolon", "Polysyndeton", "Chiasmus", "Hyperbel"], 0,
   "Drei Glieder ohne Konjunktion: Trikolon + Asyndeton. Zusätzlich Alliteration auf v-.", "drei Glieder")
mc("Welches Stilmittel liegt in „Fortes fortuna adiuvat.“ vor?", ["Alliteration", "Chiasmus", "Polysyndeton", "Oxymoron"], 0,
   "Zwei Wörter mit gleichem Anlaut (f): Alliteration.", "Anlaut")
mc("Welches Stilmittel liegt in „O tempora, o mores!“ vor?", ["Anapher mit Exclamatio (Ausruf)", "Chiasmus", "Litotes", "Hyperbaton"], 0,
   "o wird am Anfang beider Teile wiederholt: Anapher; zugleich ein Ausruf (Exclamatio). Cicero, Catilinarische Rede 1,2.", "Wiederholung am Anfang")
mc("Welches Stilmittel liegt in „Magno me metu liberabis.“ (Cicero) vor?", ["Hyperbaton (magno … metu)", "Anapher", "Asyndeton", "Hendiadyoin"], 0,
   "Adjektiv und Substantiv (magno … metu) werden durch me getrennt; das hebt „großer Furcht“ hervor.", "getrennte Wörter")
mc("Welches Stilmittel liegt in „concordia discors“ (Horaz) vor?", ["Oxymoron", "Pleonasmus", "Alliteration", "Parallelismus"], 0,
   "Zwei sich widersprechende Begriffe: „zwieträchtige Eintracht“. Auch festina lente (Eile mit Weile) ist ein Oxymoron.", "Widerspruch")
mc("Welches Stilmittel liegt in „Non vitae, sed scholae discimus“ (Seneca, kritisch gemeint) vor?", ["Antithese", "Euphemismus", "Anapher", "Klimax"], 0,
   "non … sed: Gegenüberstellung von Gegensätzen (vitae/scholae). Seneca beklagt damit, dass der Unterricht dem Leben nicht dient.", "non … sed")
mc("Welches Stilmittel liegt in „Marcus leo in proelio fuit.“ vor?", ["Metapher", "Vergleich", "Hyperbel", "Ironie"], 0,
   "Marcus wird mit einem Löwen gleichgesetzt (ohne „wie“): Metapher. Mit ut oder velut wäre es ein Vergleich.", "ohne „wie“")
mc("Welches Stilmittel liegt in „Milies te monui.“ (Ich habe dich tausendmal ermahnt) vor?", ["Hyperbel", "Litotes", "Euphemismus", "Antithese"], 0,
   "Starke Übertreibung zur Betonung: Hyperbel.", "Übertreibung")
mc("Welches Stilmittel liegt in „non sine periculo“ (nicht ohne Gefahr) vor?", ["Litotes", "Hyperbel", "Anapher", "Parallelismus"], 0,
   "Litotes: Bejahung durch Verneinung des Gegenteils (non sine periculo = mit großer Gefahr).", "Verneinung")
mc("Welches Stilmittel liegt in „Fama volat.“ (Fama personifiziert) vor?", ["Personifikation", "Hendiadyoin", "Asyndeton", "Chiasmus"], 0,
   "Ein Abstraktum (Gerücht) handelt wie ein Lebewesen: Personifikation (Vergil, Aeneis 4).", "Abstraktum lebendig")
mc("Welches Stilmittel liegt in „Vivere desiit.“ (statt „mortuus est“) vor?", ["Euphemismus", "Hyperbel", "Ironie", "Litotes"], 0,
   "Euphemismus: Beschönigung (er hat aufgehört zu leben statt er ist gestorben).", "Beschönigung")
mc("Welches Stilmittel liegt in „quadrupedante putrem sonitu quatit ungula campum“ (Vergil, Aen. 8,596) in erster Linie vor?", ["Klangmalerei (Onomatopoesie)", "Chiasmus", "Anapher", "Oxymoron"], 0,
   "Der Rhythmus und die Lautfolge des Verses ahmen den Hufschlag nach.", "Hufschlag")
mc("Was beschreibt eine Klimax?", ["Steigerung von Glied zu Glied", "Wiederholung am Satzanfang", "Auslassung eines Satzgliedes", "Gegensatz zweier Begriffe"], 0,
   "Klimax: Aufzählung mit Steigerung, z. B. „Primum Romani, deinde Italici, tum omnes populi“.", "Steigerung")
mc("Was beschreibt ein Hendiadyoin?", ["Ein Begriff wird durch zwei beigeordnete Wörter ausgedrückt (z. B. „vis et impetus“).", "Eine Aussage wird verneint.", "Zwei Wörter werden vertauscht.", "Ein Wort wird weggelassen."], 0,
   "Hendiadyoin = „eins durch zwei“: z. B. pateris libamus et auro = mit Schalen und Gold, gemeint: mit goldenen Schalen.", "eins durch zwei")
mc("Was ist eine Ellipse?", ["Auslassung eines leicht ergänzbaren Satzgliedes", "Wiederholung eines Wortes", "Umstellung der Wortfolge", "Aufzählung in drei Gliedern"], 0,
   "z. B. „Ubi bene, ibi patria.“ (ergänze: est). Das Verb esse fehlt oft.", "Auslassung")
mc("Was ist eine Apostrophe?", ["Anrede einer abwesenden Person oder einer Sache", "Hinzufügung eines Zusatzes", "Auslassung einer Silbe", "Verdopplung eines Konsonanten"], 0,
   "Apostrophe: Hinwendung an Abwesende, Götter oder Abstraktes: „O Fortuna!“", "Anrede")
mc("Was ist ein Trikolon?", ["Dreigliedrige Reihung", "Dreifache Verneinung", "Dreifache Alliteration", "Dreifache Frage"], 0,
   "Trikolon: drei gleichgebaute Glieder, oft mit Steigerung (Trikolon crescens).", "drei")
mc("Welche Wirkung hat ein Asyndeton meist?", ["Schnelligkeit und Dynamik", "Ruhe und Gelassenheit", "Ironie", "Gelehrsamkeit"], 0,
   "Fehlende Verbindungswörter lassen das Geschehen rasch und knapp erscheinen: veni, vidi, vici.", "Tempo")
mc("Welche Wirkung hat ein Polysyndeton meist?", ["Fülle, Feierlichkeit, Nachdruck", "Knappheit", "Spott", "Verneinung"], 0,
   "Häufung von et/que/atque verstärkt die Vielzahl und verlangsamt den Redefluss.", "viele „und“")
tf("Eine Metapher wird im Lateinischen immer durch „velut“ oder „ut“ gekennzeichnet.", False,
   "Falsch. Das ist beim Vergleich der Fall. Eine Metapher steht ohne Vergleichswort: „Marcus leo est.“", "Vergleich vs. Metapher")
tf("Der Chiasmus ist die Überkreuzstellung zusammengehöriger Satzglieder (A B B A).", True,
   "Richtig: nach dem griechischen Buchstaben Chi (X) benannt.", "X")
short("Wie heißt das Stilmittel der Wiederholung desselben Wortes am Satzanfang aufeinanderfolgender Sätze oder Glieder?", ["Anapher"],
      "Anapher: z. B. O tempora, o mores! oder „Nihil … nihil … nihil“.", "ana- = zurück, hinauf")
short("Wie heißt das Stilmittel der Aufzählung ohne Konjunktion („veni, vidi, vici“)?", ["Asyndeton"],
      "Asyndeton = unverbunden.", "a- = ohne")
short("Wie heißt das Stilmittel der Frage ohne Antwortabsicht („Quis dubitat?“)?", ["rhetorische Frage", "Rhetorische Frage"],
      "Die Antwort ist schon klar (hier: niemand).", "keine Antwort erwartet")
mc("Wozu setzt Cicero in seinen Reden häufig Stilmittel ein?", ["um die Zuhörer zu überzeugen und emotional zu beeinflussen", "um den Text zu verschlüsseln", "um Zeilen zu füllen", "um Fehler zu vermeiden"], 0,
   "Rhetorische Mittel (ars rhetorica) dienen docere, delectare, movere: belehren, erfreuen, bewegen.", "docere, delectare, movere")
mc("Wie viele Hebungen hat ein daktylischer Hexameter?", ["sechs", "fünf", "vier", "zwölf"], 0,
   "Hexameter: sechs Versfüße (Daktylen oder Spondeen), der fünfte meist Daktylus, der sechste zweisilbig.", "hexa = sechs")
mc("Welche Versfüße können im Hexameter vorkommen?", ["Daktylus (– u u) und Spondeus (– –)", "Jambus (u –) und Trochäus (– u)", "nur Daktylus", "Anapäst (u u –)"], 0,
   "Der Hexameter besteht aus Daktylen und Spondeen; der fünfte Fuß ist meist ein Daktylus, der sechste ein Spondeus oder Trochäus.", "– u u / – –")
mc("Welches Epos ist im Hexameter verfasst?", ["Vergils Aeneis", "Caesars Bellum Gallicum", "Ciceros Catilinarische Reden", "Plinius' Briefe"], 0,
   "Vergil, Ovid (Metamorphosen), Lukrez und Horaz (Satiren) nutzen den Hexameter. Caesar, Cicero und Plinius schreiben Prosa.", "Epos")
mc("Aus welchen Versen besteht ein elegisches Distichon?", ["Hexameter und Pentameter", "zwei Hexametern", "Hendekasyllaben", "Senaren"], 0,
   "Distichon = Zweizeiler aus Hexameter und Pentameter; typisch für Elegie und Epigramm (Ovid, Martial, Catull).", "Hexameter + Pentameter")
mc("Welche Besonderheit hat der Pentameter?", ["feste Zäsur in der Mitte, zwei gleich lange Hälften", "sechs gleichförmige Daktylen", "elf Silben", "keine Zäsur"], 0,
   "Der Pentameter besteht aus zwei Hälften zu je 2½ Füßen mit fester Mittelzäsur.", "Mittelzäsur")
mc("Welches Metrum verwendet Catull oft in seinen Gedichten (z. B. carmen 5)?", ["Hendekasyllabus", "Hexameter", "Senar", "Pentameter allein"], 0,
   "Hendekasyllabus (Elfsilbler) für Catulls Kleinformen, z. B. „Vivamus, mea Lesbia, atque amemus“.", "Elfsilbler")
mc("Ist die erste Silbe von „arma“ lang oder kurz?", ["lang durch Position (zwei Konsonanten, r und m)", "kurz", "lang von Natur", "unbestimmt"], 0,
   "Ein kurzer Vokal vor zwei oder mehr Konsonanten wird in der Metrik als lang gemessen (Positionslänge).", "Vokal vor zwei Konsonanten")
mc("Wie wird ein Diphthong (ae, oe, au) in der Metrik gemessen?", ["lang", "kurz", "wie ein Konsonant", "gar nicht"], 0,
   "Diphthonge sind von Natur aus lang.", "ae, au, oe")
mc("Was ist eine Elision?", ["Ausfall eines auslautenden Vokals (oder Vokal + m) vor Vokal im folgenden Wort", "Verlängerung einer Silbe", "Pause im Vers", "Wiederholung einer Silbe"], 0,
   "Beispiel: monstr(um) horrendum wird als monstr’ horrendum gemessen.", "Auslaut vor Vokal")
mc("Was ist eine Zäsur?", ["Wortende innerhalb eines Versfußes", "Wortende am Versfußende", "Ende des Verses", "Silbenverlängerung"], 0,
   "Zäsur: Einschnitt im Vers durch Wortende mitten im Fuß. Beim Hexameter ist die Penthemimeres (nach der 5. Halbsilbe) am häufigsten.", "mitten im Fuß")
mc("Was bezeichnet ein Enjambement?", ["Satzfortsetzung über das Versende hinaus", "Wiederholung eines Verses", "Verkürzung eines Verses", "Reim"], 0,
   "Enjambement: Der Satz läuft in den nächsten Vers weiter; der Inhalt wird so betont oder gedehnt.", "Zeilensprung")
mc("Welches Stilmittel und welche Konstruktion zeigt „Odi et amo. Quare id faciam, fortasse requiris?“ (Catull 85)?", ["Antithese (odi – amo) und indirekte Frage (quare id faciam)", "Chiasmus und Gerundivum", "Anapher und Abl. abs.", "Litotes und AcI"], 0,
   "odi/amo = Gegensatz (Antithese). faciam steht im Konjunktiv der Frage: „Du fragst vielleicht, warum ich das tue.“", "Gegensatz und Konjunktiv")
cloze("Ergänze die Fachbegriffe: Der Satz „Veni, vidi, vici“ enthält ein ___ (Aufzählung ohne Konjunktion) und ein ___ (Dreierreihe).", [["Asyndeton"], ["Trikolon"]],
      "Asyndeton = ohne Verbindung; Trikolon = dreigliedrig.", "a- ohne; tri- drei", exact=True)
cloze("Ergänze: Der Vers besteht aus sechs Füßen und heißt ___; der Zweizeiler aus Hexameter und Pentameter heißt ___.", [["Hexameter"], ["Distichon"]],
      "Hexameter: sechs Füße; Distichon (elegisches Distichon): Hexameter + Pentameter.", "hexa; di-", exact=True)
mc("Ein Sprecher sagt nach einem offensichtlichen Fehlschlag: „Praeclarum consilium!“ Welches Stilmittel liegt vor?", ["Ironie", "Euphemismus", "Litotes", "Klimax"], 0,
   "Ironie: Das Gemeinte ist das Gegenteil des Gesagten („Was für ein glänzender Plan!“ = ein schlechter Plan).", "Gegenteil gemeint")
mc("Was ist ein Pleonasmus?", ["überflüssige oder verstärkende Häufung gleichbedeutender Wörter", "Auslassung eines Wortes", "Gegensatz zweier Wörter", "Wiederholung am Satzende"], 0,
   "z. B. „ut ita dicam“ oder „sua sponte ipse“: Das Gemeinte wird doppelt betont.", "Überfluss")
tf("Eine Elision kommt in der lateinischen Dichtung nur innerhalb eines Wortes vor.", False,
   "Falsch. Eine Elision entsteht zwischen zwei Wörtern: Auslautender Vokal (oder Vokal + m) fällt vor einem Vokal oder h aus.", "zwischen Wörtern")
short("Wie heißt das Stilmittel der Übertreibung („Milies te monui“)?", ["Hyperbel"],
      "Hyperbel: starke Übertreibung zur Betonung.", "hyper = über")
order("Ordne die Schritte einer Verscanalyse (Hexameter).",
      ["Elisionen markieren", "Silbenlängen bestimmen (Natur- und Positionslänge)", "Versfüße abgrenzen", "Zäsur(en) einzeichnen", "Besonderheiten (Stilmittel, Enjambement) deuten"],
      "Reihenfolge: Elisionen, Quantitäten, Füße, Zäsuren, Deutung.", "Elision zuerst")
free("Nenne drei Stilmittel aus der lateinischen Literatur mit je einem lateinischen oder deutschen Beispiel und beschreibe deren Wirkung.",
     "Z. B. Anapher („O tempora, o mores!“ – Nachdruck), Asyndeton („Veni, vidi, vici“ – Tempo), Antithese („Odi et amo“ – innerer Widerspruch), Alliteration, Chiasmus, Hyperbaton. "
     "Jeweils mit kurzer Wirkung: betonen, beschleunigen, Gegensatz verdeutlichen.",
     ["drei Stilmittel richtig benannt", "passende Beispiele", "Wirkung erklärt"])
free("Analysiere den Satz „Fortes fortuna adiuvat“ (Terenz) hinsichtlich Wortstellung und Klang. Was soll damit ausgesagt werden?",
     "Das Objekt (fortes) steht vorn, das Subjekt (fortuna) folgt; beide beginnen mit f (Alliteration). Aussage: Das Glück hilft den Mutigen; der Satz klingt eingängig und sprichwörtlich.",
     ["Wortstellung erkannt (Objekt vor Subjekt)", "Alliteration genannt", "Aussage erklärt"])


TOPICS += [
    {"id": "qautoren", "name": "Autoren, Gattungen und Texterschließung", "grade": "11/12"},
]

topic("qautoren")
match("Ordne dem Autor das bekannte Werk zu.",
      [["Caesar", "Commentarii de bello Gallico"], ["Cicero", "Catilinarische Reden"], ["Ovid", "Metamorphosen"], ["Seneca", "Epistulae morales ad Lucilium"],
       ["Plinius der Jüngere", "Briefe (u. a. über den Vesuvausbruch)"]],
      "Caesar schrieb über den Gallischen Krieg, Cicero hielt 63 v. Chr. Reden gegen Catilina, Ovid erzählt Verwandlungsmythen, Seneca schrieb Briefe an Lucilius, Plinius berichtet vom Ausbruch des Vesuv (79 n. Chr.).", "Werk zum Autor")
match("Ordne dem Autor die Gattung zu.",
      [["Phaedrus", "Fabel"], ["Martial", "Epigramm"], ["Catull", "Lyrik (Liebes- und Spottgedichte)"], ["Nepos", "Biografie"], ["Cicero", "Rede und Philosophie"]],
      "Phaedrus dichtet Fabeln in Senaren, Martial pointierte Epigramme, Catull persönliche Lyrik, Nepos schreibt Lebensbeschreibungen großer Männer, Cicero ist Redner und Philosoph.", "Gattung")
match("Ordne die Gattung der Beschreibung zu.",
      [["Epos", "langes Erzählgedicht im Hexameter"], ["Epigramm", "kurzes pointiertes Gedicht"], ["Fabel", "kurze Tiererzählung mit Lehre"], ["Historiografie", "Darstellung der Geschichte"],
       ["Satire", "spöttische Zeitkritik"]],
      "Gattungen unterscheiden sich in Form, Umfang und Absicht.", "Merkmale")
mc("Welche Aussage über Caesars Bellum Gallicum trifft zu?", ["Es ist ein Bericht in Prosa, in dem Caesar in der dritten Person von seinen Feldzügen erzählt.", "Es ist ein Epos in Hexametern.",
                                                              "Es ist eine Sammlung von Fabeln.", "Es ist eine Gedichtsammlung über die Liebe."], 0,
   "Caesar schreibt in der dritten Person („Caesar … fecit“), sachlich wirkend. Dahinter steht Rechtfertigung und politische Selbstdarstellung.", "dritte Person")
short("Übersetze den Anfang: „Gallia est omnis divisa in partes tres.“ (Caesar, Bellum Gallicum 1,1)", ["Gallien ist insgesamt in drei Teile geteilt", "Ganz Gallien ist in drei Teile geteilt",
                                                                                                    "Gallien in seiner Gesamtheit ist in drei Teile geteilt"],
      "omnis ist hier Teil des Subjekts: Gallia omnis = ganz Gallien. divisa est = ist geteilt (Zustandspassiv).", "omnis")
short("Übersetze: „Quo usque tandem abutere, Catilina, patientia nostra?“ (Cicero, Cat. 1,1)", ["Wie lange noch, Catilina, wirst du unsere Geduld missbrauchen",
                                                                                              "Wie lange noch willst du, Catilina, unsere Geduld missbrauchen",
                                                                                              "Wie lange noch, Catilina, willst du unsere Geduld missbrauchen",
                                                                                              "Wie lange noch wirst du, Catilina, unsere Geduld missbrauchen"],
      "abutere ist 2. Person Singular von abuti (Deponens, verlangt den Ablativ: patientia nostra).", "abuti + Ablativ")
mc("Was ist die Besonderheit der Catilinarischen Reden?", ["Cicero warnt als Konsul vor einer Verschwörung (63 v. Chr.).", "Cicero verteidigt Catilina.", "Sie schildern den Gallischen Krieg.", "Sie sind Gedichte über die Liebe."], 0,
   "Als Konsul deckt Cicero die Umsturzpläne des Catilina auf. Die erste Rede hielt er im Senat.", "63 v. Chr.")
mc("Wie ist eine antike Gerichtsrede klassisch gegliedert?", ["exordium – narratio – argumentatio – peroratio", "peroratio – exordium – narratio", "narratio – exordium – argumentatio", "argumentatio – exordium – narratio – peroratio"], 0,
   "Einleitung (exordium), Sachverhalt (narratio), Beweisführung (argumentatio), Schluss (peroratio).", "Einleitung bis Schluss")
order("Ordne die Teile einer klassischen Rede.", ["exordium (Einleitung)", "narratio (Sachverhaltsdarstellung)", "argumentatio (Beweisführung)", "peroratio (Schluss)"],
      "Die Reihenfolge wurde in der antiken Rhetorik schulmäßig gelehrt und von Cicero genutzt.", "Einleitung bis Schluss")
mc("Welche Aufgabe verfolgt der Redner nach antiker Auffassung?", ["docere, delectare, movere (belehren, erfreuen, bewegen)", "nur belehren", "nur unterhalten", "nur verurteilen"], 0,
   "Cicero nennt als officia oratoris: probare, delectare, flectere / docere, delectare, movere.", "drei Aufgaben")
mc("Welche Aussage über Catull stimmt?", ["Er schreibt persönliche Gedichte, u. a. über seine Geliebte „Lesbia“.", "Er schreibt Geschichtswerke.", "Er verfasst Reden im Senat.", "Er schreibt Fabeln in Prosa."], 0,
   "Catull (ca. 84–54 v. Chr.) dichtet in verschiedenen Metren, besonders im Hendekasyllabus, über Liebe, Freundschaft und Spott.", "Lesbia")
short("Übersetze: „Odi et amo.“ (Catull, carmen 85)", ["Ich hasse und ich liebe", "Ich hasse und liebe"],
      "odi = ich hasse; amo = ich liebe. Das berühmte Distichon beschreibt widerstreitende Gefühle.", "odi, amo")
mc("Welche Aussage über Martial ist richtig?", ["Er schreibt kurze pointierte Epigramme, oft mit Spott über Menschen.", "Er schreibt Epen über Rom.", "Er hält Gerichtsreden.", "Er verfasst nur Tragödien."], 0,
   "Martials Epigramme (ca. 86–102 n. Chr.) leben von einer Pointe am Ende.", "Pointe")
short("Übersetze: „Non est vivere, sed valere vita est.“ (Martial 6,70)", ["Leben bedeutet nicht nur leben, sondern gesund sein", "Nicht Leben ist Leben, sondern Gesundsein",
                                                                          "Leben ist nicht nur leben, sondern gesund sein", "Leben ist nicht nur Atmen, sondern Gesundsein"],
      "vivere und valere stehen im Gegensatz: Leben heißt nicht nur am Leben sein, sondern gesund sein.", "valere = gesund sein")
mc("Was ist über Nepos bekannt?", ["Er schrieb Biografien berühmter Männer (De viris illustribus), z. B. über Hannibal und Miltiades.", "Er verfasste Metamorphosen.", "Er dichtete Elegien.", "Er schrieb Tragödien."], 0,
   "Cornelius Nepos (ca. 100–24 v. Chr.) gilt als Schulautor mit einfacher Sprache.", "Lebensbeschreibungen")
mc("Welche Aussage über Ovids „Metamorphosen“ stimmt?", ["Sie erzählen in Hexametern Verwandlungsmythen von der Weltentstehung bis zur Gegenwart des Dichters.", "Sie sind ein Geschichtswerk in Prosa.",
                                                         "Sie sind Reden gegen Verres.", "Sie sind Fabeln."], 0,
   "15 Bücher, etwa 250 Mythen; eine zentrale Quelle für antike Mythologie (u. a. Pyramus und Thisbe, Daphne, Narziss).", "Verwandlung")
mc("Wohin wurde Ovid im Jahr 8 n. Chr. verbannt?", ["nach Tomis am Schwarzen Meer", "nach Alexandria", "nach Karthago", "nach Athen"], 0,
   "Augustus verbannte Ovid wegen eines „Gedichts und eines Fehlers“ (carmen et error); im Exil entstanden Tristia und Epistulae ex Ponto.", "Schwarzes Meer")
short("Übersetze: „Tempus edax rerum.“ (Ovid, Metamorphosen 15,234)", ["Die Zeit, die alles verzehrt", "Die Zeit, die alles zernagt", "Die Zeit, die Dinge verzehrende", "Die alles verzehrende Zeit",
                                                                       "Die Zeit, Verzehrerin der Dinge"],
      "edax = gefräßig; rerum Genitiv Plural: „die Zeit, die alles verzehrt“.", "edax")
mc("Was ist typisch für Phaedrus?", ["Er überträgt Fabeln im Stil Äsops in Verse (Senare).", "Er schreibt Gerichtsreden.", "Er verfasst Geschichtswerke über Rom.", "Er schreibt Liebeselegien."], 0,
   "Phaedrus (ca. 15 v.–50 n. Chr.) war ein freigelassener Sklave; seine Fabeln kritisieren oft Macht und Willkür.", "Äsop")
short("Übersetze: „Superior stabat lupus, longeque inferior agnus.“ (Phaedrus 1,1)", ["Weiter oben stand der Wolf und weit unterhalb das Lamm", "Der Wolf stand weiter oben und das Lamm weit unterhalb",
                                                                                     "Weiter oben stand der Wolf, und weit weiter unten das Lamm", "Oben stand der Wolf, weit unterhalb das Lamm"],
      "superior/inferior sind Komparative als Prädikativ: „weiter oben/weiter unten“.", "superior, inferior")
mc("Was verbindet der Briefwechsel zwischen Plinius dem Jüngeren und Kaiser Trajan?", ["Plinius fragt als Statthalter nach Rat, u. a. zum Umgang mit Christen.", "Plinius beschreibt den Gallischen Krieg.",
                                                                                      "Plinius erzählt Fabeln.", "Plinius bittet um Mythen."], 0,
   "Im 10. Buch der Briefe fragt Plinius als Statthalter von Bithynien den Kaiser Trajan um Rat. Berühmt sind die Briefe über die Christen und den Vesuvausbruch.", "Statthalter")
mc("Was beschreibt Plinius in seinen Briefen an Tacitus?", ["den Ausbruch des Vesuv im Jahr 79 n. Chr.", "die Schlacht bei Actium", "den Brand Roms unter Nero", "die Gründung Roms"], 0,
   "Plinius der Jüngere schildert als Augenzeuge den Vesuvausbruch und den Tod seines Onkels, Plinius des Älteren.", "Augenzeuge")
mc("Welche Aussage über Seneca ist richtig?", ["Er war Stoiker, Erzieher Neros und schrieb Briefe, Abhandlungen und Tragödien.", "Er war Dichter von Fabeln.", "Er war Feldherr in Gallien.", "Er war Bürgermeister von Pompeji."], 0,
   "Seneca (ca. 4 v.–65 n. Chr.) wurde von Nero zum Selbstmord gezwungen.", "Stoiker")
short("Übersetze: „Omnia aliena sunt, tempus tantum nostrum est.“ (Seneca, Epistulae morales 1,3)", ["Alles ist fremd, nur die Zeit gehört uns", "Alles ist fremd, allein die Zeit ist unser", "Alles gehört anderen, nur die Zeit gehört uns",
                                                                                                    "Alles ist fremd, nur die Zeit ist unser"],
      "tempus nostrum est: die Zeit ist unser (gehört uns); aliena = fremd, nicht unser.", "aliena = fremd")
mc("Welche Textsorte ist „Epistulae morales ad Lucilium“?", ["philosophische Briefe an einen Freund", "Reden an das Volk", "Fabeln", "Epigramme"], 0,
   "124 Briefe, in denen Seneca stoische Ethik am praktischen Beispiel erklärt.", "Briefe")
mc("Worum geht es in „Utopia“ (1516), einem Werk der neulateinischen Literatur?", ["Thomas Morus beschreibt eine erfundene Insel mit idealem Staatsleben.", "Ein Bericht Caesars über Britannien.", "Ein Gedicht Catulls.", "Eine Rede Ciceros."], 0,
   "Der Titel kommt aus dem Griechischen („Nirgendort“); das Werk gab der literarischen Gattung der Utopie den Namen.", "Nirgendort")
mc("Was sind die „Carmina Burana“?", ["Mittelalterliche Lieder- und Gedichtsammlung (Handschrift aus Benediktbeuern)", "Eine Rede Ciceros", "Ein Epos Vergils", "Ein Geschichtswerk"], 0,
   "Die Sammlung (13. Jh.) enthält u. a. Liebes-, Trink- und Spottlieder; Carl Orff vertonte Teile 1937 („O Fortuna“).", "Handschrift")
mc("Aus welcher Epoche stammt Erasmus von Rotterdam?", ["aus dem Humanismus (16. Jh.), er schrieb meist lateinisch", "aus der Spätantike", "aus der Zeit Caesars", "aus der Kaiserzeit"], 0,
   "Erasmus (ca. 1466–1536) schrieb u. a. „Lob der Torheit“ (Encomium Moriae). Lateinisch war damals die gemeinsame Gelehrtensprache Europas.", "Humanismus")
mc("Welche Rolle spielte Latein in der Wissenschaft der Neuzeit?", ["Es war lange die gemeinsame Sprache der Gelehrten (z. B. Newtons „Principia“).", "Es wurde nie benutzt.", "Es galt nur in der Kirche.", "Es wurde durch Griechisch ersetzt."], 0,
   "Bis ins 18. Jahrhundert wurden viele wissenschaftliche Werke lateinisch verfasst; Linnés Systematik nutzt bis heute lateinische Namen.", "Gelehrtensprache")
tf("Cicero und Caesar waren Zeitgenossen.", True,
   "Richtig. Cicero (106–43 v. Chr.) und Caesar (100–44 v. Chr.) lebten zur gleichen Zeit; beide starben in den Wirren der späten Republik.", "1. Jh. v. Chr.")
tf("Ovid lebte vor Cicero.", False,
   "Falsch. Cicero lebte etwa 106–43 v. Chr., Ovid etwa 43 v.–17 n. Chr.", "Cicero zuerst")
order("Ordne die Autoren nach ihrer Lebenszeit (Geburtsjahr, früh nach spät).", ["Cicero", "Catull", "Ovid", "Seneca", "Martial", "Plinius der Jüngere"],
      "Cicero (106 v.), Catull (ca. 84 v.), Ovid (43 v.), Seneca (ca. 4 v.), Martial (ca. 40 n.), Plinius (61/62 n.).", "Republik vor Kaiserzeit")
mc("Aus welcher Epoche stammt Plinius der Jüngere?", ["Kaiserzeit um 100 n. Chr.", "späte Republik", "Mittelalter", "Zeit der Könige"], 0,
   "Plinius (61/62–ca. 113 n. Chr.) war Politiker unter Domitian, Nerva und Trajan.", "Kaiserzeit")
mc("Was bedeutet „Rezeption“ in Bezug auf antike Literatur?", ["Die Aufnahme und Weiterverarbeitung antiker Themen und Motive in späterer Kunst, Literatur und Musik.", "Das Auswendiglernen von Texten.",
                                                              "Das Abschreiben von Texten.", "Das Übersetzen in die Muttersprache."], 0,
   "Beispiel: Ovids Pyramus und Thisbe taucht in Shakespeares „Sommernachtstraum“ als Theater im Theater auf.", "Weiterwirken")
mc("Was versteht man unter Texterschließung?", ["Planvolles Erfassen von Aufbau, Wortarten, Satzstruktur und Inhalt vor dem Übersetzen", "Das schnelle Auswendiglernen", "Nur das Nachschlagen aller Vokabeln",
                                                "Das Streichen schwieriger Sätze"], 0,
   "Textsignale wie Konjunktionen, Pronomina, Tempuswechsel und Satzzeichen helfen, den Text vorab zu gliedern.", "Aufbau und Signale")
mc("Welches Signal kann auf einen Sinnabschnitt hinweisen?", ["Tempuswechsel oder neues Subjekt", "ein Komma", "ein einzelnes Verb", "ein Adjektiv"], 0,
   "Bei der Texterschließung achtet man auf Tempus, Subjektwechsel, Zeit- und Ortsangaben und Konnektoren (deinde, tum, sed).", "Wechsel")
mc("Welche Aufgabe hat die Interpretation eines Textes?", ["Inhalt, Aufbau, Gestaltung und Wirkung zu deuten", "nur zu übersetzen", "nur Vokabeln zu bestimmen", "nur Formen zu bilden"], 0,
   "Interpretation geht über die Übersetzung hinaus: Intention, Aufbau, Stilmittel und Wirkung werden untersucht.", "Deutung")
tf("In der antiken Rhetorik gehört die Anrede „iudices“ zur Einleitung (exordium) einer Gerichtsrede.", True,
   "Richtig: Der Redner gewinnt zu Beginn das Wohlwollen der Zuhörer (captatio benevolentiae).", "Wohlwollen")
mc("Welcher Autor schrieb über die Verschwörung des Catilina als Geschichtswerk?", ["Sallust", "Martial", "Phaedrus", "Plinius"], 0,
   "Sallust verfasste die „Coniuratio Catilinae“; Cicero die Reden dazu. Geschichte und Rede ergänzen sich.", "Historiker")
mc("Wie nennt man die Gattung der Briefe als Literatur?", ["Epistolografie", "Epigrammatik", "Tragödie", "Elegie"], 0,
   "Briefe (epistulae) von Cicero, Seneca und Plinius sind literarisch gestaltet und wichtige Quellen.", "epistula")
mc("Wer schrieb das Geschichtswerk „Ab urbe condita“?", ["Livius", "Tacitus", "Ovid", "Seneca"], 0,
   "Titus Livius (59 v.–17 n. Chr.) erzählt die römische Geschichte von der Gründung der Stadt bis in seine Zeit. Tacitus schrieb Annalen und Historien.", "Gründung der Stadt")
short("Übersetze den Grundsatz des Tacitus: „sine ira et studio“ (Annalen 1,1)", ["ohne Zorn und Eifer", "ohne Zorn und Voreingenommenheit", "ohne Hass und Vorliebe", "ohne Zorn und Parteilichkeit"],
      "Tacitus will unparteiisch schreiben: ohne Zorn (ira) und ohne Parteinahme (studium).", "ira, studium")
short("Übersetze: „Homo sum, humani nihil a me alienum puto.“ (Terenz)", ["Ich bin ein Mensch, nichts Menschliches halte ich für mir fremd", "Ich bin ein Mensch; nichts Menschliches ist mir fremd",
                                                                          "Ich bin ein Mensch, ich halte nichts Menschliches für mir fremd"],
      "Terenz (Komödie „Heauton timorumenos“): alienum puto = ich halte für fremd; nihil humani = nichts Menschliches.", "alienus = fremd")
mc("Was bedeutet Horaz’ Wendung „carpe diem“ (Carmina 1,11)?", ["Nutze den Tag!", "Zähle die Tage!", "Fürchte den Tag!", "Der Tag ist verloren."], 0,
   "carpere = pflücken, nutzen. Horaz ermahnt zur sinnvollen Nutzung der Gegenwart.", "carpere = pflücken")
tf("Vergils Aeneis ist ein Epos in zwölf Büchern, das die Herkunft Roms von Aeneas ableitet.", True,
   "Richtig. Das Epos entstand in augusteischer Zeit und erzählt von Aeneas’ Flucht aus Troja und der Ankunft in Latium.", "Hexameter")
cloze("Ergänze die Autorennamen: Der Redner und Konsul des Jahres 63 v. Chr. heißt ___, die Fabeln im Stil Äsops stammen von ___.", [["Cicero"], ["Phaedrus"]],
      "Cicero war Konsul 63 v. Chr.; Phaedrus übertrug Fabeln ins Lateinische.", "Redner / Fabeldichter", exact=True)
cloze("Ergänze: Das Werk „Metamorphosen“ stammt von ___; das Geschichtswerk über Gallien von ___.", [["Ovid"], ["Caesar"]],
      "Ovid: Metamorphosen; Caesar: Commentarii de bello Gallico.", "Verwandlungen / Krieg", exact=True)
free("Wähle einen römischen Autor aus (z. B. Cicero, Ovid, Seneca) und beschreibe in 3–4 Sätzen Lebenszeit, Gattung und ein bekanntes Werk.",
     "Z. B. Ovid (43 v.–17 n. Chr.): Dichter der Augusteischen Zeit; schrieb Elegien und das Hexameter-Epos „Metamorphosen“ (Verwandlungsmythen); wurde 8 n. Chr. nach Tomis verbannt.",
     ["Lebenszeit genannt", "Gattung passend", "Werk korrekt", "verständlich formuliert"])
free("Erkläre mit einem Beispiel, wie die Rezeption eines antiken Stoffes in Literatur, Kunst oder Musik aussehen kann.",
     "Z. B. Ovids Pyramus-und-Thisbe-Geschichte wird in Shakespeares „Sommernachtstraum“ als Theaterstück der Handwerker aufgegriffen; oder die Carmina Burana in Carl Orffs Vertonung (1937).",
     ["antiker Stoff benannt", "spätere Bearbeitung benannt", "Zusammenhang erklärt"])


TOPICS += [
    {"id": "qkultur", "name": "Rom: Gesellschaft, Politik, Religion, Mythologie und Topografie", "grade": "11/12"},
]

topic("qkultur")
order("Ordne die Ereignisse der römischen Geschichte zeitlich.",
      ["Gründung Roms (nach der Überlieferung 753 v. Chr.)", "Beginn der Republik (509 v. Chr.)", "Schlacht bei Cannae (216 v. Chr.)", "Zerstörung Karthagos (146 v. Chr.)",
       "Überschreiten des Rubikon durch Caesar (49 v. Chr.)", "Schlacht bei Actium (31 v. Chr.)", "Ende des Weströmischen Reiches (476 n. Chr.)"],
      "Die Daten gliedern die römische Geschichte in Königszeit, Republik, Kaiserzeit und Spätantike.", "Königszeit, Republik, Kaiserzeit")
match("Ordne die Epoche dem Zeitraum zu.",
      [["Königszeit", "753–509 v. Chr. (traditionell)"], ["Republik", "509–27 v. Chr."], ["Prinzipat (frühe Kaiserzeit)", "27 v. Chr. bis ca. 284 n. Chr."], ["Spätantike", "ca. 284 bis 476 n. Chr. und darüber hinaus"]],
      "Grobe Gliederung; die Übergänge werden in der Forschung unterschiedlich gesetzt. Die Königszeit gilt traditionell als legendär.", "Epochen")
match("Ordne dem römischen Amt die Aufgabe zu.",
      [["Konsul", "zwei Oberbeamte für ein Jahr, Heer und Politik"], ["Prätor", "Rechtsprechung und Vertretung der Konsuln"], ["Volkstribun", "Schutz der Plebejer, Vetorecht"],
       ["Zensor", "Schätzung der Bürger, Aufsicht über die Sitten"], ["Quästor", "Finanzverwaltung"]],
      "Der cursus honorum ordnete die Ämter: Quästur – Ädilität – Prätur – Konsulat; Zensor und Volkstribun lagen etwas außerhalb dieser Folge.", "Ämter")
match("Ordne die griechischen und römischen Götter einander zu.",
      [["Zeus", "Iuppiter"], ["Athene", "Minerva"], ["Aphrodite", "Venus"], ["Ares", "Mars"], ["Hermes", "Mercurius"]],
      "Die Römer setzten ihre Götter mit den griechischen gleich (interpretatio Romana).", "Iuppiter, Minerva …")
match("Ordne die römische Bezeichnung dem heutigen Ort zu.",
      [["Mediolanum", "Mailand"], ["Lutetia", "Paris"], ["Colonia Agrippina", "Köln"], ["Augusta Treverorum", "Trier"], ["Londinium", "London"], ["Vindobona", "Wien"]],
      "Viele europäische Städte sind römische Gründungen oder bauten auf römischen Lagern auf.", "Latinisierte Namen")
match("Ordne den Fluss der lateinischen Bezeichnung zu.",
      [["Rhein", "Rhenus"], ["Donau", "Danuvius"], ["Tiber", "Tiberis"], ["Elbe", "Albis"], ["Mosel", "Mosella"]],
      "Rhein und Donau bildeten lange die Nordgrenze des Reiches.", "Flüsse")
mc("Welche Epoche beginnt mit der Vertreibung des letzten etruskischen Königs Tarquinius Superbus?", ["die Republik (509 v. Chr.)", "die Kaiserzeit", "die Spätantike", "die Königszeit"], 0,
   "Nach der Überlieferung wurde 509 v. Chr. die Königsherrschaft beendet. Aus den Königen wurden zwei jährlich gewählte Konsuln.", "509 v. Chr.")
mc("Was versteht man unter „cursus honorum“?", ["die festgelegte Ämterlaufbahn in der römischen Republik", "eine Straße in Rom", "ein Gebet", "eine Rechtssammlung"], 0,
   "Die Karriere führte von der Quästur über Ädilität und Prätur zum Konsulat. Dabei waren Mindestalter und Zwischenfristen vorgeschrieben.", "Ämterlaufbahn")
mc("Wie lange amtierte ein römischer Konsul normalerweise?", ["ein Jahr", "lebenslang", "fünf Jahre", "sechs Monate"], 0,
   "Zwei Konsuln wurden jährlich gewählt; das Annuitäts- und Kollegialprinzip sollte Machtkonzentration verhindern.", "jährlich, zwei")
mc("Was bedeutet das Vetorecht der Volkstribunen?", ["Sie konnten Beschlüsse und Amtshandlungen von Magistraten verhindern.", "Sie konnten Gesetze allein beschließen.", "Sie konnten Kriege erklären.", "Sie leiteten den Senat."], 0,
   "veto = ich verbiete. Die Volkstribunen schützten die Plebejer vor Willkür.", "veto = ich verbiete")
mc("Welche Besonderheit hat das Amt des Diktators in der Republik?", ["befristet auf höchstens sechs Monate bei Gefahr", "lebenslang", "gewählt vom Volk für fünf Jahre", "ausschließlich für Priester"], 0,
   "Der dictator wurde in Notlagen ernannt, Caesar ließ sich später zum dictator perpetuo erklären.", "Notlage")
mc("Was beschreibt das Patronat in Rom?", ["das Verhältnis zwischen einem einflussreichen patronus und seinen clientes mit gegenseitigen Pflichten", "die Herrschaft über Sklaven", "ein Priesteramt",
                                           "das Wahlrecht von Frauen"], 0,
   "Der Klient besuchte den Patron zur Morgenbegrüßung (salutatio), der Patron half mit Schutz, Rat und Geld.", "salutatio")
mc("Was bedeutet „pater familias“?", ["Familienoberhaupt mit umfassender Rechtsgewalt (patria potestas)", "Vater im christlichen Sinn", "Priester", "ein Magistrat"], 0,
   "Der pater familias verfügte über Besitz und Personen der Familie; Frauen standen unter Vormundschaft, hatten aber im Haus Einfluss.", "patria potestas")
mc("Welche Werte gehörten zum römischen mos maiorum?", ["pietas, fides, virtus, gravitas, dignitas", "Spott und Spiel", "nur Reichtum", "Gleichheit aller Menschen"], 0,
   "Der mos maiorum war die Sitte der Vorfahren und Maßstab für Verhalten: pietas (Pflichtgefühl), fides (Treue), virtus (Tüchtigkeit).", "Sitte der Vorfahren")
mc("Welche Rolle spielten Sklaven in der römischen Gesellschaft?", ["Sie arbeiteten in Haushalt, Landwirtschaft, Bergbau und Verwaltung und hatten kaum Rechte.", "Sie hatten volles Bürgerrecht.", "Sie wurden nie freigelassen.",
                                                                   "Sie bildeten den Senat."], 0,
   "Sklaven waren Eigentum ihres Herrn; Freilassung (manumissio) war möglich. Freigelassene (liberti) blieben ihrem Patron verbunden.", "Eigentum")
mc("Welche Aussage über Frauen in der römischen Republik stimmt?", ["Sie hatten kein Wahlrecht und keine Ämter, konnten aber im Haus und durch Vermögen Einfluss haben.", "Sie durften Konsul werden.",
                                                                   "Sie hatten das Wahlrecht.", "Sie waren Sklavinnen."], 0,
   "Politisch waren Frauen ausgeschlossen. Eine matrona genoss jedoch gesellschaftliches Ansehen.", "kein Wahlrecht")
mc("Was ist die „Constitutio Antoniniana“ (212 n. Chr.)?", ["Edikt, das fast allen freien Reichsbewohnern das römische Bürgerrecht verlieh", "ein Gesetz gegen die Christen", "Beginn der Republik", "ein Friedensvertrag mit Karthago"], 0,
   "Kaiser Caracalla dehnte das Bürgerrecht aus (u. a. aus steuerlichen Gründen).", "Caracalla")
mc("Wer gewann die Schlacht bei Zama (202 v. Chr.)?", ["Scipio über Hannibal", "Hannibal über Scipio", "Caesar über Pompeius", "Octavian über Antonius"], 0,
   "Mit dem Sieg bei Zama entschied Scipio den Zweiten Punischen Krieg. 146 v. Chr. wurde Karthago zerstört.", "Zweiter Punischer Krieg")
mc("Was geschah an den Iden des März 44 v. Chr.?", ["Caesar wurde ermordet.", "Caesar überschritt den Rubikon.", "Augustus wurde Kaiser.", "Karthago wurde zerstört."], 0,
   "Verschwörer um Brutus und Cassius töteten Caesar im Senat.", "15. März")
mc("Was bedeutet „Prinzipat“?", ["Herrschaftsform des Augustus: faktische Alleinherrschaft unter Beibehaltung republikanischer Formen", "eine Reiterei", "die Zeit der Könige", "ein Gesetz"], 0,
   "Augustus (27 v. Chr.) nannte sich princeps („erster Bürger“) und bewahrte Senat und Ämter formell.", "princeps")
mc("Was bedeutet der Begriff „Pax Romana“?", ["Friedenszeit im Reich, bes. unter Augustus und seinen Nachfolgern", "ein römischer Gott", "ein Vertrag mit Parthern", "ein Triumph"], 0,
   "Nach dem Ende der Bürgerkriege herrschte lange innerer Friede (Pax Augusta), gesichert durch Heer und Verwaltung.", "Friede")
mc("Wann hatte das Römische Reich unter Kaiser Trajan seine größte Ausdehnung?", ["117 n. Chr.", "44 v. Chr.", "476 n. Chr.", "27 v. Chr."], 0,
   "Unter Trajan wurden u. a. Dakien und Teile des Partherreichs erobert.", "Anfang 2. Jh.")
mc("Wofür stand der Limes?", ["die befestigte Grenze des Römischen Reiches (z. B. in Germanien)", "eine Straße nach Rom", "ein Gesetz", "eine Götterstatue"], 0,
   "Der obergermanisch-raetische Limes ist UNESCO-Welterbe und verlief von Rhein bis Donau.", "Grenzwall")
mc("Was bedeutet „interpretatio Romana“?", ["Gleichsetzung fremder Götter mit römischen Göttern", "Übersetzung lateinischer Texte", "Auslegung von Gesetzen", "Deutung von Vogelflug"], 0,
   "Die Römer setzten z. B. Zeus mit Iuppiter gleich und fremde Götter mit eigenen.", "Götter gleichsetzen")
mc("Was erbten die Römer von den Etruskern?", ["u. a. Fasces, Toga, Gladiatorenspiele, Eingeweideschau und Technik des Gewölbebaus", "die lateinische Sprache", "den Namen Roms", "Kriegselefanten"], 0,
   "Die Römer übernahmen von den Etruskern Rituale, Herrschaftszeichen (fasces) und Bauformen; das Alphabet gelangte über die Etrusker aus griechischen Kolonien.", "Etrusker")
mc("Was bedeutet Horaz’ Satz: „Graecia capta ferum victorem cepit“?", ["Das eroberte Griechenland eroberte den wilden Sieger (kulturell).", "Griechenland wurde vollständig zerstört.", "Rom besiegte Griechenland ohne Folgen.",
                                                                       "Der Sieger vertrieb die Griechen."], 0,
   "Horaz (Epistulae 2,1,156) betont den Einfluss der griechischen Kultur auf Rom, obwohl Rom Griechenland militärisch unterwarf.", "cepit = eroberte")
mc("Welche Aufgabe hatten die Vestalinnen?", ["Sie hüteten das heilige Feuer der Göttin Vesta.", "Sie leiteten den Senat.", "Sie führten Gerichtsprozesse.", "Sie befehligten Legionen."], 0,
   "Das Feuer im Vestatempel durfte nie erlöschen; die Vestalinnen standen unter besonderem Schutz.", "Feuer")
mc("Was ist ein Augur?", ["Priester, der Vogelzeichen deutet", "Soldat", "Sklave", "Richter"], 0,
   "Auguren prüften Vogelflug und andere Zeichen, ob die Götter ein Vorhaben billigten.", "Vogelschau")
mc("Was bedeutet das Prinzip „do ut des“ in der römischen Religion?", ["Ich gebe, damit du gibst: Opfer und Gelübde als Gegenleistung für göttliche Hilfe.", "Ich nehme, damit du gibst.",
                                                                       "Nur Glaube zählt.", "Götter erwarten nichts."], 0,
   "Die römische Religion war stark auf richtige Ausübung (cultus) und Gegenseitigkeit angelegt.", "Gegenseitigkeit")
mc("Wer war der Pontifex Maximus?", ["Oberster Priester Roms, später meist der Kaiser", "Befehlshaber der Flotte", "Konsul", "Zensor"], 0,
   "Caesar und später die Kaiser bekleideten dieses Amt. Der Titel „Pontifex Maximus“ lebt heute beim Papst fort.", "oberster Priester")
mc("Warum wurden Christen im Römischen Reich zeitweise verfolgt?", ["Sie verweigerten oft die Teilnahme am Staats- und Kaiserkult und galten als Gefahr für die Ordnung.", "Sie bauten keine Häuser.",
                                                                    "Sie sprachen kein Latein.", "Sie waren nur Sklaven."], 0,
   "Verfolgungen gab es unter Nero (64 n. Chr.), Decius und Diokletian; in Plinius’ Brief an Trajan wird das Vorgehen gegen Christen beschrieben.", "Kaiserkult")
mc("Was bewirkte das Edikt von Mailand (313 n. Chr.)?", ["Religionsfreiheit für Christen im Reich unter Konstantin und Licinius", "Ende des Westreiches", "Beginn der Republik", "Verbot aller Religionen"], 0,
   "Konstantin förderte das Christentum; 380 wurde es unter Theodosius Staatsreligion.", "313")
mc("In welchem Jahr wurde das Christentum Staatsreligion im Reich?", ["380 n. Chr. unter Theodosius", "313 n. Chr.", "64 n. Chr.", "27 v. Chr."], 0,
   "Das Edikt von Thessaloniki machte das nicänische Christentum zur Staatsreligion.", "Theodosius")
mc("Wie nannten die Römer das Mittelmeer?", ["mare nostrum (unser Meer)", "mare clausum", "mare mortuum", "mare album"], 0,
   "Nach der Eroberung der Küstenländer war das Mittelmeer ein römisches Binnenmeer.", "nostrum")
mc("Welche Provinz entspricht ungefähr dem heutigen Frankreich?", ["Gallia", "Hispania", "Britannia", "Aegyptus"], 0,
   "Gallien wurde von Caesar im Gallischen Krieg (58–51 v. Chr.) erobert.", "Gallien")
mc("Welche Provinz entspricht dem Gebiet des heutigen Ägypten?", ["Aegyptus", "Mauretania", "Syria", "Dacia"], 0,
   "Ägypten wurde nach Actium (31 v. Chr.) römisch und war wichtig als Kornkammer.", "Nil")
mc("Wo liegt die römische Provinz Dacia ungefähr?", ["im Gebiet des heutigen Rumänien", "in Spanien", "in Ägypten", "in Britannien"], 0,
   "Trajan eroberte Dakien in zwei Kriegen (101–106 n. Chr.).", "Trajan")
mc("Wer war Aeneas nach der römischen Überlieferung?", ["Ein Trojaner, der nach dem Fall Trojas nach Italien kam und Vorfahr der Römer wurde.", "Ein griechischer Gott", "Ein Etruskerkönig", "Ein Konsul"], 0,
   "Vergil verbindet die Gründung Roms mit der Flucht des Aeneas, Sohn der Venus.", "Troja")
mc("Wie heißt die Überlieferung zu Romulus und Remus?", ["Die Zwillinge wurden von einer Wölfin gesäugt; Romulus gründete Rom und tötete Remus.", "Sie waren Kaiser.", "Sie waren Götter.", "Sie waren Ägypter."], 0,
   "Der Gründungsmythos erklärt die Gründung Roms 753 v. Chr. und den Namen der Stadt.", "Lupa")
mc("Welche Aufgabe hat der Mythos nach antikem Verständnis?", ["Ursprung, Welt und Verhalten zu erklären und Identität zu stiften", "nur zu unterhalten", "Gesetze zu ersetzen", "Handel zu fördern"], 0,
   "Mythen erklären Naturphänomene, rechtfertigen Herrschaft und bieten Orientierung (z. B. Aeneas als Ahnherr des iulischen Hauses).", "erklären")
mc("Welche Aufgabe hatte Herkules in den zwölf Arbeiten?", ["Er musste für König Eurystheus zwölf schwere Aufgaben erfüllen.", "Er gründete Rom.", "Er war Kaiser.", "Er besiegte Hannibal."], 0,
   "Zu den Aufgaben gehören der Nemeische Löwe, die Hydra, die Äpfel der Hesperiden und der Kerberos.", "zwölf")
tf("„Panem et circenses“ beschreibt (Juvenal) die Forderung des Volkes nach Brot und Spielen.", True,
   "Richtig. Juvenal (Satire 10,81) kritisiert, dass das Volk politisch passiv wurde, solange Getreide und Spiele gesichert waren.", "Brot und Spiele")
short("Übersetze: „Senatus Populusque Romanus“ (SPQR)", ["Der Senat und das römische Volk", "Senat und römisches Volk"],
      "Formel für den römischen Staat: SPQR; sie steht noch heute auf Kanaldeckeln in Rom.", "Senat und Volk")
short("Übersetze: „Pecunia non olet.“ (nach Sueton über Kaiser Vespasian)", ["Geld stinkt nicht", "Geld riecht nicht", "Das Geld stinkt nicht"],
      "Vespasian soll damit die Steuer auf öffentliche Latrinen verteidigt haben.", "olere = riechen")
short("Übersetze: „Si vis pacem, para bellum.“", ["Wenn du Frieden willst, bereite den Krieg vor", "Wenn du den Frieden willst, bereite den Krieg vor",
                                                  "Wenn du Frieden willst, rüste zum Krieg", "Wenn du Frieden willst, sei auf den Krieg vorbereitet"],
      "Sprichwort nach Vegetius (spätantike Militärschrift): Abschreckung durch Rüstung.", "parare")
cloze("Ergänze: Die römische Hauptstadt liegt am Fluss ___; die Nordgrenze bildeten Rhein und ___.", [["Tiber"], ["Donau"]],
      "Rom liegt am Tiber (Tiberis); Rhein (Rhenus) und Donau (Danuvius) bildeten die Nordgrenze des Imperiums.", "Flüsse", exact=True)
mc("Welches Bauwerk wurde im Jahr 80 n. Chr. unter Titus eröffnet?", ["das Amphitheatrum Flavium (Kolosseum)", "das Pantheon", "der Circus Maximus", "die Via Appia"], 0,
   "Das Kolosseum wurde unter den flavischen Kaisern Vespasian und Titus gebaut; hier fanden Gladiatorenkämpfe und Tierhetzen statt.", "flavische Kaiser")
tf("Die Via Appia, eine der ersten großen Römerstraßen, wurde 312 v. Chr. begonnen.", True,
   "Richtig: Appius Claudius Caecus ließ die Straße von Rom nach Süditalien anlegen („regina viarum“). Straßen dienten Heer, Verwaltung und Handel.", "regina viarum")
free("Beschreibe in vier bis fünf Sätzen, wie in der römischen Republik Macht verteilt und kontrolliert wurde (Ämter, Senat, Volk).",
     "Zwei Konsuln leiteten Staat und Heer für ein Jahr; weitere Magistrate (Prätoren, Quästoren, Ädilen) übernahmen Aufgaben. Der Senat beriet und kontrollierte Finanzen und Außenpolitik. "
     "Die Volksversammlungen wählten Beamte und beschlossen Gesetze; Volkstribunen schützten die Plebejer mit dem Vetorecht. Annuität und Kollegialität begrenzten Macht.",
     ["Ämter genannt", "Senat und Volk erklärt", "Kontrolle der Macht erklärt", "sachlich und verständlich formuliert"])
free("Vergleiche Republik und Prinzipat: Nenne zwei Gemeinsamkeiten und zwei Unterschiede der Herrschaftsform.",
     "Gemeinsamkeiten: Senat und Ämter bestehen weiter; römisches Recht. Unterschiede: Im Prinzipat hat der princeps die faktische Macht (Heer, Provinzen), nicht mehr die jährlichen Konsuln; "
     "Entscheidungen fallen zunehmend am Kaiserhof.",
     ["zwei Gemeinsamkeiten", "zwei Unterschiede", "Begriff princeps richtig verwendet"])


TOPICS += [
    {"id": "qethik", "name": "Stoa, Christentum, Fortleben der Antike und Wortschatz", "grade": "11/12"},
]

topic("qethik")
mc("Welches Ziel verfolgt die stoische Ethik vor allem?", ["ein tugendhaftes Leben in Übereinstimmung mit der Natur und Gelassenheit gegenüber äußeren Umständen", "möglichst viel Besitz und Ansehen",
                                                         "ein Leben ohne Pflichten", "Gehorsam gegenüber jedem Herrscher"], 0,
   "Die Stoiker verstehen Tugend (virtus) als das höchste Gut. Wer sein Urteil über Dinge ändert, die er nicht beeinflussen kann, erreicht innere Ruhe (tranquillitas animi).", "virtus")
mc("Wer gründete die Stoa?", ["Zenon von Kition (um 300 v. Chr.)", "Platon", "Cicero", "Augustinus"], 0,
   "Die Schule trägt ihren Namen nach der Stoa poikile (bunten Säulenhalle) in Athen.", "Athen")
mc("Welche römischen Denker werden zur Stoa gerechnet?", ["Seneca und Kaiser Mark Aurel (griechisch schreibend)", "Caesar und Cicero ausschließlich", "Catull und Martial", "Livius und Tacitus"], 0,
   "Seneca schrieb lateinisch, Mark Aurel griechisch (Selbstbetrachtungen). Epiktet war Sklave und lehrte ebenfalls Stoa.", "Seneca")
mc("Wie unterscheidet die Stoa, was man beeinflussen kann?", ["Eigene Urteile und Handlungen liegen in unserer Hand, Besitz und Ansehen nicht.", "Alles liegt in unserer Hand.", "Nichts liegt in unserer Hand.",
                                                              "Nur die Götter können etwas bewirken."], 0,
   "Epiktet: Unterscheide, was bei uns liegt (Urteile, Wünsche, Handlungen) und was nicht (Gesundheit, Besitz, Ruf).", "Epiktet")
mc("Was bedeutet das stoische Ideal der „tranquillitas animi“?", ["Seelenruhe", "Reichtum", "Ruhm", "Furchtlosigkeit im Krieg"], 0,
   "tranquillitas animi = Gemütsruhe; sie entsteht durch Beherrschung der Affekte (Zorn, Gier, Furcht).", "Ruhe")
short("Übersetze: „Ira furor brevis est.“ (Horaz, Epistulae 1,2,62)", ["Der Zorn ist ein kurzer Wahnsinn", "Zorn ist ein kurzer Wahnsinn", "Zorn ist kurze Raserei", "Der Zorn ist eine kurze Raserei"],
      "Ein Satz, der in der stoischen Tradition oft zitiert wird: Affekte trüben die Vernunft.", "furor = Wahnsinn")
short("Übersetze: „Non exiguum temporis habemus, sed multum perdidimus.“ (Seneca, De brevitate vitae 1,3)", ["Wir haben nicht wenig Zeit, sondern wir haben viel verloren", "Wir haben nicht wenig Zeit, sondern viel davon verschwendet",
                                                                                                           "Wir haben nicht wenig Zeit, aber wir haben viel davon vergeudet", "Wir haben nicht wenig Zeit, sondern viel haben wir verloren"],
      "Seneca meint: Das Leben ist nicht kurz, sondern wir vergeuden viel Zeit.", "perdere = verlieren, vergeuden")
mc("Was bedeutet „memento mori“?", ["Bedenke, dass du sterben wirst.", "Erinnere dich an das Gesetz.", "Ich erinnere mich an die Toten.", "Sterbe nicht!"], 0,
   "Der Gedanke an die Vergänglichkeit (nicht von Seneca allein) prägt Stoa und Christentum.", "mori = sterben")
mc("Welche Aussage über Mark Aurel stimmt?", ["Er war römischer Kaiser und Stoiker.", "Er war Dichter von Epigrammen.", "Er war Redner in der Republik.", "Er war ein Kirchenvater."], 0,
   "Mark Aurel (161–180 n. Chr.) schrieb seine „Selbstbetrachtungen“ auf Griechisch.", "Kaiser")
mc("Welche Bedeutung hat die Vulgata?", ["Die lateinische Bibelübersetzung des Hieronymus (um 400 n. Chr.)", "Eine Rede Ciceros", "Ein Epos Vergils", "Ein Gesetzbuch"], 0,
   "Vulgata („die allgemein verbreitete“) war Jahrhunderte lang die maßgebliche Bibel im Westen. Hieronymus übersetzte aus dem Hebräischen und Griechischen.", "Hieronymus")
short("Übersetze: „In principio erat Verbum.“ (Johannesevangelium 1,1, Vulgata)", ["Am Anfang war das Wort", "Im Anfang war das Wort"],
      "principium = Anfang; verbum = Wort (im Griechischen „logos“).", "principium")
short("Übersetze: „Diliges proximum tuum sicut te ipsum.“ (Matthäus 22,39, Vulgata)", ["Du sollst deinen Nächsten lieben wie dich selbst", "Du wirst deinen Nächsten lieben wie dich selbst",
                                                                                      "Du sollst deinen Nächsten lieben wie dich selber", "Liebe deinen Nächsten wie dich selbst"],
      "diliges: Futur in der Funktion eines Gebots; proximus = der Nächste.", "diligere = lieben")
short("Übersetze: „Pater noster, qui es in caelis.“ (Vaterunser)", ["Vater unser, der du bist im Himmel", "Unser Vater, der du im Himmel bist", "Vater unser im Himmel", "Unser Vater im Himmel"],
      "caelis = Ablativ Plural von caelum (Himmel); qui es: Relativsatz zu pater.", "caelum")
mc("Wer war Augustinus (354–430 n. Chr.)?", ["Kirchenvater und Bischof von Hippo, Verfasser der „Confessiones“", "römischer Kaiser", "Dichter von Epigrammen", "Redner der Republik"], 0,
   "Seine „Bekenntnisse“ gelten als erste Autobiografie des Abendlandes; „De civitate Dei“ deutet die Geschichte christlich.", "Confessiones")
mc("Worin unterscheidet sich die Ethik des Christentums am stärksten von der stoischen Ethik?", ["Sie betont Nächstenliebe, Gnade und Erlösung durch Gott.", "Sie fordert ausschließlich Vernunft.", "Sie lehnt Tugenden ab.", "Sie verlangt Besitz."], 0,
   "Beide Lehren sehen Tugenden und Selbstbeherrschung; im Christentum steht aber die Liebe zu Gott und den Mitmenschen, in der Stoa die vernunftgemäße Lebensführung im Zentrum.", "Liebe und Gnade")
mc("Welche Gemeinsamkeit haben Stoa und Christentum in antiker Sicht?", ["Beide betonen den Wert jedes Menschen und ein sittliches Leben.", "Beide fordern Opfer für Götter.", "Beide lehnen Ethik ab.", "Beide sind Staatsreligionen der Republik."], 0,
   "Beide haben universalistische Züge (alle Menschen sind gleichwertig bzw. gleichberechtigt vor Gott) und verlangen Selbstbeherrschung.", "Menschenwürde")
mc("Welche Sprache sprach man in der mittelalterlichen Kirche und an den Universitäten?", ["Latein", "Griechisch", "Etruskisch", "Altfranzösisch"], 0,
   "Latein blieb Kirchen- und Gelehrtensprache bis in die Neuzeit.", "Gelehrtensprache")
mc("Aus welcher lateinischen Wendung stammt „Fiat lux“?", ["Genesis 1,3 (Vulgata): Es werde Licht", "Caesars Gallischer Krieg", "Ciceros Reden", "Vergils Aeneis"], 0,
   "fiat = Konjunktiv (Optativ/Iussiv) von fieri: „Es geschehe/werde Licht.“", "fieri")
match("Ordne die Fremdwörter dem lateinischen Ursprung zu.",
      [["Student", "studere (sich bemühen)"], ["Aquädukt", "aqua + ducere"], ["Kommunikation", "communicare (teilen)"], ["Tradition", "tradere (übergeben)"], ["Produkt", "producere (hervorbringen)"]],
      "Viele Fremdwörter lassen sich aus lateinischen Verben und Nomina erschließen.", "Verbstamm")
match("Ordne das lateinische Lehnwort dem deutschen Wort zu.",
      [["murus", "Mauer"], ["vinum", "Wein"], ["strata", "Straße"], ["fenestra", "Fenster"], ["caseus", "Käse"]],
      "Diese Wörter kamen in römischer Zeit ins Germanische (Lehnwörter, heute kaum noch als fremd erkennbar).", "Lehnwörter")
match("Ordne den juristischen Begriff der Bedeutung zu.",
      [["de facto", "tatsächlich"], ["de iure", "rechtlich"], ["in dubio pro reo", "im Zweifel für den Angeklagten"], ["status quo", "gegenwärtiger Zustand"],
       ["pro forma", "der Form halber"]],
      "Rechtssprache und Alltag sind voller lateinischer Wendungen.", "Fachbegriffe")
match("Ordne den Monat dem römischen Ursprung zu.",
      [["Januar", "Ianus, Gott der Türen"], ["März", "Mars, Kriegsgott"], ["Juli", "Gaius Iulius Caesar"], ["August", "Kaiser Augustus"]],
      "Die Namen gehen auf Götter und Kaiser zurück; Juli und August wurden zu Ehren Caesars und Augustus benannt.", "Kalender")
match("Ordne den lateinischen Begriff der Bedeutung zu.",
      [["virtus", "Tüchtigkeit, Tapferkeit, Tugend"], ["pietas", "Pflichtgefühl gegenüber Göttern, Eltern und Vaterland"], ["fides", "Treue, Vertrauen, Zuverlässigkeit"],
       ["gravitas", "Würde, Ernst"], ["dignitas", "Ansehen, Würde, Rang"]],
      "Diese Werte gehören zum Selbstbild der römischen Oberschicht.", "Werte")
form("Wie heißt „Freiheit“ auf Latein?", ["libertas"], "libertas, libertatis f. Davon: liberal, Liberalismus, Liberalität.", "lib-")
form("Wie heißt „Vernunft“ auf Latein?", ["ratio"], "ratio, rationis f. = Vernunft, Berechnung, Grund. Davon: rational, Ration.", "rat-")
form("Wie heißt „Gesetz“ auf Latein?", ["lex"], "lex, legis f. = Gesetz. Davon: legal, legitim, Legislative.", "leg-")
form("Wie heißt „Recht“ (als Rechtsordnung) auf Latein?", ["ius"], "ius, iuris n. = Recht. Davon: Jurist, Jura, Justiz.", "iu-")
form("Wie heißt „Freundschaft“ auf Latein?", ["amicitia"], "amicitia, -ae f. Davon: amikal.", "amicus")
form("Wie heißt „Gerechtigkeit“ auf Latein?", ["iustitia"], "iustitia, -ae f. Davon: Justiz.", "iustus")
form("Wie heißt „Zeit“ auf Latein?", ["tempus"], "tempus, temporis n. = Zeit. Davon: Tempo, temporär, Tempus.", "temp-")
form("Wie heißt „Staat“ (wörtlich „öffentliche Sache“) auf Latein? (zwei Wörter)", ["res publica"], "res publica: Davon Republik.", "res + publicus")
mc("Welche Bedeutung hat das Wort „res“ im Satz „Res publica in periculo est.“?", ["Sache (res publica = Staat)", "Rest", "Königreich", "Stadt"], 0,
   "res bedeutet meist Sache, Ding, Angelegenheit; res publica = Staat.", "res publica")
mc("Welche Bedeutungen kann „ratio“ haben?", ["Vernunft, Berechnung, Grund, Methode", "nur Reichtum", "nur Rache", "nur Rede"], 0,
   "Die Übersetzung hängt vom Kontext ab; Fremdwörter: rational, Ration.", "Kontext")
mc("Was bedeutet „otium“ im Unterschied zu „negotium“?", ["otium = Freizeit, Muße; negotium = Geschäft, Arbeit", "otium = Arbeit; negotium = Ruhe", "beides = Krieg", "beides = Reichtum"], 0,
   "negotium = nec + otium (Nicht-Muße). Römische Oberschicht schätzte das otium cum dignitate (Muße mit Würde).", "otium")
mc("Wie lautet die Grundbedeutung von „auctoritas“?", ["Ansehen, Einfluss, Geltungskraft", "Gesetz", "Reichtum", "Anführer"], 0,
   "auctoritas beruht auf persönlichem Ansehen, nicht auf Zwang; daher: Autorität.", "Ansehen")
mc("Welche Bedeutung hat das Präfix „ex-“?", ["aus, heraus", "in, hinein", "unter", "gegen"], 0,
   "ex-: exire (herausgehen), excludere (ausschließen), exportare. Dazu das Präfix in-: hinein, ad-: hin.", "heraus")
mc("Wie lautet die Bedeutung von „-tio“ als Wortbildungssuffix?", ["Handlung, Vorgang (z. B. actio = Handlung)", "Eigenschaft (z. B. libertas)", "Täter (z. B. actor)", "Ort"], 0,
   "-tio bildet Substantive aus Verben: actio, lectio, ratio; -tor: Täter (actor, lector); -tas: Eigenschaft (libertas, civitas).", "-tio")
mc("Von welchem lateinischen Wort stammt „Lektion“ ab?", ["legere (lesen)", "ludere (spielen)", "laudare (loben)", "locare (setzen)"], 0,
   "lectio = das Lesen, später Unterrichtsstunde; legere: auch Lektüre, Legende, Kollege.", "legere")
mc("Von welchem lateinischen Wort stammt „Akteur“ ab?", ["agere (handeln)", "audire (hören)", "amare (lieben)", "ambulare (gehen)"], 0,
   "actor = Handelnder; auch Aktion, Agent, Agentur.", "agere")
tf("Das deutsche Wort „Fenster“ kommt vom lateinischen „fenestra“.", True,
   "Richtig. Es gehört zu den ältesten Lehnwörtern aus dem Lateinischen; auch Mauer (murus) und Straße (strata).", "fenestra")
tf("Alle europäischen Sprachen leiten sich unmittelbar aus dem Lateinischen ab.", False,
   "Falsch. Nur die romanischen Sprachen (Französisch, Spanisch, Italienisch, Portugiesisch, Rumänisch u. a.) stammen vom Lateinischen ab; Deutsch ist germanisch, hat aber viele lateinische Lehnwörter.", "romanische Sprachen")
cloze("Ergänze: Die romanischen Sprachen wie ___ und Spanisch entwickelten sich aus dem gesprochenen ___ (Vulgärlatein).", [["Französisch", "Italienisch", "Portugiesisch", "Rumänisch"], ["Latein"]],
      "Aus dem Vulgärlatein der römischen Provinzen entstanden Französisch, Italienisch, Spanisch, Portugiesisch, Rumänisch.", "Provinzen")
cloze("Ergänze das lateinische Sprichwort: „Mens sana in corpore ___.“ (Juvenal 10,356)", [["sano"]],
      "„Ein gesunder Geist in einem gesunden Körper.“ sano = Ablativ Singular n. von sanus.", "gesund", exact=True)
mc("Welche Bedeutung hat der Ausdruck „Mens sana in corpore sano“ ursprünglich bei Juvenal?", ["Man solle darum beten, einen gesunden Geist in einem gesunden Körper zu haben.", "Nur der Körper zählt.", "Nur der Geist zählt.", "Krankheit ist Strafe."], 0,
   "Juvenal schreibt (Satire 10), man solle die Götter um das Wichtigste bitten: „orandum est, ut sit mens sana in corpore sano.“", "orandum est")
tf("Mark Aurel verfasste seine „Selbstbetrachtungen“ auf Latein.", False,
   "Falsch. Er schrieb auf Griechisch, der Sprache der Philosophie im Osten des Reiches.", "Griechisch")
mc("Von welchem Namen leiten sich die Titel „Kaiser“ und „Zar“ ab?", ["Caesar", "Augustus", "Romulus", "Pompeius"], 0,
   "Aus dem Beinamen Caesar wurde ein Herrschertitel; ebenso Kaiser (deutsch) und Zar (slawisch).", "Iulius Caesar")
form("Wie heißt „Tod“ auf Latein?", ["mors"], "mors, mortis f. Davon: Mortalität, mortal, Mord (verwandt).", "mort-")
free("Erkläre mit eigenen Worten drei Fremdwörter, die aus dem Lateinischen stammen, und nenne jeweils das lateinische Ausgangswort.",
     "Z. B. Kommunikation (communicare = teilen, mitteilen), Tradition (tradere = übergeben), Produkt (producere = hervorbringen). "
     "Jeweils kurze Erklärung der heutigen Bedeutung und Verbindung zum lateinischen Verb.",
     ["drei Fremdwörter korrekt", "lateinisches Wort genannt", "Zusammenhang erklärt"])
free("Wähle eine stoische Lebensregel (z. B. Affekte beherrschen oder Zeit sinnvoll nutzen) und beschreibe in drei bis vier Sätzen, wie sie heute im Alltag hilfreich sein kann.",
     "Z. B. Zeit sinnvoll nutzen (Seneca: Wir haben nicht wenig Zeit, sondern verschwenden viel): Prioritäten setzen, Ablenkung begrenzen, Wichtiges planen. "
     "Wichtig sind eine klare Regel, eine Begründung und ein alltagsnahes Beispiel.",
     ["Regel richtig wiedergegeben", "alltagsnahes Beispiel", "eigene Begründung"])


def main(out):
    pack = {"subject": "latein", "version": 1, "title": "Latein Klasse 5 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Latein Gymnasium Thüringen, Erprobungsfassung (Stand 04.11.2026), Klassenstufen 7/8, 9 und Qualifikationsphase 11/12; "
                      "Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
