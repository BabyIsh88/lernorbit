"""Erzeugt mathewelt/backend/mathewelt/packs/spanisch.json (Spanisch, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_spanisch.py mathewelt/backend/mathewelt/packs/spanisch.json

Grundlage ist der Lehrplan Spanisch Gymnasium Thüringen (Erprobungsfassung, Stand 13.11.2026), Spanisch als zweite
Fremdsprache ab Klasse 6. Themen: Themenfelder der Klassenstufen 7/8 (Persönliches, Alltag, Schule, Wohn- und
Lebensraum, Natur und Umwelt, Lebensweise) und die Tabellen „Sprachliche Mittel“ für Klasse 7 und 8 (reflexive Verben,
ir a + Infinitiv, tener que, estar + gerundio, Imperativ, pretérito indefinido, Zahlen ab 100, Ordnungszahlen,
Steigerung, Demonstrativ- und Objektpronomen). Zwei Themen wiederholen Klasse 6 (Artikel, Plural, Zahlen bis 100,
Präsens, ser/estar/hay). Alle Sätze sind für Lernorbit selbst geschrieben.

Spanische Antworten nutzen exact=True (Groß/klein zählt, keine Tippfehler-Toleranz). variants() ergänzt dabei:
- Antworten ohne umgekehrte Satzzeichen (¿ ¡) und ohne ? ! am Ende: Diese Zeichen werden nicht verlangt.
- den ersten Buchstaben groß und klein (Satzanfang zählt nicht).
- eine Schreibweise ohne Akzent, außer der Akzent ist das Lernziel (strict=True, z. B. tú/tu, habló/hablo,
  Fragewörter). Das ñ bleibt immer Pflicht.
"""
import json
import sys
import unicodedata

T = []
cur = {"topic": None, "n": 0}

_ACC = str.maketrans("áéíóúÁÉÍÓÚü", "aeiouAEIOUu")


