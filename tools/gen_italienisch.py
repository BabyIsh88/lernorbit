"""Erzeugt mathewelt/backend/mathewelt/packs/italienisch.json (Italienisch, Gymnasium Thüringen, Klasse 6 bis 10).

Aufruf: python tools/gen_italienisch.py mathewelt/backend/mathewelt/packs/italienisch.json

Grundlage ist der Lehrplan Italienisch Gymnasium Thüringen (Erprobungsfassung, Stand 13.11.2026), Italienisch als zweite
Fremdsprache ab Klasse 6 (dazu neu einsetzend in der Oberstufe). Themen: Themenfelder der Klassenstufen 7/8 (Persönliches,
Alltag, Schule, Wohn- und Lebensraum sowie geografische Aspekte, Natur und Umwelt, Lebensweise, Geschichte und
Gegenwart) und die Tabellen der Lexikogrammatik für Klasse 7 und 8 (reflexive Verben, Modalverben, Imperativ,
passato prossimo, Teilungsartikel, Possessivbegleiter, bello, Steigerung, Zahlen ab 100, Ordnungszahlen,
verschmolzene Präpositionen, stare + gerundio). Für Klasse 9/10 kommen elf Themen dazu (imperfetto, trapassato, futuro;
condizionale und Konditionalsätze; congiuntivo; Pronomen; Passiv, si impersonale, indirekte Rede, Adverbien; Wortbildung, Zahlen;
Schule/Arbeitswelt, Reisen, Umwelt, Medien/Werte, Kunst/Wissenschaft). Zwei Themen wiederholen Klasse 6 (Begrüßung, Artikel, Genus, Plural,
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
    {"id": "tempi", "name": "Zeiten: imperfetto, trapassato prossimo, futuro semplice", "grade": "9/10"},
    {"id": "condizionale", "name": "Wünsche und Bedingungen: condizionale und Konditionalsätze", "grade": "9/10"},
    {"id": "congiuntivo", "name": "congiuntivo: Meinung, Wunsch, Hoffnung, Zweifel", "grade": "9/10"},
    {"id": "pronomi", "name": "Pronomen: Objektpronomen, ci/ne, kombinierte Pronomen, Relativ- und Indefinitpronomen", "grade": "9/10"},
    {"id": "forme", "name": "Passiv, si impersonale, indirekte Rede und Adverbien", "grade": "9/10"},
    {"id": "parole", "name": "Wortbildung, Adjektive, Ordnungszahlen, Brüche und Prozente", "grade": "9/10"},
    {"id": "lavoro", "name": "Schule, Ausbildung, Berufe und Arbeitswelt", "grade": "9/10"},
    {"id": "viaggi", "name": "Reisen, Tourismus und Dienstleistungssituationen", "grade": "9/10"},
    {"id": "ambiente", "name": "Natur, Umwelt, Wetter und Leben in Stadt und Land", "grade": "9/10"},
    {"id": "media_societa", "name": "Medien, Werte, Zusammenleben und Traditionen", "grade": "9/10"},
    {"id": "arte", "name": "Kunst, Kultur, Persönlichkeiten und Wissenschaft", "grade": "9/10"},
    {"id": "q_remoto", "name": "Literarische Zeiten: passato remoto, trapassato remoto und concordanza dei tempi", "grade": "11/12"},
    {"id": "q_irreale", "name": "congiuntivo imperfetto und trapassato, Irreales und Wünsche", "grade": "11/12"},
    {"id": "q_sintassi", "name": "Satzbau und Textverknüpfung: Gerundio, Partizip, Relativsätze, Konnektoren, Passiv", "grade": "11/12"},
    {"id": "q_giovani", "name": "Jugend im Wandel: Bildung, Zukunftspläne, Beziehungen und Engagement", "grade": "11/12"},
    {"id": "q_valori", "name": "Werte und Normen: Menschenrechte, Demokratie, Migration und Zusammenleben", "grade": "11/12"},
    {"id": "q_europa", "name": "Italien und Deutschland in Europa: Geschichte, Regionen, Wirtschaft und Wissenschaft", "grade": "11/12"},
    {"id": "q_cultura", "name": "Kunst und Kultur: Rinascimento, Literatur, Neorealismo, Musik und Sport", "grade": "11/12"},
    {"id": "q_globale", "name": "Globalisierung, Nachhaltigkeit, Arbeitswelt und Medien im digitalen Zeitalter", "grade": "11/12"},
    # === TOPICS-ENDE ===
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


# ------------------------------------------------------------------ Zeiten (9/10)
topic("tempi")
mc("Welche Form ist der imperfetto von „parlare“ (io)?", ["parlavo", "parlai", "parlerò", "parlerei"], 0,
   "Der imperfetto der -are-Verben: parl-avo, parl-avi, parl-ava, parl-avamo, parl-avate, parl-avano.")
it("Bilde den imperfetto: noi – giocare", ["giocavamo"], "giocare → gioc-avamo.", strict=True)
it("Bilde den imperfetto: loro – prendere", ["prendevano"], "-ere-Verben: prend-evo, -evi, -eva, -evamo, -evate, -evano.", strict=True)
it("Bilde den imperfetto: tu – dormire", ["dormivi"], "-ire-Verben: dorm-ivo, -ivi, -iva, -ivamo, -ivate, -ivano.", strict=True)
mc("Welche Form von „essere“ steht im imperfetto bei „noi“?", ["eravamo", "siamo stati", "saremo", "fummo"], 0,
   "essere ist im imperfetto unregelmäßig: ero, eri, era, eravamo, eravate, erano.")
it("Bilde den imperfetto: io – fare", ["facevo"], "fare hat im imperfetto den Stamm face-: facevo, facevi, faceva …", strict=True)
it("Bilde den imperfetto: lui – dire", ["diceva"], "dire → dic-eva (Stamm dice-).", strict=True)
it("Bilde den imperfetto: voi – bere", ["bevevate"], "bere → bev-evo, bev-evi … (Stamm beve-).", strict=True)
mc("Wann benutzt man den imperfetto?", ["für Gewohnheiten und Beschreibungen in der Vergangenheit", "für einmalige, abgeschlossene Ereignisse",
                                         "für Pläne in der Zukunft", "für höfliche Wünsche"], 0,
   "Der imperfetto beschreibt, wie etwas war oder was man regelmäßig tat: „Da bambino giocavo sempre a calcio.“")
mc("Welcher Satz beschreibt eine Gewohnheit in der Kindheit?", ["Da piccola andavo ogni estate al mare.", "Ieri sono andata al mare.",
                                                                 "Domani andrò al mare.", "Vado al mare."], 0,
   "Ogni estate und da piccola zeigen: Das war regelmäßig, also imperfetto.")
cloze("Ergänze den imperfetto: Quando ero piccolo, ___ (abitare) in campagna.", [["abitavo"]], "abitare → abit-avo.", strict=True)
cloze("Ergänze den imperfetto: Mia e Lea ___ (leggere) molti libri.", [["leggevano"]], "leggere → legg-evano.", strict=True)
cloze("Ergänze den imperfetto: Mentre io ___ (guardare) la TV, Ben cucinava.", [["guardavo"]], "mentre (während) steht oft mit dem imperfetto.", strict=True)
mc("Welche Zeit passt? „Ieri, mentre ___ , è arrivato Jonas.“", ["studiavo", "ho studiato", "studierò", "studierei"], 0,
   "Eine laufende Handlung (imperfetto) wird von einem Ereignis (passato prossimo) unterbrochen.")
mc("Welche Aussage zu „Pioveva, quando sono uscita.“ stimmt?", ["Der Regen lief schon, als ich ging.", "Ich ging, danach begann es zu regnen.",
                                                                  "Es wird regnen, wenn ich gehe.", "Es regnet, wenn ich gehe."], 0,
   "pioveva = Hintergrund (imperfetto), sono uscita = einzelne Handlung (passato prossimo).")
tf("„Ero stanco, perché avevo lavorato tutto il giorno.“ enthält ein trapassato prossimo.", True,
   "avevo lavorato = trapassato prossimo (Hilfsverb im imperfetto + Partizip).")
mc("Wie bildet man das trapassato prossimo?", ["avere/essere im imperfetto + Partizip", "avere/essere im Präsens + Partizip",
                                               "avere/essere im Futur + Partizip", "Stamm + -erei"], 0,
   "Das trapassato prossimo drückt Vorzeitigkeit in der Vergangenheit aus: avevo mangiato, ero partito.")
it("Bilde das trapassato prossimo: io – mangiare", ["avevo mangiato"], "avere im imperfetto + mangiato.", strict=True)
it("Bilde das trapassato prossimo: lei (Mia) – partire", ["era partita"], "partire mit essere; Mia → partita.", strict=True)
it("Bilde das trapassato prossimo: noi – vedere", ["avevamo visto"], "vedere → visto (unregelmäßiges Partizip).", strict=True)
it("Bilde das trapassato prossimo: loro (Ben e Jonas) – arrivare", ["erano arrivati"], "Mit essere: Angleichung an das Subjekt (männlich Plural).", strict=True)
mc("Welcher Satz ist richtig? Als ich ankam, ___ der Film schon begonnen.", ["Quando sono arrivata, il film era già cominciato.",
                                                                          "Quando sono arrivata, il film è già cominciato.",
                                                                          "Quando sono arrivata, il film avevo già cominciato.",
                                                                          "Quando arrivavo, il film cominciò già."], 0,
   "Das frühere Ereignis (der Film begann) steht im trapassato prossimo: era già cominciato (cominciare mit essere, weil das Verb ohne Objekt steht).")
cloze("Ergänze: Non ho trovato Lea, perché ___ già ___ (uscire).", [["era"], ["uscita"]], "uscire → essere; Lea → uscita.", strict=True)
cloze("Ergänze: Prima di cena avevo ___ (fare) i compiti.", [["fatto"]], "fare → fatto.", strict=True)
order("Bringe die Ereignisse in die Reihenfolge, in der sie wirklich passiert sind.",
      ["Jonas aveva preparato la pizza.", "Gli amici sono arrivati alle otto.", "Hanno mangiato insieme.", "Alla fine hanno lavato i piatti."],
      "Das trapassato prossimo (aveva preparato) liegt vor den anderen Ereignissen.")
it("Bilde das futuro semplice: io – parlare", ["parlerò"], "-are wird im Futur zu -erò: parl-erò.", strict=True)
it("Bilde das futuro semplice: tu – prendere", ["prenderai"], "prend-erò, prend-erai, prend-erà, prend-eremo, prend-erete, prend-eranno.", strict=True)
it("Bilde das futuro semplice: noi – partire", ["partiremo"], "-ire → -irò, -irai, -irà, -iremo, -irete, -iranno.", strict=True)
it("Bilde das futuro semplice: io – cercare", ["cercherò"], "Bei -care/-gare bleibt der harte Laut: cercherò, pagherò (ch/gh).", strict=True)
it("Bilde das futuro semplice: lui – mangiare", ["mangerà"], "Bei -ciare/-giare entfällt das i: mangerà, comincerà.", strict=True)
it("Bilde das futuro semplice: io – essere", ["sarò"], "essere: sarò, sarai, sarà, saremo, sarete, saranno.", strict=True)
it("Bilde das futuro semplice: noi – avere", ["avremo"], "avere: avrò, avrai, avrà, avremo, avrete, avranno.", strict=True)
it("Bilde das futuro semplice: tu – andare", ["andrai"], "andare: andrò, andrai, andrà …", strict=True)
it("Bilde das futuro semplice: voi – venire", ["verrete"], "venire: verrò, verrai, verrà, verremo, verrete, verranno.", strict=True)
it("Bilde das futuro semplice: io – fare", ["farò"], "fare → farò (nicht „farerò“).", strict=True)
mc("Welche Futurform von „potere“ ist richtig (loro)?", ["potranno", "poteranno", "potrebbero", "possono"], 0, "potere: potrò, potrai, potrà, potremo, potrete, potranno.")
mc("Welche Futurform von „vedere“ ist richtig (io)?", ["vedrò", "vederò", "vedrei", "vidi"], 0, "vedere → vedrò (e fällt weg, wie bei potere, dovere, sapere).")
mc("Was drückt „Sarà a casa.“ oft aus?", ["eine Vermutung: Er/Sie ist wohl zu Hause", "eine Gewohnheit in der Vergangenheit",
                                           "einen Befehl", "ein abgeschlossenes Ereignis"], 0,
   "Das futuro semplice kann auch Vermutungen über die Gegenwart ausdrücken: „Che ore sono?“ – „Saranno le tre.“")
mc("Welcher Satz handelt von der Zukunft?", ["L'anno prossimo farò uno scambio in Italia.", "L'anno scorso ho fatto uno scambio in Italia.",
                                              "Facevo spesso uno scambio.", "Faccio sempre uno scambio."], 0,
   "l'anno prossimo (nächstes Jahr) + futuro semplice.")
cloze("Ergänze das Futur: Domani noi ___ (visitare) il museo.", [["visiteremo"]], "visitare → visit-eremo.", strict=True)
cloze("Ergänze das Futur: Quando ___ (finire) la scuola, Mia viaggerà.", [["finirà"]], "Nach quando steht im Italienischen bei zukünftigem Bezug das Futur.", strict=True)
tf("Im Italienischen steht nach „quando“ und „appena“ bei Zukünftigem oft das futuro semplice.", True,
   "Beispiel: „Appena arriverò, ti chiamerò.“ Im Deutschen steht dagegen oft das Präsens.")
short("Was bedeutet „Tra poco arriverà il treno.“?", ["Bald kommt der Zug an.", "In Kürze kommt der Zug an.", "Gleich kommt der Zug.", "Bald kommt der Zug."],
      "tra poco = in Kürze; arriverà = futuro semplice.")
free("Schreibe 5 Sätze auf Italienisch: Was hast du als Kind oft gemacht (imperfetto) und was wirst du nach der Schule tun (futuro)?",
     "Da bambino giocavo ogni giorno nel giardino con mio fratello. D'estate andavamo spesso al lago. Mi piaceva molto leggere. "
     "Dopo la scuola farò un tirocinio. Poi forse studierò informatica.",
     ["imperfetto für Gewohnheiten", "futuro semplice richtig gebildet", "mindestens 2 Zeitangaben", "ganze Sätze"])
vocab([("da bambino", "als Kind", ["als kleiner Junge", "in der Kindheit"]), ("una volta", "einmal, früher", ["früher einmal", "einst", "einmal"]),
       ("di solito", "gewöhnlich", ["normalerweise", "meistens"]), ("spesso", "oft", ["häufig"]),
       ("all'improvviso", "plötzlich", ["auf einmal", "unerwartet"]), ("mentre", "während", ["indes"]),
       ("già", "schon", ["bereits"]), ("domani", "morgen", []), ("tra poco", "in Kürze", ["bald", "gleich"]),
       ("l'anno prossimo", "nächstes Jahr", ["im nächsten Jahr", "das nächste Jahr"]), ("il mese scorso", "letzten Monat", ["im letzten Monat", "vorigen Monat"]),
       ("appena", "sobald", ["gerade eben", "kaum"])], "Zeitangaben")

# ------------------------------------------------------------------ Condizionale und Konditionalsätze (9/10)
topic("condizionale")
it("Bilde das condizionale presente: io – parlare", ["parlerei"], "parlare → parl-erei: gleicher Stamm wie im Futur, andere Endungen.", strict=True)
it("Bilde das condizionale presente: tu – prendere", ["prenderesti"], "Endungen: -ei, -esti, -ebbe, -emmo, -este, -ebbero.", strict=True)
it("Bilde das condizionale presente: lui – partire", ["partirebbe"], "partire → partir-ebbe.", strict=True)
it("Bilde das condizionale presente: noi – cercare", ["cercheremmo"], "-care behält den harten Laut: cercheremmo.", strict=True)
it("Bilde das condizionale presente: voi – mangiare", ["mangereste"], "Bei -giare entfällt das i: manger-este.", strict=True)
it("Bilde das condizionale presente: io – essere", ["sarei"], "essere: sarei, saresti, sarebbe, saremmo, sareste, sarebbero.", strict=True)
it("Bilde das condizionale presente: tu – avere", ["avresti"], "avere: avrei, avresti, avrebbe, avremmo, avreste, avrebbero.", strict=True)
it("Bilde das condizionale presente: io – volere", ["vorrei"], "volere → vorrei (Stamm vorr-).", strict=True)
it("Bilde das condizionale presente: tu – potere", ["potresti"], "potere → potr-esti.", strict=True)
it("Bilde das condizionale presente: lei – dovere", ["dovrebbe"], "dovere → dovr-ebbe.", strict=True)
it("Bilde das condizionale presente: noi – andare", ["andremmo"], "andare → andr-emmo.", strict=True)
it("Bilde das condizionale presente: loro – fare", ["farebbero"], "fare → far-ebbero.", strict=True)
mc("Welche Form von „venire“ ist das condizionale presente (io)?", ["verrei", "venirei", "verrò", "venivo"], 0, "venire → verr-ei (wie im Futur: verrò).")
mc("Welche Form von „sapere“ ist das condizionale presente (io)?", ["saprei", "sapirei", "saprò", "sapevo"], 0, "sapere → sapr-ei.")
mc("Wie bittest du in einem Café höflich um einen Kaffee?", ["Vorrei un caffè, per favore.", "Voglio un caffè.", "Volevo un caffè ieri.", "Vuoi un caffè?"], 0,
   "Das condizionale (vorrei) klingt höflicher als das Präsens (voglio).")
mc("Welche Frage ist besonders höflich?", ["Potrebbe aiutarmi, per favore?", "Mi aiuti!", "Puoi aiutarmi?", "Aiutami subito!"], 0,
   "Potrebbe (Sie-Form, condizionale) ist die höflichste Variante.")
mc("Was bedeutet „Dovresti dormire di più.“?", ["Du solltest mehr schlafen.", "Du musst mehr schlafen.", "Du hast mehr geschlafen.", "Du wirst mehr schlafen."], 0,
   "Mit dovresti gibt man einen Rat, mit devi dagegen eine Pflicht an.")
mc("Welcher Satz ist ein Ratschlag?", ["Dovresti parlare con la professoressa.", "Devi parlare con la professoressa, è un obbligo.",
                                       "Parli con la professoressa ogni giorno.", "Hai parlato con la professoressa."], 0,
   "Ratschläge werden mit dem condizionale von dovere ausgedrückt.")
tf("Das condizionale presente nutzt im Italienischen denselben Stamm wie das futuro semplice.", True,
   "Beide beruhen auf dem Infinitiv (bzw. dem verkürzten Stamm): parlerò – parlerei, avrò – avrei.")
cloze("Ergänze: Io ___ (volere) andare in Sicilia in estate.", [["vorrei"]], "Wunsch → condizionale: vorrei.", strict=True)
cloze("Ergänze: Che cosa ___ (fare) tu al mio posto?", [["faresti"]], "fare → far-esti.", strict=True)
cloze("Ergänze: Mia ___ (mangiare) volentieri una pizza.", [["mangerebbe"]], "mangiare → manger-ebbe.", strict=True)
cloze("Ergänze: Noi ___ (venire) volentieri alla festa, ma abbiamo un esame.", [["verremmo"]], "venire → verr-emmo.", strict=True)
it("Übersetze: Ich würde gern ein Eis essen.", ["Mangerei volentieri un gelato", "Mangerei volentieri un gelato.", "Vorrei mangiare un gelato", "Mangerei un gelato volentieri"],
   "Der Wunsch steht im condizionale: mangerei volentieri …")
mc("Welches Hilfsverb braucht das condizionale passato von „andare“ (io)?", ["sarei andato/a", "avrei andato", "ero andato", "sono andato"], 0,
   "Das condizionale passato = condizionale presente von avere/essere + Partizip. andare braucht essere.")
it("Bilde das condizionale passato: io – mangiare", ["avrei mangiato"], "avrei (condizionale von avere) + mangiato.", strict=True)
it("Bilde das condizionale passato: lei (Mia) – partire", ["sarebbe partita"], "partire mit essere; Mia → partita.", strict=True)
it("Bilde das condizionale passato: noi – fare", ["avremmo fatto"], "avere → avremmo; fare → fatto.", strict=True)
it("Bilde das condizionale passato: voi – venire (Ben e Lea)", ["sareste venuti", "sareste venute"], "venire → sareste venuti/e, angeglichen an das Subjekt.", strict=True)
mc("Was drückt das condizionale passato oft aus?", ["Unerfülltes in der Vergangenheit: Ich hätte … gemacht", "eine Gewohnheit der Kindheit", "einen Befehl", "einen Plan für morgen"], 0,
   "„Avrei voluto venire, ma ero malato.“ = Ich wäre gern gekommen, aber …")
cloze("Ergänze: Avrei ___ (volere) venire, ma non ho potuto.", [["voluto"]], "volere → voluto.", strict=True)
tf("„Sarei venuto volentieri.“ bedeutet: Ich wäre gern gekommen.", True, "condizionale passato: sarei venuto.")
mc("Welcher Satz beschreibt eine realistische Bedingung?", ["Se domani piove, resto a casa.", "Se fossi ricco, comprerei una barca.",
                                                            "Se avessi studiato, avrei preso un voto migliore.", "Se fossi un uccello, volerei."], 0,
   "Realistisch: se + Präsens, dann Präsens oder Futur. Die anderen drei Sätze sind Irrealis.")
mc("Welche Satzform steht bei einer unwahrscheinlichen Bedingung in der Gegenwart?", ["se + congiuntivo imperfetto, condizionale presente",
                                                                                      "se + Präsens, Futur", "se + passato prossimo, Futur", "se + Futur, Präsens"], 0,
   "„Se avessi tempo, viaggerei di più.“ Das ist der Irrealis der Gegenwart.")
cloze("Ergänze: Se ___ (avere) più tempo, andrei in palestra.", [["avessi"]], "avere → congiuntivo imperfetto: avessi, avessi, avesse, avessimo, aveste, avessero.", strict=True)
cloze("Ergänze: Se ___ (essere) ricco, farei il giro del mondo.", [["fossi"]], "essere → congiuntivo imperfetto: fossi, fossi, fosse, fossimo, foste, fossero.", strict=True)
cloze("Ergänze: Se Lea ___ (potere), verrebbe con noi.", [["potesse"]], "potere → potesse (3. Person Singular, congiuntivo imperfetto).", strict=True)
cloze("Ergänze: Se tu ___ (andare) a Venezia, vedresti il Carnevale.", [["andassi"]], "andare → andassi.", strict=True)
cloze("Ergänze: Se io ___ (fare) il giro d'Italia, ___ (visitare) tutte le regioni.", [["facessi"], ["visiterei"]], "se + congiuntivo imperfetto (facessi), condizionale presente (visiterei).", strict=True)
cloze("Ergänze: Se domani ___ (fare) bel tempo, andremo al lago.", [["farà", "fa"]], "Realistische Bedingung: Präsens oder Futur.", strict=True)
mc("Welcher Satz ist grammatisch richtig?", ["Se avessi un cane, lo porterei ogni giorno al parco.", "Se avrei un cane, lo porterei ogni giorno al parco.",
                                             "Se ho avuto un cane, lo porterei ogni giorno al parco.", "Se avessi un cane, lo porto ogni giorno al parco."], 0,
   "Nach „se“ steht im Irrealis kein condizionale, sondern das congiuntivo imperfetto.")
mc("Welcher Satz ist ein Irrealis der Vergangenheit?", ["Se avessi studiato, avrei superato l'esame.", "Se studio, supero l'esame.",
                                                         "Se studiassi, supereresti l'esame.", "Se studierò, supererò l'esame."], 0,
   "se + congiuntivo trapassato (avessi studiato), condizionale passato (avrei superato).")
tf("Im Satz „Se fossi in te, parlerei con lui.“ gibt der Sprecher einen Rat.", True, "Se fossi in te = An deiner Stelle. Typische Formel für Ratschläge.")
order("Bringe die Wörter in die richtige Reihenfolge: Wenn ich Zeit hätte, würde ich lesen.", ["Se", "avessi", "tempo,", "leggerei", "un libro."],
      "se + congiuntivo imperfetto, condizionale presente.")
short("Was bedeutet „Sarebbe bello viaggiare in Italia con voi.“?", ["Es wäre schön, mit euch in Italien zu reisen.", "Es wäre schön, mit euch durch Italien zu reisen.", "Es wäre toll, mit euch in Italien zu reisen."],
      "sarebbe bello = es wäre schön.")
free("Schreibe 4 Sätze: Was würdest du tun, wenn du eine Woche in Italien frei hättest? Nutze „se + congiuntivo imperfetto“ und das condizionale.",
     "Se avessi una settimana libera in Italia, andrei a Roma. Visiterei il Colosseo e mangerei la pizza vera. Se il tempo fosse bello, farei anche una gita al mare. "
     "Mi piacerebbe incontrare altri giovani.",
     ["se + congiuntivo imperfetto korrekt", "condizionale presente im Hauptsatz", "mindestens 3 Sätze", "verständlicher Zusammenhang"])
vocab([("il desiderio", "der Wunsch", ["Wunsch"]), ("il sogno", "der Traum", ["Traum"]), ("il progetto", "das Projekt, der Plan", ["Plan", "Projekt", "das Vorhaben", "Vorhaben"]),
       ("il futuro", "die Zukunft", ["Zukunft"]), ("sperare", "hoffen", []), ("il consiglio", "der Rat, der Ratschlag", ["Rat", "Ratschlag", "Tipp"]),
       ("consigliare", "raten, empfehlen", ["empfehlen", "raten"]), ("volentieri", "gern", ["gerne"]), ("magari", "vielleicht, hoffentlich", ["vielleicht", "wenn doch", "hoffentlich"]),
       ("purtroppo", "leider", []), ("la possibilità", "die Möglichkeit", ["Möglichkeit", "Chance"]), ("l'ipotesi", "die Annahme, die Hypothese", ["Hypothese", "Annahme", "Vermutung"])],
      "Wünsche und Pläne")

# ------------------------------------------------------------------ Congiuntivo (9/10)
topic("congiuntivo")
it("Bilde das congiuntivo presente: che io – parlare", ["che io parli", "parli"], "-are → -i: parli, parli, parli, parliamo, parliate, parlino.", strict=True)
it("Bilde das congiuntivo presente: che tu – prendere", ["prenda", "che tu prenda"], "-ere/-ire → -a: prenda, prenda, prenda, prendiamo, prendiate, prendano.", strict=True)
it("Bilde das congiuntivo presente: che noi – partire", ["partiamo", "che noi partiamo"], "Die noi-Form ist wie im Indikativ: partiamo.", strict=True)
it("Bilde das congiuntivo presente: che voi – leggere", ["leggiate", "che voi leggiate"], "voi → -iate: leggiate.", strict=True)
it("Bilde das congiuntivo presente: che loro – giocare", ["giochino", "che loro giochino"], "-are: -ino; bei -care/-gare bleibt der harte Laut: giochino.", strict=True)
it("Bilde das congiuntivo presente: che lei – finire", ["finisca", "che lei finisca"], "Verben wie finire, capire haben -isc-: finisca, finisca, finisca, finiamo, finiate, finiscano.", strict=True)
it("Bilde das congiuntivo presente: che io – essere", ["sia", "che io sia"], "essere: sia, sia, sia, siamo, siate, siano.", strict=True)
it("Bilde das congiuntivo presente: che tu – avere", ["abbia", "che tu abbia"], "avere: abbia, abbia, abbia, abbiamo, abbiate, abbiano.", strict=True)
it("Bilde das congiuntivo presente: che lui – andare", ["vada", "che lui vada"], "andare: vada, vada, vada, andiamo, andiate, vadano.", strict=True)
it("Bilde das congiuntivo presente: che loro – fare", ["facciano", "che loro facciano"], "fare: faccia, faccia, faccia, facciamo, facciate, facciano.", strict=True)
it("Bilde das congiuntivo presente: che voi – venire", ["veniate", "che voi veniate"], "venire: venga, venga, venga, veniamo, veniate, vengano.", strict=True)
it("Bilde das congiuntivo presente: che io – potere", ["possa", "che io possa"], "potere: possa … possiamo, possiate, possano.", strict=True)
it("Bilde das congiuntivo presente: che tu – volere", ["voglia", "che tu voglia"], "volere: voglia, voglia, voglia, vogliamo, vogliate, vogliano.", strict=True)
it("Bilde das congiuntivo presente: che lui – dire", ["dica", "che lui dica"], "dire: dica, dica, dica, diciamo, diciate, dicano.", strict=True)
it("Bilde das congiuntivo presente: che loro – uscire", ["escano", "che loro escano"], "uscire: esca, esca, esca, usciamo, usciate, escano.", strict=True)
mc("Welcher Satz verlangt das congiuntivo?", ["Penso che Mia sia a casa.", "So che Mia è a casa.", "Vedo che Mia è a casa.", "Dico che Mia è a casa."], 0,
   "Nach Verben des Meinens (penso che, credo che) steht das congiuntivo, nach Verben des Wissens und Feststellens der Indikativ.")
mc("Welche Form ist richtig? „Credo che Ben ___ ragione.“", ["abbia", "ha", "avrà", "aveva"], 0, "credo che + congiuntivo presente: abbia.")
mc("Welche Form ist richtig? „Spero che voi ___ bene.“", ["stiate", "state", "stanno", "stareste"], 0, "stare: stia, stia, stia, stiamo, stiate, stiano.")
mc("Welche Form ist richtig? „Voglio che tu ___ la verità.“", ["dica", "dici", "dirai", "dicessi"], 0, "Nach volere che steht das congiuntivo: dica.")
mc("Welche Form ist richtig? „È importante che noi ___ puntuali.“", ["siamo", "sono", "siate", "saremmo"], 0,
   "è importante che + congiuntivo. Die noi-Form von essere ist siamo (gleich wie im Indikativ).")
mc("Welche Form ist richtig? „Bisogna che tu ___ più attenzione.“", ["faccia", "fai", "farai", "facevi"], 0, "bisogna che + congiuntivo: faccia.")
mc("Welcher Ausdruck verlangt NICHT das congiuntivo?", ["sono sicuro che", "è possibile che", "sembra che", "è necessario che"], 0,
   "Sicherheit (sono sicuro che, so che, è vero che) wird mit dem Indikativ verbunden.")
mc("Welche Konjunktion verlangt das congiuntivo?", ["benché", "perché (weil)", "quando", "dopo che"], 0,
   "benché, sebbene, affinché, prima che, purché und a meno che verlangen immer das congiuntivo.")
cloze("Ergänze: Benché ___ (piovere), usciamo a fare una passeggiata.", [["piova"]], "benché + congiuntivo: piova.", strict=True)
cloze("Ergänze: Ti aiuto affinché tu ___ (capire) il tema.", [["capisca"]], "affinché (damit) + congiuntivo: capisca.", strict=True)
cloze("Ergänze: Prima che Jonas ___ (partire), voglio salutarlo.", [["parta"]], "prima che + congiuntivo: parta.", strict=True)
cloze("Ergänze: Mia pensa che noi ___ (dovere) studiare di più.", [["dobbiamo"]], "noi-Form von dovere im congiuntivo: dobbiamo (wie im Indikativ).", strict=True)
cloze("Ergänze: Lea spera che il treno ___ (arrivare) in orario.", [["arrivi"]], "spera che + congiuntivo: arrivi.", strict=True)
cloze("Ergänze: Non credo che Ben ___ (sapere) la risposta.", [["sappia"]], "sapere: sappia, sappia, sappia, sappiamo, sappiate, sappiano.", strict=True)
cloze("Ergänze: Penso che tu ___ (avere) ragione.", [["abbia"]], "penso che + congiuntivo: abbia.", strict=True)
mc("Welcher Satz mit credere ist richtig?", ["Credo di essere in ritardo.", "Credo che essere in ritardo.", "Credo di sono in ritardo.", "Credo di che essere in ritardo."], 0,
   "Haben Haupt- und Nebensatz dasselbe Subjekt, nimmt man di + Infinitiv: „Credo di essere in ritardo.“")
tf("Bei „Voglio che tu venga.“ haben Haupt- und Nebensatz verschiedene Subjekte (io / tu).", True,
   "Verschiedene Subjekte → che + congiuntivo. Bei gleichem Subjekt: „Voglio venire.“")
mc("Was bedeutet „Sembra che faccia freddo.“?", ["Es scheint kalt zu sein.", "Es war kalt.", "Es wird kalt sein.", "Mir ist kalt."], 0, "sembra che + congiuntivo = es scheint, dass …")
mc("Welche Form ist das congiuntivo passato? „Penso che Mia ___ .“", ["sia già partita", "è già partita", "partirà già", "partisse già"], 0,
   "congiuntivo passato = congiuntivo presente von avere/essere + Partizip: sia partita.")
it("Bilde das congiuntivo passato: che io – mangiare", ["abbia mangiato", "che io abbia mangiato"], "abbia + mangiato.", strict=True)
it("Bilde das congiuntivo passato: che lei (Lea) – arrivare", ["sia arrivata", "che lei sia arrivata"], "arrivare mit essere; Lea → arrivata.", strict=True)
cloze("Ergänze: Spero che tu ___ bene ___ (dormire).", [["abbia"], ["dormito"]], "congiuntivo passato: abbia dormito.", strict=True)
mc("Welche Form ist das congiuntivo imperfetto von „parlare“ (che io)?", ["parlassi", "parli", "parlerei", "parlavo"], 0,
   "congiuntivo imperfetto: parlassi, parlassi, parlasse, parlassimo, parlaste, parlassero.")
mc("Welche Form ist richtig? „Pensavo che Mia ___ a casa.“", ["fosse", "sia", "è", "sarà"], 0,
   "Steht das Verb im Hauptsatz in der Vergangenheit (pensavo), folgt im che-Satz das congiuntivo imperfetto: fosse.")
tf("„Immagino che sia stanca.“ ist grammatisch korrekt.", True, "immagino che + congiuntivo presente (sia).")
tf("„Spero che tu hai ragione.“ ist grammatisch korrekt.", False, "Nach „spero che“ steht das congiuntivo: „Spero che tu abbia ragione.“")
match("Ordne die Formen dem Verb zu.", [["che io sia", "essere"], ["che tu abbia", "avere"], ["che lui vada", "andare"], ["che noi facciamo", "fare"], ["che voi possiate", "potere"]],
      "Unregelmäßige Verben haben meist einen eigenen Stamm im congiuntivo.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich glaube, dass Mia recht hat.", ["Credo", "che", "Mia", "abbia", "ragione."], "credo che + congiuntivo.")
short("Was bedeutet „È possibile che Ben venga alla festa.“?", ["Es ist möglich, dass Ben zur Feier kommt.", "Es ist möglich, dass Ben zum Fest kommt.", "Vielleicht kommt Ben zur Party."],
      "è possibile che + congiuntivo.")
free("Schreibe 4 Sätze auf Italienisch: Was wünschst du dir von deiner Klasse, was hoffst du, was denkst du? Nutze „spero che …“, „penso che …“, „voglio che …“.",
     "Spero che la nostra gita sia bella. Penso che tutti abbiano voglia di andare a Roma. Voglio che il nostro gruppo sia unito. "
     "Credo che l'insegnante ci aiuti molto.",
     ["Mindestens zwei verschiedene Auslöser", "congiuntivo richtig gebildet", "ganze Sätze", "inhaltlich verständlich"])
vocab([("credere", "glauben", ["meinen"]), ("pensare", "denken", ["meinen"]), ("aspettarsi", "erwarten", ["rechnen mit"]), ("sembrare", "scheinen", ["so aussehen"]),
       ("immaginare", "sich vorstellen", ["vermuten", "annehmen"]), ("dubitare", "zweifeln", ["bezweifeln"]),
       ("benché", "obwohl", []), ("affinché", "damit", ["sodass", "auf dass"]), ("purché", "vorausgesetzt, dass", ["sofern", "solange", "vorausgesetzt"]),
       ("sebbene", "obgleich", ["obschon", "wenngleich"]), ("bisogna", "man muss, es ist nötig", ["man muss", "es ist nötig", "es ist notwendig"]),
       ("è necessario", "es ist notwendig", ["es ist nötig", "es ist erforderlich"])], "Auslöser des congiuntivo")

# ------------------------------------------------------------------ Pronomen (9/10)
topic("pronomi")
mc("Welches Pronomen ersetzt „il libro“ als direktes Objekt?", ["lo", "la", "gli", "ne"], 0, "il libro (männlich Singular) → lo: „Lo leggo.“")
mc("Welches Pronomen ersetzt „le amiche“ als direktes Objekt?", ["le", "li", "gli", "la"], 0, "le amiche (weiblich Plural) → le: „Le chiamo.“")
mc("Welches Pronomen ersetzt „i compiti“ als direktes Objekt?", ["li", "le", "lo", "gli"], 0, "i compiti (männlich Plural) → li: „Li faccio.“")
it("Ersetze das Objekt: Compro la pizza. → ___ compro.", ["La", "la"], "la pizza (weiblich Singular) → la; das Pronomen steht vor dem konjugierten Verb.", strict=True)
it("Ersetze das Objekt: Vedo Ben e Jonas. → ___ vedo.", ["Li", "li"], "Ben e Jonas (männlich Plural) → li.", strict=True)
mc("Welches Pronomen ersetzt „a Mia“ (indirektes Objekt)?", ["le", "la", "lo", "li"], 0, "a lei → le: „Le scrivo un messaggio.“")
mc("Welches Pronomen ersetzt „a Ben“ (indirektes Objekt)?", ["gli", "lo", "le", "ne"], 0, "a lui → gli: „Gli telefono.“")
mc("Welche Form ist in der gesprochenen Sprache für „a loro“ üblich?", ["gli", "li", "le", "ci"], 0, "Statt loro (nachgestellt) sagt man meist gli: „Gli ho detto la verità.“")
tf("Beim passato prossimo wird das Partizip an das davor stehende Objektpronomen lo/la/li/le angeglichen.", True,
   "„Ho comprato la torta.“ → „L'ho comprata.“ – „Ho visto i ragazzi.“ → „Li ho visti.“")
cloze("Ergänze: Hai visto Lea? – Sì, ___ ho ___ (vedere) ieri.", [["l'", "la"], ["vista"]], "la + ho → l'ho; Partizip angeglichen: vista.", strict=True)
cloze("Ergänze: Dove hai comprato i biglietti? – ___ ho ___ (comprare) online.", [["Li", "li"], ["comprati"]], "li → Partizip comprati.", strict=True)
mc("Welcher Satz mit Pronomen und Infinitiv ist richtig?", ["Voglio mangiarla.", "Voglio mangiare la.", "La voglio mangiarla.", "Voglio la mangiare."], 0,
   "Beim Infinitiv hängt das Pronomen hinten an (mangiarla) – oder steht vor dem Modalverb: „La voglio mangiare.“")
mc("Welche Form passt? „Mia, ___ dico subito la verità.“", ["ti", "ci", "lo", "si"], 0, "Mia wird mit tu angesprochen: ti dico (indirektes Objekt).")
mc("Was bedeutet „Ci vado domani.“, wenn man vorher über Rom sprach?", ["Ich fahre morgen dorthin.", "Ich gehe morgen mit ihr.", "Wir gehen morgen.", "Ich sehe sie morgen."], 0,
   "ci ersetzt eine Ortsangabe: dort, dorthin.")
it("Ersetze die Ortsangabe: Vai a scuola in bici? – Sì, ___ vado in bici.", ["ci", "Ci"], "ci = a scuola (dorthin).", strict=True)
mc("Was ersetzt „ne“ in „Ne ho due.“ (nach „Hai fratelli?“)?", ["eine Menge von etwas", "eine Person als Subjekt", "einen Ort", "ein Objekt mit Artikel"], 0,
   "ne steht für „davon“: Ne ho due = Ich habe zwei davon (Brüder).")
cloze("Ergänze: Quante mele vuoi? – ___ voglio tre.", [["Ne", "ne"]], "ne = davon; es nennt die Menge.", strict=True)
cloze("Ergänze: Hai delle domande? – No, non ___ ho.", [["ne"]], "ne steht für „davon“: Non ne ho = Ich habe keine.", strict=True)
tf("„Ne parlo spesso.“ kann „Ich spreche oft darüber.“ bedeuten.", True, "ne = di questo; parlare di qc → ne parlare.")
mc("Welches Pronomen steht in „Penso spesso alle vacanze. – Ci penso spesso.“?", ["ci (für „daran“)", "ne", "lo", "gli"], 0,
   "pensare a qc → ci pensare. Bei Personen sagt man aber: „Penso a lei.“")
mc("Was ergibt mi + lo?", ["me lo", "mi lo", "mello", "melo"], 0, "Vor lo, la, li, le, ne wird mi → me, ti → te, ci → ce, vi → ve.")
mc("Was ergibt gli + lo?", ["glielo", "gli lo", "gliello", "gli'lo"], 0, "gli/le + lo → glielo (ein Wort, gleich für männlich, weiblich).")
it("Bilde das kombinierte Pronomen: ti + la", ["te la", "Te la"], "ti → te vor la.", strict=True)
it("Bilde das kombinierte Pronomen: ci + li", ["ce li", "Ce li"], "ci → ce vor li.", strict=True)
it("Bilde das kombinierte Pronomen: vi + le", ["ve le", "Ve le"], "vi → ve vor le.", strict=True)
it("Bilde das kombinierte Pronomen: le + la", ["gliela", "Gliela"], "le + la → gliela (zusammengeschrieben).", strict=True)
it("Ersetze: Dai il libro a Ben? – Sì, ___ do domani.", ["glielo", "Glielo"], "a Ben = gli, il libro = lo → glielo.", strict=True)
it("Ersetze: Mia mi presta la penna. → Mia ___ presta.", ["me la", "Me la"], "mi + la = me la.", strict=True)
cloze("Ergänze: Mi dai il tuo numero? – Sì, ___ do subito.", [["te lo", "Te lo"]], "ti + lo = te lo.", strict=True)
cloze("Ergänze: Ha raccontato la storia ai ragazzi? – Sì, ___ raccontata.", [["gliel'ha", "Gliel'ha"]], "gli + la + ha → gliel'ha; Partizip angeglichen an la storia: raccontata.", strict=True)
mc("Welcher Imperativ ist richtig? „Gib es mir!“", ["Dammelo!", "Dallo mi!", "Me lo da!", "Mi dalo!"], 0,
   "Beim bejahten Imperativ hängen die Pronomen hinten an: da' + mi + lo → dammelo.")
mc("Welcher Satz mit ce l'ho ist richtig?", ["Non ce l'ho.", "Non l'ho ce.", "Non ho ce l'.", "Ce non l'ho."], 0, "ci + lo → ce lo → ce l'; ce l'ho = ich habe es (davon).")
mc("Welches Relativpronomen passt? „Il ragazzo ___ abita qui è mio amico.“", ["che", "cui", "chi", "quanto"], 0, "che ersetzt Subjekt oder direktes Objekt ohne Präposition.")
mc("Welches Relativpronomen passt? „La città in ___ vivo è piccola.“", ["cui", "che", "chi", "quanto"], 0, "Nach einer Präposition steht cui: in cui, a cui, di cui, con cui.")
cloze("Ergänze: L'amica con ___ vado in vacanza si chiama Lea.", [["cui"]], "con cui = mit der.", strict=True)
cloze("Ergänze: Il film di ___ parlo è molto lungo.", [["cui"]], "di cui = von dem.", strict=True)
mc("Welches Pronomen passt? „___ studia molto, impara molto.“", ["Chi", "Che", "Cui", "Quale"], 0, "chi (wer, derjenige, der) ohne Bezugswort.")
mc("Welches Wort passt? „Non so ___ è il suo numero.“", ["quale", "chi", "cui", "quanto"], 0, "quale fragt nach einer Auswahl: Welches ist …?")
mc("Welcher Satz mit „il quale/la quale“ ist richtig?", ["La professoressa, la quale insegna italiano, è simpatica.", "La professoressa, il quale insegna italiano, è simpatica.",
                                                          "La professoressa, quali insegna italiano, è simpatica.", "La professoressa la quale insegna italiano è simpatica, il."], 0,
   "il quale/la quale/i quali/le quali stimmen in Genus und Zahl mit dem Bezugswort überein.")
mc("Welches Indefinitpronomen heißt „niemand“?", ["nessuno", "qualcuno", "ognuno", "chiunque"], 0, "nessuno = niemand; mit Verb steht non: Non c'è nessuno.")
mc("Welches Indefinitpronomen heißt „jemand“?", ["qualcuno", "nessuno", "ciascuno", "niente"], 0, "qualcuno = jemand.")
mc("Welches Indefinitpronomen heißt „jeder“ (jede Person einzeln)?", ["ciascuno", "nessuno", "qualcosa", "niente"], 0, "ciascuno/ognuno = jeder einzelne.")
mc("Was bedeutet „chiunque“?", ["jeder beliebige, wer auch immer", "niemand", "jemand", "etwas"], 0, "chiunque = wer auch immer; „Chiunque può partecipare.“")
mc("Was bedeutet „qualcosa“?", ["etwas", "nichts", "alles", "niemand"], 0, "qualcosa = etwas; niente/nulla = nichts; tutto = alles.")
tf("Bei „Non vedo nessuno.“ steht das Italienische mit doppelter Verneinung.", True, "non … nessuno: Die doppelte Verneinung ist im Italienischen korrekt.")
cloze("Ergänze: Non ho comprato ___ (nichts) al mercato.", [["niente", "nulla"]], "non … niente / non … nulla.", strict=True)
order("Bringe die Wörter in die richtige Reihenfolge: Ich gebe sie dir morgen.", ["Te", "la", "do", "domani."], "ti + la → te la; vor dem Verb.")
order("Bringe die Wörter in die richtige Reihenfolge: Das Buch, das ich lese, ist spannend.", ["Il", "libro", "che", "leggo", "è", "avvincente."], "che leitet den Relativsatz ein.")
short("Was bedeutet „Gliel'ho detto ieri.“?", ["Ich habe es ihm gestern gesagt.", "Ich habe es ihr gestern gesagt.", "Ich habe es ihm/ihr gestern gesagt.", "Ich habe es gestern ihm gesagt."],
      "gli + lo + ho detto = gliel'ho detto.")
free("Schreibe 4 Sätze mit Pronomen: Was hast du Freunden geschenkt oder geschickt? Ersetze die Objekte durch lo, la, li, le oder durch kombinierte Formen (z. B. glielo).",
     "Ho comprato un libro a Mia. Gliel'ho dato per il compleanno. Jonas voleva un gioco, ma non ce l'avevo. Ne ho comprati due per Ben e Lea e li ho spediti per posta.",
     ["Objektpronomen richtig gewählt", "mindestens ein kombiniertes Pronomen", "Partizip angeglichen", "ganze Sätze"])
vocab([("qualcuno", "jemand", ["irgendjemand"]), ("nessuno", "niemand", ["keiner", "keine"]), ("ognuno", "jeder", ["jede", "ein jeder"]), ("ciascuno", "jeder einzelne", ["jeder", "jede", "jede einzelne"]),
       ("qualcosa", "etwas", ["irgendetwas"]), ("niente", "nichts", []), ("tutto", "alles", []), ("tutti", "alle", ["alle Leute"]),
       ("chiunque", "wer auch immer", ["jeder beliebige", "irgendjemand"]), ("ovunque", "überall", ["wo auch immer"]),
       ("altrimenti", "sonst", ["andernfalls", "ansonsten"]), ("ancora", "noch, wieder", ["noch", "wieder", "immer noch"])], "Pronomen und Hilfswörter")

# ------------------------------------------------------------------ Passiv, si, indirekte Rede, Adverbien (9/10)
topic("forme")
mc("Wie bildet man das Passiv im Präsens?", ["essere/venire + Partizip + da", "avere + Partizip", "stare + gerundio", "si + Infinitiv"], 0,
   "Das Passiv: essere (oder venire) + participio passato; der Handelnde steht mit da: „Il libro è scritto da Dante.“")
mc("Welcher Satz ist passiv?", ["La pizza è preparata da Jonas.", "Jonas prepara la pizza.", "Jonas ha preparato la pizza.", "Jonas sta preparando la pizza."], 0,
   "Im Passiv steht die Sache als Subjekt, der Handelnde mit da.")
it("Forme in das Passiv um: Mia scrive la lettera. → La lettera ___ da Mia.", ["è scritta", "viene scritta"], "Das Partizip passt zum Subjekt (la lettera → scritta). essere oder venire.", strict=True)
it("Forme in das Passiv um: Ben apre la porta. → La porta ___ da Ben.", ["è aperta", "viene aperta"], "aprire → aperto; la porta → aperta.", strict=True)
it("Forme in das Passiv um: I turisti visitano i musei. → I musei ___ dai turisti.", ["sono visitati", "vengono visitati"], "Plural männlich: visitati.", strict=True)
cloze("Ergänze das Passiv: La Divina Commedia è ___ (scrivere) da Dante.", [["scritta"]], "scrivere → scritto; la Divina Commedia → scritta.", strict=True)
cloze("Ergänze das Passiv: Le lezioni ___ (essere) tenute da professori giovani.", [["sono"]], "Plural: sono tenute.", strict=True)
mc("Welche Form passt zum Passiv der Vergangenheit? „La casa ___ da mio nonno.“", ["è stata costruita", "ha costruita", "era costruito", "ha stata costruita"], 0,
   "passato prossimo passivo = è stata/è stato + Partizip, angeglichen: è stata costruita.")
mc("Was bedeutet „Il museo viene visitato ogni anno da migliaia di persone.“?", ["Das Museum wird jedes Jahr von Tausenden besucht.", "Das Museum besucht Tausende.",
                                                                                  "Das Museum ist geschlossen.", "Tausende haben das Museum gebaut."], 0, "viene visitato = wird besucht (venire als Passiv-Hilfsverb).")
tf("Das Passiv wird nur rezeptiv geübt: Man soll es in Texten erkennen und verstehen.", True, "Im Lehrplan Klasse 10 steht „la voce passiva (rezeptiv)“.")
mc("Was bedeutet „Questa regola va rispettata.“?", ["Diese Regel muss beachtet werden.", "Diese Regel geht weg.", "Diese Regel wurde beachtet.", "Ich beachte diese Regel."], 0,
   "andare + Partizip drückt eine Notwendigkeit im Passiv aus: va rispettata = muss beachtet werden.")
mc("Wie sagt man „Man spricht hier Italienisch.“?", ["Qui si parla italiano.", "Qui si parlano italiano.", "Qui parla si italiano.", "Qui si è parlato italiano."], 0,
   "si + 3. Person Singular, wenn das Objekt im Singular steht.")
mc("Wie sagt man „Hier werden Fahrkarten verkauft.“?", ["Qui si vendono biglietti.", "Qui si vende biglietti.", "Qui vendono si biglietti.", "Qui si venduto biglietti."], 0,
   "Beim si passivante richtet sich das Verb nach dem Objekt: biglietti (Plural) → si vendono.")
cloze("Ergänze: In Italia si ___ (mangiare) la pasta quasi ogni giorno.", [["mangia"]], "si + 3. Person Singular (la pasta ist Singular).", strict=True)
cloze("Ergänze: In questo negozio si ___ (vendere) scarpe e borse.", [["vendono"]], "scarpe e borse (Plural) → si vendono.", strict=True)
cloze("Ergänze: Quando si è giovani, si ___ (avere) tanti sogni.", [["hanno"]], "si + 3. Person; da „tanti sogni“ im Plural steht, heißt es si hanno.", strict=True)
mc("Welcher Satz mit „si impersonale“ ist richtig?", ["Quando si è stanchi, si va a letto presto.", "Quando si è stanco, si va a letto presto.", "Quando si sono stanchi, si va a letto presto.",
                                                       "Quando si è stanchi, si vanno a letto presto."], 0,
   "Nach si + essere stehen Adjektive im Plural: si è stanchi.")
tf("Das si impersonale entspricht dem deutschen „man“.", True, "„Si dice che …“ = Man sagt, dass …")
mc("Wie lautet die indirekte Rede? Mia dice: „Sono stanca.“", ["Mia dice che è stanca.", "Mia dice che sono stanca.", "Mia dice che era stanca.", "Mia dice se è stanca."], 0,
   "Bei Präsens im Hauptsatz verschiebt sich die Zeit nicht: Person und Pronomen werden angepasst (sono → è).")
it("Setze in die indirekte Rede: Jonas dice: „Abito a Gera.“ → Jonas dice che ___ a Gera.", ["abita"], "io → lui: abito → abita.", strict=True)
it("Setze in die indirekte Rede: Lea dice: „Domani vado in Italia.“ → Lea dice che domani ___ in Italia.", ["va"], "andare: io vado → lei va.", strict=True)
mc("Wie lautet die indirekte Frage? Ben chiede: „Vieni alla festa?“", ["Ben chiede se vengo alla festa.", "Ben chiede che vengo alla festa.", "Ben chiede venire alla festa.", "Ben chiede di vengo alla festa."], 0,
   "Ja/Nein-Fragen in der indirekten Rede beginnen mit se.")
mc("Wie lautet der indirekte Befehl? Mia dice a Jonas: „Aiutami!“", ["Mia dice a Jonas di aiutarla.", "Mia dice a Jonas che aiutarla.", "Mia dice a Jonas se aiutarla.", "Mia dice a Jonas aiutami."], 0,
   "Aufforderungen werden mit di + Infinitiv wiedergegeben; mi wird zu la (aiutarla).")
cloze("Ergänze: La professoressa domanda ___ abbiamo fatto i compiti.", [["se"]], "Indirekte Ja/Nein-Frage: se.", strict=True)
cloze("Ergänze: Mia dice ___ non può venire.", [["che"]], "dice che + Aussagesatz.", strict=True)
mc("Welches Adverb bedeutet „langsam“?", ["lentamente", "velocemente", "facilmente", "raramente"], 0, "lento → lentamente.")
it("Bilde das Adverb: felice", ["felicemente"], "Adjektive auf -e: Adjektiv + -mente: felice-mente.", strict=True)
it("Bilde das Adverb: vero", ["veramente"], "Adjektive auf -o: feminine Form + -mente: vera-mente.", strict=True)
it("Bilde das Adverb: facile", ["facilmente"], "Bei -le/-re nach Vokal fällt das -e weg: facil-mente.", strict=True)
it("Bilde das Adverb: gentile", ["gentilmente"], "gentile → gentil-mente.", strict=True)
it("Bilde das Adverb: regolare", ["regolarmente"], "regolare → regolar-mente.", strict=True)
it("Bilde das Adverb: probabile", ["probabilmente"], "probabile → probabil-mente.", strict=True)
it("Bilde das Adverb: leggero", ["leggermente"], "leggero → leggera → leggermente (-ero-Adjektive verlieren das -a).", strict=True)
mc("Welches ist das Adverb zu „veloce“?", ["velocemente", "velocamente", "velocità", "veloce-mente"], 0, "veloce → veloce-mente.")
mc("Welche Adverbien drücken eine Menge aus?", ["molto, poco, troppo, abbastanza", "ieri, oggi, domani", "qui, lì, là", "bene, male, piano"], 0,
   "avverbi di quantità: molto, poco, troppo, abbastanza, tanto, parecchio.")
mc("Welche Form ist der Superlativ von „bene“?", ["benissimo", "ottimo", "più bene", "meglio"], 0, "bene → benissimo; meglio ist der Komparativ.")
mc("Welche Form ist der Komparativ von „bene“ (besser)?", ["meglio", "migliore", "più bene", "benissimo"], 0, "bene → meglio (Adverb); buono → migliore (Adjektiv).")
mc("Welche Form passt? „Mia canta ___ di Lea.“ (besser)", ["meglio", "migliore", "più buono", "benissimo"], 0, "canta ist ein Verb, also das Adverb: meglio.")
mc("Welche Form passt? „Questo gelato è ___ di quello.“ (besser)", ["migliore", "meglio", "più bene", "ottimamente"], 0, "gelato ist ein Nomen, also das Adjektiv: migliore.")
mc("Welche Form ist der Komparativ von „male“ (schlechter)?", ["peggio", "peggiore", "più male", "malissimo"], 0, "male → peggio (Adverb); cattivo → peggiore (Adjektiv).")
cloze("Ergänze: Lea parla ___ bene l'inglese. (sehr)", [["molto"]], "molto bene = sehr gut (molto vor einem Adverb bleibt unverändert).", strict=True)
tf("„Pochissimo“ ist eine verstärkte Form von „poco“.", True, "poco → pochissimo; molto → moltissimo.")
mc("Welche Form ist falsch?", ["più meglio", "molto bene", "benissimo", "peggio"], 0, "Nie „più meglio“: meglio ist bereits ein Komparativ.")
order("Bringe die Wörter in die richtige Reihenfolge: Hier wird nicht geraucht.", ["Qui", "non", "si", "fuma."], "Verneinung: non vor si.")
order("Bringe die Wörter in die richtige Reihenfolge: Das Fenster wird von Ben geöffnet.", ["La", "finestra", "è", "aperta", "da", "Ben."], "Passiv: essere + Partizip + da.")
match("Ordne die Adverbien ihrer Bedeutung zu.", [["raramente", "selten"], ["spesso", "oft"], ["sempre", "immer"], ["mai", "nie"], ["di solito", "gewöhnlich"]], "Häufigkeitsadverbien.")
short("Was bedeutet „In Italia si cena tardi.“?", ["In Italien isst man spät zu Abend.", "In Italien isst man spät zu Abend", "In Italien wird spät zu Abend gegessen."], "si + cenare = man isst zu Abend.")
free("Erkläre auf Italienisch in 4 Sätzen, was man in deiner Schule oder deinem Ort tut oder nicht tut. Nutze das „si impersonale“ (z. B. „A scuola si …“).",
     "Nella mia scuola si comincia alle otto. Si studiano molte lingue. Durante la pausa si mangia in mensa. Non si usa il cellulare in classe.",
     ["si + 3. Person richtig", "Verb stimmt mit dem Objekt überein", "mindestens 3 Sätze", "verständlich"])
vocab([("lentamente", "langsam", []), ("velocemente", "schnell", ["rasch"]), ("raramente", "selten", []), ("probabilmente", "wahrscheinlich", ["vermutlich"]),
       ("sicuramente", "sicher", ["bestimmt", "sicherlich"]), ("certamente", "gewiss", ["sicher", "bestimmt", "natürlich"]),
       ("naturalmente", "natürlich", ["selbstverständlich"]), ("finalmente", "endlich", ["schließlich", "zuletzt"]), ("generalmente", "im Allgemeinen", ["gewöhnlich", "meistens"]),
       ("esattamente", "genau", ["exakt"]), ("recentemente", "kürzlich", ["neulich", "vor Kurzem", "in letzter Zeit"]), ("soprattutto", "vor allem", ["besonders", "hauptsächlich"])],
      "Adverbien")

# ------------------------------------------------------------------ Wortbildung, Adjektive, Zahlen (9/10)
topic("parole")
it("Bilde das Nomen auf -zione: organizzare", ["organizzazione"], "Verben auf -are bilden Nomen auf -zione: organizzare → organizzazione.", strict=True)
it("Bilde das Nomen auf -zione: informare", ["informazione"], "informare → informazione.", strict=True)
it("Bilde das Nomen: scrivere (Person, männlich)", ["scrittore"], "Berufe/Personen auf -tore (weiblich -trice): scrivere → scrittore, scrittrice.", strict=True)
it("Bilde das Nomen: pittura → Person (weiblich)", ["pittrice"], "pittore/pittrice = Maler/Malerin.", strict=True)
mc("Welche Endung bildet aus einem Adjektiv ein abstraktes Nomen (felice → ?)", ["-ità: felicità", "-mente: felicemente", "-one: felicone", "-etto: felicetto"], 0,
   "-ità bildet abstrakte Nomen: felice → felicità, libero → libertà, difficile → difficoltà.")
it("Bilde das Nomen auf -ezza: bello", ["bellezza"], "bello → bellezza; auch: alto → altezza, largo → larghezza.", strict=True)
it("Bilde das Nomen auf -mento: cambiare", ["cambiamento"], "cambiare → cambiamento; muovere → movimento.", strict=True)
it("Bilde das Nomen auf -ista: giornale (Person)", ["giornalista"], "-ista bezeichnet oft Berufe: giornalista, turista, pianista.", strict=True)
mc("Welches Wort ist ein zusammengesetztes Nomen?", ["il portafoglio", "la bellezza", "il giornalista", "la felicità"], 0,
   "il portafoglio = porta (trägt) + foglio (Blatt): Geldbörse. Weitere: l'apriscatole, il capoluogo, il passaporto.")
match("Ordne die zusammengesetzten Nomen ihrer Bedeutung zu.", [["il portafoglio", "Geldbörse"], ["l'apriscatole", "Dosenöffner"], ["il capoluogo", "Hauptstadt einer Region"],
                                                                 ["il passaporto", "Reisepass"], ["il parabrezza", "Windschutzscheibe"]], "Viele Komposita bestehen aus Verb + Nomen.")
mc("Welches Suffix macht ein Nomen „klein/niedlich“?", ["-ino, -etto", "-one", "-accio", "-mente"], 0, "tavolo → tavolino, libro → libretto, casa → casetta.")
mc("Welches Suffix macht ein Nomen „groß“?", ["-one", "-ino", "-etto", "-ello"], 0, "libro → librone, ragazzo → ragazzone.")
mc("Welches Suffix macht ein Wort abwertend?", ["-accio", "-ino", "-etto", "-one"], 0, "parola → parolaccia (böses Wort), tempo → tempaccio (schlechtes Wetter).")
it("Bilde die Verkleinerungsform: il libro", ["il libretto", "libretto"], "libro → libretto.", strict=True)
it("Bilde die Verkleinerungsform: la casa", ["la casetta", "casetta", "la casina", "casina"], "casa → casetta (auch: casina).", strict=True)
mc("Was bedeutet „il gattino“?", ["das Kätzchen", "der große Kater", "die Katze", "das Tier"], 0, "gatto → gattino (-ino = klein).")
mc("Welches Adjektiv gehört zu „la nazione“?", ["nazionale", "nazionoso", "nazionabile", "nazionetto"], 0, "-ale bildet Adjektive: nazione → nazionale, cultura → culturale.")
mc("Welches Adjektiv gehört zu „la fama“ (Ruhm)?", ["famoso", "famale", "famabile", "famino"], 0, "-oso: fama → famoso, pericolo → pericoloso.")
it("Bilde das Adjektiv auf -abile: amare", ["amabile"], "-abile bedeutet „kann …“: amare → amabile (liebenswert).", strict=True)
it("Bilde den absoluten Superlativ: bello", ["bellissimo"], "-issimo: bellissimo, bravissimo, interessantissimo.", strict=True)
it("Bilde den absoluten Superlativ: alto", ["altissimo"], "alto → altissimo.", strict=True)
it("Bilde den absoluten Superlativ: ricco", ["ricchissimo"], "Bei -co bleibt der harte Laut: ricchissimo.", strict=True)
mc("Was ist der absolute Superlativ von „buono“?", ["ottimo (oder buonissimo)", "molto più buono", "il più buono", "benissimo"], 0, "buono → ottimo / buonissimo. cattivo → pessimo.")
mc("Welcher Superlativ ist ein relativer Superlativ („der schönste von allen“)?", ["il più bello di tutti", "bellissimo", "molto bello", "bello bello"], 0,
   "relativer Superlativ: il più + Adjektiv + di/tra …")
mc("Wie wird „rosso chiaro“ (hellrot) im Plural gebildet?", ["rosso chiaro bleibt unverändert: due maglie rosso chiaro", "rossi chiari", "rosse chiare", "rosso chiari"], 0,
   "Zusammengesetzte Farbadjektive bleiben unveränderlich: due maglie rosso chiaro.")
mc("Was bedeutet „sordomuto“?", ["taubstumm", "ein bisschen taub", "stur", "einsilbig"], 0, "sordomuto ist ein zusammengesetztes Adjektiv aus sordo (taub) und muto (stumm); heute sagt man respektvoller non udente.")
it("Schreibe die Ordnungszahl: 11. (der Elfte)", ["undicesimo"], "Ab 11 streicht man das Endvokal und hängt -esimo an: undici → undicesimo.", strict=True)
it("Schreibe die Ordnungszahl: 12.", ["dodicesimo"], "dodici → dodicesimo.", strict=True)
it("Schreibe die Ordnungszahl: 20.", ["ventesimo"], "venti → ventesimo.", strict=True)
it("Schreibe die Ordnungszahl: 100.", ["centesimo"], "cento → centesimo.", strict=True)
it("Schreibe die Ordnungszahl: 23.", ["ventitreesimo"], "Bei -tré bleibt das e: ventitré → ventitreesimo.", strict=True)
tf("Das 21. Jahrhundert heißt auf Italienisch „il ventunesimo secolo“.", True, "ventuno → ventunesimo. Auch: il XXI secolo.")
match("Ordne die Brüche zu.", [["un mezzo", "1/2"], ["un terzo", "1/3"], ["un quarto", "1/4"], ["tre quarti", "3/4"], ["due quinti", "2/5"]],
      "Bruch: Zähler als Grundzahl, Nenner als Ordnungszahl (ab 5 ungewöhnlich: quinto, sesto, decimo).")
mc("Wie liest man 1/10?", ["un decimo", "un diecimo", "un dieci", "una decima"], 0, "1/10 = un decimo.")
mc("Wie sagt man „die Hälfte“ (Nomen)?", ["la metà", "il mezzo", "un quarto", "il doppio"], 0, "la metà: „Mangio la metà della pizza.“")
mc("Wie sagt man 50 %?", ["il cinquanta per cento", "il cinquanta percento di", "cinquanta per centi", "cinquanta centesimi"], 0, "per cento: il 50% = il cinquanta per cento.")
cloze("Ergänze: Il 25% è un ___ (Bruch).", [["quarto"]], "25 % = 1/4 = un quarto.", strict=True)
cloze("Ergänze: Il 10 ___ cento degli studenti ha la bicicletta.", [["per"]], "il dieci per cento.", strict=True)
mc("Was bedeutet „una dozzina“?", ["etwa zwölf (ein Dutzend)", "etwa zehn", "etwa hundert", "etwa tausend"], 0, "Sammelzahlen: una decina (≈10), una dozzina (12), una ventina (≈20), un centinaio (≈100), un migliaio (≈1000).")
mc("Was bedeutet „un centinaio di persone“?", ["etwa hundert Menschen", "genau eine Person", "zehn Menschen", "tausend Menschen"], 0, "un centinaio = ungefähr 100.")
mc("Wie nennt man „ein Paar“ im Italienischen?", ["un paio", "una coppia (Gegenstände)", "una dozzina", "un doppio"], 0, "un paio di scarpe = ein Paar Schuhe; la coppia sagt man meist für Personen.")
mc("Welches Wort heißt „doppelt“?", ["doppio", "triplo", "quarto", "metà"], 0, "Multiplikative: doppio (2), triplo (3), quadruplo (4).")
cloze("Ergänze: Questa borsa costa il ___ di quella. (das Doppelte)", [["doppio"]], "il doppio di = das Doppelte von.", strict=True)
mc("Was bedeutet „Ho speso il triplo.“?", ["Ich habe das Dreifache ausgegeben.", "Ich habe ein Drittel ausgegeben.", "Ich habe dreimal weniger ausgegeben.", "Ich habe drei Euro ausgegeben."], 0,
   "il triplo = das Dreifache.")
mc("Welcher Satz ist mathematisch richtig?", ["Il 50% di 80 è 40.", "Il 50% di 80 è 20.", "Il 50% di 80 è 160.", "Il 50% di 80 è 30."], 0, "50 % = die Hälfte; 80 : 2 = 40.")
mc("Wie viel ist „un quarto di 100“?", ["25", "10", "50", "75"], 0, "100 : 4 = 25.")
mc("Wie viel ist „tre quarti di 80“?", ["60", "40", "20", "75"], 0, "80 : 4 = 20; 20 · 3 = 60.")
short("Was bedeutet „Sono arrivata quinta.“?", ["Ich bin Fünfte geworden.", "Ich bin als Fünfte angekommen.", "Ich war die Fünfte."], "quinto/quinta = der/die Fünfte.")
order("Bringe die Wörter in die richtige Reihenfolge: Der zwanzigste Geburtstag ist etwas Besonderes.", ["Il", "ventesimo", "compleanno", "è", "speciale."], "Ordnungszahlen stehen vor dem Nomen und werden angeglichen.")
free("Schreibe 4 Sätze über deine Klasse mit Zahlen: Anteil (un terzo, il 50 %), eine Sammelzahl (una ventina, una decina) und eine Ordnungszahl (il primo, il decimo).",
     "Nella mia classe siamo una ventina di studenti. Circa un terzo gioca a calcio. Il 50% ama la musica. Il mio compleanno è il ventesimo giorno di marzo.",
     ["Brüche/Prozent richtig", "mindestens eine Sammelzahl", "eine Ordnungszahl", "ganze Sätze"])
vocab([("il termine", "der Begriff, der Ausdruck", ["Begriff", "Ausdruck", "das Wort"]), ("la formazione", "die Bildung, die Ausbildung", ["Bildung", "Ausbildung"]), ("il suffisso", "das Suffix, die Nachsilbe", ["Suffix", "Nachsilbe", "die Endung"]),
       ("il prefisso", "das Präfix, die Vorsilbe", ["Präfix", "Vorsilbe"]), ("la radice", "die Wurzel, der Wortstamm", ["Wurzel", "Wortstamm", "Stamm"]), ("la percentuale", "der Prozentsatz", ["Prozentsatz", "Prozent"]),
       ("la metà", "die Hälfte", ["Hälfte"]), ("il doppio", "das Doppelte", ["doppelt"]), ("la frazione", "der Bruch", ["Bruch"]), ("la decina", "etwa zehn", ["ungefähr zehn", "ca. zehn", "rund zehn"]),
       ("il contrario", "das Gegenteil", ["Gegenteil"]), ("il sinonimo", "das Synonym", ["Synonym", "bedeutungsgleiches Wort"])], "Wortbildung und Zahlen")

# ------------------------------------------------------------------ Schule, Ausbildung, Arbeitswelt (9/10)
topic("lavoro")
mc("Wie nennt man in Italien die Abschlussprüfung nach der Oberschule?", ["l'esame di maturità", "la licenza media", "la laurea", "il diploma di scuola elementare"], 0,
   "Der esame di maturità (offiziell esame di Stato) beendet die Oberschule, meist mit 18/19 Jahren.")
mc("Wie viele Jahre dauert die scuola secondaria di secondo grado (z. B. das liceo) in Italien?", ["5", "3", "4", "8"], 0, "Die Oberstufe in Italien dauert fünf Jahre (anni).")
mc("Wie nennt man die Schulart für 11- bis 14-Jährige in Italien?", ["la scuola media", "il liceo", "la scuola materna", "l'università"], 0, "scuola secondaria di primo grado = „scuola media“, drei Jahre.")
mc("Welche Note ist in Italien die Mindestnote zum Bestehen?", ["6 (sei)", "4", "8", "10"], 0, "Italienische Noten gehen von 1 bis 10; 6 = sufficiente (ausreichend), 10 ist die beste Note.")
match("Ordne die Schularten zu.", [["il liceo", "Gymnasium (allgemeinbildend)"], ["l'istituto tecnico", "Oberschule mit technischem Schwerpunkt"], ["la scuola materna", "Kindergarten"],
                                  ["la scuola elementare", "Grundschule"], ["l'università", "Hochschule"]], "Das italienische Schulsystem ist anders gegliedert als in Thüringen.")
mc("Was bedeutet „essere bocciato“?", ["sitzen bleiben, durchfallen", "versetzt werden", "ein Stipendium bekommen", "die Schule wechseln"], 0, "bocciato ≠ promosso (versetzt).")
mc("Was bedeutet „essere promosso“?", ["versetzt werden, bestehen", "sitzen bleiben", "krank sein", "die Schule verlassen"], 0, "promosso = bestanden/versetzt.")
tf("In Italien gehen die Schülerinnen und Schüler meist auch am Samstagvormittag zur Schule, an manchen Schulen aber nicht.", True,
   "Viele Schulen haben eine Fünf-Tage-Woche, einige auch eine Sechs-Tage-Woche. Das entscheidet die Schule.")
mc("Welches Fach heißt auf Italienisch „storia“?", ["Geschichte", "Geografie", "Geschichte der Kunst", "Biologie"], 0, "storia = Geschichte; geografia = Erdkunde.")
mc("Was ist ein „Schüleraustausch“ auf Italienisch?", ["lo scambio scolastico", "il corso di lingua", "la gita", "il compito"], 0, "scambio = Austausch; scolastico = schulisch.")
mc("Was ist ein „Praktikum“ auf Italienisch?", ["il tirocinio", "il tirocinante", "il lavoro stagionale", "la laurea"], 0, "il tirocinio (auch lo stage) = Praktikum; il/la tirocinante = Praktikant/in.")
tf("„Fare un tirocinio“ heißt „ein Praktikum machen“.", True, "tirocinio = Praktikum.")
it("Wie heißt „die Lehrerin“ (Beruf) auf Italienisch?", ["l'insegnante", "la professoressa", "la maestra"], "insegnante ist männlich und weiblich gleich; la professoressa unterrichtet an der Oberschule.", strict=True)
match("Ordne die Berufe zu.", [["il medico", "Arzt"], ["l'infermiere", "Krankenpfleger"], ["l'avvocato", "Rechtsanwalt"], ["l'ingegnere", "Ingenieur"], ["il cuoco", "Koch"]], "Viele Berufe auf -ore/-iere/-ico haben eine weibliche Form: la dottoressa, l'infermiera.")
mc("Welche weibliche Form ist richtig?", ["l'avvocata (oder l'avvocatessa)", "l'avvocatrice", "l'avvocato donna", "la avvocato"], 0,
   "Im modernen Italienisch benutzt man immer häufiger die weibliche Form: l'avvocata, la direttrice, la ministra.")
mc("Welche Form ist weiblich?", ["la direttrice", "il direttore", "il dirigente", "il presidente"], 0, "-tore → -trice: direttore → direttrice.")
mc("Wie heißt „Was möchtest du werden?“ auf Italienisch?", ["Che cosa vuoi fare da grande?", "Che cosa hai fatto ieri?", "Dove lavori?", "Quanto guadagni?"], 0,
   "da grande = wenn du groß bist: „Da grande voglio fare il veterinario.“")
mc("Wie sagt man „Ich möchte Lehrerin werden“?", ["Voglio fare l'insegnante.", "Voglio l'insegnante.", "Voglio essere insegnato.", "Voglio fatto insegnante."], 0, "fare il/la + Beruf, ohne Artikel nur bei essere: Sono insegnante.")
cloze("Ergänze: Mia lavora come ___ (Krankenpflegerin) in un ospedale.", [["infermiera"]], "l'infermiera = Krankenpflegerin.", strict=True)
cloze("Ergänze: Mio padre ___ (essere) ingegnere.", [["è"]], "Berufe stehen nach essere ohne Artikel: È ingegnere.", strict=True)
tf("Nach „essere“ steht ein Beruf im Italienischen normalerweise ohne Artikel: „Mia è dottoressa.“", True, "Ohne Zusatz kein Artikel: Mia è dottoressa, aber: Mia è una dottoressa molto brava.")
mc("Was ist ein Lebenslauf?", ["il curriculum vitae", "la lettera di presentazione", "il contratto", "il certificato"], 0, "il curriculum (vitae) = Lebenslauf; la lettera di presentazione = Anschreiben.")
mc("Was bedeutet „il colloquio di lavoro“?", ["das Vorstellungsgespräch", "das Arbeitszeugnis", "die Arbeitszeit", "der Arbeitsvertrag"], 0, "colloquio = Gespräch.")
mc("Welche Frage stellt man in einem Vorstellungsgespräch höflich?", ["Potrebbe dirmi quali sono i suoi orari di lavoro?", "Dimmi gli orari!", "Quali orari hai?", "Gli orari non mi interessano."], 0,
   "Höflich: Sie-Form (suoi) und condizionale (potrebbe).")
mc("Wie sagt man „Ich bewerbe mich um eine Stelle als Verkäuferin“?", ["Mi candido per un posto come commessa.", "Mi cando per un posto come commessa.", "Candido un posto come commessa.", "Mi candidato per una commessa."], 0,
   "candidarsi = sich bewerben; la commessa = Verkäuferin.")
cloze("Ergänze: Ho un colloquio ___ (um) le dieci.", [["alle"]], "Uhrzeiten: alle dieci.", strict=True)
mc("Welcher Brief beginnt formell richtig?", ["Gentile signora Rossi,", "Ciao Rossi,", "Ehi signora,", "Cara Mia,"], 0, "Formelle Anrede: Gentile signora/signor …")
mc("Welcher Gruß passt zum Schluss eines formellen Briefes?", ["Cordiali saluti", "Ciao ciao", "A dopo", "Baci"], 0, "Cordiali saluti = Mit freundlichen Grüßen.")
it("Wie heißt „Mit freundlichen Grüßen“ auf Italienisch (Briefschluss)?", ["Cordiali saluti", "Distinti saluti"], "Beide Formeln sind üblich.", strict=True)
mc("Welches Wort heißt „Gehalt“?", ["lo stipendio", "la tassa", "lo sciopero", "il turno"], 0, "lo stipendio = Gehalt, il salario = Lohn.")
mc("Was bedeutet „il turno di lavoro“?", ["die Arbeitsschicht", "der Arbeitsvertrag", "der Arbeitsplatz", "die Arbeitslosigkeit"], 0, "turno = Schicht.")
mc("Was bedeutet „disoccupato“?", ["arbeitslos", "berufstätig", "beschäftigt", "ausgebildet"], 0, "disoccupato = arbeitslos; la disoccupazione = Arbeitslosigkeit.")
tf("„Il lavoro a tempo pieno“ bedeutet Vollzeitarbeit.", True, "a tempo pieno = Vollzeit; a tempo parziale = Teilzeit.")
mc("Was bedeutet „orientamento professionale“?", ["Berufsorientierung", "Berufsverbot", "Berufserfahrung", "Berufsschule"], 0, "orientamento = Orientierung.")
mc("Welcher Satz drückt einen Zukunftsplan aus?", ["Dopo la scuola vorrei studiare medicina.", "Ieri ho studiato medicina.", "Studiavo medicina da piccolo.", "Studio medicina ogni giorno."], 0,
   "Dopo la scuola + vorrei (condizionale) = Wunsch/Plan.")
it("Übersetze: Ich möchte nach dem Abitur Informatik studieren.", ["Vorrei studiare informatica dopo il diploma", "Vorrei studiare informatica dopo la maturità", "Dopo la maturità vorrei studiare informatica",
                                                                   "Dopo il diploma vorrei studiare informatica"], "vorrei + Infinitiv; dopo la maturità/il diploma = nach dem Abitur.")
cloze("Ergänze: Mia vuole fare ___ (ein Praktikum) in una banca.", [["un tirocinio", "uno stage"]], "un tirocinio / uno stage.", strict=True)
cloze("Ergänze: Jonas studia all'___ (Universität) di Bologna.", [["università"]], "l'università; Bologna hat eine der ältesten Universitäten Europas.", strict=True)
tf("Die Universität von Bologna wurde im Jahr 1088 gegründet und gilt als die älteste Universität Europas.", True, "Das Gründungsjahr 1088 wird traditionell genannt.")
BRIEF = ("Ciao Ben, come stai? Io sto bene. Sono a Bologna per uno scambio scolastico di due settimane. La mia famiglia ospitante è molto gentile. "
         "La scuola comincia alle otto e finisce all'una. Dopo pranzo faccio i compiti con la mia compagna Giulia. Domani visitiamo l'università, "
         "la più antica d'Europa. Mi piace molto qui! Un abbraccio, Mia")
mc("Wie lange dauert Mias Austausch?", ["zwei Wochen", "zwei Monate", "ein Jahr", "drei Tage"], 0, "„di due settimane“.", text=BRIEF)
mc("Wann endet die Schule in Bologna?", ["um ein Uhr", "um acht Uhr", "um drei Uhr", "um sechs Uhr"], 0, "„finisce all'una“.", text=BRIEF)
tf("Mia wohnt in einer Gastfamilie.", True, "„La mia famiglia ospitante è molto gentile.“", text=BRIEF)
mc("Was macht Mia am nächsten Tag?", ["Sie besichtigt die Universität.", "Sie fährt nach Hause.", "Sie macht ein Praktikum.", "Sie schreibt eine Klassenarbeit."], 0, "„Domani visitiamo l'università.“", text=BRIEF)
order("Bringe die Schritte einer Bewerbung in eine sinnvolle Reihenfolge.", ["Cerco un annuncio di lavoro.", "Scrivo il curriculum.", "Invio la candidatura.", "Vado al colloquio.", "Ricevo la risposta."],
      "Von der Suche bis zur Antwort.")
free("Schreibe eine kurze E-Mail (4–5 Sätze) an eine Firma in Italien: Du bewirbst dich für ein dreiwöchiges Praktikum. Stelle dich vor und nenne deine Sprachkenntnisse.",
     "Gentile signora Bianchi, mi chiamo Ben Müller e ho quindici anni. Sono uno studente di un liceo in Turingia. Vorrei fare un tirocinio di tre settimane nella vostra azienda "
     "per migliorare il mio italiano. Parlo tedesco, inglese e un po' di italiano. Cordiali saluti, Ben Müller",
     ["formelle Anrede und Grußformel", "Vorstellung der Person", "Wunsch mit vorrei", "Sprachkenntnisse genannt"])
vocab([("il lavoro", "die Arbeit, der Beruf", ["Arbeit", "Beruf", "Job"]), ("il mestiere", "das Handwerk, der Beruf", ["Handwerk", "Beruf"]), ("l'ufficio", "das Büro", ["Büro"]),
       ("l'azienda", "das Unternehmen", ["Firma", "Betrieb", "Unternehmen"]), ("il collega", "der Kollege", ["Kollege", "Kollegin"]), ("il capo", "der Chef", ["Chef", "Vorgesetzter", "Boss"]),
       ("lo stipendio", "das Gehalt", ["Gehalt", "Lohn"]), ("il contratto", "der Vertrag", ["Vertrag", "Arbeitsvertrag"]), ("l'esperienza", "die Erfahrung", ["Erfahrung"]),
       ("il diploma", "das Abschlusszeugnis, der Abschluss", ["Abschluss", "Diplom", "Abschlusszeugnis", "Abitur"]), ("la pagella", "das Zeugnis", ["Zeugnis"]), ("la facoltà", "die Fakultät", ["Fakultät"]), ("laurearsi", "einen Hochschulabschluss machen", ["graduieren", "studieren und abschließen", "den Abschluss machen"])],
      "Schule und Arbeit")

# ------------------------------------------------------------------ Reisen, Tourismus, Dienstleistungen (9/10)
topic("viaggi")
mc("Wie fragst du am Bahnhof höflich nach einer Fahrkarte nach Firenze?", ["Vorrei un biglietto per Firenze, per favore.", "Dammi un biglietto Firenze.", "Voglio Firenze subito.", "Biglietto, Firenze, ora!"], 0,
   "vorrei + Nomen ist höflich: Vorrei un biglietto per …")
mc("Was bedeutet „andata e ritorno“?", ["Hin- und Rückfahrt", "nur Hinfahrt", "Verspätung", "Umsteigen"], 0, "un biglietto di andata e ritorno = Rückfahrkarte.")
mc("Was bedeutet „Da quale binario parte il treno?“", ["Von welchem Gleis fährt der Zug ab?", "Wann kommt der Zug an?", "Wie viel kostet der Zug?", "Welcher Zug fährt nach Rom?"], 0, "il binario = Gleis.")
mc("Was bedeutet „Il treno ha dieci minuti di ritardo.“?", ["Der Zug hat zehn Minuten Verspätung.", "Der Zug ist zehn Minuten früher.", "Der Zug fährt in zehn Minuten.", "Der Zug fällt aus."], 0, "il ritardo = Verspätung.")
mc("Was muss man bei Regionalzug-Tickets in Italien oft vor der Fahrt tun?", ["das Ticket entwerten (convalidare il biglietto)", "das Ticket umtauschen", "das Ticket verschenken", "das Ticket verlängern"], 0,
   "In Italien muss man Regionalzug-Tickets oft vor der Fahrt entwerten: convalidare il biglietto.")
tf("In italienischen Regionalzügen kann man ein nicht entwertetes Ticket manchmal mit einer Strafe bezahlen.", True, "Das ist so: Fahrscheine müssen entwertet werden (convalidare).")
mc("Wie sagt man „Entschuldigung, wie komme ich zum Bahnhof?“", ["Scusi, come arrivo alla stazione?", "Scusi, dove sei la stazione?", "Scusi, come è la stazione?", "Scusi, perché la stazione?"], 0,
   "Höflich mit Sie-Form: scusi; arrivare a = ankommen an.")
mc("Welche Antwort erklärt den Weg?", ["Vada sempre dritto e poi giri a destra.", "Vado sempre dritto e poi giro a destra.", "Sono sempre dritto e poi destra.", "Ho girato a destra ieri."], 0,
   "Die Sie-Form des Imperativs: vada, giri.")
cloze("Ergänze (Sie-Form): ___ (girare) a sinistra al semaforo.", [["Giri"]], "Imperativ Sie-Form von girare: giri.", strict=True)
cloze("Ergänze (Sie-Form): ___ (prendere) la seconda strada a destra.", [["Prenda"]], "prendere → prenda (Sie-Form).", strict=True)
cloze("Ergänze (Sie-Form): ___ (andare) fino al ponte.", [["Vada"]], "andare → vada.", strict=True)
mc("Was bedeutet „Il museo è proprio di fronte alla chiesa.“?", ["Das Museum ist direkt gegenüber der Kirche.", "Das Museum ist hinter der Kirche.", "Das Museum ist neben der Kirche.", "Das Museum ist in der Kirche."], 0, "di fronte a = gegenüber.")
match("Ordne die Ortsangaben ihrer deutschen Bedeutung zu.", [["di fronte a", "gegenüber"], ["accanto a", "neben"], ["dietro", "hinter"], ["vicino a", "in der Nähe von"], ["lontano da", "weit weg von"]], "Präpositionen und Ortsadverbien.")
mc("Wie bestellst du ein Hotelzimmer für zwei Personen?", ["Vorrei una camera doppia per due notti.", "Voglio una camera per due giorni di notte.", "Io camera due.", "Ho una camera doppia."], 0,
   "una camera doppia = Doppelzimmer; una camera singola = Einzelzimmer.")
mc("Was bedeutet „la pensione completa“?", ["Vollpension", "Halbpension", "nur Frühstück", "Selbstversorgung"], 0, "pensione completa = Vollpension; mezza pensione = Halbpension.")
mc("Was bedeutet „la colazione è inclusa“?", ["Das Frühstück ist inklusive.", "Das Frühstück ist ausgebucht.", "Das Frühstück kostet extra.", "Das Frühstück fällt aus."], 0, "incluso = inbegriffen.")
mc("Was bedeutet „Ho prenotato una camera a nome Müller.“?", ["Ich habe ein Zimmer auf den Namen Müller gebucht.", "Ich möchte ein Zimmer buchen.", "Ich habe kein Zimmer.", "Das Zimmer ist frei."], 0, "prenotare = reservieren, buchen; a nome = auf den Namen.")
cloze("Ergänze: A che ora è la ___ (Frühstück)?", [["colazione"]], "la colazione = Frühstück.", strict=True)
cloze("Ergänze: Il check-out è ___ dieci. (um)", [["alle"]], "alle dieci = um zehn Uhr.", strict=True)
mc("Welche Frage passt im Restaurant?", ["Posso avere il conto, per favore?", "Posso avere il biglietto?", "Posso avere la camera?", "Posso avere il binario?"], 0, "il conto = die Rechnung.")
mc("Was bedeutet „Siamo in quattro.“ im Restaurant?", ["Wir sind zu viert.", "Wir sind vier Stunden hier.", "Wir haben vier Pizzen.", "Wir sind um vier da."], 0, "essere in quattro = zu viert sein.")
mc("Was bedeutet „il coperto“ auf einer italienischen Rechnung?", ["das Gedeck (feste Gebühr pro Person)", "die Vorspeise", "das Trinkgeld", "der Rabatt"], 0, "Das coperto wird in vielen Restaurants pro Person berechnet.")
tf("In Italien ist es normal, dass man zum Mittag- und Abendessen oft erst eine Vorspeise (antipasto) und dann einen ersten Gang (primo) bestellt.", True, "Typischer Ablauf: antipasto, primo, secondo, contorno, dolce.")
order("Bringe die Gänge eines italienischen Menüs in die übliche Reihenfolge.", ["l'antipasto", "il primo", "il secondo con il contorno", "il dolce", "il caffè"], "Antipasto, primo, secondo, dolce, caffè.")
mc("Welcher Gang ist „il primo“?", ["Pasta, Reis oder Suppe", "Fleisch oder Fisch", "Nachtisch", "Salat"], 0, "primo = erster Gang, oft Pasta, risotto oder zuppa.")
mc("Welches Verkehrsmittel ist „il traghetto“?", ["die Fähre", "das Flugzeug", "die U-Bahn", "das Taxi"], 0, "il traghetto = Fähre; nach Sizilien und Sardinien fahren viele Fähren.")
match("Ordne die Verkehrsmittel zu.", [["l'aereo", "Flugzeug"], ["la nave", "Schiff"], ["il pullman", "Reisebus"], ["la metropolitana", "U-Bahn"], ["il treno ad alta velocità", "Hochgeschwindigkeitszug"]], "Verkehrsmittel auf Reisen.")
mc("Welche Präposition passt? „Vado a Milano ___ treno.“", ["in", "su", "di", "da"], 0, "Verkehrsmittel: in treno, in macchina, in aereo, in autobus; aber a piedi.")
cloze("Ergänze: Andiamo a Roma ___ aereo.", [["in"]], "in aereo.", strict=True)
cloze("Ergänze: Mia va a scuola ___ piedi.", [["a"]], "a piedi = zu Fuß.", strict=True)
mc("Was bedeutet „Siamo partiti per le vacanze.“?", ["Wir sind in die Ferien aufgebrochen.", "Wir kommen aus den Ferien zurück.", "Wir machen keine Ferien.", "Wir haben die Ferien verpasst."], 0, "partire = abfahren, aufbrechen.")
it("Wie sagt man „Ich habe den Koffer vergessen“ im passato prossimo?", ["Ho dimenticato la valigia", "Ho dimenticato la valigia.", "Ho dimenticato il bagaglio", "Ho dimenticato il bagaglio."],
   "dimenticare → dimenticato (mit avere); la valigia = Koffer.")
mc("Welcher Satz passt in eine Reiseerzählung (passato prossimo)?", ["Siamo arrivati a Venezia con due ore di ritardo.", "Arriveremo a Venezia domani.", "Arrivavamo a Venezia ogni estate.", "Arrivi a Venezia presto."], 0,
   "Ein einmaliges Ereignis in der Vergangenheit → passato prossimo.")
mc("Welche Aussage beschreibt Tourismus sinnvoll?", ["Il turismo porta lavoro, ma può anche danneggiare l'ambiente.", "Il turismo non ha nessun effetto.", "Il turismo esiste solo in inverno.", "Il turismo è sempre gratuito."], 0,
   "Tourismus bringt Arbeit und Einnahmen, kann aber Umwelt und Städte wie Venedig belasten.")
mc("Venedig führt zeitweise eine Eintrittsgebühr für Tagesgäste ein. Was ist der Grund?", ["Man will den Massentourismus bremsen.", "Man will keinen Tourismus mehr.", "Man will mehr Autos in die Stadt lassen.", "Man will die Kanäle abschaffen."], 0,
   "Der Massentourismus (il turismo di massa) belastet Venedig, daher wird der Besucherandrang gesteuert.")
mc("Was bedeutet „turismo sostenibile“?", ["nachhaltiger Tourismus", "teurer Tourismus", "Tourismus im Winter", "Tourismus mit dem Flugzeug"], 0, "sostenibile = nachhaltig.")
tf("Beim Wort „il bagaglio“ ist „das Gepäck“ gemeint.", True, "il bagaglio = Gepäck; la valigia = Koffer; lo zaino = Rucksack.")
CART = ("Cara Lea, ti scrivo da Napoli! Siamo qui da tre giorni e la città è fantastica. Ieri abbiamo visitato Pompei e siamo saliti sul Vesuvio. "
        "La pizza napoletana è la migliore che abbia mai mangiato! Domani prendiamo il traghetto per Capri. Il tempo è bello, fa caldo e c'è il sole. "
        "Ci vediamo presto! Baci, Mia")
mc("Wie lange ist Mia schon in Neapel?", ["drei Tage", "drei Wochen", "einen Tag", "drei Monate"], 0, "„da tre giorni“.", text=CART)
mc("Was hat Mia gestern gemacht?", ["Sie hat Pompeji besucht und den Vesuv bestiegen.", "Sie ist nach Capri gefahren.", "Sie hat nur geschlafen.", "Sie ist nach Hause gefahren."], 0, "„Ieri abbiamo visitato Pompei e siamo saliti sul Vesuvio.“", text=CART)
mc("Womit fährt Mia nach Capri?", ["mit der Fähre", "mit dem Zug", "mit dem Flugzeug", "mit dem Auto"], 0, "„prendiamo il traghetto“.", text=CART)
tf("Das Wetter in Neapel ist schlecht.", False, "„Il tempo è bello, fa caldo e c'è il sole.“", text=CART)
free("Schreibe eine Postkarte (4–5 Sätze) an einen Freund oder eine Freundin aus einem Urlaubsort in Italien: Wo bist du, was hast du gestern gemacht, was machst du morgen?",
     "Caro Jonas, ti scrivo da Roma! Siamo qui da due giorni. Ieri abbiamo visitato il Colosseo e abbiamo mangiato una pizza buonissima. Domani andremo al Vaticano. "
     "Il tempo è bello. Un abbraccio, Ben",
     ["Anrede und Grußformel", "passato prossimo für Gestern", "Futur oder presente für Morgen", "Ort und Wetter"])
vocab([("il viaggio", "die Reise", ["Reise", "Fahrt"]), ("il biglietto", "die Fahrkarte, das Ticket", ["Fahrkarte", "Ticket", "Karte", "Eintrittskarte"]), ("il bagaglio", "das Gepäck", ["Gepäck"]),
       ("la valigia", "der Koffer", ["Koffer"]), ("la prenotazione", "die Reservierung", ["Reservierung", "Buchung"]), ("l'albergo", "das Hotel", ["Hotel", "Herberge"]),
       ("l'ostello", "die Jugendherberge", ["Herberge", "Hostel", "Jugendherberge"]), ("la dogana", "der Zoll", ["Zoll"]), ("il passaporto", "der Reisepass", ["Reisepass", "Pass"]),
       ("la partenza", "die Abfahrt", ["Abfahrt", "Abreise", "Abflug"]), ("l'arrivo", "die Ankunft", ["Ankunft"]), ("la meta", "das Reiseziel", ["Reiseziel", "Ziel"]),
       ("la mappa", "der Stadtplan, die Karte", ["Karte", "Stadtplan", "Plan", "Landkarte"]), ("la guida", "der Reiseführer, die Führung", ["Reiseführer", "Führer", "Führung"])], "Reisen")

# ------------------------------------------------------------------ Natur, Umwelt, Stadt und Land (9/10)
topic("ambiente")
mc("Was bedeutet „la protezione dell'ambiente“?", ["der Umweltschutz", "die Umweltverschmutzung", "die Stadtplanung", "der Naturpark"], 0, "proteggere = schützen; l'ambiente = die Umwelt.")
mc("Wie sagt man „Müll trennen“?", ["fare la raccolta differenziata", "gettare i rifiuti", "bruciare la plastica", "comprare i rifiuti"], 0, "la raccolta differenziata = Mülltrennung; i rifiuti = Müll, Abfall.")
match("Ordne die Müllarten zu.", [["la carta", "Papier"], ["la plastica", "Plastik"], ["il vetro", "Glas"], ["l'organico", "Biomüll"], ["le pile", "Batterien"]], "Mülltrennung gehört zum Alltag in Italien und Deutschland.")
mc("Welche Aussage passt zu „riciclare“?", ["Wertstoffe wiederverwenden", "Müll auf die Straße werfen", "Wasser verschwenden", "Autos kaufen"], 0, "riciclare = recyceln.")
mc("Welche Handlung schont die Umwelt?", ["Vado a scuola in bicicletta.", "Lascio la luce accesa tutto il giorno.", "Uso solo sacchetti di plastica.", "Butto le bottiglie nel prato."], 0, "in bicicletta = mit dem Fahrrad.")
mc("Was bedeutet „il cambiamento climatico“?", ["der Klimawandel", "das Wetter morgen", "die Jahreszeit", "der Klimaanlagenwechsel"], 0, "il clima = Klima; cambiare = ändern.")
mc("Was bedeutet „l'inquinamento“?", ["die Verschmutzung", "die Reinigung", "die Beleuchtung", "die Erwärmung"], 0, "inquinare = verschmutzen; l'inquinamento atmosferico = Luftverschmutzung.")
mc("Was ist „l'energia rinnovabile“?", ["erneuerbare Energie (Sonne, Wind, Wasser)", "Kohleenergie", "Atomenergie aus Frankreich", "Muskelkraft"], 0, "rinnovabile = erneuerbar: solare, eolica, idroelettrica.")
tf("Italien nutzt viel Sonnenenergie, besonders im Süden.", True, "Im Süden gibt es viel Sonne; Photovoltaik (il fotovoltaico) wird ausgebaut.")
mc("Welches Wort heißt „Windkraft“ (Adjektiv)?", ["eolica", "solare", "idrica", "termica"], 0, "l'energia eolica = Windenergie; solare = Sonne.")
cloze("Ergänze: Dobbiamo ridurre il ___ di plastica. (Verbrauch)", [["consumo"]], "il consumo = Verbrauch.", strict=True)
cloze("Ergänze: Per salvare l'ambiente, spegni la luce quando ___ (uscire, du) dalla stanza.", [["esci"]], "uscire: io esco, tu esci, lui esce.", strict=True)
cloze("Ergänze: Se tutti ___ (riciclare), avremmo meno rifiuti.", [["riciclassero"]], "se + congiuntivo imperfetto: tutti riciclassero.", strict=True)
mc("Welche Jahreszeit ist „l'autunno“?", ["Herbst", "Frühling", "Sommer", "Winter"], 0, "la primavera = Frühling, l'estate = Sommer, l'autunno = Herbst, l'inverno = Winter.")
match("Ordne die Wetterwörter zu.", [["la pioggia", "Regen"], ["la neve", "Schnee"], ["il vento", "Wind"], ["la nebbia", "Nebel"], ["il temporale", "Gewitter"]], "Wetterwörter.")
mc("Was bedeutet „Fa un caldo terribile.“?", ["Es ist schrecklich heiß.", "Es regnet stark.", "Es schneit.", "Es ist neblig."], 0, "Wetter: fare + Nomen: fa caldo, fa freddo, fa bel tempo.")
mc("Welcher Satz sagt „Es regnet“?", ["Piove.", "Nevica.", "Tira vento.", "C'è il sole."], 0, "piovere = regnen; nevicare = schneien.")
it("Wie sagt man „Es schneit“ auf Italienisch?", ["Nevica", "Sta nevicando", "Nevica."], "nevicare → nevica.", strict=True)
mc("Welche Vorhersage lautet „Morgen wird es regnen“?", ["Domani pioverà.", "Ieri pioveva.", "Domani ha piovuto.", "Ieri pioverà."], 0, "Futur: pioverà (gebildet von piovere).")
cloze("Ergänze: Domani ci ___ (essere) il sole.", [["sarà"]], "Futur von essere: sarà. ci sarà = es wird … geben.", strict=True)
tf("Das Wort „il temporale“ bedeutet „die Zeit“.", False, "Falsch. il temporale = Gewitter; il tempo = Zeit/Wetter.")
mc("Wie nennt man die Tiere und Pflanzen einer Region zusammen?", ["la flora e la fauna", "l'ambiente urbano", "la regione", "la stagione"], 0, "la flora = Pflanzenwelt, la fauna = Tierwelt.")
match("Ordne die Tiere zu.", [["il lupo", "Wolf"], ["l'orso", "Bär"], ["il cervo", "Hirsch"], ["l'aquila", "Adler"], ["il delfino", "Delfin"]], "Tiere in den Alpen, Apenninen und im Mittelmeer.")
mc("Welcher Baum ist in Italien besonders typisch für die Mittelmeerlandschaft?", ["l'ulivo (Olivenbaum)", "la betulla", "l'abete rosso", "la palma da cocco"], 0, "Olivenbäume prägen Süditalien und die Toskana.")
mc("Was ist ein „parco nazionale“?", ["ein Nationalpark", "ein Vergnügungspark", "ein Parkhaus", "ein Spielplatz"], 0, "Im Gran Paradiso und im Abruzzen-Nationalpark leben geschützte Tiere.")
mc("Welches Meeres-Problem betrifft das Mittelmeer besonders?", ["Plastikmüll im Wasser", "zu viel Eis", "zu wenig Salz", "Gezeiten wie im Atlantik"], 0, "Im Mittelmeer sammelt sich viel Plastik (la plastica in mare).")
mc("Was bedeutet „spegnere le luci“?", ["die Lichter ausschalten", "die Lichter einschalten", "die Lichter kaufen", "die Lichter reparieren"], 0, "spegnere = ausschalten; accendere = einschalten.")
it("Wie sagt man „einschalten“ (das Licht anmachen) auf Italienisch?", ["accendere"], "accendere la luce.", strict=True)
mc("Welcher Satz drückt einen Wunsch für die Umwelt aus?", ["Vorrei che tutti usassero più i mezzi pubblici.", "Tutti usano i mezzi pubblici.", "Ho usato i mezzi pubblici.", "Usa i mezzi pubblici!"], 0,
   "vorrei che + congiuntivo imperfetto (usassero) drückt einen Wunsch aus.")
mc("Welche Aussage zu „la città“ (Stadt) im Vergleich zu „la campagna“ (Land) ist üblich?", ["In città ci sono più mezzi pubblici, in campagna più silenzio.", "In campagna ci sono più grattacieli.",
                                                                                        "In città non ci sono mai negozi.", "In campagna non c'è mai natura."], 0,
   "Stadt: Verkehr, Kultur, Läden; Land: Ruhe, Natur, weniger Angebote.")
mc("Was bedeutet „in campagna“?", ["auf dem Land", "in der Stadt", "am Meer", "in den Bergen"], 0, "la campagna = Land (im Gegensatz zur Stadt).")
tf("„Il traffico“ ist ein typisches Problem in großen Städten wie Rom oder Mailand.", True, "il traffico = Verkehr; ingorgo = Stau.")
cloze("Ergänze: In ___ (Stadt) c'è più traffico che in campagna.", [["città"]], "la città; Akzent beachten.", strict=True)
mc("Welcher Satz ist ein Vergleich?", ["La campagna è più tranquilla della città.", "La campagna è tranquilla.", "La campagna è molto tranquilla.", "Che tranquilla campagna!"], 0, "più … di/della = Komparativ.")
mc("Welcher Vorteil gehört zum Leben auf dem Land?", ["Man hat mehr Natur und Ruhe.", "Man hat mehr Staus.", "Man hat mehr Kinos.", "Man hat mehr Hochhäuser."], 0, "natura e tranquillità.")
mc("Wie würdest du das Leben in der Stadt beschreiben?", ["Si vive più velocemente e ci sono tante possibilità.", "Si vive solo con gli animali.", "Non ci sono scuole.", "Si coltiva solo grano."], 0, "si vive = man lebt (si impersonale).")
AMB = ("Il Parco Nazionale d'Abruzzo è una delle aree protette più antiche d'Italia. Qui vivono l'orso marsicano, il lupo e il camoscio. "
       "I visitatori possono fare escursioni a piedi o in bicicletta, ma devono rispettare le regole: non lasciare rifiuti, non fare rumore e non raccogliere fiori. "
       "Il parco aiuta a proteggere la natura e offre lavoro a molte persone della regione.")
mc("Welche Tiere leben im Park?", ["Bär, Wolf und Gämse", "Elefant und Löwe", "nur Vögel", "nur Fische"], 0, "„l'orso marsicano, il lupo e il camoscio“.", text=AMB)
tf("Besucher dürfen im Park Blumen pflücken.", False, "„non raccogliere fiori“ = keine Blumen pflücken.", text=AMB)
mc("Welchen Vorteil hat der Park für die Menschen der Region?", ["Er schafft Arbeitsplätze.", "Er verbietet jeden Besuch.", "Er ist ein Flughafen.", "Er ist ein Einkaufszentrum."], 0, "„offre lavoro a molte persone“.", text=AMB)
order("Bringe die Satzteile in die richtige Reihenfolge: Wir müssen die Natur schützen.", ["Dobbiamo", "proteggere", "la", "natura."], "dovere + Infinitiv.")
free("Schreibe 5 Sätze auf Italienisch: Was tust du für die Umwelt und was sollten alle Menschen tun? Nutze „dobbiamo“ und „dovremmo“.",
     "A casa faccio la raccolta differenziata. Vado a scuola in bicicletta quando fa bel tempo. Dobbiamo ridurre la plastica. Dovremmo usare più energia solare. "
     "Spero che tutti proteggano la natura.",
     ["konkrete Beispiele", "dovere im Präsens oder condizionale", "ganze Sätze", "Wortschatz Umwelt"])
vocab([("l'ambiente", "die Umwelt", ["Umwelt"]), ("l'inquinamento", "die Umweltverschmutzung", ["Verschmutzung", "Umweltverschmutzung"]), ("i rifiuti", "der Müll", ["Müll", "Abfall", "die Abfälle"]),
       ("il clima", "das Klima", ["Klima"]), ("il riscaldamento globale", "die globale Erwärmung", ["globale Erwärmung", "Erderwärmung"]), ("la siccità", "die Dürre", ["Dürre", "Trockenheit"]),
       ("l'alluvione", "das Hochwasser, die Überschwemmung", ["Hochwasser", "Überschwemmung", "Flut"]), ("il bosco", "der Wald", ["Wald"]), ("l'albero", "der Baum", ["Baum"]),
       ("il fiore", "die Blume", ["Blume", "Blüte"]), ("l'animale", "das Tier", ["Tier"]), ("la pianta", "die Pflanze", ["Pflanze"]), ("risparmiare", "sparen", ["einsparen"]),
       ("sprecare", "verschwenden", ["vergeuden", "verschwenden"])], "Natur und Umwelt")

# ------------------------------------------------------------------ Medien, Werte und Zusammenleben (9/10)
topic("media_societa")
mc("Was bedeutet „i social network“ / „i social“?", ["soziale Netzwerke", "soziale Berufe", "Sozialwohnungen", "Fernsehsender"], 0, "i social = Kurzform für die sozialen Netzwerke (Instagram, TikTok usw.).")
mc("Wie sagt man „eine Nachricht schicken“?", ["mandare un messaggio", "ricevere un pacco", "scrivere un libro", "leggere un giornale"], 0, "mandare/inviare un messaggio.")
match("Ordne die Medienbegriffe zu.", [["il giornale", "Zeitung"], ["la rivista", "Zeitschrift"], ["la radio", "Radio"], ["il telegiornale", "Nachrichtensendung"], ["il sito web", "Webseite"]], "Medien in Presse, Radio, Fernsehen und Internet.")
mc("Was bedeutet „il telegiornale“ (TG)?", ["die Fernsehnachrichten", "die Wettervorhersage", "die Quizshow", "die Werbung"], 0, "TG1, TG2 u. a. sind italienische Nachrichtensendungen.")
mc("Was ist „una notizia falsa“ im Internet?", ["eine Falschmeldung (fake news)", "eine Eilmeldung", "ein Rezept", "eine Werbung"], 0, "falso = falsch; la notizia = Nachricht.")
mc("Was bedeutet „la privacy“ im Zusammenhang mit sozialen Netzwerken?", ["der Schutz persönlicher Daten", "die Werbung", "die Geschwindigkeit", "die Bildqualität"], 0, "privacy = Privatsphäre, Datenschutz.")
mc("Welcher Rat ist sinnvoll im Umgang mit sozialen Medien?", ["Non pubblicare dati personali come l'indirizzo di casa.", "Pubblica sempre tutto.", "Condividi la tua password con gli amici.", "Accetta ogni richiesta di amicizia."], 0, "Persönliche Daten schützt man (proteggere i dati personali).")
tf("„Condividere una foto“ bedeutet, ein Foto mit anderen zu teilen.", True, "condividere = teilen.")
mc("Welche Chance bieten digitale Medien?", ["Man kann schnell Informationen finden.", "Man hat nie Probleme.", "Man muss nicht mehr lesen.", "Man ist nie allein im Zimmer."], 0, "Chancen: schnelle Information und Kontakt; Risiken: Datenmissbrauch, Sucht, Mobbing.")
mc("Welches Risiko gehört zu den sozialen Netzwerken?", ["il cyberbullismo", "il giornalismo", "la lettura", "il telefono fisso"], 0, "il cyberbullismo = Mobbing im Netz.")
mc("Was sollte man bei Cybermobbing tun?", ["Parlarne con un adulto di fiducia.", "Rispondere con insulti.", "Cancellare tutti gli amici.", "Non parlarne con nessuno."], 0, "un adulto di fiducia = eine Vertrauensperson.")
mc("Welcher Satz drückt Zustimmung aus?", ["Sono d'accordo con te.", "Non sono d'accordo.", "Non lo so.", "Dipende."], 0, "essere d'accordo = einverstanden sein.")
mc("Welcher Satz drückt eine Meinung aus?", ["Secondo me, i social media sono utili, ma bisogna usarli con attenzione.", "I social sono nati nel 2004.", "Ho scaricato un'app.", "Domani avrò un test."], 0, "secondo me = meiner Meinung nach.")
cloze("Ergänze: ___ me, la scuola dovrebbe parlare di più dei media.", [["Secondo"]], "secondo me = meiner Meinung nach.", strict=True)
cloze("Ergänze: Penso che i social ___ (essere) utili, ma anche pericolosi.", [["siano"]], "penso che + congiuntivo: siano.", strict=True)
cloze("Ergänze: Non credo che tutte le notizie in rete ___ (essere) vere.", [["siano"]], "non credo che + congiuntivo.", strict=True)
mc("Welche Aussage ist ein Argument gegen zu viel Handynutzung?", ["Troppo tempo davanti allo schermo fa male alla concentrazione.", "Il telefono è un oggetto.", "Tutti hanno un telefono.", "Il telefono è nero."], 0, "Argumente beziehen sich auf Folgen.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich lese die Nachrichten jeden Morgen online.", ["Leggo", "le", "notizie", "online", "ogni", "mattina."], "Reihenfolge im Aussagesatz.")
mc("Was bedeutet „il rispetto“?", ["der Respekt", "die Rückkehr", "das Rezept", "die Regel"], 0, "rispettare = respektieren.")
mc("Welcher Satz drückt Respekt aus?", ["Rispetto le opinioni degli altri, anche se non le condivido.", "Gli altri non contano.", "Parlo sempre solo io.", "Non ascolto mai nessuno."], 0, "rispettare le opinioni = Meinungen respektieren.")
match("Ordne die Werte zu.", [["la libertà", "Freiheit"], ["l'uguaglianza", "Gleichheit"], ["la solidarietà", "Solidarität"], ["la tolleranza", "Toleranz"], ["la giustizia", "Gerechtigkeit"]], "Diese Werte stehen auch in der italienischen Verfassung (Costituzione).")
tf("Die italienische Verfassung (la Costituzione) trat 1948 in Kraft.", True, "Am 1. Januar 1948 trat sie in Kraft.")
mc("Welche Aussage über „diritti e doveri“ stimmt?", ["Zum Zusammenleben gehören Rechte und Pflichten.", "Es gibt nur Rechte.", "Es gibt nur Pflichten.", "Beides gilt nur für Erwachsene."], 0, "il diritto = Recht, il dovere = Pflicht.")
mc("Welche Aussage beschreibt Zusammenleben mehrerer Generationen?", ["I nonni abitano con i nipoti e aiutano in casa.", "I nonni vivono nello spazio.", "I nipoti non conoscono i nonni.", "Non c'è famiglia."], 0, "i nonni = Großeltern; i nipoti = Enkel (auch Neffen/Nichten).")
mc("Was bedeutet „la società multiculturale“?", ["die multikulturelle Gesellschaft", "die Einheitsgesellschaft", "die Kulturreise", "die Gesellschaft ohne Kultur"], 0, "multi- = viele; culturale = kulturell.")
mc("Was bedeutet „l'integrazione“?", ["die Integration", "die Trennung", "die Reise", "die Verspätung"], 0, "integrare = integrieren.")
mc("Was bedeutet „il migrante“ / „l'immigrato“?", ["Person, die in ein anderes Land zieht", "Tourist", "Einheimische", "Politikerin"], 0, "emigrare = auswandern; immigrare = einwandern.")
tf("Viele Italienerinnen und Italiener sind im 19. und 20. Jahrhundert nach Amerika, Deutschland oder in die Schweiz ausgewandert.", True,
   "Italien war lange ein Auswanderungsland; viele Familien in Deutschland haben italienische Wurzeln.")
mc("Welches Wort beschreibt Menschen, die aus einem anderen Land stammen und neu in einer Stadt sind?", ["nuovi arrivati", "sempre presenti", "ex residenti", "vicini di banco"], 0, "nuovi arrivati = Neuankömmlinge.")
mc("Welcher Satz zeigt Offenheit?", ["Mi interessa conoscere le tradizioni dei miei compagni.", "Le tradizioni degli altri sono inutili.", "Non voglio imparare nulla.", "Parlo solo con chi è uguale a me."], 0, "interessarsi a = sich interessieren für; conoscere = kennenlernen.")
cloze("Ergänze: Nella nostra classe ci sono ragazzi di molti ___ (Länder).", [["paesi"]], "il paese → i paesi (Plural).", strict=True)
mc("Welches Fest feiert man am 2. Juni in Italien?", ["la Festa della Repubblica", "Ferragosto", "la Befana", "Carnevale"], 0, "2. Juni: Gründung der Republik 1946.")
mc("Was ist „Ferragosto“?", ["ein Feiertag am 15. August", "ein Schulfach", "ein Fußballspiel", "ein Gericht"], 0, "Ferragosto = Mariä Himmelfahrt/Sommerferien-Höhepunkt am 15. August.")
match("Ordne die Bräuche zu.", [["la Befana", "6. Januar"], ["Ferragosto", "15. August"], ["Capodanno", "1. Januar"], ["la Festa della Liberazione", "25. April"], ["Natale", "25. Dezember"]], "Feiertage und Bräuche.")
mc("Welche Speise isst man in Italien oft zu Silvester (Capodanno) für Glück?", ["lenticchie (Linsen)", "Weihnachtsgans", "Schokoladenhasen", "Sauerkraut"], 0, "Linsen gelten als Symbol für Geld und Glück.")
tf("Zu Ostern isst man in Italien oft eine „colomba“, einen Kuchen in Taubenform.", True, "La colomba pasquale ist ein typischer Osterkuchen.")
mc("Welches ist ein Brauch am Heiligabend in Italien?", ["Man isst oft Fisch (la vigilia di Natale).", "Man isst Gans mit Klößen.", "Man tanzt Walzer.", "Man fährt Ski."], 0, "In vielen Regionen gibt es am 24. Dezember Fischgerichte.")
it("Übersetze: Frohe Weihnachten!", ["Buon Natale", "Buon Natale!", "Buon Natale a tutti"], "Auch: Auguri di buon Natale!", strict=True)
it("Übersetze: Frohe Ostern!", ["Buona Pasqua", "Buona Pasqua!"], "Buona Pasqua; la Pasqua ist weiblich.", strict=True)
it("Übersetze: Frohes neues Jahr!", ["Buon anno", "Buon anno!", "Felice anno nuovo", "Felice anno nuovo!"], "Buon anno! Oder: Buon anno nuovo!", strict=True)
MED = ("Per molti giovani lo smartphone è importante: serve per comunicare, ascoltare musica e cercare informazioni. Ma troppo tempo online può avere conseguenze: "
       "alcuni dormono poco, altri hanno meno tempo per gli amici reali. Molte scuole in Italia chiedono agli studenti di spegnere il cellulare in classe. "
       "Gli esperti consigliano di usare il telefono con equilibrio e di fare ogni giorno delle attività all'aperto.")
mc("Wofür benutzen viele Jugendliche laut Text das Smartphone?", ["zum Kommunizieren, Musikhören und Suchen", "nur zum Telefonieren", "nur für Hausaufgaben", "nur zum Fotografieren"], 0, "„per comunicare, ascoltare musica e cercare informazioni“.", text=MED)
tf("Laut Text dürfen Schülerinnen und Schüler in Italien das Handy immer in der Klasse nutzen.", False, "„Molte scuole … chiedono … di spegnere il cellulare in classe.“", text=MED)
mc("Was raten Experten laut Text?", ["das Telefon mit Maß benutzen und draußen aktiv sein", "das Telefon nie benutzen", "mehr online sein", "nachts am Handy chatten"], 0, "„con equilibrio … attività all'aperto“.", text=MED)
free("Schreibe 5 Sätze mit deiner Meinung: Sind soziale Medien eher nützlich oder gefährlich? Nenne Argumente und nutze „secondo me“, „penso che“ oder „credo che“.",
     "Secondo me i social sono utili perché permettono di restare in contatto con gli amici. Penso che siano pericolosi se si pubblicano dati personali. "
     "Credo che ognuno debba usare il telefono con attenzione. Per esempio, la sera dovremmo spegnerlo. Inoltre la scuola dovrebbe insegnare l'uso sicuro della rete.",
     ["Meinung klar genannt", "mindestens ein Argument", "congiuntivo nach penso/credo che", "ganze Sätze"])
vocab([("il cellulare", "das Handy", ["Handy", "Mobiltelefon"]), ("il messaggio", "die Nachricht", ["Nachricht", "Mitteilung"]), ("la rete", "das Netz, das Internet", ["Netz", "Internet"]),
       ("la password", "das Passwort", ["Passwort", "Kennwort"]), ("scaricare", "herunterladen", ["downloaden", "runterladen"]), ("il profilo", "das Profil", ["Profil"]),
       ("il giornalista", "der Journalist", ["Journalist", "Journalistin", "Reporter"]), ("la pubblicità", "die Werbung", ["Werbung", "Reklame"]), ("l'opinione", "die Meinung", ["Meinung", "Ansicht"]),
       ("il diritto", "das Recht", ["Recht"]), ("il dovere", "die Pflicht", ["Pflicht"]), ("la tradizione", "die Tradition", ["Tradition", "Brauch"]), ("la differenza", "der Unterschied", ["Unterschied"])],
      "Medien und Gesellschaft")

# ------------------------------------------------------------------ Kunst, Kultur, Wissenschaft (9/10)
topic("arte")
match("Ordne die Künstler ihren Werken zu.", [["Leonardo da Vinci", "Das Abendmahl"], ["Michelangelo", "Decke der Sixtinischen Kapelle"], ["Botticelli", "Die Geburt der Venus"],
                                            ["Raffaello", "Die Schule von Athen"], ["Caravaggio", "Die Berufung des Matthäus"]], "Alle fünf prägten die italienische Malerei.")
mc("In welcher Stadt hängt das Gemälde „Il Cenacolo“ (Das Abendmahl) von Leonardo?", ["Milano", "Roma", "Napoli", "Torino"], 0, "Das Wandgemälde befindet sich in Santa Maria delle Grazie in Mailand.")
mc("Wie heißt die Mona Lisa auf Italienisch auch?", ["La Gioconda", "La Primavera", "La Pietà", "La Venere"], 0, "La Gioconda hängt im Louvre in Paris.")
mc("Welche berühmte Statue schuf Michelangelo für Florenz?", ["il David", "il Discobolo", "il Pensatore", "la Venere di Milo"], 0, "Das Original steht in der Galleria dell'Accademia in Florenz.")
mc("In welcher Stadt befinden sich die Uffizien (gli Uffizi)?", ["Firenze", "Venezia", "Bologna", "Palermo"], 0, "Die Galleria degli Uffizi in Florenz zeigt Meisterwerke der Renaissance.")
mc("Was bedeutet „il Rinascimento“?", ["die Renaissance", "das Mittelalter", "die Moderne", "die Aufklärung"], 0, "rinascere = wiedergeboren werden; Renaissance ab dem 14./15. Jahrhundert.")
mc("Welche Stadt wird besonders mit der Renaissance verbunden?", ["Firenze", "Trieste", "Cagliari", "Aosta"], 0, "Florenz war ein Zentrum der italienischen Renaissance.")
mc("Welche Aufgabe hat ein Regisseur (il regista)?", ["Er leitet die Dreharbeiten eines Films.", "Er spielt die Hauptrolle.", "Er verkauft die Kinokarten.", "Er schneidet das Brot."], 0, "il regista = Regisseur; l'attore = Schauspieler.")
mc("Wie nennt man ein Musikstück, das mit Gesang im Theater aufgeführt wird?", ["l'opera lirica", "il fumetto", "il romanzo", "il telegiornale"], 0, "Die Oper wurde in Italien erfunden.")
match("Ordne die Komponisten ihren Werken zu.", [["Giuseppe Verdi", "La traviata"], ["Giacomo Puccini", "Tosca"], ["Gioachino Rossini", "Il barbiere di Siviglia"],
                                                 ["Antonio Vivaldi", "Le quattro stagioni"], ["Pietro Mascagni", "Cavalleria rusticana"]], "Italien hat eine lange Musiktradition.")
mc("Wie heißt das berühmte Opernhaus in Mailand?", ["il Teatro alla Scala", "il Teatro Massimo", "l'Arena di Verona", "la Fenice"], 0, "Die Scala eröffnete 1778.")
mc("Wo kann man im Sommer Opern unter freiem Himmel in einem römischen Amphitheater sehen?", ["all'Arena di Verona", "al Colosseo di Roma", "alla Mole Antonelliana", "al Duomo di Milano"], 0, "In der Arena di Verona gibt es jedes Jahr ein Opernfestival.")
mc("Welche Band gewann 2021 den Eurovision Song Contest für Italien?", ["Måneskin", "Pooh", "Tiromancino", "Negramaro"], 0, "Måneskin gewannen 2021 in Rotterdam mit „Zitti e buoni“.")
mc("Welcher Komponist schrieb „Die vier Jahreszeiten“?", ["Antonio Vivaldi", "Giuseppe Verdi", "Giacomo Puccini", "Claudio Monteverdi"], 0, "Vivaldi lebte in Venedig (1678–1741).")
tf("Der Film „La vita è bella“ (1997) stammt von Roberto Benigni.", True, "Benigni führte Regie, schrieb das Drehbuch und spielte die Hauptrolle.")
mc("Welches Filmfestival findet jedes Jahr in Venedig statt?", ["la Mostra del Cinema", "il Festival di Cannes", "la Berlinale", "il Festival di Sanremo"], 0, "Die Mostra internazionale d'arte cinematografica gibt es seit 1932.")
mc("Welches Musikfestival findet jedes Jahr in Sanremo statt?", ["il Festival di Sanremo", "la Mostra del Cinema", "il Palio di Siena", "Carnevale di Viareggio"], 0, "Sanremo ist ein Festival italienischer Lieder, seit 1951.")
mc("Wie heißt die berühmte Filmstadt in Rom?", ["Cinecittà", "Hollywood", "Bollywood", "Pinewood"], 0, "Cinecittà wurde 1937 gegründet.")
mc("Von wem stammt „La Divina Commedia“?", ["Dante Alighieri", "Francesco Petrarca", "Giovanni Boccaccio", "Alessandro Manzoni"], 0, "Dante schrieb sie im frühen 14. Jahrhundert.")
mc("In welche drei Teile gliedert sich die Divina Commedia?", ["Inferno, Purgatorio, Paradiso", "Giorno, Notte, Alba", "Amore, Guerra, Pace", "Aria, Acqua, Fuoco"], 0, "Hölle, Fegefeuer, Paradies.")
mc("Welcher Autor schrieb „Le avventure di Pinocchio“ (ab 1881)?", ["Carlo Collodi", "Gianni Rodari", "Umberto Eco", "Italo Calvino"], 0, "Collodi ist das Pseudonym von Carlo Lorenzini.")
mc("Was ist ein „burattino“?", ["eine Marionette", "ein Schmetterling", "ein Hund", "ein Messer"], 0, "Pinocchio ist ein burattino aus Holz.")
mc("Welches Buch von Giovanni Boccaccio enthält 100 Geschichten, die zehn junge Leute erzählen?", ["Il Decamerone", "I promessi sposi", "Il Principe", "Il nome della rosa"], 0, "Das Decameron entstand im 14. Jahrhundert.")
mc("Welcher Autor schrieb Geschichten für Kinder wie „Favole al telefono“?", ["Gianni Rodari", "Dante", "Petrarca", "Pirandello"], 0, "Rodari (1920–1980) ist einer der bekanntesten Kinderbuchautoren Italiens.")
mc("Was ist ein „fumetto“?", ["ein Comic", "ein Roman", "ein Gedicht", "ein Zeitschriftenartikel"], 0, "Italienische Comics: z. B. „Topolino“ (Micky Maus), „Tex“.")
mc("Was ist „il poeta“?", ["der Dichter", "der Maler", "der Bauer", "der Sänger"], 0, "la poesia = Gedicht; il poeta/la poetessa = Dichter/in.")
mc("Welche Aussage zu Galileo Galilei stimmt?", ["Er beobachtete mit dem Fernrohr die Monde des Jupiter.", "Er baute die erste Dampflok.", "Er entdeckte Amerika.", "Er erfand das Telefon."], 0, "Galilei (1564–1642) entdeckte vier Jupitermonde.")
mc("Wer erfand die Batterie (la pila) um 1800?", ["Alessandro Volta", "Guglielmo Marconi", "Enrico Fermi", "Antonio Meucci"], 0, "Nach Volta heißt die Einheit „Volt“.")
mc("Wer entwickelte die drahtlose Telegrafie und erhielt 1909 den Nobelpreis für Physik?", ["Guglielmo Marconi", "Alessandro Volta", "Galileo Galilei", "Marie Curie"], 0, "Marconi war ein Pionier des Radios.")
mc("Welche italienische Wissenschaftlerin erhielt 1986 den Nobelpreis für Medizin?", ["Rita Levi-Montalcini", "Maria Montessori", "Margherita Hack", "Samantha Cristoforetti"], 0, "Sie erforschte den Nervenwachstumsfaktor.")
mc("Wer ist Samantha Cristoforetti?", ["eine italienische Astronautin", "eine Sängerin", "eine Politikerin", "eine Malerin"], 0, "Sie war mehrfach auf der Internationalen Raumstation ISS.")
mc("Was ist eine „Vespa“?", ["ein italienischer Motorroller", "eine Wespe (Insekt, auf Italienisch)", "eine Pastasorte", "ein Kleidungsstück"], 0, "Die Vespa (Piaggio, 1946) ist ein Symbol italienischen Designs. Der Name bedeutet auch „Wespe“.")
mc("Wofür steht die Stadt Maranello?", ["für Ferrari", "für Armani", "für die Scala", "für den Käse Parmigiano"], 0, "Ferrari hat seinen Sitz in Maranello.")
mc("Welcher Sport ist in Italien besonders beliebt?", ["il calcio", "il baseball", "il cricket", "il football americano"], 0, "Die Serie A ist die höchste Fußballliga Italiens.")
mc("Welche Winterspiele fanden 2026 in Italien statt?", ["Mailand und Cortina d'Ampezzo", "Turin und Rom", "Venedig und Neapel", "Bozen und Bari"], 0, "Die Olympischen Winterspiele 2026 waren in Mailand und Cortina.")
mc("Wie nennt man ein Museum für moderne Kunst?", ["il museo d'arte moderna", "la biblioteca", "il negozio", "il teatro dell'opera"], 0, "arte moderna = moderne Kunst.")
cloze("Ergänze: Ieri sono andata a una ___ (Ausstellung) di fotografia.", [["mostra"]], "la mostra = Ausstellung.", strict=True)
cloze("Ergänze: Il pittore ha dipinto un ___ (Gemälde) molto bello.", [["quadro"]], "il quadro = Gemälde.", strict=True)
cloze("Ergänze: Ieri Mia e Ben ___ (andare) al concerto.", [["sono andati"]], "andare mit essere; gemischt Plural: andati.", strict=True)
cloze("Ergänze: Mi è piaciuto molto il film che ___ (vedere, io) ieri.", [["ho visto"]], "vedere → visto, mit avere.", strict=True)
cloze("Ergänze: Il romanzo ___ (essere) scritto da un autore giovane.", [["è"]], "Passiv: è scritto.", strict=True)
tf("„La Pietà“ von Michelangelo befindet sich im Petersdom in Rom.", True, "Die Pietà (1498–99) steht im Petersdom im Vatikan.")
tf("Die Mona Lisa hängt in den Uffizien in Florenz.", False, "Sie hängt im Louvre in Paris; die Uffizien besitzen andere Meisterwerke.")
mc("Welche Frage stellst du, um nach dem Lieblingsfilm zu fragen?", ["Qual è il tuo film preferito?", "Quando è il tuo film?", "Chi è il tuo film?", "Dove hai il tuo film?"], 0, "preferito = Lieblings-.")
mc("Welche Antwort zeigt eine positive Bewertung eines Films?", ["Mi è piaciuto molto, la storia era emozionante.", "Mi ha annoiato.", "Non ho capito niente.", "Non l'ho visto."], 0, "piacere im passato prossimo: mi è piaciuto.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich habe gestern einen sehr interessanten Film gesehen.", ["Ieri", "ho", "visto", "un", "film", "molto", "interessante."], "ho visto + Objekt.")
CULT = ("Ieri sono andata con la mia classe agli Uffizi, a Firenze. Il museo era molto grande e ci sono tantissimi quadri. Il mio preferito è «La nascita di Venere» di Botticelli: "
        "i colori sono delicati e la figura di Venere è molto elegante. La guida ci ha spiegato che il dipinto è del 1485 circa. Dopo la visita abbiamo mangiato un gelato in Piazza della Signoria.")
mc("Wohin ist Mia gegangen?", ["in die Uffizien in Florenz", "ins Kolosseum", "in die Scala", "in die Arena von Verona"], 0, "„agli Uffizi, a Firenze“.", text=CULT)
mc("Welches Bild gefällt Mia am besten?", ["Die Geburt der Venus", "Das Abendmahl", "Die Mona Lisa", "Der David"], 0, "„La nascita di Venere“ von Botticelli.", text=CULT)
tf("Mia isst nach dem Museumsbesuch ein Eis.", True, "„abbiamo mangiato un gelato“.", text=CULT)
free("Stelle einen Künstler, einen Film, ein Buch oder ein Musikstück vor, das dir gefällt (5 Sätze): Wer ist es? Worum geht es? Warum gefällt es dir?",
     "Il mio film preferito è «La vita è bella» di Roberto Benigni. Racconta la storia di un padre che protegge il figlio durante la guerra. "
     "Penso che sia un film commovente e molto intelligente. Mi è piaciuto molto perché mi ha fatto ridere e piangere. Consiglio a tutti di vederlo.",
     ["Vorstellung von Person oder Werk", "Inhalt kurz beschrieben", "Meinung mit Begründung", "passato prossimo oder presente richtig"])
vocab([("la galleria", "die Galerie, die Kunstgalerie", ["Galerie", "Kunstgalerie"]), ("la mostra", "die Ausstellung", ["Ausstellung"]), ("il quadro", "das Gemälde, das Bild", ["Gemälde", "Bild"]), ("la scultura", "die Skulptur", ["Skulptur", "Plastik"]),
       ("l'artista", "der Künstler, die Künstlerin", ["Künstler", "Künstlerin"]), ("il cantante", "der Sänger", ["Sänger", "Sängerin"]), ("il regista", "der Regisseur", ["Regisseur", "Regisseurin"]),
       ("l'attore", "der Schauspieler", ["Schauspieler", "Darsteller"]), ("il romanzo", "der Roman", ["Roman"]), ("lo scrittore", "der Schriftsteller", ["Schriftsteller", "Autor"]),
       ("il concerto", "das Konzert", ["Konzert"]), ("il teatro", "das Theater", ["Theater"]), ("la canzone", "das Lied", ["Lied", "Song"]), ("lo scienziato", "der Wissenschaftler", ["Wissenschaftler", "Wissenschaftlerin", "Forscher"])],
      "Kunst und Kultur")


# ---- BEGIN q_remoto
topic("q_remoto")
# passato remoto: Formen
PR = [("parlare", "io", "parlai", "-are: parlai, parlasti, parlò, parlammo, parlaste, parlarono."),
      ("parlare", "lui", "parlò", "Die 3. Person Singular der -are-Verben endet auf -ò (mit Akzent)."),
      ("finire", "io", "finii", "-ire: finii, finisti, finì, finimmo, finiste, finirono."),
      ("finire", "loro", "finirono", "3. Person Plural: -irono."),
      ("essere", "io", "fui", "essere: fui, fosti, fu, fummo, foste, furono."),
      ("essere", "loro", "furono", "essere: furono."),
      ("avere", "lui", "ebbe", "avere: ebbi, avesti, ebbe, avemmo, aveste, ebbero."),
      ("avere", "io", "ebbi", "avere: ebbi."),
      ("fare", "io", "feci", "fare: feci, facesti, fece, facemmo, faceste, fecero."),
      ("fare", "loro", "fecero", "fare: fecero."),
      ("dire", "lui", "disse", "dire: dissi, dicesti, disse, dicemmo, diceste, dissero."),
      ("dire", "loro", "dissero", "dire: dissero."),
      ("vedere", "io", "vidi", "vedere: vidi, vedesti, vide, vedemmo, vedeste, videro."),
      ("vedere", "lei", "vide", "vedere: vide."),
      ("venire", "io", "venni", "venire: venni, venisti, venne, venimmo, veniste, vennero."),
      ("venire", "lui", "venne", "venire: venne."),
      ("scrivere", "io", "scrissi", "scrivere: scrissi, scrivesti, scrisse, scrivemmo, scriveste, scrissero."),
      ("prendere", "lui", "prese", "prendere: presi, prendesti, prese, prendemmo, prendeste, presero."),
      ("leggere", "io", "lessi", "leggere: lessi, leggesti, lesse, leggemmo, leggeste, lessero."),
      ("mettere", "lui", "mise", "mettere: misi, mettesti, mise, mettemmo, metteste, misero."),
      ("nascere", "lui", "nacque", "nascere: nacqui, nascesti, nacque, nascemmo, nasceste, nacquero."),
      ("vivere", "lui", "visse", "vivere: vissi, vivesti, visse, vivemmo, viveste, vissero."),
      ("volere", "io", "volli", "volere: volli, volesti, volle, volemmo, voleste, vollero."),
      ("sapere", "lui", "seppe", "sapere: seppi, sapesti, seppe, sapemmo, sapeste, seppero."),
      ("rimanere", "io", "rimasi", "rimanere: rimasi, rimanesti, rimase, rimanemmo, rimaneste, rimasero."),
      ("chiedere", "lui", "chiese", "chiedere: chiesi, chiedesti, chiese, chiedemmo, chiedeste, chiesero."),
      ("bere", "io", "bevvi", "bere: bevvi (auch bevetti), bevesti, bevve, bevemmo, beveste, bevvero.")]
for v, p, a, e in PR[:14]:
    it(f"Bilde das passato remoto: {p} – {v}", [a], e, "Das passato remoto steht in Erzählungen über Abgeschlossenes, besonders in der Literatur.", strict=True)
for v, p, a, e in PR[14:26]:
    it(f"Bilde das passato remoto (unregelmäßig): {p} – {v}", [a], e, "Unregelmäßige Verben sind meist nur in der 1. und 3. Person Singular und der 3. Person Plural unregelmäßig.", strict=True)
mc("Welche Form ist das passato remoto von „andare“ (io)?", ["andai", "andò", "andavo", "sono andato"], 0, "andare ist regelmäßig: andai, andasti, andò, andammo, andaste, andarono.")
mc("Wo wird das passato remoto im heutigen Italienisch vor allem verwendet?", ["in Romanen, Märchen und Geschichtstexten", "in SMS-Nachrichten", "in Wegbeschreibungen", "bei Befehlen"], 0,
   "Das passato remoto gehört vor allem zur Schriftsprache (Literatur, Geschichte). Im Süden Italiens wird es auch gesprochen, im Norden meist durch das passato prossimo ersetzt.")
mc("Was drückt das passato remoto aus?", ["eine abgeschlossene Handlung, die für den Sprecher weit zurückliegt", "eine Handlung, die gerade passiert", "eine Handlung in der Zukunft", "eine Gewohnheit in der Vergangenheit"], 0,
   "Es betont das Abgeschlossene und Entfernte. Gewohnheiten und Hintergrund stehen im imperfetto.")
mc("Welcher Satz ist ein typischer Satz aus einem Roman?", ["Il conte aprì la porta e vide una donna.", "Il conte apre la porta e vede una donna.", "Il conte aprirà la porta e vedrà una donna.", "Il conte aprirebbe la porta."], 0,
   "aprì und vide sind passato remoto: Handlungsfolge in einer Erzählung.")
mc("Welche Aussage über „Dante nacque a Firenze nel 1265“ stimmt?", ["nacque ist passato remoto von nascere.", "nacque ist imperfetto.", "nacque ist congiuntivo.", "nacque ist ein Partizip."], 0,
   "nascere → nacque (3. Person Singular, passato remoto).")
mc("Welches Wort passt zum passato remoto: „Nel 1861 l'Italia ___ unita.“", ["fu", "era stata", "è", "sarebbe"], 0, "Historische Fakten, die abgeschlossen sind, stehen im passato remoto: fu.")
mc("Wie lautet der Infinitiv zu „fecero“?", ["fare", "fecere", "ficare", "fermare"], 0, "fecero = 3. Person Plural passato remoto von fare.")
mc("Wie lautet der Infinitiv zu „vennero“?", ["venire", "vendere", "vedere", "vincere"], 0, "vennero = 3. Person Plural von venire. Verwechsle es nicht mit vendere (verkaufen).")
mc("Wie lautet der Infinitiv zu „seppe“?", ["sapere", "sedere", "seppellire", "stare"], 0, "seppe = 3. Person Singular passato remoto von sapere.")
mc("Welche Reihe der passato-remoto-Formen von „dire“ ist falsch?", ["io dissi, tu dicesti, lei dicette", "io dissi, tu dicesti, lei disse", "io feci, tu facesti, lei fece", "io fui, tu fosti, lei fu"], 0,
   "Die 3. Person Singular von dire heißt disse, nicht „dicette“.")
mc("Welche Endung hat die 2. Person Singular im passato remoto regelmäßiger Verben?", ["-sti", "-ste", "-sse", "-ti"], 0, "tu parlasti, credesti, finisti: immer -sti.")
cloze("Ergänze (passato remoto): Quando Mia ___ (arrivare), la festa era già finita.", [["arrivò"]], "arrivare → arrivò (3. Person Singular).", strict=True)
cloze("Ergänze (passato remoto): I Romani ___ (costruire) strade in tutta l'Europa.", [["costruirono"]], "costruire → costruirono.", strict=True)
cloze("Ergänze (passato remoto): Garibaldi ___ (sbarcare) in Sicilia nel 1860.", [["sbarcò"]], "sbarcare → sbarcò; die Landung der „Mille“ bei Marsala 1860.", strict=True)
cloze("Ergänze (passato remoto): Noi ___ (rimanere) a casa tutta la sera.", [["rimanemmo"]], "rimanere: noi rimanemmo (regelmäßige Form in der 1. Person Plural).", strict=True)
cloze("Ergänze (passato remoto): Voi ___ (essere) molto gentili con noi.", [["foste"]], "essere: voi foste.", strict=True)
cloze("Ergänze (passato remoto): Lorenzo ___ (volere) subito partire.", [["volle"]], "volere → volle.", strict=True)
# trapassato remoto
mc("Wie bildet man das trapassato remoto?", ["passato remoto von avere/essere + Partizip", "imperfetto von avere/essere + Partizip", "presente von avere/essere + Partizip", "condizionale von avere/essere + Partizip"], 0,
   "Beispiel: ebbi mangiato, fui partito. Es drückt die Vorzeitigkeit zum passato remoto aus.")
mc("Welcher Satz enthält ein trapassato remoto?", ["Appena ebbe finito, uscì.", "Appena aveva finito, usciva.", "Appena finì, uscì.", "Appena avrà finito, uscirà."], 0,
   "ebbe finito = trapassato remoto (passato remoto von avere + Partizip).")
mc("Wann steht das trapassato remoto meist?", ["nach dopo che, appena, quando, sobald im Hauptsatz das passato remoto steht", "in Wünschen", "in Befehlen", "in Fragen im Präsens"], 0,
   "Es steht fast nur in Nebensätzen mit Zeitbezug, deren Hauptsatz im passato remoto steht.")
mc("Welche Form ist das trapassato remoto von „partire“ (lui)?", ["fu partito", "era partito", "sarà partito", "è partito"], 0, "essere im passato remoto (fu) + Partizip, das sich dem Subjekt anpasst.")
mc("Wie heißt das trapassato remoto von „vedere“ (io)?", ["ebbi veduto/visto", "avevo visto", "vidi", "avrei visto"], 0, "avere im passato remoto (ebbi) + Partizip: ebbi visto.")
cloze("Ergänze: Dopo che ___ (finire, lui) di mangiare, uscì. Schreib das trapassato remoto.", [["ebbe finito"]], "avere im passato remoto + Partizip: ebbe finito.", strict=True)
cloze("Ergänze: Appena ___ (arrivare, loro), cominciò a piovere. Schreib das trapassato remoto.", [["furono arrivati"]], "essere im passato remoto + Partizip: furono arrivati (Plural angepasst).", strict=True)
tf("Das trapassato remoto drückt eine Handlung aus, die VOR einer Handlung im passato remoto geschehen ist.", True, "Es ist die Vorzeitigkeit in der Vergangenheit der literarischen Zeitstufe.")
tf("Im Satz „Dopo che ebbe mangiato, andò a letto.“ ist „andò“ die frühere Handlung.", False, "Zuerst aß er (ebbe mangiato), dann ging er zu Bett (andò).")
# concordanza
mc("Welche Form ist richtig? „Penso che Lea ___ a casa.“ (jetzt)", ["sia", "fosse", "sarebbe", "è stata"], 0, "Hauptsatz im Präsens, gleichzeitig: congiuntivo presente.")
mc("Welche Form ist richtig? „Pensavo che Lea ___ a casa.“ (damals gleichzeitig)", ["fosse", "sia", "è", "sarà"], 0, "Hauptsatz in der Vergangenheit, gleichzeitig: congiuntivo imperfetto.")
mc("Welche Form ist richtig? „Credo che Jonas ___ già ___.“ (vorzeitig)", ["sia / partito", "fosse / partito", "è / partito", "sarebbe / partito"], 0, "Hauptsatz Präsens, vorzeitig: congiuntivo passato (sia partito).")
mc("Welche Form ist richtig? „Credevo che Jonas ___ già ___.“ (vorzeitig)", ["fosse / partito", "sia / partito", "era / partito", "sarebbe / partito"], 0, "Hauptsatz Vergangenheit, vorzeitig: congiuntivo trapassato (fosse partito).")
mc("Welche Form ist richtig? „Ha detto che ___ il giorno dopo.“ (Nachzeitigkeit)", ["sarebbe venuto", "è venuto", "sia venuto", "venisse"], 0,
   "Nach einem Hauptsatz in der Vergangenheit steht für Nachzeitigkeit das condizionale passato: sarebbe venuto.")
mc("Welcher Satz zeigt die richtige Zeitenfolge nach einem Hauptsatz in der Vergangenheit?", ["Sperava che il treno arrivasse in orario.", "Sperava che il treno arrivi in orario.", "Spera che il treno arrivasse in orario.", "Sperò che il treno arriva in orario."], 0,
   "Hauptsatz in der Vergangenheit + congiuntivo imperfetto.")
mc("Welcher Satz mit „se“ ist richtig gebildet?", ["Se avessi tempo, verrei.", "Se avrei tempo, verrei.", "Se ho avuto tempo, verrei.", "Se avessi avuto tempo, vengo."], 0, "Periodo ipotetico der Möglichkeit: se + congiuntivo imperfetto, condizionale presente.")
mc("Wie wird „Er sagte, er werde bald kommen“ in der indirekten Rede der Vergangenheit ausgedrückt?", ["Disse che sarebbe venuto presto.", "Disse che verrà presto.", "Disse che viene presto.", "Disse che sia venuto presto."], 0, "Nachzeitigkeit in der Vergangenheit: condizionale passato (sarebbe venuto).")
mc("Wie wird „Er sagte, er habe schon gegessen“ ausgedrückt?", ["Disse che aveva già mangiato.", "Disse che ha già mangiato.", "Disse che avrebbe già mangiato.", "Disse che mangiò già."], 0, "Vorzeitigkeit in der Vergangenheit: trapassato prossimo (aveva mangiato).")
cloze("Ergänze: Dubitavo che Ben ___ (dire) la verità.", [["dicesse"]], "Vergangenheit + gleichzeitig: congiuntivo imperfetto von dire: dicesse.", strict=True)
cloze("Ergänze: Mia pensa che Ben e Lea ___ (partire) già. Schreib das congiuntivo passato.", [["siano già partiti", "siano partiti"]], "Vorzeitigkeit nach penso che: congiuntivo passato = siano partiti.", strict=True)
order("Ordne den Satz: Er dachte, dass sie schon abgereist seien.", ["Pensava", "che", "fossero", "già", "partiti."], "Hauptsatz Vergangenheit, Vorzeitigkeit: congiuntivo trapassato (fossero partiti).")
order("Ordne den Satz: Sobald er gegangen war, begann sie zu arbeiten.", ["Appena", "fu", "uscito,", "lei", "cominciò", "a", "lavorare."], "Appena + trapassato remoto, Hauptsatz im passato remoto.")
match("Ordne die Zeitverhältnisse den Formen zu (Hauptsatz: „Pensavo che …“).",
      [["gleichzeitig", "fosse a casa"], ["vorzeitig", "fosse stato a casa"], ["nachzeitig (Möglichkeit)", "sarebbe stato a casa"]],
      "Nach einem Vergangenheitstempus im Hauptsatz: congiuntivo imperfetto (gleichzeitig), congiuntivo trapassato (vorzeitig).")
match("Ordne den Infinitiv der Form des passato remoto zu.",
      [["leggere", "lesse"], ["mettere", "mise"], ["chiedere", "chiese"], ["vivere", "visse"], ["rispondere", "rispose"]],
      "Viele Verben auf -ere sind in der 1. und 3. Person Singular unregelmäßig und tragen -s-: lesse, mise, chiese, visse, rispose.")
match("Ordne die Personen den Formen von „essere“ im passato remoto zu.",
      [["io", "fui"], ["tu", "fosti"], ["lui/lei", "fu"], ["noi", "fummo"], ["loro", "furono"]], "essere: fui, fosti, fu, fummo, foste, furono.")
tf("„Mussolini fu capo del governo“ ist ein Satz im passato remoto.", True, "fu = passato remoto von essere.")
tf("Das passato remoto wird mit essere/avere + Partizip gebildet.", False, "Das ist das passato prossimo. Das passato remoto ist eine einfache Form mit eigenen Endungen.")
free("Schreibe eine kurze Erzählung (5 bis 6 Sätze) im passato remoto über eine historische Person oder eine erfundene Märchenfigur.",
     "Il re Carlo nacque in un piccolo castello. Da giovane viaggiò in molti paesi e imparò molte lingue. Un giorno incontrò una donna saggia, che gli diede un consiglio. "
     "Dopo che ebbe ascoltato le sue parole, tornò a casa e governò con giustizia. Il popolo lo amò per molti anni.",
     ["passato remoto korrekt gebildet", "mindestens ein trapassato remoto", "zusammenhängende Erzählung", "unregelmäßige Formen richtig"])
PRT = ("Il giovane Pietro lasciò il paese una mattina d'inverno. Camminò per molte ore e, quando giunse alla città, era stanco. "
       "Appena ebbe trovato una locanda, si addormentò. Il giorno dopo vide per la prima volta il mare.")
mc("Wann verließ Pietro das Dorf?", ["an einem Wintermorgen", "an einem Sommerabend", "mitten in der Nacht", "an einem Frühlingsnachmittag"], 0, "„una mattina d'inverno“.", text=PRT)
mc("Was tat Pietro, nachdem er eine Herberge gefunden hatte?", ["Er schlief ein.", "Er ging ans Meer.", "Er schrieb einen Brief.", "Er aß ein Eis."], 0, "„si addormentò“.", text=PRT)
mc("Welche Zeitform ist „ebbe trovato“?", ["trapassato remoto", "passato remoto", "trapassato prossimo", "congiuntivo passato"], 0, "avere im passato remoto + Partizip.", text=PRT)
tf("Pietro sah am nächsten Tag zum ersten Mal das Meer.", True, "„Il giorno dopo vide per la prima volta il mare.“", text=PRT)
# ---- END q_remoto

# ---- BEGIN q_irreale
topic("q_irreale")
CI = [("io", "parlare", "parlassi", "-are: parlassi, parlassi, parlasse, parlassimo, parlaste, parlassero."),
      ("lui", "credere", "credesse", "-ere: credessi, credessi, credesse, credessimo, credeste, credessero."),
      ("noi", "finire", "finissimo", "-ire: finissi, finissi, finisse, finissimo, finiste, finissero."),
      ("loro", "partire", "partissero", "-ire: partissero."),
      ("io", "essere", "fossi", "essere: fossi, fossi, fosse, fossimo, foste, fossero."),
      ("lui", "essere", "fosse", "essere: fosse."),
      ("tu", "avere", "avessi", "avere ist regelmäßig: avessi, avessi, avesse, avessimo, aveste, avessero."),
      ("io", "fare", "facessi", "fare → fac-: facessi, facessi, facesse, facessimo, faceste, facessero."),
      ("lui", "dire", "dicesse", "dire → dic-: dicessi, dicessi, dicesse, dicessimo, diceste, dicessero."),
      ("loro", "bere", "bevessero", "bere → bev-: bevessi … bevessero."),
      ("io", "dare", "dessi", "dare: dessi, dessi, desse, dessimo, deste, dessero."),
      ("lui", "stare", "stesse", "stare: stessi, stessi, stesse, stessimo, steste, stessero."),
      ("voi", "tradurre", "traduceste", "tradurre → traduc-: traducessi … traduceste, traducessero."),
      ("noi", "andare", "andassimo", "andare ist regelmäßig: andassi … andassimo."),
      ("lei", "uscire", "uscisse", "uscire: uscissi, uscissi, uscisse …")]
for p, v, a, e in CI:
    it(f"Bilde das congiuntivo imperfetto: che {p} – {v}", [a], e, "Stamm des Imperfekts + -ssi, -ssi, -sse, -ssimo, -ste, -ssero.", strict=True)
CT = [("io", "mangiare", "avessi mangiato"), ("lui", "partire", "fosse partito"), ("noi", "vedere", "avessimo visto"), ("loro", "arrivare", "fossero arrivati"),
      ("tu", "fare", "avessi fatto"), ("lei", "venire", "fosse venuta")]
for p, v, a in CT:
    it(f"Bilde das congiuntivo trapassato: che {p} – {v}", [a], "Congiuntivo imperfetto von avere/essere + Partizip. Bei essere passt sich das Partizip an das Subjekt an.", "avere oder essere im congiuntivo imperfetto + Partizip.", strict=True)
mc("Welcher Satz drückt eine unwahrscheinliche Bedingung in der Gegenwart aus?", ["Se vincessi alla lotteria, comprerei una casa.", "Se vinco alla lotteria, compro una casa.", "Se avessi vinto alla lotteria, avrei comprato una casa.", "Se vincerò alla lotteria, comprerò una casa."], 0,
   "Der irreale Fall der Gegenwart: se + congiuntivo imperfetto, Hauptsatz im condizionale presente.")
mc("Welcher Satz drückt eine nicht erfüllte Bedingung in der Vergangenheit aus?", ["Se avessi studiato di più, avrei passato l'esame.", "Se studiassi di più, passerei l'esame.", "Se studio di più, passo l'esame.", "Se studierò di più, passerò l'esame."], 0,
   "Der irreale Fall der Vergangenheit: se + congiuntivo trapassato, Hauptsatz im condizionale passato.")
mc("Welche Form ergänzt? „Se io ___ più tempo, leggerei di più.“", ["avessi", "avrei", "ho", "avrò"], 0, "Nach se steht im irrealen Satz niemals das condizionale, sondern das congiuntivo imperfetto: avessi.")
mc("Welche Form ergänzt? „Se Mia ___ più studiato, avrebbe preso un voto migliore.“", ["avesse", "avrebbe", "aveva", "ha"], 0, "congiuntivo trapassato: avesse studiato.")
mc("Welcher Satz ist falsch?", ["Se avrei tempo, verrei.", "Se avessi tempo, verrei.", "Se avessi avuto tempo, sarei venuto.", "Se ho tempo, vengo."], 0,
   "Nach se darf im Bedingungssatz kein condizionale stehen. Richtig: Se avessi tempo, verrei.")
mc("Welche Konstruktion ist ein Satz der Möglichkeit (Typ 1)?", ["Se piove, restiamo a casa.", "Se piovesse, resteremmo a casa.", "Se fosse piovuto, saremmo rimasti a casa.", "Se piovesse, rimarremmo a casa."], 0,
   "Reale Bedingung: se + Indikativ Präsens, Hauptsatz im Präsens oder Futur.")
mc("Welche Antwort passt zum Ratschlag „Se fossi in te, ___ “?", ["parlerei con lui", "parlo con lui", "ho parlato con lui", "parlavo con lui"], 0, "Se fossi in te + condizionale presente: Ratschlag.")
mc("Welche Form passt? „Vorrei che tu ___ subito.“", ["venissi", "vieni", "venga", "verrai"], 0, "Nach dem condizionale im Hauptsatz (vorrei che) steht das congiuntivo imperfetto.")
mc("Welcher Satz bedeutet „Er tut so, als ob er alles wüsste“?", ["Fa come se sapesse tutto.", "Fa come se sa tutto.", "Fa come se saprebbe tutto.", "Fa come se saprà tutto."], 0, "come se verlangt das congiuntivo imperfetto (Gleichzeitigkeit) oder trapassato.")
mc("Welcher Satz bedeutet „Er sah aus, als wäre er krank gewesen“?", ["Sembrava che fosse stato malato.", "Sembrava che è stato malato.", "Sembra che sia malato.", "Sembrava che sarebbe malato."], 0,
   "Vorzeitigkeit nach einem Vergangenheitstempus: congiuntivo trapassato (fosse stato).")
mc("Wie drückt man den Wunsch „Wenn ich doch mehr Zeit hätte!“ aus?", ["Magari avessi più tempo!", "Magari ho più tempo!", "Magari avrò più tempo!", "Magari avrei più tempo!"], 0, "Magari + congiuntivo imperfetto drückt einen (kaum erfüllbaren) Wunsch aus.")
mc("Welcher Satz drückt ein Bedauern über die Vergangenheit aus?", ["Magari fossi venuto!", "Magari vengo!", "Magari verrò!", "Magari venissi sempre!"], 0, "Magari + congiuntivo trapassato: „Wäre ich doch gekommen!“")
mc("Welche Form passt? „Speravo che tu ___ presto.“", ["tornassi", "torni", "tornerai", "sia tornato"], 0, "Hauptsatz in der Vergangenheit, Gleichzeitigkeit oder Nachzeitigkeit: congiuntivo imperfetto.")
mc("Welche Form passt? „Non pensavo che lui ___ già ___.“ (partire)", ["fosse / partito", "sia / partito", "è / partito", "sarebbe / partito"], 0, "Vorzeitigkeit in der Vergangenheit: congiuntivo trapassato.")
mc("Welche Konjunktion verlangt das congiuntivo imperfetto in „___ fosse tardi, siamo usciti“?", ["Sebbene", "Perché (weil)", "Dopo che", "Mentre"], 0, "sebbene (obwohl) verlangt immer das congiuntivo; nach dem passato prossimo im Hauptsatz kann es imperfetto sein.")
mc("Welcher Satz ist ein Mischtyp (Bedingung in der Vergangenheit, Folge in der Gegenwart)?", ["Se avessi studiato medicina, ora sarei dottore.", "Se studiassi medicina, sarei dottore.", "Se studio medicina, sarò dottore.", "Se avessi studiato medicina, avrei studiato."], 0,
   "Gemischter Typ: congiuntivo trapassato (Vergangenheit) + condizionale presente (Folge im Jetzt).")
mc("Welche Aussage über „se“-Sätze ist richtig?", ["Nach „se“ steht im irrealen Satz das congiuntivo, nie das condizionale.", "Nach „se“ steht immer das Futur.", "Nach „se“ steht immer das passato remoto.", "Nach „se“ steht im Italienischen immer das condizionale."], 0, "Das ist die Hauptregel: se + congiuntivo imperfetto/trapassato.")
cloze("Ergänze: Se Ben ___ (avere) più soldi, viaggerebbe in tutto il mondo.", [["avesse"]], "Irrealer Satz der Gegenwart: se + congiuntivo imperfetto.", strict=True)
cloze("Ergänze: Se noi ___ (partire) prima, saremmo arrivati in tempo.", [["fossimo partiti"]], "Irrealer Satz der Vergangenheit: se + congiuntivo trapassato: fossimo partiti.", strict=True)
cloze("Ergänze: Se Lea ___ (sapere) la verità, sarebbe molto arrabbiata.", [["sapesse"]], "se + congiuntivo imperfetto von sapere: sapesse.", strict=True)
cloze("Ergänze: Se io ___ (essere) te, direi tutto ai genitori.", [["fossi"]], "Se io fossi te … (Ratschlag, irreal).", strict=True)
cloze("Ergänze: Se tu mi ___ (chiamare), sarei venuto subito.", [["avessi chiamato"]], "congiuntivo trapassato von chiamare.", strict=True)
cloze("Ergänze: Se ___ (fare) bel tempo, andremmo al mare. (Gegenwart, unwahrscheinlich)", [["facesse"]], "se + congiuntivo imperfetto von fare: facesse.", strict=True)
cloze("Ergänze: Se Mia non ___ (perdere) il treno, sarebbe arrivata puntuale.", [["avesse perso", "avesse perduto"]], "perdere hat zwei Partizipien: perso und perduto.", strict=True)
cloze("Ergänze das condizionale: Se avessi tempo, ___ (leggere) un romanzo.", [["leggerei"]], "Hauptsatz im condizionale presente: leggerei.", strict=True)
cloze("Ergänze das condizionale passato: Se avessi saputo, ___ (restare, io) a casa.", [["sarei rimasto", "sarei rimasta"]], "condizionale passato: sarei rimasto/rimasta.", strict=True)
cloze("Ergänze: Vorrei che voi ___ (capire) il problema.", [["capiste"]], "congiuntivo imperfetto von capire: capissi, capissi, capisse, capissimo, capiste, capissero.", strict=True)
cloze("Ergänze: Mi sembrava che ___ (nevicare). (gleichzeitig)", [["nevicasse"]], "congiuntivo imperfetto von nevicare.", strict=True)
cloze("Ergänze: Penso che, se Jonas ___ (dire) la verità, tutto sarebbe diverso.", [["dicesse"]], "se + congiuntivo imperfetto von dire.", strict=True)
tf("Im Satz „Se avrei tempo, verrei“ ist die Zeitenfolge richtig.", False, "Nach se steht nicht das condizionale. Richtig: Se avessi tempo, verrei.")
tf("„Come se“ verlangt im Italienischen das congiuntivo.", True, "Fa come se non capisse = Er tut so, als ob er nicht verstünde.")
tf("„Se fossi in te“ bedeutet „Wenn ich du wäre“.", True, "Typische Ratschlagsformel.")
tf("Das congiuntivo trapassato wird mit dem Indikativ Imperfekt von avere/essere gebildet.", False, "Es wird mit dem congiuntivo imperfetto von avere/essere + Partizip gebildet: avessi mangiato.")
order("Bringe in die richtige Reihenfolge: Wenn ich mehr Zeit hätte, würde ich mehr lesen.", ["Se", "avessi", "più", "tempo,", "leggerei", "di", "più."], "se + congiuntivo imperfetto, condizionale presente.")
order("Bringe in die richtige Reihenfolge: Hätte ich es gewusst, wäre ich gekommen.", ["Se", "l'avessi", "saputo,", "sarei", "venuto."], "se + congiuntivo trapassato, condizionale passato.")
order("Bringe in die richtige Reihenfolge: Ich wünschte, du würdest bleiben.", ["Vorrei", "che", "tu", "restassi."], "vorrei che + congiuntivo imperfetto.")
match("Ordne die Formen den Typen zu.", [["Se piove, resto a casa.", "reale Bedingung"], ["Se piovesse, resterei a casa.", "unwahrscheinliche Bedingung in der Gegenwart"],
                                         ["Se fosse piovuto, sarei rimasto a casa.", "nicht erfüllte Bedingung in der Vergangenheit"]], "Drei Typen: Indikativ, congiuntivo imperfetto + condizionale presente, congiuntivo trapassato + condizionale passato.")
match("Ordne den Infinitiv der Form des congiuntivo imperfetto zu.", [["essere", "fosse"], ["fare", "facesse"], ["dire", "dicesse"], ["bere", "bevesse"], ["dare", "desse"]],
      "Unregelmäßig sind besonders essere, dare, stare; fare, dire, bere und tradurre nehmen den alten Stamm fac-, dic-, bev-.")
match("Ordne den Wunsch dem Satz zu.", [["Wunsch (Gegenwart, kaum erfüllbar)", "Magari fossi più alto!"], ["Bedauern (Vergangenheit)", "Magari fossi rimasto!"], ["Ratschlag", "Se fossi in te, aspetterei."], ["höfliche Bitte", "Vorrei che tu mi aiutassi."]],
      "Magari + congiuntivo, Se fossi in te + condizionale und Vorrei che + congiuntivo imperfetto: vier typische Verwendungen.")
tf("„Sembra che Lea sia stanca.“ und „Sembrava che Lea fosse stanca.“ unterscheiden sich in der Zeitstufe des Hauptsatzes.", True, "Präsens → congiuntivo presente, Vergangenheit → congiuntivo imperfetto.")
mc("Welches Verb steht im congiuntivo trapassato?", ["Pensavo che fossero già usciti.", "Pensavo che sarebbero usciti.", "Penso che siano usciti.", "Pensavo che uscivano."], 0, "fossero usciti = congiuntivo trapassato.")
mc("Welcher Satz mit „sebbene“ ist korrekt?", ["Sebbene fosse stanco, ha continuato a lavorare.", "Sebbene era stanco, ha continuato a lavorare.", "Sebbene sarebbe stanco, ha continuato a lavorare.", "Sebbene sarà stanco, ha continuato a lavorare."], 0, "sebbene + congiuntivo.")
free("Schreibe 5 Sätze: Was würdest du tun, wenn du ein Jahr lang im Ausland leben könntest? Nutze se + congiuntivo imperfetto und das condizionale.",
     "Se potessi vivere un anno in Italia, andrei a Torino. Se abitassi lì, frequenterei una scuola italiana e imparerei meglio la lingua. "
     "Se avessi tempo libero, visiterei i musei. Se fossi in Italia d'estate, farei il bagno nel mare ogni giorno. Sarei molto contento se i miei amici venissero a trovarmi.",
     ["se + congiuntivo imperfetto korrekt", "condizionale presente im Hauptsatz", "mindestens 4 Bedingungssätze", "verständlich und zusammenhängend"])
free("Beschreibe in 4 bis 5 Sätzen, was du in der Schulzeit anders gemacht hättest (Typ 3).",
     "Se avessi studiato di più in prima media, avrei avuto voti migliori. Se avessi iniziato prima a imparare l'italiano, adesso parlerei meglio. "
     "Se fossi andato più spesso in biblioteca, avrei letto più libri. Se avessi chiesto aiuto, non avrei avuto tanti problemi.",
     ["congiuntivo trapassato korrekt", "condizionale passato im Hauptsatz", "mindestens 3 Sätze", "Formen von avere/essere passend"])
# ---- END q_irreale


# ---- BEGIN q_sintassi
topic("q_sintassi")
mc("Was drückt das gerundio in „Camminando, ascolto la musica“ aus?", ["Gleichzeitigkeit", "Vorzeitigkeit", "Nachzeitigkeit", "einen Wunsch"], 0, "Das gerundio presente beschreibt eine Handlung, die gleichzeitig zur Haupthandlung geschieht.")
mc("Welcher Satz bedeutet „Weil ich krank war, blieb ich zu Hause“?", ["Essendo malato, sono rimasto a casa.", "Essere malato, sono rimasto a casa.", "Malato essendo, rimasto a casa.", "Sono stato malato, rimasto a casa."], 0, "Das gerundio kann einen Grund ausdrücken (kausal): Essendo malato = Poiché ero malato.")
mc("Wie bildet man das gerundio passato?", ["avendo/essendo + Partizip", "avere/essere + gerundio", "stando + Partizip", "ando/endo + Partizip"], 0, "Avendo finito il lavoro, Mia è uscita. Essendo arrivati tardi, …")
mc("Welcher Satz verwendet das gerundio richtig als Bedingung?", ["Studiando di più, potresti migliorare.", "Studiare di più, potresti migliorare.", "Studiato di più, potresti migliorare.", "Studi di più, potresti migliorare."], 0, "Studiando di più = Se studiassi di più.")
mc("Was ist die Bedeutung von „Avendo finito i compiti, Jonas è uscito“?", ["Nachdem Jonas die Hausaufgaben beendet hatte, ging er hinaus.", "Weil Jonas hinausging, beendete er die Hausaufgaben.", "Während Jonas die Hausaufgaben machte, ging er hinaus.", "Obwohl Jonas die Hausaufgaben beendet hatte, ging er hinaus."], 0, "gerundio passato: Vorzeitigkeit.")
mc("Welcher Satz verwendet das Partizip als Verkürzung eines Nebensatzes?", ["Finito il film, siamo usciti.", "Finendo il film, siamo usciti.", "Finire il film, siamo usciti.", "Finiscono il film, siamo usciti."], 0, "Partizipialkonstruktion: Finito il film = Dopo che il film era finito.")
mc("Welche Form passt? „___ la lettera, Lea la spedì.“ (nachdem sie geschrieben hatte)", ["Scritta", "Scrivendo", "Scrivere", "Scrisse"], 0, "Das Partizip stimmt mit dem Bezugswort (la lettera) überein: scritta.")
mc("Welche Infinitivkonstruktion drückt Vorzeitigkeit aus?", ["Dopo aver mangiato, sono uscito.", "Prima di mangiare, sono uscito.", "Per mangiare, sono uscito.", "Senza mangiare, sono uscito."], 0, "dopo + infinito passato (aver mangiato / essere partito).")
mc("Was bedeutet „Prima di uscire, spegni la luce“?", ["Bevor du hinausgehst, mach das Licht aus.", "Nachdem du hinausgegangen bist, mach das Licht aus.", "Weil du hinausgehst, mach das Licht aus.", "Wenn du das Licht ausmachst, gehst du hinaus."], 0, "prima di + Infinitiv, wenn beide Handlungen dasselbe Subjekt haben.")
mc("Welche Form ist richtig? „Prima che tu ___, ti chiamo.“", ["parta", "parti", "partirai", "partissi"], 0, "prima che (+ anderes Subjekt) verlangt immer das congiuntivo.")
mc("Welcher Satz mit „senza“ ist richtig?", ["Sono uscito senza salutare.", "Sono uscito senza che salutare.", "Sono uscito senza salutando.", "Sono uscito senza ho salutato."], 0, "senza + Infinitiv bei gleichem Subjekt; bei verschiedenen Subjekten senza che + congiuntivo.")
mc("Welcher Relativsatz ist richtig? „La ragazza ___ parlo è italiana.“", ["con cui", "che", "il quale", "cui con"], 0, "Nach einer Präposition steht cui (oder il quale mit Artikel): la ragazza con cui parlo.")
mc("Welches Relativpronomen drückt Besitz aus („dessen/deren“)?", ["il cui", "che", "quale", "dove"], 0, "Il ragazzo il cui padre è medico = der Junge, dessen Vater Arzt ist. Der Artikel richtet sich nach dem Besitztum (padre).")
mc("Welcher Satz mit „cui“ ist richtig?", ["L'autrice, la cui opera ho letto, vive a Roma.", "L'autrice, che opera ho letto, vive a Roma.", "L'autrice, cui la opera ho letto, vive a Roma.", "L'autrice, dove opera ho letto, vive a Roma."], 0, "la cui opera: der Artikel richtet sich nach dem Besitztum (l'opera → la).")
mc("Welches Pronomen steht für „das, was“?", ["quello che / ciò che", "chi", "cui", "dove"], 0, "Ciò che dici è vero = Das, was du sagst, ist wahr.")
mc("Welche Bedeutung hat „chi“ in „Chi studia, impara“?", ["Wer", "Welcher", "Dessen", "Wo"], 0, "chi = wer / derjenige, der (ohne Bezugswort).")
mc("Welche Form passt? „Il libro ___ ti ho parlato è bellissimo.“", ["di cui", "che", "quale", "dove"], 0, "parlare di qualcosa → di cui.")
mc("Welche Form passt? „La città ___ sono nato è piccola.“", ["in cui", "che", "il cui", "chi"], 0, "nascere in: la città in cui sono nato.")
mc("Welcher Satz steht im Passiv?", ["La lettera è stata scritta da Mia.", "Mia ha scritto la lettera.", "Mia scrive una lettera.", "Mia scrisse la lettera."], 0, "essere + Partizip (+ da + Handelnder).")
mc("Welches Hilfsverb kann im Passiv des Präsens/Imperfekts ersatzweise stehen?", ["venire", "avere", "stare", "fare"], 0, "Il libro viene letto da molti = Il libro è letto da molti.")
mc("Was drückt „andare + Partizip“ oft aus?", ["Notwendigkeit („muss … werden“)", "Wunsch", "Vergangenheit", "Zufall"], 0, "Il lavoro va finito domani = Die Arbeit muss morgen beendet werden.")
mc("Wie lautet der Aktivsatz zu „La casa è stata costruita dai Romani“?", ["I Romani hanno costruito la casa.", "I Romani costruiscono la casa.", "I Romani costruirono casa.", "La casa costruì i Romani."], 0, "Passiv im passato prossimo ↔ Aktiv im passato prossimo.")
mc("Welche Konjunktion drückt einen Gegensatz („wohingegen“) aus?", ["mentre", "perché", "affinché", "quindi"], 0, "mentre kann zeitlich („während“) oder adversativ („wohingegen“) sein.")
mc("Welche Konjunktion drückt eine Folge aus?", ["perciò", "sebbene", "nonostante", "purché"], 0, "perciò, quindi, di conseguenza = deshalb.")
mc("Welche Konjunktion verlangt das congiuntivo (Bedingung)?", ["purché", "perché (weil)", "quando", "poiché"], 0, "purché (vorausgesetzt dass), benché, sebbene, nonostante (che), a meno che verlangen das congiuntivo.")
mc("Welche Konjunktion drückt einen Grund aus?", ["siccome", "benché", "affinché", "tuttavia"], 0, "siccome, poiché, dato che = weil/da.")
mc("Welcher Satz verwendet „nonostante“ richtig?", ["Nonostante piovesse, siamo usciti.", "Nonostante pioveva, siamo usciti.", "Nonostante pioverebbe, siamo usciti.", "Nonostante pioverà, siamo usciti."], 0, "nonostante (che) + congiuntivo.")
mc("Was bedeutet „tuttavia“?", ["dennoch, trotzdem", "deshalb", "außerdem", "zuerst"], 0, "tuttavia, comunque, eppure sind adversative Konnektoren.")
mc("Welcher Konnektor passt zu einem Beispiel?", ["ad esempio", "invece", "infine", "nonostante"], 0, "ad esempio / per esempio = zum Beispiel.")
mc("Welcher Konnektor leitet den Schluss eines Textes ein?", ["in conclusione", "per prima cosa", "all'inizio", "da un lato"], 0, "in conclusione, infine, per concludere = zum Schluss.")
mc("Welcher Konnektor drückt eine zusätzliche Information aus?", ["inoltre", "tuttavia", "invece", "altrimenti"], 0, "inoltre, per di più, oltre a ciò = außerdem.")
mc("Welche Aussage über „si passivante“ ist richtig?", ["In „Qui si parlano due lingue“ richtet sich das Verb nach dem Nomen.", "Das Verb steht immer im Singular.", "Es gibt kein Passiv mit si.", "Es kann nur bei essere stehen."], 0, "si + 3. Person, Verb stimmt mit dem Bezugswort überein: si parla italiano, si parlano due lingue.")
cloze("Ergänze das gerundio: ___ (leggere) il giornale, ho scoperto una notizia interessante.", [["Leggendo"]], "-ere → -endo: leggendo.", strict=True)
cloze("Ergänze das gerundio passato: ___ (finire) l'esame, Ben era felice.", [["Avendo finito"]], "avendo + Partizip.", strict=True)
cloze("Ergänze das gerundio passato: ___ (arrivare) in ritardo, Mia ha perso l'inizio del film.", [["Essendo arrivata"]], "essendo + Partizip (angepasst).", strict=True)
cloze("Ergänze das Relativpronomen: L'amico ___ ti ho presentato è di Torino.", [["che"]], "Direktes Objekt → che.", strict=True)
cloze("Ergänze das Relativpronomen: La scuola ___ studio è molto vecchia.", [["in cui", "dove"]], "Ortsangabe: in cui oder dove.", strict=True)
cloze("Ergänze das Relativpronomen: Il motivo per ___ ti scrivo è importante.", [["cui"]], "per cui = weshalb / aus dem.", strict=True)
cloze("Ergänze das Passiv: Il castello ___ (costruire) nel 1200. Nutze essere im passato prossimo, 3. Person Singular.", [["è stato costruito"]], "essere + stato + Partizip, an il castello angepasst.", strict=True)
cloze("Ergänze das Passiv: Le foto ___ (fare) da Lea. Nutze essere im passato prossimo.", [["sono state fatte"]], "Weibliches Plural-Subjekt: state fatte.", strict=True)
cloze("Ergänze mit venire: Il giornale ___ (leggere) da molte persone. Nutze venire im Präsens.", [["viene letto"]], "venire + Partizip.", strict=True)
cloze("Ergänze: ___ che piova, usciamo comunque. (obwohl)", [["Benché", "Sebbene", "Nonostante"]], "benché/sebbene/nonostante + congiuntivo.", strict=True)
cloze("Ergänze: Ti presto il libro, ___ tu me lo renda presto. (vorausgesetzt dass)", [["purché", "a patto che"]], "purché + congiuntivo.", strict=True)
cloze("Ergänze: Lea studia molto, ___ ha ottenuto un ottimo voto. (deshalb)", [["perciò", "quindi", "così"]], "perciò/quindi: Folge.", strict=True)
tf("Das gerundio kann im Italienischen auch Grund und Bedingung ausdrücken.", True, "Neben Gleichzeitigkeit auch kausal (essendo stanco) und konditional (studiando di più).")
tf("Der Artikel in „il cui“ richtet sich nach dem Bezugswort (dem Besitzer).", False, "Er richtet sich nach dem Besitztum (dem Nomen nach cui): la ragazza il cui libro, il ragazzo la cui madre.")
tf("Die Passivform „Il libro è stato letto“ verlangt das Hilfsverb essere im passato prossimo.", True, "è stato letto.")
tf("„Dopo aver mangiato“ drückt aus, dass das Essen nach der anderen Handlung geschah.", False, "Es drückt Vorzeitigkeit aus: Das Essen geschah zuerst.")
order("Bringe in die richtige Reihenfolge: Nachdem sie angekommen war, rief Lea ihre Mutter an.", ["Dopo", "essere", "arrivata,", "Lea", "ha", "chiamato", "sua", "madre."], "dopo + infinito passato.")
order("Bringe in die richtige Reihenfolge: Das Buch, dessen Autor ich kenne, ist sehr spannend.", ["Il", "libro,", "il", "cui", "autore", "conosco,", "è", "molto", "avvincente."], "il cui + Nomen: Der Artikel richtet sich nach dem Besitztum (autore → il).")
order("Bringe in die richtige Reihenfolge: Obwohl es spät war, arbeitete er weiter.", ["Benché", "fosse", "tardi,", "continuò", "a", "lavorare."], "benché + congiuntivo.")
match("Ordne den Konnektor seiner Funktion zu.", [["inoltre", "Ergänzung"], ["tuttavia", "Gegensatz"], ["perciò", "Folge"], ["siccome", "Grund"], ["ad esempio", "Beispiel"]], "Konnektoren machen aus einzelnen Sätzen einen zusammenhängenden Text.")
match("Ordne die Bedeutung dem Konnektor zu.", [["obwohl", "benché"], ["damit", "affinché"], ["bevor", "prima che"], ["ohne dass", "senza che"], ["vorausgesetzt dass", "purché"]], "Alle diese Konjunktionen verlangen das congiuntivo.")
match("Ordne Satz und Konstruktion zu.", [["Essendo stanco, è andato a letto.", "gerundio"], ["Finito il lavoro, è uscito.", "Partizip"], ["Dopo aver mangiato, è uscito.", "infinito passato"], ["La casa viene venduta.", "Passiv mit venire"]], "Vier Möglichkeiten, Nebensätze zu verkürzen oder umzuformen.")
match("Ordne die Relativpronomen zu.", [["Objekt (direkt)", "che"], ["mit Präposition", "cui"], ["Besitz", "il cui"], ["ohne Bezugswort", "chi"]], "Die vier Grundmuster der Relativsätze.")
free("Schreibe einen kurzen zusammenhängenden Text (5 bis 6 Sätze) über Vor- und Nachteile von Smartphones in der Schule. Nutze mindestens drei Konnektoren und einen Relativsatz.",
     "Gli smartphone sono molto utili a scuola, perché permettono di cercare informazioni velocemente. Inoltre, gli studenti possono usare app che aiutano a imparare le lingue. "
     "Tuttavia, il telefono può anche distrarre, e spesso gli alunni controllano i messaggi invece di ascoltare. Per questo motivo molte scuole, in cui si usano i tablet, vietano il cellulare in classe. "
     "In conclusione, credo che il telefono sia utile, purché venga usato con attenzione.",
     ["mindestens drei Konnektoren", "Relativsatz korrekt", "congiuntivo oder gerundio sinnvoll", "klare Gliederung (Einleitung, Argumente, Schluss)"])
# ---- END q_sintassi


# ---- BEGIN q_giovani
topic("q_giovani")
vocab([("il futuro", "die Zukunft", ["Zukunft"]), ("la maturità", "das Abitur (Italien)", ["Abitur", "Abschlussprüfung", "Reifeprüfung"]), ("l'università", "die Universität", ["Universität", "Uni", "Hochschule"]),
       ("la laurea", "der Hochschulabschluss", ["Hochschulabschluss", "Studienabschluss", "Abschluss", "Universitätsabschluss"]), ("la borsa di studio", "das Stipendium", ["Stipendium"]),
       ("il tirocinio", "das Praktikum", ["Praktikum"]), ("l'amicizia", "die Freundschaft", ["Freundschaft"]), ("la fiducia", "das Vertrauen", ["Vertrauen"]),
       ("il volontariato", "das Ehrenamt, die ehrenamtliche Arbeit", ["Ehrenamt", "ehrenamtliche Arbeit", "Freiwilligenarbeit"]), ("l'adolescente", "der Jugendliche, die Jugendliche", ["Jugendlicher", "Jugendliche", "Teenager"]),
       ("l'indipendenza", "die Unabhängigkeit, Selbstständigkeit", ["Unabhängigkeit", "Selbstständigkeit"]), ("la scelta", "die Wahl, die Entscheidung", ["Wahl", "Entscheidung"]),
       ("il coetaneo", "der Gleichaltrige", ["Gleichaltriger", "Gleichaltrige"]), ("il rapporto", "die Beziehung, das Verhältnis", ["Beziehung", "Verhältnis"])],
      "Jugend und Zukunft")
mc("Wie heißt die Abschlussprüfung am Ende der italienischen Oberschule?", ["l'esame di maturità", "la licenza media", "la laurea", "il concorso"], 0, "Die maturità schließt nach fünf Jahren die scuola secondaria di secondo grado ab (meist mit 18 oder 19 Jahren).")
mc("Wie lange dauert in Italien der Besuch der Oberschule (scuola secondaria di secondo grado) normalerweise?", ["fünf Jahre", "drei Jahre", "sieben Jahre", "acht Jahre"], 0, "Fünf Jahre, etwa von 14 bis 19 Jahren.")
mc("Welcher Abschluss folgt in Italien auf die „laurea triennale“?", ["la laurea magistrale", "la maturità", "la licenza media", "l'apprendistato"], 0, "Das Studium ist gestuft: laurea triennale (3 Jahre), laurea magistrale (2 Jahre).")
mc("Was ist das Programm „Erasmus“?", ["ein Austauschprogramm für Studierende in Europa", "eine italienische Partei", "ein Fußballverein", "eine Sprachprüfung"], 0, "Erasmus ermöglicht ein Auslandssemester an einer Partneruniversität.")
mc("Welcher Satz drückt einen Studienwunsch für die Zukunft aus?", ["Dopo la maturità vorrei studiare medicina.", "Ieri ho studiato medicina.", "Studiavo medicina da piccola.", "Avrei studiato medicina."], 0, "vorrei + Infinitiv: höflicher Wunsch für die Zukunft.")
mc("Welche Antwort passt auf „Che cosa farai dopo il liceo?“", ["Credo che andrò a studiare all'estero.", "Sono andata al mare.", "Ho fatto l'esame ieri.", "Studiavo molto."], 0, "Frage im Futur, Antwort im Futur (andrò).")
mc("Welche Form passt? „Se potessi, ___ un anno all'estero.“", ["passerei", "passo", "passai", "passerò"], 0, "Irreale Bedingung → condizionale presente.")
mc("Welcher Ausdruck bedeutet „volljährig werden“?", ["diventare maggiorenne", "diventare minorenne", "diventare anziano", "diventare studente"], 0, "In Italien ist man mit 18 Jahren maggiorenne.")
mc("Welches Wort passt zu „un amico su cui si può contare“?", ["fidato", "sconosciuto", "lontano", "assente"], 0, "un amico fidato = ein vertrauenswürdiger Freund.")
mc("Was bedeutet „essere al passo con i tempi“?", ["mit der Zeit gehen", "zu spät kommen", "viel Zeit haben", "die Zeit vertreiben"], 0, "Redewendung: sich auf dem neuesten Stand halten.")
mc("Welcher Ausdruck beschreibt ein wachsendes Gefühl von Unabhängigkeit?", ["sentirsi più autonomi", "sentirsi più stanchi", "sentirsi più piccoli", "sentirsi più soli"], 0, "autonomo = selbstständig.")
mc("Welcher Satz formuliert eine Meinung höflich?", ["A mio avviso, i giovani hanno più possibilità di prima.", "Tu sbagli sempre.", "Non mi importa niente.", "Zitto!"], 0, "a mio avviso, secondo me, mi sembra che … leiten Meinungen ein.")
mc("Welches Verb passt? „I giovani d'oggi ___ molte più informazioni di una volta.“", ["hanno", "avevano avuto", "avranno avuto", "avessero"], 0, "Feststellung im Präsens: avere.")
mc("Welche Aussage passt zu „una volta“ im Satz „Una volta si scriveva a mano“?", ["früher", "einmal im Jahr", "manchmal", "bald"], 0, "una volta bedeutet hier „früher“; dazu passt das imperfetto.")
mc("Welche Zeit passt für Gewohnheiten in der Vergangenheit („früher“)?", ["imperfetto", "passato remoto", "futuro", "congiuntivo presente"], 0, "I nonni vivevano in campagna e andavano a scuola a piedi.")
mc("Welches Wort bedeutet „Generation“?", ["la generazione", "la regione", "la religione", "la relazione"], 0, "Achtung auf ähnlich klingende Wörter.")
mc("Welche Aussage über das Zusammenleben der Generationen in Italien trifft häufig zu?", ["Viele junge Erwachsene wohnen lange bei den Eltern.", "Alle ziehen mit 16 Jahren aus.", "Es gibt keine Großeltern.", "Familien leben nie zusammen."], 0, "Wegen Studium, Wohnungspreisen und Arbeitsmarkt ziehen viele Italienerinnen und Italiener spät aus; das gilt als Tendenz, nicht als Regel.")
mc("Was bedeutet „il servizio civile“?", ["ein freiwilliger Dienst für die Gemeinschaft", "der Militärdienst", "die Steuererklärung", "ein Amt für Pässe"], 0, "Junge Menschen können sich für ein Jahr im sozialen oder kulturellen Bereich engagieren.")
mc("Welche Formulierung drückt ein Engagement aus?", ["Mi impegno per l'ambiente.", "Mi annoio molto.", "Mi lamento sempre.", "Mi dimentico tutto."], 0, "impegnarsi per = sich einsetzen für.")
cloze("Ergänze: Dopo la maturità mi ___ (iscrivere) all'università.", [["iscriverò"]], "Futur semplice: iscriverò.", strict=True)
cloze("Ergänze: Se avessi più tempo, ___ (fare) volontariato.", [["farei"]], "Irreal: condizionale presente von fare: farei.", strict=True)
cloze("Ergänze: Mia ha deciso di ___ (andare) a studiare in Spagna.", [["andare"]], "decidere di + Infinitiv.", strict=True)
cloze("Ergänze: Penso che i giovani ___ (essere) più indipendenti di una volta.", [["siano"]], "penso che + congiuntivo presente: siano.", strict=True)
cloze("Ergänze: Quando ___ (avere) quindici anni, Ben suonava la chitarra in una band.", [["aveva"]], "Gewohnheit/Zustand in der Vergangenheit: imperfetto.", strict=True)
cloze("Ergänze: Non so ancora che cosa ___ (fare) dopo la scuola.", [["farò"]], "Futur: farò.", strict=True)
cloze("Ergänze: È importante che i giovani ___ (potere) scegliere liberamente il proprio futuro.", [["possano"]], "è importante che + congiuntivo: possano.", strict=True)
cloze("Ergänze: I miei genitori vorrebbero che io ___ (studiare) diritto.", [["studiassi"]], "vorrebbero che + congiuntivo imperfetto.", strict=True)
cloze("Ergänze mit dem Partizip: Ho ___ (scegliere) di fare un tirocinio.", [["scelto"]], "scegliere → scelto.", strict=True)
cloze("Ergänze: Il tirocinio mi ha ___ (permettere) di conoscere il mondo del lavoro.", [["permesso"]], "permettere → permesso.", strict=True)
tf("In Italien beginnt man die Oberschule meist mit etwa 14 Jahren.", True, "Nach der scuola secondaria di primo grado (11 bis 14) beginnt die Oberschule.")
tf("„La maturità“ ist in Italien der Abschluss der Grundschule.", False, "Die maturità ist die Abschlussprüfung der Oberschule.")
tf("Mit dem Wort „coetanei“ sind die eigenen Großeltern gemeint.", False, "coetanei = Gleichaltrige.")
tf("Man verwendet das condizionale, um Zukunftswünsche höflich und vorsichtig auszudrücken.", True, "Mi piacerebbe lavorare in un museo.")
tf("„Mi impegno nel volontariato“ bedeutet „Ich engagiere mich ehrenamtlich“.", True, "impegnarsi = sich engagieren.")
order("Bringe in die richtige Reihenfolge: Nach dem Abitur möchte ich ein Jahr im Ausland verbringen.", ["Dopo", "la", "maturità", "vorrei", "passare", "un", "anno", "all'estero."], "dopo + Nomen, vorrei + Infinitiv.")
order("Bringe in die richtige Reihenfolge: Früher schrieben die Jugendlichen mehr Briefe.", ["Una", "volta", "i", "giovani", "scrivevano", "più", "lettere."], "Gewohnheit in der Vergangenheit: imperfetto.")
order("Bringe in die richtige Reihenfolge: Ich glaube, dass Freundschaft wichtiger ist als Geld.", ["Credo", "che", "l'amicizia", "sia", "più", "importante", "dei", "soldi."], "credo che + congiuntivo; più … di.")
match("Ordne die Begriffe zu.", [["il liceo", "Gymnasium"], ["la laurea", "Hochschulabschluss"], ["il tirocinio", "Praktikum"], ["la borsa di studio", "Stipendium"], ["il corso di lingua", "Sprachkurs"]], "Wichtiger Wortschatz zu Bildung und Ausbildung.")
match("Ordne die Aussagen den Bereichen zu.", [["Mi piacerebbe vivere da solo.", "Selbstständigkeit"], ["Ho molti amici fidati.", "Freundschaft"], ["Aiuto in una mensa per i poveri.", "Engagement"], ["Voglio fare l'università.", "Bildung"]], "Vier Bereiche des Themenfelds „Lebensgewohnheiten im Wandel“.")
mc("Welche Aussage trifft auf „Generazione Z“ zu?", ["Sie wuchs mit dem Internet und Smartphones auf.", "Sie wurde vor 1950 geboren.", "Sie lebte ohne Technik.", "Sie besteht aus Senioren."], 0, "Die Generation Z (etwa ab 1997) gilt als „digital native“.")
mc("Welche Meinung ist formal korrekt formuliert?", ["Secondo me, è giusto che i giovani partecipino alla vita politica.", "Secondo me, è giusto che i giovani partecipano alla vita politica.", "Secondo me è giusto che i giovani parteciperebbero.", "Secondo me è giusto che i giovani hanno partecipato."], 0, "è giusto che + congiuntivo presente: partecipino.")
mc("Welche Form passt? „Mi sembra che i miei amici ___ molto impegnati.“", ["siano", "sono stati", "saranno", "fossero stati"], 0, "mi sembra che + congiuntivo: siano.")
mc("Was kann „un anno sabbatico“ („Gap Year“) sein?", ["ein Jahr Pause zwischen Schule und Studium", "ein Jahr Ferien im Sommer", "eine Jahresprüfung", "ein Schuljahr im Ausland"], 0, "Viele Jugendliche reisen, arbeiten oder engagieren sich in diesem Jahr.")
mc("Welche Aussage über Beziehungen ist ein Argument für Toleranz?", ["Ognuno ha il diritto di essere diverso.", "Chi è diverso deve cambiare.", "Gli altri non contano.", "Solo l'opinione della maggioranza vale."], 0, "diritto = Recht; Toleranz gehört zu den Werten Europas.")
free("Schreibe 5 bis 6 Sätze: Wie stellst du dir dein Leben in zehn Jahren vor? (Beruf, Wohnort, Familie, Freizeit)",
     "Tra dieci anni vorrei lavorare come ingegnere in una grande città. Probabilmente abiterò in un appartamento con i miei amici e viaggerò spesso. "
     "Spero che il mio lavoro sia interessante e che io abbia abbastanza tempo libero. Mi piacerebbe fare volontariato nel fine settimana. Non so ancora se avrò una famiglia, ma credo che l'amicizia sarà sempre importante per me.",
     ["Futur und condizionale richtig", "congiuntivo nach spero/credo", "mindestens 4 verschiedene Bereiche", "klar gegliedert"])
free("Vergleiche in einem kurzen Text (5 bis 6 Sätze) das Leben der Jugendlichen früher und heute (Kommunikation, Freizeit, Schule).",
     "Una volta i ragazzi si incontravano in piazza e si scrivevano lettere. Oggi comunicano soprattutto con lo smartphone e le app. "
     "I nonni raccontano che giocavano spesso all'aperto, mentre oggi molti giovani passano tanto tempo davanti allo schermo. A scuola, una volta, si usavano soltanto libri e quaderni; oggi si usano anche i tablet. "
     "Secondo me, non tutto è cambiato in meglio, ma i giovani hanno più possibilità di prima.",
     ["imperfetto für früher", "presente für heute", "Vergleiche mit mentre / più di", "eigene Meinung"])
# ---- END q_giovani


# ---- BEGIN q_valori
topic("q_valori")
vocab([("i diritti umani", "die Menschenrechte", ["Menschenrechte"]), ("la libertà", "die Freiheit", ["Freiheit"]), ("l'uguaglianza", "die Gleichheit, die Gleichberechtigung", ["Gleichheit", "Gleichberechtigung"]),
       ("la solidarietà", "die Solidarität", ["Solidarität"]), ("la tolleranza", "die Toleranz", ["Toleranz"]), ("il rispetto", "der Respekt, die Achtung", ["Respekt", "Achtung"]),
       ("la democrazia", "die Demokratie", ["Demokratie"]), ("l'elezione", "die Wahl", ["Wahl", "Wahlen"]), ("il migrante", "der Migrant, die Migrantin", ["Migrant", "Migrantin"]),
       ("l'integrazione", "die Integration", ["Integration"]), ("l'accoglienza", "die Aufnahme, der Empfang", ["Aufnahme", "Empfang"]), ("la discriminazione", "die Diskriminierung", ["Diskriminierung"]),
       ("la cittadinanza", "die Staatsbürgerschaft", ["Staatsbürgerschaft", "Bürgerschaft"]), ("la pace", "der Frieden", ["Frieden"])],
      "Werte und Normen")
mc("In welchem Jahr trat die italienische Verfassung (Costituzione) in Kraft?", ["1948", "1861", "1946", "1957"], 0, "Die Verfassung der Italienischen Republik gilt seit dem 1. Januar 1948.")
mc("Was legt Artikel 1 der italienischen Verfassung fest?", ["Italien ist eine demokratische, auf die Arbeit gegründete Republik.", "Italien ist eine Monarchie.", "Italien ist ein Bundesstaat.", "Italien ist ein Einheitsstaat ohne Parlament."], 0, "„L'Italia è una Repubblica democratica, fondata sul lavoro.“")
mc("Welche Staatsform entschied sich in Italien durch das Referendum vom 2. Juni 1946?", ["die Republik", "die Monarchie", "die Diktatur", "der Bundesstaat"], 0, "Beim Referendum 1946 stimmte eine Mehrheit für die Republik. Zum ersten Mal durften auch Frauen landesweit wählen.")
mc("Wer ist in Italien das Staatsoberhaupt?", ["il Presidente della Repubblica", "il Presidente del Consiglio", "il Papa", "il sindaco di Roma"], 0, "Der Staatspräsident wird vom Parlament gewählt; der Presidente del Consiglio leitet die Regierung.")
mc("Aus welchen beiden Kammern besteht das italienische Parlament?", ["Camera dei deputati und Senato", "Bundestag und Bundesrat", "Camera dei lord und Senato", "Consiglio e Regione"], 0, "Beide Kammern haben in Italien gleiche Rechte (perfetto bicameralismo).")
mc("Was sagt Artikel 3 der Verfassung im Kern?", ["Alle Bürger haben die gleiche gesellschaftliche Würde und sind vor dem Gesetz gleich.", "Alle Bürger müssen dieselbe Religion haben.", "Nur Männer dürfen wählen.", "Gesetze gelten nur im Norden."], 0, "Der Gleichheitsgrundsatz verbietet Diskriminierung wegen Geschlecht, Herkunft, Sprache, Religion, Meinung.")
mc("Welches Wort bedeutet „Meinungsfreiheit“?", ["la libertà di opinione", "la libertà di parcheggio", "la libertà di pagamento", "la libertà di cucina"], 0, "Auch „libertà di espressione“ = Meinungsäußerungsfreiheit.")
mc("Was ist die „Dichiarazione universale dei diritti umani“?", ["die Allgemeine Erklärung der Menschenrechte von 1948", "ein Gesetz von 1990", "ein Fußballverband", "das italienische Strafgesetzbuch"], 0, "Die UN verabschiedete sie am 10. Dezember 1948.")
mc("Welcher Wert steht in „Tutti gli esseri umani nascono liberi ed eguali in dignità e diritti“?", ["die Gleichheit und Würde", "der Handel", "der Sport", "der Verkehr"], 0, "Das ist Artikel 1 der Erklärung der Menschenrechte.")
mc("Wie nennt man Menschen, die ihr Heimatland verlassen, um anderswo zu leben?", ["migranti", "turisti", "pendolari", "studenti"], 0, "migrare = wandern, auswandern/einwandern.")
mc("Welcher Begriff beschreibt den Prozess, sich in eine neue Gesellschaft einzufinden?", ["l'integrazione", "la separazione", "la partenza", "la competizione"], 0, "Integration verlangt Bemühungen von beiden Seiten: von den Zugewanderten und von der Aufnahmegesellschaft.")
mc("Welcher Satz drückt Toleranz aus?", ["Rispetto le opinioni degli altri, anche se non le condivido.", "Chi non è d'accordo con me ha torto.", "Ignoro tutti quelli che sono diversi.", "Voglio che tutti pensino come me."], 0, "Toleranz heißt, andere Meinungen auszuhalten und zu respektieren.")
mc("Welche Form passt? „Bisogna che tutti ___ i diritti degli altri.“", ["rispettino", "rispettano", "rispetteranno", "rispettassero"], 0, "bisogna che + congiuntivo presente.")
mc("Welche Form passt? „Mi auguro che la pace ___ in tutto il mondo.“", ["regni", "regna", "regnerà", "regnasse"], 0, "mi auguro che + congiuntivo presente: regni.")
mc("Welche Form passt? „Se ci fosse più solidarietà, il mondo ___ migliore.“", ["sarebbe", "è", "sarà", "fosse"], 0, "se + congiuntivo imperfetto, condizionale presente.")
mc("Welches Wort ist das Gegenteil von „inclusione“?", ["l'esclusione", "l'integrazione", "l'accoglienza", "l'unità"], 0, "includere ↔ escludere.")
mc("Welche Aussage passt zu „Italia è un Paese di emigrazione e immigrazione“?", ["Viele Italiener wanderten ins Ausland aus, heute kommen auch viele Menschen nach Italien.", "Es gab nie Auswanderung.", "Niemand zieht nach Italien.", "Italien ist unbewohnt."], 0, "Um 1900 und nach 1945 wanderten viele Italiener aus (auch nach Deutschland); seit den 1990er-Jahren ist Italien auch Einwanderungsland.")
mc("In welchem Jahr schlossen Italien und Deutschland das Anwerbeabkommen für Arbeitskräfte?", ["1955", "1861", "1990", "2002"], 0, "Das Anwerbeabkommen von 1955 brachte viele „Gastarbeiter“ aus Italien nach Deutschland.")
mc("Was bedeutet „il vicino di casa“?", ["der Nachbar", "der Hausmeister", "der Mieter", "der Gast"], 0, "Gute Nachbarschaft gehört zum Zusammenleben.")
mc("Welche Religion hat in Italien historisch die größte Zahl an Gläubigen?", ["das Christentum (katholisch)", "der Buddhismus", "der Hinduismus", "keine"], 0, "In Italien leben aber auch Protestanten, Orthodoxe, Muslime, Juden und viele Menschen ohne Konfession. Der Staat ist laut Verfassung laizistisch (Art. 7 und 8).")
mc("Was bedeutet „laico“ im Zusammenhang mit dem Staat?", ["religiös neutral, nicht an eine Kirche gebunden", "streng katholisch", "ohne Verfassung", "ohne Wahlen"], 0, "Staat und Kirche sind getrennt; alle Religionen sind vor dem Gesetz gleich.")
mc("Welcher Ausdruck beschreibt eine Gesellschaft mit vielen Kulturen?", ["una società multiculturale", "una società monoculturale", "una società antica", "una società isolata"], 0, "multi- = viele.")
mc("Welches Recht gehört zur Demokratie?", ["il diritto di voto", "il diritto di silenzio per tutti", "il divieto di parlare", "il controllo dei pensieri"], 0, "Freie und geheime Wahlen sind ein Kern der Demokratie.")
mc("Ab welchem Alter darf man in Italien bei Parlamentswahlen wählen?", ["ab 18 Jahren", "ab 14 Jahren", "ab 16 Jahren", "ab 25 Jahren"], 0, "Das aktive Wahlrecht beginnt mit 18 Jahren; seit 2021 gilt das für beide Kammern.")
cloze("Ergänze: Tutti i cittadini hanno gli stessi ___ (Rechte).", [["diritti"]], "il diritto, i diritti.", strict=True)
cloze("Ergänze: Dobbiamo ___ (rispettare) le differenze culturali.", [["rispettare"]], "dobbiamo + Infinitiv.", strict=True)
cloze("Ergänze: Voglio che tutti ___ (potere) esprimere liberamente la propria opinione.", [["possano"]], "volere che + congiuntivo: possano.", strict=True)
cloze("Ergänze: È necessario che i governi ___ (garantire) la libertà di stampa.", [["garantiscano"]], "è necessario che + congiuntivo; garantire hat -isc-: garantiscano.", strict=True)
cloze("Ergänze: Benché ___ (essere) diversi, sono diventati ottimi amici.", [["siano"]], "benché + congiuntivo: siano.", strict=True)
cloze("Ergänze: Nel 1946 le donne ___ (votare) per la prima volta a livello nazionale. Nutze das passato prossimo.", [["hanno votato"]], "votare → hanno votato.", strict=True)
cloze("Ergänze: Quando ___ (arrivare, lui) in Germania, non parlava ancora tedesco. Nutze das passato remoto.", [["arrivò"]], "arrivare → arrivò.", strict=True)
cloze("Ergänze: La Costituzione ___ (essere) approvata nel 1947. Nutze das passato prossimo.", [["è stata"]], "Passiv: è stata approvata.", strict=True)
tf("Das Wort „accoglienza“ bedeutet „Aufnahme / freundlicher Empfang“.", True, "accogliere = aufnehmen, empfangen.")
tf("Die Menschenrechte gelten laut der Erklärung der Vereinten Nationen nur für Bürger bestimmter Staaten.", False, "Sie gelten für alle Menschen, überall.")
tf("In Italien darf jeder Staatsbürger ab 18 Jahren wählen.", True, "Das Wahlrecht ist ein Grundrecht der Verfassung.")
tf("„Discriminare“ bedeutet, Menschen wegen ihrer Herkunft, ihres Geschlechts oder ihrer Religion schlechter zu behandeln.", True, "discriminare = benachteiligen.")
tf("Die italienische Verfassung stammt aus dem Jahr 1861.", False, "Sie trat 1948 in Kraft; 1861 wurde das Königreich Italien ausgerufen.")
order("Bringe in die richtige Reihenfolge: Jeder hat das Recht, seine Meinung frei zu äußern.", ["Ognuno", "ha", "il", "diritto", "di", "esprimere", "liberamente", "la", "propria", "opinione."], "diritto di + Infinitiv.")
order("Bringe in die richtige Reihenfolge: Ich finde, dass man Vielfalt als Reichtum sehen sollte.", ["Penso", "che", "si", "debba", "vedere", "la", "diversità", "come", "una", "ricchezza."], "Penso che + congiuntivo; si debba = man sollte.")
match("Ordne die deutschen Begriffe den italienischen zu.", [["die Freiheit", "la libertà"], ["die Gleichheit", "l'uguaglianza"], ["die Pflicht", "il dovere"], ["das Recht", "il diritto"], ["die Gerechtigkeit", "la giustizia"]], "Grundbegriffe der Demokratie.")
match("Ordne Institution und Aufgabe zu.", [["il Parlamento", "macht Gesetze"], ["il Governo", "führt die Gesetze aus"], ["la magistratura", "spricht Recht"], ["il Presidente della Repubblica", "ist Staatsoberhaupt"]], "Gewaltenteilung: Legislative, Exekutive, Judikative; dazu das Staatsoberhaupt.")
match("Ordne die Personengruppen ihrer Bedeutung zu.", [["l'immigrato", "wer in ein Land einwandert"], ["l'emigrato", "wer sein Land verlässt"], ["il rifugiato", "wer vor Krieg oder Verfolgung flieht"], ["il cittadino", "wer die Staatsangehörigkeit besitzt"]], "Wichtige Wörter in der Debatte um Migration.")
mc("Welche Aussage über Italien und die EU ist richtig?", ["Italien gehört zu den Gründerstaaten der Europäischen Gemeinschaft (Römische Verträge, 1957).", "Italien trat erst 2004 bei.", "Italien war nie in der EU.", "Italien gründete die EU allein."], 0, "Gründerstaaten: Belgien, Deutschland, Frankreich, Italien, Luxemburg, Niederlande.")
mc("Welches Argument spricht für Meinungsfreiheit?", ["Nur wenn man offen diskutieren darf, entsteht eine freie Gesellschaft.", "Sie schadet jeder Demokratie.", "Sie ist verboten.", "Sie betrifft nur Politiker."], 0, "Meinungsfreiheit ist die Grundlage von Pressefreiheit und politischer Teilhabe.")
free("Schreibe 5 bis 6 Sätze: Warum sind Toleranz und Respekt in der Schule wichtig? Gib mindestens ein Beispiel.",
     "In una classe ci sono ragazzi con interessi, culture e opinioni diverse. Penso che il rispetto sia importante, perché senza rispetto non si può lavorare insieme. "
     "Per esempio, se un compagno ha un'altra religione, dobbiamo accettarlo e non prenderlo in giro. La tolleranza non significa che tutti la pensino allo stesso modo, ma che ognuno possa esprimersi liberamente. "
     "Inoltre, una scuola solidale aiuta chi ha difficoltà. In conclusione, un buon clima in classe rende tutti più felici.",
     ["eigene Position klar", "mindestens ein Beispiel", "congiuntivo nach penso che / perché", "Konnektoren"])
free("Erkläre in 4 bis 5 Sätzen, was für dich Demokratie bedeutet und wie sich Jugendliche beteiligen können.",
     "Per me la democrazia significa che i cittadini possono scegliere i propri rappresentanti con elezioni libere. Ognuno ha il diritto di esprimere la propria opinione. "
     "I giovani possono partecipare nel consiglio degli studenti, nelle associazioni o nei dibattiti online. Penso che sia importante informarsi bene prima di votare. Quando si vota, si assume una responsabilità.",
     ["Begriff Demokratie erklärt", "Beteiligungsmöglichkeiten", "congiuntivo oder condizionale passend", "verständlich geschrieben"])
# ---- END q_valori


# ---- BEGIN q_europa
topic("q_europa")
mc("In welchem Jahr wurde das Königreich Italien ausgerufen?", ["1861", "1815", "1914", "1948"], 0, "Am 17. März 1861 wurde Vittorio Emanuele II. König von Italien; das war der Höhepunkt des Risorgimento.")
mc("Wie nennt man die Epoche der italienischen Einigungsbewegung im 19. Jahrhundert?", ["il Risorgimento", "il Rinascimento", "il Barocco", "il Neorealismo"], 0, "Risorgimento = „Wiedererstehen“. Wichtige Persönlichkeiten: Cavour, Garibaldi, Mazzini, Vittorio Emanuele II.")
mc("Wer führte 1860 den „Zug der Tausend“ nach Sizilien?", ["Giuseppe Garibaldi", "Camillo Cavour", "Napoleone", "Giuseppe Verdi"], 0, "Garibaldi eroberte mit rund tausend Freiwilligen Sizilien und Süditalien.")
mc("Welche Stadt wurde 1871 Hauptstadt des geeinten Italien?", ["Roma", "Torino", "Firenze", "Milano"], 0, "Turin (1861) und Florenz (1865–71) waren vorher Hauptstädte.")
mc("In welchem Jahr wurde das Deutsche Reich gegründet?", ["1871", "1861", "1848", "1914"], 0, "Auch Deutschland wurde im 19. Jahrhundert ein Nationalstaat; die Einheit Italiens (1861) und Deutschlands (1871) kamen fast gleichzeitig.")
mc("Wer war „Il Duce“ im Italien der 1920er- bis 1940er-Jahre?", ["Benito Mussolini", "Alcide De Gasperi", "Giuseppe Garibaldi", "Aldo Moro"], 0, "Mussolini regierte von 1922 bis 1943 als faschistischer Diktator.")
mc("Was feiert man in Italien am 25. April?", ["die Befreiung vom Faschismus und von der deutschen Besatzung (1945)", "die Gründung Roms", "den Tag der Arbeit", "das Ende der Monarchie"], 0, "Festa della Liberazione: Erinnerung an die Resistenza und das Kriegsende in Italien.")
mc("Was bedeutet „la Resistenza“ in der italienischen Geschichte?", ["der Widerstand gegen Faschismus und Besatzung (1943–45)", "eine Sportart", "ein Zugnetz", "ein Gesetz von 1861"], 0, "Partisanen und Zivilisten kämpften in Norditalien gegen die Besatzung.")
mc("Wer gilt als einer der „Gründerväter Europas“ aus Italien?", ["Alcide De Gasperi", "Silvio Berlusconi", "Cavour", "Mazzini"], 0, "De Gasperi, Adenauer, Schuman und Monnet prägten die Anfänge der europäischen Einigung.")
mc("Wo wurden 1957 die Verträge zur Gründung der Europäischen Wirtschaftsgemeinschaft unterzeichnet?", ["in Rom", "in Berlin", "in Paris", "in Brüssel"], 0, "Die „Römischen Verträge“ von 1957.")
mc("Seit wann gilt der Euro als Bargeld in Italien und Deutschland?", ["2002", "1957", "1990", "2010"], 0, "Am 1. Januar 2002 wurden Euro-Münzen und -Scheine eingeführt.")
mc("Wer schrieb die „Italienische Reise“ (1786–88)?", ["Johann Wolfgang von Goethe", "Thomas Mann", "Friedrich Schiller", "Heinrich Heine"], 0, "Goethe reiste nach Rom, Neapel und Sizilien. Seine Reise prägte das deutsche Italienbild.")
mc("Welche Regionen Italiens sind zweisprachig?", ["Trentino-Alto Adige/Südtirol und Valle d'Aosta", "Sicilia und Sardegna", "Lazio und Campania", "Veneto und Friuli"], 0, "In Südtirol gelten Deutsch und Italienisch, im Aostatal Italienisch und Französisch.")
mc("Welcher große Unterschied wird oft zwischen Nord- und Süditalien genannt?", ["Der Norden ist wirtschaftlich stärker entwickelt.", "Der Süden hat mehr Industrie.", "Der Norden hat kein Meer.", "Der Süden ist größer als Deutschland."], 0, "Das Wirtschaftsgefälle heißt „questione meridionale“; es hat historische Gründe (Einigung 1861, Landwirtschaft, Infrastruktur).")
mc("Wie nennt man das Wirtschaftswachstum Italiens zwischen 1950 und 1963?", ["il miracolo economico", "la crisi", "il Risorgimento", "l'autunno caldo"], 0, "In dieser Zeit entwickelte sich Italien vom Agrarland zur Industrienation (Fiat, Olivetti, Vespa).")
mc("Wofür steht „Made in Italy“?", ["für Qualität bei Mode, Design, Lebensmitteln und Maschinen", "für Billigprodukte", "für eine Reisebehörde", "für ein Bankensystem"], 0, "Das Label verbindet Handwerk, Design und Tradition.")
mc("Was sind „le piccole e medie imprese (PMI)“?", ["kleine und mittlere Unternehmen", "große Konzerne", "staatliche Schulen", "Banken"], 0, "Die italienische Wirtschaft besteht überwiegend aus Familienunternehmen und Mittelstand.")
mc("In welcher Branche arbeiten in Italien besonders viele Menschen?", ["im Dienstleistungssektor (z. B. Tourismus)", "in der Raumfahrt", "im Bergbau", "in der Ölförderung"], 0, "Tourismus ist ein wichtiger Wirtschaftszweig (Kunststädte, Küsten, Berge).")
mc("Welcher Staat ist Italiens wichtigster Handelspartner in Europa?", ["la Germania", "la Norvegia", "l'Islanda", "la Grecia"], 0, "Deutschland und Italien sind eng wirtschaftlich verflochten (Autos, Maschinen, Lebensmittel).")
mc("Welcher Physiker erhielt 1938 den Nobelpreis und leitete das erste Kernreaktor-Experiment 1942 in Chicago?", ["Enrico Fermi", "Galileo Galilei", "Guglielmo Marconi", "Alessandro Volta"], 0, "Fermi (1901–1954) emigrierte 1938 in die USA.")
mc("Welche Frau erforschte den Nervenwachstumsfaktor und erhielt 1986 den Nobelpreis für Medizin?", ["Rita Levi-Montalcini", "Maria Montessori", "Margherita Hack", "Grazia Deledda"], 0, "Sie wurde 101 Jahre alt und war Senatorin auf Lebenszeit.")
mc("Welche Astrophysikerin leitete jahrelang die Sternwarte von Triest?", ["Margherita Hack", "Rita Levi-Montalcini", "Maria Montessori", "Oriana Fallaci"], 0, "Margherita Hack (1922–2013) wurde auch durch Bücher und Fernsehauftritte bekannt.")
mc("Welche Pädagogin entwickelte eine nach ihr benannte Methode des selbstständigen Lernens?", ["Maria Montessori", "Rita Levi-Montalcini", "Margherita Hack", "Grazia Deledda"], 0, "Die Montessori-Pädagogik (ab 1907) wird bis heute weltweit angewandt.")
mc("Welche Schriftstellerin erhielt 1926 den Literaturnobelpreis?", ["Grazia Deledda", "Elsa Morante", "Natalia Ginzburg", "Elena Ferrante"], 0, "Grazia Deledda stammte aus Sardinien.")
mc("Was ist die ESA-Mission, an der Samantha Cristoforetti teilnahm?", ["Langzeitaufenthalte auf der Internationalen Raumstation", "eine Mondlandung", "ein Mars-Flug", "ein U-Boot-Projekt"], 0, "Sie war 2014/15 und 2022 auf der ISS und gehört zu den Astronautinnen der ESA.")
mc("Welche Aussage über die EU-Förderung für Süditalien stimmt?", ["Mit EU-Mitteln werden Infrastruktur, Bildung und Umweltprojekte unterstützt.", "Die EU fördert nur den Norden.", "Es gibt keine Fonds.", "Italien zahlt nichts."], 0, "Strukturfonds und der Wiederaufbaufonds sollen regionale Unterschiede verringern.")
mc("Wie heißen die italienischen Autonomieregionen mit Sonderstatut?", ["Sicilia, Sardegna, Valle d'Aosta, Trentino-Alto Adige, Friuli-Venezia Giulia", "Lazio, Umbria, Marche", "Piemonte und Liguria", "Puglia und Basilicata"], 0, "Fünf Regionen haben wegen Geschichte, Sprache oder Lage besondere Rechte.")
cloze("Ergänze (passato remoto): Nel 1861 Vittorio Emanuele II ___ (diventare) re d'Italia.", [["diventò"]], "diventare → diventò.", strict=True)
cloze("Ergänze (passato remoto): Garibaldi ___ (essere) uno dei protagonisti del Risorgimento.", [["fu"]], "essere → fu.", strict=True)
cloze("Ergänze: Dopo la guerra l'Italia ___ (diventare) una repubblica. Nutze das passato prossimo.", [["è diventata"]], "diventare mit essere: è diventata.", strict=True)
cloze("Ergänze: Il Trattato di Roma ___ (firmare) nel 1957. Nutze das Passiv im passato prossimo.", [["è stato firmato"]], "Passiv: è stato firmato.", strict=True)
cloze("Ergänze: Se non ___ (esserci) l'Unione Europea, il viaggio tra Italia e Germania sarebbe più complicato.", [["ci fosse"]], "Irreal: se + congiuntivo imperfetto: ci fosse.", strict=True)
cloze("Ergänze: Il nord Italia è ___ (più industrializzato) del sud. Schreib die Form mit dem Komparativ.", [["più industrializzato"]], "più + Adjektiv + di/del.", strict=True)
cloze("Ergänze: Credo che Goethe ___ (restare) affascinato dall'Italia.", [["sia rimasto", "sia restato"]], "Vorzeitig: congiuntivo passato: sia rimasto.", strict=True)
tf("Der Risorgimento führte 1861 zur Gründung des Königreichs Italien.", True, "1861 wurde Vittorio Emanuele II. zum ersten König von Italien proklamiert.")
tf("Italien ist seit 1861 durchgehend eine Republik.", False, "Bis 1946 war Italien ein Königreich; die Republik folgte nach dem Referendum.")
tf("Die Römischen Verträge von 1957 begründeten die Europäische Wirtschaftsgemeinschaft.", True, "Italien und Deutschland waren beide Gründerstaaten.")
tf("Südtirol gehört zu Österreich.", False, "Südtirol (Alto Adige) gehört seit 1919 zu Italien und hat eine eigene Autonomie.")
tf("Italienische Gastarbeiter kamen ab 1955 nach Deutschland.", True, "Das Anwerbeabkommen vom 20. Dezember 1955 war das erste dieser Art.")
order("Bringe in die richtige Zeitfolge (vom frühesten zum spätesten Ereignis).", ["1861: Gründung des Königreichs Italien", "1871: Rom wird Hauptstadt", "1946: Referendum für die Republik", "1957: Römische Verträge", "2002: Einführung des Euro-Bargelds"],
      "Eine kurze Zeitleiste der neueren italienischen Geschichte.")
order("Bringe in die richtige Reihenfolge: Italien und Deutschland sind wichtige Handelspartner.", ["L'Italia", "e", "la", "Germania", "sono", "importanti", "partner", "commerciali."], "Grundsatz mit Verbindung durch e.")
match("Ordne die Person ihrem Beitrag zu.", [["Alessandro Volta", "Batterie"], ["Guglielmo Marconi", "drahtlose Telegrafie"], ["Enrico Fermi", "Kernphysik"], ["Rita Levi-Montalcini", "Neurobiologie"], ["Maria Montessori", "Pädagogik"]], "Italienische Beiträge zu Wissenschaft und Technik.")
match("Ordne die Region ihrer Hauptstadt zu.", [["Piemonte", "Torino"], ["Lombardia", "Milano"], ["Sicilia", "Palermo"], ["Campania", "Napoli"], ["Toscana", "Firenze"]], "Fünf Regionen und ihre Hauptstädte (capoluoghi).")
match("Ordne das Ereignis dem Jahr zu.", [["Einigung Italiens", "1861"], ["Italienische Verfassung", "1948"], ["Römische Verträge", "1957"], ["Euro-Bargeld", "2002"]], "Zentrale Daten der italienisch-europäischen Geschichte.")
mc("Was ist ein Beispiel für eine deutsch-italienische Städtepartnerschaft-Aktivität?", ["ein Schüleraustausch zwischen Schulen", "ein Wirtschaftsboykott", "eine Grenzschließung", "ein Handelsverbot"], 0, "Städte- und Schulpartnerschaften fördern Sprachen und gegenseitiges Verständnis.")
mc("Welches Argument spricht für Mehrsprachigkeit in Europa?", ["Sie erleichtert Austausch, Arbeit und Verständnis zwischen Kulturen.", "Sie macht Kommunikation unmöglich.", "Sie wurde verboten.", "Sie ist nur für Touristen."], 0, "Das Ziel der EU: Muttersprache plus zwei weitere Sprachen.")
free("Schreibe 5 bis 6 Sätze: Was verbindet Deutschland und Italien historisch und heute? Nenne mindestens drei Beispiele.",
     "La Germania e l'Italia sono entrambe Stati fondatori della Comunità Europea. Dalla metà del Novecento molti italiani sono venuti in Germania per lavorare, e oggi milioni di tedeschi vanno in vacanza in Italia. "
     "Le due economie sono strettamente collegate, per esempio nel settore automobilistico e nella meccanica. Inoltre, molte città hanno gemellaggi e le scuole organizzano scambi. "
     "Per me questi rapporti sono importanti perché favoriscono la comprensione reciproca.",
     ["mindestens drei Beispiele", "Verbindung von Geschichte und Gegenwart", "korrekte Zeiten", "eigene Einschätzung"])
free("Stelle eine italienische Wissenschaftlerin oder einen Wissenschaftler vor (5 Sätze): Wer war die Person, was hat sie geleistet?",
     "Rita Levi-Montalcini è nata a Torino nel 1909. Ha studiato medicina e ha fatto ricerche sul sistema nervoso. Nel 1986 ha ricevuto il premio Nobel per la medicina insieme a Stanley Cohen. "
     "Era anche senatrice a vita e ha sostenuto la formazione delle ragazze in Africa. Penso che sia un esempio per molte giovani donne.",
     ["Person und Leistung beschrieben", "Vergangenheitsformen korrekt", "mindestens 4 Sätze", "persönliche Einschätzung"])
# ---- END q_europa


# ---- BEGIN q_cultura
topic("q_cultura")
mc("Welche Epoche beginnt im 15. Jahrhundert in Florenz und prägt Kunst und Denken Europas?", ["il Rinascimento", "il Medioevo", "il Barocco", "il Neorealismo"], 0, "Rinascimento = „Wiedergeburt“ der Antike: Humanismus, Perspektive, Naturstudium.")
mc("Wer malte „Das Abendmahl“ (L'Ultima Cena) in Mailand?", ["Leonardo da Vinci", "Michelangelo", "Raffaello", "Botticelli"], 0, "Das Wandgemälde (um 1495–98) befindet sich in Santa Maria delle Grazie.")
mc("Wer schuf die Fresken der Sixtinischen Kapelle (Decke, ab 1508)?", ["Michelangelo", "Leonardo", "Caravaggio", "Giotto"], 0, "Michelangelo Buonarroti war Maler, Bildhauer und Architekt.")
mc("Welches Werk stammt von Raffaello Sanzio?", ["La scuola di Atene", "La nascita di Venere", "Il David", "La Pietà"], 0, "Das Fresko in den Stanzen des Vatikans zeigt antike Philosophen.")
mc("Welches Werk malte Sandro Botticelli?", ["La primavera und La nascita di Venere", "Il Giudizio Universale", "La Cena in Emmaus", "Le Tre Grazie"], 0, "Beide Bilder hängen in den Uffizien in Florenz.")
mc("Für welchen Stil ist Caravaggio bekannt?", ["starke Hell-Dunkel-Kontraste (Barock)", "flächige Goldgründe", "abstrakte Formen", "Pointillismus"], 0, "Caravaggio (1571–1610) setzte Licht und Schatten dramatisch ein.")
mc("Welches Werk gehört zur Zeit des Futurismus (um 1909–1915)?", ["Bilder und Skulpturen von Umberto Boccioni über Bewegung", "Fresken in der Sixtinischen Kapelle", "Mosaike von Ravenna", "Fassaden des Barock"], 0, "Der Futurismus feierte Technik, Geschwindigkeit und Bewegung.")
mc("Wer ist der Autor der „Divina Commedia“?", ["Dante Alighieri", "Petrarca", "Boccaccio", "Manzoni"], 0, "Dante (1265–1321) schrieb sie in der Volkssprache; sie gilt als Grundlage des modernen Italienisch.")
mc("Aus welchen drei Teilen besteht die „Divina Commedia“?", ["Inferno, Purgatorio, Paradiso", "Amore, Morte, Vita", "Nord, Süd, Mitte", "Prima, Seconda, Terza"], 0, "Hölle, Läuterungsberg, Paradies.")
mc("Wer schrieb das „Decameron“, eine Sammlung von 100 Novellen?", ["Giovanni Boccaccio", "Dante Alighieri", "Francesco Petrarca", "Ludovico Ariosto"], 0, "Zehn junge Menschen erzählen sich während der Pest in Florenz (1348) Geschichten.")
mc("Welches ist der bekannteste historische Roman des 19. Jahrhunderts von Alessandro Manzoni?", ["I promessi sposi", "Il Gattopardo", "Il nome della rosa", "La coscienza di Zeno"], 0, "Der Roman (1827, überarbeitet 1840–42) spielt im 17. Jahrhundert in der Lombardei.")
mc("Welcher Autor schrieb „Il nome della rosa“ (1980)?", ["Umberto Eco", "Italo Calvino", "Primo Levi", "Alberto Moravia"], 0, "Ein Kriminalroman im Mittelalter, auch bekannt als „Der Name der Rose“.")
mc("Welcher Autor ist für das Stück „Sei personaggi in cerca d'autore“ bekannt?", ["Luigi Pirandello", "Eugenio Montale", "Giacomo Leopardi", "Gabriele D'Annunzio"], 0, "Pirandello erhielt 1934 den Nobelpreis für Literatur.")
mc("Welcher Dichter schrieb „L'infinito“ (1819)?", ["Giacomo Leopardi", "Giosuè Carducci", "Giuseppe Ungaretti", "Salvatore Quasimodo"], 0, "Das Gedicht „L'infinito“ von Leopardi besteht aus 15 Versen ohne Reim.")
mc("Was versteht man unter dem „Neorealismo“?", ["eine Strömung in Film und Literatur nach 1945, die das einfache Leben realistisch zeigt", "eine Stilrichtung im 15. Jahrhundert", "eine Form der Oper", "eine Gartenkunst"], 0, "Beispiele: Rossellini, De Sica, Visconti; Literatur von Levi, Calvino, Pavese.")
mc("Welcher Film von Vittorio De Sica (1948) gilt als Meisterwerk des Neorealismus?", ["Ladri di biciclette", "La dolce vita", "Il gattopardo", "La vita è bella"], 0, "Ein Vater sucht in Rom sein gestohlenes Fahrrad, das er für seine Arbeit braucht.")
mc("Welcher Regisseur drehte „La dolce vita“ (1960)?", ["Federico Fellini", "Roberto Rossellini", "Pier Paolo Pasolini", "Sergio Leone"], 0, "Der Film gewann 1960 die Goldene Palme in Cannes.")
mc("Welcher Komponist schrieb die Opern „La traviata“ und „Aida“?", ["Giuseppe Verdi", "Giacomo Puccini", "Gioachino Rossini", "Antonio Vivaldi"], 0, "Verdi (1813–1901) ist ein Symbol des Risorgimento.")
mc("Welcher Komponist schrieb „La bohème“ und „Tosca“?", ["Giacomo Puccini", "Giuseppe Verdi", "Claudio Monteverdi", "Gaetano Donizetti"], 0, "Puccini (1858–1924) prägte die italienische Oper um 1900.")
mc("Welches Musikstück ist von Antonio Vivaldi?", ["Le quattro stagioni", "La Traviata", "Il barbiere di Siviglia", "Nessun dorma"], 0, "Die „Vier Jahreszeiten“ (1725) sind vier Violinkonzerte.")
mc("In welcher Stadt steht das berühmte Opernhaus „La Scala“?", ["Milano", "Roma", "Napoli", "Venezia"], 0, "Das Teatro alla Scala wurde 1778 eröffnet.")
mc("Wie heißt das berühmteste Radrennen Italiens?", ["il Giro d'Italia", "il Tour de France", "la Vuelta", "la Parigi-Roubaix"], 0, "Der Giro findet jedes Jahr im Mai statt; das Führungstrikot ist rosa (maglia rosa).")
mc("Wie viele Weltmeistertitel im Männerfußball hat Italien gewonnen?", ["vier", "zwei", "sechs", "keinen"], 0, "1934, 1938, 1982 und 2006.")
mc("Wie heißt die höchste Fußballliga Italiens?", ["la Serie A", "la Bundesliga", "la Liga", "la Ligue 1"], 0, "Bekannte Clubs: Juventus, Inter, Milan, Roma, Napoli.")
mc("Welche Bedeutung hat der Ausdruck „calcio storico“?", ["ein historisches Ballspiel in Florenz", "ein Rugbyspiel", "ein Wintersport", "ein Autorennen"], 0, "Das „Calcio fiorentino“ wird seit dem 16. Jahrhundert in Florenz gespielt.")
cloze("Ergänze: Dante ___ (scrivere) la Divina Commedia in italiano e non in latino. Nutze das passato remoto.", [["scrisse"]], "scrivere → scrisse.", strict=True)
cloze("Ergänze: Leonardo ___ (dipingere) la Gioconda. Nutze das passato remoto.", [["dipinse"]], "dipingere → dipinse.", strict=True)
cloze("Ergänze: Michelangelo ___ (essere) scultore, pittore e architetto. Nutze das passato remoto.", [["fu"]], "essere → fu.", strict=True)
cloze("Ergänze: Il film ___ (girare) a Roma nel 1948. Nutze das Passiv im passato prossimo.", [["è stato girato"]], "è stato girato.", strict=True)
cloze("Ergänze: Il romanzo che ___ (leggere, io) ieri è molto bello. Nutze das passato prossimo.", [["ho letto"]], "leggere → ho letto.", strict=True)
cloze("Ergänze: Penso che il Neorealismo ___ (essere) molto importante per il cinema italiano.", [["sia stato", "sia"]], "congiuntivo passato oder presente: sia stato / sia.", strict=True)
cloze("Ergänze: Se Dante non ___ (scrivere) in volgare, l'italiano sarebbe forse diverso.", [["avesse scritto"]], "Irreal: se + congiuntivo trapassato, hier mit Folge im condizionale presente.", strict=True)
cloze("Ergänze: Mi piacerebbe ___ (vedere) l'opera alla Scala.", [["vedere"]], "mi piacerebbe + Infinitiv.", strict=True)
tf("Das Rinascimento begann im 15. Jahrhundert in Florenz.", True, "Florenz war unter der Familie Medici ein Zentrum der Kunst.")
tf("„Il David“ von Michelangelo steht heute in der Galleria dell'Accademia in Florenz.", True, "Der Marmor-David (1501–1504) wurde 1873 vom Platz in die Accademia gebracht; auf der Piazza steht eine Kopie.")
tf("Manzonis „I promessi sposi“ ist eine Oper von Verdi.", False, "Es ist ein Roman von Alessandro Manzoni.")
tf("Der Neorealismus zeigte vor allem das Leben einfacher Menschen nach dem Zweiten Weltkrieg.", True, "Typisch: Laiendarsteller, Drehorte auf der Straße.")
tf("Die „maglia rosa“ trägt der Führende beim Giro d'Italia.", True, "Das Trikot ist rosa wie die Farbe der Zeitung „La Gazzetta dello Sport“.")
order("Bringe in die richtige Reihenfolge: Die Divina Commedia beschreibt eine Reise durch drei Reiche.", ["La", "Divina", "Commedia", "descrive", "un", "viaggio", "attraverso", "tre", "regni."], "descrivere un viaggio attraverso.")
order("Bringe in die richtige Reihenfolge: Der Film hat mir sehr gut gefallen, weil die Geschichte bewegend ist.", ["Il", "film", "mi", "è", "piaciuto", "molto", "perché", "la", "storia", "è", "commovente."], "piacere mit essere: è piaciuto.")
order("Bringe in die richtige zeitliche Reihenfolge der Epochen.", ["il Medioevo", "il Rinascimento", "il Barocco", "il Risorgimento", "il Neorealismo"], "Medioevo (bis ca. 1400), Rinascimento (15./16. Jh.), Barocco (17. Jh.), Risorgimento (19. Jh.), Neorealismo (nach 1945).")
match("Ordne den Künstler seinem Werk zu.", [["Leonardo da Vinci", "L'Ultima Cena"], ["Michelangelo", "Il David"], ["Botticelli", "La nascita di Venere"], ["Caravaggio", "La vocazione di san Matteo"], ["Raffaello", "La scuola di Atene"]], "Fünf Meisterwerke der italienischen Kunst.")
match("Ordne den Autor seinem Werk zu.", [["Dante", "Divina Commedia"], ["Boccaccio", "Decameron"], ["Manzoni", "I promessi sposi"], ["Calvino", "Il barone rampante"], ["Eco", "Il nome della rosa"]], "Klassiker der italienischen Literatur.")
match("Ordne den Komponisten seinem Werk zu.", [["Verdi", "Aida"], ["Puccini", "Tosca"], ["Rossini", "Il barbiere di Siviglia"], ["Vivaldi", "Le quattro stagioni"]], "Italien ist die Heimat der Oper.")
match("Ordne die Gattung dem Beispiel zu.", [["il romanzo", "I promessi sposi"], ["la poesia", "L'infinito"], ["il dramma", "Sei personaggi in cerca d'autore"], ["l'opera lirica", "La traviata"]], "Vier literarische und musikalische Gattungen.")
mc("Welches Adjektiv beschreibt am besten die Wirkung der Sixtinischen Decke?", ["monumentale", "banale", "trascurato", "provvisorio"], 0, "monumentale = gewaltig, großartig.")
mc("Welcher Ausdruck leitet eine Interpretation ein?", ["Secondo me, l'autore vuole dire che …", "Ieri ho comprato …", "Domani vado a …", "Se avessi un euro …"], 0, "Interpretation: secondo me, a mio avviso, il testo sembra suggerire che …")
mc("Welche Aussage über das italienische Kino ist richtig?", ["Es hat mit dem Neorealismus und der „Commedia all'italiana“ internationale Bedeutung erlangt.", "Es entstand erst nach dem Jahr 2000.", "Es produziert nur Stummfilme.", "Es beschränkt sich auf Dokumentationen."], 0, "Auch Regisseure wie Fellini, Visconti, Leone und Sorrentino prägen es.")
free("Beschreibe in 5 bis 6 Sätzen ein Kunstwerk, ein Buch oder einen Film aus Italien, das/der dich interessiert. Erkläre, warum.",
     "Il mio quadro preferito è «La nascita di Venere» di Botticelli. Mostra la dea che arriva a riva su una conchiglia, spinta dal vento. "
     "I colori sono delicati e la figura è molto elegante. Penso che il quadro rappresenti l'ideale di bellezza del Rinascimento. Mi piace perché è calmo e armonioso. "
     "Lo vorrei vedere dal vivo agli Uffizi a Firenze.",
     ["Werk benannt und beschrieben", "Meinung mit Begründung", "Sprachliche Mittel für Beschreibung", "5 bis 6 verständliche Sätze"])
free("Vergleiche in 4 bis 5 Sätzen Fußball in Italien und Deutschland (Bedeutung, bekannte Vereine, Fans).",
     "In Italia e in Germania il calcio è lo sport più popolare. In Italia la Serie A è molto seguita; le squadre più famose sono la Juventus, l'Inter e il Milan. "
     "In Germania la Bundesliga ha stadi pieni e tifosi molto appassionati. Entrambi i Paesi hanno vinto quattro Mondiali. Secondo me, la differenza maggiore è l'atmosfera nello stadio.",
     ["Vergleich mit Gemeinsamkeit und Unterschied", "bekannte Vereine genannt", "Sprache korrekt", "eigene Einschätzung"])
# ---- END q_cultura


# ---- BEGIN q_globale
topic("q_globale")
vocab([("la globalizzazione", "die Globalisierung", ["Globalisierung"]), ("lo sviluppo sostenibile", "die nachhaltige Entwicklung", ["nachhaltige Entwicklung", "Nachhaltigkeit"]), ("il cambiamento climatico", "der Klimawandel", ["Klimawandel"]),
       ("il riscaldamento globale", "die globale Erwärmung", ["globale Erwärmung", "Erderwärmung"]), ("le energie rinnovabili", "die erneuerbaren Energien", ["erneuerbare Energien"]), ("lo smaltimento", "die Entsorgung", ["Entsorgung"]),
       ("il mercato del lavoro", "der Arbeitsmarkt", ["Arbeitsmarkt"]), ("la disoccupazione", "die Arbeitslosigkeit", ["Arbeitslosigkeit"]), ("il precariato", "die prekäre Beschäftigung", ["prekäre Beschäftigung", "Prekariat"]),
       ("la rete", "das Netz, das Internet", ["Netz", "Internet"]), ("la privacy", "die Privatsphäre, der Datenschutz", ["Privatsphäre", "Datenschutz"]), ("la notizia falsa", "die Falschmeldung", ["Falschmeldung", "Fake News"]),
       ("la stampa", "die Presse", ["Presse"]), ("il social", "das soziale Netzwerk", ["soziales Netzwerk", "Social Media", "Netzwerk"])],
      "Globalisierung und Medien")
mc("Welches Ziel verfolgt „lo sviluppo sostenibile“?", ["Bedürfnisse der Gegenwart erfüllen, ohne künftigen Generationen zu schaden", "möglichst schnelles Wachstum um jeden Preis", "den Verbrauch von Rohstoffen erhöhen", "Städte vergrößern"], 0, "Der Begriff stammt aus dem Brundtland-Bericht von 1987.")
mc("Was ist eine Folge des Klimawandels?", ["Gletscher schmelzen und der Meeresspiegel steigt.", "Die Temperaturen sinken überall.", "Es gibt weniger Wetterextreme.", "Das Meer wird kleiner."], 0, "Folgen: Hitzewellen, Dürren, Starkregen, steigender Meeresspiegel.")
mc("Welche Alpenregion Italiens ist besonders vom Gletscherrückgang betroffen?", ["die Dolomiten und die Westalpen", "Sizilien", "Apulien", "Sardinien"], 0, "Der Gletscher Marmolada ist ein bekanntes Beispiel für den Rückgang.")
mc("Welches Wort gehört zu den erneuerbaren Energien?", ["l'energia solare", "il carbone", "il petrolio", "il gas naturale"], 0, "Solar, Wind, Wasserkraft, Geothermie (Italien nutzt Erdwärme in der Toskana, Larderello).")
mc("Welche Organisation setzt sich in Italien (und weltweit) für Umweltschutz ein?", ["Legambiente und WWF", "FIFA", "Confindustria", "Banca d'Italia"], 0, "Legambiente (gegründet 1980) und WWF Italia führen Kampagnen und Aufräumaktionen durch.")
mc("Welches Datum ist der Welt-Umwelttag der UNO?", ["5. Juni", "1. Januar", "25. Dezember", "2. Juni"], 0, "Am 5. Juni (Giornata mondiale dell'ambiente) finden weltweit Aktionen statt.")
mc("Was bedeutet „riciclare“?", ["wiederverwerten", "wegwerfen", "verbrennen", "vergraben"], 0, "la raccolta differenziata = Mülltrennung.")
mc("Welche Aussage passt zu „la fast fashion“?", ["billige, schnell wechselnde Mode mit hohem Ressourcenverbrauch", "teure Maßanfertigung", "Mode aus Naturmaterial ohne Folgen", "ein Sportereignis"], 0, "Kritik: Wasserverbrauch, Textilabfall und Arbeitsbedingungen.")
mc("Welcher Begriff beschreibt Arbeit, die von zu Hause aus erledigt wird?", ["il lavoro da remoto / lo smart working", "il lavoro nero", "il turno di notte", "la cassa integrazione"], 0, "Smart working hat sich seit 2020 in Italien stark verbreitet.")
mc("Was bedeutet „il lavoro nero“?", ["Schwarzarbeit", "Nachtarbeit", "Arbeit im Bergwerk", "ehrenamtliche Arbeit"], 0, "lavoro nero = Arbeit ohne Vertrag, ohne Sozialabgaben.")
mc("Welche Aussage über den Arbeitsmarkt in Italien ist häufig zu hören?", ["Viele junge Menschen finden nur befristete Stellen.", "Es gibt keine Arbeitslosigkeit.", "Alle haben unbefristete Verträge.", "Es gibt keinen Dienstleistungssektor."], 0, "Jugendarbeitslosigkeit und befristete Verträge (contratti a tempo determinato) sind Themen der Debatte; die Lage unterscheidet sich zwischen Nord und Süd.")
mc("Was bedeutet „la fuga dei cervelli“?", ["die Abwanderung gut ausgebildeter Fachkräfte", "ein Schachturnier", "eine Gehirnoperation", "ein Quiz"], 0, "Brain Drain: Hochqualifizierte verlassen ihr Land, weil sie im Ausland bessere Chancen sehen.")
mc("Welcher Vorteil der Globalisierung wird oft genannt?", ["größere Auswahl an Produkten und kultureller Austausch", "weniger Kontakt zwischen Ländern", "höhere Zölle auf alles", "Abschaffung des Handels"], 0, "Globalisierung = weltweite Vernetzung von Wirtschaft, Kultur und Kommunikation.")
mc("Welcher Nachteil der Globalisierung wird oft kritisiert?", ["Arbeitsbedingungen und Umweltbelastung in Produktionsländern", "die Verkürzung von Reisezeiten", "mehr Sprachkenntnisse", "die Zunahme von Austauschprogrammen"], 0, "Auch Konkurrenz für lokale Betriebe wird genannt.")
mc("Was bedeutet „la catena di approvvigionamento“?", ["die Lieferkette", "die Sicherheitskette", "die Fahrradkette", "die Speisekarte"], 0, "Lieferketten verbinden Rohstoffe, Produktion und Handel weltweit.")
mc("Welches Wort bedeutet „Nachhaltigkeit“?", ["la sostenibilità", "la sensibilità", "la responsabilità", "la possibilità"], 0, "sostenibile = nachhaltig, tragfähig.")
mc("Welcher Satz drückt Verantwortung aus?", ["Ognuno di noi deve fare la propria parte per proteggere l'ambiente.", "Questo non mi riguarda.", "Lascio fare agli altri.", "Non è un mio problema."], 0, "fare la propria parte = seinen Beitrag leisten.")
mc("Welche Form passt? „Se tutti ___ meno plastica, i mari sarebbero più puliti.“", ["usassero", "usano", "useranno", "avrebbero usato"], 0, "se + congiuntivo imperfetto, condizionale presente.")
mc("Welche Form passt? „Bisogna che i governi ___ misure più efficaci.“", ["adottino", "adottano", "adotteranno", "adottassero"], 0, "bisogna che + congiuntivo presente: adottino.")
mc("Welche Aufgabe haben die Medien in einer Demokratie?", ["Information, Kontrolle der Macht und Meinungsbildung", "nur Unterhaltung", "Zensur", "Werbung für den Staat"], 0, "Die Presse wird als „quarto potere“ (vierte Gewalt) bezeichnet.")
mc("Was ist die „libertà di stampa“?", ["die Pressefreiheit", "die Steuerfreiheit", "die Druckerpresse", "die Reisefreiheit"], 0, "Sie ist in Art. 21 der italienischen Verfassung verankert.")
mc("Welches Wort bedeutet „Falschinformation, die gezielt verbreitet wird“?", ["la disinformazione", "l'informazione", "la formazione", "la riforma"], 0, "Die „fake news“ sind ein zentrales Problem der sozialen Medien.")
mc("Was sollte man prüfen, bevor man eine Nachricht teilt?", ["die Quelle und das Datum", "nur die Anzahl der Likes", "nur die Überschrift", "nur das Bild"], 0, "Faktencheck: Quelle, Datum, zweite Quelle, Belege.")
mc("Welche Aussage ist ein Argument für den Datenschutz?", ["Persönliche Daten gehören den Menschen, die sie erzeugen.", "Daten sind wertlos.", "Jeder muss alles veröffentlichen.", "Privatsphäre ist unwichtig."], 0, "Die DSGVO (GDPR, in Italien „regolamento generale sulla protezione dei dati“) gilt seit 2018 in der EU.")
mc("Welche Gefahr kann bei sozialen Netzwerken entstehen?", ["il cyberbullismo", "il diritto di voto", "la maturità", "il tirocinio"], 0, "Cyberbullismo = Mobbing im Internet.")
mc("Welcher Ausdruck passt zu „le notizie false“?", ["verificare le fonti", "copiare tutto", "credere a tutto", "condividere subito"], 0, "Quellen prüfen schützt vor Falschmeldungen.")
cloze("Ergänze: Dobbiamo ridurre ___ (le emissioni, Schadstoffausstoß) di CO2.", [["le emissioni"]], "l'emissione, le emissioni.", strict=True)
cloze("Ergänze: Benché ___ (esserci) molte campagne, il problema resta grave.", [["ci siano"]], "benché + congiuntivo: ci siano.", strict=True)
cloze("Ergänze: Se non ___ (inquinare) tanto, l'aria sarebbe più pulita.", [["inquinassimo"]], "Irreal: se + congiuntivo imperfetto: inquinassimo.", strict=True)
cloze("Ergänze: Credo che i social ___ (avere) vantaggi e svantaggi.", [["abbiano"]], "credo che + congiuntivo: abbiano.", strict=True)
cloze("Ergänze: È importante che i giovani ___ (imparare) a riconoscere le notizie false.", [["imparino"]], "è importante che + congiuntivo: imparino.", strict=True)
cloze("Ergänze: Il pianeta ___ (riscaldarsi) negli ultimi decenni. Nutze das passato prossimo.", [["si è riscaldato"]], "riscaldarsi ist reflexiv: si è riscaldato.", strict=True)
cloze("Ergänze: Molte persone ___ (perdere) il lavoro durante la crisi. Nutze das passato prossimo.", [["hanno perso", "hanno perduto"]], "perdere → perso/perduto mit avere.", strict=True)
cloze("Ergänze: Prima di ___ (condividere) un post, controllo le fonti.", [["condividere"]], "prima di + Infinitiv.", strict=True)
tf("„Lo smart working“ bezeichnet Arbeiten von einem anderen Ort als dem Büro aus.", True, "Oft von zu Hause; die Bezeichnung ist im Italienischen ein Anglizismus.")
tf("Erneuerbare Energien erschöpfen sich schnell und sind nach kurzer Zeit verbraucht.", False, "Wind, Sonne und Wasserkraft stehen dauerhaft zur Verfügung.")
tf("Die Pressefreiheit gehört zu den Grundrechten in der italienischen Verfassung.", True, "Art. 21: Jeder hat das Recht, seine Gedanken frei zu äußern.")
tf("Die Globalisierung betrifft nur die Wirtschaft, nicht die Kultur.", False, "Sie betrifft auch Sprache, Musik, Mode, Essen und Medien.")
tf("Mit „raccolta differenziata“ ist die getrennte Müllsammlung gemeint.", True, "Typisch: Papier, Plastik, Glas, Bio-Abfall.")
order("Bringe in die richtige Reihenfolge: Wir müssen weniger Plastik verwenden.", ["Dobbiamo", "usare", "meno", "plastica."], "dobbiamo + Infinitiv.")
order("Bringe in die richtige Reihenfolge: Ich denke, dass soziale Medien sowohl Chancen als auch Risiken haben.", ["Penso", "che", "i", "social", "abbiano", "sia", "opportunità", "sia", "rischi."], "sia … sia = sowohl … als auch.")
order("Bringe in die richtige Reihenfolge: Obwohl es viele Informationen gibt, ist es schwierig, die Wahrheit zu erkennen.", ["Benché", "ci", "siano", "molte", "informazioni,", "è", "difficile", "riconoscere", "la", "verità."], "benché + congiuntivo.")
match("Ordne die Maßnahme ihrem Bereich zu.", [["Solarpaneele installieren", "Energie"], ["Mülltrennung", "Abfall"], ["Bus und Bahn nutzen", "Mobilität"], ["Quellen prüfen", "Medien"], ["Secondhand kaufen", "Konsum"]], "Nachhaltigkeit betrifft viele Lebensbereiche.")
match("Ordne die Begriffe ihrer Bedeutung zu.", [["la disoccupazione", "Arbeitslosigkeit"], ["il contratto", "Vertrag"], ["lo stipendio", "Gehalt"], ["il sindacato", "Gewerkschaft"], ["l'azienda", "Unternehmen"]], "Wortschatz Arbeitswelt.")
match("Ordne das Wort der Medienart zu.", [["il quotidiano", "Tageszeitung"], ["il telegiornale", "Fernsehnachrichten"], ["il podcast", "Audioformat im Netz"], ["il blog", "Online-Tagebuch"]], "Medienarten im digitalen Zeitalter.")
match("Ordne den Fachbegriff zu.", [["l'effetto serra", "Treibhauseffekt"], ["la siccità", "Dürre"], ["l'alluvione", "Überschwemmung"], ["l'incendio boschivo", "Waldbrand"]], "Folgen und Erscheinungen des Klimawandels.")
mc("Welche Formulierung verwendet man, um in einem Text eine Gegenmeinung einzuführen?", ["D'altra parte, si potrebbe obiettare che …", "Per prima cosa …", "Grazie mille!", "Alla prossima!"], 0, "d'altra parte, d'altro canto, tuttavia leiten Gegenargumente ein.")
mc("Wie beginnt man eine Erörterung (Einleitung)?", ["Oggi si discute molto di … Ma che cosa significa davvero?", "In conclusione …", "Per concludere …", "Grazie per l'attenzione."], 0, "Einleitung: Thema vorstellen, Frage aufwerfen.")
free("Schreibe eine Stellungnahme (6 bis 8 Sätze): „Sollen Smartphones in der Schule erlaubt sein?“ Nenne Argumente dafür und dagegen und ziehe ein Fazit.",
     "Oggi si discute molto se gli smartphone debbano essere permessi a scuola. Da un lato, il telefono è uno strumento utile: si possono cercare informazioni e usare dizionari. "
     "Dall'altro lato, molti alunni si distraggono con i social e non ascoltano. Inoltre, c'è il rischio di cyberbullismo. Secondo me, il telefono dovrebbe essere permesso solo a scopo didattico, e solo se l'insegnante lo decide. "
     "In conclusione, è importante imparare a usare i media con responsabilità.",
     ["Einleitung mit Thema", "mindestens je ein Pro- und Kontra-Argument", "Konnektoren", "klares Fazit", "congiuntivo oder condizionale passend"])
free("Schreibe 5 bis 6 Sätze: Was kann jede und jeder im Alltag für den Klimaschutz tun?",
     "Penso che ognuno possa fare qualcosa per l'ambiente. Per esempio, si può usare la bicicletta invece dell'auto e separare i rifiuti. "
     "Bisogna anche che compriamo meno vestiti nuovi e che mangiamo meno carne. Se tutti facessero un piccolo gesto, il risultato sarebbe grande. "
     "È importante che le scuole e i governi aiutino i giovani a sensibilizzarsi.",
     ["konkrete Beispiele", "congiuntivo/condizionale korrekt", "klare Struktur", "verständlich"])
# ---- END q_globale

# === NEU-ENDE ===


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
    pack = {"subject": "italienisch", "version": 1, "title": "Italienisch Klasse 6 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Italienisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Wiederholung aus Klasse 6; Klassen 9/10",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
