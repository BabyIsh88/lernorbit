"""Erzeugt mathewelt/backend/mathewelt/packs/spanisch.json (Spanisch, Gymnasium Thüringen, Klasse 6 bis 12).

Aufruf: python tools/gen_spanisch.py mathewelt/backend/mathewelt/packs/spanisch.json

Grundlage ist der Lehrplan Spanisch Gymnasium Thüringen (Erprobungsfassung, Stand 13.11.2026), Spanisch als zweite
Fremdsprache ab Klasse 6. Themen: Themenfelder der Klassenstufen 7/8 (Persönliches, Alltag, Schule, Wohn- und
Lebensraum, Natur und Umwelt, Lebensweise) und die Tabellen „Sprachliche Mittel“ für Klasse 7 und 8 (reflexive Verben,
ir a + Infinitiv, tener que, estar + gerundio, Imperativ, pretérito indefinido, Zahlen ab 100, Ordnungszahlen,
Steigerung, Demonstrativ- und Objektpronomen). Zwei Themen wiederholen Klasse 6 (Artikel, Plural, Zahlen bis 100,
Präsens, ser/estar/hay). Alle Sätze sind für Lernorbit selbst geschrieben.

Klassenstufen 9 und 10: Tabellen „Sprachliche Mittel“ Klassenstufe 9 (pretérito pluscuamperfecto, presente de subjuntivo
nach Verben des Wünschens und Wollens, bejahter und verneinter Imperativ, einfache Nebensätze im Subjuntivo) und
Klassenstufe 10 (futuro simple, condicional simple, voz pasiva, Subjuntivo nach Gefühlen, Vermutungen und unpersönlichen
Ausdrücken, Konditionalsatz) sowie die Themenfelder der Klassen 9 und 10 (Medien, Geografie und Geschichte Spaniens und
Lateinamerikas, Arbeitswelt und Berufswahl, Natur- und Umweltschutz, Werte und Normen). Der Lehrplan trennt die
Klassen 9 und 10, darum tragen diese Themen grade „9“ bzw. „10“.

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
    {"id": "q_subjuntivo", "name": "Imperfecto de subjuntivo und Bedingungssätze", "grade": "11/12"},
    {"id": "q_tiempos", "name": "Vergangenheitszeiten im Kontrast: perfecto, indefinido, imperfecto, pluscuamperfecto", "grade": "11/12"},
    {"id": "q_pronombres", "name": "Objektpronomen, Relativsätze und Satzverknüpfung", "grade": "11/12"},
    {"id": "q_historia", "name": "Geschichte: von den Hochkulturen bis zur Transición", "grade": "11/12"},
    {"id": "q_europa", "name": "Spanien und Deutschland in Europa: Autonomien, Sprachen und Zusammenleben", "grade": "11/12"},
    {"id": "q_arte", "name": "Kunst und Kultur: Malerei, Architektur, Literatur und Musik", "grade": "11/12"},
    {"id": "q_globalizacion", "name": "Globalisierung, Klimawandel und Arbeitswelt", "grade": "11/12"},
    {"id": "q_digital", "name": "Medien im digitalen Zeitalter: Meinungsfreiheit, Datenschutz und Verantwortung", "grade": "11/12"},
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


# ================================================================== Klassenstufen 9 und 10
# (neue Themen werden hier angehängt)


# ------------------------------------------------------------------ Vergangenheit: imperfecto, perfecto, pluscuamperfecto (9)
TOPICS.append({"id": "pluscuamperfecto", "name": "Erzählen in der Vergangenheit: imperfecto, perfecto und pluscuamperfecto",
               "grade": "9", "note": "imperfecto und perfecto/indefinido kommen aus Klasse 8 und werden hier wiederholt."})
topic("pluscuamperfecto")
HABIA = ["había", "habías", "había", "habíamos", "habíais", "habían"]
match("Ordne die Formen von haber im imperfecto zu.",
      [["yo", "había"], ["tú", "habías"], ["nosotros", "habíamos"], ["vosotros", "habíais"], ["ellos", "habían"]],
      "Das pluscuamperfecto bildet man mit haber im imperfecto + Partizip: había, habías, había, habíamos, habíais, habían.")
for v, part, p_i in [("hablar", "hablado", 0), ("comer", "comido", 3), ("vivir", "vivido", 5), ("salir", "salido", 1),
                     ("terminar", "terminado", 2), ("aprender", "aprendido", 4)]:
    es(f"Bilde das pluscuamperfecto: {PERS[p_i]} ({v})", [f"{HABIA[p_i]} {part}"],
       f"haber im imperfecto ({HABIA[p_i]}) + Partizip ({part}). Regelmäßig: -ar → -ado, -er/-ir → -ido.",
       "Form von haber im imperfecto + Partizip.", strict=True)
match("Ordne die unregelmäßigen Partizipien dem Infinitiv zu.",
      [["hacer", "hecho"], ["decir", "dicho"], ["ver", "visto"], ["escribir", "escrito"], ["poner", "puesto"]],
      "Diese Partizipien sind unregelmäßig und kommen sehr oft vor.")
match("Ordne die unregelmäßigen Partizipien dem Infinitiv zu (Teil 2).",
      [["volver", "vuelto"], ["abrir", "abierto"], ["romper", "roto"], ["morir", "muerto"], ["descubrir", "descubierto"]],
      "Auch zusammengesetzte Verben folgen diesem Muster: devolver → devuelto, describir → descrito.")
for v, part in [("hacer", "hecho"), ("ver", "visto"), ("escribir", "escrito"), ("volver", "vuelto"), ("abrir", "abierto"),
                ("decir", "dicho"), ("leer", "leído")]:
    es(f"Wie lautet das Partizip von „{v}“?", [part],
       f"{v} → {part}." + (" Bei leer trägt das i einen Akzent, damit es eine eigene Silbe bildet." if v == "leer" else
                           " Das Partizip ist unregelmäßig."),
       "", strict=True)
cloze("Ergänze das pluscuamperfecto: Cuando llegamos al cine, la película ya ___ ___ (empezar).",
      [["había"], ["empezado"]], "Die Handlung (Film beginnt) liegt vor einer anderen vergangenen Handlung (wir kommen an).",
      "Vorvergangenheit: había + Partizip.", strict=True)
cloze("Ergänze das pluscuamperfecto: Lea estaba cansada porque no ___ ___ (dormir) bien.",
      [["había"], ["dormido"]], "dormir ist regelmäßig im Partizip: dormido.", strict=True)
cloze("Ergänze das pluscuamperfecto: Nunca ___ ___ (ver, nosotros) el mar antes de aquel viaje.",
      [["habíamos"], ["visto"]], "ver → visto (unregelmäßig). nosotros → habíamos.", strict=True)
cloze("Ergänze das pluscuamperfecto: Ben no pudo entrar porque ___ ___ (perder) la llave.",
      [["había"], ["perdido"]], "Zuerst hatte er den Schlüssel verloren, dann konnte er nicht hinein.", strict=True)
cloze("Ergänze das pluscuamperfecto: ¿Ya ___ ___ (hacer, tú) los deberes cuando te llamé?",
      [["habías"], ["hecho"]], "hacer → hecho. tú → habías.", strict=True)
cloze("Ergänze das pluscuamperfecto: Mis padres ya ___ ___ (volver) cuando llegué a casa.",
      [["habían"], ["vuelto"]], "volver → vuelto. ellos → habían.", strict=True)
mc("Was drückt das pluscuamperfecto aus?", ["eine Handlung, die vor einer anderen vergangenen Handlung lag",
                                             "eine Handlung in der Zukunft", "eine Gewohnheit in der Gegenwart",
                                             "eine Handlung, die gerade passiert"], 0,
   "Das pluscuamperfecto entspricht dem deutschen Plusquamperfekt: Ich hatte gegessen.")
mc("Welcher Satz steht im pluscuamperfecto?", ["Mia ya había comido.", "Mia ya ha comido.", "Mia ya comió.", "Mia ya comía."], 0,
   "había + Partizip = pluscuamperfecto. ha comido ist das perfecto, comió das indefinido, comía das imperfecto.")
mc("Was bedeutet „Jonas me dijo que había aprobado el examen.“?",
   ["Jonas sagte mir, dass er die Prüfung bestanden hatte.", "Jonas sagt mir, dass er die Prüfung besteht.",
    "Jonas sagte mir, dass er die Prüfung bestehen wird.", "Jonas hat mir gesagt, dass er die Prüfung nicht bestanden hat."], 0,
   "aprobar = bestehen. había aprobado = hatte bestanden.")
es("Übersetze: Ich hatte die Tür geöffnet.", ["Había abierto la puerta.", "Yo había abierto la puerta."],
   "abrir → abierto (unregelmäßig). Ich → había.", strict=True)
es("Übersetze: Sie (Plural) hatten nichts gesagt.", ["No habían dicho nada.", "Ellos no habían dicho nada.",
                                                    "Ellas no habían dicho nada."],
   "decir → dicho. Doppelte Verneinung: no … nada.", strict=True)
tf("Beim pluscuamperfecto passt sich das Partizip an das Subjekt an: „Las chicas habían llegadas“.", False,
   "Falsch. Nach haber bleibt das Partizip unverändert: Las chicas habían llegado.")
tf("Zwischen „había“ und dem Partizip darf kein anderes Wort stehen, auch kein Pronomen.", True,
   "Richtig. Pronomen stehen davor: Ya lo había visto. (nicht: había lo visto)")
mc("Wo steht das Pronomen richtig?", ["Ya lo habíamos leído.", "Ya habíamos lo leído.", "Ya habíamos leído lo.", "Ya habíamoslo leído."], 0,
   "Objektpronomen stehen vor der konjugierten Form von haber.")
# imperfecto (Wiederholung Klasse 8)
match("Ordne die Formen von „hablar“ im imperfecto zu.",
      [["yo", "hablaba"], ["tú", "hablabas"], ["nosotros", "hablábamos"], ["vosotros", "hablabais"], ["ellos", "hablaban"]],
      "-ar-Verben: -aba, -abas, -aba, -ábamos, -abais, -aban. Nur die nosotros-Form hat einen Akzent.")
cloze("Konjugiere „vivir“ im imperfecto: yo ___, tú ___, nosotros ___",
      [["vivía"], ["vivías"], ["vivíamos"]], "-er/-ir-Verben: -ía, -ías, -ía, -íamos, -íais, -ían. Alle Formen haben einen Akzent auf dem í.",
      strict=True)
match("Nur drei Verben sind im imperfecto unregelmäßig. Ordne die yo-Form zu.",
      [["ser", "era"], ["ir", "iba"], ["ver", "veía"]],
      "ser: era, eras, era, éramos, erais, eran · ir: iba, ibas, iba, íbamos, ibais, iban · ver: veía, veías …")
es("Bilde das imperfecto: nosotros (ser)", ["éramos"], "ser im imperfecto: era, eras, era, éramos, erais, eran.", strict=True)
es("Bilde das imperfecto: ellos (ir)", ["iban"], "ir im imperfecto: iba, ibas, iba, íbamos, ibais, iban.", strict=True)
es("Bilde das imperfecto: yo (tener)", ["tenía"], "tener ist im imperfecto regelmäßig: tenía, tenías, tenía …", strict=True)
mc("Wofür benutzt man das imperfecto?", ["für Beschreibungen, Gewohnheiten und Hintergrund in der Vergangenheit",
                                          "für einmalige, abgeschlossene Handlungen", "für Pläne in der Zukunft",
                                          "für Befehle"], 0,
   "imperfecto = Hintergrund, Zustand, Gewohnheit (früher …). indefinido = neue, abgeschlossene Handlung.")
mc("imperfecto oder indefinido? Cuando era pequeña, Lea ___ (jugar) mucho al fútbol.", ["jugaba", "jugó", "ha jugado", "juega"], 0,
   "Gewohnheit in der Kindheit (cuando era pequeña) → imperfecto.")
mc("imperfecto oder indefinido? Ayer Ben ___ (llegar) tarde al instituto.", ["llegó", "llegaba", "había llegado", "llega"], 0,
   "Einmalige Handlung zu einem bestimmten Zeitpunkt (ayer) → indefinido.")
cloze("Ergänze imperfecto oder indefinido: ___ (llover) mucho cuando Mia ___ (salir) de casa.",
      [["Llovía", "llovía"], ["salió"]], "Hintergrund (es regnete) → imperfecto. Neue Handlung (sie ging hinaus) → indefinido.",
      "Was war schon im Gange? Was passierte plötzlich?", strict=True)
cloze("Ergänze imperfecto oder indefinido: Mientras yo ___ (ver) la tele, ___ (sonar) el móvil.",
      [["veía"], ["sonó"]], "mientras + laufende Handlung → imperfecto; die Unterbrechung → indefinido.", strict=True)
mc("Welche Zeitangabe passt typischerweise zum imperfecto?", ["de niño", "ayer por la tarde", "el 3 de mayo", "de repente"], 0,
   "de niño (als Kind), siempre, a menudo, todos los días → imperfecto. de repente (plötzlich) → indefinido.")
# perfecto
mc("Welche Form ist das pretérito perfecto?", ["he comido", "comí", "comía", "había comido"], 0,
   "perfecto = haber im Präsens (he, has, ha, hemos, habéis, han) + Partizip.")
cloze("Ergänze das perfecto: Hoy ___ ___ (levantarse, yo) muy temprano.", [["me"], ["he levantado"]],
      "Bei reflexiven Verben steht das Pronomen vor haber: me he levantado.", strict=True)
mc("Welche Zeitangabe verlangt in Spanien meist das perfecto?", ["esta mañana", "ayer", "el año pasado", "en 1992"], 0,
   "Für Zeiträume, die noch andauern (hoy, esta mañana, esta semana), benutzt man in Spanien das perfecto.")
tf("In weiten Teilen Lateinamerikas benutzt man oft das indefinido, wo man in Spanien das perfecto verwendet.", True,
   "Richtig. In Mexiko sagt man eher „Hoy comí tacos“, in Madrid eher „Hoy he comido tacos“.")
order("Bring die Geschichte in die richtige Reihenfolge.",
      ["Era un sábado y hacía sol.", "Jonas y Ben habían quedado en la playa a las once.",
       "Pero Ben se despertó a las doce.", "Cuando llegó a la playa, Jonas ya se había ido."],
      "Hintergrund (imperfecto) – Verabredung (pluscuamperfecto) – Handlung (indefinido) – Folge.")
order("Ordne die Wörter zu einem Satz.", ["Cuando", "llegamos", "el", "tren", "ya", "había", "salido"],
      "Cuando llegamos, el tren ya había salido. = Als wir ankamen, war der Zug schon abgefahren.")
mc("Was bedeutet „Ya me lo habían contado.“?", ["Sie hatten es mir schon erzählt.", "Sie haben es mir schon erzählt.",
                                               "Sie erzählten es mir gerade.", "Sie werden es mir erzählen."], 0,
   "habían contado = sie hatten erzählt. me = mir, lo = es.")
es("Übersetze: Als ich ankam, hatte die Party schon begonnen.",
   ["Cuando llegué, la fiesta ya había empezado.", "Cuando llegué, la fiesta ya había comenzado.",
    "Cuando llegué la fiesta ya había empezado.", "Cuando llegué la fiesta ya había comenzado."],
   "Ankommen → indefinido (llegué). Die Party hatte schon begonnen → pluscuamperfecto.", strict=True)
tf("„había“ kann auch „es gab“ heißen: „Había mucha gente en la plaza.“", True,
   "Richtig. había ist auch das imperfecto von hay: Es gab viele Leute auf dem Platz.")
mc("Welche Form passt? Mi abuela me contó que de joven ___ en Cuba.", ["había vivido", "ha vivido", "vivirá", "vive"], 0,
   "Das Leben auf Kuba liegt vor dem Erzählen (contó) → pluscuamperfecto.")
cloze("Ergänze die indirekte Rede: Mia: „He perdido el autobús.“ → Mia dijo que ___ ___ el autobús.",
      [["había"], ["perdido"]], "In der indirekten Rede mit dijo wird aus dem perfecto das pluscuamperfecto.", strict=True)
cloze("Ergänze die indirekte Rede: Ben: „Vivo en Erfurt.“ → Ben dijo que ___ en Erfurt.",
      [["vivía"]], "Präsens wird nach dijo zum imperfecto.", strict=True)
mc("Was passt? „Antes de ese verano nunca ___ en avión.“", ["había volado", "volaba", "vuela", "volará"], 0,
   "nunca antes … = vorher noch nie → pluscuamperfecto.")
es("Wie lautet das Partizip von „romper“ (zerbrechen)?", ["roto"], "romper → roto (unregelmäßig).", strict=True)
multi("Welche Partizipien sind unregelmäßig?", ["puesto", "comido", "dicho", "salido", "vuelto"], [0, 2, 4],
      "puesto (poner), dicho (decir), vuelto (volver) sind unregelmäßig. comido und salido sind regelmäßig.")
free("Erzähle auf Spanisch von einem Erlebnis (5–6 Sätze). Benutze imperfecto für den Hintergrund, indefinido für die "
     "Handlung und mindestens einmal das pluscuamperfecto.",
     "Era domingo y hacía mucho calor. Mis amigos y yo queríamos ir al lago. Cuando llegamos a la estación, el tren ya había "
     "salido. Por eso fuimos en bici. Al final llegamos muy cansados, pero fue un día genial.",
     ["Hintergrund im imperfecto", "Handlungen im indefinido", "mindestens ein pluscuamperfecto richtig gebildet",
      "Zeitangaben und Konnektoren (cuando, por eso, al final)"])


# ------------------------------------------------------------------ Subjuntivo nach Wunsch und Wille (9)
TOPICS.append({"id": "subjuntivo_deseo", "name": "Subjuntivo nach Wünschen und Willen (querer que, esperar que, ojalá, para que)",
               "grade": "9"})
topic("subjuntivo_deseo")
SUBJ = {
    "hablar": ["hable", "hables", "hable", "hablemos", "habléis", "hablen"],
    "comer": ["coma", "comas", "coma", "comamos", "comáis", "coman"],
    "vivir": ["viva", "vivas", "viva", "vivamos", "viváis", "vivan"],
}
for v, forms in SUBJ.items():
    cloze(f"Bilde das presente de subjuntivo von „{v}“: yo ___, tú ___, nosotros ___, ellos ___",
          [[forms[0]], [forms[1]], [forms[3]], [forms[5]]],
          f"{v}: " + ", ".join(f"(que) {p} {f}" for p, f in zip(PERS, forms)) + ".",
          "Der Vokal wird getauscht: -ar-Verben bekommen e, -er/-ir-Verben bekommen a.", strict=True)
tf("Im presente de subjuntivo bekommen -ar-Verben Endungen mit -e und -er/-ir-Verben Endungen mit -a.", True,
   "Richtig: hable, coma, viva. Man „tauscht“ den typischen Vokal.")
mc("Wie bildet man den Stamm des subjuntivo bei den meisten Verben?", ["aus der yo-Form des Präsens ohne -o",
                                                                     "aus dem Infinitiv ohne -r", "aus dem Partizip",
                                                                     "aus der nosotros-Form"], 0,
   "yo tengo → teng- → tenga; yo hago → hag- → haga; yo salgo → salg- → salga.")
for v, yo, f in [("tener", "tengo", "tenga"), ("hacer", "hago", "haga"), ("salir", "salgo", "salga"),
                 ("poner", "pongo", "ponga"), ("venir", "vengo", "venga"), ("decir", "digo", "diga"), ("conocer", "conozco", "conozca")]:
    es(f"Bilde das presente de subjuntivo: yo ({v})", [f],
       f"yo {yo} → Stamm {yo[:-1]}- → {f}.", "Geh von der yo-Form des Präsens aus.", strict=True)
match("Diese Verben haben einen ganz eigenen subjuntivo. Ordne die yo-Form zu.",
      [["ser", "sea"], ["ir", "vaya"], ["estar", "esté"], ["saber", "sepa"], ["haber", "haya"]],
      "ser → sea, ir → vaya, estar → esté, saber → sepa, haber → haya, dar → dé.")
es("Bilde das presente de subjuntivo: nosotros (ir)", ["vayamos"], "ir: vaya, vayas, vaya, vayamos, vayáis, vayan.", strict=True)
es("Bilde das presente de subjuntivo: tú (estar)", ["estés"], "estar: esté, estés, esté, estemos, estéis, estén – mit Akzent.",
   strict=True)
es("Bilde das presente de subjuntivo: ellos (ser)", ["sean"], "ser: sea, seas, sea, seamos, seáis, sean.", strict=True)
cloze("Bilde den subjuntivo der diphthongierenden Verben: querer – yo ___, nosotros ___", [["quiera"], ["queramos"]],
      "Wie im Präsens: e → ie, aber nicht bei nosotros und vosotros: quiera, queramos.", strict=True)
cloze("Bilde den subjuntivo: poder – tú ___, nosotros ___", [["puedas"], ["podamos"]],
      "o → ue außer bei nosotros/vosotros: puedas, podamos.", strict=True)
es("Bilde das presente de subjuntivo: ella (pedir)", ["pida"], "pedir (e → i): pida, pidas, pida, pidamos, pidáis, pidan.",
   strict=True)
match("Achte auf die Schreibung. Ordne die yo-Form im subjuntivo zu.",
      [["buscar", "busque"], ["llegar", "llegue"], ["empezar", "empiece"], ["pagar", "pague"], ["tocar", "toque"]],
      "Damit die Aussprache gleich bleibt: c → qu, g → gu, z → c vor e.")
mc("Welcher Satz braucht den subjuntivo?", ["Quiero que vengas a mi fiesta.", "Quiero venir a tu fiesta.",
                                            "Sé que vienes a mi fiesta.", "Vienes a mi fiesta."], 0,
   "querer que + anderes Subjekt → subjuntivo. Gleiches Subjekt → Infinitiv (Quiero venir).")
mc("Warum steht in „Quiero ir al concierto.“ kein subjuntivo?", ["weil das Subjekt in beiden Teilen gleich ist",
                                                                "weil querer nie den subjuntivo verlangt",
                                                                "weil der Satz verneint ist", "weil ir unregelmäßig ist"], 0,
   "Ich will – ich gehe: gleiches Subjekt → Infinitiv. Ich will, dass du gehst → Quiero que vayas.")
for q, ans, ex in [
    ("Mis padres quieren que yo ___ (estudiar) más.", "estudie", "querer que + anderes Subjekt → estudie."),
    ("Espero que ___ (hacer, vosotros) buen viaje.", "hagáis", "esperar que → subjuntivo. hacer → hag- → hagáis."),
    ("La profesora pide que los alumnos ___ (apagar) los móviles.", "apaguen", "pedir que → subjuntivo. g → gu: apaguen."),
    ("Prefiero que nos ___ (ver, nosotros) mañana.", "veamos", "preferir que → subjuntivo. ver → vea → veamos."),
    ("Necesito que me ___ (ayudar, tú) con los deberes.", "ayudes", "necesitar que → subjuntivo: ayudes."),
    ("Deseamos que ___ (ser, tú) muy feliz.", "seas", "desear que → subjuntivo. ser → seas."),
    ("Mi madre no quiere que ___ (salir, yo) tan tarde.", "salga", "salir → salgo → salga."),
    ("¿Quieres que te ___ (decir, yo) la verdad?", "diga", "decir → digo → diga."),
]:
    cloze("Ergänze den subjuntivo: " + q, [[ans]], ex, "Verb des Wünschens + que + neues Subjekt → subjuntivo.", strict=True)
mc("Was bedeutet „Ojalá“?", ["Hoffentlich / Wenn doch nur", "Vielleicht", "Natürlich", "Leider"], 0,
   "ojalá kommt aus dem Arabischen (etwa „wenn Gott will“). Danach steht immer der subjuntivo.")
cloze("Ergänze: Ojalá ___ (hacer) sol el fin de semana.", [["haga"]], "Nach ojalá steht der subjuntivo: haga sol.", strict=True)
cloze("Ergänze: Ojalá ___ (aprobar, nosotros) el examen de mañana.", [["aprobemos"]],
      "aprobar (o → ue), aber nosotros ohne Diphthong: aprobemos.", strict=True)
es("Übersetze: Hoffentlich kommt Lea.", ["Ojalá venga Lea.", "Ojalá Lea venga.", "Ojalá que venga Lea.", "Ojalá que Lea venga."],
   "ojalá (que) + subjuntivo: venga.", strict=True)
mc("Welche Form passt? „Te doy mi número para que me ___.“", ["llames", "llamas", "llamar", "llamarás"], 0,
   "para que (damit) verlangt immer den subjuntivo.")
cloze("Ergänze: Hablo despacio para que todos me ___ (entender).", [["entiendan"]],
      "para que + subjuntivo. entender (e → ie): entiendan.", strict=True)
mc("Welcher Satz ist richtig?", ["Estudio para aprobar.", "Estudio para que apruebo.", "Estudio para que aprobar.",
                                 "Estudio para apruebe."], 0,
   "Gleiches Subjekt → para + Infinitiv. Anderes Subjekt → para que + subjuntivo.")
mc("Was bedeutet „Mi padre me dice que ponga la mesa.“?", ["Mein Vater sagt mir, ich soll den Tisch decken.",
                                                          "Mein Vater sagt mir, dass ich den Tisch decke.",
                                                          "Mein Vater deckt den Tisch.", "Mein Vater sagt, dass er den Tisch deckt."], 0,
   "decir que + subjuntivo = Aufforderung (jemand soll etwas tun). decir que + Indikativ = Information.")
mc("decir mit Indikativ oder subjuntivo? „Ben dice que ___ cansado.“ (Information: Er ist müde.)", ["está", "esté", "estar", "estés"], 0,
   "Wenn decir nur eine Information wiedergibt, steht der Indikativ.")
tf("Nach „creo que“ (ich glaube, dass) steht im bejahten Satz der Indikativ.", True,
   "Richtig: Creo que viene. Erst im verneinten Satz steht der subjuntivo: No creo que venga.")
order("Ordne die Wörter zu einem Satz.", ["Mis", "abuelos", "quieren", "que", "los", "visitemos", "pronto"],
      "Mis abuelos quieren que los visitemos pronto. = Meine Großeltern wollen, dass wir sie bald besuchen.")
order("Ordne die Wörter zu einem Satz.", ["Ojalá", "no", "llueva", "durante", "la", "excursión"],
      "Ojalá no llueva durante la excursión. = Hoffentlich regnet es während des Ausflugs nicht.")
es("Übersetze: Ich will, dass du mir hilfst.", ["Quiero que me ayudes.", "Yo quiero que me ayudes.", "Quiero que tú me ayudes."],
   "Verschiedene Subjekte (ich – du) → que + subjuntivo.", strict=True)
es("Übersetze: Wir hoffen, dass ihr kommt. (vosotros)", ["Esperamos que vengáis.", "Esperamos que vosotros vengáis.",
                                                        "Nosotros esperamos que vengáis."],
   "esperar que + subjuntivo. venir → vengo → vengáis.", strict=True)
match("Ordne die Satzanfänge den passenden Enden zu.",
      [["Quiero ir", "al cine esta noche."], ["Quiero que vayas", "conmigo al cine."], ["Espero que", "te guste la película."],
       ["Te llamo para que", "no te olvides."]],
      "Gleiches Subjekt → Infinitiv, anderes Subjekt → que + subjuntivo.")
mc("Welche Form ist KEIN subjuntivo?", ["hablas", "hables", "comas", "vivan"], 0,
   "hablas ist Indikativ Präsens. hables, comas und vivan sind subjuntivo.")
multi("In welchen Sätzen steht der subjuntivo richtig?", ["Espero que estés bien.", "Quiero que me escribas.",
                                                         "Sé que tengas razón.", "Ojalá tengas suerte."], [0, 1, 3],
      "saber que + Indikativ: Sé que tienes razón. Die anderen Auslöser verlangen den subjuntivo.")
mc("Was sagt man einem Freund vor der Prüfung?", ["¡Que tengas suerte!", "¡Que tienes suerte!", "¡Tener suerte!",
                                                 "¡Que tendrás suerte!"], 0,
   "Wünsche mit que + subjuntivo: ¡Que tengas suerte! ¡Que lo pases bien! ¡Que te mejores!")
match("Ordne die Wünsche zu.", [["¡Que aproveche!", "Guten Appetit!"], ["¡Que te mejores!", "Gute Besserung!"],
                                ["¡Que lo pases bien!", "Viel Spaß!"], ["¡Que duermas bien!", "Schlaf gut!"]],
      "Diese festen Wunschformeln bestehen aus que + subjuntivo.")
free("Schreib auf Spanisch eine kurze Nachricht an eine Austauschschülerin oder einen Austauschschüler, der bald zu dir kommt "
     "(4–5 Sätze): Was wünschst du dir, was hoffst du, was soll sie/er mitbringen?",
     "¡Hola, Lucía! Espero que estés bien. Ojalá haga buen tiempo cuando vengas. Quiero que conozcas a mis amigos y que "
     "visitemos juntos Weimar. Mi madre dice que traigas ropa de abrigo, porque en marzo hace frío.",
     ["mindestens drei Auslöser (esperar que, querer que, ojalá …)", "subjuntivo richtig gebildet",
      "Infinitiv bei gleichem Subjekt", "passende Anrede und Gruß"])


# ------------------------------------------------------------------ Imperativ bejaht und verneint (9)
TOPICS.append({"id": "imperativo", "name": "Bejahter und verneinter Imperativ (tú, vosotros, usted) mit Pronomen", "grade": "9"})
topic("imperativo")
for v, f, ex in [("hablar", "habla", "-ar: 3. Person Singular Präsens"), ("comer", "come", "-er: 3. Person Singular Präsens"),
                 ("escribir", "escribe", "-ir: 3. Person Singular Präsens"), ("cerrar", "cierra", "Stammvokaländerung bleibt: cierra"),
                 ("dormir", "duerme", "Stammvokaländerung bleibt: duerme")]:
    es(f"Bilde den bejahten Imperativ (tú) von „{v}“.", [f], f"{v} → {f}. Regel: {ex}.", "", strict=True)
match("Ordne die unregelmäßigen Imperative (tú) zu.",
      [["tener", "ten"], ["poner", "pon"], ["salir", "sal"], ["hacer", "haz"], ["decir", "di"]],
      "Acht kurze Formen muss man auswendig lernen: ven, ten, pon, sal, haz, di, ve, sé.")
match("Ordne die unregelmäßigen Imperative (tú) zu (Teil 2).", [["venir", "ven"], ["ir", "ve"], ["ser", "sé"]],
      "sé (sei) trägt einen Akzent, damit man es von se (sich) unterscheidet.")
for v, f in [("hablar", "hablad"), ("comer", "comed"), ("abrir", "abrid"), ("escuchar", "escuchad"), ("venir", "venid")]:
    es(f"Bilde den bejahten Imperativ (vosotros) von „{v}“.", [f],
       f"vosotros: Infinitiv, -r wird durch -d ersetzt: {v} → {f}. Diese Form ist immer regelmäßig.", "", strict=True)
cloze("Bilde den Imperativ (vosotros) eines reflexiven Verbs: ¡___ (levantarse), ya es tarde!", [["Levantaos", "levantaos"]],
      "Bei reflexiven Verben fällt das -d weg: levantad + os → levantaos. sentaos, callaos.", strict=True)
mc("Wie bildet man den verneinten Imperativ (tú)?", ["no + subjuntivo (2. Person Singular)", "no + bejahter Imperativ",
                                                     "no + Infinitiv", "no + indefinido"], 0,
   "Verneinter Imperativ = no + subjuntivo: ¡No hables! ¡No comas! ¡No escribas!")
for v, f in [("hablar", "no hables"), ("comer", "no comas"), ("salir", "no salgas"), ("decir", "no digas"), ("ir", "no vayas"),
             ("hacer", "no hagas"), ("ser", "no seas")]:
    es(f"Bilde den verneinten Imperativ (tú) von „{v}“.", [f],
       f"no + subjuntivo: {v} → {f}.", "Nimm den subjuntivo, 2. Person Singular.", strict=True)
for v, f in [("hablar", "no habléis"), ("comer", "no comáis"), ("tocar", "no toquéis")]:
    es(f"Bilde den verneinten Imperativ (vosotros) von „{v}“.", [f],
       f"no + subjuntivo (vosotros): {f}. Akzent auf der Endung.", "", strict=True)
mc("Was ist richtig? „Sprich nicht so laut!“", ["¡No hables tan alto!", "¡No habla tan alto!", "¡No hablad tan alto!",
                                               "¡Habla no tan alto!"], 0,
   "Verneint immer subjuntivo: no hables. „No habla“ wäre ein Aussagesatz (er spricht nicht).")
mc("Was ist richtig? „Kommt nicht zu spät!“ (vosotros)", ["¡No lleguéis tarde!", "¡No llegad tarde!", "¡No llegáis tarde!",
                                                          "¡No llegues tarde!"], 0,
   "vosotros verneint: no + lleguéis (g → gu vor e). llegad gibt es nur bejaht.")
match("usted und ustedes benutzen die Formen des subjuntivo. Ordne zu.",
      [["Pase usted.", "Treten Sie ein."], ["Siéntese.", "Setzen Sie sich."], ["No se preocupe.", "Machen Sie sich keine Sorgen."],
       ["Esperen un momento.", "Warten Sie (Plural) einen Moment."]],
      "Höfliche Aufforderungen: subjuntivo der 3. Person (usted) bzw. 3. Person Plural (ustedes).")
es("Bilde den höflichen Imperativ (usted) von „venir“.", ["venga", "venga usted"], "usted: subjuntivo venga.", strict=True)
es("Bilde den höflichen Imperativ (ustedes) von „abrir“.", ["abran", "abran ustedes"], "ustedes: subjuntivo abran.", strict=True)
# Pronomen
mc("Wo stehen Pronomen beim bejahten Imperativ?", ["hinten angehängt: ¡Cómpralo!", "vor dem Verb: ¡Lo compra!",
                                                   "am Satzende getrennt: ¡Compra lo!", "zwischen no und Verb"], 0,
   "Bejaht hängt man die Pronomen an: cómpralo, dímelo, levántate.")
mc("Wo stehen Pronomen beim verneinten Imperativ?", ["vor dem Verb: ¡No lo compres!", "angehängt: ¡No cómpralo!",
                                                     "nach no getrennt am Ende: ¡No compres lo!", "gar nicht"], 0,
   "Verneint stehen die Pronomen zwischen no und Verb: no lo compres, no me lo digas, no te levantes.")
cloze("Setze den Imperativ mit Pronomen ein: ¿El libro? ___ (dar, tú) a Lea. – ¡No ___ ___ (dar, tú) a Ben!",
      [["Dáselo", "dáselo"], ["se lo"], ["des"]],
      "Bejaht: da + se + lo → dáselo (Akzent!). Verneint: no se lo des. le wird vor lo zu se.", strict=True)
es("Verbinde Imperativ und Pronomen: levantarse (tú), bejaht", ["levántate"],
   "levanta + te → levántate. Der Akzent bleibt auf der ursprünglich betonten Silbe.", strict=True)
es("Verneine: ¡Levántate!", ["no te levantes"], "Verneint: no + Pronomen + subjuntivo: ¡No te levantes!", strict=True)
es("Verbinde Imperativ und Pronomen: decir + me + lo (tú), bejaht", ["dímelo"],
   "di + me + lo → dímelo. Die Betonung liegt jetzt auf der drittletzten Silbe, darum braucht man einen Akzent.", strict=True)
es("Verneine: ¡Dímelo!", ["no me lo digas"], "no + me + lo + subjuntivo: ¡No me lo digas!", strict=True)
es("Verneine: ¡Cómpralo!", ["no lo compres"], "Pronomen vor das Verb, Verb in den subjuntivo: ¡No lo compres!", strict=True)
mc("Welche Form trägt einen Akzent?", ["escríbeme", "dame", "ponlo", "hazlo"], 0,
   "escribe + me → escríbeme (4 Silben, Betonung auf -crí-). Bei dame, ponlo, hazlo bleibt die Betonung regelgerecht ohne Akzent.")
tf("„¡Siéntate!“ ist der bejahte Imperativ (tú) von „sentarse“.", True,
   "Richtig: sienta + te → siéntate. Verneint: ¡No te sientes!")
tf("„¡No hablad!“ ist ein korrekter verneinter Imperativ.", False,
   "Falsch. Verneint benutzt man den subjuntivo: ¡No habléis!")
mc("Was sagt die Lehrerin? „Holt eure Hefte heraus!“", ["Sacad los cuadernos.", "Sacáis los cuadernos.", "Saquéis los cuadernos.",
                                                         "Sacan los cuadernos."], 0,
   "Bejaht, vosotros: sacar → sacad.")
match("Bejaht oder verneint? Ordne das Gegenstück zu.",
      [["¡Ven!", "¡No vengas!"], ["¡Hazlo!", "¡No lo hagas!"], ["¡Sal!", "¡No salgas!"], ["¡Ponte la chaqueta!", "¡No te pongas la chaqueta!"]],
      "Verneint immer subjuntivo, Pronomen davor.")
order("Ordne die Wörter zu einem verneinten Imperativ.", ["No", "te", "olvides", "de", "las", "llaves"],
      "¡No te olvides de las llaves! = Vergiss die Schlüssel nicht!")
order("Ordne die Schritte des Rezepts (Imperativ tú).", ["Lava los tomates.", "Córtalos en trozos pequeños.",
                                                          "Ponlos en un bol.", "Añade aceite y sal.", "¡No lo metas en la nevera!"],
      "In Rezepten und Anleitungen stehen oft Imperative. Pronomen werden angehängt (córtalos, ponlos).")
es("Übersetze: Ruf mich an! (tú)", ["¡Llámame!", "Llámame"], "llama + me → llámame (Akzent).", strict=True)
es("Übersetze: Hab keine Angst! (tú)", ["¡No tengas miedo!", "No tengas miedo"], "tener miedo = Angst haben. no + tengas.", strict=True)
mc("Welche Aufforderung passt in eine Hausordnung einer Jugendherberge (vosotros)?", ["No dejéis basura en las habitaciones.",
                                                                                     "No dejad basura en las habitaciones.",
                                                                                     "No dejáis basura en las habitaciones.",
                                                                                     "No dejar basura en la habitaciones."], 0,
   "Verneinter Imperativ vosotros: no dejéis. Auf Schildern steht auch oft der Infinitiv: No dejar basura.")
mc("Was bedeutet das Schild „No tocar“?", ["Nicht berühren", "Nicht rauchen", "Nicht sprechen", "Nicht fotografieren"], 0,
   "Auf Schildern und in Anleitungen steht oft no + Infinitiv als allgemeine Aufforderung.")
mc("Welche Form ist der Imperativ für „wir“ (Lass uns …)?", ["¡Vamos a la playa!", "¡Vayamos no a la playa!", "¡Id a la playa!",
                                                            "¡Ve a la playa!"], 0,
   "Für „Lass(t) uns …“ sagt man ¡Vamos! oder den subjuntivo: ¡Hablemos!")
cloze("Ergänze: Ben, ___ (ser) bueno y ___ (ir) a comprar pan, por favor.", [["sé"], ["ve"]],
      "ser → sé (mit Akzent), ir → ve.", strict=True)
cloze("Ergänze verneint: ¡No ___ (ser, tú) tan impaciente! ¡No ___ (ir, tú) sin mí!", [["seas"], ["vayas"]],
      "subjuntivo: ser → seas, ir → vayas.", strict=True)
free("Deine Austauschpartnerin kommt nach Deutschland. Gib ihr auf Spanisch fünf Tipps (bejahte und verneinte Imperative).",
     "Trae ropa de abrigo, porque en invierno hace frío. No olvides tu pasaporte. Aprende unas palabras en alemán. "
     "No llegues tarde al instituto. ¡Y diviértete mucho!",
     ["mindestens fünf Imperative (tú)", "mindestens zwei verneinte Imperative mit subjuntivo",
      "unregelmäßige Formen richtig", "Pronomen richtig angehängt oder vorangestellt"])


# ------------------------------------------------------------------ Medien und soziale Netzwerke (9)
TOPICS.append({"id": "medios", "name": "Medien: Internet, soziale Netzwerke, Chancen und Risiken", "grade": "9"})
topic("medios")
vocab([("el móvil", "das Handy", ["Handy", "Smartphone", "das Smartphone", "Mobiltelefon"]),
       ("la pantalla", "der Bildschirm", ["Bildschirm", "Display"]),
       ("la contraseña", "das Passwort", ["Passwort", "Kennwort"]),
       ("las redes sociales", "die sozialen Netzwerke", ["soziale Netzwerke", "soziale Medien", "Social Media"]),
       ("el mensaje", "die Nachricht", ["Nachricht", "Mitteilung"]),
       ("descargar", "herunterladen", ["downloaden"]),
       ("subir una foto", "ein Foto hochladen", ["Foto hochladen", "ein Bild hochladen"]),
       ("el periódico", "die Zeitung", ["Zeitung", "Tageszeitung"]),
       ("las noticias", "die Nachrichten", ["Nachrichten", "News"]),
       ("el anuncio", "die Werbung", ["Werbung", "Anzeige", "Werbeanzeige"]),
       ("el seguidor", "der Follower", ["Follower", "Anhänger"]),
       ("el ordenador", "der Computer", ["Computer", "Rechner", "PC"]),
       ("la publicación", "der Beitrag", ["Beitrag", "Post", "Veröffentlichung"]),
       ("navegar por internet", "im Internet surfen", ["surfen"]),
       ("la privacidad", "die Privatsphäre", ["Privatsphäre", "Datenschutz"])])
match("Ordne die Medien zu.", [["la radio", "das Radio"], ["la televisión", "das Fernsehen"], ["la revista", "die Zeitschrift"],
                               ["el pódcast", "der Podcast"], ["la aplicación", "die App"]],
      "Achtung: la radio ist weiblich (kurz für la radiodifusión), el radio heißt meist „das Radiogerät“ (in Lateinamerika).")
mc("Was bedeutet „el acoso escolar“ bzw. „el ciberacoso“?", ["Mobbing in der Schule bzw. Cybermobbing", "Hausaufgaben im Internet",
                                                           "Schulweg", "Onlineunterricht"], 0,
   "acosar = belästigen, verfolgen. Im Internet spricht man von ciberacoso.")
mc("Was ist „una noticia falsa“ (auch: un bulo)?", ["eine Falschmeldung (Fake News)", "eine Werbung", "ein Wetterbericht",
                                                   "eine verpasste Nachricht"], 0,
   "falso = falsch. Spanisch sagt man auch umgangssprachlich un bulo.")
match("Chancen oder Risiken? Ordne zu.",
      [["informarse rápidamente", "Chance"], ["la dependencia del móvil", "Risiko"]],
      "Mehr Beispiele: Chancen – comunicarse con amigos lejanos, aprender idiomas; Risiken – el ciberacoso, perder tiempo.")
multi("Welche Aussagen nennen Risiken der Mediennutzung?", ["Pasamos demasiadas horas delante de la pantalla.",
                                                          "Podemos hablar con amigos de otros países.",
                                                          "Algunas personas comparten datos privados sin pensar.",
                                                          "Hay muchas noticias falsas en internet."], [0, 2, 3],
      "Kontakt mit Freunden im Ausland ist eine Chance. Bildschirmzeit, Datenweitergabe und Fake News sind Risiken.")
match("Ordne die Redemittel für eine Meinung zu.",
      [["En mi opinión, …", "Meiner Meinung nach …"], ["Por un lado …", "Einerseits …"], ["Por otro lado …", "Andererseits …"],
       ["Estoy de acuerdo.", "Ich bin einverstanden."], ["No estoy de acuerdo.", "Ich bin nicht einverstanden."]],
      "Mit diesen Redemitteln kannst du in einer Diskussion argumentieren.")
cloze("Ergänze die Redemittel: Por un ___, internet es muy práctico. Por ___ lado, puede ser peligroso.",
      [["lado"], ["otro"]], "por un lado … por otro lado = einerseits … andererseits.")
mc("Welcher Satz drückt eine Meinung aus?", ["Creo que pasamos demasiado tiempo con el móvil.",
                                             "El móvil tiene una pantalla grande.", "Mi móvil es negro.",
                                             "Ayer compré un móvil nuevo."], 0,
   "creo que, pienso que, en mi opinión leiten eine Meinung ein.")
mc("Was passt? „No creo que las redes sociales ___ siempre malas.“", ["sean", "son", "ser", "están"], 0,
   "Verneinte Meinungsverben (no creo que, no pienso que) verlangen den subjuntivo: sean.")
cloze("Ergänze mit gustar: A muchos jóvenes les ___ ver vídeos cortos. A mí me ___ más los pódcasts.",
      [["gusta"], ["gustan"]], "gusta + Infinitiv (ver vídeos), gustan + Plural (los pódcasts).")
mc("Was bedeutet „Estoy enganchado al móvil.“?", ["Ich komme nicht vom Handy los.", "Mein Handy ist kaputt.",
                                                 "Ich habe mein Handy verloren.", "Ich lade mein Handy auf."], 0,
   "engancharse = sich festhaken, süchtig werden. cargar el móvil = das Handy aufladen.")
mc("Was macht man, wenn man „comparte“ eine Publikation?", ["man teilt sie", "man löscht sie", "man druckt sie", "man liest sie vor"], 0,
   "compartir = teilen. borrar = löschen.")
match("Ordne die Verben zu.", [["borrar", "löschen"], ["compartir", "teilen"], ["buscar", "suchen"], ["enviar", "schicken"],
                               ["bloquear", "blockieren"]], "Diese Verben braucht man ständig am Handy.")
tf("„la red“ kann sowohl „das Netz“ (Internet) als auch „das Netzwerk“ bedeuten.", True,
   "Richtig. las redes sociales = die sozialen Netzwerke, la red = das Netz.")
tf("„El ordenador“ sagt man vor allem in Lateinamerika, „la computadora“ vor allem in Spanien.", False,
   "Umgekehrt: In Spanien sagt man el ordenador, in Lateinamerika la computadora (oder el computador).")
es("Übersetze: Ich lese die Nachrichten im Internet.", ["Leo las noticias en internet.", "Leo las noticias en Internet.",
                                                       "Yo leo las noticias en internet."],
   "las noticias = die Nachrichten (Plural). en internet ohne Artikel.")
es("Übersetze: Mein Passwort ist geheim.", ["Mi contraseña es secreta."], "la contraseña ist weiblich → secreta.")
mc("Lies: „Lea usa el móvil unas cinco horas al día. Sobre todo ve vídeos y escribe mensajes. Sus padres creen que es demasiado.“ "
   "Was denken Leas Eltern?", ["Sie benutzt das Handy zu viel.", "Sie sollte mehr Videos schauen.", "Fünf Stunden sind wenig.",
                               "Sie schreibt zu wenige Nachrichten."], 0,
   "demasiado = zu viel. Die Eltern finden fünf Stunden am Tag zu viel.")
tf("Lies: „Jonas no tiene redes sociales porque quiere proteger su privacidad. Habla con sus amigos por teléfono.“ – "
   "Jonas benutzt keine sozialen Netzwerke, weil er seine Daten schützen will.", True,
   "proteger su privacidad = seine Privatsphäre schützen.")
order("Ordne den Text eines kurzen Artikels.", ["Hoy en día casi todos los jóvenes tienen móvil.",
                                                "Por un lado, es muy útil para comunicarse.",
                                                "Por otro lado, muchos lo usan demasiado.",
                                                "Por eso, es importante hablar de las reglas en casa."],
      "Einleitung – Argument dafür – Argument dagegen – Schlussfolgerung (por eso).")
mc("Welches Wort ist das Gegenteil von „conectado“?", ["desconectado", "enchufado", "enganchado", "ocupado"], 0,
   "Die Vorsilbe des- bildet oft das Gegenteil: conectar → desconectar.")
cloze("Ergänze die Präposition: Mia habla ___ sus amigos ___ WhatsApp.", [["con"], ["por"]],
      "hablar con alguien = mit jemandem sprechen; por WhatsApp/teléfono = über, per.")
mc("Was bedeutet „Me han hackeado la cuenta.“?", ["Man hat mein Konto gehackt.", "Ich habe ein neues Konto.",
                                                  "Ich habe mein Konto gelöscht.", "Mein Konto ist voll."], 0,
   "la cuenta = das Konto (auch Benutzerkonto). hackear wird im Spanischen wie ein normales -ar-Verb konjugiert.")
match("Ordne die Sendungen zu.", [["el telediario", "die Nachrichtensendung"], ["la serie", "die Serie"],
                                  ["el documental", "der Dokumentarfilm"], ["el concurso", "die Quizshow"],
                                  ["el programa de deportes", "die Sportsendung"]],
      "el telediario sind die Fernsehnachrichten in Spanien.")
mc("Welcher Rat passt zu „la seguridad en internet“?", ["No compartas tu contraseña con nadie.", "Sube fotos de tu pasaporte.",
                                                        "Acepta a todos los desconocidos.", "Usa la misma contraseña siempre."], 0,
   "Sicherheit im Netz: Passwort geheim halten, keine privaten Daten teilen.")
cloze("Ergänze mit dem Komparativ: Para muchos jóvenes, internet es ___ importante ___ la televisión.", [["más"], ["que"]],
      "más + Adjektiv + que = …er als.")
mc("Was bedeutet „Hay que contrastar la información.“?", ["Man muss die Informationen überprüfen und vergleichen.",
                                                         "Man darf keine Informationen teilen.", "Die Informationen sind falsch.",
                                                         "Man muss die Informationen löschen."], 0,
   "hay que + Infinitiv = man muss. contrastar = vergleichen, gegenprüfen.")
es("Übersetze: Ich verbringe zu viel Zeit am Handy.", ["Paso demasiado tiempo con el móvil.", "Paso demasiado tiempo en el móvil.",
                                                      "Paso mucho tiempo con el móvil.", "Paso demasiado tiempo con el teléfono móvil."],
   "pasar tiempo = Zeit verbringen. demasiado tiempo = zu viel Zeit.")
mc("Welches Wort passt nicht in die Reihe?", ["el periódico", "la contraseña", "el usuario", "la cuenta"], 0,
   "el periódico (Zeitung) ist ein Printmedium. Passwort, Nutzer und Konto gehören zu einem Onlinekonto.")
tf("„el usuario“ bedeutet „der Nutzer“ bzw. „der Benutzername“.", True, "usar = benutzen. el usuario = der Nutzer.")
mc("Welches spanische Wort kann man statt des Anglizismus „influencer“ benutzen?",
   ["influyente", "periodista", "presentador", "anunciante"], 0,
   "Viele sagen einfach influencer. Sprachratgeber wie die Fundéu empfehlen influyente oder influenciador.")
cloze("Ergänze das Verb im Präsens: Cada día millones de personas ___ (ver) vídeos en internet y ___ (compartir) fotos.",
      [["ven"], ["comparten"]], "ellos: ver → ven, compartir → comparten.")
free("Schreib auf Spanisch einen kurzen Kommentar (5–6 Sätze): Sind soziale Netzwerke für Jugendliche eher gut oder eher "
     "problematisch? Nenne Argumente für beide Seiten und deine Meinung.",
     "Las redes sociales son muy populares entre los jóvenes. Por un lado, son útiles para hablar con amigos y para informarse. "
     "Por otro lado, muchos jóvenes pasan demasiado tiempo delante de la pantalla y hay noticias falsas. En mi opinión, las "
     "redes sociales no son malas, pero tenemos que usarlas con cuidado.",
     ["Argumente für beide Seiten", "Redemittel (por un lado, por otro lado, en mi opinión)", "eigene Meinung begründet",
      "Wortschatz zum Thema Medien"])


# ------------------------------------------------------------------ Spanien und Lateinamerika: Geografie, Städte, Geschichte (9)
TOPICS.append({"id": "mundo_hispano", "name": "Spanien und Lateinamerika: Geografie, Städte, reconquista und conquista",
               "grade": "9"})
topic("mundo_hispano")
match("Ordne die Länder ihren Hauptstädten zu.", [["México", "Ciudad de México"], ["Argentina", "Buenos Aires"],
                                                 ["Colombia", "Bogotá"], ["Perú", "Lima"], ["Cuba", "La Habana"]],
      "Die Hauptstadt heißt auf Spanisch la capital.")
match("Ordne die Länder ihren Hauptstädten zu (Teil 2).", [["Chile", "Santiago de Chile"], ["Venezuela", "Caracas"],
                                                          ["Ecuador", "Quito"], ["Uruguay", "Montevideo"], ["Paraguay", "Asunción"]],
      "Quito liegt auf etwa 2800 m Höhe in den Anden.")
es("Wie heißt die Hauptstadt Spaniens auf Spanisch?", ["Madrid"], "Madrid liegt in der Mitte der Iberischen Halbinsel.")
es("Wie heißt die Hauptstadt Argentiniens auf Spanisch?", ["Buenos Aires"], "Buenos Aires liegt am Río de la Plata.")
mc("In welchem Land leben die meisten Menschen mit Spanisch als Muttersprache?", ["México", "España", "Argentina", "Colombia"], 0,
   "Mexiko hat weit über 120 Millionen Einwohner, fast alle sprechen Spanisch.")
tf("Spanisch ist in rund 20 Ländern Amtssprache.", True,
   "Richtig: in Spanien, in vielen Ländern Mittel- und Südamerikas und in Äquatorialguinea (Afrika).")
mc("In welchem Land Südamerikas spricht man NICHT hauptsächlich Spanisch?", ["Brasil", "Chile", "Perú", "Bolivia"], 0,
   "In Brasilien spricht man Portugiesisch.")
match("Ordne die Sprachen den Regionen Spaniens zu.", [["el catalán", "Cataluña"], ["el gallego", "Galicia"],
                                                      ["el euskera", "País Vasco"], ["el castellano", "ganz Spanien"]],
      "Neben dem castellano (Spanisch) sind in einigen Regionen weitere Sprachen Amtssprachen (lenguas cooficiales).")
tf("In Spanien gibt es nur eine einzige Amtssprache.", False,
   "Falsch. Spanisch (castellano) gilt im ganzen Land, dazu kommen regional Katalanisch, Galicisch, Baskisch (euskera) und Valencianisch.")
mc("Welcher Fluss fließt durch Sevilla?", ["el Guadalquivir", "el Ebro", "el Tajo", "el Duero"], 0,
   "Der Guadalquivir fließt durch Córdoba und Sevilla in den Atlantik. Der Name stammt aus dem Arabischen (großer Fluss).")
mc("Welcher Fluss mündet ins Mittelmeer?", ["el Ebro", "el Tajo", "el Duero", "el Guadalquivir"], 0,
   "Der Ebro mündet ins Mittelmeer (el Mediterráneo). Tajo, Duero und Guadalquivir fließen in den Atlantik.")
mc("Welches Gebirge bildet die Grenze zwischen Spanien und Frankreich?", ["los Pirineos", "los Andes", "Sierra Nevada", "los Alpes"], 0,
   "Los Pirineos (Pyrenäen) liegen im Norden. Andorra liegt mitten in den Pyrenäen.")
mc("Wo liegt der höchste Berg Spaniens, der Teide?", ["auf Teneriffa (Kanarische Inseln)", "in der Sierra Nevada",
                                                     "in den Pyrenäen", "auf Mallorca"], 0,
   "Der Teide (über 3700 m) ist ein Vulkan auf Teneriffa. Der höchste Berg auf dem Festland ist der Mulhacén in der Sierra Nevada.")
match("Ordne die Inseln den Inselgruppen zu.", [["Mallorca", "las Islas Baleares"], ["Tenerife", "las Islas Canarias"]],
      "Die Balearen liegen im Mittelmeer, die Kanaren im Atlantik vor Afrika.")
mc("Welches Gebirge ist das längste der Welt und zieht sich durch Südamerika?", ["los Andes", "los Pirineos", "el Himalaya",
                                                                                 "la Sierra Madre"], 0,
   "Die Anden sind etwa 7000 km lang. Der höchste Berg Amerikas ist der Aconcagua in Argentinien.")
match("Ordne die Sehenswürdigkeiten den Orten zu.", [["la Sagrada Familia", "Barcelona"], ["la Alhambra", "Granada"],
                                                    ["el Museo del Prado", "Madrid"], ["Machu Picchu", "Perú"], ["Chichén Itzá", "México"]],
      "Die Sagrada Familia ist von Antoni Gaudí. Machu Picchu ist eine Inkastadt, Chichén Itzá eine Mayastadt.")
mc("Wer entwarf die Sagrada Familia in Barcelona?", ["Antoni Gaudí", "Pablo Picasso", "Salvador Dalí", "Diego Velázquez"], 0,
   "Gaudí arbeitete ab 1883 an der Kirche. Sie ist bis heute nicht ganz fertig.")
mc("Wohin führt der berühmte Pilgerweg „el Camino de Santiago“?", ["nach Santiago de Compostela in Galicien", "nach Santiago de Chile",
                                                                  "nach Madrid", "nach Sevilla"], 0,
   "Der Jakobsweg endet an der Kathedrale von Santiago de Compostela im Nordwesten Spaniens.")
# Geschichte
mc("Was bezeichnet „la Reconquista“?", ["die Rückeroberung der Iberischen Halbinsel durch christliche Reiche",
                                        "die Eroberung Amerikas", "die Unabhängigkeit Mexikos", "den Bau der Alhambra"], 0,
   "Ab 711 herrschten Muslime (los musulmanes, auch los moros) über große Teile der Halbinsel. Die christlichen Reiche "
   "eroberten das Gebiet bis 1492 schrittweise zurück.")
mc("Welche Stadt fiel 1492 als letztes muslimisches Königreich?", ["Granada", "Córdoba", "Toledo", "Sevilla"], 0,
   "1492 übergab der letzte Nasridenherrscher Granada an die Katholischen Könige.")
mc("Wer waren „los Reyes Católicos“?", ["Isabel de Castilla y Fernando de Aragón", "Hernán Cortés y Francisco Pizarro",
                                        "Moctezuma y Atahualpa", "Felipe VI y Letizia"], 0,
   "Ihre Heirat verband die Kronen von Kastilien und Aragón. Sie finanzierten auch die Reise von Kolumbus.")
tf("1492 erreichte Kolumbus Amerika, im selben Jahr endete die Reconquista.", True,
   "Richtig. 1492 ist ein Schlüsseljahr der spanischen Geschichte.")
mc("Warum ist der 12. Oktober in Spanien ein Feiertag?", ["Kolumbus erreichte an diesem Tag 1492 Amerika.",
                                                         "An diesem Tag fiel Granada.", "Es ist der Tag der Verfassung.",
                                                         "An diesem Tag wurde Madrid Hauptstadt."], 0,
   "Der 12. Oktober ist die Fiesta Nacional de España (Día de la Hispanidad). In Lateinamerika wird der Tag oft anders und kritischer begangen.")
match("Ordne die Eroberer und die Reiche zu.", [["Hernán Cortés", "Reich der Azteken"], ["Francisco Pizarro", "Reich der Inka"]],
      "Cortés eroberte 1519–1521 das Aztekenreich, Pizarro ab 1532 das Inkareich.")
match("Ordne die Herrscher ihren Reichen zu.", [["Moctezuma", "Azteken"], ["Atahualpa", "Inka"]],
      "Beide Herrscher starben während der Eroberung durch die Spanier.")
mc("Was befindet sich heute dort, wo die Hauptstadt der Azteken, Tenochtitlan, lag?", ["Ciudad de México", "Lima", "Cuzco",
                                                                                       "La Habana"], 0,
   "Tenochtitlan lag auf einer Insel im Texcoco-See. Darauf bauten die Spanier ihre Stadt.")
tf("Viele Ureinwohner starben während der conquista an Gewalt und an Krankheiten, die die Europäer mitbrachten.", True,
   "Richtig. Gegen Krankheiten wie Pocken (la viruela) hatten die Menschen in Amerika keine Abwehrkräfte.")
match("Diese spanischen Wörter kommen aus dem Arabischen. Ordne zu.", [["el aceite", "das Öl"], ["el azúcar", "der Zucker"],
                                                                     ["la almohada", "das Kissen"], ["el arroz", "der Reis"],
                                                                     ["ojalá", "hoffentlich"]],
      "Durch fast 800 Jahre arabischer Präsenz kamen tausende Wörter ins Spanische, oft mit al- am Anfang.")
match("Diese Wörter kamen aus amerikanischen Sprachen ins Spanische (und ins Deutsche). Ordne zu.",
      [["el chocolate", "Schokolade"], ["el tomate", "Tomate"], ["el aguacate", "Avocado"], ["la patata (la papa)", "Kartoffel"]],
      "chocolate, tomate und aguacate kommen aus dem Nahuatl (Azteken), papa aus dem Quechua (Inka).")
cloze("Ergänze das indefinido: Los árabes ___ (llegar) a la Península Ibérica en 711.", [["llegaron"]],
      "Abgeschlossenes Ereignis mit Jahreszahl → indefinido, ellos → llegaron.", strict=True)
cloze("Ergänze das indefinido: Cristóbal Colón ___ (salir) de Palos de la Frontera en agosto de 1492.", [["salió"]],
      "él → salió (mit Akzent).", strict=True)
cloze("Ergänze den Superlativ: El Tajo es el río ___ largo ___ la Península Ibérica.", [["más"], ["de"]],
      "Superlativ: el/la + más + Adjektiv + de.")
mc("Welcher Satz ist richtig?", ["Barcelona está en el noreste de España.", "Barcelona es en el noreste de España.",
                                 "Barcelona hay en el noreste de España.", "Barcelona están en el noreste de España."], 0,
   "Die Lage von Orten drückt man mit estar aus.")
match("Ordne die Himmelsrichtungen zu.", [["el norte", "Norden"], ["el sur", "Süden"], ["el este", "Osten"], ["el oeste", "Westen"]],
      "Andalucía está en el sur, Galicia en el noroeste.")
mc("Welches Meer liegt östlich von Spanien?", ["el mar Mediterráneo", "el océano Atlántico", "el mar Cantábrico", "el océano Pacífico"], 0,
   "Im Osten und Süden das Mittelmeer, im Norden das Kantabrische Meer, im Westen der Atlantik.")
mc("Wo liegt der Titicacasee?", ["an der Grenze zwischen Peru und Bolivien", "in Mexiko", "in Chile", "in Argentinien"], 0,
   "Der Titicacasee liegt auf etwa 3800 m Höhe an der Grenze von Peru und Bolivien.")
tf("Die Atacama-Wüste in Chile gehört zu den trockensten Gegenden der Erde.", True,
   "Richtig. Dort regnet es an manchen Orten jahrelang nicht.")
mc("Was bedeutet „el turismo de masas“?", ["Massentourismus", "Rucksackreise", "Stadtrundfahrt", "Reisebüro"], 0,
   "Viele Orte an der spanischen Küste leben vom Tourismus. Massentourismus kann aber zu Problemen wie Wohnungsmangel führen.")
match("Ordne den Reisewortschatz zu.", [["el alojamiento", "die Unterkunft"], ["el albergue", "die Herberge"],
                                       ["la reserva", "die Buchung"], ["el billete", "die Fahrkarte"], ["la maleta", "der Koffer"]],
      "In Lateinamerika sagt man statt el billete oft el boleto.")
es("Übersetze: Die Alhambra ist in Granada.", ["La Alhambra está en Granada."], "Lage → estar.")
es("Übersetze: Kolumbus kam 1492 in Amerika an.", ["Colón llegó a América en 1492.", "Cristóbal Colón llegó a América en 1492.",
                                                  "En 1492 Colón llegó a América.", "En 1492, Colón llegó a América."],
   "llegar a = ankommen in. Kolumbus heißt auf Spanisch Cristóbal Colón.")
order("Ordne die Ereignisse zeitlich.", ["Llegada de los árabes a la Península Ibérica", "Caída de Granada y llegada de Colón a América",
                                         "Conquista del Imperio azteca por Hernán Cortés", "Conquista del Imperio inca por Francisco Pizarro"],
      "711 – 1492 – 1519 bis 1521 – ab 1532.")
mc("Was ist „el spanglish“?", ["eine Mischung aus Spanisch und Englisch, z. B. in den USA", "ein spanischer Dialekt in Andalusien",
                               "die Amtssprache Puerto Ricos", "eine alte Sprache der Inka"], 0,
   "In den USA sprechen über 40 Millionen Menschen zu Hause Spanisch. Im Alltag mischen viele die Sprachen.")
tf("In Argentinien und Uruguay sagt man statt „tú“ oft „vos“.", True,
   "Richtig. Das nennt man voseo: vos tenés, vos sos (statt tú tienes, tú eres).")
match("Ordne die Wörter aus Spanien den Wörtern aus Lateinamerika zu.",
      [["el coche", "el carro / el auto"], ["el ordenador", "la computadora"], ["el zumo", "el jugo"], ["coger el autobús", "tomar el bus"]],
      "Spanisch klingt in jedem Land etwas anders, man versteht sich aber gut.")
es("Wie heißt die Hauptstadt Perus auf Spanisch?", ["Lima"], "Lima liegt an der Pazifikküste.")
es("Wie heißt Spanien auf Spanisch? Schreib das Wort mit ñ.", ["España"], "España – das ñ ist Pflicht. Die Einwohner heißen los españoles.",
   strict=True)
cloze("Ergänze die Nationalität: Frida Kahlo era una pintora ___ (aus Mexiko). Lionel Messi es un futbolista ___ (aus Argentinien).",
      [["mexicana"], ["argentino"]], "Nationalitäten schreibt man klein und gleicht sie an: mexicana (weiblich), argentino (männlich).")
mc("Welche Region Spaniens liegt ganz im Süden?", ["Andalucía", "Galicia", "Cataluña", "Asturias"], 0,
   "Andalucía mit Sevilla, Granada, Córdoba und Málaga liegt im Süden. Galicia und Asturias liegen im Norden.")
tf("Ceuta und Melilla sind spanische Städte an der Küste Nordafrikas.", True,
   "Richtig. Beide grenzen an Marokko und gehören zu Spanien.")
free("Stell auf Spanisch eine spanischsprachige Stadt vor, die du besuchen möchtest (5 Sätze): Lage, Sehenswürdigkeiten, etwas "
     "Geschichte und warum du hinwillst.",
     "Me gustaría visitar Granada. Está en el sur de España, en Andalucía, cerca de Sierra Nevada. La Alhambra es el monumento "
     "más famoso de la ciudad. Hasta 1492 Granada fue un reino musulmán. Quiero ir porque me interesa la historia.",
     ["Lage mit estar", "mindestens eine Sehenswürdigkeit", "ein historisches Ereignis im indefinido",
      "Begründung (porque …)"])


# ------------------------------------------------------------------ futuro simple, condicional, Konditionalsatz (10)
TOPICS.append({"id": "futuro_condicional", "name": "futuro simple, condicional simple und Bedingungssätze mit si", "grade": "10"})
topic("futuro_condicional")
FUT = ["é", "ás", "á", "emos", "éis", "án"]
COND = ["ía", "ías", "ía", "íamos", "íais", "ían"]
match("Ordne die Formen von „hablar“ im futuro simple zu.",
      [["yo", "hablaré"], ["tú", "hablarás"], ["él", "hablará"], ["nosotros", "hablaremos"], ["ellos", "hablarán"]],
      "futuro simple = Infinitiv + é, ás, á, emos, éis, án. Alle Formen außer nosotros tragen einen Akzent.")
for v, p_i in [("viajar", 0), ("comer", 2), ("vivir", 3), ("estudiar", 5), ("escribir", 1), ("ser", 4)]:
    es(f"Bilde das futuro simple: {PERS[p_i]} ({v})", [v + FUT[p_i]],
       f"Infinitiv + Endung: {v} + {FUT[p_i]} → {v + FUT[p_i]}.", "Hänge die Endung an den ganzen Infinitiv.", strict=True)
match("Ordne die unregelmäßigen Stämme im futuro zu.",
      [["tener", "tendr-"], ["poder", "podr-"], ["hacer", "har-"], ["decir", "dir-"], ["querer", "querr-"]],
      "Die Endungen bleiben regelmäßig, nur der Stamm ändert sich: tendré, podré, haré, diré, querré.")
for v, f, ex in [("tener", "tendré", "tener → tendr- → tendré"), ("salir", "saldrá", "salir → saldr- → saldrá"),
                 ("hacer", "haremos", "hacer → har- → haremos"), ("venir", "vendrán", "venir → vendr- → vendrán"),
                 ("saber", "sabrás", "saber → sabr- → sabrás"), ("poner", "pondré", "poner → pondr- → pondré"),
                 ("decir", "dirá", "decir → dir- → dirá")]:
    pers = {"tendré": "yo", "saldrá": "ella", "haremos": "nosotros", "vendrán": "ellos", "sabrás": "tú", "pondré": "yo",
            "dirá": "él"}[f]
    es(f"Bilde das futuro simple: {pers} ({v})", [f], ex + ".", "Unregelmäßiger Stamm, regelmäßige Endung.", strict=True)
mc("Welche Form ist futuro simple?", ["hablará", "hablara", "hablaba", "habla"], 0,
   "hablará (Akzent auf der letzten Silbe) ist futuro. hablara ohne Akzent ist eine andere Form (imperfecto de subjuntivo).")
mc("Was ist der Unterschied zwischen „Voy a viajar“ und „Viajaré“?",
   ["ir a + Infinitiv wirkt näher und geplanter, das futuro allgemeiner oder ferner.", "Es gibt keinen Unterschied in der Bedeutung, "
    "aber Viajaré ist Vergangenheit.", "Voy a viajar ist höflicher.", "Viajaré benutzt man nur in Lateinamerika."], 0,
   "Beide beziehen sich auf die Zukunft. Im Alltag benutzt man oft ir a + Infinitiv, für Vorhersagen und Versprechen gern das futuro.")
mc("Was bedeutet „¿Dónde estará Ben? – Estará en casa.“?", ["Wo ist Ben wohl? – Er wird wohl zu Hause sein.",
                                                            "Wo war Ben? – Er war zu Hause.", "Wo wohnt Ben? – Er wohnt zu Hause.",
                                                            "Wohin geht Ben? – Er geht nach Hause."], 0,
   "Das futuro drückt auch eine Vermutung über die Gegenwart aus: Serán las diez. = Es wird wohl zehn Uhr sein.")
cloze("Ergänze das futuro simple: En 2050 la gente ___ (usar) más energía solar y ___ (haber) menos coches de gasolina.",
      [["usará"], ["habrá"]], "la gente ist Singular → usará. haber → habr- → habrá (es wird geben).", strict=True)
cloze("Ergänze das futuro simple: Mañana ___ (llover) en el norte y ___ (hacer) sol en el sur.",
      [["lloverá"], ["hará"]], "Wetterberichte stehen oft im futuro: lloverá, hará sol, nevará.", strict=True)
# condicional
match("Ordne die Formen von „gustar“ und „poder“ im condicional zu.",
      [["me gustaría", "ich würde gern"], ["podrías", "du könntest"], ["podríamos", "wir könnten"], ["les gustaría", "sie würden gern"]],
      "condicional = Infinitiv bzw. unregelmäßiger Stamm + ía, ías, ía, íamos, íais, ían.")
for v, p_i in [("comprar", 0), ("vivir", 2), ("ayudar", 1), ("viajar", 3), ("comer", 5)]:
    es(f"Bilde den condicional simple: {PERS[p_i]} ({v})", [v + COND[p_i]],
       f"{v} + {COND[p_i]} → {v + COND[p_i]}. Alle Formen haben einen Akzent auf dem í.", "Infinitiv + Endung des imperfecto von -er-Verben.",
       strict=True)
for v, f, pers in [("tener", "tendría", "yo"), ("hacer", "haríamos", "nosotros"), ("decir", "dirías", "tú"), ("poder", "podrían", "ellos"),
                   ("salir", "saldría", "ella")]:
    es(f"Bilde den condicional simple: {pers} ({v})", [f], f"Gleicher Stamm wie im futuro: {f}.", "", strict=True)
mc("Welche Bitte ist am höflichsten?", ["¿Podría usted ayudarme, por favor?", "¡Ayúdeme!", "Usted me ayuda.", "¿Me ayuda o no?"], 0,
   "Mit dem condicional (podría, querría, me gustaría) klingen Bitten höflich.")
mc("Was bedeutet „Yo que tú, hablaría con la profesora.“?", ["An deiner Stelle würde ich mit der Lehrerin sprechen.",
                                                            "Ich habe mit der Lehrerin gesprochen.", "Du sprichst mit der Lehrerin.",
                                                            "Ich werde mit der Lehrerin sprechen."], 0,
   "Yo que tú / Yo en tu lugar + condicional = Ratschlag.")
cloze("Gib einen Rat mit „deber“ im condicional: Estás muy cansado. ___ (deber, tú) dormir más.", [["Deberías", "deberías"]],
      "deberías + Infinitiv = du solltest.", strict=True)
es("Übersetze: Ich würde gern nach Mexiko reisen.", ["Me gustaría viajar a México.", "A mí me gustaría viajar a México.",
                                                    "Me gustaría ir a México."],
   "me gustaría + Infinitiv = ich würde gern.", strict=True)
tf("„Me gustaría“ ist eine Form des condicional.", True, "Richtig: gustar → gustaría.")
mc("Welche Form passt? „Dijo que ___ el sábado.“ (Er sagte, er würde am Samstag kommen.)", ["vendría", "vendrá", "venía", "venga"], 0,
   "In der indirekten Rede nach einem Verb in der Vergangenheit wird aus dem futuro der condicional.")
# Konditionalsatz
mc("Welche Form folgt nach „si“ (wenn/falls) in einem realen Bedingungssatz?", ["presente de indicativo", "futuro simple",
                                                                                "presente de subjuntivo", "condicional"], 0,
   "Nach si steht im realen Bedingungssatz das Präsens, NIE das futuro und nie der presente de subjuntivo.")
for q, gaps, ex in [
    ("Si ___ (hacer) buen tiempo, ___ (ir, nosotros) a la playa.", [["hace"], ["iremos", "vamos"]],
     "si + presente (hace) → futuro (iremos) oder presente (vamos)."),
    ("Si ___ (estudiar, tú), ___ (aprobar) el examen.", [["estudias"], ["aprobarás", "apruebas"]],
     "si + presente → futuro: aprobarás."),
    ("Si Mia ___ (tener) tiempo, te ___ (llamar) esta tarde.", [["tiene"], ["llamará", "llama"]], "si + presente → futuro."),
    ("Si ___ (estar, vosotros) cansados, ¡___ (descansar, vosotros) un poco!", [["estáis"], ["descansad"]],
     "si + presente → Imperativ (descansad).")]:
    cloze("Ergänze den Bedingungssatz: " + q, gaps, ex, "si + presente, dann futuro, presente oder Imperativ.", strict=True)
mc("Welcher Satz ist richtig?", ["Si llueve, me quedaré en casa.", "Si lloverá, me quedaré en casa.", "Si llueva, me quedaré en casa.",
                                 "Si llovería, me quedo en casa."], 0,
   "Nach si steht nicht das futuro und nicht der condicional, sondern das Präsens.")
tf("Im Satz „Si tuviera dinero, viajaría por el mundo.“ geht es um eine unwahrscheinliche oder nicht reale Bedingung.", True,
   "Richtig. si + imperfecto de subjuntivo (tuviera) + condicional (viajaría) = irrealer Bedingungssatz. Diese Form "
   "musst du in Klasse 10 vor allem verstehen.")
mc("Was bedeutet „Si tuviera más tiempo, aprendería a tocar la guitarra.“?",
   ["Wenn ich mehr Zeit hätte, würde ich Gitarre spielen lernen.", "Wenn ich mehr Zeit habe, lerne ich Gitarre.",
    "Als ich mehr Zeit hatte, lernte ich Gitarre.", "Ich habe Zeit und lerne Gitarre."], 0,
   "tuviera = hätte, aprendería = würde lernen.")
order("Ordne den Bedingungssatz.", ["Si", "terminamos", "pronto", "los", "deberes", "veremos", "una", "película"],
      "Si terminamos pronto los deberes, veremos una película.")
order("Ordne die Wettervorhersage.", ["Mañana por la mañana habrá niebla en el centro.", "Al mediodía saldrá el sol.",
                                      "Por la tarde subirán las temperaturas.", "Por la noche lloverá en el norte."],
      "Wetterberichte folgen dem Tagesverlauf und stehen meist im futuro.")
es("Übersetze: Wenn du willst, helfe ich dir.", ["Si quieres, te ayudo.", "Si quieres, te ayudaré.", "Si quieres te ayudo.",
                                                 "Si quieres te ayudaré."],
   "si + presente (quieres) → presente oder futuro.", strict=True)
es("Übersetze: Wir werden es sehen.", ["Ya veremos.", "Lo veremos.", "Veremos."], "ver → veremos. Ya veremos = Mal sehen.", strict=True)
match("Ordne die Satzhälften zu.", [["Si pierdes el autobús,", "llegarás tarde."], ["Si me escribes,", "te contestaré."],
                                    ["Si tuviera alas,", "volaría."], ["Si fuera rico,", "compraría una isla."]],
      "Real: si + presente → futuro. Irreal: si + imperfecto de subjuntivo → condicional.")
multi("Welche Sätze sind höfliche Bitten?", ["¿Podrías cerrar la ventana?", "¿Te importaría esperar un momento?",
                                             "Cierra la ventana.", "¿Me dejarías tu bolígrafo?"], [0, 1, 3],
      "Bitten im condicional (podrías, te importaría, me dejarías) sind höflicher als der Imperativ.")
free("Wie stellst du dir dein Leben in 15 Jahren vor? Schreib 5 Sätze im futuro simple und einen Satz mit „me gustaría“.",
     "Dentro de quince años viviré en una ciudad grande. Trabajaré como ingeniera. Tendré un piso pequeño con balcón. "
     "Hablaré tres idiomas y viajaré mucho. Si tengo tiempo, haré deporte cada día. Me gustaría tener un perro.",
     ["mindestens fünf Formen im futuro simple", "unregelmäßige Formen (tendré, haré …) richtig",
      "ein Satz mit me gustaría", "Zeitangaben (dentro de …, en el futuro …)"])


# ------------------------------------------------------------------ Subjuntivo nach Gefühlen, Zweifeln, unpersönlichen Ausdrücken (10)
TOPICS.append({"id": "subjuntivo_emociones", "name": "Subjuntivo nach Gefühlen, Zweifeln und unpersönlichen Ausdrücken (Umwelt)",
               "grade": "10"})
topic("subjuntivo_emociones")
match("Ordne die Ausdrücke des Gefühls zu.", [["Me alegra que …", "Es freut mich, dass …"], ["Me molesta que …", "Es stört mich, dass …"],
                                              ["Siento que …", "Es tut mir leid, dass …"], ["Me da miedo que …", "Ich habe Angst, dass …"],
                                              ["Me sorprende que …", "Es überrascht mich, dass …"]],
      "Nach Ausdrücken des Gefühls + que steht der subjuntivo, wenn das Subjekt wechselt.")
match("Ordne die unpersönlichen Ausdrücke zu.", [["Es importante que …", "Es ist wichtig, dass …"],
                                                 ["Es necesario que …", "Es ist nötig, dass …"], ["Es mejor que …", "Es ist besser, dass …"],
                                                 ["Es una pena que …", "Es ist schade, dass …"], ["Es posible que …", "Es ist möglich, dass …"]],
      "Unpersönliche Ausdrücke mit Bewertung oder Möglichkeit verlangen den subjuntivo.")
for q, ans, ex in [
    ("Me alegra que ___ (venir, tú) a mi cumpleaños.", "vengas", "Gefühl (me alegra que) → subjuntivo: vengas."),
    ("Me molesta que la gente ___ (tirar) basura en el parque.", "tire", "la gente ist Singular → tire."),
    ("Siento que no ___ (poder, vosotros) venir.", "podáis", "Bedauern (siento que) → subjuntivo: podáis."),
    ("Me da miedo que el nivel del mar ___ (subir) tanto.", "suba", "Angst (me da miedo que) → subjuntivo: suba."),
    ("Es importante que ___ (ahorrar, nosotros) agua.", "ahorremos", "es importante que → subjuntivo: ahorremos."),
    ("Es necesario que todos ___ (reciclar) el plástico.", "reciclen", "es necesario que → subjuntivo, todos → reciclen."),
    ("Es una pena que ___ (desaparecer) tantos bosques.", "desaparezcan",
     "desaparecer → desaparezco → desaparezcan (Plural, weil tantos bosques)."),
    ("Es mejor que ___ (ir, tú) en bici al instituto.", "vayas", "es mejor que → subjuntivo. ir → vayas."),
    ("Es posible que mañana ___ (nevar).", "nieve", "Möglichkeit → subjuntivo. nevar (e → ie): nieve."),
    ("No creo que el problema ___ (ser) tan fácil.", "sea", "Verneinte Meinung (no creo que) → subjuntivo: sea."),
    ("Dudo que Ben ___ (saber) la respuesta.", "sepa", "Zweifel (dudo que) → subjuntivo. saber → sepa."),
    ("Me sorprende que no ___ (haber) más carriles bici en la ciudad.", "haya", "haber → haya (es gibt → que haya)."),
]:
    cloze("Ergänze den subjuntivo: " + q, [[ans]], ex, "Gefühl, Zweifel oder Bewertung + que → subjuntivo.", strict=True)
mc("Indikativ oder subjuntivo? „Es verdad que el clima ___ cambiando.“", ["está", "esté", "estar", "estará"], 0,
   "Feststellungen (es verdad que, es cierto que, es evidente que) verlangen den Indikativ.")
mc("Indikativ oder subjuntivo? „No es verdad que el reciclaje ___ inútil.“", ["sea", "es", "ser", "será"], 0,
   "Verneinte Feststellungen (no es verdad que) drücken Zweifel aus → subjuntivo.")
mc("Indikativ oder subjuntivo? „Creo que Lea ___ razón.“", ["tiene", "tenga", "tener", "tuviera"], 0,
   "Bejahtes creo que → Indikativ. Verneint (no creo que) → subjuntivo: No creo que tenga razón.")
mc("Indikativ oder subjuntivo? „No pienso que ___ demasiado tarde.“", ["sea", "es", "está", "fue"], 0,
   "no pienso que → subjuntivo.")
tf("Nach „es evidente que“ steht der subjuntivo.", False, "Falsch. es evidente que (es ist offensichtlich) ist eine Feststellung → Indikativ.")
tf("Nach „quizás“ oder „tal vez“ (vielleicht) kann der subjuntivo stehen.", True,
   "Richtig: Quizás venga mañana. Je unsicherer, desto eher subjuntivo.")
multi("Welche Ausdrücke verlangen den subjuntivo?", ["es importante que", "es cierto que", "me alegra que", "dudo que", "sé que"],
      [0, 2, 3], "es cierto que und sé que drücken Sicherheit aus → Indikativ.")
match("Indikativ oder subjuntivo? Ordne zu.", [["Estoy seguro de que …", "Indikativ"], ["No estoy seguro de que …", "subjuntivo"]],
      "Sicherheit → Indikativ. Unsicherheit oder Zweifel → subjuntivo.")
mc("Welcher Satz ist richtig?", ["Me alegro de estar aquí.", "Me alegro de que esté aquí yo.", "Me alegro que estoy aquí.",
                                 "Me alegro de que estoy aquí."], 0,
   "Gleiches Subjekt (ich freue mich – ich bin hier) → Infinitiv: Me alegro de estar aquí.")
mc("Welcher Satz ist richtig?", ["Es importante proteger la naturaleza.", "Es importante que proteger la naturaleza.",
                                 "Es importante que protegemos la naturaleza.", "Es importante protejamos la naturaleza."], 0,
   "Allgemein ohne bestimmte Person → Infinitiv. Mit Person: Es importante que protejamos la naturaleza.")
es("Bilde den subjuntivo: nosotros (proteger)", ["protejamos"], "g wird vor a zu j, damit die Aussprache gleich bleibt: protejamos.",
   strict=True)
es("Bilde den subjuntivo: ellos (contaminar)", ["contaminen"], "-ar-Verb → Endung mit e: contaminen.", strict=True)
es("Übersetze: Es ist wichtig, dass wir weniger Plastik benutzen.",
   ["Es importante que usemos menos plástico.", "Es importante que utilicemos menos plástico."],
   "es importante que + subjuntivo: usemos.", strict=True)
es("Übersetze: Es freut mich, dass du hier bist.", ["Me alegra que estés aquí.", "Me alegro de que estés aquí."],
   "me alegra que / me alegro de que + subjuntivo: estés.", strict=True)
es("Übersetze: Ich glaube nicht, dass er kommt.", ["No creo que venga.", "Yo no creo que venga.", "No creo que él venga."],
   "no creo que + subjuntivo: venga.", strict=True)
vocab([("el medio ambiente", "die Umwelt", ["Umwelt"]), ("reciclar", "recyceln", ["wiederverwerten", "recyclen"]),
       ("la contaminación", "die Verschmutzung", ["Verschmutzung", "Umweltverschmutzung"]),
       ("ahorrar", "sparen", ["einsparen"]), ("el cambio climático", "der Klimawandel", ["Klimawandel"]),
       ("los residuos", "der Abfall", ["Abfall", "Müll", "die Abfälle"]),
       ("la energía renovable", "die erneuerbare Energie", ["erneuerbare Energie"]),
       ("la sequía", "die Dürre", ["Dürre", "Trockenheit"]), ("el contenedor", "der Container", ["Mülltonne", "Container", "Tonne"]),
       ("proteger", "schützen", ["beschützen"])])
cloze("Ergänze die Präposition: Tenemos que luchar ___ el cambio climático.", [["contra"]], "luchar contra = kämpfen gegen.")
order("Ordne die Argumentation.", ["El cambio climático es un gran problema.", "Por eso es necesario que todos hagamos algo.",
                                   "Por ejemplo, es importante que usemos más el transporte público.",
                                   "En conclusión, cada persona puede ayudar."],
      "These – Folgerung (por eso) – Beispiel (por ejemplo) – Schluss (en conclusión).")
mc("Was bedeutet „Ojalá los gobiernos tomen medidas.“?", ["Hoffentlich ergreifen die Regierungen Maßnahmen.",
                                                         "Die Regierungen haben Maßnahmen ergriffen.",
                                                         "Die Regierungen werden keine Maßnahmen ergreifen.",
                                                         "Die Regierungen messen die Temperatur."], 0,
   "tomar medidas = Maßnahmen ergreifen. ojalá + subjuntivo (tomen).")
mc("Indikativ oder subjuntivo? „Es normal que los jóvenes ___ preocupados por el futuro.“", ["estén", "están", "estar", "estarán"], 0,
   "es normal que (Bewertung) → subjuntivo: estén.")
mc("Indikativ oder subjuntivo? „Está claro que ___ que actuar ya.“", ["tenemos", "tengamos", "tener", "tuviéramos"], 0,
   "está claro que (es ist klar) ist eine Feststellung → Indikativ.")
cloze("Ergänze: Tal vez Jonas ___ (tener) razón, pero no estoy seguro.", [["tenga"]],
      "tal vez + Unsicherheit → subjuntivo: tenga.", strict=True)
cloze("Ergänze Indikativ oder subjuntivo: Sé que ___ (ser) difícil, pero no creo que ___ (ser) imposible.", [["es"], ["sea"]],
      "sé que → Indikativ (es). no creo que → subjuntivo (sea).", strict=True)
mc("Was bedeutet „Me preocupa que haya tantos incendios forestales.“?",
   ["Es macht mir Sorgen, dass es so viele Waldbrände gibt.", "Ich freue mich, dass es keine Waldbrände gibt.",
    "Ich glaube, dass es Waldbrände geben wird.", "Es gab viele Waldbrände."], 0,
   "preocupar = Sorgen machen. el incendio forestal = der Waldbrand. haya = subjuntivo von hay.")
tf("„Es posible que llueva.“ und „Puede que llueva.“ bedeuten beide „Es kann sein, dass es regnet.“", True,
   "Richtig. Beide Ausdrücke verlangen den subjuntivo.")
free("Was kann man an deiner Schule für die Umwelt tun? Schreib 5 Sätze mit mindestens drei verschiedenen Auslösern des subjuntivo.",
     "En mi instituto hay mucha basura en el patio. Es importante que todos separemos los residuos. Me molesta que muchos alumnos "
     "tiren botellas de plástico. Es mejor que traigamos botellas reutilizables. Ojalá la dirección ponga más contenedores.",
     ["mindestens drei Auslöser (es importante que, me molesta que …)", "subjuntivo richtig gebildet",
      "Wortschatz Umwelt", "konkrete Vorschläge"])


# ------------------------------------------------------------------ voz pasiva (10)
TOPICS.append({"id": "voz_pasiva", "name": "Passiv: ser + Partizip, pasiva refleja mit se und Geschichte und Gegenwart",
               "grade": "10"})
topic("voz_pasiva")
mc("Wie bildet man das Passiv (voz pasiva) im Spanischen?", ["ser + Partizip (angeglichen) + por + Urheber",
                                                            "haber + Partizip", "estar + gerundio", "ir a + Infinitiv"], 0,
   "La casa fue construida por mi abuelo. Das Partizip passt sich an das Subjekt an (casa → construida).")
tf("Im Passiv mit ser passt sich das Partizip an das Subjekt an.", True,
   "Richtig: El libro fue escrito … · La novela fue escrita … · Los cuadros fueron pintados …")
tf("Im Perfekt mit haber passt sich das Partizip ebenfalls an: „Las chicas han llegadas.“", False,
   "Falsch. Nach haber bleibt das Partizip unverändert (han llegado). Nur nach ser und estar wird angeglichen.")
for q, gaps, ex in [
    ("El Guernica ___ ___ (pintar) por Pablo Picasso en 1937.", [["fue"], ["pintado"]],
     "el Guernica ist männlich Singular → fue pintado. indefinido, weil es ein abgeschlossenes Ereignis ist."),
    ("Don Quijote ___ ___ (escribir) por Miguel de Cervantes.", [["fue"], ["escrito"]], "escribir → escrito (unregelmäßig)."),
    ("La Alhambra ___ ___ (construir) en los siglos XIII y XIV.", [["fue"], ["construida"]],
     "la Alhambra ist weiblich → construida."),
    ("Cien años de soledad ___ ___ (escribir) por Gabriel García Márquez.", [["fue"], ["escrita"]],
     "Gemeint ist la novela (der Roman), darum weiblich: escrita."),
    ("Los billetes de euro ___ ___ (introducir) en España en 2002.", [["fueron"], ["introducidos"]],
     "los billetes ist männlich Plural → fueron introducidos."),
    ("El Museo Guggenheim de Bilbao ___ ___ (diseñar) por Frank Gehry.", [["fue"], ["diseñado"]], "el museo → diseñado."),
    ("Las nuevas reglas ___ ___ (aprobar) ayer por el consejo escolar.", [["fueron"], ["aprobadas"]],
     "las reglas → weiblich Plural → aprobadas."),
    ("Cada año, el Premio Cervantes ___ ___ (otorgar) a un escritor o una escritora en lengua española.", [["es"], ["otorgado"]],
     "Präsens Passiv: es + Partizip. otorgar = verleihen. Im Alltag sagt man eher: Se otorga el Premio Cervantes …"),
]:
    cloze("Ergänze das Passiv (ser + Partizip): " + q, gaps, ex, "Form von ser + angeglichenes Partizip.", strict=True)
es("Forme ins Passiv um: Los alumnos organizan la fiesta. → La fiesta ___ por los alumnos.", ["es organizada"],
   "Präsens Passiv: es + organizada (la fiesta ist weiblich).", strict=True)
es("Forme ins Passiv um: Picasso pintó muchos cuadros. → Muchos cuadros ___ por Picasso.", ["fueron pintados"],
   "indefinido Passiv: fueron + pintados (männlich Plural).", strict=True)
es("Forme ins Passiv um: La policía detuvo a los ladrones. → Los ladrones ___ por la policía.", ["fueron detenidos"],
   "detener → detenido. Plural → fueron detenidos.", strict=True)
es("Forme ins Passiv um: Una empresa española construirá el puente. → El puente ___ por una empresa española.",
   ["será construido"], "futuro Passiv: será + construido.", strict=True)
mc("Welches Wort leitet im Passiv den Urheber ein?", ["por", "para", "de", "con"], 0, "El libro fue escrito por Cervantes. = … von Cervantes.")
mc("Welche Form passt? „Las cartas ___ ayer.“", ["fueron enviadas", "fueron enviados", "fue enviadas", "han sido enviado"], 0,
   "las cartas → weiblich Plural → fueron enviadas.")
# pasiva refleja
mc("Was ist die „pasiva refleja“?", ["ein Passiv mit se + Verb in der 3. Person: Se venden pisos.",
                                     "ein reflexives Verb wie levantarse", "das Passiv mit estar", "die Befehlsform mit Pronomen"], 0,
   "Im Alltag benutzt man das Passiv mit se viel häufiger als ser + Partizip.")
mc("Was bedeutet „Se habla español.“?", ["Hier wird Spanisch gesprochen.", "Er spricht Spanisch mit sich selbst.",
                                         "Sprich Spanisch!", "Sie hat Spanisch gesprochen."], 0,
   "se + 3. Person = man / es wird … gemacht.")
for q, ans, ex in [
    ("En esta tienda se ___ (vender) bicicletas.", ["venden"], "bicicletas ist Plural → se venden."),
    ("En España se ___ (cenar) muy tarde.", ["cena"], "Ohne Subjekt im Plural steht die 3. Person Singular: se cena."),
    ("¿Cómo se ___ (escribir) tu nombre?", ["escribe"], "tu nombre ist Singular → se escribe."),
    ("En Galicia se ___ (hablar) gallego y castellano.", ["hablan"], "Zwei Sprachen (Plural) → se hablan."),
    ("Aquí no se ___ (poder) fumar.", ["puede"], "se + Verb + Infinitiv: se puede, se debe."),
    ("Se ___ (buscar) camareros para el verano.", ["buscan"], "camareros ist Plural → se buscan."),
]:
    cloze("Ergänze die pasiva refleja: " + q, [ans], ex, "Singular- oder Pluralform? Schau auf das Nomen.", strict=True)
match("Ordne die Schilder zu.", [["Se alquila", "Zu vermieten"], ["Se vende", "Zu verkaufen"], ["Se prohíbe fumar", "Rauchen verboten"],
                                 ["Se habla alemán", "Wir sprechen Deutsch"]],
      "Auf Schildern steht häufig die pasiva refleja.")
mc("Welcher Satz ist richtig?", ["Se necesitan voluntarios.", "Se necesita voluntarios.", "Se necesitamos voluntarios.",
                                 "Se necesitado voluntarios."], 0,
   "voluntarios ist Plural → se necesitan. (Im Alltag hört man manchmal auch den Singular, korrekt ist der Plural.)")
# estar + participio
mc("ser oder estar? „La tienda ___ cerrada.“ (Zustand: Das Geschäft hat zu.)", ["está", "es", "fue", "ha"], 0,
   "estar + Partizip beschreibt einen Zustand (das Ergebnis), ser + Partizip den Vorgang.")
mc("Was ist der Unterschied? „La puerta fue cerrada.“ – „La puerta está cerrada.“",
   ["Die Tür wurde geschlossen (Vorgang). – Die Tür ist geschlossen (Zustand).", "Beide Sätze bedeuten genau dasselbe.",
    "Der erste Satz steht im Präsens, der zweite in der Vergangenheit.", "Der erste Satz ist falsch."], 0,
   "Wie im Deutschen: werden-Passiv (Vorgang) und sein-Passiv (Zustand).")
cloze("Ergänze ser oder estar: Los deberes ya ___ hechos. – ¿Por quién ___ hechos? – Por mí, claro.",
      [["están"], ["fueron"]], "Zustand jetzt → están hechos. Vorgang (wer hat sie gemacht?) → fueron hechos.", strict=True)
# Geschichte und Gegenwart
mc("In welchem Jahr trat Spanien der Europäischen Gemeinschaft (heute EU) bei?", ["1986", "1958", "1992", "2002"], 0,
   "Spanien und Portugal traten 1986 bei. 1992 fanden die Olympischen Spiele in Barcelona und die Expo in Sevilla statt.")
tf("„La Unión Europea“ ist weiblich, darum sagt man „la UE“.", True, "Richtig: la Unión Europea, abgekürzt la UE.")
match("Ordne die Werke ihren Urhebern zu.", [["Don Quijote", "Miguel de Cervantes"], ["el Guernica", "Pablo Picasso"],
                                             ["Cien años de soledad", "Gabriel García Márquez"], ["la Sagrada Familia", "Antoni Gaudí"]],
      "Im Passiv: Don Quijote fue escrito por Cervantes. El Guernica fue pintado por Picasso.")
mc("Was bedeutet „el invento“?", ["die Erfindung", "der Winter", "die Einladung", "der Wind"], 0,
   "inventar = erfinden. Ein spanischer Erfinder: Isaac Peral baute eines der ersten U-Boote mit Elektroantrieb (1888).")
mc("Wer erfand den Lutscher „Chupa Chups“ (1958) – ein Beispiel für eine spanische Erfindung?",
   ["Enric Bernat", "Pablo Picasso", "Miguel de Cervantes", "Rafael Nadal"], 0,
   "Enric Bernat aus Barcelona. Das Logo soll Salvador Dalí entworfen haben.")
order("Ordne die Wörter zu einem Passivsatz.", ["El", "puente", "fue", "inaugurado", "por", "la", "alcaldesa"],
      "El puente fue inaugurado por la alcaldesa. = Die Brücke wurde von der Bürgermeisterin eingeweiht.")
order("Ordne die Wörter zu einem Satz mit pasiva refleja.", ["En", "México", "se", "celebra", "el", "Día", "de", "Muertos"],
      "En México se celebra el Día de Muertos. = In Mexiko wird der Tag der Toten gefeiert.")
es("Übersetze mit se: Hier werden Fahrräder repariert.", ["Aquí se reparan bicicletas.", "Se reparan bicicletas aquí.",
                                                          "Aquí se arreglan bicicletas.", "Se arreglan bicicletas aquí."],
   "bicicletas ist Plural → se reparan.", strict=True)
es("Übersetze mit ser: Das Buch wurde 1605 veröffentlicht.", ["El libro fue publicado en 1605."],
   "publicar → publicado. indefinido: fue.", strict=True)
multi("Welche Sätze stehen im Passiv?", ["La ciudad fue fundada en 1535.", "Se venden entradas aquí.", "Ben se ducha cada mañana.",
                                         "Mia ha comprado pan."], [0, 1],
      "fue fundada (ser-Passiv) und se venden (pasiva refleja). se ducha ist ein reflexives Verb, ha comprado ist Aktiv (perfecto).")
tf("Im gesprochenen Spanisch benutzt man ser + Partizip seltener als im Deutschen das werden-Passiv.", True,
   "Richtig. Man benutzt lieber das Aktiv oder die pasiva refleja: Se construyó un puente.")
match("Ordne die Partizipien in der richtigen Form zu (Passiv mit ser).",
      [["La carta fue …", "escrita"], ["Los muros fueron …", "construidos"], ["El concierto fue …", "grabado"],
       ["Las fotos fueron …", "hechas"]],
      "Das Partizip richtet sich nach Genus und Zahl des Subjekts.")
es("Forme ins Passiv um: Millones de personas ven la serie. → La serie ___ por millones de personas.", ["es vista"],
   "ver → visto, weiblich: vista. Präsens: es vista.", strict=True)
es("Forme ins Passiv um: Los romanos fundaron la ciudad. → La ciudad ___ por los romanos.", ["fue fundada"],
   "indefinido: fue + fundada (la ciudad).", strict=True)
cloze("Ergänze die pasiva refleja im indefinido: En 1992 se ___ (celebrar) los Juegos Olímpicos en Barcelona.", [["celebraron"]],
      "los Juegos Olímpicos ist Plural → se celebraron.", strict=True)
cloze("Ergänze die pasiva refleja: ¿Dónde se ___ (comprar) las entradas para el concierto?", [["compran"]],
      "las entradas ist Plural → se compran.", strict=True)
mc("Wie sagt man natürlicher? „Das Museum wird um 10 Uhr geöffnet.“", ["El museo se abre a las diez.", "El museo es abierto a las diez.",
                                                                     "El museo está abriendo a las diez.", "El museo se abren a las diez."], 0,
   "Für regelmäßige Vorgänge benutzt man meist die pasiva refleja: se abre. „es abierto“ klingt ungewöhnlich.")
mc("Welche Form hat das Partizip in „Las ventanas están ___.“ (abrir)?", ["abiertas", "abiertos", "abierta", "abridas"], 0,
   "abrir → abierto (unregelmäßig), weiblich Plural: abiertas.")
tf("„Se dice que …“ bedeutet „Man sagt, dass …“.", True, "Richtig. Unpersönliches se: Se dice que mañana hará calor.")
free("Stell auf Spanisch in 4–5 Sätzen ein berühmtes Bauwerk, Kunstwerk oder eine Erfindung aus der spanischsprachigen Welt vor. "
     "Benutze mindestens zwei Passivformen.",
     "La Sagrada Familia es una iglesia en Barcelona. Fue diseñada por Antoni Gaudí. Las obras empezaron en 1882 y todavía no "
     "está terminada. Cada año es visitada por millones de turistas. En la tienda del museo se venden muchos recuerdos.",
     ["mindestens zwei Passivformen (ser + Partizip oder se)", "Partizip angeglichen", "Urheber mit por",
      "Sachinformationen richtig"])


# ------------------------------------------------------------------ Arbeitswelt, Berufe, Praktikum, Bewerbung (10)
TOPICS.append({"id": "trabajo", "name": "Arbeitswelt: Berufe, Praktikum, Bewerbung und formelle Briefe", "grade": "10"})
topic("trabajo")
vocab([("el trabajo", "die Arbeit", ["Arbeit", "Job", "Stelle"]), ("la empresa", "das Unternehmen", ["Unternehmen", "Firma", "Betrieb"]),
       ("las prácticas", "das Praktikum", ["Praktikum"]), ("el sueldo", "das Gehalt", ["Gehalt", "Lohn"]),
       ("la entrevista de trabajo", "das Vorstellungsgespräch", ["Vorstellungsgespräch", "Bewerbungsgespräch"]),
       ("el horario", "die Arbeitszeit", ["Arbeitszeit", "Stundenplan", "Zeitplan"]),
       ("el currículum", "der Lebenslauf", ["Lebenslauf", "CV"]), ("la experiencia", "die Erfahrung", ["Erfahrung"]),
       ("el puesto", "die Stelle", ["Stelle", "Arbeitsplatz", "Posten"]), ("el jefe", "der Chef", ["Chef", "Vorgesetzter"]),
       ("el compañero de trabajo", "der Kollege", ["Kollege", "Arbeitskollege"]), ("solicitar", "sich bewerben", ["beantragen", "bewerben"]),
       ("la carta de presentación", "das Anschreiben", ["Anschreiben", "Bewerbungsschreiben", "Motivationsschreiben"]),
       ("el paro", "die Arbeitslosigkeit", ["Arbeitslosigkeit"]), ("la formación profesional", "die Berufsausbildung", ["Berufsausbildung", "Ausbildung"])])
match("Ordne die Berufe zu.", [["el médico / la médica", "Arzt / Ärztin"], ["el enfermero / la enfermera", "Krankenpfleger / Krankenschwester"],
                               ["el abogado / la abogada", "Rechtsanwalt / Rechtsanwältin"], ["el ingeniero / la ingeniera", "Ingenieur / Ingenieurin"],
                               ["el cocinero / la cocinera", "Koch / Köchin"]],
      "Viele Berufe bilden die weibliche Form auf -a.")
match("Ordne die Berufe zu (Teil 2).", [["el/la periodista", "Journalist/in"], ["el/la dentista", "Zahnarzt/Zahnärztin"],
                                        ["el/la policía", "Polizist/in"], ["el/la cantante", "Sänger/in"], ["el/la electricista", "Elektriker/in"]],
      "Berufe auf -ista und -nte haben meist nur eine Form. Das Geschlecht zeigt der Artikel: el/la periodista.")
mc("Wie heißt die weibliche Form von „el profesor“?", ["la profesora", "la profesor", "la profesoria", "la profesa"], 0,
   "Endet ein Beruf auf Konsonant, hängt man oft -a an: profesor → profesora, director → directora.")
mc("Welcher Beruf passt? „Trabaja en un hospital y cuida a los enfermos.“", ["el enfermero", "el abogado", "el cocinero", "el periodista"], 0,
   "cuidar = pflegen, sich kümmern. los enfermos = die Kranken.")
mc("Welcher Beruf passt? „Escribe artículos para un periódico.“", ["la periodista", "la peluquera", "la dentista", "la camarera"], 0,
   "el periódico (Zeitung) → el/la periodista.")
mc("Welcher Beruf passt? „Sirve comida y bebida en un restaurante.“", ["el camarero", "el mecánico", "el arquitecto", "el panadero"], 0,
   "servir = servieren. el camarero = der Kellner.")
cloze("Ergänze ser + Beruf ohne Artikel: Mi madre ___ ingeniera y mi padre ___ enfermero.", [["es"], ["es"]],
      "Bei Berufen steht nach ser kein unbestimmter Artikel: Es ingeniera (nicht: es una ingeniera).")
tf("„Mi tío es un médico.“ ist die übliche Art zu sagen, dass jemand Arzt ist.", False,
   "Falsch. Ohne Artikel: Mi tío es médico. Mit Adjektiv steht der Artikel: Es un médico muy bueno.")
match("Ordne die Begriffe des formellen Briefes zu.", [["Estimada señora García:", "Sehr geehrte Frau García,"],
                                                       ["Me dirijo a ustedes para …", "Ich wende mich an Sie, um …"],
                                                       ["Quedo a la espera de su respuesta.", "Ich freue mich auf Ihre Antwort."],
                                                       ["Atentamente,", "Mit freundlichen Grüßen"]],
      "In spanischen Briefen steht nach der Anrede ein Doppelpunkt: Estimado señor López:")
mc("Welches Satzzeichen steht in spanischen Briefen nach der Anrede?", ["ein Doppelpunkt (:)", "ein Komma (,)", "ein Ausrufezeichen (!)",
                                                                        "ein Semikolon (;)"], 0,
   "Estimada señora Ruiz: – Danach beginnt der Text mit einem Großbuchstaben.")
mc("Welche Anrede passt in einer Bewerbung, wenn du den Namen nicht kennst?", ["Estimados señores:", "¡Hola, chicos!", "Querido amigo:",
                                                                              "¿Qué tal?"], 0,
   "Estimados señores / Estimado/a señor/a ist neutral und höflich. Querido/a benutzt man für Freunde und Familie.")
mc("Welche Form passt in einen formellen Brief? „¿___ usted enviarme más información?“", ["Podría", "Puedes", "Podrías", "Pueden"], 0,
   "usted + 3. Person Singular, höflich im condicional: ¿Podría usted …?")
cloze("Ergänze die usted-Form: Le ___ (escribir, yo) porque ___ (estar, yo) interesada en el puesto. ¿___ (tener, usted) un momento?",
      [["escribo"], ["estoy"], ["Tiene", "tiene"]], "Die angeredete Person (usted) bekommt die 3. Person Singular: tiene.", strict=True)
order("Ordne die Teile einer Bewerbung.", ["Estimada señora Martín:", "Me llamo Lea Schulz y tengo dieciséis años.",
                                           "Me gustaría hacer unas prácticas en su hotel en julio.",
                                           "Hablo alemán, inglés y español y me encanta trabajar con personas.",
                                           "Quedo a la espera de su respuesta. Atentamente, Lea Schulz"],
      "Anrede – Vorstellung – Anliegen – Qualifikationen – Schluss und Gruß.")
mc("Was bedeutet „Busco unas prácticas de tres semanas.“?", ["Ich suche ein dreiwöchiges Praktikum.", "Ich übe drei Wochen lang.",
                                                            "Ich habe drei Wochen Ferien.", "Ich arbeite seit drei Wochen."], 0,
   "las prácticas (Plural!) = das Praktikum. hacer prácticas = ein Praktikum machen.")
mc("Was fragt man in einem Vorstellungsgespräch? „¿Por qué quiere trabajar con nosotros?“", ["Warum möchten Sie bei uns arbeiten?",
                                                                                            "Wann möchten Sie anfangen?",
                                                                                            "Wie viel möchten Sie verdienen?",
                                                                                            "Wo haben Sie gearbeitet?"], 0,
   "quiere (usted) = Sie möchten. con nosotros = bei uns.")
match("Ordne die Stärken zu.", [["responsable", "verantwortungsbewusst"], ["puntual", "pünktlich"], ["trabajador", "fleißig"],
                                ["creativo", "kreativ"], ["flexible", "flexibel"]],
      "In einer Bewerbung beschreibt man seine Stärken: Soy responsable y puntual.")
es("Übersetze: Ich möchte Ärztin werden.", ["Quiero ser médica.", "Me gustaría ser médica.", "Quiero ser doctora.",
                                           "Me gustaría ser doctora."],
   "Berufswunsch: quiero ser / me gustaría ser + Beruf ohne Artikel.", strict=False)
es("Übersetze: Ich habe Erfahrung mit Kindern.", ["Tengo experiencia con niños.", "Tengo experiencia con los niños."],
   "tener experiencia con/en = Erfahrung haben mit/in.")
cloze("Ergänze mit futuro: Después del bachillerato ___ (estudiar, yo) Medicina o ___ (hacer, yo) una formación profesional.",
      [["estudiaré"], ["haré"]], "futuro für Zukunftspläne. hacer → haré.", strict=True)
cloze("Ergänze mit subjuntivo: Mis padres quieren que ___ (encontrar, yo) un trabajo que me ___ (gustar).",
      [["encuentre"], ["guste"]], "querer que → subjuntivo (encuentre). un trabajo que me guste = eine Arbeit, die mir gefallen soll.",
      strict=True)
mc("Was ist in Spanien „el bachillerato“?", ["die zwei letzten Schuljahre vor dem Studium (Oberstufe)", "der Bachelor an der Universität",
                                            "die Grundschule", "ein Praktikum"], 0,
   "Nach der ESO (bis etwa 16 Jahre) folgt das bachillerato (2 Jahre) oder die formación profesional.")
tf("Die Abkürzung ESO steht für die Pflichtschulzeit der Sekundarstufe in Spanien (etwa 12 bis 16 Jahre).", True,
   "ESO = Educación Secundaria Obligatoria.")
mc("Was bedeutet „un trabajo a tiempo parcial“?", ["eine Teilzeitstelle", "eine Vollzeitstelle", "eine Zeitarbeit", "ein Ferienjob"], 0,
   "a tiempo parcial = Teilzeit, a tiempo completo = Vollzeit.")
multi("Was gehört in einen spanischen Lebenslauf (currículum)?", ["los datos personales", "la formación", "la experiencia laboral",
                                                                   "los idiomas", "la lista de todas las notas desde la primaria"],
      [0, 1, 2, 3], "Persönliche Daten, Ausbildung, Berufserfahrung, Sprachen und Kenntnisse – aber nicht jede einzelne Note.")
es("Übersetze: Wann kann ich anfangen?", ["¿Cuándo puedo empezar?", "¿Cuándo puedo comenzar?", "¿Cuándo empiezo?"],
   "empezar/comenzar = anfangen. Fragewort cuándo mit Akzent.", strict=True)
mc("Was bedeutet „Trabajo en equipo.“ im Lebenslauf?", ["Teamarbeit / Ich arbeite im Team.", "Ich arbeite allein.",
                                                        "Ich arbeite in einem Fußballverein.", "Ich arbeite im Büro."], 0,
   "el equipo = das Team (auch: die Mannschaft). trabajar en equipo = im Team arbeiten.")
cloze("Ergänze die Präpositionen: Trabajo ___ una empresa de software ___ Madrid desde hace dos años.", [["en", "para"], ["en"]],
      "trabajar en/para una empresa; en Madrid. desde hace = seit (Zeitdauer).")
mc("Was ist „el Erasmus“ für viele spanische Studierende?", ["ein Austauschprogramm der EU für Studium und Praktikum im Ausland",
                                                            "eine Universität in Madrid", "ein Schulabschluss", "eine Arbeitslosenversicherung"], 0,
   "Das EU-Programm Erasmus+ fördert Auslandsaufenthalte für Schülerinnen und Schüler, Auszubildende und Studierende.")
es("Übersetze: Er arbeitet als Kellner in einem Restaurant.", ["Trabaja de camarero en un restaurante.",
                                                               "Trabaja como camarero en un restaurante.",
                                                               "Él trabaja de camarero en un restaurante.",
                                                               "Él trabaja como camarero en un restaurante."],
   "arbeiten als = trabajar de / trabajar como (ohne Artikel).")
match("Ordne die Arbeitsorte zu.", [["la oficina", "das Büro"], ["la fábrica", "die Fabrik"], ["el taller", "die Werkstatt"],
                                    ["la tienda", "das Geschäft"], ["el hospital", "das Krankenhaus"]],
      "la fábrica = die Fabrik. Vorsicht, falscher Freund aus dem Englischen: fabric heißt Stoff (la tela).")
free("Schreib eine kurze Bewerbung (5–6 Sätze) um ein Praktikum in einem Hotel in Valencia: Anrede, Vorstellung, Anliegen, "
     "Stärken, Schlussformel.",
     "Estimados señores: Me llamo Jonas Weber, tengo dieciséis años y soy alumno de un instituto en Erfurt. Me gustaría hacer "
     "unas prácticas en su hotel en julio. Hablo alemán, inglés y un poco de español. Soy responsable, puntual y me gusta trabajar "
     "en equipo. Quedo a la espera de su respuesta. Atentamente, Jonas Weber",
     ["formelle Anrede mit Doppelpunkt und Schlussformel", "usted-Formen bzw. ustedes", "Anliegen mit me gustaría",
      "mindestens zwei Stärken"])


# ------------------------------------------------------------------ Lebensweise, Feste, Werte und Zusammenleben (9/10)
TOPICS.append({"id": "fiestas_sociedad", "name": "Feste und Traditionen, Zusammenleben und Meinungen begründen", "grade": "9/10"})
topic("fiestas_sociedad")
match("Ordne die Feste den Orten zu.", [["las Fallas", "Valencia"], ["San Fermín", "Pamplona"], ["la Feria de Abril", "Sevilla"],
                                        ["la Tomatina", "Buñol"], ["el Inti Raymi", "Cusco (Perú)"]],
      "Viele Feste sind an einen Ort gebunden und ziehen Besucher aus aller Welt an.")
mc("Was passiert bei „las Fallas“ in Valencia?", ["Große Figuren aus Holz und Pappe werden aufgestellt und am Ende verbrannt.",
                                                   "Man wirft mit Tomaten.", "Man isst um Mitternacht zwölf Trauben.",
                                                   "Kinder bekommen Geschenke von den Heiligen Drei Königen."], 0,
   "Las Fallas finden im März statt und enden am 19. März mit la cremà, dem Verbrennen der Figuren (los ninots).")
mc("Was macht man in Spanien an Silvester (Nochevieja) um Mitternacht?", ["Man isst zwölf Weintrauben, eine bei jedem Glockenschlag.",
                                                                          "Man wirft Tomaten.", "Man verbrennt Figuren.",
                                                                          "Man geht zum Strand und schwimmt."], 0,
   "Las doce uvas de la suerte: Wer alle zwölf schafft, soll im neuen Jahr Glück haben.")
mc("Wann bekommen Kinder in Spanien traditionell Geschenke von „los Reyes Magos“?", ["am 6. Januar", "am 24. Dezember", "am 6. Dezember",
                                                                                    "am 1. November"], 0,
   "Am Abend des 5. Januar gibt es Umzüge (la cabalgata), am Morgen des 6. Januar liegen die Geschenke da.")
mc("Was feiert man beim „Día de Muertos“ in Mexiko?", ["Man erinnert sich fröhlich an verstorbene Familienmitglieder.",
                                                       "Man feiert die Unabhängigkeit.", "Man feiert den Frühling.",
                                                       "Man feiert den Geburtstag der Stadt."], 0,
   "Am 1. und 2. November schmückt man Altäre (ofrendas) mit Fotos, Blumen (cempasúchil), Kerzen und Essen.")
mc("Was ist eine „quinceañera“ in Lateinamerika?", ["ein großes Fest zum 15. Geburtstag eines Mädchens", "ein Fest am 15. Januar",
                                                    "eine Schulabschlussfeier", "ein Hochzeitstanz"], 0,
   "quince = fünfzehn. Besonders in Mexiko wird der 15. Geburtstag groß gefeiert.")
tf("„La Semana Santa“ ist die Woche vor Ostern, in der es in vielen Städten Prozessionen gibt.", True,
   "Richtig. Besonders bekannt sind die Prozessionen in Sevilla, Málaga und Valladolid.")
tf("„Nochebuena“ ist der 31. Dezember.", False, "Falsch. Nochebuena ist der 24. Dezember (Heiligabend), Nochevieja der 31. Dezember.")
match("Ordne die Feiertage zu.", [["Nochebuena", "24. Dezember"], ["Navidad", "25. Dezember"], ["Nochevieja", "31. Dezember"],
                                  ["Año Nuevo", "1. Januar"], ["Día de Reyes", "6. Januar"]],
      "Die Weihnachtszeit dauert in Spanien bis zum Dreikönigstag.")
vocab([("la fiesta", "das Fest", ["Fest", "Party", "Feier"]), ("la tradición", "die Tradition", ["Tradition", "Brauch"]),
       ("celebrar", "feiern", []), ("el desfile", "der Umzug", ["Umzug", "Parade", "Festzug"]),
       ("los fuegos artificiales", "das Feuerwerk", ["Feuerwerk"]), ("disfrazarse", "sich verkleiden", ["verkleiden"]),
       ("el respeto", "der Respekt", ["Respekt", "Achtung"]), ("la igualdad", "die Gleichheit", ["Gleichheit", "Gleichberechtigung"]),
       ("la convivencia", "das Zusammenleben", ["Zusammenleben"]), ("el voluntariado", "die Freiwilligenarbeit", ["Ehrenamt", "Freiwilligendienst", "Freiwilligenarbeit"])])
match("Ordne die Konnektoren zu.", [["además", "außerdem"], ["sin embargo", "jedoch"], ["aunque", "obwohl"], ["por eso", "deshalb"],
                                    ["en cambio", "dagegen"]],
      "Mit Konnektoren verbindest du Argumente zu einem zusammenhängenden Text.")
for q, ans, ex in [
    ("Me encantan las fiestas populares. ___, no me gusta el ruido de los petardos. (jedoch)", ["Sin embargo", "sin embargo"],
     "sin embargo = jedoch, trotzdem. Danach steht ein Komma."),
    ("___ hace frío, mucha gente sale a la calle en Nochevieja. (obwohl)", ["Aunque", "aunque"], "aunque = obwohl."),
    ("Mi abuela vive sola. ___, la visitamos cada domingo. (deshalb)", ["Por eso", "por eso"], "por eso = deshalb."),
    ("El voluntariado es útil para la sociedad. ___, puedes conocer a gente nueva. (außerdem)", ["Además", "además"],
     "además = außerdem."),
]:
    cloze("Ergänze den Konnektor: " + q, [ans], ex, "Achte auf die deutsche Bedeutung in Klammern.", strict=True)
mc("Welcher Satz ist richtig? (Relativsatz)", ["La chica que vive al lado es de Colombia.", "La chica quien vive al lado es de Colombia.",
                                              "La chica cual vive al lado es de Colombia.", "La chica qué vive al lado es de Colombia."], 0,
   "Das häufigste Relativpronomen ist que (ohne Akzent). quien steht vor allem nach Präpositionen: la chica con quien hablo.")
cloze("Ergänze das Relativpronomen: El pueblo ___ nació mi abuelo está en Galicia.", [["donde", "en el que", "en que"]],
      "Ort → donde oder en el que. Als Relativpronomen ohne Akzent.", strict=True)
cloze("Ergänze das Relativpronomen: Mis amigos, con ___ voy al concierto, son de Jena.", [["quienes", "los que", "los cuales"]],
      "Nach Präposition und bei Personen: con quienes / con los que.", strict=True)
mc("Was bedeutet „Cada persona tiene derecho a ser tratada con respeto.“?", ["Jeder Mensch hat das Recht, mit Respekt behandelt zu werden.",
                                                                            "Jeder Mensch muss andere respektieren.",
                                                                            "Jeder Mensch hat einen Anwalt.", "Jeder Mensch wird bewertet."], 0,
   "tener derecho a = das Recht haben auf/zu. tratar = behandeln.")
mc("Was bedeutet „la convivencia entre generaciones“?", ["das Zusammenleben der Generationen", "der Streit zwischen Generationen",
                                                        "die Rente", "die Familienfeier"], 0,
   "convivir = zusammenleben. la generación = die Generation.")
mc("Was ist „una persona migrante“?", ["ein Mensch, der in ein anderes Land oder eine andere Region zieht", "ein Tourist im Urlaub",
                                       "ein Grenzbeamter", "ein Bewohner eines Dorfes"], 0,
   "emigrar = auswandern, inmigrar = einwandern, la migración = die Migration.")
match("Ordne die Begriffe zur Migration zu.", [["emigrar", "auswandern"], ["inmigrar", "einwandern"], ["la integración", "die Integration"],
                                                ["el idioma materno", "die Muttersprache"]],
      "Wer aus seinem Land weggeht, emigra. Im neuen Land ist er ein inmigrante.")
tf("Im 20. Jahrhundert wanderten viele Menschen aus Spanien aus, unter anderem nach Lateinamerika, Frankreich und Deutschland.", True,
   "Richtig. In den 1960er-Jahren kamen viele Spanierinnen und Spanier als Arbeitskräfte nach Deutschland.")
mc("Welche Meinung ist höflich formuliert?", ["Entiendo tu punto de vista, pero yo lo veo de otra manera.", "¡Eso es una tontería!",
                                              "No tienes ni idea.", "¡Cállate!"], 0,
   "Respektvoll diskutieren: Entiendo tu opinión, pero … / Tienes razón en parte, sin embargo …")
match("Ordne die Redemittel für eine Diskussion zu.", [["Tienes razón.", "Du hast recht."], ["No es así.", "So ist das nicht."],
                                                       ["Depende.", "Es kommt darauf an."], ["Desde mi punto de vista …", "Aus meiner Sicht …"]],
      "Redemittel helfen, die eigene Meinung zu sagen und auf andere einzugehen.")
order("Ordne den Text über ein Fest.", ["Cada año, en marzo, se celebran las Fallas en Valencia.",
                                        "Durante varias semanas, los vecinos construyen enormes figuras.",
                                        "El 19 de marzo por la noche, las figuras se queman.",
                                        "Después de la fiesta, empieza el trabajo para el año siguiente."],
      "Zeitangaben (cada año, durante, el 19 de marzo, después) helfen beim Ordnen.")
es("Übersetze: Wir feiern Silvester mit der Familie.", ["Celebramos la Nochevieja con la familia.", "Celebramos Nochevieja con la familia.",
                                                        "Celebramos la Nochevieja en familia.", "Celebramos Nochevieja en familia.",
                                                        "Celebramos la Nochevieja con nuestra familia.", "Celebramos Nochevieja con nuestra familia."],
   "celebrar = feiern. Nochevieja = Silvester(abend).")
es("Übersetze: Ich bin der Meinung, dass alle die gleichen Rechte haben.",
   ["Opino que todos tienen los mismos derechos.", "Pienso que todos tienen los mismos derechos.",
    "Creo que todos tienen los mismos derechos.", "Soy de la opinión de que todos tienen los mismos derechos."],
   "Nach bejahtem opinar/pensar/creer que steht der Indikativ: tienen.")
cloze("Ergänze den subjuntivo: Es importante que todos ___ (respetar) las opiniones de los demás.", [["respeten"]],
      "es importante que + subjuntivo: respeten.", strict=True)
cloze("Ergänze das imperfecto: Cuando mis abuelos ___ (ser) jóvenes, no ___ (haber) móviles.", [["eran"], ["había"]],
      "Beschreibung der Vergangenheit → imperfecto: eran, había.", strict=True)
multi("Welche Wörter sind Konnektoren für Gegensätze?", ["sin embargo", "pero", "además", "aunque", "por eso"], [0, 1, 3],
      "sin embargo, pero, aunque drücken Gegensätze aus. además fügt hinzu, por eso nennt eine Folge.")
mc("Was bedeutet „la Fiesta Mayor“ bzw. „las fiestas del pueblo“?", ["das jährliche Hauptfest eines Ortes zu Ehren seines Schutzpatrons",
                                                                    "ein Fest nur für den Bürgermeister", "eine Geburtstagsfeier",
                                                                    "der Nationalfeiertag"], 0,
   "Fast jedes Dorf in Spanien hat seine fiestas mit Musik, Umzügen und Feuerwerk, oft im Sommer.")
mc("Was ist „un villancico“?", ["ein Weihnachtslied", "ein kleines Dorf", "ein Kuchen zu Ostern", "ein Faschingskostüm"], 0,
   "Villancicos singt man in der Weihnachtszeit. Zu Dreikönig isst man den roscón de Reyes.")
cloze("Ergänze das Präsens: En Nochebuena muchas familias ___ (cenar) juntas y después ___ (cantar) villancicos.",
      [["cenan"], ["cantan"]], "muchas familias ist Plural → cenan, cantan.", strict=True)
tf("Das Wort „fiesta“ kann „Fest“, „Party“ und „Feiertag“ bedeuten.", True,
   "Richtig. Hoy es fiesta = Heute ist Feiertag. Una fiesta de cumpleaños = eine Geburtstagsparty.")
es("Übersetze: Ich verkleide mich als Pirat.", ["Me disfrazo de pirata.", "Yo me disfrazo de pirata."],
   "disfrazarse de = sich verkleiden als. Reflexiv: me disfrazo.")
mc("Welches Wort passt? „En mi barrio viven personas de muchos países. La ___ es muy buena.“",
   ["convivencia", "contaminación", "contraseña", "conquista"], 0, "la convivencia = das Zusammenleben.")
match("Ordne die Werte zu.", [["la tolerancia", "die Toleranz"], ["la solidaridad", "die Solidarität"], ["la libertad", "die Freiheit"],
                              ["la justicia", "die Gerechtigkeit"], ["la amistad", "die Freundschaft"]],
      "Nomen auf -dad und -tad sind weiblich: la libertad, la amistad.")
free("Beschreibe auf Spanisch ein Fest, das du gern feierst (deutsch oder spanischsprachig), in 5–6 Sätzen: Wann, wo, was macht man, "
     "was gefällt dir? Benutze mindestens zwei Konnektoren.",
     "Mi fiesta favorita es la Nochevieja. La celebro con mi familia y con amigos. Primero cenamos juntos y después vemos los fuegos "
     "artificiales. Aunque hace mucho frío, salimos a la calle a medianoche. Además, este año queremos probar las doce uvas. "
     "Me gusta porque es un momento para estar juntos.",
     ["Zeit, Ort und Bräuche beschrieben", "mindestens zwei Konnektoren", "Meinung begründet (porque …)", "Verben richtig konjugiert"])


# ================================================================ Klasse 11/12 (Qualifikationsphase)
topic("q_subjuntivo")
for v, ell, yo in [("hablar", "hablaron", "hablara"), ("comer", "comieron", "comiera"), ("vivir", "vivieron", "viviera"),
                   ("ser", "fueron", "fuera"), ("tener", "tuvieron", "tuviera"), ("decir", "dijeron", "dijera"),
                   ("hacer", "hicieron", "hiciera"), ("poder", "pudieron", "pudiera"), ("querer", "quisieron", "quisiera"),
                   ("venir", "vinieron", "viniera"), ("dar", "dieron", "diera"), ("pedir", "pidieron", "pidiera"),
                   ("leer", "leyeron", "leyera")]:
    es(f"Bilde das imperfecto de subjuntivo: yo ({v})", [yo],
       f"Man nimmt die 3. Person Plural des indefinido ({ell}), streicht -ron und hängt -ra an: {yo}.",
       "Ausgangspunkt ist die Form „ellos“ im pretérito indefinido.", strict=True)
cloze("Bilde den imperfecto de subjuntivo von „hablar“: tú ___, nosotros ___, ellos ___", [["hablaras"], ["habláramos"], ["hablaran"]],
      "hablar: hablara, hablaras, hablara, habláramos, hablarais, hablaran. Bei nosotros trägt die Form einen Akzent.", strict=True)
cloze("Bilde den imperfecto de subjuntivo von „tener“: yo ___, vosotros ___", [["tuviera"], ["tuvierais"]],
      "tener: tuviera, tuvieras, tuviera, tuviéramos, tuvierais, tuvieran.", strict=True)
mc("Wie lautet die zweite Form auf -se für „yo comiera“?", ["comiese", "comese", "comiere", "comiera-se"], 0,
   "Der imperfecto de subjuntivo hat zwei gleichwertige Formen: comiera und comiese. In Spanien liest man beide, im Alltag ist -ra häufiger.")
mc("Welcher Satz drückt eine unwahrscheinliche Bedingung in der Gegenwart aus?",
   ["Si tuviera más tiempo, viajaría más.", "Si tengo más tiempo, viajaré más.", "Si tenía más tiempo, viajaba más.",
    "Si tendría más tiempo, viajaría más."], 0,
   "Irrealer Bedingungssatz: si + imperfecto de subjuntivo, Hauptsatz im condicional. Nach si steht nie das condicional.",
   "Wenn die Bedingung nur ausgedacht ist, nimmt man si + imperfecto de subjuntivo.")
mc("Welcher Satz ist grammatisch richtig?", ["Si vivieras en Madrid, conocerías a mis primos.",
                                            "Si vivirías en Madrid, conocerías a mis primos.",
                                            "Si vives en Madrid, conocerías a mis primos.",
                                            "Si vivieras en Madrid, conocieras a mis primos."], 0,
   "Nebensatz mit si: imperfecto de subjuntivo (vivieras). Hauptsatz: condicional (conocerías).")
tf("Nach „si“ in einem irrealen Bedingungssatz darf kein condicional stehen.", True,
   "Richtig. Das condicional steht im Hauptsatz, im si-Satz steht der imperfecto de subjuntivo.")
tf("„Si llueve, nos quedamos en casa“ ist ein irrealer Bedingungssatz.", False,
   "Falsch. Das ist ein realer Fall (Indikativ): Es kann wirklich regnen. Irreal wäre: Si lloviera, nos quedaríamos en casa.")
cloze("Ergänze den irrealen Bedingungssatz: Si ___ (ganar, yo) la lotería, ___ (comprar) una casa en la playa.",
      [["ganara", "ganase"], ["compraría"]],
      "si + imperfecto de subjuntivo (ganara), Hauptsatz im condicional (compraría).", strict=True)
cloze("Ergänze: Si Mia ___ (saber) bailar, ___ (ir) a la clase de salsa.", [["supiera", "supiese"], ["iría"]],
      "saber → supiera (Stamm sup-); ir → condicional iría.", strict=True)
cloze("Ergänze: Si ___ (haber) menos coches, la ciudad ___ (ser) más tranquila.", [["hubiera", "hubiese"], ["sería"]],
      "haber → hubiera. Beim condicional ist ser regelmäßig gebildet: sería.", strict=True)
mc("Wie drückt man höflich einen Wunsch aus („Ich möchte einen Kaffee“)?",
   ["Quisiera un café.", "Quiero un café, por favor, ya.", "Quería que un café.", "Quisieras un café."], 0,
   "Quisiera (imperfecto de subjuntivo von querer) klingt höflicher als quiero. Ähnlich: ¿Pudiera ayudarme?",
   "Höfliche Wunschform von querer.")
es("Sag höflich: „Ich würde gern mit dir sprechen.“ (querer, imperfecto de subjuntivo)", ["Quisiera hablar contigo."],
   "Quisiera + Infinitiv ist eine höfliche Wunschform.", strict=True)
mc("Welcher Satz drückt einen unerfüllbaren Wunsch in der Gegenwart aus?",
   ["Ojalá tuviera más vacaciones.", "Ojalá tenga más vacaciones.", "Ojalá tengo más vacaciones.", "Ojalá tendría más vacaciones."], 0,
   "Ojalá + imperfecto de subjuntivo: Der Wunsch ist in der Gegenwart unwahrscheinlich oder nicht erfüllt. Ojalá + presente de subjuntivo: Der Wunsch ist möglich.")
mc("Was ist der Unterschied zwischen „Ojalá llueva“ und „Ojalá lloviera“?",
   ["Das erste Mal ist der Regen möglich, das zweite Mal unwahrscheinlich.", "Das erste ist Vergangenheit, das zweite Zukunft.",
    "Es gibt keinen Unterschied.", "Das erste ist höflicher."], 0,
   "Ojalá + presente: Erfüllung möglich. Ojalá + imperfecto: Erfüllung unwahrscheinlich oder Gegenteil ist Realität.")
mc("Welcher Satz passt? „Habla como si ___ (er wäre) el jefe.“", ["fuera", "es", "sería", "será"], 0,
   "como si (als ob) steht immer mit imperfecto oder pluscuamperfecto de subjuntivo: Habla como si fuera el jefe.")
cloze("Ergänze nach „como si“: Lea baila como si ___ (ser) profesional, y Ben habla como si no ___ (entender) nada.",
      [["fuera", "fuese"], ["entendiera", "entendiese"]],
      "como si verlangt den Subjuntivo der Vergangenheit, auch wenn die Handlung in der Gegenwart spielt.", strict=True)
mc("Welche Zeit steht in der Vergangenheit nach einem Wunsch im imperfecto: „Mi madre quería que yo ___ más.“",
   ["estudiara", "estudie", "estudiaré", "estudiaría"], 0,
   "Steht der Hauptsatz in einer Vergangenheit (quería), folgt im subordinierten que-Satz der imperfecto de subjuntivo (Zeitenfolge).")
cloze("Zeitenfolge: Quiero que vengas. → Quería que ___.", [["vinieras", "vinieses"]],
      "Hauptsatz im Präsens → presente de subjuntivo. Hauptsatz in Vergangenheit → imperfecto de subjuntivo: venir → vinieras.",
      strict=True)
cloze("Zeitenfolge: Es importante que ___ (llegar, tú) a tiempo. / Fue importante que ___ (llegar, tú) a tiempo.",
      [["llegues"], ["llegaras", "llegases"]],
      "Präsens im Hauptsatz → llegues; Vergangenheit im Hauptsatz → llegaras.", strict=True)
es("Übersetze: Der Lehrer wollte, dass wir mehr lesen.", ["El profesor quería que leyéramos más.", "El profesor quería que leyésemos más.",
                                                          "El profesor quiso que leyéramos más.", "El profesor quiso que leyésemos más.",
                                                          "El profe quería que leyéramos más.", "La profesora quería que leyéramos más."],
   "querer que + subjuntivo. Nach quería steht der imperfecto: leyéramos (leer → leyeron → leyera).", strict=True)
es("Übersetze: Ich hoffte, dass du kommst.", ["Esperaba que vinieras.", "Esperaba que vinieses.", "Yo esperaba que vinieras.",
                                              "Yo esperaba que vinieses.", "Esperaba que tú vinieras."],
   "esperar que + subjuntivo; Hauptsatz im imperfecto → vinieras.", strict=True)
mc("Welche Form hat der Satz? „No creía que Jonas ___ la verdad.“", ["dijera", "dijo", "dice", "diría"], 0,
   "no creer que + subjuntivo. Vergangenheit im Hauptsatz → imperfecto de subjuntivo: dijera.")
mc("Wann steht nach „creer que“ der Indikativ und wann der Subjuntivo?",
   ["Bejaht: Indikativ (creo que viene); verneint: Subjuntivo (no creo que venga).", "Immer Subjuntivo.", "Immer Indikativ.",
    "Bejaht: Subjuntivo; verneint: Indikativ."], 0,
   "Creo que + Indikativ, no creo que + Subjuntivo. Dasselbe gilt für pensar und parecer.")
cloze("Indikativ oder Subjuntivo? Creo que Ben ___ (tener) razón, pero no creo que ___ (ser) fácil convencer a todos.",
      [["tiene"], ["sea"]], "creo que + Indikativ (tiene); no creo que + Subjuntivo (sea).", strict=True)
cloze("Indikativ oder Subjuntivo? Es verdad que el cambio climático ___ (ser) un problema, pero no es verdad que nadie ___ (hacer) nada.",
      [["es"], ["haga"]],
      "es verdad que + Indikativ; no es verdad que + Subjuntivo.", strict=True)
mc("Welcher Satz ist richtig?", ["Busco un piso que tenga dos habitaciones.", "Busco un piso que tiene dos habitaciones.",
                                 "Busco un piso que tendría dos habitaciones.", "Busco un piso que tuvo dos habitaciones."], 0,
   "Im Relativsatz steht der Subjuntivo, wenn der Gegenstand unbekannt oder unbestimmt ist (ich weiß nicht, ob es ihn gibt).")
mc("Welcher Satz drückt aus, dass die Wohnung bereits existiert?",
   ["Tengo un piso que tiene dos habitaciones.", "Tengo un piso que tenga dos habitaciones.",
    "Tengo un piso que tuviera dos habitaciones.", "Tengo un piso que tendría dos habitaciones."], 0,
   "Bekannte, existierende Dinge: Indikativ im Relativsatz.")
cloze("Ergänze: No hay nadie que ___ (poder) resolver este problema sin ayuda. Necesito a alguien que me ___ (ayudar).",
      [["pueda"], ["ayude"]],
      "Nach Verneinung (no hay nadie que) und bei unbestimmten Personen (alguien que) steht der Subjuntivo.", strict=True)
mc("Welche Konjunktion verlangt immer den Subjuntivo?", ["para que", "porque", "pues", "ya que"], 0,
   "para que (damit) + Subjuntivo: Te lo explico para que lo entiendas. porque, pues, ya que + Indikativ.")
cloze("Ergänze: Te llamo para que ___ (saber, tú) la hora. / Habla despacio para que todos te ___ (entender).",
      [["sepas"], ["entiendan"]],
      "para que → Subjuntivo. saber → sepas; todos → entiendan.", strict=True)
mc("Welche Konjunktionen verlangen immer den Subjuntivo?", ["antes de que, sin que, a menos que", "porque, como, pues",
                                                          "mientras, cuando, si", "aunque, luego, así que"], 0,
   "antes de que, sin que, a menos que, con tal de que, para que verlangen stets den Subjuntivo.")
cloze("Ergänze: Voy a salir antes de que ___ (llover). Ben se fue sin que nadie lo ___ (ver).",
      [["llueva"], ["viera", "viese"]],
      "antes de que + Subjuntivo. Im zweiten Satz steht der Hauptsatz in der Vergangenheit (se fue), darum folgt der imperfecto: viera.", strict=True)
mc("Welche Aussage über „cuando“ ist richtig?",
   ["Bei Zukünftigem steht cuando + presente de subjuntivo (Cuando llegues, llámame).", "cuando verlangt nie den Subjuntivo.",
    "cuando steht immer mit Subjuntivo.", "cuando steht nur mit dem condicional."], 0,
   "Zukünftige Handlung → Subjuntivo: Cuando termine, te llamo. Gewohnheit oder Vergangenheit → Indikativ: Cuando llego, saludo.")
cloze("Ergänze: Cuando ___ (terminar, yo) el trabajo, iré al cine. Cuando ___ (terminar, yo) el trabajo, siempre voy al cine.",
      [["termine"], ["termino"]],
      "Zukünftig und noch nicht eingetreten → Subjuntivo; regelmäßig → Indikativ.", strict=True)
mc("Welcher Satz drückt aus, dass der Sprecher die Information für wahr hält?", ["Aunque llueve, salgo a correr.",
                                                                              "Aunque llueva, saldré a correr.",
                                                                              "Aunque lloviera, salgo a correr.",
                                                                              "Aunque lloviese, salgo a correr."], 0,
   "aunque + Indikativ: Es regnet wirklich. aunque + Subjuntivo: Es ist nur möglich oder egal, ob es regnet.")
tf("„Aunque sea caro, lo compraré“ bedeutet: Es ist sicher teuer, trotzdem kaufe ich es.", False,
   "Falsch. Mit Subjuntivo ist unklar oder egal, ob es teuer ist („selbst wenn es teuer sein sollte“). Sicher wäre: Aunque es caro, lo compraré.")
multi("Welche Sätze stehen korrekt im Subjuntivo?", ["Dudo que Lea llegue hoy.", "Es posible que lleguemos tarde.",
                                                  "Es cierto que llegue hoy.", "Me alegro de que vengas.", "Creo que venga hoy."],
      [0, 1, 3],
      "Zweifel (dudar que), Möglichkeit (es posible que) und Gefühle (alegrarse de que) → Subjuntivo. es cierto que und creo que → Indikativ.")
mc("Wie bildet man den irrealen Bedingungssatz der Vergangenheit („Wenn ich gelernt hätte, hätte ich bestanden“)?",
   ["Si hubiera estudiado, habría aprobado.", "Si estudiara, aprobaría.", "Si había estudiado, aprobé.", "Si estudié, habría aprobado."], 0,
   "si + pluscuamperfecto de subjuntivo (hubiera + Partizip), Hauptsatz: condicional compuesto (habría + Partizip).")
cloze("Ergänze: Si ___ (llegar, nosotros) antes, ___ (poder) ver el principio de la película.",
      [["hubiéramos llegado", "hubiésemos llegado"], ["habríamos podido"]],
      "Vergangenes, nicht eingetretenes Szenario: hubiéramos llegado, habríamos podido.", strict=True)
es("Ergänze das Hilfsverb: Si ___ sabido que venías, habría cocinado.", ["hubiera", "hubiese"],
   "Pluscuamperfecto de subjuntivo: hubiera/hubiese + Partizip. Der si-Satz steht nie im condicional.", strict=True)
mc("Welche Zeitform steht im Hauptsatz von „Si hubiera tenido dinero, ___ un coche.“", ["habría comprado", "compraría",
                                                                                      "compraré", "hubiera comprado"], 0,
   "Irreal in der Vergangenheit: habría comprado (condicional compuesto). In der Umgangssprache hört man auch hubiera comprado.")
match("Ordne die Beispiele dem Bedingungstyp zu.",
      [["Si tengo tiempo, voy.", "real (möglich)"], ["Si tuviera tiempo, iría.", "irreal in der Gegenwart"],
       ["Si hubiera tenido tiempo, habría ido.", "irreal in der Vergangenheit"], ["Si tienes sed, bebe agua.", "Aufforderung bei realer Bedingung"]],
      "Typ 1: si + Indikativ. Typ 2: si + imperfecto de subjuntivo + condicional. Typ 3: si + pluscuamperfecto de subjuntivo + condicional compuesto.")
order("Ordne die Sätze zu einem Satzgefüge.", ["Si tuviera más tiempo libre,", "me apuntaría", "a un curso de fotografía",
                                              "y lo haría con mis amigos."],
      "Der si-Satz steht zuerst, danach der Hauptsatz im condicional.")
es("Übersetze: Wenn ich du wäre, würde ich ihr die Wahrheit sagen.", ["Si yo fuera tú, le diría la verdad.", "Si fuera tú, le diría la verdad.",
                                                                      "Si yo fuese tú, le diría la verdad.", "Si fuese tú, le diría la verdad.",
                                                                      "Yo que tú, le diría la verdad.", "Si estuviera en tu lugar, le diría la verdad.",
                                                                      "Si yo estuviera en tu lugar, le diría la verdad."],
   "Irreale Bedingung → si + imperfecto de subjuntivo (fuera), Hauptsatz im condicional (diría). Beachte: le diría la verdad.", strict=True)
es("Übersetze: Ich wünschte, ich könnte fliegen.", ["Ojalá pudiera volar.", "Ojalá pudiese volar.", "Ojalá yo pudiera volar.", "Ojalá yo pudiese volar."],
   "Ojalá + imperfecto de subjuntivo drückt einen kaum erfüllbaren Wunsch aus.", strict=True)
tf("Der imperfecto de subjuntivo von „ir“ und „ser“ ist identisch (fuera, fueras …).", True,
   "Richtig. Beide Verben haben im indefinido dieselbe Form (fueron), deshalb auch im subjuntivo: fuera.")
free("Schreibe 5–6 Sätze: Was würdest du tun, wenn du ein Jahr lang in einem spanischsprachigen Land leben könntest? Benutze "
     "mindestens drei irreale Bedingungssätze (si + imperfecto de subjuntivo + condicional) und einmal „Ojalá + imperfecto de subjuntivo“.",
     "Si pudiera vivir un año en Argentina, estudiaría en una escuela de allí. Si viviera con una familia, hablaría español todos los días. "
     "Si tuviera tiempo libre, viajaría por la Patagonia con mis amigos. Si fuera posible, trabajaría también en un café. "
     "Ojalá pudiera hacerlo algún día.",
     ["mindestens drei Bedingungssätze mit si + imperfecto de subjuntivo", "condicional im Hauptsatz", "Ojalá + imperfecto verwendet",
      "Formen richtig geschrieben (Akzente)"])


topic("q_tiempos")
mc("Welche Zeit verwendest du für eine abgeschlossene Handlung zu einem genannten Zeitpunkt („Gestern ging ich ins Kino“)?",
   ["pretérito indefinido", "pretérito imperfecto", "presente", "futuro simple"], 0,
   "Der indefinido erzählt abgeschlossene Handlungen: Ayer fui al cine.")
mc("Welche Zeit beschreibt Gewohnheiten und Zustände in der Vergangenheit („Früher spielte ich jeden Tag Fußball“)?",
   ["pretérito imperfecto", "pretérito indefinido", "pretérito perfecto", "condicional"], 0,
   "Der imperfecto beschreibt Gewohnheiten, Zustände und Hintergrund: De pequeño jugaba al fútbol todos los días.")
mc("Welche Zeit steht bei Handlungen, deren Ergebnis noch zum Heute gehört („Dieses Jahr habe ich viel gelernt“)?",
   ["pretérito perfecto", "pretérito indefinido", "pretérito imperfecto", "pluscuamperfecto"], 0,
   "Das perfecto (he + Partizip) steht bei Zeitangaben, die noch nicht abgeschlossen sind: hoy, esta semana, este año, ya, todavía no.")
mc("Welche Zeit drückt Vorzeitigkeit in der Vergangenheit aus („Als ich ankam, war der Zug schon abgefahren“)?",
   ["pluscuamperfecto", "indefinido", "perfecto", "imperfecto"], 0,
   "Cuando llegué, el tren ya había salido: Zuerst fuhr der Zug (pluscuamperfecto), danach kam ich an (indefinido).")
match("Ordne die Signalwörter der passenden Zeit zu.",
      [["ayer, anoche, el año pasado", "indefinido"], ["siempre, a menudo, de pequeño", "imperfecto"],
       ["hoy, esta semana, todavía no", "perfecto"], ["ya, antes de, hasta entonces", "pluscuamperfecto"]],
      "Signalwörter helfen, aber entscheidend ist, ob die Handlung abgeschlossen, andauernd, mit Gegenwartsbezug oder vorzeitig ist.")
cloze("Setze die richtige Zeit ein: Ayer ___ (ir, yo) al mercado y ___ (comprar) fruta.", [["fui"], ["compré"]],
      "ayer verlangt den indefinido: fui, compré.", strict=True)
cloze("Setze die richtige Zeit ein: Esta mañana ___ (desayunar, yo) pan con queso. Hoy ___ (llegar, yo) tarde.",
      [["he desayunado"], ["he llegado"]],
      "esta mañana und hoy gehören noch zum aktuellen Tag: perfecto.", strict=True)
cloze("Setze die richtige Zeit ein: Cuando era niña, ___ (vivir, yo) en un pueblo y ___ (jugar) en la calle con mis primos.",
      [["vivía"], ["jugaba"]],
      "Beschreibung der Kindheit, wiederholte Handlungen: imperfecto.", strict=True)
cloze("Setze die richtige Zeit ein: Cuando Lea ___ (llegar) a la estación, el tren ya ___ (salir).",
      [["llegó"], ["había salido"]],
      "llegó = Ereignis (indefinido); había salido = vorzeitig (pluscuamperfecto).", strict=True)
mc("Welcher Satz ist richtig? „Mientras yo ___ la cena, Ben ___ al teléfono.“",
   ["preparaba / hablaba", "preparé / habló", "preparaba / habló", "preparé / hablaba"], 0,
   "Zwei gleichzeitig andauernde Handlungen mit mientras stehen im imperfecto.")
mc("Welcher Satz beschreibt eine Handlung, die eine andere unterbricht?",
   ["Estaba leyendo cuando sonó el teléfono.", "Leí cuando sonaba el teléfono.", "Estuve leyendo cuando sonaba el teléfono.",
    "Había leído cuando sonó el teléfono (gleichzeitig)."], 0,
   "Hintergrund (andauernd) im imperfecto, unterbrechendes Ereignis im indefinido.")
cloze("Hintergrund und Ereignis: Mientras ___ (cruzar, nosotros) la calle, un coche ___ (frenar) de repente.",
      [["cruzábamos"], ["frenó"]],
      "Andauernde Handlung (cruzábamos) und plötzliches Ereignis (frenó).", strict=True)
mc("Welcher Satz ist richtig, wenn von der Uhrzeit in der Vergangenheit erzählt wird?",
   ["Eran las ocho cuando llegué.", "Fueron las ocho cuando llegué.", "Han sido las ocho cuando llegué.", "Habían sido las ocho cuando llegué."], 0,
   "Uhrzeit und Alter in der Vergangenheit stehen im imperfecto: Eran las ocho. Tenía diez años.")
tf("Bei „Tenía diez años cuando me mudé a Jena“ ist „tenía“ richtig, weil das Alter als Zustand beschrieben wird.", True,
   "Richtig. Alter, Wetter, Uhrzeit und Gefühle im Hintergrund stehen im imperfecto.")
mc("Welcher Unterschied besteht zwischen „Conocí a Mia en 2020“ und „Conocía a Mia“?",
   ["Das erste: Wir lernten uns kennen; das zweite: Ich kannte sie bereits.", "Kein Unterschied.",
    "Das erste ist Gegenwart.", "Das zweite ist höflicher."], 0,
   "Einige Verben ändern ihre Bedeutung: conocer, saber, querer, poder – im indefinido wird oft der Beginn oder das Ergebnis ausgedrückt.")
match("Ordne die Bedeutungen zu.",
      [["Supe la verdad.", "Ich erfuhr die Wahrheit."], ["Sabía la verdad.", "Ich kannte die Wahrheit."],
       ["No quise ir.", "Ich weigerte mich zu gehen."], ["No quería ir.", "Ich wollte nicht gehen."],
       ["Pude abrir la puerta.", "Es gelang mir, die Tür zu öffnen."]],
      "Im indefinido betonen saber, querer und poder oft einen einzelnen Moment oder ein Ergebnis; im imperfecto den Zustand.")
cloze("Bilde den indefinido: ir – yo ___, ser – ella ___, hacer – nosotros ___.",
      [["fui"], ["fue"], ["hicimos"]],
      "ir und ser sind im indefinido gleich: fui, fuiste, fue, fuimos, fuisteis, fueron. hacer: hice, hiciste, hizo, hicimos …", strict=True)
es("Bilde den indefinido: tú (tener)", ["tuviste"], "tener: tuve, tuviste, tuvo, tuvimos, tuvisteis, tuvieron.", strict=True)
es("Bilde den indefinido: ellos (decir)", ["dijeron"], "decir: dije, dijiste, dijo, dijimos, dijisteis, dijeron (ohne i in -eron).", strict=True)
es("Bilde den indefinido: él (pedir)", ["pidió"], "pedir (e → i in der 3. Person): pidió, pidieron.", strict=True)
es("Bilde den indefinido: ella (dormir)", ["durmió"], "dormir (o → u in der 3. Person): durmió, durmieron.", strict=True)
es("Bilde den indefinido: yo (leer)", ["leí"], "leer: leí, leíste, leyó, leímos, leísteis, leyeron.", strict=True)
es("Bilde das imperfecto: nosotros (ir)", ["íbamos"], "Nur drei Verben sind im imperfecto unregelmäßig: ir (iba), ser (era), ver (veía).", strict=True)
es("Bilde das imperfecto: yo (ser)", ["era"], "ser: era, eras, era, éramos, erais, eran.", strict=True)
es("Bilde das imperfecto: ellos (ver)", ["veían"], "ver: veía, veías, veía, veíamos, veíais, veían.", strict=True)
es("Bilde das perfecto: yo (hacer)", ["he hecho"], "hacer hat das unregelmäßige Partizip hecho.", strict=True)
match("Ordne die unregelmäßigen Partizipien zu.", [["abrir", "abierto"], ["escribir", "escrito"], ["ver", "visto"], ["poner", "puesto"],
                                                  ["volver", "vuelto"]],
      "Unregelmäßig sind auch: decir – dicho, hacer – hecho, romper – roto, morir – muerto, descubrir – descubierto.")
cloze("Bilde das pluscuamperfecto: Cuando llegamos, Jonas ya ___ (irse). Antes de la fiesta, yo no ___ (ver) a Mia.",
      [["se había ido"], ["había visto"]],
      "había + Partizip. Beim reflexiven Verb steht das Pronomen davor: se había ido.", strict=True)
mc("Welche Aussage über das perfecto in Spanien und Lateinamerika stimmt?",
   ["In Spanien sagt man häufiger „He comido“, in Lateinamerika oft „Comí“.", "Das perfecto gibt es nur in Lateinamerika.",
    "In Spanien sagt man nie „He comido“.", "In Lateinamerika gibt es keinen indefinido."], 0,
   "Regional ist die Verwendung unterschiedlich: In weiten Teilen Lateinamerikas benutzt man auch für heutige Ereignisse häufig den indefinido.")
mc("Welche Zeit passt: „Hasta aquel día nunca ___ (yo, volar).“", ["había volado", "volé", "he volado", "volaba"], 0,
   "hasta aquel día + nunca beschreibt die Vorzeitigkeit zu einem Zeitpunkt in der Vergangenheit: pluscuamperfecto.")
mc("Welche Konstruktion drückt aus, dass man gerade etwas getan hat („Ich habe gerade gegessen“)?",
   ["Acabo de comer.", "Acabé de comer (heute).", "Voy a comer.", "Acaba comer."], 0,
   "acabar de + Infinitiv = gerade etwas getan haben. Acabo de comer = Ich habe gerade gegessen.")
es("Übersetze: Ich habe gerade meine Mutter angerufen.", ["Acabo de llamar a mi madre.", "Acabo de llamar a mi mamá."],
   "acabar de + Infinitiv. Vor Personenobjekten steht „a“: llamar a mi madre.", strict=True)
mc("Welche Konstruktion drückt aus, dass etwas „schon lange“ andauert („Ich lerne seit zwei Jahren Spanisch“)?",
   ["Llevo dos años estudiando español.", "Estudio dos años español.", "Estudié dos años español.", "He estudiado desde dos años español."], 0,
   "llevar + Zeitraum + Gerundio oder desde hace + Zeitraum: Estudio español desde hace dos años.")
es("Übersetze: Ich wohne seit drei Jahren in Erfurt.", ["Vivo en Erfurt desde hace tres años.", "Llevo tres años viviendo en Erfurt.",
                                                        "Hace tres años que vivo en Erfurt.", "Llevo viviendo en Erfurt tres años.",
                                                        "Llevo tres años en Erfurt."],
   "Dauer bis heute: Präsens + desde hace + Zeitraum (oder hace + Zeitraum + que + Präsens).", strict=True)
cloze("Ergänze „hace“, „desde“ oder „durante“: Viví en Sevilla ___ cinco años. Estudio inglés ___ 2018. Llegó ___ dos horas.",
      [["durante"], ["desde"], ["hace"]],
      "durante = Zeitspanne; desde = Beginn bis heute; hace = vor (zeitlicher Abstand).", strict=True)
mc("Welcher Satz erzählt eine Geschichte im Vordergrund richtig?",
   ["De repente, Lea abrió la puerta y vio una luz.", "De repente, Lea abría la puerta y veía una luz.",
    "De repente, Lea había abierto la puerta y vio una luz.", "De repente, Lea abre la puerta y veía una luz."], 0,
   "De repente führt ein Ereignis ein: indefinido (abrió, vio).")
order("Ordne den Erzählabschnitt.", ["Era una noche fría y llovía mucho.", "Mia caminaba sola por la calle.",
                                     "De repente oyó un ruido detrás de ella.", "Se dio la vuelta, pero no vio a nadie.",
                                     "Entonces empezó a correr."],
      "Erzählung: Hintergrund im imperfecto, Ereignisse im indefinido.")
cloze("Erzähle: Aquella tarde ___ (hacer) sol, los niños ___ (jugar) en el parque, cuando de pronto ___ (empezar) a llover.",
      [["hacía"], ["jugaban"], ["empezó"]], "Hintergrund: hacía, jugaban. Ereignis: empezó.", strict=True)
mc("Welcher Satz ist stilistisch richtig für „Ich war müde und ging früh ins Bett“?",
   ["Estaba cansado y me acosté temprano.", "Estuve cansado y me acostaba temprano.", "Estaba cansado y me acostaba temprano (einmal).",
    "Había estado cansado y me acosté temprano."], 0,
   "Zustand (estaba cansado) im imperfecto, abgeschlossene Handlung (me acosté) im indefinido.")
tf("In „Ayer estuve en casa todo el día“ ist der indefinido richtig, obwohl die Handlung lange dauerte, weil sie abgeschlossen ist.", True,
   "Richtig. Der indefinido drückt Abgeschlossenheit aus, nicht Kürze. Mit todo el día und anderen genauen Begrenzungen steht er oft.")
mc("Welcher Satz ist richtig?", ["De niño, siempre comía mucha fruta.", "De niño, siempre comí mucha fruta.",
                                 "De niño, siempre he comido mucha fruta.", "De niño, siempre había comido mucha fruta."], 0,
   "siempre in der Vergangenheit als Gewohnheit → imperfecto.")
multi("Welche Sätze benutzen den imperfecto richtig?", ["Cuando era joven, vivía en Chile.", "Ayer comía paella.", "Los sábados íbamos al mercado.",
                                                      "De repente llegaba un coche."], [0, 2],
      "Gewohnheiten und Zustände → imperfecto. Ayer und de repente verlangen indefinido (comí, llegó).")
es("Übersetze: Als Kind las ich jeden Abend ein Buch.", ["De niño leía un libro cada noche.", "De niña leía un libro cada noche.",
                                                          "Cuando era niño leía un libro cada noche.", "Cuando era niña leía un libro cada noche.",
                                                          "De pequeño leía un libro cada noche.", "De pequeña leía un libro cada noche.",
                                                          "De niño leía un libro todas las noches.", "De niña leía un libro todas las noches.",
                                                          "Cuando era pequeño leía un libro cada noche.", "Cuando era pequeña leía un libro cada noche.",
                                                          "De niño leía un libro todas las tardes."],
   "Wiederholte Handlung in der Kindheit: imperfecto (leía).", strict=True)
es("Übersetze: Gestern habe ich einen interessanten Film gesehen.", ["Ayer vi una película interesante.", "Ayer vi una peli interesante.",
                                                                     "Ayer he visto una película interesante."],
   "ayer → indefinido: vi (ver). Im Standard-Spanisch Spaniens ist he visto bei ayer nicht üblich.", strict=True)
es("Übersetze: Er sagte, dass er schon gegessen hatte.", ["Dijo que ya había comido.", "Él dijo que ya había comido."],
   "Indirekte Rede in der Vergangenheit: Vorzeitigkeit → pluscuamperfecto (había comido).", strict=True)
cloze("Indirekte Rede: „Tengo hambre.“ → Ben dijo que ___ hambre. „Iré mañana.“ → Lea dijo que ___ al día siguiente.",
      [["tenía"], ["iría"]],
      "Bei der indirekten Rede in der Vergangenheit rutscht das Präsens ins imperfecto, das futuro ins condicional.", strict=True)
mc("Welche Zeit steht in der indirekten Rede für „He terminado“ (Direkte Rede)?", ["había terminado", "terminé", "terminaba", "termino"], 0,
   "perfecto und indefinido → pluscuamperfecto in der indirekten Rede der Vergangenheit.")
tf("In „Me dijo que vendría“ steht „vendría“ für ein Futur aus der Sicht der Vergangenheit.", True,
   "Richtig: Aus „Vendré“ wird in der indirekten Rede „dijo que vendría“.")
mc("Welche Version ist richtig? Direkte Rede: „Estoy cansado“, dijo Jonas.",
   ["Jonas dijo que estaba cansado.", "Jonas dijo que está cansado (immer).", "Jonas dijo que estuvo cansado (Zustand).", "Jonas dijo que estará cansado."], 0,
   "Bei Verben des Sagens in der Vergangenheit wird die Zeit zurückgesetzt: Präsens → imperfecto.")
free("Schreibe 6–8 Sätze über einen besonderen Tag in deiner Kindheit oder Jugend. Verwende imperfecto für Hintergrund und Gewohnheiten, "
     "indefinido für Ereignisse und mindestens einmal das pluscuamperfecto.",
     "Cuando tenía diez años, mi familia y yo fuimos al mar por primera vez. Hacía sol y el agua estaba fría. Mis padres no habían "
     "viajado mucho antes, por eso estaban muy contentos. Yo jugaba en la arena, cuando de repente vi una gran ola. Corrí hacia mi padre "
     "y él me abrazó. Aquel día aprendí a nadar. Nunca lo olvidaré.",
     ["imperfecto für Hintergrund/Gewohnheiten", "indefinido für Ereignisse", "pluscuamperfecto mindestens einmal", "Zeitwechsel sinnvoll"])


topic("q_pronombres")
mc("Welches Pronomen ersetzt „el libro“ als direktes Objekt?", ["lo", "le", "la", "les"], 0,
   "Direktes Objekt männlich Singular: lo. Weiblich: la; Plural: los, las.")
mc("Welches Pronomen ersetzt „a mi hermana“ als indirektes Objekt?", ["le", "la", "lo", "se"], 0,
   "Indirektes Objekt (wem?) Singular: le; Plural: les. Es gibt keine Geschlechtsunterscheidung.")
es("Ersetze das direkte Objekt: Leo la novela. → ___ leo.", ["La"],
   "novela ist weiblich: La leo. Das Pronomen steht vor dem konjugierten Verb.", "Direktes Objekt, weiblich Singular.", strict=True)
es("Ersetze das direkte Objekt: Compramos los billetes. → ___ compramos.", ["Los"], "billetes ist männlich Plural: Los compramos.", strict=True)
es("Ersetze das indirekte Objekt: Doy el regalo a Jonas. → ___ doy el regalo.", ["Le"], "indirektes Objekt Singular: Le doy el regalo.", strict=True)
es("Ersetze beide Objekte: Doy el regalo a Jonas. → ___ ___ doy.", ["Se lo"],
   "Vor lo, la, los, las wird le/les zu se: Se lo doy. Die Reihenfolge ist immer indirekt vor direkt.", strict=True)
mc("Warum heißt es „Se lo doy“ und nicht „Le lo doy“?", ["Zwei Pronomen der 3. Person mit l- dürfen nicht aufeinander folgen.",
                                                        "Weil „le“ nur im Plural steht.", "Weil lo immer vor le steht.",
                                                        "Weil es im Spanischen kein „le“ gibt."], 0,
   "Le lo / le la / les lo … sind unzulässig. Stattdessen steht se: Se lo explico.")
mc("Welcher Satz ist richtig?", ["Me lo explicó.", "Lo me explicó.", "Me le explicó.", "Lo explicó me."], 0,
   "Reihenfolge: indirektes Objekt vor direktem Objekt (Me lo explicó). Merkhilfe: „I-D“ – indirecto vor directo.")
es("Ersetze beide Objekte: Mia da la llave a nosotros. → Mia ___ ___ da.", ["nos la"],
   "indirektes Objekt (nos), dann direktes Objekt (la): Mia nos la da.", strict=True)
mc("Welcher Satz ist richtig? (Ich will es ihr geben.)", ["Quiero dárselo.", "Quiero dar lo se.", "Quiero se darlo.", "Quiero darse lo."], 0,
   "Beim Infinitiv hängt man die Pronomen an (dárselo, mit Akzent) oder stellt sie vor das konjugierte Verb (Se lo quiero dar).")
es("Hänge die Pronomen an: Voy a decir la verdad a ellos. → Voy a ___.", ["decírsela"],
   "Die Pronomen werden an den Infinitiv gehängt: decírsela (se la). Der Akzent bleibt auf der betonten Silbe.", strict=True)
es("Wo steht das Pronomen beim Gerundio? Estoy leyendo la carta. → Estoy ___.", ["leyéndola", "leyendola"],
   "Beim Gerundio kann man das Pronomen anhängen (leyéndola, mit Akzent) oder vorstellen (La estoy leyendo).", strict=True)
mc("Welcher Satz ist richtig (Gerundio)?", ["Lo estoy haciendo. / Estoy haciéndolo.", "Estoy lo haciendo.", "Lo haciendo estoy.", "Estoy haciendo lo."], 0,
   "Die Pronomen stehen entweder vor der Verbgruppe oder hängen am Gerundio (mit Akzent).")
match("Ordne den Imperativ mit Pronomen zu.",
      [["Gib es mir!", "¡Dámelo!"], ["Sag es ihm!", "¡Díselo!"], ["Schreib es ihr nicht!", "¡No se lo escribas!"],
       ["Setz dich!", "¡Siéntate!"], ["Lies es!", "¡Léelo!"]],
      "Beim bejahten Imperativ hängt man Pronomen an, beim verneinten stehen sie davor: ¡Dímelo! – ¡No me lo digas!")
mc("Welcher Imperativ ist richtig (verneint)?", ["¡No me lo digas!", "¡No dímelo!", "¡No dímelo digas!", "¡No lo me digas!"], 0,
   "Verneinter Imperativ: Pronomen davor, Verb im Subjuntivo: No me lo digas.")
mc("Welche Pronomenform steht nach einer Präposition (außer con, entre, según)?", ["mí, ti, él …", "me, te, lo …", "yo, tú, él …", "le, les"], 0,
   "Nach Präpositionen: para mí, a ti, de él. Ausnahmen: conmigo, contigo, consigo; entre tú y yo; según yo.")
cloze("Ergänze: Este regalo es para ___ (ich). ¿Quieres venir con ___ (ich)? Voy contigo, no voy sin ___ (du).",
      [["mí"], ["conmigo"], ["ti"]],
      "para mí, conmigo (kein „con mí“), sin ti.", strict=True)
tf("Im Satz „A mí me gusta el cine“ ist „a mí“ nur eine Betonung, nicht obligatorisch.", True,
   "Richtig. me gusta genügt; a mí hebt die Person hervor oder grenzt ab: A mí me gusta, a ti no.")
mc("Welcher Satz ist richtig? „Les dije a mis amigos …“", ["Les dije a mis amigos la verdad.", "Lo dije a mis amigos la verdad.",
                                                         "Los dije a mis amigos la verdad.", "Dije les a mis amigos la verdad."], 0,
   "Das indirekte Objekt wird im Spanischen häufig verdoppelt: Les dije a mis amigos …")
cloze("Ergänze die Pronomen: ¿Has visto a Ana? – Sí, ___ he visto esta mañana. ¿Le has dado el libro a Ana? – Sí, ___ he dado.",
      [["la"], ["se lo"]],
      "Personen als direktes Objekt: la (a Ana). Für Buch + Ana: se lo.", strict=True)
mc("Welches Pronomen steht bei „conocer a alguien“, „invitar a alguien“?", ["Direktes Objekt: lo/la", "Indirektes Objekt: le", "Reflexiv: se", "Kein Pronomen"], 0,
   "conocer und invitar haben ein direktes Objekt: La conozco, Lo invito. Bei „wem?“-Verben wie escribir, decir steht dagegen le.")
mc("Welches Verb steht mit indirektem Objekt (le/les)?", ["gustar", "ver", "conocer", "invitar"], 0,
   "gustar, doler, encantar, parecer, interesar: Le gusta el chocolate. Ver, conocer und invitar haben ein direktes Objekt.")
cloze("Ergänze „lo, la, le, les“: A Ben ___ duele la cabeza. A Mia y Lea ___ encantan los gatos. ___ veo todos los días (a Ben).",
      [["le"], ["les"], ["Lo"]],
      "doler und encantar: indirektes Objekt. ver a alguien: direktes Objekt (lo).", strict=True)
mc("Welche Relativpronomen passen? „El chico ___ vive al lado es mi amigo.“", ["que", "quien", "cuyo", "donde"], 0,
   "que ist das häufigste Relativpronomen für Personen und Sachen: El chico que vive al lado …")
mc("Wann steht „quien“?", ["Nach Präposition oder in nicht-einschränkenden Nebensätzen bei Personen.", "Nur für Sachen.", "Nie nach Präposition.",
                           "Nur bei Fragen ohne Verb."], 0,
   "El chico con quien hablé … ; Mi hermano, quien vive en Madrid, … Bei Personen nach Präposition steht quien (oder el que).")
cloze("Ergänze das Relativpronomen: La ciudad ___ nací se llama Jena. El profesor con ___ hablé es muy amable.",
      [["donde", "en la que", "en que"], ["quien", "el que"]],
      "donde (Ort) oder en la que; Person nach Präposition: con quien / con el que.", strict=True)
mc("Welcher Satz ist richtig? „La película, ___ título no recuerdo, trata de la Guerra Civil.“", ["cuyo", "cuya", "que su", "de la que su"], 0,
   "cuyo richtet sich nach dem folgenden Nomen (título → männlich Singular): cuyo.")
cloze("Setze das richtige „cuyo“ ein: Conozco a una escritora ___ libros son famosos. Es un pueblo ___ iglesia es muy antigua.",
      [["cuyos"], ["cuya"]],
      "cuyo/cuya/cuyos/cuyas stimmen mit dem Besitztum überein, nicht mit dem Besitzer.", strict=True)
mc("Was bedeutet „lo que“ in „Lo que me gusta es el mar“?", ["das, was", "den, der", "wie", "damit"], 0,
   "lo que = „das, was“ (bezieht sich auf eine Aussage oder unbestimmte Sache).")
es("Übersetze: Alles, was er sagt, ist wahr.", ["Todo lo que dice es verdad.", "Todo lo que él dice es verdad.", "Todo lo que dice es cierto.",
                                                "Todo lo que él dice es cierto."],
   "todo lo que = alles, was.", strict=True)
tf("In „El libro que leo es interesante“ darf man „que“ weglassen.", False,
   "Falsch. Im Spanischen ist das Relativpronomen nie weglassbar (anders als im Englischen).")
multi("Welche Konnektoren drücken einen Gegensatz aus?", ["sin embargo", "no obstante", "por lo tanto", "en cambio", "además"], [0, 1, 3],
      "sin embargo, no obstante, en cambio = Gegensatz. por lo tanto = Folge, además = Ergänzung.")
match("Ordne die Konnektoren ihrer Funktion zu.",
      [["por consiguiente", "Folge"], ["a pesar de", "Einräumung"], ["en primer lugar", "Aufzählung"], ["es decir", "Erklärung"],
       ["por un lado … por otro lado", "Gegenüberstellung"]],
      "Konnektoren machen Texte kohärent: Sie sind für Argumentation und Erörterung wichtig.")
cloze("Ergänze mit „aunque, porque, por eso, mientras que“: Estudio español ___ me gusta. Mi hermano vive en Berlín ___ yo vivo en Jena. Estoy cansado, ___ me voy a dormir.",
      [["porque"], ["mientras que"], ["por eso"]],
      "porque = Grund; mientras que = Gegensatz; por eso = Folge.", strict=True)
mc("Welcher Konnektor leitet eine Einräumung ein?", ["a pesar de que", "puesto que", "así que", "dado que"], 0,
   "a pesar de que (obwohl) + Indikativ oder Subjuntivo. puesto que, dado que = weil; así que = also.")
mc("Welche Konstruktion steht nach „a pesar de“?", ["Nomen oder Infinitiv: a pesar de la lluvia", "Subjuntivo ohne que", "Konjunktiv-Futur", "nur Gerundio"], 0,
   "a pesar de + Nomen/Infinitiv; a pesar de que + Verb im Nebensatz.")
es("Übersetze: Obwohl es regnete, gingen wir spazieren.", ["Aunque llovía, salimos a pasear.", "A pesar de que llovía, salimos a pasear.",
                                                           "Aunque llovía, fuimos a pasear.", "A pesar de que llovía, fuimos a pasear.",
                                                           "Aunque llovía, dimos un paseo.", "A pesar de que llovía, dimos un paseo.",
                                                           "Aunque estaba lloviendo, salimos a pasear."],
   "aunque + Indikativ = tatsächliche Tatsache. Hintergrund im imperfecto: llovía.", strict=True)
mc("Welcher Satz drückt einen Zweck aus?", ["Estudio para aprobar el examen.", "Estudio porque aprobar el examen.", "Estudio por aprobar el examen (Zweck).",
                                           "Estudio a aprobar el examen."], 0,
   "para + Infinitiv bei gleichem Subjekt; para que + Subjuntivo bei verschiedenen Subjekten.")
cloze("Ergänze „para“ oder „para que“: Vamos al mercado ___ comprar verdura. Lea explica la tarea ___ todos la entiendan.",
      [["para"], ["para que"]],
      "Gleiches Subjekt → para + Infinitiv. Verschiedene Subjekte → para que + Subjuntivo.", strict=True)
mc("Welche Präposition passt? „Pienso ___ mi futuro.“ (Ich denke an meine Zukunft)", ["en", "de", "a", "por"], 0,
   "pensar en = denken an; pensar de = halten von; pensar + Infinitiv = vorhaben.")
match("Verben mit festen Präpositionen: Ordne zu.", [["soñar con", "träumen von"], ["depender de", "abhängen von"], ["acordarse de", "sich erinnern an"],
                                                    ["participar en", "teilnehmen an"], ["preocuparse por", "sich Sorgen machen um"]],
      "Die Präposition muss man mit dem Verb lernen und sie entspricht oft nicht der deutschen.")
es("Übersetze: Ich träume davon, in Spanien zu studieren.", ["Sueño con estudiar en España.", "Yo sueño con estudiar en España."],
   "soñar con + Infinitiv.", strict=True)
cloze("Ergänze die Präposition: Me acuerdo ___ mi primer viaje. Depende ___ la situación. Participo ___ un proyecto.",
      [["de"], ["de"], ["en"]],
      "acordarse de, depender de, participar en.", strict=True)
tf("In „Se lo dije a Lea“ ist „se“ ein Reflexivpronomen.", False,
   "Falsch. se ersetzt hier le (zur Vermeidung von le lo). Es ist ein sogenanntes „Ersatz-se“.")
mc("Welche Bedeutung hat „se“ in „Se venden pisos“?", ["Passiv/unpersönlich (Pisos werden verkauft)", "Reflexiv", "indirektes Objekt", "Besitz"], 0,
   "Das passivische se: Das Verb richtet sich nach dem Nomen: Se vende un piso, se venden pisos.")
es("Übersetze: Man spricht hier Spanisch.", ["Aquí se habla español.", "Se habla español aquí."], "Passiv-se: se habla.", strict=True)
mc("Wie sagt man „Man muss pünktlich sein“ unpersönlich?", ["Hay que ser puntual.", "Se hay que ser puntual.", "Tiene que ser puntual uno.", "Es que puntual."], 0,
   "Hay que + Infinitiv drückt eine allgemeine Notwendigkeit aus. Persönlich: tener que + Infinitiv.")
free("Argumentiere in 6–8 Sätzen mit Konnektoren (z. B. en primer lugar, sin embargo, por eso, a pesar de que): Sollten Schülerinnen und "
     "Schüler in der Oberstufe mehr Mitspracherecht bei der Unterrichtsgestaltung haben?",
     "En primer lugar, creo que los alumnos deberían participar más, porque conocen sus necesidades. Además, aprendemos mejor cuando "
     "nos interesan los temas. Sin embargo, los profesores tienen la experiencia para organizar los contenidos. Por eso, lo mejor sería "
     "decidir juntos. A pesar de que a veces hay opiniones muy distintas, un diálogo respetuoso siempre ayuda. En conclusión, la "
     "participación mejora el ambiente de clase.",
     ["klare Position", "mindestens vier Konnektoren", "Argumente begründet", "Schluss vorhanden"])


topic("q_historia")
mc("Welche Hochkultur lebte in Mexiko und hatte ihre Hauptstadt Tenochtitlan?", ["die Azteken", "die Inka", "die Maya", "die Olmeken"], 0,
   "Die Azteken (Mexica) gründeten Tenochtitlan auf einer Insel im Texcoco-See. Heute steht dort Mexiko-Stadt.")
mc("Welche Hochkultur hatte ihr Zentrum in Cusco in den Anden?", ["die Inka", "die Azteken", "die Maya", "die Tolteken"], 0,
   "Die Inka beherrschten im 15. Jahrhundert ein großes Reich in den Anden. Ihre Sprache ist Quechua; Machu Picchu gehört zu ihrem Erbe.")
mc("Wo lebten die Maya?", ["Yucatán, Guatemala und Belize", "in den Anden Perus", "auf den Kanaren", "in der Pampa Argentiniens"], 0,
   "Die Maya prägten die Region im Südosten Mexikos und Mittelamerikas, z. B. mit der Stadt Chichén Itzá.")
match("Ordne die Hochkulturen ihren Orten zu.", [["los aztecas", "Tenochtitlan"], ["los incas", "Cusco"], ["los mayas", "Chichén Itzá"],
                                                ["los romanos", "Mérida (Hispania)"], ["los árabes", "Córdoba (Al-Ándalus)"]],
      "Die Römer prägten Hispania, die Araber Al-Ándalus (ab 711). In Amerika entstanden vor der Ankunft der Europäer eigene Hochkulturen.")
mc("In welchem Jahr kam Christoph Kolumbus erstmals nach Amerika?", ["1492", "1453", "1519", "1588"], 0,
   "1492 segelte Kolumbus im Auftrag der Katholischen Könige nach Westen und erreichte die Karibik.")
mc("Welches Ereignis ereignete sich in Spanien ebenfalls 1492?", ["die Eroberung Granadas", "der Tod Francos", "die Unabhängigkeit Mexikos", "der Beginn des Bürgerkriegs"], 0,
   "Mit der Einnahme Granadas endete 1492 die Reconquista, die christliche Rückeroberung der Iberischen Halbinsel.")
tf("Die Reconquista begann 711 und endete 1492 mit der Einnahme Granadas.", False,
   "Falsch. 711 begann die arabische Eroberung. Die Reconquista begann nach dem Sieg bei Covadonga (um 722) und endete 1492.")
mc("Wer waren die „Reyes Católicos“?", ["Isabella I. von Kastilien und Ferdinand II. von Aragón", "Karl V. und Philipp II.", "Franco und Juan Carlos",
                                        "Alfons X. und Jakob I."], 0,
   "Die Katholischen Könige einten Kastilien und Aragón durch ihre Heirat (1469) und förderten die Reise von Kolumbus.")
cloze("Setze in den indefinido: Cristóbal Colón ___ (llegar) a América en 1492. Los españoles ___ (conquistar) el Imperio azteca entre 1519 y 1521.",
      [["llegó"], ["conquistaron"]],
      "Historische, abgeschlossene Ereignisse stehen im indefinido: llegó, conquistaron.", strict=True)
mc("Wer eroberte das Aztekenreich?", ["Hernán Cortés", "Francisco Pizarro", "Simón Bolívar", "Pedro de Valdivia"], 0,
   "Hernán Cortés landete 1519 in Mexiko; 1521 fiel Tenochtitlan. Pizarro eroberte ab 1532 das Inkareich.")
mc("Wer führte die Eroberung des Inkareichs an?", ["Francisco Pizarro", "Hernán Cortés", "José de San Martín", "Juan Ponce de León"], 0,
   "Pizarro nahm 1532 den Inkaherrscher Atahualpa gefangen.")
mc("Was war die „encomienda“?", ["ein koloniales System, in dem Kolonisten Indigene zur Arbeit heranzogen", "ein Handelsabkommen mit Portugal",
                                 "eine spanische Steuer auf Wein", "eine Universität in Mexiko"], 0,
   "Die encomienda gab Kolonisten das Recht auf Arbeit und Tribut der indigenen Bevölkerung; sie wurde heftig kritisiert.")
mc("Welcher Dominikaner verteidigte im 16. Jahrhundert die Rechte der Indigenen?", ["Bartolomé de las Casas", "Hernán Cortés", "Miguel de Cervantes", "Carlos V"], 0,
   "Las Casas beschrieb in der „Brevísima relación de la destrucción de las Indias“ (1552) die Gewalt gegen Indigene.")
mc("Was regelte der Vertrag von Tordesillas (1494)?", ["die Aufteilung der Einflusssphären zwischen Spanien und Portugal", "das Ende des Bürgerkriegs",
                                                      "den Beitritt zur EU", "die Gründung Madrids"], 0,
   "Spanien und Portugal teilten die neu entdeckten Gebiete entlang einer Linie. Deshalb spricht man in Brasilien Portugiesisch.")
tf("Brasilien spricht Portugiesisch, weil es in der Kolonialzeit zum portugiesischen Einflussbereich gehörte.", True,
   "Richtig. Fast alle anderen Länder Südamerikas haben Spanisch als Amtssprache.")
mc("Welches Werk von Cervantes gilt als Meilenstein der Weltliteratur?", ["Don Quijote de la Mancha", "Cien años de soledad", "La casa de Bernarda Alba",
                                                                       "El Lazarillo de Tormes"], 0,
   "Der erste Teil des „Don Quijote“ erschien 1605. Cervantes gehört zum Siglo de Oro, dem Goldenen Zeitalter der spanischen Kultur.")
mc("Was bezeichnet „Siglo de Oro“?", ["das Goldene Zeitalter von Literatur und Kunst im 16. und 17. Jahrhundert", "den Goldrausch in Kalifornien",
                                      "die Zeit nach Franco", "die Herrschaft der Mauren"], 0,
   "Im Siglo de Oro wirkten Cervantes, Lope de Vega, Velázquez und El Greco.")
mc("Wer war eine führende Gestalt der Unabhängigkeitskriege in Südamerika?", ["Simón Bolívar", "Pedro Sánchez", "Hernán Cortés", "Juan Carlos I"], 0,
   "Bolívar („El Libertador“) führte um 1810–1825 die Befreiung von Venezuela, Kolumbien, Ecuador, Peru und Bolivien an.")
mc("Welcher General befreite Argentinien, Chile und Peru?", ["José de San Martín", "Francisco Franco", "Hernán Cortés", "Diego Velázquez"], 0,
   "San Martín überquerte 1817 die Anden und trug zur Unabhängigkeit Argentiniens, Chiles und Perus bei.")
cloze("Ergänze: Mexiko ___ (independizarse) de España en 1821. Los países latinoamericanos ___ (conseguir) su independencia en el siglo XIX.",
      [["se independizó"], ["consiguieron"]],
      "independizarse ist reflexiv: se independizó. consiguieron: indefinido Plural.", strict=True)
order("Ordne die Ereignisse zeitlich.", ["711: Die Araber erobern große Teile der Iberischen Halbinsel.", "1492: Granada fällt, Kolumbus erreicht Amerika.",
                                        "1521: Die Spanier erobern Tenochtitlan.", "1605: Der erste Teil des „Don Quijote“ erscheint.",
                                        "1810: Die Unabhängigkeitskriege in Lateinamerika beginnen."],
      "Das Mittelalter (711), die Zeit der Entdeckungen (1492), Eroberungen (1521), das Goldene Zeitalter (1605) und die Befreiung der Kolonien (ab 1810).")
mc("Wann wurde die Zweite Spanische Republik ausgerufen?", ["1931", "1898", "1936", "1975"], 0,
   "Am 14. April 1931 dankte König Alfons XIII. praktisch ab; die Segunda República begann.")
mc("Wann begann der Spanische Bürgerkrieg?", ["1936", "1931", "1939", "1945"], 0,
   "Der Bürgerkrieg dauerte von 1936 bis 1939. Er begann mit einem Militärputsch gegen die Republik.")
mc("Wer regierte Spanien nach dem Bürgerkrieg bis 1975 als Diktator?", ["Francisco Franco", "Juan Carlos I.", "Felipe González", "Adolfo Suárez"], 0,
   "Francisco Franco war „Caudillo“ von 1939 bis zu seinem Tod 1975.")
mc("Welches Werk von Pablo Picasso erinnert an die Bombardierung einer baskischen Stadt im Jahr 1937?", ["Guernica", "Las Meninas", "La persistencia de la memoria",
                                                                                                         "El Grito"], 0,
   "Das Gemälde Guernica (1937) ist ein Symbol gegen den Krieg. Es hängt im Museo Reina Sofía in Madrid.")
tf("Der Maler von „Las Meninas“ (1656) ist Pablo Picasso.", False,
   "Falsch. Las Meninas stammt von Diego Velázquez. Picasso malte Guernica.")
mc("Was bedeutet „la Transición“?", ["der friedliche Übergang von der Diktatur zur Demokratie nach 1975", "der Wechsel von der Peseta zum Euro",
                                     "der Beitritt zur NATO", "die Wiedervereinigung Spaniens"], 0,
   "Nach Francos Tod führten König Juan Carlos I., Adolfo Suárez und viele politische Kräfte Spanien in die Demokratie.")
mc("Wann trat die spanische Verfassung in Kraft?", ["1978", "1975", "1986", "1992"], 0,
   "Die Verfassung von 1978 wurde in einem Referendum angenommen. Sie definiert Spanien als parlamentarische Monarchie.")
mc("Welche Staatsform hat Spanien heute?", ["parlamentarische Monarchie", "Präsidialrepublik", "absolute Monarchie", "Militärregierung"], 0,
   "Seit 2014 ist Felipe VI. König. Regierungschef ist der Ministerpräsident (presidente del Gobierno).")
mc("In welchem Jahr trat Spanien der Europäischen Gemeinschaft (heute EU) bei?", ["1986", "1975", "1978", "2002"], 0,
   "Spanien und Portugal traten am 1. Januar 1986 bei. 2002 wurde der Euro als Bargeld eingeführt.")
cloze("Setze in den indefinido: En 1975 ___ (morir) Franco, y Juan Carlos I ___ (convertirse) en rey. En 1978 los españoles ___ (aprobar) la Constitución.",
      [["murió"], ["se convirtió"], ["aprobaron"]],
      "Historische Ereignisse: murió, se convirtió, aprobaron.", strict=True)
cloze("Setze in den imperfecto: Durante la dictadura, no ___ (haber) libertad de prensa y muchas personas no ___ (poder) expresar sus ideas.",
      [["había"], ["podían"]],
      "Beschreibung eines länger andauernden Zustands → imperfecto: había, podían.", strict=True)
mc("Welches Ereignis fand 1981 in Spanien statt?", ["der Putschversuch vom 23. Februar („23-F“)", "der Beginn des Bürgerkriegs", "der Beitritt zur EU", "die Olympischen Spiele"], 0,
   "Beim 23-F stürmten Militärs das Parlament. König Juan Carlos stellte sich im Fernsehen gegen den Putsch, und die Demokratie blieb bestehen.")
mc("Welche Stadt war Gastgeber der Olympischen Spiele 1992 und der Weltausstellung in Sevilla im selben Jahr?", ["Barcelona", "Madrid", "Valencia", "Bilbao"], 0,
   "1992 war ein Jahr, das Spaniens Öffnung zeigte: Olympiade in Barcelona, Expo in Sevilla.")
mc("Welches Datum gilt als Beginn des Militärputsches in Chile?", ["11. September 1973", "6. Dezember 1978", "20. November 1975", "24. März 1976"], 0,
   "Am 11. September 1973 stürzte das Militär unter Augusto Pinochet die Regierung von Salvador Allende.")
mc("Wie nennt man die Gruppe von Müttern in Buenos Aires, die nach Verschwundenen suchten?", ["Madres de Plaza de Mayo", "Mujeres de Cibeles",
                                                                                              "Hijas de la Alhambra", "Abuelas de Sol"], 0,
   "Seit 1977 versammelten sich die „Madres“ jeden Donnerstag auf der Plaza de Mayo und forderten Informationen über ihre „desaparecidos“.")
mc("Von wann bis wann dauerte die letzte Militärdiktatur in Argentinien?", ["1976–1983", "1936–1939", "1939–1975", "1973–1990"], 0,
   "Ab 1976 herrschte eine Militärjunta; 1983 kehrte Argentinien zur Demokratie zurück.")
mc("Wie heißen Menschen, die unter Diktaturen spurlos verschwanden, auf Spanisch?", ["los desaparecidos", "los exiliados", "los emigrantes", "los refugiados"], 0,
   "desaparecidos = Verschwundene. exiliados = im Exil Lebende.")
match("Ordne die Begriffe ihrer Bedeutung zu.", [["la dictadura", "die Diktatur"], ["la democracia", "die Demokratie"], ["el golpe de Estado", "der Staatsstreich"],
                                                ["el exilio", "das Exil"], ["la constitución", "die Verfassung"]],
      "Diese Begriffe brauchst du, wenn du über politische Geschichte sprichst.")
es("Übersetze: Nach dem Tod Francos begann in Spanien die Demokratie.", ["Después de la muerte de Franco, empezó la democracia en España.",
                                                                      "Tras la muerte de Franco, empezó la democracia en España.",
                                                                      "Después de la muerte de Franco, comenzó la democracia en España.",
                                                                      "Tras la muerte de Franco, comenzó la democracia en España.",
                                                                      "Después de la muerte de Franco, la democracia empezó en España.",
                                                                      "Después de la muerte de Franco empezó la democracia en España.",
                                                                      "Tras la muerte de Franco empezó la democracia en España."],
   "Historische Ereignisse im indefinido: empezó oder comenzó.", strict=True)
es("Übersetze: Die Diktatur dauerte fast vierzig Jahre.", ["La dictadura duró casi cuarenta años."], "durar im indefinido: duró.", strict=True)
tf("Während der Franco-Zeit war Spanien eine Demokratie mit freien Wahlen.", False,
   "Falsch. Es gab keine freien Wahlen und keine Pressefreiheit. Erst nach 1975 entstand eine Demokratie; die ersten freien Wahlen fanden 1977 statt.")
short("In welchem Jahr fanden die ersten freien Wahlen nach Francos Tod statt?", ["1977"],
      "Am 15. Juni 1977 wurde gewählt. Ein Jahr später folgte die Verfassung von 1978.")
short("In welchem Jahr starb Franco?", ["1975"], "Franco starb am 20. November 1975.")
short("Wie viele Jahre dauerte der Spanische Bürgerkrieg?", ["3", "drei", "3 Jahre", "drei Jahre"], "Von 1936 bis 1939, also etwa drei Jahre.")
mc("Was war Al-Ándalus?", ["die muslimisch beherrschten Teile der Iberischen Halbinsel im Mittelalter", "ein Ort in Argentinien",
                           "ein spanischer König", "eine Universität in Salamanca"], 0,
   "Al-Ándalus bestand von 711 bis 1492. Córdoba und Granada waren bedeutende Zentren; viele spanische Wörter stammen aus dem Arabischen (z. B. azúcar, aceite).")
multi("Welche Wörter stammen aus dem Arabischen?", ["azúcar", "aceituna", "almohada", "casa", "mesa"], [0, 1, 2],
      "Viele Wörter mit al- oder az- stammen aus dem Arabischen: azúcar, aceituna, almohada. casa und mesa stammen aus dem Lateinischen.")
mc("Welche Aussage zur Bedeutung der spanischen Sprache ist richtig?", ["Spanisch ist in über 20 Ländern Amtssprache.", "Spanisch wird nur in Spanien gesprochen.",
                                                                       "Spanisch ist nur in Südamerika Amtssprache.", "Spanisch gibt es nicht in Afrika."], 0,
   "Spanisch ist in Spanien, Hispanoamerika und Äquatorialguinea (Afrika) Amtssprache; in den USA sprechen es Millionen Menschen.")
free("Wähle eine historische Epoche (z. B. Eroberung Amerikas, Bürgerkrieg, Transición) und beschreibe sie in 6–8 Sätzen mit indefinido und imperfecto. "
     "Nenne wichtige Daten und Personen und gib am Ende eine kurze Bewertung.",
     "La Transición fue el período después de la muerte de Franco en 1975. Antes, no había libertad política y los partidos estaban prohibidos. "
     "El rey Juan Carlos I apoyó el cambio y Adolfo Suárez dirigió el gobierno. En 1977 se celebraron las primeras elecciones libres y en 1978 "
     "los españoles aprobaron la Constitución. En 1981 hubo un intento de golpe de Estado, pero la democracia se mantuvo. Creo que fue un proceso "
     "importante, aunque no todos estaban de acuerdo con todos los pasos.",
     ["Daten und Personen korrekt", "indefinido für Ereignisse", "imperfecto für Hintergrund", "eigene Bewertung"])


topic("q_europa")
mc("In wie viele autonome Gemeinschaften (comunidades autónomas) ist Spanien gegliedert?", ["17", "9", "16", "50"], 0,
   "Spanien hat 17 comunidades autónomas und zwei autonome Städte (Ceuta und Melilla).")
match("Ordne die Region ihrer Hauptstadt zu.", [["Cataluña", "Barcelona"], ["Galicia", "Santiago de Compostela"], ["Andalucía", "Sevilla"],
                                               ["Aragón", "Zaragoza"], ["Asturias", "Oviedo"]],
      "Jede Autonomie hat eine eigene Hauptstadt mit Regionalregierung und Parlament.")
match("Ordne die Regionalsprache der Region zu.", [["el catalán", "Cataluña"], ["el gallego", "Galicia"], ["el euskera", "País Vasco"],
                                                  ["el valenciano", "Comunidad Valenciana"], ["el aranés", "Valle de Arán"]],
      "In diesen Regionen sind die Regionalsprachen neben dem Kastilischen (castellano) offiziell.")
mc("Wie nennt man Spanisch in Spanien auch, um es von den Regionalsprachen zu unterscheiden?", ["castellano", "latín", "andaluz", "portugués"], 0,
   "castellano geht auf das Königreich Kastilien zurück und ist die gesamtspanische Amtssprache.")
tf("Das Baskische (euskera) ist mit dem Spanischen eng verwandt, weil beide romanische Sprachen sind.", False,
   "Falsch. Das Baskische ist keine romanische Sprache und mit keiner bekannten Sprache verwandt. Katalanisch und Galicisch sind dagegen romanisch.")
mc("Welche Sprache verbindet Galicien eng mit Portugal?", ["das Galicische (gallego)", "das Baskische", "das Katalanische", "das Okzitanische"], 0,
   "gallego und portugués sind sich sehr ähnlich, beide stammen aus dem mittelalterlichen Galicisch-Portugiesischen.")
mc("Was bedeutet „bilingüe“?", ["zweisprachig", "einsprachig", "mehrsprachig mit mindestens vier Sprachen", "sprachlos"], 0,
   "una región bilingüe = eine Region, in der zwei Sprachen offiziell sind.")
cloze("Ergänze: En Cataluña ___ (hablarse) catalán y castellano. En muchas escuelas los alumnos ___ (aprender) las dos lenguas.",
      [["se habla"], ["aprenden"]],
      "Passiv/unpersönlich: se habla. Subjekt los alumnos → aprenden.", strict=True)
mc("Welches Ereignis markiert die EU-Mitgliedschaft Spaniens und Portugals?", ["der Beitritt 1986", "die Unterzeichnung der Verfassung 1978", "die Einführung des Euro 1999",
                                                                             "die Olympiade 1992"], 0,
   "1986 traten Spanien und Portugal der Europäischen Gemeinschaft bei. Davor war Spanien durch die Diktatur isoliert.")
mc("Was ermöglicht das Schengen-Abkommen?", ["Reisen ohne regelmäßige Grenzkontrollen zwischen den Mitgliedstaaten", "gemeinsame Verteidigung", "eine gemeinsame Sprache",
                                             "kostenlose Universitäten"], 0,
   "Spanien gehört seit 1995 zum Schengen-Raum, ebenso Deutschland. Man spricht von „la libre circulación de personas“.")
mc("Seit wann zahlt man in Spanien mit Euro (Bargeld)?", ["2002", "1986", "1999", "2008"], 0,
   "Der Euro wurde 2002 als Bargeld eingeführt. Davor war die Peseta Währung.")
mc("Welches EU-Programm ermöglicht Studierenden einen Auslandsaufenthalt?", ["Erasmus", "Schengen", "Horizon Europe", "Euro"], 0,
   "Erasmus gibt es seit 1987. Spanien ist eines der beliebtesten Ziele für Austauschstudierende.")
es("Übersetze: Viele deutsche Jugendliche machen ein Auslandsjahr in Spanien.", ["Muchos jóvenes alemanes hacen un año en el extranjero en España.",
                                                                                  "Muchos jóvenes alemanes pasan un año en el extranjero en España.",
                                                                                  "Muchos jóvenes alemanes hacen un año en España.",
                                                                                  "Muchos jóvenes alemanes pasan un año en España.",
                                                                                  "Muchos jóvenes alemanes hacen un año en el extranjero, en España.",
                                                                                  "Muchos jóvenes alemanes hacen un intercambio de un año en España."],
   "Das Auslandsjahr = un año en el extranjero. jóvenes (ohne Akzent im Singular joven).", strict=True)
mc("Wie viele Jahre dauert der „Bachillerato“ in Spanien?", ["2", "3", "4", "6"], 0,
   "Der Bachillerato dauert zwei Jahre (etwa 16–18 Jahre) und führt zu den Hochschulzugangsprüfungen („Selectividad“, offiziell PAU/EBAU/EvAU).")
mc("Mit welcher Prüfung beantragt man in Spanien den Zugang zur Universität?", ["Selectividad (PAU)", "Abitur", "Matura", "Baccalauréat"], 0,
   "Die Selectividad wird in Spanien nach dem Bachillerato abgelegt. Das deutsche Gegenstück ist das Abitur.")
match("Ordne die Bildungsbegriffe zu.", [["el colegio", "die Schule"], ["la universidad", "die Universität"], ["la beca", "das Stipendium"],
                                        ["el título", "der Abschluss"], ["la matrícula", "die Einschreibung"]],
      "Wortschatz für Bildung und Zukunftspläne.")
mc("Welche Aussage zu Familien in Spanien stimmt oft?", ["Junge Erwachsene wohnen häufig lange bei den Eltern.", "Alle ziehen mit 16 aus.",
                                                       "Großfamilien sind verboten.", "Es gibt keine Großeltern."], 0,
   "Hohe Mieten und ein schwieriger Arbeitsmarkt führen dazu, dass viele junge Menschen erst spät ausziehen. Das ist ein Thema der Lebensgewohnheiten im Wandel.")
mc("Welche Generation nennt man „los abuelos“?", ["die Großeltern", "die Eltern", "die Geschwister", "die Nachbarn"], 0,
   "los abuelos = Großeltern. Oft kümmern sie sich in Spanien um die Enkel.")
cloze("Ergänze mit dem imperfecto: Antes, las familias ___ (ser) más grandes y los abuelos ___ (vivir) con ellas.",
      [["eran"], ["vivían"]], "Vergleich früher – heute: imperfecto.", strict=True)
cloze("Ergänze den subjuntivo: Es posible que mucha gente ___ (preferir) vivir sola. No creo que todos ___ (poder) pagar un piso.",
      [["prefiera"], ["puedan"]],
      "es posible que und no creo que + Subjuntivo.", strict=True)
mc("Aus welchen Regionen kommen viele Einwanderer nach Spanien?", ["Lateinamerika, Nordafrika und Osteuropa", "ausschließlich Asien", "nur Nordamerika", "aus der Antarktis"], 0,
   "Seit den 1990er Jahren wanderten viele Menschen aus Lateinamerika, Marokko und Rumänien ein. Spanien ist ein Einwanderungsland geworden.")
mc("Was bedeutet „la integración“?", ["die Eingliederung in die Gesellschaft", "die Auswanderung", "die Abschiebung", "die Trennung"], 0,
   "integración = Eingliederung. Dazu gehören Sprache, Arbeit, Schule und Teilhabe.")
match("Ordne die Begriffe zu.", [["el inmigrante", "der Einwanderer"], ["el emigrante", "der Auswanderer"], ["el refugiado", "der Flüchtling"],
                                ["el extranjero", "der Ausländer"], ["la ciudadanía", "die Staatsbürgerschaft"]],
      "inmigrar = einwandern (in ein Land); emigrar = auswandern (aus einem Land).")
mc("Warum zogen nach 2008 viele junge Spanier ins Ausland, z. B. nach Deutschland?",
   ["Wegen der hohen Jugendarbeitslosigkeit in Spanien suchten viele Arbeit im Ausland.", "Weil Spanisch dort Amtssprache ist.", "Weil Spanien keine Schulen hatte.",
    "Weil sie dort kein Visum brauchten, in Spanien aber schon."], 0,
   "Die Wirtschaftskrise führte zu hoher Jugendarbeitslosigkeit, und viele gut ausgebildete junge Menschen gingen u. a. nach Deutschland.")
tf("Bereits in den 1960er Jahren kamen viele Spanier als Arbeitskräfte nach Deutschland.", True,
   "Richtig. 1960 schlossen Deutschland und Spanien ein Anwerbeabkommen. Auch in den Jahren danach lebten viele spanische Familien in Deutschland.")
mc("Welche Aussage über Religion in Spanien ist korrekt?", ["Laut Verfassung von 1978 gibt es keine Staatsreligion.", "Der Islam ist Staatsreligion.",
                                                          "Religion ist verboten.", "Die Verfassung schreibt den Katholizismus vor."], 0,
   "Artikel 16 garantiert Glaubensfreiheit. Der Staat ist konfessionell neutral, doch die katholische Tradition prägt Feste und Alltag.")
tf("Die Semana Santa ist ein christliches Fest mit Prozessionen in der Karwoche.", True,
   "Richtig. Besonders bekannt sind die Prozessionen in Sevilla, Málaga und Valladolid.")
mc("Welche Grundwerte nennt der Lehrplan im Themenfeld „Werte und Normen“?", ["Menschenrechte, Demokratie, Freiheit, Solidarität", "Gehorsam, Strafe, Ordnung",
                                                                           "Wettbewerb, Sieg, Besitz", "Nationalismus, Abschottung"], 0,
   "Zu den gesellschaftlichen Werten gehören die Achtung der Menschenrechte, Demokratie, Freiheit und Solidarität.")
match("Ordne die Begriffe zu.", [["los derechos humanos", "die Menschenrechte"], ["la libertad de expresión", "die Meinungsfreiheit"],
                                ["la igualdad", "die Gleichheit"], ["el respeto", "der Respekt"], ["la tolerancia", "die Toleranz"]],
      "Nomen auf -dad und -tad sind weiblich: la igualdad, la libertad.")
cloze("Ergänze „ser“ oder „estar“: La democracia ___ un sistema basado en la libertad. Muchos jóvenes ___ comprometidos con la sociedad.",
      [["es"], ["están"]],
      "ser: Definition. estar: vorübergehender oder resultierender Zustand (comprometidos).", strict=True)
es("Übersetze: Alle Menschen sind vor dem Gesetz gleich.", ["Todas las personas son iguales ante la ley.", "Todos los seres humanos son iguales ante la ley.",
                                                              "Todos son iguales ante la ley.", "Todas las personas son iguales ante la ley."],
   "ante la ley = vor dem Gesetz. igual(es) = gleich.", strict=True)
mc("Welche Wörter drücken eine Meinung aus?", ["Creo que, en mi opinión, me parece que", "Hace frío, ayer, mañana", "Buenos días, adiós, gracias", "de repente, entonces, luego"], 0,
   "Meinungsäußerung: creo que, pienso que, en mi opinión, me parece que, desde mi punto de vista.")
mc("Welcher Satz drückt Zustimmung aus?", ["Estoy de acuerdo contigo.", "No estoy de acuerdo.", "Eso no tiene sentido.", "Me da igual."], 0,
   "estar de acuerdo con = zustimmen.")
es("Drücke Widerspruch aus: Ich bin nicht deiner Meinung.", ["No estoy de acuerdo contigo.", "No estoy de acuerdo.", "No comparto tu opinión.",
                                                           "No pienso como tú.", "No soy de tu opinión.", "No soy de la misma opinión."],
   "Widerspruch: no estoy de acuerdo, no comparto tu opinión.", strict=True)
mc("Wie nennt man Spaniens Nationalhymne?", ["Marcha Real", "La Marseillaise", "Himno de Riego", "Cara al sol"], 0,
   "Die Marcha Real hat keinen offiziellen Text. Deutsche Hymne, französische Marseillaise haben dagegen Texte.")
mc("Welche Farben hat die spanische Flagge?", ["rot-gelb-rot", "rot-weiß-blau", "blau-weiß-rot", "grün-weiß-rot"], 0,
   "Die rojigualda hat drei waagerechte Streifen: rot, gelb (doppelt so breit), rot.")
mc("Welche Stadt ist Sitz der spanischen Regierung und des Königs?", ["Madrid", "Barcelona", "Sevilla", "Toledo"], 0,
   "Madrid ist seit dem 16. Jahrhundert (mit Unterbrechung) Hauptstadt.")
match("Ordne die Staaten ihren Hauptstädten zu.", [["Spanien", "Madrid"], ["Deutschland", "Berlin"], ["Frankreich", "París"], ["Italien", "Roma"],
                                                  ["Portugal", "Lisboa"]],
      "Hauptstädte schreibt man im Spanischen mit eigenem Namen: Lisboa, Roma, París.")
cloze("Ergänze Zusammenarbeit: España y Alemania ___ (cooperar) en la Unión Europea. En 2022, muchos jóvenes ___ (participar) en proyectos europeos.",
      [["cooperan"], ["participaron"]],
      "Gegenwärtige Zusammenarbeit: Präsens (cooperan). Abgeschlossenes Ereignis 2022: indefinido (participaron).", strict=True)
mc("Welche Aussage über die Städtepartnerschaften stimmt?", ["Sie fördern den Austausch zwischen Städten verschiedener Länder.", "Sie verbieten Reisen.",
                                                           "Sie gibt es nur in den USA.", "Sie sind nur für Politiker."], 0,
   "Städtepartnerschaften und Schüleraustausch bringen Menschen in Deutschland und Spanien zusammen.")
mc("Welcher Weg führt viele Pilger aus Europa nach Galicien?", ["der Jakobsweg (Camino de Santiago)", "die Ruta 66", "die Seidenstraße", "der Rheinradweg"], 0,
   "Der Camino de Santiago endet in Santiago de Compostela. Er ist UNESCO-Weltkulturerbe und für viele Deutsche ein Reiseziel.")
tf("In der EU darf jede Bürgerin und jeder Bürger in jedem Mitgliedstaat leben und arbeiten (Freizügigkeit).", True,
   "Richtig, mit einigen Bedingungen. Das nennt man la libre circulación de trabajadores.")
mc("Welche Institution sitzt in Straßburg und Brüssel und wird von den EU-Bürgern gewählt?", ["das Europäische Parlament", "der Internationale Gerichtshof", "die NATO", "die UNO"], 0,
   "Alle fünf Jahre wählen die EU-Bürger das Parlamento Europeo.")
es("Übersetze: Ich finde, dass Europa zusammenarbeiten muss.", ["Creo que Europa tiene que colaborar.", "Creo que Europa debe colaborar.",
                                                               "Creo que Europa tiene que cooperar.", "Creo que Europa debe cooperar.",
                                                               "Pienso que Europa tiene que colaborar.", "Pienso que Europa debe colaborar.",
                                                               "Pienso que Europa tiene que cooperar.", "Pienso que Europa debe cooperar.",
                                                               "Creo que Europa debe trabajar junta.", "Creo que Europa tiene que trabajar junta.",
                                                               "Opino que Europa tiene que colaborar.", "Opino que Europa debe colaborar.",
                                                               "Creo que Europa tiene que trabajar unida.", "Creo que Europa debe trabajar unida.",
                                                               "Me parece que Europa tiene que colaborar.", "Me parece que Europa debe colaborar."],
   "Nach creer que / pensar que steht der Indikativ; tener que + Infinitiv.", strict=True)
mc("Was sind Ceuta und Melilla?", ["spanische Städte an der Küste Nordafrikas", "Inseln der Balearen", "Provinzen in Galicien", "Hauptstädte der Kanaren"], 0,
   "Ceuta und Melilla sind autonome Städte Spaniens in Nordafrika, die an Marokko grenzen.")
es("Wie heißt „autonome Gemeinschaft“ auf Spanisch?", ["comunidad autónoma", "la comunidad autónoma"],
   "Spanien besteht aus 17 comunidades autónomas.", "Das Adjektiv steht nach dem Nomen.", strict=True)
tf("Die Kanarischen Inseln gehören politisch zu Spanien, liegen aber geografisch vor der Küste Afrikas.", True,
   "Richtig. Die Islas Canarias sind eine autonome Gemeinschaft Spaniens im Atlantik.")
cloze("Ergänze den subjuntivo: Es importante que los jóvenes ___ (participar) en la política. Muchos quieren que los políticos los ___ (escuchar).",
      [["participen"], ["escuchen"]],
      "Es importante que und querer que + Subjuntivo.", strict=True)
mc("An welche Meere grenzt Spanien?", ["Atlantik und Mittelmeer", "Nordsee und Ostsee", "Schwarzes Meer und Mittelmeer", "Indischer Ozean und Atlantik"], 0,
   "Im Norden und Westen liegt der Atlantik (Océano Atlántico), im Osten und Süden das Mittelmeer (Mar Mediterráneo).")
free("Vergleiche in 6–8 Sätzen das Leben junger Menschen in Deutschland und in Spanien (Schule, Familie, Freizeit, Zukunftspläne). "
     "Benutze Vergleichsstrukturen (más … que, mientras que, a diferencia de) und begründe deine Meinung.",
     "En Alemania los jóvenes suelen terminar el Abitur a los 18 o 19 años, mientras que en España los alumnos hacen la Selectividad "
     "después del Bachillerato. Más jóvenes españoles viven con sus padres durante la carrera que los alemanes. A diferencia de Alemania, "
     "en España se cena más tarde. En los dos países los amigos son muy importantes. Creo que ambos sistemas tienen ventajas, porque "
     "cada sociedad tiene sus propias circunstancias.",
     ["mindestens zwei Vergleichsstrukturen", "Unterschiede und Gemeinsamkeiten", "Meinung begründet", "Wortschatz zum Thema Bildung/Familie"])


topic("q_arte")
match("Ordne die Künstler ihren Werken zu.", [["Pablo Picasso", "Guernica"], ["Diego Velázquez", "Las Meninas"], ["Salvador Dalí", "La persistencia de la memoria"],
                                             ["Frida Kahlo", "Las dos Fridas"], ["Francisco de Goya", "El tres de mayo de 1808"]],
      "Diese Gemälde gehören zu den bekanntesten der spanischsprachigen Welt.")
match("Ordne den Kunststil dem passenden Künstler zu.", [["el surrealismo", "Salvador Dalí"], ["el cubismo", "Pablo Picasso"],
                                                       ["el muralismo mexicano", "Diego Rivera"], ["el impresionismo español", "Joaquín Sorolla"],
                                                       ["el manierismo", "El Greco"]],
      "Muralismo = große Wandbilder mit sozialen und historischen Motiven (Rivera, Orozco, Siqueiros).")
mc("Welcher Architekt entwarf die Sagrada Familia in Barcelona?", ["Antoni Gaudí", "Santiago Calatrava", "Frank Gehry", "Diego Rivera"], 0,
   "Gaudí begann 1883 mit der Arbeit an der Basilika; sie ist bis heute nicht ganz fertig. Er prägte den katalanischen Modernisme.")
mc("Welches Gebäude in Granada ist eine Palaststadt der Nasriden?", ["die Alhambra", "die Sagrada Familia", "das Guggenheim-Museum", "die Mezquita"], 0,
   "Die Alhambra entstand vor allem im 13. und 14. Jahrhundert und zeigt die Kunst von Al-Ándalus mit Ornamenten und Wasserspielen.")
mc("Welche Stadt besitzt ein Museum von Frank Gehry, das 1997 eröffnet wurde?", ["Bilbao", "Madrid", "Valencia", "Sevilla"], 0,
   "Das Guggenheim-Museum Bilbao aus Titan, Glas und Kalkstein veränderte die Stadt und lockt viele Besucher an.")
mc("Welches Bauwerk der Maya steht in Mexiko?", ["die Pyramide von Chichén Itzá", "Machu Picchu", "die Mezquita", "die Alhambra"], 0,
   "Chichén Itzá auf der Halbinsel Yucatán gehört zum UNESCO-Welterbe. Machu Picchu liegt in Peru und gehört zu den Inka.")
tf("Machu Picchu liegt in Mexiko.", False, "Falsch. Es liegt in den Anden Perus und stammt aus der Zeit der Inka.")
mc("Welche Stadt ist durch die Mezquita bekannt, eine ehemalige Moschee mit christlicher Kathedrale?", ["Córdoba", "Salamanca", "Bilbao", "Santander"], 0,
   "Die Mezquita-Catedral von Córdoba zeigt, wie sich islamische und christliche Architektur verbinden.")
mc("Welche Künstlerin ist durch ihre Selbstporträts und das „Casa Azul“ in Mexiko-Stadt bekannt?", ["Frida Kahlo", "Isabel Allende", "Rosalía de Castro", "Remedios Varo"], 0,
   "Frida Kahlo verarbeitete in ihren Selbstporträts Schmerz, Identität und mexikanische Tradition.")
mc("Welcher kolumbianische Künstler ist für seine „voluminösen“ Figuren bekannt?", ["Fernando Botero", "Oswaldo Guayasamín", "Joan Miró", "Diego Rivera"], 0,
   "Botero malte und modellierte Menschen und Tiere in runden, übertriebenen Formen.")
cloze("Setze ins Passiv (ser + Partizip): La Sagrada Familia ___ (diseñar) por Antoni Gaudí. Las pinturas ___ (pintar) por Goya.",
      [["fue diseñada"], ["fueron pintadas"]],
      "ser + Partizip, das Partizip stimmt mit dem Subjekt überein: la Sagrada Familia → diseñada; las pinturas → pintadas.", strict=True)
es("Bilde das Passiv: Cervantes schrieb „Don Quijote“. → „Don Quijote“ ___ por Cervantes.", ["fue escrito"],
   "ser (indefinido) + Partizip (männlich): fue escrito.", strict=True)
mc("Welche Werk gehört zum Magischen Realismus?", ["Cien años de soledad", "Don Quijote", "La Celestina", "El Cid"], 0,
   "García Márquez (Kolumbien, Nobelpreis 1982) schrieb „Cien años de soledad“ (1967). Der Magische Realismus verbindet Alltag und Wunderbares.")
match("Ordne die Autorinnen und Autoren ihren Ländern zu.", [["Gabriel García Márquez", "Kolumbien"], ["Pablo Neruda", "Chile"], ["Jorge Luis Borges", "Argentinien"],
                                                            ["Octavio Paz", "Mexiko"], ["Federico García Lorca", "Spanien"]],
      "Neruda, Paz und García Márquez erhielten den Literaturnobelpreis.")
mc("Welcher Dichter und Dramatiker gehört zur „Generación del 27“ und schrieb „Bodas de sangre“?", ["Federico García Lorca", "Miguel de Unamuno", "Camilo José Cela", "Gustavo Adolfo Bécquer"], 0,
   "García Lorca (1898–1936) schrieb Gedichte und Theaterstücke wie „Bodas de sangre“. Sein Tod im Bürgerkrieg machte ihn zum Symbol.")
mc("Welche Schriftstellerin schrieb „La casa de los espíritus“?", ["Isabel Allende", "Rosalía de Castro", "Gloria Fuertes", "Carmen Martín Gaite"], 0,
   "Isabel Allende (Chile) veröffentlichte den Roman 1982. Er verbindet Familiengeschichte und politische Ereignisse.")
mc("Was ist ein „soneto“?", ["ein Gedicht mit 14 Versen", "ein Roman", "ein Theaterstück", "ein Zeitungsartikel"], 0,
   "Das Sonett besteht aus zwei Quartetten und zwei Terzetten. Im Siglo de Oro war es sehr beliebt.")
match("Ordne die literarischen Begriffe zu.", [["la novela", "der Roman"], ["el cuento", "die Erzählung"], ["la poesía", "die Dichtung"],
                                              ["la obra de teatro", "das Theaterstück"], ["el ensayo", "der Essay"]],
      "Wichtige Begriffe, wenn du über Lektüre sprichst.")
mc("In welcher Region Spaniens entstand der Flamenco?", ["Andalucía", "Galicia", "Cataluña", "Asturias"], 0,
   "Der Flamenco aus Andalusien besteht aus cante (Gesang), baile (Tanz) und toque (Gitarre). Die UNESCO erklärte ihn 2010 zum immateriellen Kulturerbe.")
match("Ordne die Musikrichtung ihrem Herkunftsland zu.", [["el tango", "Argentinien"], ["el mariachi", "Mexiko"], ["la cumbia", "Kolumbien"],
                                                         ["el reguetón", "Puerto Rico"], ["el flamenco", "Spanien"]],
      "Die Musik ist ein wichtiger Teil der Identität der spanischsprachigen Länder.")
mc("Welche Aussage zum Tango ist richtig?", ["Er entstand um 1880 in der Region Río de la Plata (Argentinien/Uruguay).", "Er stammt aus Andalusien.",
                                            "Er wurde 1990 in Chile erfunden.", "Er wird nur ohne Musik getanzt."], 0,
   "Der Tango entstand in den Hafenvierteln von Buenos Aires und Montevideo. Carlos Gardel machte ihn weltberühmt.")
mc("Welches Instrument spielt man im Flamenco meist zum Gesang?", ["die Gitarre", "die Geige", "das Klavier", "die Querflöte"], 0,
   "Zum Flamenco gehören Gitarre, Händeklatschen (palmas) und oft Kastagnetten oder Fußarbeit (zapateado).")
tf("„Los Reyes Magos“ bringen in Spanien traditionell am 6. Januar die Geschenke.", True,
   "Richtig. Am Dreikönigstag bekommen viele Kinder ihre Geschenke und man isst roscón de Reyes.")
mc("Welches Fest wird im April mit Flamenco, Pferden und Casetas in Sevilla gefeiert?", ["die Feria de Abril", "die Fallas", "San Fermín", "die Tomatina"], 0,
   "Die Feria de Abril folgt auf die Semana Santa. Frauen tragen den traje de flamenca, es gibt Tanz und Musik.")
match("Ordne das Fest der Stadt oder Region zu.", [["las Fallas", "Valencia"], ["San Fermín", "Pamplona"], ["la Feria de Abril", "Sevilla"],
                                                 ["el Día de Muertos", "Mexiko"], ["la Tomatina", "Buñol"]],
      "Der Día de Muertos (1./2. November) ist in Mexiko ein farbenfrohes Fest zum Gedenken an die Verstorbenen.")
mc("Was ist ein „altar de muertos“?", ["ein Altar mit Fotos, Blumen und Speisen zum Gedenken an Verstorbene", "eine Bühne im Theater", "eine Sportart", "ein Weihnachtsbaum"], 0,
   "Zum Día de Muertos stellt man Ofrenden auf: Fotos, Ringelblumen (cempasúchil), Brot und Lieblingsspeisen.")
cloze("Beschreibe das Bild mit estar + gerundio: En el cuadro, un niño ___ (jugar) con un perro y una mujer ___ (leer) un libro.",
      [["está jugando"], ["está leyendo"]],
      "estar + Gerundio beschreibt, was gerade geschieht. leer → leyendo (i wird y zwischen Vokalen).", strict=True)
mc("Welche Wendung passt, um den Vordergrund eines Bildes zu beschreiben?", ["En primer plano se ve …", "Al final del libro …", "Antes de la guerra …", "Dentro de un mes …"], 0,
   "primer plano = Vordergrund, al fondo = im Hintergrund, en el centro = in der Mitte, a la izquierda/derecha = links/rechts.")
match("Ordne die Ortsangaben zu.", [["en primer plano", "im Vordergrund"], ["al fondo", "im Hintergrund"], ["en el centro", "in der Mitte"],
                                   ["a la izquierda", "links"], ["a la derecha", "rechts"]],
      "Mit diesen Angaben beschreibst du Bilder, Fotos und Gemälde.")
cloze("Ergänze ser oder estar: El cuadro ___ de Dalí. La exposición ___ en el Museo Reina Sofía. El museo ___ abierto hasta las ocho.",
      [["es"], ["está"], ["está"]],
      "ser: Urheber. estar: Ort und Zustand (abierto).", strict=True)
cloze("Ergänze den Ausdruck der Wirkung: Este cuadro me ___ (hacer) sentir tristeza. Me ___ (impresionar) los colores.",
      [["hace"], ["impresionan"]],
      "hacer + Infinitiv: Das Bild lässt mich traurig fühlen. impresionar verlangt Plural bei „los colores“.", strict=True)
es("Übersetze: Das Bild gefällt mir, weil die Farben sehr lebendig sind.", ["Me gusta el cuadro porque los colores son muy vivos.",
                                                                          "Me gusta la pintura porque los colores son muy vivos.",
                                                                          "Me gusta el cuadro porque los colores son muy vivos",
                                                                          "El cuadro me gusta porque los colores son muy vivos.",
                                                                          "La pintura me gusta porque los colores son muy vivos.",
                                                                          "Me gusta el cuadro porque los colores son muy vivos."],
   "gustar richtet sich nach dem Gegenstand: me gusta el cuadro. Farben: son vivos.", strict=True)
mc("Welcher fußballerische Superstar stammt aus Argentinien?", ["Lionel Messi", "Andrés Iniesta", "Cristiano Ronaldo", "Raúl"], 0,
   "Lionel Messi wurde 2022 mit Argentinien Weltmeister. Spanien wurde 2010 Weltmeister.")
mc("Welcher spanische Tennisspieler gewann 22 Grand-Slam-Titel?", ["Rafael Nadal", "Carlos Moyà", "David Ferrer", "Albert Costa"], 0,
   "Rafa Nadal stammt aus Mallorca und gewann u. a. 14-mal die French Open.")
mc("Was ist „La Liga“?", ["die erste spanische Fußballliga", "ein Kunstmuseum", "ein Fest", "eine Zeitung"], 0,
   "La Liga ist die höchste Spielklasse. Bekannte Klubs: Real Madrid, FC Barcelona, Atlético de Madrid.")
mc("Welcher spanische Regisseur drehte „Todo sobre mi madre“ (1999)?", ["Pedro Almodóvar", "Luis Buñuel", "Alejandro Amenábar", "Guillermo del Toro"], 0,
   "Almodóvar gewann mit diesem Film den Oscar für den besten fremdsprachigen Film. Del Toro stammt aus Mexiko.")
multi("Welche Aussagen über Kunst und Kultur im spanischsprachigen Raum sind richtig?", ["Es gibt Wandmalerei (Muralismo) in Mexiko.",
                                                                                     "Flamenco kommt aus Andalusien.", "Tango entstand in Spanien.",
                                                                                     "Gaudí war ein katalanischer Architekt."], [0, 1, 3],
      "Tango stammt aus der Region Río de la Plata, nicht aus Spanien.")
es("Übersetze: Er ist einer der bekanntesten Maler Spaniens.", ["Es uno de los pintores más famosos de España.", "Es uno de los pintores más conocidos de España.",
                                                              "Él es uno de los pintores más famosos de España.", "Él es uno de los pintores más conocidos de España."],
   "uno de los + Superlativ im Plural: uno de los pintores más famosos.", strict=True)
es("Ergänze den Superlativ: Das ist das schönste Gemälde des Museums. → Es ___ cuadro más bonito del museo.", ["el"],
   "Superlativ: el/la/los/las + (Nomen) + más + Adjektiv: el cuadro más bonito.", strict=True)
mc("Welches Wort bedeutet „Ausstellung“?", ["la exposición", "la expresión", "la exportación", "la explicación"], 0,
   "la exposición = Ausstellung (nicht „Exposé“). Vorsicht: expresión = Ausdruck.")
mc("Was bedeutet „el patrimonio cultural“?", ["das Kulturerbe", "die Kultursteuer", "das Kulturministerium", "die Kulturreise"], 0,
   "Die UNESCO ernennt Stätten zum Patrimonio de la Humanidad, z. B. die Alhambra, Machu Picchu oder den Camino de Santiago.")
tf("Die UNESCO hat auch immaterielle Traditionen wie den Flamenco als Kulturerbe anerkannt.", True,
   "Richtig. „Patrimonio cultural inmaterial“ umfasst Tänze, Feste und Handwerk.")
order("Ordne die Beschreibung eines Gemäldes.", ["El cuadro se llama „Las Meninas“ y fue pintado por Velázquez.", "En primer plano se ve a una princesa con sus damas.",
                                               "Al fondo hay un espejo que refleja a los reyes.", "Los colores son oscuros, pero la luz entra por la ventana.",
                                               "Me parece una obra muy interesante porque el pintor también aparece en el cuadro."],
      "Aufbau: Titel und Künstler, Vordergrund, Hintergrund, Wirkung, Meinung.")
mc("Welche Zeitung ist eine große spanische Tageszeitung?", ["El País", "Le Monde", "The Guardian", "La Repubblica"], 0,
   "El País (Madrid) und El Mundo sind große spanische Tageszeitungen; Clarín und La Nación gibt es in Argentinien.")
mc("Was ist eine „telenovela“?", ["eine Fernsehserie mit Liebes- und Familiengeschichten", "ein Nachrichtenformat", "ein Fußballspiel", "ein Kochkurs"], 0,
   "Telenovelas sind in Lateinamerika sehr beliebt und werden in viele Länder exportiert.")
mc("Welches Wort bedeutet „Konzert“?", ["el concierto", "el concurso", "el contrato", "la conferencia"], 0,
   "el concierto = Konzert; el concurso = Wettbewerb; la conferencia = Vortrag.")
cloze("Ergänze mit „ayer“ oder „hace“ in einem Satz mit indefinido: Fui a un concierto ___ dos semanas. Ayer ___ (ver, yo) una película española.",
      [["hace"], ["vi"]],
      "hace + Zeitraum = vor … ; ver im indefinido: vi.", strict=True)
tf("Gaudí gehört zur Kunstrichtung des katalanischen Modernisme, der dem Jugendstil ähnelt.", True,
   "Richtig. Typisch sind organische Formen, Mosaiken (trencadís) und Naturmotive.")
es("Wie heißt „Wandbild“ auf Spanisch?", ["el mural"], "el mural = das Wandbild. Muralismo ist der Name der mexikanischen Bewegung.",
   "Das Wort ist männlich.", strict=True)
free("Beschreibe in 6–8 Sätzen ein Kunstwerk, ein Bauwerk oder ein Lied aus dem spanischsprachigen Raum (Titel, Künstler/in, Entstehung, "
     "was man sieht oder hört, deine Meinung). Benutze mindestens einmal das Passiv (ser + Partizip).",
     "Voy a hablar de la Sagrada Familia en Barcelona. Fue diseñada por Antoni Gaudí y su construcción empezó en 1882. En el exterior se ven "
     "torres altas y muchos detalles de piedra. En el interior, la luz de colores entra por las ventanas. Me impresiona porque parece "
     "un bosque de piedra. Creo que es un ejemplo perfecto de cómo se pueden unir arte y fe.",
     ["Titel, Künstler und Datierung", "Passiv richtig verwendet", "Beschreibung mit Ortsangaben", "eigene Meinung begründet"])


topic("q_globalizacion")
match("Ordne den Umweltbegriff der deutschen Bedeutung zu.", [["el cambio climático", "der Klimawandel"], ["el calentamiento global", "die globale Erwärmung"],
                                                            ["el efecto invernadero", "der Treibhauseffekt"], ["la sequía", "die Dürre"],
                                                            ["el deshielo", "das Abschmelzen des Eises"]],
      "Diese Begriffe brauchst du für Texte zum Klimawandel.")
match("Ordne zu.", [["las energías renovables", "die erneuerbaren Energien"], ["la energía solar", "die Sonnenenergie"], ["la energía eólica", "die Windenergie"],
                   ["los combustibles fósiles", "die fossilen Brennstoffe"], ["la central nuclear", "das Atomkraftwerk"]],
      "eólico kommt von Eolo, dem griechischen Windgott.")
mc("Welche Aussage über Spanien und erneuerbare Energien ist richtig?", ["Wegen der vielen Sonnenstunden und des Windes ist Spanien für Solar- und Windenergie gut geeignet.",
                                                                         "Spanien hat keine Sonne.", "Spanien verbietet Windräder.", "Spanien nutzt nur Kohle."], 0,
   "Spanien erzeugt einen großen Teil seines Stroms aus Wind- und Sonnenenergie.")
mc("Was bezweckt das Pariser Klimaabkommen von 2015?", ["Die Erderwärmung deutlich unter 2 °C, möglichst bei 1,5 °C, zu halten.", "Atomwaffen zu verbieten.",
                                                     "den Euro einzuführen.", "Zölle abzuschaffen."], 0,
   "Das Abkommen heißt auf Spanisch „Acuerdo de París“. Die Staaten legen eigene Klimaziele fest.")
mc("Welche Folgen des Klimawandels betreffen den Süden Spaniens besonders?", ["Hitzewellen, Trockenheit und Wassermangel", "Gletscherschmelze im Flachland", "Dauerfrost",
                                                                              "ständige Hochwasser im Winter"], 0,
   "Im Süden Spaniens nehmen Hitze und Dürre zu; deshalb sind Wassersparen und effiziente Bewässerung wichtig.")
mc("Welcher Regenwald wird als „Lunge der Erde“ bezeichnet?", ["la Amazonía", "la Patagonia", "la Pampa", "la Mancha"], 0,
   "Der Amazonas-Regenwald erstreckt sich über Brasilien, Peru, Kolumbien u. a. Entwaldung bedroht Klima und Artenvielfalt.")
mc("Welche Inselgruppe vor Ecuador ist für ihre einzigartige Tierwelt bekannt?", ["las islas Galápagos", "las islas Baleares", "las islas Canarias", "las islas Malvinas"], 0,
   "Auf den Galápagos beobachtete Charles Darwin Tiere, die ihn zur Evolutionstheorie inspirierten. Sie sind streng geschützt.")
mc("Wie heißen in Spanien die gelben, blauen und grünen Container?", ["Gelb: Verpackungen, Blau: Papier, Grün: Glas", "Gelb: Glas, Blau: Papier, Grün: Verpackungen",
                                                                     "Gelb: Papier, Blau: Glas, Grün: Bio", "Gelb: Bio, Blau: Verpackung, Grün: Papier"], 0,
   "contenedor amarillo = envases (Plastik, Dosen); azul = papel y cartón; verde = vidrio; marrón = orgánico.")
match("Ordne die Müllbehälter ihrem Inhalt zu.", [["el contenedor amarillo", "Plastik und Dosen"], ["el contenedor azul", "Papier und Pappe"],
                                                ["el contenedor verde", "Glas"], ["el contenedor marrón", "Bioabfall"], ["el punto limpio", "Wertstoffhof"]],
      "Mülltrennung (la separación de residuos) hilft beim Recycling.")
cloze("Ergänze „reciclar“ im Subjuntivo: Es importante que todos ___ (reciclar) el plástico. Dudo que la gente ___ (separar) siempre la basura.",
      [["reciclemos"], ["separe"]],
      "es importante que + Subjuntivo; dudar que + Subjuntivo. Bei reciclar bleibt das c: reciclemos.", strict=True)
cloze("Ergänze den irrealen Bedingungssatz: Si todos ___ (usar) más el transporte público, ___ (haber) menos contaminación.",
      [["usaran", "usasen"], ["habría"]],
      "si + imperfecto de subjuntivo + condicional. haber → habría.", strict=True)
cloze("Ergänze das futuro: Si no actuamos ahora, el nivel del mar ___ (subir) y muchas ciudades ___ (estar) en peligro.",
      [["subirá"], ["estarán"]],
      "Reale Bedingung mit si + Präsens → Futur im Hauptsatz.", strict=True)
es("Übersetze: Wir müssen weniger Plastik benutzen.", ["Tenemos que usar menos plástico.", "Debemos usar menos plástico.", "Hay que usar menos plástico.",
                                                    "Tenemos que utilizar menos plástico.", "Debemos utilizar menos plástico.", "Hay que utilizar menos plástico."],
   "tener que / deber + Infinitiv. Hay que ist unpersönlich.", strict=True)
tf("„Hay que ahorrar agua“ bedeutet: Man muss Wasser sparen.", True,
   "Richtig. hay que + Infinitiv = man muss (allgemein). ahorrar = sparen.")
mc("Welche Nachsilbe bezeichnet im Spanischen ein Nomen für „-ung“ wie in contaminación?", ["-ción", "-dor", "-ero", "-mente"], 0,
   "Nomen auf -ción sind weiblich: la contaminación, la protección, la destrucción.")
match("Ordne die Nomen ihren Verben zu.", [["la contaminación", "contaminar"], ["la protección", "proteger"], ["la destrucción", "destruir"],
                                          ["el ahorro", "ahorrar"], ["el consumo", "consumir"]],
      "Wortbildung hilft beim Lernen: Verb → Nomen (-ción, -o).")
mc("Was bedeutet „la sostenibilidad“?", ["die Nachhaltigkeit", "die Haltbarkeit", "die Tapferkeit", "die Verfügbarkeit"], 0,
   "desarrollo sostenible = nachhaltige Entwicklung; sostenible = nachhaltig.")
mc("Welche Organisation setzt sich weltweit für Umweltschutz ein?", ["Greenpeace", "FIFA", "UEFA", "Interpol"], 0,
   "Greenpeace und WWF sind internationale Umweltorganisationen. In Spanien gibt es u. a. Ecologistas en Acción.")
mc("Was bezeichnet „el comercio justo“?", ["fairer Handel mit gerechten Preisen für Produzenten", "Handel nur innerhalb Europas", "Zollfreier Handel", "Handel im Internet"], 0,
   "Beim fairen Handel erhalten Bauern angemessene Preise, z. B. für Kaffee aus Kolumbien.")
mc("Welche Aussage über Globalisierung ist neutral formuliert?", ["Sie bringt Chancen, aber auch Risiken mit sich.", "Sie ist immer gut.", "Sie ist immer schlecht.", "Es gibt sie nicht."], 0,
   "Bei einer Erörterung stellt man Vor- und Nachteile gegenüber: ventajas y desventajas.")
match("Ordne Vor- und Nachteile zu.", [["la ventaja", "der Vorteil"], ["la desventaja", "der Nachteil"], ["el riesgo", "das Risiko"], ["la oportunidad", "die Chance"],
                                      ["la consecuencia", "die Folge"]],
      "Diese Nomen sind für Erörterungen sehr nützlich.")
mc("Wie nennt man die Verlagerung von Firmen in Länder mit niedrigen Löhnen?", ["la deslocalización", "la inmigración", "la integración", "la importación"], 0,
   "deslocalizar = Produktion ins Ausland verlagern. Das ist eine Folge der Globalisierung für die Arbeitswelt.")
mc("Welche Bedeutung hat „el paro“ in Spanien?", ["die Arbeitslosigkeit", "der Streik", "die Pause im Theater", "der Urlaub"], 0,
   "Im Spanischen heißt „estar en paro“ arbeitslos sein. Alternativ: el desempleo.")
match("Ordne die Begriffe zu.", [["el empleo", "die Anstellung"], ["el desempleo", "die Arbeitslosigkeit"], ["el sueldo", "das Gehalt"], ["el contrato", "der Vertrag"],
                                ["la jubilación", "der Ruhestand"]],
      "Wortschatz zur Arbeitswelt.")
mc("Was ist ein „contrato indefinido“?", ["ein unbefristeter Arbeitsvertrag", "ein Vertrag ohne Gehalt", "ein Praktikumsvertrag", "ein Mietvertrag"], 0,
   "indefinido = unbefristet; temporal = befristet. In Spanien gibt es viele befristete Verträge.")
mc("Was bedeutet „teletrabajar“?", ["von zu Hause aus arbeiten", "im Ausland arbeiten", "in der Nacht arbeiten", "ohne Bezahlung arbeiten"], 0,
   "el teletrabajo = Homeoffice, besonders seit 2020 verbreitet.")
cloze("Ergänze den subjuntivo: Busco un trabajo que me ___ (permitir) viajar. Prefiero una empresa que ___ (ofrecer) teletrabajo.",
      [["permita"], ["ofrezca"]],
      "Im Relativsatz steht der Subjuntivo, wenn die Sache unbestimmt ist. ofrecer → ofrezca (c → zc).", strict=True)
es("Übersetze: Ich möchte nach dem Abitur im Ausland arbeiten.", ["Quiero trabajar en el extranjero después del Abitur.", "Quisiera trabajar en el extranjero después del Abitur.",
                                                                  "Quiero trabajar en el extranjero después del bachillerato.", "Me gustaría trabajar en el extranjero después del Abitur.",
                                                                  "Me gustaría trabajar en el extranjero después del bachillerato.", "Quisiera trabajar en el extranjero después del bachillerato.",
                                                                  "Quiero trabajar en el extranjero después de terminar el instituto.",
                                                                  "Me gustaría trabajar en el extranjero después de terminar el instituto."],
   "Wunsch: quiero / quisiera / me gustaría + Infinitiv. Abitur: el Abitur (deutsches Wort) oder el bachillerato.", strict=True)
order("Ordne die Bewerbung.", ["Estimados señores:", "Les escribo para solicitar el puesto de becario/a en su empresa.", "Actualmente estudio en el instituto y hablo inglés y español.",
                              "Adjunto mi currículum vitae.", "Atentamente, Mia Schneider"],
      "Förmlicher Brief: Anrede, Anlass, Qualifikation, Anlage, Schluss.")
mc("Welche Anrede ist in einem formellen Brief üblich?", ["Estimados señores:", "¡Hola, amigos!", "Querido Ben:", "Ey, ¿qué tal?"], 0,
   "Formell: Estimados señores / Estimada señora. Schluss: Atentamente oder Un cordial saludo.")
mc("Welches Wort bedeutet „Vorstellungsgespräch“?", ["la entrevista de trabajo", "la reunión familiar", "la prueba médica", "la fiesta de la empresa"], 0,
   "entrevista = Gespräch/Interview. el currículum = Lebenslauf.")
cloze("Ergänze mit ser/estar: Mi sueño ___ trabajar como ingeniera. En este momento ___ buscando prácticas.",
      [["es"], ["estoy"]],
      "ser + Infinitiv zur Definition; estoy + Gerundio für gegenwärtige Handlung.", strict=True)
tf("Der Satz „Esperamos que la situación mejore“ ist grammatisch richtig.", True,
   "Richtig. esperar que + Subjuntivo.")
mc("Wie lautet die weibliche Form von „el ingeniero“?", ["la ingeniera", "la ingeniero", "la ingeniere", "la ingenierista"], 0,
   "Bei Berufen auf -o wechselt man zu -a. Bei -ista bleibt die Form gleich (el/la periodista).")
match("Ordne Berufe zu.", [["el/la enfermero/a", "Krankenpfleger/in"], ["el/la abogado/a", "Anwalt/Anwältin"], ["el/la ingeniero/a", "Ingenieur/in"],
                          ["el/la periodista", "Journalist/in"], ["el/la científico/a", "Wissenschaftler/in"]],
      "Berufe mit -ista haben dieselbe Form für Männer und Frauen, nur der Artikel ändert sich.")
mc("Welcher Satz drückt aus, dass die Automatisierung Arbeitsplätze verändert?", ["La automatización cambia muchos puestos de trabajo.", "La automatización come muchos trabajos.",
                                                                                   "La automatización es una fruta.", "La automatización vive en casa."], 0,
   "el puesto de trabajo = Arbeitsplatz. cambiar = verändern.")
es("Übersetze: Die Globalisierung hat sowohl Vorteile als auch Nachteile.", ["La globalización tiene tanto ventajas como desventajas.",
                                                                            "La globalización tiene ventajas y desventajas.",
                                                                            "La globalización ofrece tanto ventajas como desventajas.",
                                                                            "La globalización tiene tantas ventajas como desventajas.", "La globalización tiene ventajas, pero también desventajas.",
                                                                            "La globalización trae tanto ventajas como desventajas.",
                                                                            "La globalización trae ventajas y desventajas."],
   "tanto … como = sowohl … als auch.", strict=True)
mc("Welches Wort bedeutet „Entwicklungsland“?", ["el país en vías de desarrollo", "el país desarrollado", "el país vecino", "el país exportador"], 0,
   "en vías de desarrollo = in der Entwicklung. los países industrializados = Industrieländer.")
tf("In Lateinamerika sind Landwirtschaft und Rohstoffe (z. B. Kupfer, Erdöl, Kaffee) wichtige Exportgüter.", True,
   "Richtig. Chile exportiert viel Kupfer, Venezuela Erdöl, Kolumbien Kaffee. Viele Länder sind von Rohstoffpreisen abhängig.")
cloze("Ergänze den Konnektor: ___ las ventajas de la globalización, hay también riesgos (trotz). Por ___ lado, el comercio crece; por otro, desaparecen empleos locales.",
      [["A pesar de"], ["un"]],
      "a pesar de + Nomen; por un lado … por otro lado.", strict=True)
mc("Welche Aussage über „la huella ecológica“ ist richtig?", ["Sie misst, wie viele Ressourcen ein Mensch oder Land verbraucht.", "Sie ist ein Fußabdruck im Sand.",
                                                           "Sie ist eine Steuer.", "Sie ist ein Tier."], 0,
   "la huella = Spur/Abdruck. Die huella de carbono ist der CO2-Fußabdruck.")
es("Wie heißt „Treibhausgase“ auf Spanisch?", ["gases de efecto invernadero", "los gases de efecto invernadero"],
   "gases de efecto invernadero (GEI) = Treibhausgase, z. B. dióxido de carbono (CO2) und metano.", strict=True)
mc("Welcher Satz ist richtig?", ["Si usáramos más energía solar, dependeríamos menos del petróleo.", "Si usamos más energía solar, dependeríamos menos del petróleo.",
                                "Si usáramos más energía solar, dependimos menos del petróleo.", "Si usaríamos más energía solar, dependiéramos menos del petróleo."], 0,
   "Irrealer Bedingungssatz: si + imperfecto de subjuntivo (usáramos), Hauptsatz im condicional (dependeríamos).")
mc("Welche Wendung leitet ein Gegenargument ein?", ["Sin embargo, …", "Por ejemplo, …", "En resumen, …", "Además, …"], 0,
   "sin embargo = jedoch. por ejemplo = zum Beispiel, en resumen = zusammenfassend, además = außerdem.")
tf("In der Wendung „No creo que sea tan fácil“ steht „sea“ im Indikativ.", False,
   "Falsch. sea ist die Subjuntivo-Form von ser. no creo que verlangt den Subjuntivo.")
cloze("Ergänze „por“ oder „para“: Trabajo ___ una organización ecologista. Lo hago ___ proteger la naturaleza.",
      [["para"], ["para"]],
      "para + Nomen = Arbeitgeber/Empfänger; para + Infinitiv = Zweck.", strict=True)
cloze("Ergänze „por“ oder „para“: Gracias ___ tu ayuda. Voy a la manifestación ___ el centro de la ciudad (durch).",
      [["por"], ["por"]],
      "por = Grund und „durch“. Gracias por …", strict=True)
mc("Was bedeutet „la manifestación“?", ["die Demonstration", "die Ausstellung", "die Erklärung", "die Meinung"], 0,
   "manifestarse = demonstrieren. Jugendliche engagieren sich z. B. bei Fridays for Future („Viernes por el Futuro“).")
mc("Welche Aussage ist ein Beispiel für soziales Engagement?", ["Ich arbeite ehrenamtlich bei einer Tafel.", "Ich kaufe viele Kleidungsstücke.", "Ich fahre jeden Tag mit dem Auto.",
                                                          "Ich ignoriere die Nachrichten."], 0,
   "el voluntariado = ehrenamtliche Arbeit; ser voluntario/a = freiwillig helfen.")
es("Übersetze: Ich arbeite ehrenamtlich in einer Umweltorganisation.", ["Trabajo como voluntario en una organización ecologista.", "Soy voluntario en una organización ecologista.",
                                                                      "Trabajo como voluntaria en una organización ecologista.", "Soy voluntaria en una organización ecologista.",
                                                                      "Trabajo como voluntario en una organización medioambiental.", "Trabajo como voluntaria en una organización medioambiental.",
                                                                      "Soy voluntario en una organización medioambiental.", "Soy voluntaria en una organización medioambiental."],
   "voluntario/a = ehrenamtlich Tätige(r). organización ecologista oder medioambiental = Umweltorganisation.", strict=True)
free("Schreibe eine kurze Erörterung (8–10 Sätze) zur Frage: „¿Cómo podemos proteger el medio ambiente en la vida diaria?“ "
     "Nenne mindestens drei Maßnahmen, einen Einwand mit Konnektor und deine Schlussfolgerung.",
     "En primer lugar, podemos ahorrar energía apagando la luz y los aparatos. Además, es importante que reciclemos el plástico, el papel y el vidrio. "
     "También deberíamos usar más la bicicleta y el transporte público. Algunas personas dicen que esto no sirve de nada, pero si todos lo hiciéramos, "
     "el efecto sería enorme. Sin embargo, no solo los ciudadanos, sino también las empresas y los gobiernos tienen que actuar. En conclusión, "
     "cada pequeño paso cuenta.",
     ["mindestens drei Maßnahmen", "Einwand mit Konnektor", "subjuntivo oder condicional korrekt", "Schlussfolgerung"])


topic("q_digital")
match("Ordne die Begriffe der deutschen Bedeutung zu.", [["la libertad de prensa", "die Pressefreiheit"], ["la desinformación", "die Falschinformation"],
                                                         ["las noticias falsas", "die Falschmeldungen"], ["el periodismo", "der Journalismus"], ["la fuente", "die Quelle"]],
      "Fake News heißt oft auch „bulos“ oder „noticias falsas“.")
match("Ordne zu.", [["la protección de datos", "der Datenschutz"], ["la contraseña", "das Passwort"], ["los datos personales", "die persönlichen Daten"],
                   ["el ciberacoso", "das Cybermobbing"], ["la privacidad", "die Privatsphäre"]],
      "Diese Begriffe gehören zum Thema „Risiken im Netz“.")
match("Ordne die Medien zu.", [["la prensa", "die Presse"], ["la radio", "das Radio"], ["la red social", "das soziale Netzwerk"], ["el periódico", "die Zeitung"],
                              ["el pódcast", "der Podcast"]],
      "Medios de comunicación = Medien.")
mc("Was bedeutet „Meinungsfreiheit“ auf Spanisch?", ["la libertad de expresión", "la libertad de movimiento", "la libertad de comercio", "la libertad de culto"], 0,
   "Die Meinungsfreiheit gehört zu den Menschenrechten und ist in der spanischen Verfassung (Art. 20) verankert.")
tf("Zensur bedeutet, dass der Staat Inhalte kontrolliert oder verbietet.", True,
   "Richtig. la censura. In Diktaturen ist sie üblich; in Demokratien ist sie verboten oder streng begrenzt.")
mc("Welche Aufgabe haben unabhängige Medien in einer Demokratie?", ["Sie informieren und kontrollieren die Mächtigen.", "Sie verkaufen Waren.", "Sie schreiben Gesetze.", "Sie ersetzen die Schulen."], 0,
   "Man nennt die Presse oft „el cuarto poder“ (vierte Gewalt).")
cloze("Ergänze den subjuntivo: Es necesario que los periodistas ___ (comprobar) las fuentes. Dudo que todos los usuarios ___ (leer) las noticias completas.",
      [["comprueben"], ["lean"]],
      "es necesario que und dudar que + Subjuntivo. comprobar (o → ue): comprueben.", strict=True)
cloze("Ergänze: Muchos jóvenes ___ (usar) las redes sociales todos los días, aunque no siempre ___ (saber) quién ve sus datos.",
      [["usan"], ["saben"]],
      "aunque mit Indikativ drückt eine Tatsache aus: usan, saben.", strict=True)
mc("Welcher Satz ist richtig?", ["Antes de compartir una noticia, comprueba si es verdad.", "Antes compartir una noticia, comprueba si es verdad.",
                                "Antes de que compartir una noticia, comprueba si es verdad.", "Antes de compartes una noticia, comprueba si es verdad."], 0,
   "antes de + Infinitiv bei gleichem Subjekt; antes de que + Subjuntivo bei verschiedenen Subjekten.")
cloze("Ergänze „antes de“ oder „antes de que“: ___ publicar la foto, pregunta a tus amigos. Borra el mensaje ___ alguien lo lea.",
      [["Antes de"], ["antes de que"]],
      "Gleiches Subjekt → antes de + Infinitiv. Anderes Subjekt → antes de que + Subjuntivo.", strict=True)
mc("Welche Option ist ein Tipp, um Falschmeldungen zu erkennen?", ["die Quelle prüfen und mehrere Medien vergleichen", "nur die Überschrift lesen", "alles sofort teilen", "auf Bilder vertrauen"], 0,
   "Kontrolliere Autor, Datum und Quelle und suche andere Berichte (contrastar la información).")
mc("Was bedeutet „contrastar la información“?", ["Informationen vergleichen und überprüfen", "Informationen verstecken", "Informationen kopieren", "Informationen übersetzen"], 0,
   "contrastar = überprüfen, vergleichen.")
es("Übersetze: Man sollte nicht alles glauben, was im Internet steht.", ["No se debe creer todo lo que aparece en internet.", "No hay que creer todo lo que aparece en internet.",
                                                                       "No deberíamos creer todo lo que aparece en internet.", "No se debería creer todo lo que aparece en internet.",
                                                                       "No hay que creerse todo lo que aparece en internet.", "No se debe creer todo lo que hay en internet.",
                                                                       "No se debe creer todo lo que se dice en internet.", "No hay que creer todo lo que se dice en internet.",
                                                                       "No hay que creer todo lo que hay en internet.", "No se debe creer todo lo que sale en internet.",
                                                                       "No hay que creer todo lo que sale en internet.", "No hay que creer todo lo que dice internet."],
   "no hay que oder no se debe + Infinitiv; todo lo que = alles, was.", strict=True)
mc("Welcher Ausdruck bedeutet „Likes bekommen“?", ["recibir „me gusta“", "pedir permiso", "perder datos", "borrar un perfil"], 0,
   "dar „me gusta“ = liken; el seguidor = der Follower; el perfil = das Profil.")
match("Ordne die Begriffe zu.", [["el seguidor", "der Follower"], ["el perfil", "das Profil"], ["la publicación", "der Beitrag"], ["el comentario", "der Kommentar"],
                                ["subir una foto", "ein Foto hochladen"]],
      "Wortschatz für soziale Netzwerke.")
mc("Welche Aussage zu Datenschutz ist richtig?", ["Persönliche Daten sollten nur sparsam weitergegeben werden.", "Passwörter sollte man mit Freunden teilen.", "Datenschutz ist unwichtig.",
                                                "Jede App darf alles speichern."], 0,
   "En Europa protege el Reglamento General de Protección de Datos (RGPD) a las personas.")
mc("Wie heißt die europäische Datenschutz-Grundverordnung auf Spanisch?", ["RGPD (Reglamento General de Protección de Datos)", "EURO", "PAC", "OTAN"], 0,
   "Die DSGVO gilt seit 2018 in der gesamten EU.")
cloze("Ergänze den Imperativ: ___ (elegir, tú) una contraseña segura y no la ___ (compartir, tú) con nadie.",
      [["Elige"], ["compartas"]],
      "Bejahter Imperativ: elige. Verneinter Imperativ = Subjuntivo: no compartas.", strict=True)
es("Bilde den verneinten Imperativ: ¡No ___ (publicar, tú) fotos privadas!", ["publiques"],
   "Verneinter Imperativ: no + Subjuntivo. publicar: c → qu vor e: publiques.", strict=True)
es("Bilde den verneinten Imperativ: ¡No ___ (hacer, vosotros) comentarios ofensivos!", ["hagáis"],
   "Verneinter Imperativ vosotros: no + Subjuntivo (hagáis, mit Akzent).", strict=True)
mc("Welche Antwort passt zu „¿Es seguro usar la misma contraseña en todas las páginas?“", ["No, es mejor usar contraseñas distintas.", "Sí, es muy seguro.",
                                                                                           "Solo en Instagram.", "Depende del color."], 0,
   "Verschiedene Passwörter schützen vor Missbrauch (más seguro).")
tf("Cybermobbing (ciberacoso) betrifft nur Erwachsene.", False,
   "Falsch. Besonders Jugendliche sind betroffen. Wichtig ist, mit Vertrauenspersonen zu sprechen und Hilfe zu holen.")
mc("Welche Aussage zeigt Respekt in Online-Diskussionen?", ["Ich respektiere andere Meinungen, auch wenn ich nicht einverstanden bin.", "Ich beleidige Leute, die anders denken.",
                                                         "Ich verbreite Gerüchte.", "Ich lösche alle Kommentare."], 0,
   "respetar opiniones distintas; argumentar sin insultar.")
es("Übersetze: Ich bin nicht einverstanden, aber ich respektiere deine Meinung.", ["No estoy de acuerdo, pero respeto tu opinión.", "No estoy de acuerdo, pero respeto tu punto de vista.",
                                                                                 "Yo no estoy de acuerdo, pero respeto tu opinión."],
   "estar de acuerdo = einverstanden sein; respetar + Objekt.", strict=True)
mc("Welche Wendung leitet eine Schlussfolgerung ein?", ["En conclusión, …", "Por un lado, …", "Para empezar, …", "Aunque …"], 0,
   "Schlussfolgerungen: en conclusión, en resumen, para terminar, por lo tanto.")
order("Ordne die Erörterung zum Thema Smartphones.", ["En primer lugar, los móviles facilitan la comunicación con amigos y familia.",
                                                     "Además, permiten buscar información rápidamente.",
                                                     "Sin embargo, pasar demasiado tiempo en la pantalla puede perjudicar la concentración.",
                                                     "Por eso, es importante establecer límites de uso.",
                                                     "En conclusión, los móviles son útiles si los usamos con responsabilidad."],
      "Aufbau: Pro, weiteres Pro, Contra mit Konnektor, Folgerung, Schluss.")
mc("Welche Konstruktion drückt aus, dass man etwas bereits getan hat?", ["Ya he leído el artículo.", "Todavía he leído el artículo.", "Aún no he leído el artículo (bereits).",
                                                                       "No he leído nunca el artículo (bereits)."], 0,
   "ya = bereits; todavía no / aún no = noch nicht.")
tf("Der Satz „Ya he leído el artículo“ steht im pretérito perfecto.", True,
   "Richtig. he leído = he + Partizip. ya ist ein typisches Signalwort.")
mc("Welche Konstruktion ist richtig für „Das Foto wurde von Tausenden Menschen geteilt“?", ["La foto fue compartida por miles de personas.", "La foto fue compartido por miles de personas.",
                                                                                           "La foto es compartiendo por miles de personas.", "La foto se fue compartida miles de personas."], 0,
   "ser + Partizip: Das Partizip richtet sich nach dem Subjekt (la foto → compartida).")
cloze("Setze ins Passiv: Los periodistas publicaron la noticia. → La noticia ___ por los periodistas.", [["fue publicada"]],
      "ser (indefinido) + Partizip (weiblich Singular) + por + Handelnde.", strict=True)
es("Übersetze: Die Nachricht wurde schnell im Internet verbreitet.", ["La noticia se difundió rápidamente en internet.", "La noticia fue difundida rápidamente en internet.",
                                                                    "La noticia se difundió rápido en internet.", "La noticia fue difundida rápido en internet.",
                                                                    "La noticia se difundió rápidamente por internet.", "La noticia fue difundida rápidamente por internet.",
                                                                    "La noticia se difundió rápido por internet.", "La noticia fue difundida rápido por internet.",
                                                                    "La noticia se extendió rápidamente por internet.", "La noticia se extendió rápidamente en internet.",
                                                                    "La noticia se propagó rápidamente en internet.", "La noticia se propagó rápidamente por internet.",
                                                                    "La noticia se difundió rápidamente por la red.", "La noticia se difundió rápidamente en la red."],
   "Passiv: fue difundida oder se difundió. Beachte die Endung -ida (weiblich).", strict=True)
mc("Was ist künstliche Intelligenz auf Spanisch?", ["la inteligencia artificial (IA)", "el internet de las cosas", "la realidad aumentada", "el aprendizaje de idiomas"], 0,
   "IA = inteligencia artificial. Sie bietet Chancen (ayuda para traducir, aprender), aber auch Risiken (desinformación, privacidad).")
match("Ordne Chancen und Risiken zu.", [["la oportunidad", "die Chance"], ["el riesgo", "das Risiko"], ["la responsabilidad", "die Verantwortung"],
                                      ["la seguridad", "die Sicherheit"], ["el control", "die Kontrolle"]],
      "Nomen auf -dad sind weiblich: la responsabilidad, la seguridad, la privacidad.")
mc("Welche Aussage passt zu einem sinnvollen Umgang mit KI?", ["Man prüft Ergebnisse kritisch, bevor man sie benutzt.", "Man vertraut jedem Ergebnis blind.",
                                                             "Man verbietet alle Technik.", "Man gibt private Daten ungeprüft ein."], 0,
   "Medienkompetenz (competencia mediática) heißt: nutzen, prüfen, verantwortungsvoll handeln.")
cloze("Ergänze mit „que“ oder „lo que“: Me preocupa ___ la gente comparta tantos datos. ___ más me gusta de internet es la posibilidad de aprender.",
      [["que"], ["Lo que"]],
      "me preocupa que + Subjuntivo; lo que = das, was.", strict=True)
cloze("Ergänze den subjuntivo: Me alegra que mis amigos me ___ (escribir) por la noche. Es una pena que algunos ___ (perder) el contacto personal.",
      [["escriban"], ["pierdan"]],
      "Gefühle (alegrarse, es una pena que) + Subjuntivo: escriban, pierdan (e → ie).", strict=True)
mc("Welche Wendung bedeutet „einerseits … andererseits“?", ["por un lado … por otro lado", "en primer … en segundo", "antes … después", "aquí … allí"], 0,
   "por un lado … por otro (lado) stellt zwei Seiten einer Frage gegenüber.")
tf("Man kann die Meinung eines Textes mit „Según el autor, …“ wiedergeben.", True,
   "Richtig. según + Nomen = laut. Auch: de acuerdo con.")
es("Übersetze: Laut einer Studie verbringen Jugendliche drei Stunden pro Tag im Internet.", ["Según un estudio, los jóvenes pasan tres horas al día en internet.",
                                                                                           "Según un estudio, los adolescentes pasan tres horas al día en internet.",
                                                                                           "Según un estudio, los jóvenes pasan tres horas al día conectados.",
                                                                                           "Según un estudio, los jóvenes pasan tres horas diarias en internet.",
                                                                                           "Según un estudio, los adolescentes pasan tres horas diarias en internet.",
                                                                                           "De acuerdo con un estudio, los jóvenes pasan tres horas al día en internet.",
                                                                                           "De acuerdo con un estudio, los adolescentes pasan tres horas al día en internet."],
   "pasar tiempo en = Zeit verbringen. al día = pro Tag.", strict=True)
mc("Welcher Satz ist eine passende Sprachmittlung für „Im Netz gelten dieselben Regeln wie im echten Leben“?", ["En internet se aplican las mismas reglas que en la vida real.",
                                                                                                              "Internet no tiene reglas.", "La vida real no tiene reglas.",
                                                                                                              "Las reglas son solo para adultos."], 0,
   "Bei der Sprachmittlung gibst du den Sinn sinngemäß wieder, nicht Wort für Wort.")
mc("Wie nennt man jemanden, der Beiträge für ein Medium schreibt?", ["el/la periodista", "el/la peluquero/a", "el/la panadero/a", "el/la piloto"], 0,
   "periodista bleibt in der Form gleich: el periodista, la periodista.")
es("Wie heißt „Nachrichten (im Fernsehen)“ auf Spanisch? Schreib mit Artikel (Plural).", ["las noticias", "los informativos", "los telediarios"],
   "las noticias = Nachrichten (Plural); el telediario = Tagesschau in Spanien.", strict=True)
mc("Was bedeutet „viral“ in „un vídeo viral“?", ["Es verbreitet sich sehr schnell im Netz.", "Es ist verboten.", "Es ist alt.", "Es ist kostenlos."], 0,
   "viral = sich rasant verbreitend (wie ein Virus).")
mc("Welches Verb bedeutet „löschen“?", ["borrar", "bajar", "buscar", "abrir"], 0,
   "borrar = löschen; bajar = herunterladen; abrir = öffnen; buscar = suchen.")
match("Ordne Handlungen im Netz zu.", [["descargar", "herunterladen"], ["compartir", "teilen"], ["borrar", "löschen"], ["buscar", "suchen"], ["guardar", "speichern"]],
      "Wichtige Verben für die Arbeit am Computer.")
cloze("Ergänze das Gerundio: Estoy ___ (buscar) información. Ella está ___ (escribir) un correo. Estamos ___ (leer) un artículo.",
      [["buscando"], ["escribiendo"], ["leyendo"]],
      "-ar → -ando; -er/-ir → -iendo; leer → leyendo.", strict=True)
tf("Das Wort „el correo electrónico“ bedeutet E-Mail.", True, "Richtig. Kurz: el correo oder el e-mail.")
mc("Welche Antwort passt? „¿Para qué usas internet?“", ["Lo uso para buscar información y hablar con amigos.", "Lo uso por la lluvia.", "Lo uso con mi hermano mayor ayer.", "Lo uso de manzana."], 0,
   "¿Para qué? fragt nach dem Zweck, die Antwort beginnt mit para + Infinitiv.")
free("Schreibe 8–10 Sätze: „¿Qué ventajas y riesgos tienen las redes sociales para los jóvenes?“ Benutze mindestens zwei Konnektoren, "
     "einen Satz mit Subjuntivo (z. B. es importante que …) und einen Satz im Passiv.",
     "Por un lado, las redes sociales permiten mantener el contacto con amigos de todo el mundo. Además, se pueden compartir ideas y "
     "aprender cosas nuevas. Por otro lado, muchas fotos son compartidas sin permiso y los datos personales pueden usarse mal. "
     "Es importante que los jóvenes lean las condiciones de uso y que protejan su privacidad. Aunque es divertido tener muchos seguidores, "
     "no hay que olvidar la vida real. En conclusión, las redes pueden ser útiles si las usamos con responsabilidad.",
     ["Vorteile und Risiken", "mindestens zwei Konnektoren", "Subjuntivo korrekt", "Passiv oder passivisches se", "klares Fazit"])


def main(out):
    for t in T:
        if t["format"] == "match":
            assert len({p[1] for p in t["pairs"]}) == len(t["pairs"]), t["id"]
    qs = [json.dumps({k: v for k, v in t.items() if k not in ("id", "explain", "hint")}, sort_keys=True) for t in T]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    pack = {"subject": "spanisch", "version": 1, "title": "Spanisch Klasse 6 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Spanisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Wiederholung aus Klasse 6; Klassenstufen 7 bis 10; Qualifikationsphase (Klassenstufen 11/12)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
