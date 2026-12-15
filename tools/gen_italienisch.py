"""Erzeugt mathewelt/backend/mathewelt/packs/italienisch.json (Italienisch, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_italienisch.py mathewelt/backend/mathewelt/packs/italienisch.json

Grundlage ist der Lehrplan Italienisch Gymnasium Thüringen (Erprobungsfassung, Stand 13.11.2026), Italienisch als zweite
Fremdsprache ab Klasse 6 (dazu neu einsetzend in der Oberstufe). Themen: Themenfelder der Klassenstufen 7/8 (Persönliches,
Alltag, Schule, Wohn- und Lebensraum sowie geografische Aspekte, Natur und Umwelt, Lebensweise, Geschichte und
Gegenwart) und die Tabellen der Lexikogrammatik für Klasse 7 und 8 (reflexive Verben, Modalverben, Imperativ,
passato prossimo, Teilungsartikel, Possessivbegleiter, bello, Steigerung, Zahlen ab 100, Ordnungszahlen,
verschmolzene Präpositionen, stare + gerundio). Zwei Themen wiederholen Klasse 6 (Begrüßung, Artikel, Genus, Plural,
Zahlen bis 100, Präsens, essere/avere, c'è/ci sono, Fragen). Alle Sätze sind für Lernorbit selbst geschrieben.

Italienische Antworten nutzen exact=True (Groß/klein zählt, keine Tippfehler-Toleranz). variants() ergänzt dabei:
- Antworten ohne ? ! am Ende und mit beiden Apostrophen (' und ’).
- den ersten Buchstaben groß und klein (Satzanfang zählt nicht).
- eine Schreibweise ohne Akzent, außer der Akzent ist das Lernziel (strict=True, z. B. è/e, perché, può, città).
  Vokabeln sind immer strict.
"""
import json
import sys
import unicodedata

T = []
cur = {"topic": None, "n": 0}

_ACC = str.maketrans("àèéìíòóùÀÈÉÌÒÙ", "aeeiioouAEEIOU")