def variants(answers, strict=False):
    out = []

    def push(x):
        x = x.strip()
        if x and x not in out:
            out.append(x)

    for a in answers:
        a = unicodedata.normalize("NFC", a)
        forms = [a, a.lstrip("¿¡").rstrip("?!").strip()]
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
    t = {"id": f"spa-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


def es(q, answers, explain, hint="", text=None, strict=False):
    """Spanische Antwort: Schreibweise zählt."""
    add("short", q, explain, hint, text, answers=variants(answers, strict), exact=True)


def cloze(q, gaps, explain, hint="", text=None, strict=False, exact=True):
    if exact:
        gaps = [variants(g, strict) for g in gaps]
        add("cloze", q, explain, hint, text, gaps=gaps, exact=True)
    else:
        add("cloze", q, explain, hint, text, gaps=gaps)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"spa-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


def vocab(words, tip=""):
    """Vokabelliste [(spanisch, deutsch, [deutsche Alternativen])]: abwechselnd Deutsch→Spanisch und
    Spanisch→Deutsch, dazu Zuordnungen in Fünfergruppen."""
    for i, (s, d, alt) in enumerate(words):
        if i % 2 == 0:
            es(f"Wie heißt „{d}“ auf Spanisch?" + (" Schreib den Artikel mit." if s.split()[0] in ("el", "la", "los", "las") else ""),
               [s], f"„{d}“ heißt auf Spanisch „{s}“.", tip)
        else:
            short(f"Was bedeutet „{s}“ auf Deutsch?", [d] + alt, f"„{s}“ bedeutet „{d}“.")
    for k in range(0, len(words) - 2, 5):
        grp = words[k:k + 5]
        if len(grp) >= 3:
            match(f"Wortschatz, Teil {k // 5 + 1}: Ordne die spanischen Wörter ihrer deutschen Bedeutung zu.", [[s, d] for s, d, _ in grp],
                  "Lerne Vokabeln immer mit Artikel, dann weißt du auch das Genus.")


W6 = "Wiederholung aus Klasse 6 (erstes Lernjahr). Der Lehrplan baut in Klasse 7/8 darauf auf."
TOPICS = [
    {"id": "grundlagen", "name": "Begrüßen, Artikel, Plural und Zahlen bis 100", "grade": "6", "note": W6},
    {"id": "presente", "name": "Präsens: regelmäßige Verben, ser, estar und hay", "grade": "6", "note": W6},
    {"id": "familia", "name": "Persönliches: Familie, Aussehen, Kleidung", "grade": "7/8"},
    {"id": "escuela", "name": "Schule, Uhrzeit und Zahlen", "grade": "7/8"},
    {"id": "tiempo_libre", "name": "Freizeit, Hobbys und gustar", "grade": "7/8"},
    {"id": "comida", "name": "Essen, Einkaufen und spanische Küche", "grade": "7/8"},
    {"id": "ciudad", "name": "Wohnort, Stadt, Weg und Wetter", "grade": "7/8"},
    {"id": "rutina", "name": "Tagesablauf und reflexive Verben", "grade": "7/8"},
    {"id": "futuro", "name": "Pläne und Pflichten: ir a, tener que, estar + gerundio", "grade": "7/8"},
    {"id": "indefinido", "name": "Vergangenheit: pretérito indefinido", "grade": "7/8"},
]

# ------------------------------------------------------------------ Grundlagen (6)
topic("grundlagen")
mc("Wie begrüßt man auf Spanisch jemanden am Vormittag höflich?", ["Buenos días", "Buenas noches", "Hasta luego", "De nada"], 0,
   "Buenos días sagt man bis etwa 13/14 Uhr, buenas tardes am Nachmittag, buenas noches am Abend und in der Nacht.")
mc("Was sagst du, wenn du dich verabschiedest?", ["Adiós", "Hola", "Gracias", "Por favor"], 0,
   "Adiós heißt „Tschüss/Auf Wiedersehen“. Hola ist die Begrüßung.")
match("Ordne die Ausdrücke ihrer Bedeutung zu.",
      [["Hola", "Hallo"], ["Gracias", "Danke"], ["Por favor", "Bitte (bei einer Bitte)"], ["De nada", "Gern geschehen"],
       ["Hasta mañana", "Bis morgen"]], "Diese Höflichkeitsformen brauchst du jeden Tag.")
mc("Wie fragst du jemanden nach seinem Namen?", ["¿Cómo te llamas?", "¿Cuántos años tienes?", "¿De dónde eres?", "¿Dónde vives?"], 0,
   "¿Cómo te llamas? heißt wörtlich „Wie nennst du dich?“. Die Antwort: Me llamo …")
es("Ergänze die Antwort: „¿Cómo te llamas?“ – „___ llamo Lea.“ Schreib nur das fehlende Wort.", ["Me"],
   "Me llamo Lea. llamarse ist reflexiv: me llamo, te llamas, se llama.", "Reflexivpronomen der 1. Person Singular.")
mc("Was bedeutet „¿Cuántos años tienes?“", ["Wie alt bist du?", "Wie heißt du?", "Woher kommst du?", "Wie geht es dir?"], 0,
   "Im Spanischen „hat“ man Jahre: Tengo trece años = Ich bin dreizehn Jahre alt.")
tf("Auf Spanisch sagt man „Soy trece años“, wenn man 13 Jahre alt ist.", False,
   "Falsch. Das Alter drückt man mit tener aus: Tengo trece años.")
mc("Was antwortest du auf „¿Qué tal?“?", ["Muy bien, gracias.", "Me llamo Ben.", "Soy de Erfurt.", "Tengo doce años."], 0,
   "¿Qué tal? heißt „Wie geht's?“. Passende Antworten: Muy bien, bien, regular, mal.")
order("Ordne das kurze Gespräch.", ["¡Hola! ¿Cómo te llamas?", "Me llamo Jonas. ¿Y tú?", "Yo me llamo Mia. ¿De dónde eres?",
                                    "Soy de Jena.", "¡Encantada!"],
      "Begrüßung, Name, Gegenfrage, Herkunft – so verläuft ein typisches erstes Gespräch.")
mc("Welcher Artikel passt? ___ libro", ["el", "la", "las", "una"], 0,
   "libro endet auf -o und ist männlich: el libro. Nomen auf -o sind meist männlich.", "Endung -o → meist männlich.")
mc("Welcher Artikel passt? ___ mesa", ["la", "el", "los", "un"], 0,
   "mesa endet auf -a und ist weiblich: la mesa.")
mc("Welches Nomen ist männlich, obwohl es auf -a endet?", ["el día", "la casa", "la mesa", "la ventana"], 0,
   "el día ist eine wichtige Ausnahme. Auch el problema und el mapa sind männlich.")
mc("Welches Nomen ist weiblich, obwohl es auf -o endet?", ["la mano", "el libro", "el perro", "el año"], 0,
   "la mano (die Hand) ist weiblich, obwohl es auf -o endet.")
multi("Welche Nomen sind weiblich?", ["la ciudad", "la canción", "el coche", "la clase"], [0, 1, 3],
      "Wörter auf -dad und -ción sind weiblich. Bei Wörtern auf -e muss man das Genus lernen: la clase, el coche.")
es("Bilde den Plural mit Artikel: el amigo", ["los amigos"],
   "Endet ein Nomen auf Vokal, hängt man -s an. Der Artikel el wird zu los.")
es("Bilde den Plural mit Artikel: la ciudad", ["las ciudades"],
   "Endet ein Nomen auf Konsonant, hängt man -es an: ciudad → ciudades. la wird zu las.")
es("Bilde den Plural mit Artikel: el profesor", ["los profesores"], "Konsonant am Ende → -es: profesores.")
es("Bilde den Plural: el lápiz → los …", ["lápices"],
   "Bei -z wird im Plural -ces geschrieben: el lápiz → los lápices. Auch: la luz → las luces.", "z wird vor e zu c.")
cloze("Setze den unbestimmten Artikel ein: Tengo ___ hermano y ___ hermana.", [["un"], ["una"]],
      "un vor männlichen, una vor weiblichen Nomen.")
cloze("Setze die richtige Form ein: Voy ___ colegio. Es el libro ___ profesor. (a + el, de + el)", [["al"], ["del"]],
      "a + el wird zu al, de + el wird zu del. Mit la passiert das nicht: a la, de la.")
mc("Welche Form ist richtig?", ["Voy al parque.", "Voy a el parque.", "Voy a la parque.", "Voy del parque."], 0,
   "a + el = al. parque ist männlich.")
cloze("Ergänze die Adjektivendung: una chica simpátic___, dos chicos alt___", [["a"], ["os"]],
      "Adjektive passen sich in Genus und Zahl an: simpática (weiblich Singular), altos (männlich Plural).")
mc("Welche Form ist richtig?", ["las casas blancas", "las casas blancos", "las casas blanca", "la casas blancas"], 0,
   "Artikel, Nomen und Adjektiv stimmen überein: weiblich Plural → las … -as.")
match("Ordne die Zahlen zu.", [["quince", "15"], ["veinte", "20"], ["treinta y dos", "32"], ["cincuenta", "50"], ["cien", "100"]],
      "Ab 31 schreibt man die Zehner und Einer mit „y“ getrennt: treinta y uno.")
es("Schreib die Zahl 16 auf Spanisch.", ["dieciséis"], "16 = dieciséis (aus diez y seis). Von 16 bis 19 schreibt man ein Wort.")
es("Schreib die Zahl 25 auf Spanisch.", ["veinticinco"], "Von 21 bis 29 schreibt man ein Wort: veintiuno, veintidós, … veinticinco.")
es("Schreib die Zahl 47 auf Spanisch.", ["cuarenta y siete"], "Ab 31: Zehner + y + Einer, getrennt geschrieben.")
short("Welche Zahl ist „setenta y tres“? Schreib die Ziffern.", ["73"], "setenta = 70, tres = 3.")
short("Welche Zahl ist „noventa y nueve“? Schreib die Ziffern.", ["99"], "noventa = 90, nueve = 9.")
mc("Was ist richtig? 60 heißt …", ["sesenta", "setenta", "seisenta", "sesienta"], 0,
   "60 = sesenta, 70 = setenta. Diese beiden verwechselt man leicht.")
tf("Im Spanischen werden Wochentage und Monatsnamen kleingeschrieben.", True,
   "Richtig: el lunes, en marzo. Auch Sprachen und Nationalitäten schreibt man klein: el español, alemán.")
match("Ordne die Länder den Sprachen zu.", [["Alemania", "alemán"], ["España", "español"], ["Francia", "francés"],
                                           ["Inglaterra", "inglés"], ["Italia", "italiano"]],
      "Sprachen werden im Spanischen kleingeschrieben.")
es("Ergänze: Soy de Alemania. Soy ___ (männlich).", ["alemán"], "alemán (männlich), alemana (weiblich).")
mc("Lea kommt aus Deutschland. Wie sagt sie das?", ["Soy alemana.", "Soy alemán.", "Estoy alemana.", "Tengo alemana."], 0,
   "Nationalität: ser + Adjektiv, angepasst an das Genus: Lea → alemana.")
mc("Was bedeutet „¿De dónde eres?“", ["Woher kommst du?", "Wo wohnst du?", "Wohin gehst du?", "Wer bist du?"], 0,
   "de dónde = woher. dónde = wo, adónde = wohin.")
vocab([("el chico", "der Junge", ["Junge"]), ("la chica", "das Mädchen", ["Mädchen"]),
       ("el amigo", "der Freund", ["Freund", "ein Freund"]), ("la amiga", "die Freundin", ["Freundin"]),
       ("el perro", "der Hund", []), ("el gato", "die Katze", ["Kater", "der Kater"]),
       ("la casa", "das Haus", []), ("el país", "das Land", ["Staat"]),
       ("la ciudad", "die Stadt", []), ("el idioma", "die Sprache", ["Sprache"]),
       ("la calle", "die Straße", []), ("el nombre", "der Name", ["Vorname"]),
       ("el año", "das Jahr", []), ("la semana", "die Woche", []),
       ("el día", "der Tag", [])])

# ------------------------------------------------------------------ Präsens, ser, estar, hay (6)
topic("presente")
PERS = ["yo", "tú", "él/ella", "nosotros", "vosotros", "ellos/ellas"]
REG = {
    "hablar": ["hablo", "hablas", "habla", "hablamos", "habláis", "hablan"],
    "comer": ["como", "comes", "come", "comemos", "coméis", "comen"],
    "vivir": ["vivo", "vives", "vive", "vivimos", "vivís", "viven"],
    "estudiar": ["estudio", "estudias", "estudia", "estudiamos", "estudiáis", "estudian"],
    "leer": ["leo", "lees", "lee", "leemos", "leéis", "leen"],
    "escribir": ["escribo", "escribes", "escribe", "escribimos", "escribís", "escriben"],
}
for v, forms in REG.items():
    cloze(f"Konjugiere „{v}“ im Präsens: yo ___, tú ___, nosotros ___, ellos ___",
          [[forms[0]], [forms[1]], [forms[3]], [forms[5]]],
          f"{v}: " + ", ".join(f"{p} {f}" for p, f in zip(PERS, forms)) + ".",
          "Stamm + Endung. -ar: o, as, a, amos, áis, an · -er: o, es, e, emos, éis, en · -ir: o, es, e, imos, ís, en")
es("Bilde die Form: vosotros (hablar)", ["habláis"], "vosotros-Formen tragen einen Akzent: habláis, coméis, vivís.")
es("Bilde die Form: nosotros (vivir)", ["vivimos"], "-ir-Verben: nosotros -imos (vivimos), bei -er-Verben -emos (comemos).")
es("Bilde die Form: ella (trabajar)", ["trabaja"], "-ar-Verb, 3. Person Singular: Stamm + a → trabaja.")
es("Bilde die Form: ellos (aprender)", ["aprenden"], "-er-Verb, 3. Person Plural: Stamm + en → aprenden.")
match("Ordne die Formen von ser zu.", [["yo", "soy"], ["tú", "eres"], ["él", "es"], ["nosotros", "somos"], ["ellos", "son"]],
      "ser ist unregelmäßig: soy, eres, es, somos, sois, son.")
match("Ordne die Formen von estar zu.", [["yo", "estoy"], ["tú", "estás"], ["ella", "está"], ["vosotros", "estáis"], ["ellas", "están"]],
      "estar: estoy, estás, está, estamos, estáis, están.")
mc("ser oder estar? Madrid ___ la capital de España.", ["es", "está", "hay", "son"], 0,
   "Wer oder was etwas ist (Identität, Eigenschaft): ser. Madrid es la capital.")
mc("ser oder estar? Madrid ___ en el centro de España.", ["está", "es", "hay", "estoy"], 0,
   "Die Lage eines bestimmten Ortes oder Dings drückt man mit estar aus.")
mc("ser oder estar? Hoy Ben ___ cansado.", ["está", "es", "son", "hay"], 0,
   "Vorübergehende Zustände (müde, krank, froh) → estar.")
mc("ser oder estar? Mi hermana ___ muy simpática.", ["es", "está", "estoy", "hay"], 0,
   "Charaktereigenschaften → ser.")
mc("ser oder estar? Nosotros ___ de Alemania.", ["somos", "estamos", "son", "hay"], 0, "Herkunft: ser de.")
cloze("Ergänze ser oder estar: Mia ___ alemana. Ahora ___ en Barcelona.", [["es"], ["está"]],
      "Nationalität → ser. Aufenthaltsort → estar.", "Wer bist du? → ser. Wo bist du? → estar.")
cloze("Ergänze ser oder estar: ¿Cómo ___ (tú)? – ___ bien, gracias.", [["estás"], ["Estoy", "estoy"]],
      "Nach dem Befinden fragt man mit estar: ¿Cómo estás? – Estoy bien.")
mc("Was passt? En mi clase ___ veinte alumnos.", ["hay", "están", "son", "es"], 0,
   "hay = es gibt. Es steht bei unbestimmter Menge oder unbestimmtem Artikel und bleibt immer gleich.")
mc("Was passt? El cine ___ al lado del parque.", ["está", "hay", "es", "son"], 0,
   "Bestimmter Ort mit bestimmtem Artikel (el cine) → estar.")
mc("Was passt? En la calle ___ un supermercado.", ["hay", "está", "es", "tiene"], 0,
   "Unbestimmter Artikel (un supermercado) → hay.")
tf("„hay“ verändert sich im Plural nicht: hay un libro, hay dos libros.", True, "Richtig. hay bleibt immer gleich.")
match("Ordne die unregelmäßigen Formen dem Infinitiv zu.",
      [["tengo", "tener"], ["voy", "ir"], ["hago", "hacer"], ["pongo", "poner"], ["salgo", "salir"]],
      "Viele Verben sind nur in der 1. Person Singular unregelmäßig: hago, pongo, salgo.")
cloze("Konjugiere „tener“: yo ___, tú ___, nosotros ___", [["tengo"], ["tienes"], ["tenemos"]],
      "tener: tengo, tienes, tiene, tenemos, tenéis, tienen. Bei nosotros/vosotros kein ie.")
cloze("Konjugiere „ir“: yo ___, tú ___, nosotros ___", [["voy"], ["vas"], ["vamos"]],
      "ir: voy, vas, va, vamos, vais, van.")
cloze("Konjugiere „querer“: yo ___, nosotros ___", [["quiero"], ["queremos"]],
      "querer ist diphthongierend (e → ie): quiero, quieres, quiere, queremos, queréis, quieren.")
cloze("Konjugiere „poder“: yo ___, ellos ___, nosotros ___", [["puedo"], ["pueden"], ["podemos"]],
      "poder (o → ue): puedo, puedes, puede, podemos, podéis, pueden.")
es("Bilde die Form: ella (hacer)", ["hace"], "hacer: hago, haces, hace, hacemos, hacéis, hacen.")
es("Bilde die Form: tú (jugar)", ["juegas"], "jugar (u → ue): juego, juegas, juega, jugamos, jugáis, juegan.")
es("Bilde die Form: yo (empezar)", ["empiezo"], "empezar (e → ie): empiezo, empiezas, … empezamos.")
mc("Bei welcher Form ändert sich der Stammvokal NICHT?", ["podemos", "puedo", "pueden", "puedes"], 0,
   "Bei nosotros und vosotros bleibt der Stamm unverändert: podemos, podéis.")
mc("Wie verneint man „Hablo francés.“?", ["No hablo francés.", "Hablo no francés.", "Hablo francés no.", "Nada hablo francés."], 0,
   "no steht direkt vor dem Verb.")
order("Bilde einen Satz.", ["Mis", "amigos", "no", "viven", "en", "Weimar"], "Subjekt – no – Verb – Ergänzung.")
match("Ordne die Subjektpronomen zu.", [["ich", "yo"], ["du", "tú"], ["wir", "nosotros"], ["ihr", "vosotros"], ["sie (Plural)", "ellos"]],
      "Subjektpronomen lässt man oft weg, weil die Verbendung die Person zeigt.")
tf("Im Spanischen muss das Subjektpronomen (yo, tú …) immer genannt werden.", False,
   "Falsch. Meist reicht die Verbform: Hablo español. Das Pronomen betont nur.")
mc("Welche Form passt zu „usted“ (Sie, höflich)?", ["habla", "hablas", "hablo", "hablan"], 0,
   "usted wird wie die 3. Person Singular konjugiert: usted habla. ustedes wie die 3. Person Plural.")
es("Übersetze: Wir wohnen in Erfurt.", ["Vivimos en Erfurt.", "Nosotros vivimos en Erfurt."],
   "vivir → vivimos. Das Pronomen nosotros kann man weglassen.")
es("Übersetze: Ich habe einen Bruder.", ["Tengo un hermano.", "Yo tengo un hermano."], "tener → tengo, un hermano.")
cloze("Ergänze die Verben: Ben ___ (comer) en casa y ___ (beber) agua.", [["come"], ["bebe"]], "-er-Verben, 3. Person Singular: -e.")
cloze("Ergänze: ¿Qué ___ (hacer) vosotros? – ___ (estudiar) para el examen.", [["hacéis"], ["Estudiamos", "estudiamos"]],
      "hacéis (vosotros), estudiamos (nosotros), weil die Antwort für „wir“ steht.")
free("Stell dich auf Spanisch vor: Name, Alter, Herkunft, Wohnort und eine Sache, die du gern machst (4–5 Sätze).",
     "Hola, me llamo Ben. Tengo trece años. Soy alemán y vivo en Gera. Hablo alemán, inglés y un poco de español. "
     "Me gusta jugar al fútbol.",
     ["Name mit me llamo", "Alter mit tener", "Herkunft mit ser", "Wohnort mit vivir", "Verben richtig konjugiert"])
# Fragewörter (mit Akzent: der Akzent ist hier Lernziel)
match("Ordne die Fragewörter zu.", [["¿Qué?", "Was?"], ["¿Quién?", "Wer?"], ["¿Dónde?", "Wo?"], ["¿Cuándo?", "Wann?"],
                                     ["¿Por qué?", "Warum?"]], "Fragewörter tragen immer einen Akzent.")
match("Ordne die Fragewörter zu.", [["¿Cómo?", "Wie?"], ["¿Cuánto?", "Wie viel?"], ["¿Adónde?", "Wohin?"], ["¿Cuál?", "Welche(r)?"]],
      "¿Cuántos? / ¿Cuántas? richtet sich nach dem Nomen: ¿Cuántas hermanas tienes?")
cloze("Ergänze das Fragewort: ¿___ vives? – Vivo en Suhl.", [["Dónde", "dónde"]],
      "Nach dem Ort fragt man mit dónde – mit Akzent.", strict=True)
cloze("Ergänze das Fragewort: ¿___ años tienes? – Tengo doce.", [["Cuántos", "cuántos"]],
      "años ist männlich Plural → cuántos.", strict=True)
cloze("Ergänze das Fragewort: ¿___ estudias español? – Porque me gusta.", [["Por qué", "por qué"]],
      "Frage: por qué (getrennt, mit Akzent). Antwort: porque (zusammen, ohne Akzent).", strict=True)
mc("Welche Schreibweise ist in der Frage „___ te llamas?“ richtig?", ["¿Cómo", "¿Como", "¿Cómó", "¿Komo"], 0,
   "Als Fragewort trägt cómo einen Akzent. Ohne Akzent heißt como „wie (Vergleich)“ oder „ich esse“.")
tf("„porque“ (zusammen, ohne Akzent) bedeutet „weil“.", True, "Richtig. ¿Por qué? = Warum? · porque = weil.")
es("Übersetze die Frage: Wo ist der Bahnhof?", ["¿Dónde está la estación?"],
   "Ort eines bestimmten Gebäudes → estar. dónde mit Akzent.", strict=True)

# ------------------------------------------------------------------ Familie, Aussehen, Kleidung (7/8)
topic("familia")
vocab([("el padre", "der Vater", ["Papa"]), ("la madre", "die Mutter", ["Mama"]),
       ("el hermano", "der Bruder", []), ("la hermana", "die Schwester", []),
       ("el abuelo", "der Großvater", ["Opa", "der Opa", "Großvater"]), ("la abuela", "die Großmutter", ["Oma", "die Oma"]),
       ("el tío", "der Onkel", []), ("la tía", "die Tante", []),
       ("el primo", "der Cousin", ["Vetter", "der Vetter"]), ("la prima", "die Cousine", ["Kusine", "die Kusine"]),
       ("los padres", "die Eltern", []), ("el hijo", "der Sohn", []),
       ("la camiseta", "das T-Shirt", ["T-Shirt", "Tshirt", "Shirt"]), ("los pantalones", "die Hose", ["Hosen"]),
       ("los zapatos", "die Schuhe", []), ("la chaqueta", "die Jacke", []),
       ("el vestido", "das Kleid", []), ("la falda", "der Rock", [])])
match("Ordne die Adjektive zu.", [["alto", "groß (Körper)"], ["bajo", "klein (Körper)"], ["rubio", "blond"],
                                 ["moreno", "dunkelhaarig"], ["delgado", "schlank"]],
      "Für das Aussehen benutzt man ser: Lea es alta y rubia.")
match("Ordne die Charaktereigenschaften zu.", [["simpático", "nett"], ["divertido", "lustig"], ["tímido", "schüchtern"],
                                              ["inteligente", "klug"], ["perezoso", "faul"]],
      "Adjektive auf -o haben eine weibliche Form auf -a. Adjektive auf -e bleiben gleich: inteligente.")
mc("Wer ist „el hermano de mi madre“?", ["mi tío", "mi abuelo", "mi primo", "mi padre"], 0, "Der Bruder der Mutter ist der Onkel: el tío.")
mc("Wer ist „la hija de mi tía“?", ["mi prima", "mi hermana", "mi abuela", "mi sobrina"], 0, "Die Tochter der Tante ist die Cousine: la prima.")
mc("Was bedeutet „los hermanos“ in „Tengo dos hermanos: Ben y Lea.“?", ["die Geschwister", "die Brüder", "die Eltern", "die Cousins"], 0,
   "Der männliche Plural umfasst auch gemischte Gruppen: los hermanos = Geschwister (Ben und Lea).")
cloze("Ergänze den Possessivbegleiter: Lea tiene un perro. ___ perro se llama Toby. (ihr)", [["Su", "su"]],
      "su = sein/ihr/Ihr. Er richtet sich nach dem Besitz, nicht nach dem Besitzer.")
cloze("Ergänze: (meine) ___ hermanas son simpáticas.", [["Mis", "mis"]], "Plural → mis. Singular → mi.")
cloze("Ergänze: (unsere) ___ casa es grande.", [["Nuestra", "nuestra"]],
      "nuestro/nuestra/nuestros/nuestras passt sich in Genus und Zahl an: la casa → nuestra.")
cloze("Ergänze: ¿Dónde están (deine) ___ zapatos?", [["tus"]], "tu (Singular), tus (Plural). zapatos ist Plural → tus.")
mc("Welche Form ist richtig? „Das sind eure Eltern.“", ["Son vuestros padres.", "Son vuestras padres.", "Son vuestro padres.",
                                                       "Son sus padre."], 0, "los padres ist männlich Plural → vuestros.")
mc("Was bedeutet „Es su abuela.“ in einem Satz über Ben?", ["Das ist seine Großmutter.", "Das ist meine Großmutter.",
                                                            "Das ist deine Großmutter.", "Das ist unsere Großmutter."], 0,
   "su kann sein/ihr/Ihr heißen. Im Satz über Ben heißt es „seine“.")
tf("Bei „tu“ (dein) steht kein Akzent, bei „tú“ (du) schon.", True,
   "Richtig. Der Akzent unterscheidet: tú eres (du bist) – tu libro (dein Buch).")
cloze("Setze tú oder tu ein: ¿___ tienes un perro? – Sí, y ¿cómo se llama ___ gato?", [["Tú", "tú"], ["tu"]],
      "tú = du (Pronomen, mit Akzent), tu = dein (ohne Akzent).", strict=True)
mc("ser oder tener? Mi padre ___ el pelo corto.", ["tiene", "es", "está", "hay"], 0,
   "Haare und Augen: tener. Mi padre tiene el pelo corto y los ojos azules.")
mc("ser oder tener? Mi hermana ___ alta y morena.", ["es", "tiene", "está", "hace"], 0, "Größe und Typ: ser + Adjektiv.")
es("Übersetze: Ich habe braune Augen.", ["Tengo los ojos marrones.", "Tengo ojos marrones.", "Tengo los ojos castaños."],
   "Augen und Haare mit tener: tengo los ojos marrones.")
cloze("Vergleiche: Jonas es ___ alto ___ Ben. (größer als)", [["más"], ["que"]],
      "Komparativ: más + Adjektiv + que. Ben es menos alto que Jonas.")
cloze("Vergleiche: Lea es tan simpática ___ Mia. (genauso … wie)", [["como"]], "Gleichheit: tan + Adjektiv + como.")
mc("Was bedeutet „Mi hermano es mayor que yo.“?", ["Mein Bruder ist älter als ich.", "Mein Bruder ist größer als ich.",
                                                  "Mein Bruder ist jünger als ich.", "Mein Bruder ist kleiner als ich."], 0,
   "mayor = älter, menor = jünger. Das sind unregelmäßige Formen.")
mc("Welcher Satz ist richtig?", ["Mi abuelo es mayor que mi abuela.", "Mi abuelo es más mayor que mi abuela.",
                                 "Mi abuelo es mayor como mi abuela.", "Mi abuelo es mayor de mi abuela."], 0,
   "mayor ist schon ein Komparativ, darum kein más davor. Vergleich mit que.")
cloze("Ergänze die Adjektivform: Mia lleva una falda ___ (rojo) y unos zapatos ___ (blanco).", [["roja"], ["blancos"]],
      "Farbadjektive passen sich an: falda → roja, zapatos → blancos.")
mc("Welches Farbadjektiv hat keine eigene weibliche Form?", ["verde", "rojo", "amarillo", "blanco"], 0,
   "verde endet auf -e und hat keine eigene weibliche Form: la camiseta verde, el jersey verde.")
mc("Was bedeutet „Llevo unos vaqueros y una camiseta.“?", ["Ich trage eine Jeans und ein T-Shirt.",
                                                          "Ich kaufe eine Jeans und ein T-Shirt.",
                                                          "Ich suche eine Jeans und ein T-Shirt.", "Ich wasche eine Jeans und ein T-Shirt."], 0,
   "llevar = tragen (Kleidung), auch: mitnehmen.")
order("Ordne die Beschreibung.", ["Mi mejor amiga se llama Lea.", "Tiene trece años.", "Es alta y tiene el pelo largo.",
                                   "Es muy divertida.", "Siempre lleva vaqueros."],
      "Erst Name und Alter, dann Aussehen, Charakter und Kleidung.")
tf("„Estoy alto“ ist richtig, wenn man über die Körpergröße spricht.", False, "Falsch. Körpergröße beschreibt man mit ser: Soy alto.")
free("Beschreibe auf Spanisch ein Familienmitglied oder eine Freundin/einen Freund: Name, Alter, Aussehen, Charakter (4–5 Sätze).",
     "Mi hermano se llama Jonas. Tiene quince años. Es alto y delgado y tiene el pelo corto y rubio. Es divertido, "
     "pero a veces es un poco perezoso.",
     ["Name und Alter", "Aussehen mit ser und tener", "mindestens zwei Charaktereigenschaften", "Adjektive angeglichen"])

# ------------------------------------------------------------------ Schule, Uhrzeit, Zahlen (7/8)
topic("escuela")
vocab([("las matemáticas", "Mathematik", ["Mathe"]), ("la historia", "Geschichte", []),
       ("la biología", "Biologie", ["Bio"]), ("la educación física", "Sport (Schulfach)", ["Sport", "Sportunterricht"]),
       ("el libro", "das Buch", []), ("el cuaderno", "das Heft", []),
       ("la mochila", "der Rucksack", ["Schulranzen", "der Schulranzen", "Ranzen"]), ("el bolígrafo", "der Kugelschreiber", ["Kuli"]),
       ("la pizarra", "die Tafel", []), ("el recreo", "die Pause", ["Hofpause", "große Pause"]),
       ("el horario", "der Stundenplan", []), ("los deberes", "die Hausaufgaben", ["Hausaufgabe"]),
       ("el examen", "die Prüfung", ["Klassenarbeit", "Test", "Klausur"]), ("la asignatura", "das Schulfach", ["Fach", "Unterrichtsfach"]),
       ("la regla", "das Lineal", [])])
match("Ordne die Wochentage zu.", [["lunes", "Montag"], ["martes", "Dienstag"], ["miércoles", "Mittwoch"], ["jueves", "Donnerstag"],
                                  ["viernes", "Freitag"]], "Wochentage schreibt man klein. Am Montag = el lunes.")
mc("Was bedeutet „Los sábados no tengo clase.“?", ["Samstags habe ich keinen Unterricht.", "Am Sonntag habe ich keinen Unterricht.",
                                                   "Am Montag habe ich Unterricht.", "Samstags habe ich keine Klasse."], 0,
   "los sábados = samstags (immer). el sábado = am (diesen) Samstag.")
es("Wie fragst du nach der Uhrzeit? (Wie spät ist es?)", ["¿Qué hora es?"],
   "¿Qué hora es? – Es la una / Son las dos.", strict=False)
mc("Wie sagt man 1:00 Uhr?", ["Es la una.", "Son las una.", "Es las uno.", "Son la una."], 0,
   "Nur bei ein Uhr: Es la una. Sonst: Son las dos, son las tres …")
mc("Wie sagt man 8:30 Uhr?", ["Son las ocho y media.", "Son las ocho y cuarto.", "Son las nueve menos media.", "Es la ocho y media."], 0,
   "y media = halb (nach der vollen Stunde). Achtung: Auf Deutsch sagt man „halb neun“.")
mc("Wie sagt man 9:45 Uhr?", ["Son las diez menos cuarto.", "Son las nueve menos cuarto.", "Son las nueve y media.",
                              "Son las diez y cuarto."], 0, "Viertel vor zehn = las diez menos cuarto.")
match("Ordne die Uhrzeiten zu.", [["Son las tres y cuarto.", "3:15"], ["Son las siete y diez.", "7:10"],
                                 ["Son las once menos veinte.", "10:40"], ["Son las doce en punto.", "12:00"]],
      "y = nach, menos = vor, cuarto = Viertel, en punto = genau.")
es("Schreib auf Spanisch: Es ist 4:20 Uhr.", ["Son las cuatro y veinte."], "Minuten nach der Stunde mit y.")
cloze("Ergänze: La clase empieza ___ las ocho. (um)", [["a"]], "um … Uhr = a la una / a las ocho.")
mc("Was bedeutet „¿A qué hora empieza el recreo?“", ["Um wie viel Uhr beginnt die Pause?", "Wie spät ist es in der Pause?",
                                                     "Wie lange dauert die Pause?", "Wann endet die Pause?"], 0,
   "¿A qué hora …? fragt nach dem Zeitpunkt. ¿Qué hora es? fragt nach der aktuellen Uhrzeit.")
match("Ordne die Zahlen zu.", [["ciento veinte", "120"], ["doscientos", "200"], ["quinientos", "500"], ["mil", "1000"],
                              ["setecientos", "700"]], "500 = quinientos und 700 = setecientos sind unregelmäßig.")
es("Schreib die Zahl 100 auf Spanisch, so wie in „100 Schüler“.", ["cien"], "Genau 100 vor einem Nomen: cien alumnos. Ab 101: ciento uno.")
es("Schreib die Zahl 150 auf Spanisch.", ["ciento cincuenta"], "Ab 101 heißt es ciento: ciento cincuenta (ohne y).")
short("Welche Zahl ist „novecientos noventa“? Schreib die Ziffern.", ["990"], "novecientos = 900, noventa = 90.")
short("Welche Zahl ist „dos mil veintisiete“? Schreib die Ziffern.", ["2027"], "dos mil = 2000, veintisiete = 27.")
mc("Welche Form passt? ___ chicas (300)", ["trescientas", "trescientos", "tres cientas", "treinta"], 0,
   "Hunderter passen sich an weibliche Nomen an: doscientas, trescientas personas.")
match("Ordne die Ordnungszahlen zu.", [["primero", "1."], ["segundo", "2."], ["tercero", "3."], ["cuarto", "4."], ["quinto", "5."]],
      "Vor männlichen Nomen im Singular verkürzt man: el primer día, el tercer piso.")
cloze("Ergänze: Es mi ___ (1.) día en el instituto.", [["primer"]],
      "primero wird vor männlichem Nomen im Singular zu primer.")
mc("Welche Form ist richtig? „die zweite Stunde“", ["la segunda hora", "la segundo hora", "el segundo hora", "la secunda hora"], 0,
   "Ordnungszahlen passen sich an: la segunda.")
mc("Was ist „el instituto“ in Spanien?", ["die weiterführende Schule (ab etwa 12 Jahren)", "die Grundschule", "die Universität",
                                         "der Kindergarten"], 0,
   "In Spanien geht man bis etwa 12 in den colegio (primaria) und danach ins instituto (ESO).")
tf("Die Sommerferien in Spanien sind meist länger als in Deutschland (oft von Ende Juni bis Mitte September).", True,
   "Richtig. Wegen der Hitze im Sommer sind die Sommerferien in Spanien deutlich länger.")
mc("Welche Note ist in Spanien die beste?", ["10 (sobresaliente)", "1 (sehr gut)", "6", "0"], 0,
   "In Spanien gibt es Noten von 0 bis 10. 10 ist die beste Note, ab 5 hat man bestanden.")
cloze("Ergänze mit gustar: Me ___ la biología, pero no me ___ las matemáticas.", [["gusta"], ["gustan"]],
      "gusta bei einer Sache (Singular), gustan bei mehreren (Plural).")
es("Übersetze: Ich habe am Montag Englisch.", ["El lunes tengo inglés.", "Tengo inglés el lunes.", "Los lunes tengo inglés.",
                                                "Tengo inglés los lunes."],
   "Am Montag = el lunes (ohne en). Schulfächer und Sprachen klein.")
order("Ordne den Schultag.", ["Llego al instituto a las ocho.", "Tengo tres clases.", "A las once es el recreo.",
                              "Después tengo dos clases más.", "A las dos vuelvo a casa."], "Die Uhrzeiten helfen beim Ordnen.")
mc("Welches Wort passt nicht in die Reihe?", ["la falda", "el cuaderno", "el bolígrafo", "la regla"], 0,
   "la falda (Rock) ist Kleidung, die anderen sind Schulsachen.")
free("Beschreibe auf Spanisch deinen Schultag: Wann beginnt die Schule, welche Fächer hast du, was magst du (4–5 Sätze)?",
     "Las clases empiezan a las siete y media. Los lunes tengo matemáticas, inglés y español. Mi asignatura favorita es "
     "la historia. No me gusta la física. A la una y media vuelvo a casa.",
     ["Uhrzeiten richtig angegeben", "Schulfächer genannt", "gusta/gustan richtig", "Verben konjugiert"])
cloze("Ergänze: ¿Cuántos alumnos hay en tu clase? – ___ veintiocho alumnos.", [["Hay", "hay"]],
      "Auf eine Frage mit hay antwortet man mit hay: Hay veintiocho alumnos.")
es("Übersetze: Mein Lieblingsfach ist Kunst.", ["Mi asignatura favorita es el arte.", "Mi asignatura favorita es arte.",
                                                "Mi asignatura preferida es el arte.", "Mi asignatura preferida es arte.",
                                                "Mi asignatura favorita es la plástica.", "Mi asignatura favorita es plástica."],
   "Lieblings… = … favorito/favorita. Kunst heißt als Schulfach el arte oder la (educación) plástica.")
mc("Was bedeutet „Tenemos que hacer los deberes.“?", ["Wir müssen die Hausaufgaben machen.", "Wir machen gern Hausaufgaben.",
                                                      "Wir haben keine Hausaufgaben.", "Wir haben die Hausaufgaben gemacht."], 0,
   "tener que + Infinitiv = müssen.")
mc("Was sagt die Lehrerin, wenn ihr die Bücher öffnen sollt?", ["Abrid los libros.", "Cerrad los libros.", "Escuchad.", "Sentaos."], 0,
   "abrir = öffnen. abrid ist der Imperativ für vosotros (ihr).")

# ------------------------------------------------------------------ Freizeit, Hobbys, gustar (7/8)
topic("tiempo_libre")
vocab([("nadar", "schwimmen", []), ("bailar", "tanzen", []), ("leer", "lesen", []), ("cantar", "singen", []),
       ("dibujar", "zeichnen", ["malen"]), ("montar en bicicleta", "Fahrrad fahren", ["Rad fahren", "radfahren"]),
       ("ver la tele", "fernsehen", ["Fernsehen schauen", "fernsehen schauen"]), ("escuchar música", "Musik hören", []),
       ("salir con amigos", "mit Freunden ausgehen", ["mit Freunden weggehen", "mit Freunden rausgehen"]),
       ("el fin de semana", "das Wochenende", []), ("la película", "der Film", []), ("el partido", "das Spiel (Sport)", ["Spiel", "Match"]),
       ("el equipo", "die Mannschaft", ["Team"]), ("la canción", "das Lied", ["Song"]), ("el tiempo libre", "die Freizeit", [])])
cloze("Ergänze gusta oder gustan: Me ___ el fútbol.", [["gusta"]], "el fútbol ist eine Sache (Singular) → gusta.")
cloze("Ergänze gusta oder gustan: Me ___ los videojuegos.", [["gustan"]], "los videojuegos ist Plural → gustan.")
cloze("Ergänze gusta oder gustan: Nos ___ bailar y cantar.", [["gusta"]], "Vor Verben im Infinitiv steht immer gusta, auch bei mehreren.")
match("Ordne die Pronomen bei gustar zu.", [["ich", "me gusta"], ["du", "te gusta"], ["er/sie", "le gusta"], ["wir", "nos gusta"],
                                           ["ihr", "os gusta"]], "Bei gustar steht ein Pronomen davor: me, te, le, nos, os, les.")
cloze("Ergänze das Pronomen: A Ben ___ gusta nadar.", [["le"]], "A Ben (ihm) → le gusta. Bei mehreren Personen: les gusta.")
cloze("Ergänze das Pronomen: A mis padres ___ gusta viajar.", [["les"]], "mis padres = sie (Plural) → les.")
mc("Was bedeutet „A mí no me gusta nada el baloncesto.“?", ["Ich mag Basketball überhaupt nicht.", "Ich mag Basketball sehr.",
                                                           "Ich spiele nie Basketball.", "Mir gefällt nur Basketball."], 0,
   "no … nada = überhaupt nicht. A mí betont „ich“.")
mc("Welcher Satz ist richtig?", ["Me encantan los perros.", "Me encanta los perros.", "Yo encanto los perros.", "Me encantas los perros."], 0,
   "encantar (sehr mögen, lieben) funktioniert wie gustar: los perros (Plural) → encantan.")
mc("Wie sagst du „Ich mag Musik auch.“, wenn jemand „Me gusta la música.“ sagt?", ["A mí también.", "A mí tampoco.", "Yo también.",
                                                                                   "Yo tampoco."], 0,
   "Bei gustar antwortet man mit a mí también / a mí tampoco. „Yo también“ passt zu normalen Verben (Yo juego al tenis. – Yo también.)")
mc("Antwort auf „No me gusta el pescado.“ – Du magst ihn auch nicht:", ["A mí tampoco.", "A mí también.", "Yo no.", "A mí sí."], 0,
   "tampoco = auch nicht. A mí sí = Ich schon.")
cloze("Ergänze: Ben juega ___ fútbol y Lea toca ___ guitarra.", [["al"], ["la"]],
      "Sport: jugar a (+ el = al). Instrument: tocar + Artikel.")
mc("Welches Verb passt? Mia ___ el piano.", ["toca", "juega", "hace", "va"], 0, "Instrumente spielt man mit tocar.")
mc("Welches Verb passt? Mis amigos ___ al tenis.", ["juegan", "tocan", "hacen", "están"], 0, "Ballspiele: jugar a.")
mc("Welches Verb passt? Los domingos ___ deporte.", ["hago", "juego", "toco", "voy"], 0, "Sport treiben = hacer deporte.")
es("Bilde die Form: tú (preferir)", ["prefieres"], "preferir (e → ie): prefiero, prefieres, prefiere, preferimos, preferís, prefieren.")
es("Bilde die Form: yo (salir)", ["salgo"], "salir ist in der 1. Person unregelmäßig: salgo, sales, sale …")
es("Übersetze: Ich gehe am Wochenende ins Kino.", ["El fin de semana voy al cine.", "Voy al cine el fin de semana."],
   "ir a + el cine → voy al cine.")
mc("Was bedeutet „¿Quedamos el sábado?“", ["Treffen wir uns am Samstag?", "Bleiben wir am Samstag zu Hause?",
                                          "Was machen wir am Samstag?", "Hast du am Samstag Zeit?"], 0,
   "quedar (con alguien) = sich verabreden/treffen.")
order("Ordne die Verabredung.", ["¿Quieres ir al cine el viernes?", "¡Sí, vale! ¿A qué hora?", "A las seis.",
                                 "¿Dónde quedamos?", "Delante del cine."], "Vorschlag – Zusage – Uhrzeit – Treffpunkt.")
mc("Was bedeutet „Lo siento, no puedo.“?", ["Tut mir leid, ich kann nicht.", "Ich sehe es nicht.", "Ich will nicht.",
                                            "Das weiß ich nicht."], 0, "So sagt man höflich ab.")
mc("Wie oft? „a veces“ bedeutet …", ["manchmal", "immer", "nie", "oft"], 0, "siempre = immer, a menudo = oft, a veces = manchmal, nunca = nie.")
order("Ordne von „immer“ bis „nie“.", ["siempre", "a menudo", "a veces", "nunca"], "Häufigkeitsadverbien: immer → oft → manchmal → nie.")
mc("Welcher Satz bedeutet „Ich lese nie Comics.“?", ["Nunca leo cómics.", "Siempre leo cómics.", "Nunca no leo cómics.", "Leo nunca cómics."], 0,
   "nunca vor dem Verb ersetzt no. Oder: No leo nunca cómics.")
tf("Fußball ist in Spanien sehr beliebt. Real Madrid und der FC Barcelona sind bekannte Vereine.", True,
   "Richtig. Ein Spiel zwischen den beiden heißt „el clásico“.")
mc("Welcher Tanz kommt ursprünglich aus Andalusien (Südspanien)?", ["der Flamenco", "der Tango", "der Walzer", "der Samba"], 0,
   "Flamenco stammt aus Andalusien. Tango kommt aus Argentinien und Uruguay, Samba aus Brasilien.")
cloze("Ergänze: Me gusta mucho ___ (tanzen) y ___ (singen).", [["bailar"], ["cantar"]], "Nach gustar steht das Verb im Infinitiv.")
es("Übersetze: Wir mögen Tiere.", ["Nos gustan los animales."], "nos gustan, weil los animales Plural ist. Artikel nicht vergessen.")
mc("Was bedeutet „¿Qué haces en tu tiempo libre?“", ["Was machst du in deiner Freizeit?", "Wie viel Freizeit hast du?",
                                                    "Wann hast du frei?", "Was hast du gestern gemacht?"], 0,
   "hacer = machen, el tiempo libre = die Freizeit.")
tf("„Me gustan jugar al fútbol.“ ist richtig.", False, "Falsch. Vor einem Infinitiv steht gusta: Me gusta jugar al fútbol.")
free("Schreibe auf Spanisch, was du in deiner Freizeit machst und was du (nicht) magst (4–5 Sätze).",
     "En mi tiempo libre juego al baloncesto y toco la guitarra. Los fines de semana salgo con mis amigos. "
     "Me encanta ver películas. No me gustan los videojuegos.",
     ["mindestens drei Freizeitaktivitäten", "gusta/gustan richtig", "jugar a / tocar richtig", "Verben konjugiert"])

# ------------------------------------------------------------------ Essen, Einkaufen, Küche (7/8)
topic("comida")
vocab([("el pan", "das Brot", ["Brötchen"]), ("la leche", "die Milch", []), ("el queso", "der Käse", []),
       ("la manzana", "der Apfel", []), ("el agua", "das Wasser", []), ("el pollo", "das Hähnchen", ["Huhn", "Hühnchen", "Hähnchenfleisch"]),
       ("las patatas", "die Kartoffeln", ["Kartoffel"]), ("el pescado", "der Fisch", []), ("la carne", "das Fleisch", []),
       ("el huevo", "das Ei", []), ("el zumo de naranja", "der Orangensaft", ["O-Saft", "Orangensaft"]),
       ("las verduras", "das Gemüse", ["Gemüse"]), ("el desayuno", "das Frühstück", []),
       ("la cena", "das Abendessen", ["Abendbrot"]), ("la fruta", "das Obst", ["Frucht"]),
       ("el tomate", "die Tomate", [])])
tf("„el agua“ ist weiblich, obwohl der Artikel el davorsteht.", True,
   "Richtig. Vor betontem a- steht el: el agua fría, aber las aguas.")
match("Ordne die Mahlzeiten zu.", [["el desayuno", "Frühstück"], ["la comida", "Mittagessen"], ["la merienda", "Nachmittagsimbiss"],
                                  ["la cena", "Abendessen"]], "In Spanien isst man oft erst gegen 14 Uhr zu Mittag und nach 21 Uhr zu Abend.")
tf("In Spanien isst man meist später zu Abend als in Deutschland, oft erst gegen 21 oder 22 Uhr.", True,
   "Richtig. Auch das Mittagessen ist später, meist zwischen 14 und 15 Uhr.")
match("Ordne die Gerichte ihrer Herkunft zu.", [["la paella", "Valencia (Spanien)"], ["los tacos", "México"],
                                               ["el gazpacho", "Andalucía (Spanien)"], ["las arepas", "Venezuela y Colombia"]],
      "Spanisch spricht man in über 20 Ländern, jedes hat eigene Gerichte.")
mc("Was ist „gazpacho“?", ["eine kalte Gemüsesuppe mit Tomaten", "ein Reisgericht mit Meeresfrüchten", "ein süßes Gebäck",
                           "ein warmes Bohnengericht"], 0, "Gazpacho isst man kalt, besonders im heißen Sommer in Südspanien.")
mc("Was sind „tapas“?", ["kleine Portionen verschiedener Speisen", "ein Getränk", "ein Nachtisch aus Milch", "ein Fischgericht"], 0,
   "Tapas sind kleine Häppchen, die man oft mit Freunden teilt.")
mc("Was ist eine „tortilla española“?", ["ein Omelett mit Kartoffeln und Eiern", "ein Maisfladen", "ein Brot mit Tomate",
                                        "ein Hähnchengericht"], 0,
   "In Spanien ist die tortilla ein Kartoffelomelett. In Mexiko ist eine tortilla dagegen ein Maisfladen.")
mc("Im Restaurant: Was bedeutet „¿Qué desea?“", ["Was möchten Sie?", "Was kostet das?", "Wo ist die Toilette?", "Hat es geschmeckt?"], 0,
   "desear = wünschen. So fragt die Bedienung höflich.")
order("Ordne das Gespräch im Restaurant.", ["Buenas tardes, ¿qué desean?", "Para mí, una paella, por favor.", "¿Y para beber?",
                                            "Un agua sin gas.", "¿Algo más?", "No, gracias. La cuenta, por favor."],
      "Bestellung Essen, dann Getränk, am Ende die Rechnung.")
es("Wie bittest du im Restaurant um die Rechnung?", ["La cuenta, por favor.", "¿Me trae la cuenta, por favor?",
                                                       "¿Nos trae la cuenta, por favor?"],
   "la cuenta = die Rechnung.")
mc("Was bedeutet „Quisiera un bocadillo de queso.“?", ["Ich hätte gern ein Käsebrötchen.", "Ich esse ein Käsebrötchen.",
                                                       "Ich mag kein Käsebrötchen.", "Ich mache ein Käsebrötchen."], 0,
   "quisiera = ich hätte gern (höflich). Un bocadillo ist ein belegtes Baguettebrötchen.")
mc("Im Geschäft: Wie fragst du nach dem Preis?", ["¿Cuánto cuesta?", "¿Cuántos años tiene?", "¿Qué hora es?", "¿Cómo está?"], 0,
   "¿Cuánto cuesta? (eine Sache) – ¿Cuánto cuestan? (mehrere).")
cloze("Ergänze: ¿Cuánto ___ las manzanas? – ___ dos euros el kilo.", [["cuestan"], ["Cuestan", "cuestan", "Son", "son"]],
      "costar (o → ue): cuesta, cuestan. las manzanas ist Plural → cuestan.")
match("Ordne die Mengenangaben zu.", [["un kilo de", "ein Kilo"], ["medio kilo de", "ein halbes Kilo"], ["una botella de", "eine Flasche"],
                                     ["un paquete de", "eine Packung"], ["una docena de", "ein Dutzend"]],
      "Nach Mengenangaben steht de ohne Artikel: un kilo de tomates.")
es("Übersetze: ein Liter Milch", ["un litro de leche"], "Mengenangabe + de + Nomen ohne Artikel.")
match("Ordne die Geschäfte zu.", [["la panadería", "Bäckerei"], ["la carnicería", "Fleischerei"], ["la frutería", "Obstladen"],
                                 ["el supermercado", "Supermarkt"], ["la pescadería", "Fischgeschäft"]],
      "Geschäfte enden oft auf -ería: pan → panadería.")
cloze("Ersetze das Nomen durch ein Pronomen: ¿Compras el pan? – Sí, ___ compro.", [["lo"]],
      "el pan (männlich) → lo. Das Objektpronomen steht vor dem konjugierten Verb.")
cloze("Ersetze das Nomen durch ein Pronomen: ¿Comes las uvas? – Sí, ___ como.", [["las"]], "las uvas (weiblich Plural) → las.")
cloze("Ersetze das Nomen durch ein Pronomen: ¿Bebes la leche? – No, no ___ bebo.", [["la"]], "la leche → la. no steht vor dem Pronomen.")
mc("Welches Pronomen passt? ¿Dónde están los tomates? – ___ tengo yo.", ["Los", "Las", "Le", "Lo"], 0, "los tomates → los.")
cloze("Ergänze den Demonstrativbegleiter: Quiero ___ pastel (dieser hier) y ___ galletas (diese hier).", [["este"], ["estas"]],
      "este (männlich), esta (weiblich), estos, estas (Plural).")
mc("Was bedeutet „Tengo hambre.“?", ["Ich habe Hunger.", "Ich habe Durst.", "Ich bin satt.", "Ich habe keine Zeit."], 0,
   "tener hambre = Hunger haben, tener sed = Durst haben.")
es("Übersetze: Ich habe Durst.", ["Tengo sed."], "Durst haben = tener sed.")
mc("Was bedeutet „Está muy rico.“ beim Essen?", ["Es schmeckt sehr gut.", "Es ist sehr teuer.", "Es ist sehr scharf.", "Es ist sehr viel."], 0,
   "Beim Essen heißt rico „lecker“. estar rico = gut schmecken.")
tf("„el chocolate con churros“ ist ein beliebtes spanisches Frühstück oder ein Snack.", True,
   "Richtig. Churros sind frittiertes Spritzgebäck, das man in dicke heiße Schokolade tunkt.")
free("Du bist mit Freunden in einer spanischen Tapas-Bar. Schreibe einen kurzen Dialog mit der Bedienung (Bestellung von Essen und Getränk, Frage nach dem Preis).",
     "– Hola, ¿qué queréis? – Para mí, una tortilla y un zumo de naranja, por favor. – Y yo quiero unas patatas bravas y un agua. "
     "– Muy bien. – ¿Cuánto es? – Son doce euros.",
     ["Begrüßung und Bestellung", "höfliche Formen (por favor, quisiera)", "Frage nach dem Preis", "Lebensmittel richtig mit Artikel"])
cloze("Ergänze: Para beber, quiero un vaso ___ agua.", [["de"]], "ein Glas Wasser = un vaso de agua.")
tf("Eine Paella wird traditionell in einer großen, flachen Pfanne gekocht.", True,
   "Richtig. Die Pfanne heißt selbst „paella“ oder „paellera“. Hauptzutat ist Reis.")
mc("Welches Wort gehört NICHT zu den Getränken?", ["el arroz", "el zumo", "el café", "el agua"], 0, "el arroz ist Reis.")

# ------------------------------------------------------------------ Wohnort, Stadt, Weg, Wetter (7/8)
topic("ciudad")
vocab([("la estación", "der Bahnhof", []), ("el ayuntamiento", "das Rathaus", []), ("la iglesia", "die Kirche", []),
       ("el museo", "das Museum", []), ("la plaza", "der Platz", []), ("el puente", "die Brücke", []),
       ("el piso", "die Wohnung", ["Etage", "Stockwerk"]), ("el pueblo", "das Dorf", []), ("el río", "der Fluss", []),
       ("la montaña", "der Berg", ["Gebirge"]), ("el mar", "das Meer", ["See", "die See"]),
       ("la farmacia", "die Apotheke", []), ("el hospital", "das Krankenhaus", ["Klinik"]),
       ("la biblioteca", "die Bibliothek", ["Bücherei"]), ("la parada de autobús", "die Bushaltestelle", ["Haltestelle"])])
match("Ordne die Präpositionen zu.", [["al lado de", "neben"], ["delante de", "vor"], ["detrás de", "hinter"], ["enfrente de", "gegenüber"],
                                     ["entre", "zwischen"]], "Bei Präpositionen mit de: de + el = del (al lado del banco).")
cloze("Ergänze: La farmacia está al lado ___ banco.", [["del"]], "al lado de + el banco → al lado del banco.")
cloze("Ergänze: El cine está ___ la plaza y el museo. (zwischen)", [["entre"]], "entre … y … = zwischen … und …")
mc("Was bedeutet „Sigue todo recto.“?", ["Geh immer geradeaus.", "Bieg rechts ab.", "Geh zurück.", "Überquere die Straße."], 0,
   "seguir todo recto = geradeaus gehen. Sigue ist der Imperativ (tú).")
match("Ordne die Wegbeschreibungen zu.", [["Gira a la derecha.", "Bieg rechts ab."], ["Gira a la izquierda.", "Bieg links ab."],
                                         ["Cruza la calle.", "Überquere die Straße."], ["Toma la segunda calle.", "Nimm die zweite Straße."]],
      "Imperativ für tú = 3. Person Singular Präsens: gira, cruza, toma.")
es("Bilde den Imperativ (tú) von „girar“: ___ a la derecha.", ["Gira", "gira"],
   "Bejahter Imperativ tú bei regelmäßigen Verben = 3. Person Singular Präsens: gira.")
es("Bilde den Imperativ (tú) von „cruzar“: ___ la plaza.", ["Cruza", "cruza"], "cruzar → cruza.")
mc("Was ist der bejahte Imperativ (tú) von „venir“?", ["ven", "viene", "vienes", "veni"], 0,
   "Einige Imperative sind unregelmäßig und kurz: ven (venir), ten (tener), pon (poner), sal (salir), haz (hacer), di (decir), ve (ir).")
mc("Was ist der bejahte Imperativ (tú) von „hacer“?", ["haz", "hace", "haces", "hago"], 0, "hacer → haz: ¡Haz los deberes!")
mc("Wie fragst du höflich nach dem Weg?", ["Perdón, ¿dónde está la estación?", "¿Dónde estás tú, estación?", "¡Ven a la estación!",
                                          "La estación, ¿qué es?"], 0, "Perdón / Perdone = Entschuldigung. Dann die Frage mit dónde está.")
cloze("Ergänze ser/estar/hay: En mi ciudad ___ un castillo. El castillo ___ en una montaña.", [["hay"], ["está"]],
      "un castillo (unbestimmt) → hay. el castillo (bestimmt, Lage) → está.")
mc("Was bedeutet „Vivo en un pueblo pequeño cerca de Erfurt.“?", ["Ich wohne in einem kleinen Dorf in der Nähe von Erfurt.",
                                                                  "Ich wohne in einer kleinen Stadt weit weg von Erfurt.",
                                                                  "Ich wohne in einem kleinen Haus in Erfurt.",
                                                                  "Ich wohne in der Mitte von Erfurt."], 0,
   "cerca de = in der Nähe von, lejos de = weit weg von.")
match("Ordne die Städte den Ländern zu.", [["Madrid", "España"], ["Ciudad de México", "México"], ["Buenos Aires", "Argentina"],
                                         ["Bogotá", "Colombia"], ["Lima", "Perú"]], "Das sind die Hauptstädte dieser Länder.")
mc("Welche Stadt ist die Hauptstadt Spaniens?", ["Madrid", "Barcelona", "Sevilla", "Valencia"], 0, "Madrid liegt in der Mitte Spaniens.")
mc("In welcher Stadt steht die Kirche „Sagrada Familia“ von Antoni Gaudí?", ["Barcelona", "Madrid", "Granada", "Bilbao"], 0,
   "Die Sagrada Familia in Barcelona wird seit 1882 gebaut.")
mc("In welcher Region liegt Barcelona? Dort spricht man auch Katalanisch.", ["Cataluña", "Andalucía", "Galicia", "Castilla"], 0,
   "In Spanien gibt es weitere Sprachen: Katalanisch, Galicisch und Baskisch.")
mc("Wie heißt die große Burg- und Palastanlage in Granada?", ["la Alhambra", "el Prado", "la Mezquita", "el Escorial"], 0,
   "Die Alhambra wurde von maurischen Herrschern gebaut. Granada liegt in Andalusien.")
tf("Die Pyrenäen (los Pirineos) bilden die Grenze zwischen Spanien und Frankreich.", True, "Richtig. Das Gebirge liegt im Norden Spaniens.")
match("Ordne die Wetterausdrücke zu.", [["Hace sol.", "Die Sonne scheint."], ["Hace frío.", "Es ist kalt."], ["Hace calor.", "Es ist heiß."],
                                       ["Llueve.", "Es regnet."], ["Nieva.", "Es schneit."]],
      "Viele Wetterausdrücke bildet man mit hace: hace sol, hace viento, hace buen tiempo.")
es("Wie fragst du nach dem Wetter? (Wie ist das Wetter?)", ["¿Qué tiempo hace?"], "el tiempo = das Wetter (und die Zeit).")
mc("Was bedeutet „Está nublado.“?", ["Es ist bewölkt.", "Es ist neblig und kalt.", "Es ist windig.", "Es ist sonnig."], 0,
   "nublado = bewölkt. Hay niebla = Es ist neblig.")
cloze("Ergänze: Hoy ___ mucho viento.", [["hace"]], "Wind: hace viento.")
match("Ordne die Jahreszeiten zu.", [["la primavera", "Frühling"], ["el verano", "Sommer"], ["el otoño", "Herbst"], ["el invierno", "Winter"]],
      "Jahreszeiten schreibt man klein.")
tf("Wenn in Spanien Sommer ist, ist in Argentinien Winter.", True,
   "Richtig. Argentinien liegt auf der Südhalbkugel, dort sind die Jahreszeiten umgekehrt.")
order("Ordne die Wegbeschreibung vom Bahnhof zum Museum.", ["Sal de la estación.", "Gira a la izquierda.", "Sigue todo recto hasta la plaza.",
                                                           "Cruza la plaza.", "El museo está enfrente de la iglesia."],
      "Eine Wegbeschreibung beginnt am Startpunkt und endet am Ziel.")
free("Beschreibe auf Spanisch deinen Wohnort: Wo liegt er, was gibt es dort, was gefällt dir (4–5 Sätze)?",
     "Vivo en Jena, una ciudad en Turingia. Está en el este de Alemania. En Jena hay una universidad y un río, el Saale. "
     "El centro es bonito. Me gusta porque hay muchos parques.",
     ["Lage mit estar", "Sehenswürdigkeiten mit hay", "Begründung mit porque", "Adjektive angeglichen"])
es("Übersetze: Der Park ist hinter dem Rathaus.", ["El parque está detrás del ayuntamiento."],
   "Lage → estar. detrás de + el → detrás del.")
mc("Welcher Fluss fließt durch Sevilla?", ["el Guadalquivir", "el Ebro", "el Tajo", "el Duero"], 0,
   "Der Guadalquivir fließt durch Andalusien und Sevilla in den Atlantik.")
tf("In Brasilien ist Spanisch die Amtssprache.", False, "Falsch. In Brasilien spricht man Portugiesisch.")
mc("In wie vielen Ländern ist Spanisch Amtssprache?", ["in etwa 20 Ländern", "in 2 Ländern", "in etwa 50 Ländern", "in 5 Ländern"], 0,
   "Spanisch ist in etwa 20 Ländern Amtssprache, die meisten liegen in Lateinamerika.")

# ------------------------------------------------------------------ Tagesablauf, reflexive Verben (7/8)
topic("rutina")
REFL = {
    "levantarse": ["me levanto", "te levantas", "se levanta", "nos levantamos", "os levantáis", "se levantan"],
    "ducharse": ["me ducho", "te duchas", "se ducha", "nos duchamos", "os ducháis", "se duchan"],
    "acostarse": ["me acuesto", "te acuestas", "se acuesta", "nos acostamos", "os acostáis", "se acuestan"],
    "despertarse": ["me despierto", "te despiertas", "se despierta", "nos despertamos", "os despertáis", "se despiertan"],
    "vestirse": ["me visto", "te vistes", "se viste", "nos vestimos", "os vestís", "se visten"],
    "lavarse": ["me lavo", "te lavas", "se lava", "nos lavamos", "os laváis", "se lavan"],
}
for v, f in REFL.items():
    cloze(f"Konjugiere „{v}“: yo ___, tú ___, nosotros ___", [[f[0]], [f[1]], [f[3]]],
          f"{v}: " + ", ".join(f) + ".", "Reflexivpronomen me, te, se, nos, os, se vor dem Verb.")
    es(f"Bilde die Form mit Pronomen: ellos ({v})", [f[5]], f"ellos → se: {f[5]}.")
match("Ordne die Reflexivpronomen zu.", [["yo", "me"], ["tú", "te"], ["nosotros", "nos"], ["vosotros", "os"], ["él/ellos", "se"]],
      "Das Reflexivpronomen passt zur Person: me ducho, te duchas …")
vocab([("despertarse", "aufwachen", []), ("levantarse", "aufstehen", []), ("ducharse", "duschen", ["sich duschen"]),
       ("lavarse los dientes", "sich die Zähne putzen", ["Zähne putzen"]), ("vestirse", "sich anziehen", ["anziehen"]),
       ("peinarse", "sich kämmen", ["kämmen", "sich die Haare kämmen"]), ("acostarse", "ins Bett gehen", ["schlafen gehen", "sich hinlegen"]),
       ("desayunar", "frühstücken", []), ("volver a casa", "nach Hause zurückkehren", ["nach Hause kommen", "nach Hause gehen", "heimkommen"]),
       ("dormir", "schlafen", [])])
mc("Was bedeutet „Me levanto a las seis y media.“?", ["Ich stehe um halb sieben auf.", "Ich stehe um sechs Uhr dreißig ins Bett.",
                                                      "Ich wache um halb sechs auf.", "Ich gehe um halb sieben los."], 0,
   "seis y media = 6:30 = halb sieben.")
cloze("Ergänze das Pronomen: Mi hermana ___ ducha por la mañana.", [["se"]], "mi hermana = sie → se ducha.")
cloze("Ergänze das Pronomen: Nosotros ___ acostamos tarde.", [["nos"]], "nosotros → nos.")
mc("Wo steht das Reflexivpronomen bei „ir a + Infinitiv“?", ["Voy a levantarme. / Me voy a levantar. (beides geht)",
                                                           "nur: Me voy a levantar.", "nur: Voy a me levantar.", "nur: Voy levantarme a."], 0,
   "Beim Infinitiv kann das Pronomen angehängt werden (levantarme) oder vor dem konjugierten Verb stehen.")
es("Hänge das Pronomen an: Tengo que (ducharse, yo) → Tengo que …", ["ducharme"], "Beim Infinitiv hängt man das Pronomen an: ducharme.")
mc("Welches Verb ist hier NICHT reflexiv gebraucht?", ["Desayuno a las siete.", "Me visto rápido.", "Se acuesta a las diez.",
                                                       "Nos levantamos tarde."], 0, "desayunar (frühstücken) ist nicht reflexiv.")
order("Ordne den Tagesablauf von Jonas.", ["Jonas se despierta a las seis.", "Se levanta y se ducha.", "Desayuna con su familia.",
                                           "Va al instituto en autobús.", "Por la tarde hace los deberes.", "A las diez se acuesta."],
      "Morgens → Schule → Nachmittag → Abend.")
match("Ordne die Tageszeiten zu.", [["por la mañana", "morgens/vormittags"], ["por la tarde", "nachmittags"],
                                   ["por la noche", "abends/nachts"], ["a mediodía", "mittags"]],
      "por la mañana / tarde / noche ohne Uhrzeit. Mit Uhrzeit: a las ocho de la mañana.")
mc("Was bedeutet „primero … después … luego … al final“?", ["zuerst … danach … dann … am Ende", "immer … nie … manchmal … oft",
                                                           "heute … morgen … gestern … jetzt", "hier … dort … oben … unten"], 0,
   "Diese Wörter verbinden die Schritte eines Tagesablaufs.")
tf("„acostarse“ ist diphthongierend: me acuesto, aber nos acostamos.", True, "Richtig: o → ue außer bei nosotros und vosotros.")
es("Übersetze: Um wie viel Uhr stehst du auf?", ["¿A qué hora te levantas?"], "A qué hora + te levantas (tú).")
es("Übersetze: Ich ziehe mich schnell an.", ["Me visto rápido.", "Me visto rápidamente.", "Me visto deprisa."],
   "vestirse (e → i): me visto.")
mc("Was ist richtig? „Ich wasche mir die Hände.“", ["Me lavo las manos.", "Me lavo mis manos.", "Lavo me las manos.", "Me lava las manos."], 0,
   "Bei Körperteilen steht im Spanischen der Artikel statt des Possessivbegleiters: me lavo las manos.")
free("Beschreibe auf Spanisch deinen Tagesablauf an einem Schultag (5–6 Sätze) und verwende mindestens drei reflexive Verben.",
     "Me despierto a las seis y cuarto. Primero me ducho y me visto. Después desayuno con mi madre. A las siete y media "
     "voy al instituto. Por la tarde hago los deberes. A las diez me acuesto.",
     ["mindestens drei reflexive Verben richtig", "Uhrzeiten", "Verbindungswörter (primero, después …)", "Verben konjugiert"])
mc("Was bedeutet „Me pongo la chaqueta.“?", ["Ich ziehe die Jacke an.", "Ich lege die Jacke hin.", "Ich kaufe die Jacke.",
                                            "Ich ziehe die Jacke aus."], 0, "ponerse = (Kleidung) anziehen, quitarse = ausziehen.")
cloze("Ergänze llamarse: Mi amiga ___ Lea y sus hermanos ___ Ben y Jonas.", [["se llama"], ["se llaman"]],
      "llamarse ist reflexiv: se llama (sie), se llaman (sie, Plural).")
es("Bilde die Form mit Pronomen: vosotros (levantarse)", ["os levantáis"], "vosotros → os, Endung -áis.")
es("Bilde die Form mit Pronomen: ella (sentarse)", ["se sienta"], "sentarse (e → ie): me siento, te sientas, se sienta …")
mc("Was bedeutet „En clase a veces me aburro.“?", ["Im Unterricht langweile ich mich manchmal.", "Im Unterricht schlafe ich manchmal.",
                                                   "Im Unterricht freue ich mich immer.", "Im Unterricht ärgere ich mich nie."], 0,
   "aburrirse = sich langweilen.")
cloze("Ergänze: Los sábados ___ (dormir, yo) hasta las diez.", [["duermo"]], "dormir (o → ue): duermo, duermes, duerme, dormimos …")
match("Ordne die Gegensätze zu.", [["temprano", "früh"], ["tarde", "spät"], ["rápido", "schnell"], ["despacio", "langsam"]],
      "tarde heißt auch „Nachmittag“: la tarde.")
es("Übersetze: Wir gehen um 22 Uhr ins Bett.", ["Nos acostamos a las diez.", "Nos acostamos a las diez de la noche.",
                                                 "Nos vamos a la cama a las diez.", "Nos vamos a la cama a las diez de la noche."],
   "acostarse → nos acostamos. 22 Uhr sagt man meist „las diez (de la noche)“.")
mc("Was bedeutet „Los domingos me quedo en casa.“?", ["Sonntags bleibe ich zu Hause.", "Am Sonntag gehe ich nach Hause.",
                                                     "Sonntags räume ich mein Zimmer auf.", "Am Sonntag bin ich nicht zu Hause."], 0,
   "quedarse = bleiben.")

# ------------------------------------------------------------------ ir a, tener que, estar + gerundio (7/8)
topic("futuro")
IRA = [("yo", "voy a", "viajar", "Ich werde reisen."), ("tú", "vas a", "estudiar", None), ("ella", "va a", "cantar", None),
       ("nosotros", "vamos a", "comer", None), ("vosotros", "vais a", "jugar", None), ("ellos", "van a", "salir", None)]
for p, f, v, _ in IRA:
    cloze(f"Ergänze die passende Form von „ir a“ (nahe Zukunft): {p} ___ {v}", [[f]],
          f"ir a + Infinitiv: {p} {f} {v}. Die Form von ir passt zur Person.")
mc("Was drückt „ir a + Infinitiv“ aus?", ["eine Absicht oder etwas, das bald passiert", "etwas Vergangenes",
                                         "eine Gewohnheit", "einen Befehl"], 0,
   "Voy a visitar a mi abuela = Ich werde meine Oma besuchen / Ich habe vor, … zu besuchen.")
mc("Welcher Satz ist richtig?", ["Mañana voy a jugar al tenis.", "Mañana voy jugar al tenis.", "Mañana voy a juego al tenis.",
                                 "Mañana a voy jugar al tenis."], 0, "ir (konjugiert) + a + Infinitiv.")
es("Übersetze mit ir a: Wir werden einen Film sehen.", ["Vamos a ver una película."], "nosotros → vamos a + ver.")
es("Übersetze mit ir a: Was wirst du am Wochenende machen?", ["¿Qué vas a hacer el fin de semana?"], "tú → vas a + hacer.")
order("Bilde einen Satz.", ["El", "verano", "que", "viene", "vamos", "a", "ir", "a", "Málaga"],
      "el verano que viene = nächsten Sommer. vamos a ir = wir werden fahren.")
match("Ordne die Zeitangaben zu.", [["mañana", "morgen"], ["pasado mañana", "übermorgen"], ["la semana que viene", "nächste Woche"],
                                   ["el año próximo", "nächstes Jahr"], ["esta tarde", "heute Nachmittag"]],
      "Diese Zeitangaben passen gut zu ir a + Infinitiv.")
mc("Was bedeutet „Tengo que estudiar.“?", ["Ich muss lernen.", "Ich will lernen.", "Ich kann lernen.", "Ich lerne gern."], 0,
   "tener que + Infinitiv = müssen.")
cloze("Ergänze tener que: Ben ___ ___ ordenar su habitación.", [["tiene"], ["que"]], "Ben → tiene que + Infinitiv.")
cloze("Ergänze tener que: Nosotros ___ que ayudar en casa.", [["tenemos"]], "nosotros → tenemos que.")
es("Übersetze: Du musst die Hausaufgaben machen.", ["Tienes que hacer los deberes.", "Tú tienes que hacer los deberes."],
   "tú → tienes que + hacer.")
match("Ordne die Modalverben zu.", [["tener que", "müssen"], ["querer", "wollen"], ["poder", "können/dürfen"], ["deber", "sollen"]],
      "Nach diesen Verben steht der Infinitiv: Quiero ir. Puedo nadar.")
mc("Was bedeutet „¿Puedo abrir la ventana?“", ["Darf ich das Fenster öffnen?", "Muss ich das Fenster öffnen?",
                                               "Will ich das Fenster öffnen?", "Werde ich das Fenster öffnen?"], 0,
   "poder = können oder dürfen.")
cloze("Ergänze querer: Mis amigos ___ ir a la playa.", [["quieren"]], "querer (e → ie): quieren.")
cloze("Ergänze poder: ¿___ (tú) venir a mi fiesta?", [["Puedes", "puedes"]], "poder (o → ue): puedes.")
GER = [("hablar", "hablando"), ("comer", "comiendo"), ("escribir", "escribiendo"), ("leer", "leyendo"), ("dormir", "durmiendo"),
       ("jugar", "jugando")]
for inf, g in GER:
    es(f"Bilde das Gerundium von „{inf}“.", [g],
       f"{inf} → {g}. -ar → -ando, -er/-ir → -iendo." + (" Zwischen zwei Vokalen wird i zu y." if g == "leyendo" else "")
       + (" dormir ändert den Stammvokal: o → u." if g == "durmiendo" else ""))
cloze("Ergänze estar + gerundio: Ahora Mia ___ ___ (hablar) por teléfono.", [["está"], ["hablando"]],
      "estar + Gerundium beschreibt, was gerade passiert.")
cloze("Ergänze estar + gerundio: ¿Qué ___ ___ (hacer) vosotros?", [["estáis"], ["haciendo"]], "vosotros → estáis + haciendo.")
mc("Was bedeutet „Estamos comiendo.“?", ["Wir essen gerade.", "Wir haben gegessen.", "Wir werden essen.", "Wir essen immer."], 0,
   "estar + Gerundium = gerade etwas tun (Verlaufsform).")
mc("Welcher Satz beschreibt, was gerade jetzt passiert?", ["Lea está leyendo un libro.", "Lea lee libros.", "Lea va a leer un libro.",
                                                        "Lea tiene que leer un libro."], 0, "estar + leyendo = gerade lesen.")
mc("Welche Zeitform passt? „Mañana ___ a mis abuelos.“", ["voy a visitar", "estoy visitando", "visité", "visitando"], 0,
   "mañana zeigt die Zukunft → ir a + Infinitiv.")
tf("„Estoy estudiando“ bedeutet „Ich muss lernen.“", False, "Falsch. Es bedeutet „Ich lerne gerade.“ Müssen = tener que.")
mc("Welche Antwort passt? „¿Qué vas a hacer después del colegio?“", ["Voy a jugar al fútbol.", "Jugué al fútbol.",
                                                                      "Estoy jugando al fútbol.", "Juego al fútbol ayer."], 0,
   "Frage mit ir a → Antwort mit ir a.")
match("Ordne die Formen ihrer Bedeutung zu.", [["Voy a comer.", "Ich werde essen."], ["Tengo que comer.", "Ich muss essen."],
                                             ["Estoy comiendo.", "Ich esse gerade."], ["Quiero comer.", "Ich will essen."]],
      "Mit Hilfsverben drückt man Zukunft, Pflicht, Verlauf und Wunsch aus.")
mc("Was bedeutet „No tienes que venir.“?", ["Du musst nicht kommen.", "Du darfst nicht kommen.", "Du kommst nicht.", "Komm nicht!"], 0,
   "no tener que = nicht müssen. Verbot: no poder.")
order("Bilde einen Satz.", ["Esta", "tarde", "tengo", "que", "ayudar", "a", "mi", "padre"], "tener que + Infinitiv. ayudar a alguien.")
es("Übersetze: Ich will Spanisch lernen.", ["Quiero aprender español.", "Yo quiero aprender español."], "querer + Infinitiv.")
cloze("Ergänze ir a: Este verano mi familia ___ ___ viajar a México.", [["va"], ["a"]], "mi familia = sie (Singular) → va a.")
mc("Welche Form ist richtig? „Ich gehe gerade.“ (salir)", ["Estoy saliendo.", "Estoy salido.", "Estoy saliando.", "Soy saliendo."], 0,
   "salir → saliendo. Verlaufsform immer mit estar.")
tf("Bei „ir a + Infinitiv“ wird nur „ir“ konjugiert.", True, "Richtig: voy a jugar, vamos a jugar. Der Infinitiv bleibt gleich.")
es("Übersetze mit ir a: Es wird regnen.", ["Va a llover."], "Wetter: llover (regnen) → va a llover.")
mc("Was bedeutet „Hay que llevar ropa de deporte.“?", ["Man muss Sportkleidung mitbringen.", "Es gibt Sportkleidung.",
                                                      "Ich habe Sportkleidung.", "Sportkleidung ist teuer."], 0,
   "hay que + Infinitiv = man muss (allgemein). tener que bezieht sich auf eine Person.")
free("Schreibe auf Spanisch, was du in den nächsten Ferien vorhast (ir a) und was du vorher noch erledigen musst (tener que). 4–5 Sätze.",
     "En las vacaciones voy a viajar a España con mi familia. Vamos a visitar Barcelona. Voy a nadar en el mar. "
     "Pero antes tengo que hacer la maleta y tengo que estudiar para un examen.",
     ["ir a + Infinitiv mindestens zweimal", "tener que + Infinitiv", "Zeitangaben", "Formen von ir richtig"])
cloze("Ergänze deber: Lea ___ estudiar más.", [["debe"]], "deber + Infinitiv = sollen: debo, debes, debe …")
mc("Was bedeutet „Voy a ir al médico.“?", ["Ich werde zum Arzt gehen.", "Ich bin beim Arzt gewesen.", "Ich gehe gerade zum Arzt.",
                                          "Ich muss zum Arzt gehen."], 0, "ir a + ir: Das zweite ir ist der Infinitiv.")
es("Bilde das Gerundium von „decir“.", ["diciendo"], "decir ist unregelmäßig: diciendo (e → i).")
tf("Das Gerundium von „ir“ heißt „yendo“.", True, "Richtig. yendo ist eine unregelmäßige Form: Estoy yendo a casa.")
mc("Was bedeutet „Los chicos están jugando en el parque.“?", ["Die Jungen spielen gerade im Park.", "Die Jungen spielen immer im Park.",
                                                            "Die Jungen werden im Park spielen.", "Die Jungen haben im Park gespielt."], 0,
   "están jugando = spielen gerade.")

# ------------------------------------------------------------------ pretérito indefinido (7/8)
topic("indefinido")
IND = {
    "hablar": ["hablé", "hablaste", "habló", "hablamos", "hablasteis", "hablaron"],
    "comer": ["comí", "comiste", "comió", "comimos", "comisteis", "comieron"],
    "vivir": ["viví", "viviste", "vivió", "vivimos", "vivisteis", "vivieron"],
    "visitar": ["visité", "visitaste", "visitó", "visitamos", "visitasteis", "visitaron"],
    "escribir": ["escribí", "escribiste", "escribió", "escribimos", "escribisteis", "escribieron"],
}
for v, f in IND.items():
    cloze(f"Konjugiere „{v}“ im pretérito indefinido: yo ___, tú ___, él ___, ellos ___", [[f[0]], [f[1]], [f[2]], [f[5]]],
          f"{v}: " + ", ".join(f) + ". Die Formen für yo und él tragen einen Akzent.",
          "-ar: é, aste, ó, amos, asteis, aron · -er/-ir: í, iste, ió, imos, isteis, ieron", strict=True)
mc("Welche Form bedeutet „er sprach / er hat gesprochen“?", ["habló", "hablo", "habla", "hablé"], 0,
   "Der Akzent macht den Unterschied: hablo = ich spreche, habló = er sprach.")
mc("Welche Form bedeutet „ich aß / ich habe gegessen“?", ["comí", "como", "comió", "comía"], 0, "comí = ich aß. comió = er aß.")
tf("„hablamos“ kann Präsens (wir sprechen) und indefinido (wir sprachen) sein.", True,
   "Richtig. Bei -ar- und -ir-Verben ist die nosotros-Form gleich. Der Zusammenhang (ayer, hoy) entscheidet.")
match("Ordne die Formen von ir/ser im indefinido zu.", [["yo", "fui"], ["tú", "fuiste"], ["él", "fue"], ["nosotros", "fuimos"],
                                                       ["ellos", "fueron"]],
      "ir und ser haben im indefinido die gleichen Formen: fui, fuiste, fue, fuimos, fuisteis, fueron.")
es("Bilde das indefinido: yo (ir)", ["fui"], "ir → fui. Fui al cine = Ich ging ins Kino.", strict=True)
es("Bilde das indefinido: ella (ir)", ["fue"], "ir → fue (ohne Akzent).", strict=True)
es("Bilde das indefinido: yo (hacer)", ["hice"], "hacer: hice, hiciste, hizo, hicimos, hicisteis, hicieron.", strict=True)
es("Bilde das indefinido: él (hacer)", ["hizo"], "hacer → hizo. Vor o schreibt man z statt c.", strict=True)
es("Bilde das indefinido: yo (tener)", ["tuve"], "tener: tuve, tuviste, tuvo, tuvimos, tuvisteis, tuvieron.", strict=True)
es("Bilde das indefinido: nosotros (estar)", ["estuvimos"], "estar: estuve, estuviste, estuvo, estuvimos …", strict=True)
es("Bilde das indefinido: yo (jugar)", ["jugué"], "Bei -gar wird in der yo-Form -gué geschrieben, damit die Aussprache bleibt.", strict=True)
es("Bilde das indefinido: yo (buscar)", ["busqué"], "Bei -car wird in der yo-Form -qué geschrieben: buscar → busqué.", strict=True)
es("Bilde das indefinido: yo (empezar)", ["empecé"], "Bei -zar wird z vor e zu c: empezar → empecé.", strict=True)
es("Bilde das indefinido: él (leer)", ["leyó"], "leer: leí, leíste, leyó, leímos, leísteis, leyeron.", strict=True)
match("Ordne die Signalwörter zu.", [["ayer", "gestern"], ["anteayer", "vorgestern"], ["el año pasado", "letztes Jahr"],
                                    ["la semana pasada", "letzte Woche"], ["hace dos días", "vor zwei Tagen"]],
      "Diese Zeitangaben zeigen einen abgeschlossenen Zeitpunkt → indefinido.")
mc("Welcher Satz steht im indefinido?", ["Ayer visité a mi abuela.", "Visito a mi abuela.", "Voy a visitar a mi abuela.",
                                         "Estoy visitando a mi abuela."], 0, "ayer + visité (yo, indefinido).")
cloze("Ergänze das indefinido: Ayer Ben ___ (jugar) al fútbol y ___ (ganar).", [["jugó"], ["ganó"]],
      "él/ella: -ó mit Akzent.", strict=True)
cloze("Ergänze das indefinido: El sábado pasado nosotros ___ (ir) a la playa.", [["fuimos"]], "ir → fuimos.", strict=True)
cloze("Ergänze das indefinido: ¿Qué ___ (hacer, tú) ayer?", [["hiciste"]], "hacer → hiciste (tú).", strict=True)
cloze("Ergänze das indefinido: Mis padres ___ (comprar) un coche nuevo.", [["compraron"]], "ellos → -aron.", strict=True)
cloze("Ergänze das indefinido: Anoche yo ___ (ver) una película.", [["vi"]], "ver: vi, viste, vio, vimos, visteis, vieron (ohne Akzent).",
      strict=True)
es("Übersetze: Gestern war ich im Kino.", ["Ayer fui al cine.", "Ayer estuve en el cine."],
   "„ins Kino gehen“ → fui al cine. Oder „im Kino sein“ → estuve en el cine.", strict=True)
es("Übersetze: Letztes Jahr reisten wir nach Spanien.", ["El año pasado viajamos a España.", "Viajamos a España el año pasado."],
   "viajar → viajamos (nosotros).", strict=True)
order("Ordne die Erzählung.", ["El sábado pasado me levanté temprano.", "Primero desayuné con mi familia.",
                               "Después fuimos en tren a Erfurt.", "Allí visitamos la catedral.", "Por la noche volvimos a casa."],
      "Zeitangaben und Verbindungswörter zeigen die Reihenfolge.")
mc("Was bedeutet „Lea nació en 2012.“?", ["Lea wurde 2012 geboren.", "Lea zog 2012 um.", "Lea fing 2012 an zu lernen.", "Lea war 2012 krank."], 0,
   "nacer = geboren werden. nació = wurde geboren.")
mc("Welche Antwort passt? „¿Qué tal el fin de semana?“", ["Muy bien. Fui a la playa con mis amigos.", "Muy bien. Voy a la playa.",
                                                          "Mañana voy a nadar.", "Estoy en la playa."], 0,
   "Die Frage bezieht sich auf das vergangene Wochenende → indefinido.")
tf("„fue“ kann „er ging“ und „er war“ bedeuten.", True, "Richtig. ir und ser haben im indefinido dieselben Formen.")
mc("Was ist richtig? „Gestern hatte ich einen Test.“", ["Ayer tuve un examen.", "Ayer tengo un examen.", "Ayer tené un examen.",
                                                       "Ayer tuvo un examen."], 0, "tener → tuve (yo).")
mc("Welche Form gehört NICHT zum indefinido?", ["hablaba", "hablé", "hablaron", "hablaste"], 0,
   "hablaba ist das pretérito imperfecto (Klasse 8), nicht das indefinido.")
es("Bilde das indefinido: ellos (decir)", ["dijeron"], "decir: dije, dijiste, dijo, dijimos, dijisteis, dijeron.", strict=True)
es("Bilde das indefinido: yo (venir)", ["vine"], "venir: vine, viniste, vino, vinimos, vinisteis, vinieron.", strict=True)
mc("Was bedeutet „En 1492 Cristóbal Colón llegó a América.“?", ["1492 kam Christoph Kolumbus in Amerika an.",
                                                              "1492 verließ Kolumbus Amerika.", "1492 wurde Kolumbus geboren.",
                                                              "1492 entdeckte Kolumbus Spanien."], 0,
   "llegar a = ankommen in. Mit seiner Ankunft begann die spanische Eroberung (conquista) Amerikas.")
free("Erzähle auf Spanisch im pretérito indefinido, was du am letzten Wochenende gemacht hast (5 Sätze).",
     "El sábado pasado me levanté a las nueve. Por la mañana jugué al fútbol con Jonas. Por la tarde fui al cine con mi hermana. "
     "Vimos una película muy divertida. El domingo visité a mis abuelos.",
     ["Zeitangaben (el sábado pasado, ayer …)", "mindestens fünf Verben im indefinido", "unregelmäßige Formen (fui, hice …) richtig",
      "Akzente bei yo/él-Formen"])
es("Bilde das indefinido: yo (llegar)", ["llegué"], "Bei -gar wird in der yo-Form -gué geschrieben: llegué.", strict=True)
es("Bilde das indefinido: tú (estudiar)", ["estudiaste"], "tú-Form: -aste, ohne Akzent.", strict=True)
es("Bilde das indefinido: yo (poner)", ["puse"], "poner: puse, pusiste, puso, pusimos, pusisteis, pusieron.", strict=True)
es("Bilde das indefinido: ella (poder)", ["pudo"], "poder: pude, pudiste, pudo …", strict=True)
cloze("Ergänze das indefinido: Mi abuelo ___ (trabajar) muchos años en una fábrica.", [["trabajó"]],
      "él → -ó mit Akzent.", strict=True)
cloze("Ergänze das indefinido: ¿Cuándo ___ (llegar, vosotros) a Madrid?", [["llegasteis"]], "vosotros → -asteis.", strict=True)
mc("Welche Zeitangabe passt NICHT zum indefinido?", ["mañana", "ayer", "el lunes pasado", "en 2020"], 0,
   "mañana (morgen) bezieht sich auf die Zukunft.")
tf("Unregelmäßige indefinido-Formen wie hice, tuve und estuve haben keinen Akzent.", True,
   "Richtig. Nur die regelmäßigen Formen (hablé, habló) tragen einen Akzent.")
match("Ordne die indefinido-Form (yo) dem Infinitiv zu.", [["tener", "tuve"], ["estar", "estuve"], ["querer", "quise"],
                                                          ["saber", "supe"], ["venir", "vine"]],
      "Diese Verben haben einen eigenen Stamm im indefinido.")
es("Übersetze: Wir haben Pizza gegessen.", ["Comimos pizza.", "Comimos una pizza.", "Nosotros comimos pizza."],
   "comer → comimos (nosotros).", strict=True)
mc("Was bedeutet „Me gustó mucho la película.“?", ["Der Film hat mir sehr gefallen.", "Der Film gefällt mir sehr.",
                                                   "Der Film wird mir gefallen.", "Mir gefallen Filme."], 0,
   "gustó ist das indefinido von gustar.")


def main(out):
    for t in T:
        if t["format"] == "match":
            assert len({p[1] for p in t["pairs"]}) == len(t["pairs"]), t["id"]
    qs = [json.dumps({k: v for k, v in t.items() if k not in ("id", "explain", "hint")}, sort_keys=True) for t in T]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    pack = {"subject": "spanisch", "version": 1, "title": "Spanisch Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Spanisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Wiederholung aus Klasse 6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