def variants(answers, strict=False):
    out = []

    def push(x):
        x = x.strip()
        if x and x not in out:
            out.append(x)

    for a in answers:
        a = unicodedata.normalize("NFC", a)
        forms = [a, a.rstrip("?!").strip()]
        forms += [f.replace("'", "’") for f in forms]
        if not strict:
            forms += [f.translate(_ACC) for f in forms]
        for f in forms:
            push(f)
            if f:
                push(f[0].upper() + f[1:])
                push(f[0].lower() + f[1:])
    return out


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", text=None, **kw):
    cur["n"] += 1
    t = {"id": f"ita-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    t.update(kw)
    if text:
        t["text"] = text
    if hint:
        t["hint"] = hint
    t["explain"] = explain
    T.append(t)


def mc(q, options, answer, explain, hint="", text=None):
    assert len(set(options)) == len(options), q
    add("mc", q, explain, hint, text, options=options, answer=answer)


def multi(q, options, answer, explain, hint="", text=None):
    add("multi", q, explain, hint, text, options=options, answer=answer)


def tf(q, answer, explain, hint="", text=None):
    add("tf", q, explain, hint, text, answer=answer)


def short(q, answers, explain, hint="", text=None):
    """Deutsche Antwort oder Sachantwort: mit Tippfehler-Toleranz."""
    add("short", q, explain, hint, text, answers=answers)


def it(q, answers, explain, hint="", text=None, strict=False):
    """Italienische Antwort: Schreibweise zählt."""
    add("short", q, explain, hint, text, answers=variants(answers, strict), exact=True)


def cloze(q, gaps, explain, hint="", text=None, strict=False):
    gaps = [variants(g, strict) for g in gaps]
    add("cloze", q, explain, hint, text, gaps=gaps, exact=True)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"ita-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


ART = ("il", "lo", "la", "i", "gli", "le")


def vocab(words, label, tip=""):
    """Vokabelliste [(italienisch, deutsch, [deutsche Alternativen])]: abwechselnd Deutsch→Italienisch und
    Italienisch→Deutsch, dazu Zuordnungen in Fünfergruppen."""
    for i, (s, d, alt) in enumerate(words):
        if i % 2 == 0:
            art = s.split()[0] in ART or s.startswith("l'")
            it(f"Wie heißt „{d}“ auf Italienisch?" + (" Schreib den Artikel mit." if art else ""),
               [s], f"„{d}“ heißt auf Italienisch „{s}“.", tip, strict=True)
        else:
            short(f"Was bedeutet „{s}“ auf Deutsch?", [d] + alt, f"„{s}“ bedeutet „{d}“.")
    for k in range(0, len(words) - 2, 5):
        grp = words[k:k + 5]
        if len(grp) >= 3:
            match(f"Wortschatz {label}, Teil {k // 5 + 1}: Ordne die italienischen Wörter ihrer deutschen Bedeutung zu.",
                  [[s, d] for s, d, _ in grp], "Lerne Nomen immer mit Artikel, dann weißt du auch das Genus.")


W6 = "Wiederholung aus Klasse 6 (erstes Lernjahr). Der Lehrplan baut in Klasse 7/8 darauf auf."
TOPICS = [
    {"id": "basi", "name": "Begrüßen, Artikel, Plural und Zahlen bis 100", "grade": "6", "note": W6},
    {"id": "presente", "name": "Präsens: Verben auf -are/-ere/-ire, essere, avere, c'è/ci sono, Fragen", "grade": "6", "note": W6},
    {"id": "famiglia", "name": "Persönliches: Familie, Aussehen, Kleidung", "grade": "7/8"},
    {"id": "scuola", "name": "Schule, Uhrzeit und Zahlen", "grade": "7/8"},
    {"id": "tempo_libero", "name": "Freizeit, Hobbys, piacere und Modalverben", "grade": "7/8"},
    {"id": "cibo", "name": "Essen, Einkaufen und italienische Küche", "grade": "7/8"},
    {"id": "citta", "name": "Wohnort, Stadt, Weg und Wetter", "grade": "7/8"},
    {"id": "giornata", "name": "Tagesablauf und reflexive Verben", "grade": "7/8"},
    {"id": "passato", "name": "Vergangenheit: passato prossimo", "grade": "7/8"},
    {"id": "italia", "name": "Landeskunde Italien: Städte, Geografie, Feste, Persönlichkeiten", "grade": "7/8"},
]

# ------------------------------------------------------------------ Grundlagen (6)
topic("basi")
mc("Wie begrüßt du deine Lehrerin am Vormittag höflich?", ["Buongiorno", "Buonanotte", "Arrivederci", "Prego"], 0,
   "Buongiorno sagt man bis zum Nachmittag, buonasera am späten Nachmittag und Abend, buonanotte vor dem Schlafengehen.")
mc("Was sagst du, bevor du schlafen gehst?", ["Buonanotte", "Buongiorno", "Buon appetito", "Piacere"], 0,
   "Buonanotte heißt „Gute Nacht“.")
match("Ordne die Ausdrücke ihrer Bedeutung zu.",
      [["Grazie", "Danke"], ["Per favore", "Bitte (bei einer Bitte)"], ["Prego", "Gern geschehen"], ["A domani", "Bis morgen"],
       ["Arrivederci", "Auf Wiedersehen"]], "Diese Höflichkeitsformen brauchst du jeden Tag.")
tf("„Ciao“ kann man zur Begrüßung und zum Abschied sagen.", True,
   "Richtig. Ciao heißt „Hallo“ und „Tschüss“. Man sagt es zu Freunden und Familie, nicht zu Fremden oder Lehrkräften.")
mc("Wie fragst du jemanden in deinem Alter nach dem Namen?", ["Come ti chiami?", "Quanti anni hai?", "Di dove sei?", "Dove abiti?"], 0,
   "Come ti chiami? heißt wörtlich „Wie nennst du dich?“. Die Antwort: Mi chiamo …")
it("Ergänze die Antwort: „Come ti chiami?“ – „___ chiamo Lea.“ Schreib nur das fehlende Wort.", ["Mi"],
   "Mi chiamo Lea. chiamarsi ist reflexiv: mi chiamo, ti chiami, si chiama.", "Reflexivpronomen der 1. Person Singular.")
mc("Was bedeutet „Quanti anni hai?“", ["Wie alt bist du?", "Wie heißt du?", "Woher kommst du?", "Wie geht es dir?"], 0,
   "Im Italienischen „hat“ man Jahre: Ho tredici anni = Ich bin dreizehn Jahre alt.")
tf("Wenn man 13 Jahre alt ist, sagt man auf Italienisch „Sono tredici anni“.", False,
   "Falsch. Das Alter drückt man mit avere aus: Ho tredici anni.")
mc("Was antwortest du auf „Come stai?“?", ["Bene, grazie. E tu?", "Mi chiamo Ben.", "Sono di Erfurt.", "Ho dodici anni."], 0,
   "Come stai? heißt „Wie geht es dir?“. Antworten: benissimo, bene, così così, male.")
mc("Du fragst deinen Lehrer höflich, wie es ihm geht. Was sagst du?", ["Come sta?", "Come stai?", "Come ti chiami?", "Come va a scuola?"], 0,
   "Erwachsene, die man nicht duzt, spricht man mit Lei an. Das Verb steht dann in der 3. Person: Come sta?")
order("Ordne das kurze Gespräch.", ["Ciao! Come ti chiami?", "Mi chiamo Jonas. E tu?", "Io mi chiamo Mia. Di dove sei?",
                                    "Sono di Jena. E tu?", "Sono di Weimar. Piacere!"],
      "Begrüßung, Name, Gegenfrage, Herkunft – so verläuft ein typisches erstes Gespräch.")
mc("Welcher Artikel passt? ___ libro", ["il", "lo", "la", "l'"], 0,
   "libro ist männlich und beginnt mit einem einfachen Konsonanten: il libro.", "Endung -o → meist männlich.")
mc("Welcher Artikel passt? ___ studente", ["lo", "il", "la", "l'"], 0,
   "Vor s + Konsonant (st, sp, sc …), vor z, gn, ps und y steht lo: lo studente, lo zaino.")
mc("Welcher Artikel passt? ___ amica", ["l'", "la", "lo", "il"], 0,
   "Vor Vokal wird la (und lo) zu l': l'amica, l'amico.")
mc("Welcher Artikel passt? ___ zaino", ["lo", "il", "la", "i"], 0, "Vor z steht lo: lo zaino, lo zio.")
mc("Welcher Artikel passt? ___ casa", ["la", "il", "lo", "gli"], 0, "casa endet auf -a und ist weiblich: la casa.")
multi("Welche Nomen sind weiblich?", ["mano", "problema", "città", "giornale"], [0, 2],
      "la mano und la città sind weiblich. il problema (auf -a!) und il giornale sind männlich. Bei Nomen auf -e muss man das Genus lernen.")
it("Bilde den Plural mit Artikel: il ragazzo", ["i ragazzi"],
   "Männliche Nomen auf -o bilden den Plural auf -i. il wird zu i.")
it("Bilde den Plural mit Artikel: la ragazza", ["le ragazze"],
   "Weibliche Nomen auf -a bilden den Plural auf -e. la wird zu le.")
it("Bilde den Plural mit Artikel: lo studente", ["gli studenti"],
   "Nomen auf -e haben im Plural -i. lo wird zu gli.")
it("Bilde den Plural mit Artikel: l'amico", ["gli amici"],
   "l'amico ist männlich, deshalb im Plural gli amici. Achtung: amico → amici (ohne h).")
it("Bilde den Plural mit Artikel: la città", ["le città"],
   "Nomen, die auf einen betonten Vokal mit Akzent enden, bleiben im Plural gleich: la città → le città.", strict=True)
it("Bilde den Plural mit Artikel: il fiore", ["i fiori"], "Nomen auf -e: Plural auf -i. il fiore → i fiori.")
cloze("Setze den unbestimmten Artikel ein: Ho ___ fratello e ___ sorella.", [["un"], ["una"]],
      "un vor männlichen, una vor weiblichen Nomen.")
cloze("Setze den unbestimmten Artikel ein: Ho ___ zio e ___ amica.", [["uno"], ["un'"]],
      "uno vor s + Konsonant und z (uno zio), un' vor weiblichen Nomen mit Vokal (un'amica).")
mc("Welche Form mit unbestimmtem Artikel ist richtig?", ["un'amica", "un amica", "uno amica", "una amica"], 0,
   "Vor Vokal wird una zu un' verkürzt. Beim männlichen un amico steht kein Apostroph.")
cloze("Ergänze die Adjektivendung: una ragazza simpatic___, due ragazzi alt___", [["a"], ["i"]],
      "Adjektive passen sich in Genus und Zahl an: simpatica (weiblich Singular), alti (männlich Plural).")
mc("Welche Form ist richtig (Artikel, Nomen, Adjektiv)?", ["le case bianche", "le case bianchi", "le case bianca", "la case bianche"], 0,
   "Artikel, Nomen und Adjektiv stimmen überein: weiblich Plural → le … -e. bianca → bianche (mit h).")
mc("Ergänze: un ragazzo inglese, una ragazza ___", ["inglese", "inglesa", "ingleso", "inglesi"], 0,
   "Adjektive auf -e sind im Singular für männlich und weiblich gleich: inglese.")
match("Ordne die Zahlen zu.", [["quindici", "15"], ["venti", "20"], ["trentadue", "32"], ["cinquanta", "50"], ["cento", "100"]],
      "Zehner und Einer schreibt man im Italienischen zusammen: trentadue.")
it("Schreib die Zahl 16 auf Italienisch.", ["sedici"], "16 = sedici. Ab 17 heißt es dicia-: diciassette, diciotto, diciannove.")
it("Schreib die Zahl 28 auf Italienisch.", ["ventotto"],
   "Vor uno und otto fällt der Endvokal des Zehners weg: ventuno, ventotto.")
it("Schreib die Zahl 23 auf Italienisch.", ["ventitré"],
   "Endet eine Zahl auf -tre, bekommt sie einen Akzent: ventitré, trentatré.", strict=True)
short("Welche Zahl ist „settantuno“? Schreib die Ziffern.", ["71"], "settanta = 70, uno = 1, der Vokal a fällt weg.")
short("Welche Zahl ist „novantotto“? Schreib die Ziffern.", ["98"], "novanta = 90, otto = 8.")
mc("Wie heißt 60 auf Italienisch?", ["sessanta", "settanta", "sedici", "seicento"], 0,
   "60 = sessanta, 70 = settanta, 16 = sedici, 600 = seicento.")
tf("Im Italienischen werden Wochentage und Monatsnamen kleingeschrieben.", True,
   "Richtig: lunedì, a marzo. Auch Sprachen und Nationalitäten schreibt man klein: l'italiano, tedesco.")
match("Ordne die Länder den Sprachen zu.", [["la Germania", "il tedesco"], ["l'Italia", "l'italiano"], ["la Francia", "il francese"],
                                           ["la Spagna", "lo spagnolo"], ["l'Inghilterra", "l'inglese"]],
      "Sprachen werden im Italienischen kleingeschrieben und sind männlich.")
it("Lea kommt aus Deutschland. Ergänze: „Sono ___.“", ["tedesca"], "tedesco (männlich), tedesca (weiblich).")
mc("Was bedeutet „Di dove sei?“", ["Woher kommst du?", "Wo wohnst du?", "Wohin gehst du?", "Wer bist du?"], 0,
   "di dove = woher. dove = wo.")
tf("„c“ vor e und i spricht man wie „tsch“ aus, z. B. in ciao und cena.", True,
   "Richtig. Vor a, o, u und vor h spricht man c wie „k“: casa, che.")
mc("Wie spricht man „ch“ in „chiave“ aus?", ["wie „k“", "wie „tsch“", "wie „sch“", "wie „ch“ in „ich“"], 0,
   "ch vor e und i klingt wie „k“: che, chi, chiave. Das h verhindert die „tsch“-Aussprache.")
mc("Wie spricht man „gn“ in „lasagne“ aus?", ["wie „nj“ (ähnlich wie in Champagner)", "g und n getrennt", "wie „ng“ in Ring", "wie „kn“"], 0,
   "gn ist ein Laut, ähnlich wie „nj“: lasagne, bagno, gnocchi.")
vocab([("il ragazzo", "der Junge", ["Junge"]), ("la ragazza", "das Mädchen", ["Mädchen"]),
       ("l'amico", "der Freund", ["Freund", "ein Freund"]), ("l'amica", "die Freundin", ["Freundin"]),
       ("il cane", "der Hund", ["Hund"]), ("il gatto", "die Katze", ["Katze", "Kater", "der Kater"]),
       ("la casa", "das Haus", ["Haus", "Zuhause"]), ("la lingua", "die Sprache", ["Sprache", "Zunge", "die Zunge"]),
       ("la città", "die Stadt", ["Stadt"]), ("la via", "die Straße", ["Straße", "Weg"]),
       ("il nome", "der Name", ["Name", "Vorname"]), ("l'anno", "das Jahr", ["Jahr"]),
       ("la settimana", "die Woche", ["Woche"]), ("il giorno", "der Tag", ["Tag"]),
       ("la parola", "das Wort", ["Wort"])], "Grundlagen")

# ------------------------------------------------------------------ Präsens (6)
topic("presente")
PERS = ["io", "tu", "lui/lei", "noi", "voi", "loro"]
REG = {
    "parlare": ["parlo", "parli", "parla", "parliamo", "parlate", "parlano"],
    "abitare": ["abito", "abiti", "abita", "abitiamo", "abitate", "abitano"],
    "mangiare": ["mangio", "mangi", "mangia", "mangiamo", "mangiate", "mangiano"],
    "prendere": ["prendo", "prendi", "prende", "prendiamo", "prendete", "prendono"],
    "leggere": ["leggo", "leggi", "legge", "leggiamo", "leggete", "leggono"],
    "dormire": ["dormo", "dormi", "dorme", "dormiamo", "dormite", "dormono"],
}
for v, forms in REG.items():
    cloze(f"Konjugiere „{v}“ im Präsens: io ___, tu ___, noi ___, loro ___",
          [[forms[0]], [forms[1]], [forms[3]], [forms[5]]],
          f"{v}: " + ", ".join(f"{p} {f}" for p, f in zip(PERS, forms)) + ".",
          "Stamm + Endung. -are: o, i, a, iamo, ate, ano · -ere: o, i, e, iamo, ete, ono · -ire: o, i, e, iamo, ite, ono")
it("Bilde die Form: voi (parlare)", ["parlate"], "voi-Formen: -ate (parlate), -ete (prendete), -ite (dormite).")
it("Bilde die Form: noi (dormire)", ["dormiamo"], "Die noi-Form endet bei allen Verben auf -iamo.")
it("Bilde die Form: lei (lavorare)", ["lavora"], "-are-Verb, 3. Person Singular: Stamm + a → lavora.")
it("Bilde die Form: loro (vedere)", ["vedono"], "-ere-Verb, 3. Person Plural: Stamm + ono → vedono.")
it("Bilde die Form: tu (giocare)", ["giochi"],
   "Bei -care und -gare schiebt man vor i ein h ein, damit der Laut gleich bleibt: giochi, giochiamo.", "Denk an das h.")
it("Bilde die Form: tu (cercare)", ["cerchi"], "cercare → tu cerchi, noi cerchiamo (mit h).")
match("Ordne die Formen von essere zu.", [["io", "sono"], ["tu", "sei"], ["lei", "è"], ["noi", "siamo"], ["voi", "siete"]],
      "essere ist unregelmäßig: sono, sei, è, siamo, siete, sono.")
match("Ordne die Formen von avere zu.", [["io", "ho"], ["tu", "hai"], ["lui", "ha"], ["noi", "abbiamo"], ["loro", "hanno"]],
      "avere: ho, hai, ha, abbiamo, avete, hanno. Das h spricht man nicht.")
tf("Bei „ho“, „hai“, „ha“ und „hanno“ spricht man das h nicht aus.", True,
   "Richtig. Das h zeigt nur, dass es Formen von avere sind (ha = er hat, a = nach/in).")
mc("è oder e? Mia ___ italiana.", ["è", "e", "ha", "sono"], 0, "è (mit Akzent) = ist. e (ohne Akzent) = und.")
cloze("Setze è (ist) oder e (und) ein: Ben ___ tedesco ___ Mia ___ italiana.", [["è"], ["e"], ["è"]],
      "è mit Akzent ist die Verbform von essere, e ohne Akzent heißt „und“.", "Akzent beachten!", strict=True)
mc("Übersetze: Wir haben einen Hund.", ["Abbiamo un cane.", "Siamo un cane.", "Avete un cane.", "Hanno un cane."], 0,
   "avere, 1. Person Plural: abbiamo.")
mc("Übersetze: Ich habe Hunger.", ["Ho fame.", "Sono fame.", "Faccio fame.", "Ho la fame."], 0,
   "Hunger und Durst „hat“ man ohne Artikel: ho fame, ho sete.")
mc("Was passt? Nella mia classe ___ venti alunni.", ["ci sono", "c'è", "è", "sono"], 0,
   "c'è = es gibt (Singular), ci sono = es gibt (Plural). venti alunni ist Plural.")
mc("Was passt? Nella mia città ___ un museo.", ["c'è", "ci sono", "è", "ha"], 0, "un museo ist Singular → c'è.")
cloze("Ergänze c'è oder ci sono: Nel mio zaino ___ un libro e ___ tre quaderni.", [["c'è"], ["ci sono"]],
      "un libro (Singular) → c'è, tre quaderni (Plural) → ci sono.", strict=True)
it("Verneine den Satz: Parlo inglese.", ["Non parlo inglese."], "Die Verneinung non steht direkt vor dem Verb.")
mc("Welcher Satz ist richtig verneint?", ["Non mangio la carne.", "Mangio non la carne.", "Io mangio la carne non.", "Mangio la non carne."], 0,
   "non steht vor dem konjugierten Verb.")
mc("Was bedeutet „Dove abiti?“", ["Wo wohnst du?", "Woher kommst du?", "Wann kommst du?", "Wie alt bist du?"], 0,
   "dove = wo, abitare = wohnen.")
match("Ordne die Fragewörter zu.", [["chi", "wer"], ["che cosa", "was"], ["dove", "wo"], ["quando", "wann"], ["perché", "warum"]],
      "Fragewörter stehen am Anfang der Frage: Quando arrivi?")
it("Wie heißt „warum“ auf Italienisch?", ["perché"],
   "perché heißt „warum“ und „weil“. Achte auf den Akzent: é.", strict=True)
mc("Wie fragst du, wann der Film beginnt?", ["Quando comincia il film?", "Dove comincia il film?", "Chi comincia il film?",
                                             "Perché comincia il film?"], 0, "quando = wann.")
tf("Man kann im Italienischen aus einem Aussagesatz eine Frage machen, indem man nur die Satzmelodie hebt.", True,
   "Richtig: Parli italiano. → Parli italiano? Die Wortstellung bleibt oft gleich.")
cloze("Konjugiere „finire“: io ___, tu ___, noi ___, loro ___", [["finisco"], ["finisci"], ["finiamo"], ["finiscono"]],
      "finire gehört zu den -isc-Verben: finisco, finisci, finisce, finiamo, finite, finiscono. noi und voi haben kein -isc-.")
it("Bilde die Form: lei (capire)", ["capisce"], "capire ist ein -isc-Verb: capisco, capisci, capisce …")
mc("Übersetze: Ich mag lieber Pizza.", ["Preferisco la pizza.", "Prefero la pizza.", "Preferio la pizza.", "Preferiamo la pizza."], 0,
   "preferire ist ein -isc-Verb: preferisco.")
tf("Das Subjektpronomen (io, tu …) lässt man im Italienischen oft weg.", True,
   "Richtig. Die Verbendung zeigt schon die Person: Parlo italiano = Ich spreche Italienisch.")
mc("Mit welchem Pronomen sprichst du eine erwachsene Fremde höflich an?", ["Lei", "tu", "voi", "loro"], 0,
   "Die Höflichkeitsform ist Lei (großgeschrieben) mit dem Verb in der 3. Person Singular.")
cloze("Höflichkeitsform: Signora Rossi, di dove ___ (essere, Lei)?", [["è"]],
      "Lei + 3. Person Singular: Lei è.", strict=True)
order("Bringe die Wörter in die richtige Reihenfolge.", ["Mia", "non", "abita", "a", "Roma."],
      "Subjekt – non – Verb – Ortsangabe: Mia non abita a Roma.")
mc("Welche Präposition passt? Abito ___ Erfurt.", ["a", "in", "da", "su"], 0, "Vor Städten steht a: abito a Erfurt.")
mc("Welche Präposition passt? Abito ___ Germania.", ["in", "a", "da", "su"], 0, "Vor Ländern und Regionen steht in: in Germania, in Turingia.")
mc("Ergänze: Che cosa ___ (tu) oggi?", ["fai", "fa", "fate", "faccio"], 0, "fare: faccio, fai, fa, facciamo, fate, fanno.")
match("Ordne die Formen von andare zu.", [["io", "vado"], ["tu", "vai"], ["lui", "va"], ["noi", "andiamo"], ["loro", "vanno"]],
      "andare ist unregelmäßig: vado, vai, va, andiamo, andate, vanno.")
it("Bilde die Form: noi (fare)", ["facciamo"], "fare: noi facciamo.")
mc("Welches Bindewort passt? Mi piace la matematica, ___ non mi piace la fisica.", ["ma", "e", "perché", "o"], 0,
   "ma = aber, e = und, perché = weil, o = oder.")
vocab([("ascoltare", "zuhören", ["hören", "anhören"]), ("guardare", "anschauen", ["schauen", "ansehen", "sehen"]),
       ("lavorare", "arbeiten", []), ("cantare", "singen", []), ("aprire", "öffnen", ["aufmachen"]),
       ("chiudere", "schließen", ["zumachen"]), ("rispondere", "antworten", []), ("chiedere", "fragen", ["bitten"]),
       ("arrivare", "ankommen", []), ("cominciare", "anfangen", ["beginnen"])], "Verben")
free("Stell dich auf Italienisch in fünf Sätzen vor: Name, Alter, Wohnort, Sprachen und was du (nicht) magst.",
     "Ciao! Mi chiamo Ben e ho tredici anni. Abito a Gotha, in Germania. Parlo tedesco e inglese e studio l'italiano. "
     "Mi piace il calcio, ma non mi piace la pizza con il pesce.",
     ["Name mit mi chiamo", "Alter mit ho … anni", "Wohnort mit abito a", "Verben richtig konjugiert"])

# ------------------------------------------------------------------ Familie, Aussehen, Kleidung (7/8)
topic("famiglia")
vocab([("il padre", "der Vater", ["Vater", "Papa"]), ("la madre", "die Mutter", ["Mutter", "Mama"]),
       ("il fratello", "der Bruder", ["Bruder"]), ("la sorella", "die Schwester", ["Schwester"]),
       ("il nonno", "der Großvater", ["Großvater", "Opa", "der Opa"]), ("la nonna", "die Großmutter", ["Großmutter", "Oma", "die Oma"]),
       ("lo zio", "der Onkel", ["Onkel"]), ("la zia", "die Tante", ["Tante"]),
       ("il cugino", "der Cousin", ["Cousin", "Vetter"]), ("la cugina", "die Cousine", ["Cousine", "Kusine"]),
       ("i genitori", "die Eltern", ["Eltern"]), ("il figlio", "der Sohn", ["Sohn"]),
       ("la figlia", "die Tochter", ["Tochter"]), ("il marito", "der Ehemann", ["Ehemann", "Mann"]),
       ("la moglie", "die Ehefrau", ["Ehefrau", "Frau"])], "Familie")
mc("Ergänze: ___ madre è insegnante.", ["Mia", "La mia", "Il mio", "Mio"], 0,
   "Vor Familienmitgliedern im Singular steht kein Artikel: mia madre, mio padre.")
mc("Ergänze: ___ genitori abitano a Jena.", ["I miei", "Miei", "Le mie", "Il mio"], 0,
   "Im Plural steht der Artikel auch bei Familienmitgliedern: i miei genitori, le mie sorelle.")
mc("Ergänze: Ben, dov'è ___ zaino?", ["il tuo", "tuo", "la tua", "i tuoi"], 0,
   "Bei Gegenständen steht der Artikel vor dem Possessivbegleiter: il tuo zaino.")
cloze("Ergänze die Possessivbegleiter: Questa è ___ (meine) sorella e questi sono ___ (meine) fratelli.", [["mia"], ["i miei"]],
      "Singular Familie: ohne Artikel (mia sorella). Plural: mit Artikel (i miei fratelli).")
tf("Vor einem Familienmitglied im Singular steht beim Possessivbegleiter kein Artikel, z. B. mio padre.", True,
   "Richtig. Ausnahme: loro hat immer den Artikel (il loro padre).")
mc("Lea und Ben lieben ihren Hund: Lea e Ben amano ___ cane.", ["il loro", "loro", "il suo", "i loro"], 0,
   "loro (ihr, von mehreren Besitzern) steht immer mit Artikel und verändert sich nicht: il loro cane.")
mc("Das ist Mias Bruder: Questo è ___ fratello.", ["suo", "il suo", "sua", "loro"], 0,
   "suo/sua richtet sich nach dem Besitz (fratello, männlich), nicht nach der Person. Kein Artikel bei Familie im Singular.")
it("Übersetze: meine Großeltern", ["i miei nonni"], "nonni ist Plural, also mit Artikel: i miei nonni.")
mc("Ergänze: Lea ha perso ___ penna.", ["la sua", "il suo", "sua", "suo"], 0,
   "penna ist weiblich: la sua penna. Bei Gegenständen steht der Artikel.")
match("Ordne die Beschreibungen zu.", [["alto", "groß"], ["basso", "klein"], ["magro", "schlank"], ["i capelli ricci", "lockige Haare"],
                                      ["gli occhi azzurri", "blaue Augen"]], "Mit avere beschreibt man Haare und Augen: Ho gli occhi azzurri.")
mc("Ergänze: Mia ha i capelli ___ (blond).", ["biondi", "bionda", "biondo", "bionde"], 0,
   "capelli ist männlich Plural → biondi.")
mc("Ergänze: Jonas ha gli occhi ___ (grün).", ["verdi", "verde", "verda", "verdo"], 0,
   "verde endet auf -e, im Plural -i: occhi verdi.")
cloze("Ergänze die Adjektive: Mia è ___ (groß) e ha i capelli ___ (lang).", [["alta"], ["lunghi"]],
      "Mia → alta (weiblich). capelli → lunghi (männlich Plural, mit h).")
tf("Die Farbadjektive „blu“ und „rosa“ verändern sich nicht: due magliette blu.", True,
   "Richtig. Auch viola bleibt gleich: una gonna viola, due gonne viola.")
mc("Zwei rosa Röcke: Welche Form ist richtig?", ["due gonne rosa", "due gonne rose", "due gonne rosi", "due gonna rosa"], 0,
   "rosa ist unveränderlich.")
mc("Übersetze: eine hellrote Jacke", ["una giacca rosso chiaro", "una giacca rossa chiara", "una giacca chiara rossa", "una giacca rosso chiara"], 0,
   "Zusammengesetzte Farben wie rosso chiaro oder blu scuro bleiben unverändert.")
vocab([("la maglietta", "das T-Shirt", ["T-Shirt", "Shirt"]), ("i pantaloni", "die Hose", ["Hose", "Hosen"]),
       ("la gonna", "der Rock", ["Rock"]), ("le scarpe", "die Schuhe", ["Schuhe"]),
       ("la giacca", "die Jacke", ["Jacke"]), ("il cappello", "der Hut", ["Hut", "Mütze"]),
       ("la camicia", "das Hemd", ["Hemd", "Bluse"]), ("il vestito", "das Kleid", ["Kleid", "Anzug"]),
       ("la felpa", "der Kapuzenpulli", ["Kapuzenpulli", "Hoodie", "Sweatshirt", "Pulli"]), ("il maglione", "der Pullover", ["Pullover", "Pulli"])],
      "Kleidung")
mc("Ergänze: Che ___ ragazzo!", ["bel", "bello", "bell'", "bella"], 0,
   "bello verhält sich wie der Artikel: il ragazzo → bel ragazzo, lo zaino → bello zaino, l'albero → bell'albero.")
mc("Ergänze: Che ___ occhi!", ["begli", "bei", "belli", "belle"], 0, "gli occhi → begli occhi (wie der Artikel gli).")
cloze("Ben ist größer als Jonas: Ben è ___ alto ___ Jonas.", [["più"], ["di"]],
      "Komparativ: più + Adjektiv + di. Akzent auf più!", strict=True)
mc("Ergänze: Mia è meno alta ___ Lea.", ["di", "come", "a", "da"], 0, "Beim Vergleich mit Personen steht di: meno alta di Lea.")
mc("Übersetze: Lea ist so groß wie Mia.", ["Lea è alta come Mia.", "Lea è più alta di Mia.", "Lea è meno alta di Mia.", "Lea è alta di Mia."], 0,
   "Gleichheit: (così) … come oder (tanto) … quanto.")
tf("„Il nonno è più vecchio del padre“ bedeutet: Der Großvater ist älter als der Vater.", True,
   "Richtig. del = di + il.")
mc("Ergänze das Relativpronomen: Ho un'amica ___ abita a Roma.", ["che", "chi", "dove", "quale"], 0,
   "che verbindet als Relativpronomen zwei Sätze: eine Freundin, die in Rom wohnt.")
FAM = ("Mi chiamo Lea, ho tredici anni e abito a Erfurt. Ho un fratello, Ben, che ha nove anni. Mia madre è medico e mio padre "
       "lavora in una banca. Ho i capelli castani e gli occhi verdi. Abbiamo un gatto che si chiama Micio.")
mc("Wie alt ist Ben?", ["9 Jahre", "13 Jahre", "10 Jahre", "19 Jahre"], 0, "„Ben, che ha nove anni“ – nove = 9.", text=FAM)
mc("Welchen Beruf hat Leas Mutter?", ["Ärztin", "Lehrerin", "Bankangestellte", "Verkäuferin"], 0, "„Mia madre è medico“ – medico = Arzt/Ärztin.", text=FAM)
mc("Welche Augenfarbe hat Lea?", ["grün", "braun", "blau", "grau"], 0, "„gli occhi verdi“ = grüne Augen.", text=FAM)
tf("Lea hat einen Hund.", False, "Falsch. Die Familie hat eine Katze: un gatto.", text=FAM)
free("Beschreibe ein Familienmitglied auf Italienisch (Name, Alter, Aussehen, Kleidung, Charakter; 5 Sätze).",
     "Mia nonna si chiama Anna e ha settant'anni. È bassa e ha i capelli grigi e corti. Ha gli occhi azzurri. "
     "Di solito porta una gonna blu e una camicia bianca. È molto simpatica e generosa.",
     ["Possessivbegleiter richtig (mia nonna)", "Alter mit avere", "Adjektive angeglichen", "Kleidung mit portare"])

# ------------------------------------------------------------------ Schule (7/8)
topic("scuola")
vocab([("il quaderno", "das Heft", ["Heft"]), ("la penna", "der Kuli", ["Kuli", "Kugelschreiber", "Füller", "Stift"]),
       ("la matita", "der Bleistift", ["Bleistift"]), ("la gomma", "der Radiergummi", ["Radiergummi", "Radierer"]),
       ("lo zaino", "der Rucksack", ["Rucksack", "Schulranzen", "Ranzen"]), ("l'astuccio", "das Federmäppchen", ["Federmäppchen", "Mäppchen", "Federtasche"]),
       ("il righello", "das Lineal", ["Lineal"]), ("la lavagna", "die Tafel", ["Tafel"]),
       ("il banco", "die Schulbank", ["Schulbank", "Bank", "Tisch", "Schultisch"]), ("la calcolatrice", "der Taschenrechner", ["Taschenrechner"]),
       ("l'aula", "das Klassenzimmer", ["Klassenzimmer", "Klassenraum", "Unterrichtsraum"]), ("la lezione", "die Unterrichtsstunde", ["Unterrichtsstunde", "Stunde", "Unterricht"]),
       ("i compiti", "die Hausaufgaben", ["Hausaufgaben", "Aufgaben"]), ("il voto", "die Note", ["Note", "Schulnote"]),
       ("l'orario", "der Stundenplan", ["Stundenplan"])], "Schule")
match("Ordne die Schulfächer zu.", [["matematica", "Mathematik"], ["storia", "Geschichte"], ["educazione fisica", "Sport"],
                                   ["geografia", "Geografie"], ["inglese", "Englisch"]], "Schulfächer schreibt man klein.")
match("Ordne weitere Schulfächer zu.", [["arte", "Kunst"], ["musica", "Musik"], ["scienze", "Naturwissenschaften"],
                                       ["italiano", "Italienisch"], ["tecnologia", "Technik"]], "Im Italienischen heißt das Fach: l'italiano, la musica …")
order("Ordne die Wochentage, beginnend mit Montag.", ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"],
      "Die Woche beginnt mit lunedì. Montag bis Freitag enden auf -dì (mit Akzent).")
mc("Welcher Tag ist „giovedì“?", ["Donnerstag", "Dienstag", "Mittwoch", "Freitag"], 0, "giovedì = Donnerstag (von Giove = Jupiter).")
it("Wie heißt „Freitag“ auf Italienisch?", ["venerdì"], "venerdì mit Akzent auf dem i.", strict=True)
mc("Es ist 3 Uhr. Che ore sono?", ["Sono le tre.", "È le tre.", "Sono tre.", "È la tre."], 0,
   "Uhrzeit: Sono le + Zahl. Nur bei ein Uhr: È l'una.")
mc("Es ist 1 Uhr. Che ore sono?", ["È l'una.", "Sono le una.", "È una.", "Sono l'una."], 0, "Ein Uhr ist Singular: È l'una.")
mc("Es ist 8:30 Uhr. Che ore sono?", ["Sono le otto e mezza.", "Sono le otto meno mezza.", "Sono le nove e mezza.", "Sono le mezza otto."], 0,
   "halb = e mezza (oder e mezzo), immer nach der vollen Stunde: le otto e mezza = 8:30.")
mc("Es ist 10:15 Uhr. Che ore sono?", ["Sono le dieci e un quarto.", "Sono le dieci meno un quarto.", "Sono le undici meno un quarto.",
                                       "Sono le dieci e tre quarti."], 0, "e un quarto = Viertel nach. meno un quarto = Viertel vor.")
short("„Sono le nove meno un quarto.“ Wie spät ist es? Schreib die Uhrzeit mit Ziffern (z. B. 7:30).",
      ["8:45", "8.45", "08:45", "20:45", "20.45"], "nove meno un quarto = neun minus Viertel = 8:45.")
mc("Was bedeutet „mezzogiorno“?", ["12 Uhr mittags", "Mitternacht", "halb zwölf", "Nachmittag"], 0, "mezzogiorno = Mittag, mezzanotte = Mitternacht.")
cloze("Ergänze: La scuola comincia ___ otto.", [["alle"]], "Um … Uhr: alle (a + le) otto. Um ein Uhr: all'una.")
it("Schreib die Zahl 200 auf Italienisch.", ["duecento"], "200 = duecento, 300 = trecento.")
it("Schreib die Zahl 1000 auf Italienisch.", ["mille"], "1000 = mille, aber 2000 = duemila.")
it("Schreib die Zahl 2000 auf Italienisch.", ["duemila"], "Ab 2000 heißt es -mila: duemila, tremila.")
short("Welche Zahl ist „trecentocinquanta“? Schreib die Ziffern.", ["350"], "trecento = 300, cinquanta = 50.")
mc("Wie liest man die Jahreszahl 2026?", ["duemilaventisei", "duemilleventisei", "venti ventisei", "duemila e venti sei"], 0,
   "Jahreszahlen liest man wie normale Zahlen und schreibt sie zusammen: duemilaventisei.")
match("Ordne die Ordnungszahlen zu.", [["primo", "1."], ["secondo", "2."], ["terzo", "3."], ["quinto", "5."], ["decimo", "10."]],
      "Ordnungszahlen passen sich an: la prima lezione, il terzo giorno.")
mc("Ein italienisches Kind der 7. Klasse geht in die …", ["seconda media", "settima classe", "prima media", "terza media"], 0,
   "Die scuola media (scuola secondaria di primo grado) dauert drei Jahre: prima (6.), seconda (7.) und terza media (8. Klasse).")
tf("In Italien ist 10 die beste Note.", True, "Richtig. Noten gehen von 1 bis 10, ab 6 ist die Leistung ausreichend (sufficiente).")
tf("In Italien sind die Sommerferien kürzer als in Deutschland.", False,
   "Falsch. Die Sommerferien dauern in Italien etwa drei Monate, von Juni bis September.")
mc("Wie heißt die Abschlussprüfung am Ende der Oberschule in Italien?", ["la maturità", "la pagella", "la scuola media", "il diploma di guida"], 0,
   "la maturità (offiziell esame di Stato) entspricht dem Abitur. la pagella ist das Zeugnis.")
match("Was sagt die Lehrerin? Ordne die Aufforderungen zu.", [["Apri il libro!", "Öffne das Buch!"], ["Ascoltate!", "Hört zu!"],
                                                              ["Scrivi!", "Schreib!"], ["Ripetete!", "Wiederholt!"],
                                                              ["Chiudi la porta!", "Schließ die Tür!"]],
      "Imperativ tu: -are → -a (parla), -ere/-ire → -i (scrivi, apri). Imperativ voi = Präsensform (ascoltate).")
mc("Wie fordert die Lehrerin die ganze Klasse auf, zu lesen?", ["Leggete!", "Leggi!", "Legge!", "Leggono!"], 0,
   "Imperativ voi = voi-Form des Präsens: leggete.")
it("Bilde den Imperativ (tu): parlare", ["parla"], "-are-Verben: Imperativ tu endet auf -a: parla!")
it("Bilde den Imperativ (tu): scrivere", ["scrivi"], "-ere- und -ire-Verben: Imperativ tu = tu-Form des Präsens: scrivi!")
mc("Was bedeutet „Posso andare in bagno?“", ["Darf ich auf die Toilette gehen?", "Kann ich das Buch haben?", "Wo ist das Bad?", "Ich gehe baden."], 0,
   "posso = ich kann/darf, il bagno = die Toilette/das Bad.")
mc("Du hast etwas nicht verstanden. Was sagst du?", ["Non ho capito. Può ripetere, per favore?", "Ho capito tutto.", "Apri la finestra!", "Che ore sono?"], 0,
   "Non ho capito = Ich habe nicht verstanden. Può ripetere? = Können Sie wiederholen?")
SCU = ("Ben frequenta la seconda media a Bologna. La scuola comincia alle otto e finisce all'una e mezza. Il lunedì ha "
       "due ore di matematica, poi italiano e inglese. La sua materia preferita è la storia. Il pomeriggio fa i compiti.")
mc("Wann endet Bens Schule?", ["um 13:30 Uhr", "um 8 Uhr", "um 12 Uhr", "um 14:30 Uhr"], 0, "all'una e mezza = um halb zwei.", text=SCU)
mc("Welches Fach mag Ben am liebsten?", ["Geschichte", "Mathematik", "Englisch", "Italienisch"], 0, "la materia preferita = das Lieblingsfach.", text=SCU)
tf("Ben hat montags zwei Stunden Mathematik.", True, "„Il lunedì ha due ore di matematica.“", text=SCU)
free("Beschreibe deinen Schultag auf Italienisch: Wann beginnt die Schule, welche Fächer hast du, welches Fach magst du? (5 Sätze)",
     "La mia scuola comincia alle sette e mezza. Il martedì ho matematica, tedesco e italiano. La mia materia preferita è "
     "la biologia. Le lezioni finiscono all'una. Il pomeriggio faccio i compiti.",
     ["Uhrzeiten mit alle", "Wochentag mit Artikel (il martedì)", "Schulfächer", "Verben im Präsens"])

# ------------------------------------------------------------------ Freizeit (7/8)
topic("tempo_libero")
vocab([("giocare a calcio", "Fußball spielen", []), ("suonare la chitarra", "Gitarre spielen", []),
       ("nuotare", "schwimmen", []), ("ballare", "tanzen", []), ("disegnare", "zeichnen", ["malen"]),
       ("ascoltare la musica", "Musik hören", []), ("andare in bicicletta", "Fahrrad fahren", ["Rad fahren"]),
       ("guardare la TV", "fernsehen", ["Fernsehen schauen"]), ("fare sport", "Sport treiben", ["Sport machen"]),
       ("cucinare", "kochen", []), ("uscire con gli amici", "mit Freunden ausgehen", ["mit Freunden rausgehen", "sich mit Freunden treffen"]),
       ("giocare ai videogiochi", "Videospiele spielen", ["Computerspiele spielen"])], "Freizeit")
mc("Ergänze: Ben ___ il pianoforte.", ["suona", "gioca", "fa", "va"], 0, "Ein Instrument spielt man mit suonare, ein Spiel oder Sport mit giocare.")
mc("Ergänze: Mia ___ a tennis.", ["gioca", "suona", "fa", "va"], 0, "Sportspiele: giocare a + Sportart: gioca a tennis.")
cloze("Ergänze suonare oder giocare: Jonas ___ la batteria e ___ a pallavolo.", [["suona"], ["gioca"]],
      "Instrument → suonare, Spiel/Sport → giocare a.")
mc("Ergänze: Mi ___ i videogiochi.", ["piacciono", "piace", "piaci", "piacciamo"], 0,
   "Was gefällt, ist das Subjekt: i videogiochi (Plural) → piacciono.")
mc("Ergänze: Mi ___ leggere.", ["piace", "piacciono", "piaccio", "piacete"], 0, "Vor einem Infinitiv steht immer piace.")
cloze("Ergänze piace oder piacciono: Ti ___ il calcio? – Sì, e mi ___ anche le partite di basket.", [["piace"], ["piacciono"]],
      "il calcio (Singular) → piace, le partite (Plural) → piacciono.")
mc("Ben mag Musik: ___ piace la musica.", ["Gli", "Le", "Mi", "Ti"], 0, "a Ben = gli (ihm), a Mia = le (ihr).")
mc("Mia mag Pferde: ___ piacciono i cavalli.", ["Le", "Gli", "La", "Lo"], 0, "a Mia = le (ihr).")
tf("„Mi piace“ bedeutet wörtlich „es gefällt mir“.", True, "Richtig. Deshalb richtet sich das Verb nach der Sache, die gefällt.")
it("Übersetze: Ich mag keine Hausaufgaben.", ["Non mi piacciono i compiti."], "Verneinung vor mi: Non mi piacciono …; i compiti → Plural.")
match("Ordne die Formen von potere zu.", [["io", "posso"], ["tu", "puoi"], ["lui", "può"], ["noi", "possiamo"], ["loro", "possono"]],
      "potere = können/dürfen. Nach dem Modalverb steht der Infinitiv: posso venire.")
match("Ordne die Formen von volere zu.", [["io", "voglio"], ["tu", "vuoi"], ["lei", "vuole"], ["noi", "vogliamo"], ["voi", "volete"]],
      "volere = wollen. Höflicher: vorrei (ich möchte).")
match("Ordne die Formen von dovere zu.", [["io", "devo"], ["tu", "devi"], ["lui", "deve"], ["noi", "dobbiamo"], ["loro", "devono"]],
      "dovere = müssen.")
mc("Übersetze: Ich kann heute nicht kommen.", ["Oggi non posso venire.", "Oggi non voglio venire.", "Oggi non devo venire.", "Oggi non posso vengo."], 0,
   "potere + Infinitiv: posso venire.")
it("Bilde die Form: lui (potere)", ["può"], "lui può – mit Akzent auf dem o.", strict=True)
cloze("Vuoi venire al cinema? – No, ___ (müssen, ich) studiare.", [["devo"]], "dovere: devo.")
mc("Wie lädst du Mia ins Kino ein?", ["Vuoi venire al cinema con me?", "Devi andare al cinema.", "Sei al cinema?", "Vai al cinema con te?"], 0,
   "Vuoi venire …? = Willst du … kommen? con me = mit mir.")
match("Ordne die Reaktionen zu.", [["Volentieri!", "Gerne!"], ["Mi dispiace, non posso.", "Tut mir leid, ich kann nicht."],
                                  ["Perché no?", "Warum nicht?"], ["D'accordo.", "Einverstanden."], ["Che peccato!", "Wie schade!"]],
      "So nimmst du eine Einladung an oder lehnst sie höflich ab.")
order("Ordne von „nie“ bis „immer“.", ["mai", "qualche volta", "spesso", "sempre"], "mai = nie, qualche volta = manchmal, spesso = oft, sempre = immer.")
mc("Ich sehe nie fern: Non guardo ___ la TV.", ["mai", "sempre", "spesso", "ancora"], 0,
   "Doppelte Verneinung: non … mai = nie.")
cloze("Ergänze: In estate andiamo ___ mare, in inverno andiamo ___ montagna.", [["al"], ["in"]],
      "Feste Wendungen: al mare (ans Meer), in montagna (in die Berge).")
mc("Was macht Ben gerade? Ben ___ giocando a calcio.", ["sta", "è", "ha", "va"], 0,
   "stare + gerundio drückt aus, was gerade passiert: sta giocando = er spielt gerade.")
it("Bilde stare + gerundio: io (leggere)", ["sto leggendo"], "-ere → -endo: leggendo. -are → -ando: giocando.")
mc("Was bedeutet „il fine settimana“?", ["das Wochenende", "das Ende der Woche in der Schule", "der Feiertag", "der Ferientag"], 0,
   "il fine settimana = das Wochenende: Il fine settimana vado in piscina.")
FRE = ("Jonas ha tredici anni e ama lo sport. Il lunedì e il giovedì gioca a calcio con la sua squadra. Il mercoledì "
       "suona la chitarra. Il fine settimana va in bicicletta con suo padre. Non gli piace guardare la TV.")
mc("Wie oft spielt Jonas Fußball?", ["zweimal pro Woche", "einmal pro Woche", "jeden Tag", "nur am Wochenende"], 0,
   "lunedì e giovedì = Montag und Donnerstag.", text=FRE)
mc("Was macht Jonas am Mittwoch?", ["Er spielt Gitarre.", "Er spielt Fußball.", "Er fährt Rad.", "Er sieht fern."], 0,
   "„Il mercoledì suona la chitarra.“", text=FRE)
tf("Jonas sieht gern fern.", False, "Falsch: „Non gli piace guardare la TV.“", text=FRE)
mc("Mit wem fährt Jonas am Wochenende Rad?", ["mit seinem Vater", "mit seiner Mannschaft", "mit seiner Schwester", "allein"], 0,
   "„con suo padre“ = mit seinem Vater.", text=FRE)
it("Bilde die Form: io (uscire)", ["esco"], "uscire ist unregelmäßig: esco, esci, esce, usciamo, uscite, escono.")
it("Bilde die Form: loro (venire)", ["vengono"], "venire: vengo, vieni, viene, veniamo, venite, vengono.")
mc("Übersetze: Ich möchte ins Schwimmbad gehen.", ["Vorrei andare in piscina.", "Vorrei vado in piscina.", "Voglio andando in piscina.",
                                                   "Vorrei andare a piscina."], 0, "vorrei + Infinitiv; andare in piscina = ins Schwimmbad gehen.")
mc("Was bedeutet „le vacanze“?", ["die Ferien", "die Freizeit", "das Wochenende", "die Hobbys"], 0,
   "le vacanze = die Ferien, der Urlaub. il tempo libero = die Freizeit.")
cloze("Ergänze im Präsens: Il sabato Mia ___ (uscire) con le amiche e ___ (fare) shopping.", [["esce"], ["fa"]],
      "uscire: lei esce. fare: lei fa.")
tf("„Faccio sport“ bedeutet: Ich treibe Sport.", True, "Richtig. Viele Freizeitaktivitäten bildet man mit fare: fare sport, fare una passeggiata.")
free("Schreib auf Italienisch, was du in deiner Freizeit machst und was du gern und nicht gern magst (5 Sätze).",
     "Nel tempo libero gioco a pallavolo e suono il pianoforte. Il sabato esco con le mie amiche. Mi piace molto ballare. "
     "Non mi piacciono i videogiochi. La domenica vado spesso in bicicletta.",
     ["giocare/suonare richtig", "piace/piacciono richtig", "Häufigkeitsangaben", "Wochentage mit Artikel"])

# ------------------------------------------------------------------ Essen und Einkaufen (7/8)
topic("cibo")
vocab([("il pane", "das Brot", ["Brot"]), ("il latte", "die Milch", ["Milch"]), ("il formaggio", "der Käse", ["Käse"]),
       ("la carne", "das Fleisch", ["Fleisch"]), ("il pesce", "der Fisch", ["Fisch"]), ("la frutta", "das Obst", ["Obst", "Früchte"]),
       ("la verdura", "das Gemüse", ["Gemüse"]), ("l'acqua", "das Wasser", ["Wasser"]), ("il succo", "der Saft", ["Saft"]),
       ("la mela", "der Apfel", ["Apfel"]), ("il pomodoro", "die Tomate", ["Tomate"]), ("l'uovo", "das Ei", ["Ei"]),
       ("il burro", "die Butter", ["Butter"]), ("lo zucchero", "der Zucker", ["Zucker"]), ("il gelato", "das Eis", ["Eis", "Speiseeis", "Eiscreme"])],
      "Essen")
it("Bilde den Plural mit Artikel: l'uovo", ["le uova"], "Ausnahme: l'uovo (männlich) → le uova (weiblich im Plural).")
mc("Ergänze den Teilungsartikel: Vorrei ___ pane.", ["del", "della", "dello", "dei"], 0,
   "Teilungsartikel = di + bestimmter Artikel: di + il = del. Er heißt „etwas, einige“.")
mc("Ergänze: Compro ___ mele.", ["delle", "dei", "degli", "della"], 0, "di + le = delle mele (einige Äpfel).")
mc("Ergänze: Metto ___ zucchero nel caffè.", ["dello", "del", "della", "degli"], 0, "di + lo = dello zucchero.")
cloze("Ergänze die Teilungsartikel: Mangio ___ pasta e ___ spinaci.", [["della"], ["degli"]],
      "di + la = della, di + gli = degli.")
mc("Ergänze: Bevo ___ acqua.", ["dell'", "della", "dello", "del"], 0, "di + l' = dell'acqua.")
match("Ordne die Mengenangaben zu.", [["un chilo di", "1 kg"], ["mezzo chilo di", "500 g"], ["un etto di", "100 g"],
                                     ["un litro di", "1 Liter"], ["una bottiglia di", "eine Flasche"]],
      "Nach Mengenangaben steht nur di ohne Artikel: un chilo di mele.")
mc("Ein Kilo Tomaten: Welche Form ist richtig?", ["un chilo di pomodori", "un chilo dei pomodori", "un chilo pomodori", "un chilo da pomodori"], 0,
   "Nach Mengenangaben steht di ohne Artikel.")
order("Ordne das Gespräch auf dem Markt.", ["Buongiorno, desidera?", "Vorrei un chilo di mele, per favore.", "Ecco a Lei. Altro?",
                                            "No, basta così. Quanto costa?", "Due euro e cinquanta."],
      "Verkäufer fragt, Kundin bestellt, Verkäufer gibt die Ware, Kundin fragt nach dem Preis.")
mc("Wie fragst du nach dem Preis?", ["Quanto costa?", "Quanti anni hai?", "Che ore sono?", "Come stai?"], 0, "Quanto costa? = Wie viel kostet das?")
cloze("Ergänze costa oder costano: Quanto ___ il gelato? Quanto ___ le fragole?", [["costa"], ["costano"]],
      "Singular → costa, Plural → costano.")
mc("Was bedeutet „Vorrei …“?", ["Ich hätte gern …", "Ich habe …", "Ich muss …", "Ich war …"], 0,
   "vorrei (von volere) ist die höfliche Form: Ich möchte / hätte gern.")
match("Ordne die Mahlzeiten zu.", [["la colazione", "das Frühstück"], ["il pranzo", "das Mittagessen"], ["la cena", "das Abendessen"],
                                  ["la merenda", "der Snack am Nachmittag"]], "fare colazione = frühstücken, pranzare, cenare.")
order("Ordne die Gänge eines italienischen Essens.", ["l'antipasto", "il primo", "il secondo con il contorno", "il dolce"],
      "Vorspeise, erster Gang (Pasta, Risotto, Suppe), Hauptgang (Fleisch, Fisch) mit Beilage, Nachtisch.")
mc("Was isst man typischerweise als „primo piatto“?", ["Pasta oder Risotto", "Fleisch oder Fisch", "Kuchen", "Obstsalat"], 0,
   "Der primo ist meist Pasta, Risotto oder Suppe. Fleisch oder Fisch kommen als secondo.")
mc("Was frühstücken viele Italienerinnen und Italiener?", ["einen Cappuccino und ein Cornetto", "Wurstbrot und Ei", "Pasta mit Tomatensoße", "Gemüsesuppe"], 0,
   "Das italienische Frühstück ist meist süß und klein, oft in einer Bar.")
tf("Die Pizza Margherita zeigt mit Basilikum, Mozzarella und Tomate die Farben der italienischen Flagge.", True,
   "Richtig: grün, weiß, rot.")
mc("Aus welcher Stadt stammt die Pizza?", ["Napoli", "Milano", "Torino", "Venezia"], 0, "Die Pizza wurde in Neapel (Napoli) berühmt.")
mc("Was ist Parmigiano Reggiano?", ["ein Hartkäse", "ein Schinken", "eine Nudelsorte", "ein Nachtisch"], 0,
   "Parmigiano Reggiano ist ein Hartkäse aus der Gegend um Parma und Reggio Emilia.")
mc("Was ist ein Tiramisù?", ["ein Nachtisch mit Kaffee und Mascarpone", "eine Pizza mit Schinken", "eine Gemüsesuppe", "ein Brot"], 0,
   "Tiramisù heißt wörtlich „zieh mich hoch“ und ist ein Dessert.")
match("Im Restaurant: Ordne zu.", [["il menù", "die Speisekarte"], ["il cameriere", "der Kellner"], ["il conto", "die Rechnung"],
                                  ["la mancia", "das Trinkgeld"], ["il coperto", "die Gedeckgebühr"]],
      "Il conto, per favore! = Die Rechnung, bitte!")
mc("Übersetze: Ich habe Durst.", ["Ho sete.", "Sono sete.", "Ho fame.", "Faccio sete."], 0, "avere sete = Durst haben.")
match("Ordne die Formen von bere zu.", [["io", "bevo"], ["tu", "bevi"], ["lei", "beve"], ["noi", "beviamo"], ["loro", "bevono"]],
      "bere (trinken) bildet die Formen mit dem Stamm bev-.")
it("Bestelle höflich ein Wasser: „___ un'acqua, per favore.“ Schreib das fehlende Wort.", ["Vorrei"],
   "vorrei = ich hätte gern. Höflicher als voglio.")
tf("Mit „la bar“ meint man in Italien ein Café, in dem man morgens Kaffee trinkt.", False,
   "Falsch: Es heißt il bar (männlich). Ein bar ist in Italien ein Café, in dem man frühstückt und Kaffee trinkt.")
mc("Was bedeutet „Buon appetito!“?", ["Guten Appetit!", "Prost!", "Lecker!", "Ich bin satt."], 0, "Prost heißt Salute! oder Cin cin!")
it("Bilde die Form: voi (bere)", ["bevete"], "bere: bevo, bevi, beve, beviamo, bevete, bevono.")
mc("Was bedeutet „Basta così, grazie.“?", ["Das ist alles, danke.", "Noch etwas mehr, bitte.", "Das ist zu teuer.", "Ich nehme das nicht."], 0,
   "Basta così = Das reicht so.")
tf("„Una pasta“ kann in Italien auch ein kleines süßes Gebäckstück sein.", True,
   "Richtig. la pasta sind Nudeln, una pasta ist auch ein Teilchen aus der Konditorei (pasticceria).")
mc("Welches Wort ist kein Obst?", ["la carota", "la mela", "la pera", "la banana"], 0, "la carota (Karotte) ist Gemüse.")
it("Übersetze: Ich mag Eis.", ["Mi piace il gelato."], "Mi piace + Singular mit Artikel: Mi piace il gelato.")
free("Schreib einen kurzen Dialog (6 Zeilen) zwischen dir und einem Verkäufer auf dem Markt. Kaufe Obst und Gemüse und frag nach dem Preis.",
     "– Buongiorno! Desidera? – Buongiorno! Vorrei mezzo chilo di pomodori, per favore. – Ecco. Altro? "
     "– Sì, un chilo di mele. Quanto costa tutto? – Quattro euro. – Ecco a Lei. Grazie e arrivederci!",
     ["Begrüßung und Abschied", "vorrei", "Mengenangaben mit di", "Frage nach dem Preis"])

# ------------------------------------------------------------------ Stadt, Weg, Wetter (7/8)
topic("citta")
vocab([("la piazza", "der Platz", ["Platz", "Marktplatz"]), ("la chiesa", "die Kirche", ["Kirche"]), ("il museo", "das Museum", ["Museum"]),
       ("la stazione", "der Bahnhof", ["Bahnhof"]), ("il cinema", "das Kino", ["Kino"]), ("il supermercato", "der Supermarkt", ["Supermarkt"]),
       ("la farmacia", "die Apotheke", ["Apotheke"]), ("l'ospedale", "das Krankenhaus", ["Krankenhaus", "Klinik"]),
       ("la biblioteca", "die Bibliothek", ["Bibliothek", "Bücherei"]), ("il parco", "der Park", ["Park"]),
       ("il ponte", "die Brücke", ["Brücke"]), ("il negozio", "das Geschäft", ["Geschäft", "Laden"]),
       ("il mercato", "der Markt", ["Markt"]), ("la fermata", "die Haltestelle", ["Haltestelle"]),
       ("il quartiere", "das Stadtviertel", ["Stadtviertel", "Viertel"])], "Stadt")
match("Ordne die Wegbeschreibungen zu.", [["a destra", "rechts"], ["a sinistra", "links"], ["sempre dritto", "immer geradeaus"],
                                         ["vicino a", "in der Nähe von"], ["lontano da", "weit weg von"]],
      "Gira a destra! = Bieg rechts ab!")
mc("Was bedeutet „Scusi, dov'è la stazione?“", ["Entschuldigung, wo ist der Bahnhof?", "Wann fährt der Zug?", "Ist der Bahnhof weit?", "Wie komme ich nach Hause?"], 0,
   "Scusi ist die höfliche Form (Lei) von scusa.")
mc("Was bedeutet „Gira a sinistra e poi vai sempre dritto.“?", ["Bieg links ab und geh dann immer geradeaus.", "Bieg rechts ab und bleib stehen.",
                                                                 "Geh links vorbei und dann zurück.", "Bieg links ab und dann rechts."], 0,
   "girare = abbiegen, a sinistra = links, sempre dritto = immer geradeaus.")
match("Ordne die Ortsangaben zu.", [["davanti a", "vor"], ["dietro", "hinter"], ["accanto a", "neben"], ["di fronte a", "gegenüber von"],
                                   ["tra", "zwischen"]], "La farmacia è accanto alla chiesa = Die Apotheke ist neben der Kirche.")
cloze("Ergänze die verschmolzenen Präpositionen: Vado ___ cinema e poi ___ stazione.", [["al"], ["alla"]],
      "a + il = al, a + la = alla.")
mc("Ergänze: Il libro è ___ tavolo.", ["sul", "sullo", "sulla", "sugli"], 0, "su + il = sul.")
mc("Ergänze: La farmacia è vicino ___ stazione.", ["alla", "al", "la", "ai"], 0, "vicino a + la stazione = vicino alla stazione.")
mc("Ergänze: Le chiavi sono ___ zaino.", ["nello", "nel", "nella", "negli"], 0, "in + lo = nello (zaino braucht lo).")
match("Ordne die Verschmelzungen zu.", [["di + il", "del"], ["a + la", "alla"], ["in + il", "nel"], ["su + i", "sui"], ["da + lo", "dallo"]],
      "Die Präpositionen di, a, da, in, su verschmelzen mit dem bestimmten Artikel.")
it("Verschmelze: in + la", ["nella"], "in wird zu ne-: nella.")
it("Verschmelze: di + gli", ["degli"], "di wird zu de-: degli.")
mc("Wie fragst du, ob es in der Nähe eine Apotheke gibt?", ["C'è una farmacia qui vicino?", "Ci sono una farmacia qui vicino?",
                                                           "È una farmacia qui vicino?", "Dove sono una farmacia?"], 0, "Gibt es …? = C'è …?")
mc("Übersetze: Ich gehe zu Fuß zur Schule.", ["Vado a scuola a piedi.", "Vado a scuola in piedi.", "Vado a scuola con piedi.", "Vado alla scuola da piedi."], 0,
   "a piedi = zu Fuß. in piedi heißt „stehend“.")
mc("Ergänze: Vado in centro ___ autobus.", ["in", "a", "da", "su"], 0, "Verkehrsmittel mit in: in autobus, in treno, in bicicletta.")
match("Ordne die Wetterausdrücke zu.", [["fa caldo", "es ist heiß"], ["fa freddo", "es ist kalt"], ["piove", "es regnet"],
                                       ["nevica", "es schneit"], ["c'è il sole", "die Sonne scheint"]],
      "Che tempo fa? = Wie ist das Wetter?")
mc("Was bedeutet „Che tempo fa?“", ["Wie ist das Wetter?", "Wie spät ist es?", "Was machst du?", "Wie lange dauert es?"], 0,
   "il tempo = das Wetter (und die Zeit).")
mc("Was bedeutet „C'è vento.“?", ["Es ist windig.", "Es ist neblig.", "Es gewittert.", "Es ist bewölkt."], 0,
   "il vento = der Wind. Bewölkt = è nuvoloso, neblig = c'è nebbia.")
it("Übersetze: Es regnet.", ["Piove."], "piovere = regnen: piove.")
order("Ordne die Jahreszeiten, beginnend mit dem Frühling.", ["la primavera", "l'estate", "l'autunno", "l'inverno"],
      "Frühling, Sommer, Herbst, Winter. l'estate ist weiblich.")
mc("Welche Jahreszeit ist „l'estate“?", ["der Sommer", "der Herbst", "der Winter", "der Frühling"], 0, "l'estate = der Sommer.")
it("Wie heißt „der Winter“ auf Italienisch? Schreib den Artikel mit.", ["l'inverno"], "l'inverno = der Winter.")
mc("Was bedeutet „Abito in un appartamento.“?", ["Ich wohne in einer Wohnung.", "Ich wohne in einem Haus mit Garten.", "Ich wohne auf dem Land.", "Ich wohne im Zentrum."], 0,
   "l'appartamento = die Wohnung, la casa = das Haus.")
match("Ordne die Räume zu.", [["la cucina", "die Küche"], ["il bagno", "das Badezimmer"], ["la camera", "das Zimmer"],
                             ["il soggiorno", "das Wohnzimmer"], ["il giardino", "der Garten"]], "la mia camera = mein Zimmer.")
tf("„Erfurt è il capoluogo della Turingia“ bedeutet: Erfurt ist die Landeshauptstadt Thüringens.", True,
   "Richtig. il capoluogo = Hauptstadt einer Region oder eines Bundeslandes.")
it("Wie heißt „Thüringen“ auf Italienisch? Schreib den Artikel mit.", ["la Turingia"], "la Turingia. Bundesländer haben einen Artikel: la Baviera, la Sassonia.")
mc("Was bedeutet „la Wartburg si trova vicino a Eisenach“?", ["Die Wartburg liegt in der Nähe von Eisenach.", "Die Wartburg ist weit von Eisenach.",
                                                              "Die Wartburg ist in Eisenach geschlossen.", "Die Wartburg wurde in Eisenach gebaut."], 0,
   "trovarsi = sich befinden, liegen.")
it("Bilde den Imperativ (tu): girare", ["gira"], "-are-Verb: gira! = bieg ab!")
mc("Was bedeutet „È lontano?“", ["Ist es weit?", "Ist es nah?", "Ist es geschlossen?", "Ist es links?"], 0, "lontano = weit weg, vicino = nah.")
mc("Ergänze: Andiamo ___ zoo.", ["allo", "al", "alla", "all'"], 0, "a + lo = allo (zoo braucht lo).")
mc("Was bedeutet „È nuvoloso.“?", ["Es ist bewölkt.", "Es ist neblig.", "Es regnet.", "Die Sonne scheint."], 0, "la nuvola = die Wolke.")
free("Beschreibe auf Italienisch den Weg von deiner Schule zum Bahnhof oder zu einem anderen Ort (4–5 Sätze).",
     "Esci dalla scuola e gira a destra. Vai sempre dritto fino alla piazza. Poi gira a sinistra. La stazione è accanto al "
     "supermercato, di fronte al parco.",
     ["Imperativ tu (gira, vai)", "Richtungsangaben", "verschmolzene Präpositionen", "Ortsangaben"])

# ------------------------------------------------------------------ Tagesablauf (7/8)
topic("giornata")
cloze("Konjugiere „alzarsi“: io ___, tu ___, lui ___, noi ___", [["mi alzo"], ["ti alzi"], ["si alza"], ["ci alziamo"]],
      "Reflexivpronomen: mi, ti, si, ci, vi, si + Verbform: mi alzo, ti alzi, si alza, ci alziamo, vi alzate, si alzano.")
cloze("Konjugiere „svegliarsi“: io ___, tu ___, noi ___, loro ___", [["mi sveglio"], ["ti svegli"], ["ci svegliamo"], ["si svegliano"]],
      "svegliarsi = aufwachen: mi sveglio, ti svegli, si sveglia, ci svegliamo, vi svegliate, si svegliano.")
cloze("Konjugiere „vestirsi“: io ___, lei ___, voi ___, loro ___", [["mi vesto"], ["si veste"], ["vi vestite"], ["si vestono"]],
      "vestirsi (-ire): mi vesto, ti vesti, si veste, ci vestiamo, vi vestite, si vestono.")
cloze("Konjugiere „lavarsi“: tu ___, noi ___, voi ___, loro ___", [["ti lavi"], ["ci laviamo"], ["vi lavate"], ["si lavano"]],
      "lavarsi: mi lavo, ti lavi, si lava, ci laviamo, vi lavate, si lavano.")
it("Bilde die Form: voi (divertirsi)", ["vi divertite"], "divertirsi = Spaß haben: vi divertite.")
it("Bilde die Form: lei (pettinarsi)", ["si pettina"], "pettinarsi = sich kämmen: si pettina.")
it("Bilde die Form: noi (riposarsi)", ["ci riposiamo"], "riposarsi = sich ausruhen: ci riposiamo.")
it("Bilde die Form: loro (addormentarsi)", ["si addormentano"], "addormentarsi = einschlafen: si addormentano.")
vocab([("svegliarsi", "aufwachen", []), ("alzarsi", "aufstehen", []), ("lavarsi", "sich waschen", []),
       ("vestirsi", "sich anziehen", []), ("farsi la doccia", "duschen", ["sich duschen"]), ("pettinarsi", "sich kämmen", []),
       ("lavarsi i denti", "sich die Zähne putzen", ["Zähne putzen"]), ("fare colazione", "frühstücken", []),
       ("pranzare", "zu Mittag essen", ["Mittag essen"]), ("cenare", "zu Abend essen", ["Abendbrot essen", "Abend essen"]),
       ("andare a letto", "ins Bett gehen", ["schlafen gehen"]), ("addormentarsi", "einschlafen", [])], "Tagesablauf")
order("Ordne Mias Morgen.", ["Mi sveglio alle sei e mezza.", "Mi alzo subito.", "Mi faccio la doccia.", "Mi vesto.", "Faccio colazione.", "Vado a scuola."],
      "Aufwachen, aufstehen, duschen, anziehen, frühstücken, losgehen.")
mc("Übersetze: Ich stehe um 7 Uhr auf.", ["Mi alzo alle sette.", "Mi alzo a sette.", "Alzo alle sette.", "Mi alziamo alle sette."], 0,
   "alzarsi ist reflexiv: mi alzo. Uhrzeit: alle sette.")
tf("Das Reflexivpronomen steht vor dem konjugierten Verb: Mi lavo.", True, "Richtig. Beim Infinitiv wird es angehängt: lavarmi.")
mc("Ergänze: Domani devo ___ presto.", ["alzarmi", "alzarsi", "mi alzare", "alzare"], 0,
   "Nach Modalverben hängt man das Pronomen an den Infinitiv: devo alzarmi (oder: mi devo alzare).")
mc("Was ist der Unterschied? „Lavo la macchina“ – „Mi lavo“", ["Ich wasche das Auto – Ich wasche mich", "Ich wasche mich – Ich wasche das Auto",
                                                              "Beides heißt: Ich wasche mich", "Beides heißt: Ich wasche das Auto"], 0,
   "Mit Reflexivpronomen tut man etwas an sich selbst.")
match("Ordne die Tageszeiten zu.", [["la mattina", "morgens"], ["il pomeriggio", "nachmittags"], ["la sera", "abends"],
                                   ["la notte", "nachts"], ["di solito", "normalerweise"]],
      "La mattina vado a scuola. Il pomeriggio faccio i compiti.")
order("Ordne die Zeitwörter für eine Erzählung.", ["prima", "poi", "dopo", "alla fine"], "zuerst – dann – danach – am Ende.")
mc("Übersetze: einmal pro Woche", ["una volta alla settimana", "una settimana alla volta", "un giorno la volta", "un tempo alla settimana"], 0,
   "la volta = das Mal: una volta, due volte alla settimana.")
GIO = ("Di solito Mia si sveglia alle sei e quarantacinque. Si lava, si veste e fa colazione con suo fratello. Alle sette e "
       "mezza va a scuola in autobus. Le lezioni finiscono all'una e mezza. Il pomeriggio fa i compiti e due volte alla "
       "settimana va a nuotare. Cena alle otto con la famiglia e va a letto alle dieci.")
mc("Wann wacht Mia auf?", ["um 6:45 Uhr", "um 6:15 Uhr", "um 7:30 Uhr", "um 7:45 Uhr"], 0, "sei e quarantacinque = 6:45.", text=GIO)
mc("Wie kommt Mia zur Schule?", ["mit dem Bus", "zu Fuß", "mit dem Fahrrad", "mit dem Auto"], 0, "in autobus = mit dem Bus.", text=GIO)
mc("Wie oft geht Mia schwimmen?", ["zweimal pro Woche", "jeden Tag", "einmal pro Woche", "am Wochenende"], 0,
   "due volte alla settimana = zweimal pro Woche.", text=GIO)
tf("Mia isst um 19 Uhr zu Abend.", False, "Falsch: „Cena alle otto“ = um 20 Uhr.", text=GIO)
it("Übersetze: Er geht um zehn Uhr ins Bett.", ["Va a letto alle dieci.", "Lui va a letto alle dieci."], "andare a letto = ins Bett gehen.")
mc("Welche Form passt? Noi ___ sempre alle sette.", ["ci alziamo", "si alziamo", "ci alzano", "vi alziamo"], 0, "noi → ci alziamo.")
mc("Welche Form passt? Ragazzi, a che ora ___ la mattina?", ["vi svegliate", "ci svegliate", "si svegliano", "ti svegli"], 0,
   "Ragazzi = ihr → vi svegliate.")
it("Bilde die Form: tu (farsi la doccia)", ["ti fai la doccia"], "fare: tu fai. Mit Pronomen: ti fai la doccia.")
tf("„chiamarsi“ ist ein reflexives Verb: Mi chiamo Ben.", True, "Richtig. Wörtlich: Ich nenne mich Ben.")
mc("Was bedeutet „Mi diverto molto con i miei amici.“?", ["Ich habe viel Spaß mit meinen Freunden.", "Ich streite oft mit meinen Freunden.",
                                                         "Ich treffe meine Freunde selten.", "Ich langweile mich mit meinen Freunden."], 0,
   "divertirsi = Spaß haben, sich amüsieren.")
mc("Was bedeutet „Il sabato mi riposo.“?", ["Samstags ruhe ich mich aus.", "Samstags stehe ich früh auf.", "Am Samstag gehe ich aus.", "Samstags arbeite ich."], 0,
   "riposarsi = sich ausruhen. Il sabato (mit Artikel) = jeden Samstag.")
tf("„Il lunedì vado in piscina“ bedeutet: Montags gehe ich (immer) ins Schwimmbad.", True,
   "Richtig. Mit Artikel heißt es „jeden Montag“, ohne Artikel (lunedì) „am kommenden Montag“.")
it("Bilde die Form: tu (prepararsi)", ["ti prepari"], "prepararsi = sich fertig machen: ti prepari.")
mc("Was bedeutet „Mi annoio.“?", ["Ich langweile mich.", "Ich ärgere mich.", "Ich beeile mich.", "Ich ruhe mich aus."], 0, "annoiarsi = sich langweilen.")
mc("Ergänze: A che ora ___ (tu)? – Alle sette.", ["ti alzi", "si alza", "mi alzo", "vi alzate"], 0, "tu → ti alzi.")
tf("„Faccio colazione“ bedeutet: Ich frühstücke.", True, "Richtig. fare colazione = frühstücken.")
mc("Wie heißt „sich beeilen“ auf Italienisch?", ["sbrigarsi", "svegliarsi", "sedersi", "riposarsi"], 0,
   "sbrigarsi = sich beeilen: Sbrigati! = Beeil dich!")
it("Übersetze: Wir waschen uns.", ["Ci laviamo.", "Noi ci laviamo."], "noi → ci laviamo.")
free("Beschreibe deinen Tagesablauf an einem Schultag auf Italienisch (6 Sätze, mit reflexiven Verben und Uhrzeiten).",
     "Di solito mi sveglio alle sei e mezza. Mi alzo, mi lavo e mi vesto. Alle sette faccio colazione. Poi vado a scuola in "
     "bicicletta. Il pomeriggio faccio i compiti e gioco a calcio. La sera ceno con la mia famiglia e vado a letto alle dieci.",
     ["reflexive Verben mit richtigem Pronomen", "Uhrzeiten mit alle", "Zeitwörter (poi, dopo …)", "mindestens sechs Sätze"])

# ------------------------------------------------------------------ passato prossimo (7/8)
topic("passato")
tf("Das passato prossimo bildet man mit avere oder essere im Präsens und dem Partizip.", True,
   "Richtig: ho mangiato, sono andato.")
match("Ordne die regelmäßigen Partizipien zu.", [["parlare", "parlato"], ["avere", "avuto"], ["dormire", "dormito"], ["capire", "capito"],
                                                ["ricevere", "ricevuto"]], "-are → -ato, -ere → -uto, -ire → -ito.")
match("Ordne die unregelmäßigen Partizipien zu (1).", [["fare", "fatto"], ["leggere", "letto"], ["scrivere", "scritto"], ["vedere", "visto"],
                                                      ["prendere", "preso"]], "Diese Partizipien muss man auswendig lernen.")
match("Ordne die unregelmäßigen Partizipien zu (2).", [["aprire", "aperto"], ["dire", "detto"], ["mettere", "messo"], ["bere", "bevuto"],
                                                      ["chiudere", "chiuso"]], "Auch diese Formen sind unregelmäßig.")
it("Wie lautet das Partizip von „venire“?", ["venuto"], "venire → venuto: sono venuto/a.")
it("Wie lautet das Partizip von „nascere“?", ["nato"], "nascere → nato: Sono nata nel 2013.")
it("Wie lautet das Partizip von „essere“?", ["stato"], "essere und stare haben dasselbe Partizip: stato.")
it("Wie lautet das Partizip von „rimanere“?", ["rimasto"], "rimanere → rimasto: Sono rimasto a casa.")
mc("Ergänze: Ieri Ben ___ andato al cinema.", ["è", "ha", "sono", "hanno"], 0,
   "Verben der Bewegung (andare, venire, partire, arrivare …) bilden das passato prossimo mit essere.")
mc("Ergänze: Mia ___ mangiato una pizza.", ["ha", "è", "hanno", "sono"], 0, "Die meisten Verben bilden das passato prossimo mit avere.")
mc("Ergänze: Noi ___ arrivati tardi.", ["siamo", "abbiamo", "sono", "hanno"], 0, "arrivare → essere: siamo arrivati.")
mc("Ergänze: Loro ___ visto un film.", ["hanno", "sono", "abbiamo", "siete"], 0, "vedere → avere: hanno visto.")
cloze("Ergänze die Endungen: Mia è andat___ a Roma. Ben e Jonas sono partit___ ieri.", [["a"], ["i"]],
      "Bei essere passt sich das Partizip an das Subjekt an: Mia → andata, Ben e Jonas → partiti.")
mc("Ergänze: Le ragazze sono ___ alle otto.", ["uscite", "usciti", "uscito", "uscita"], 0, "le ragazze = weiblich Plural → uscite.")
tf("Mit avere passt sich das Partizip normalerweise nicht an das Subjekt an: Mia ha mangiato.", True,
   "Richtig. Nur mit essere richtet sich das Partizip nach dem Subjekt.")
mc("Lea erzählt: Stamattina mi sono ___ alle sette.", ["alzata", "alzato", "alzati", "alzate"], 0,
   "Reflexive Verben bilden das passato prossimo mit essere. Lea → alzata.")
it("Ben erzählt: Ich bin um 7 Uhr aufgestanden.", ["Mi sono alzato alle sette."], "Ben ist männlich: mi sono alzato.", strict=True)
it("Bilde das passato prossimo: io (mangiare)", ["ho mangiato"], "mangiare → avere + mangiato.")
it("Bilde das passato prossimo: tu (dormire)", ["hai dormito"], "dormire → hai dormito.")
it("Bilde das passato prossimo: noi (fare)", ["abbiamo fatto"], "fare → fatto (unregelmäßig).")
it("Bilde das passato prossimo: lei – Mia (andare)", ["è andata"], "andare → essere, Mia ist weiblich: è andata.", strict=True)
it("Bilde das passato prossimo: loro (scrivere)", ["hanno scritto"], "scrivere → scritto.")
it("Bilde das passato prossimo: voi (leggere)", ["avete letto"], "leggere → letto.")
it("Bilde das passato prossimo: lui – Jonas (tornare)", ["è tornato"], "tornare → essere: è tornato.", strict=True)
it("Bilde das passato prossimo: io (vedere)", ["ho visto"], "vedere → visto.")
it("Bilde das passato prossimo: noi – Mia und Lea (venire)", ["siamo venute"],
   "venire → essere; Mia und Lea sind weiblich Plural: siamo venute.")
mc("Welche Zeitangabe passt zum passato prossimo?", ["ieri", "domani", "adesso", "la settimana prossima"], 0, "ieri = gestern.")
match("Ordne die Zeitangaben zu.", [["ieri", "gestern"], ["l'anno scorso", "letztes Jahr"], ["due giorni fa", "vor zwei Tagen"],
                                   ["stamattina", "heute Morgen"], ["la settimana scorsa", "letzte Woche"]],
      "fa steht nach der Zeitspanne: tre anni fa = vor drei Jahren.")
it("Verneine: Ho fatto i compiti.", ["Non ho fatto i compiti."], "non steht vor dem Hilfsverb.")
PAS = ("Sabato scorso Jonas è andato a Firenze con i suoi genitori. Hanno visitato il Duomo e hanno mangiato un gelato "
       "vicino al Ponte Vecchio. Jonas ha comprato una cartolina per la nonna. La sera sono tornati a Bologna in treno.")
mc("Wohin ist Jonas gefahren?", ["nach Florenz", "nach Bologna", "nach Rom", "nach Venedig"], 0, "a Firenze = nach Florenz.", text=PAS)
mc("Was hat Jonas für seine Großmutter gekauft?", ["eine Postkarte", "ein Eis", "ein Buch", "eine Fahrkarte"], 0,
   "una cartolina = eine Postkarte.", text=PAS)
mc("Wie sind sie zurückgefahren?", ["mit dem Zug", "mit dem Auto", "mit dem Bus", "mit dem Flugzeug"], 0, "in treno = mit dem Zug.", text=PAS)
tf("Jonas war allein in Florenz.", False, "Falsch: con i suoi genitori = mit seinen Eltern.", text=PAS)
mc("Übersetze: Ich habe einen Brief geschrieben.", ["Ho scritto una lettera.", "Sono scritto una lettera.", "Ho scrivuto una lettera.",
                                                   "Ho scritta una lettera."], 0, "scrivere → scritto, mit avere.")
tf("„Sono stato“ ist das passato prossimo von essere und von stare.", True, "Richtig: Sono stato a Roma = Ich war in Rom.")
cloze("Ergänze im passato prossimo: Ieri ___ (io, guardare) un film e ___ (io, bere) una limonata.", [["ho guardato"], ["ho bevuto"]],
      "guardare → guardato, bere → bevuto, beide mit avere.")
cloze("Ergänze im passato prossimo: Mia ___ (nascere) a Gera nel 2013.", [["è nata"]],
      "nascere → essere + nato; Mia → nata.", strict=True)
mc("Ergänze: Ben e Mia ___ al mare.", ["sono stati", "hanno stati", "sono stato", "hanno stato"], 0,
   "essere → essere + stato; männlich und weiblich gemischt → stati.")
order("Ordne die Erzählung.", ["Ieri mi sono svegliata tardi.", "Poi ho fatto colazione in fretta.", "Sono arrivata a scuola alle otto e dieci.",
                               "Alla fine la professoressa mi ha detto: „Domani arriva puntuale!“"],
      "Zeitwörter wie poi und alla fine zeigen die Reihenfolge.")
mc("Welche Form ist richtig? Lea: „Sono ___ a casa tutto il giorno.“", ["rimasta", "rimasto", "rimanuta", "rimasti"], 0,
   "rimanere → rimasto, mit essere; Lea → rimasta.")
mc("Was hat Ben gemacht? „Ho perso l'autobus.“", ["Er hat den Bus verpasst.", "Er hat den Bus genommen.", "Er hat im Bus geschlafen.", "Er hat den Bus gesucht."], 0,
   "perdere = verlieren, verpassen; Partizip perso.")
it("Wie lautet das Partizip von „decidere“?", ["deciso"], "decidere → deciso: Ho deciso.")
it("Wie lautet das Partizip von „rispondere“?", ["risposto"], "rispondere → risposto.")
it("Wie lautet das Partizip von „chiedere“?", ["chiesto"], "chiedere → chiesto.")
mc("Ergänze: Ieri sera noi ___ a casa.", ["siamo stati", "abbiamo stato", "siamo stato", "abbiamo stati"], 0,
   "essere/stare → essere + stato, angeglichen: siamo stati.")
it("Bilde das passato prossimo: tu – Lea (partire)", ["sei partita"], "partire → essere; Lea → partita.")
mc("Welches Verb bildet das passato prossimo mit essere?", ["arrivare", "mangiare", "comprare", "leggere"], 0,
   "arrivare ist ein Verb der Bewegung: sono arrivato/a.")
tf("„Ho andato al cinema“ ist richtig.", False, "Falsch. andare bildet das passato prossimo mit essere: sono andato/andata.")
it("Übersetze: Was hast du gestern gemacht?", ["Che cosa hai fatto ieri?", "Cosa hai fatto ieri?", "Che hai fatto ieri?"],
   "fare → hai fatto.")
free("Erzähle auf Italienisch im passato prossimo, was du am letzten Wochenende gemacht hast (5 Sätze).",
     "Sabato scorso mi sono alzato alle nove. La mattina ho giocato a calcio con Jonas. Il pomeriggio sono andato al cinema con "
     "mia sorella. Abbiamo visto un film molto divertente. Domenica ho visitato il museo con i miei genitori.",
     ["Zeitangaben (sabato scorso, ieri …)", "avere/essere richtig gewählt", "Partizipien bei essere angeglichen", "unregelmäßige Partizipien"])

# ------------------------------------------------------------------ Landeskunde (7/8)
topic("italia")
mc("Wie heißt die Hauptstadt Italiens?", ["Roma", "Milano", "Napoli", "Firenze"], 0, "Roma ist seit 1871 die Hauptstadt Italiens.")
match("Ordne die Städte ihren Merkmalen zu.", [["Venezia", "Kanäle und Gondeln"], ["Pisa", "schiefer Turm"], ["Milano", "Mode, Wirtschaft und Dom"],
                                              ["Firenze", "Ponte Vecchio und Uffizien"], ["Verona", "Arena und Romeo und Julia"]],
      "Jede dieser Städte hat berühmte Sehenswürdigkeiten.")
mc("Welches ist der längste Fluss Italiens?", ["il Po", "il Tevere", "l'Arno", "l'Adige"], 0,
   "Der Po fließt durch Norditalien von den Alpen bis zur Adria.")
mc("An welchem Fluss liegt Rom?", ["il Tevere", "il Po", "l'Arno", "l'Adige"], 0, "Der Tiber (il Tevere) fließt durch Rom.")
mc("An welchem Fluss liegt Florenz?", ["l'Arno", "il Tevere", "il Po", "il Piave"], 0, "Der Arno fließt durch Florenz und Pisa.")
mc("Welches Gebirge liegt im Norden Italiens?", ["le Alpi", "gli Appennini", "i Pirenei", "i Carpazi"], 0,
   "Die Alpen bilden die Grenze im Norden.")
mc("Welches Gebirge zieht sich wie ein Rückgrat durch die ganze Halbinsel?", ["gli Appennini", "le Alpi", "le Dolomiti", "i Pirenei"], 0,
   "Die Apenninen reichen von Ligurien bis Kalabrien.")
mc("Wie heißt der höchste Berg Italiens (an der Grenze zu Frankreich)?", ["il Monte Bianco", "l'Etna", "il Vesuvio", "il Monte Rosa"], 0,
   "Der Montblanc (Monte Bianco) ist über 4800 m hoch.")
mc("Welches ist die größte Insel Italiens?", ["la Sicilia", "la Sardegna", "l'Elba", "Capri"], 0, "Sizilien ist die größte Insel im Mittelmeer.")
tf("Sardinien (la Sardegna) gehört zu Italien.", True, "Richtig. Sardinien ist nach Sizilien die zweitgrößte Insel Italiens.")
mc("Auf welcher Insel liegt der Vulkan Ätna?", ["Sicilia", "Sardegna", "Capri", "Elba"], 0, "Der Ätna (l'Etna) ist der höchste aktive Vulkan Europas.")
mc("Welcher Vulkan zerstörte im Jahr 79 n. Chr. die Stadt Pompeji?", ["il Vesuvio", "l'Etna", "lo Stromboli", "il Monte Bianco"], 0,
   "Der Vesuv liegt bei Neapel. Pompeji wurde unter Asche begraben.")
mc("Welches Meer liegt zwischen Italien und Kroatien?", ["il Mar Adriatico", "il Mar Tirreno", "il Mar Ligure", "il Mar Baltico"], 0,
   "Die Adria liegt östlich von Italien, das Tyrrhenische Meer westlich.")
mc("Welcher ist der größte See Italiens?", ["il Lago di Garda", "il Lago di Como", "il Lago Maggiore", "il Lago Trasimeno"], 0,
   "Der Gardasee liegt zwischen Lombardei, Venetien und Trentino.")
multi("Welche Staaten liegen vollständig innerhalb Italiens?", ["San Marino", "Città del Vaticano", "Monaco", "Malta"], [0, 1],
      "San Marino und die Vatikanstadt sind von Italien umgeben. Monaco liegt an der französischen Küste, Malta ist eine Insel südlich von Sizilien.")
mc("In wie viele Regionen ist Italien gegliedert?", ["20", "16", "12", "26"], 0, "Italien hat 20 Regionen, Deutschland 16 Bundesländer.")
mc("Womit vergleicht man die Form Italiens oft?", ["mit einem Stiefel", "mit einem Herz", "mit einem Dreieck", "mit einem Hut"], 0,
   "Italien heißt deshalb auch „lo Stivale“.")
mc("Welche Farben hat die italienische Flagge (il Tricolore)?", ["verde, bianco e rosso", "rosso, bianco e blu", "verde, giallo e rosso", "nero, rosso e giallo"], 0,
   "Grün, Weiß, Rot in senkrechten Streifen.")
tf("Italienisch ist auch in der Schweiz eine Amtssprache.", True, "Richtig, vor allem im Kanton Tessin (Ticino).")
match("Ordne die Regionen ihren Hauptstädten zu.", [["Lombardia", "Milano"], ["Toscana", "Firenze"], ["Lazio", "Roma"],
                                                  ["Campania", "Napoli"], ["Veneto", "Venezia"]], "Die Hauptstadt einer Region heißt il capoluogo.")
mc("In welcher Region liegt Turin (Torino)?", ["Piemonte", "Liguria", "Sicilia", "Puglia"], 0, "Torino ist die Hauptstadt des Piemont.")
mc("Welche Stadt ist die Hauptstadt Siziliens?", ["Palermo", "Catania", "Cagliari", "Bari"], 0, "Palermo; Cagliari ist die Hauptstadt Sardiniens.")
match("Ordne die Feiertage zu.", [["il 6 gennaio", "la Befana"], ["il 2 giugno", "la Festa della Repubblica"], ["il 15 agosto", "Ferragosto"],
                                 ["il 25 dicembre", "Natale"], ["il 25 aprile", "la Festa della Liberazione"]],
      "An Ferragosto machen viele Italienerinnen und Italiener Urlaub.")
mc("Wer bringt in Italien am 6. Januar den Kindern Süßigkeiten?", ["la Befana", "Babbo Natale", "Gesù Bambino", "San Martino"], 0,
   "Die Befana ist eine freundliche Hexe. Unartige Kinder bekommen der Legende nach Kohle (carbone).")
mc("In welcher Stadt ist der Karneval mit seinen Masken besonders berühmt?", ["Venezia", "Torino", "Bari", "Genova"], 0,
   "Der Carnevale di Venezia ist für seine kunstvollen Masken bekannt.")
match("Ordne die Persönlichkeiten zu.", [["Leonardo da Vinci", "Mona Lisa"], ["Michelangelo", "Statue des David"],
                                        ["Galileo Galilei", "Beobachtungen mit dem Fernrohr"], ["Dante Alighieri", "Göttliche Komödie"],
                                        ["Giuseppe Verdi", "Oper Aida"]], "Alle fünf gehören zu den bekanntesten Italienern.")
mc("Wer reiste im 13. Jahrhundert von Venedig bis nach China?", ["Marco Polo", "Cristoforo Colombo", "Amerigo Vespucci", "Galileo Galilei"], 0,
   "Marco Polo beschrieb seine Reise im Buch „Il Milione“.")
mc("Aus welcher Stadt stammte Christoph Kolumbus (Cristoforo Colombo)?", ["Genova", "Venezia", "Napoli", "Roma"], 0,
   "Kolumbus kam aus Genua und erreichte 1492 Amerika.")
mc("Seit welchem Jahr gibt es einen geeinten italienischen Staat?", ["1861", "1492", "1945", "1990"], 0,
   "1861 wurde das Königreich Italien gegründet. Giuseppe Garibaldi spielte dabei eine wichtige Rolle.")
mc("Seit wann ist Italien eine Republik?", ["1946", "1861", "1918", "1871"], 0,
   "Am 2. Juni 1946 stimmte die Bevölkerung für die Republik. Daran erinnert die Festa della Repubblica.")
mc("Was ist das Kolosseum (il Colosseo)?", ["ein antikes Amphitheater in Rom", "eine Kirche in Mailand", "ein Palast in Venedig", "ein Museum in Florenz"], 0,
   "Im Kolosseum fanden in der Antike Gladiatorenkämpfe statt.")
mc("Wofür ist Maria Montessori bekannt?", ["für ihre Pädagogik und Schulen", "als Sängerin", "als Malerin", "als Rennfahrerin"], 0,
   "Die Ärztin Maria Montessori entwickelte eine Lernmethode, nach der heute weltweit Schulen arbeiten.")
tf("Beim Radrennen Giro d'Italia trägt der Führende ein rosa Trikot (la maglia rosa).", True,
   "Richtig. Die Farbe kommt von der rosa Sportzeitung, die das Rennen gegründet hat.")
mc("Wen nennt man „gli Azzurri“?", ["die italienische Fußballnationalmannschaft", "die Bewohner von Venedig", "die Polizei", "die Alpenbewohner"], 0,
   "Die Nationalmannschaft spielt in blauen Trikots (azzurro = himmelblau).")
mc("Welches Geld benutzt man in Italien?", ["den Euro", "die Lira", "den Franken", "den Dollar"], 0, "Seit 2002 zahlt man mit Euro, vorher mit der Lira.")
vocab([("il fiume", "der Fluss", ["Fluss"]), ("il lago", "der See", ["See"]), ("il mare", "das Meer", ["Meer", "die See"]),
       ("la montagna", "der Berg", ["Berg", "Gebirge", "das Gebirge"]), ("l'isola", "die Insel", ["Insel"]),
       ("la costa", "die Küste", ["Küste"]), ("la regione", "die Region", ["Region"]),
       ("il capoluogo", "die Hauptstadt einer Region", ["Regionalhauptstadt", "Hauptstadt", "Landeshauptstadt", "Hauptort"]),
       ("il vulcano", "der Vulkan", ["Vulkan"]), ("la capitale", "die Hauptstadt eines Landes", ["Hauptstadt", "Landeshauptstadt"])],
      "Geografie")
ROM = ("Roma è la capitale d'Italia e si trova nel Lazio, sul fiume Tevere. È una città molto antica: secondo la leggenda "
       "è nata nel 753 a.C. Ogni anno milioni di turisti visitano il Colosseo e la Fontana di Trevi. Nel centro di Roma "
       "c'è anche uno Stato molto piccolo: la Città del Vaticano.")
mc("In welcher Region liegt Rom?", ["im Latium (Lazio)", "in der Toskana", "in Kampanien", "in der Lombardei"], 0, "„si trova nel Lazio“.", text=ROM)
mc("Wann wurde Rom laut Legende gegründet?", ["753 v. Chr.", "1861", "79 n. Chr.", "1492"], 0, "„nel 753 a.C.“ – a.C. = avanti Cristo = vor Christus.", text=ROM)
tf("Laut Text liegt die Vatikanstadt in Rom.", True, "„Nel centro di Roma c'è … la Città del Vaticano.“", text=ROM)
free("Stelle eine italienische Stadt deiner Wahl auf Italienisch vor (Lage, Sehenswürdigkeiten, was man dort essen oder machen kann; 4–5 Sätze).",
     "Venezia si trova nel nord-est dell'Italia, nel Veneto. È una città sull'acqua con tanti canali e ponti. Non ci sono "
     "macchine: la gente va a piedi o in barca. Ci sono Piazza San Marco e il Ponte di Rialto. A febbraio c'è il Carnevale.",
     ["Lage (si trova …)", "c'è/ci sono", "mindestens zwei Sehenswürdigkeiten", "Adjektive angeglichen"])


def main(out):
    for t in T:
        if t["format"] == "match":
            assert len({p[1] for p in t["pairs"]}) == len(t["pairs"]), t["id"]
    qs = [json.dumps({k: v for k, v in t.items() if k not in ("id", "explain", "hint")}, sort_keys=True) for t in T]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    qt = [(t["q"], t.get("text", "")) for t in T]
    dupq = {q for q in qt if qt.count(q) > 1}
    assert not dupq, dupq
    pack = {"subject": "italienisch", "version": 1, "title": "Italienisch Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Italienisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Wiederholung aus Klasse 6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
