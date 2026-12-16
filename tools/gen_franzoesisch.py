"""Erzeugt mathewelt/backend/mathewelt/packs/franzoesisch.json (Französisch, Gymnasium Thüringen, Klasse 6 bis 10).

Aufruf: python tools/gen_franzoesisch.py mathewelt/backend/mathewelt/packs/franzoesisch.json

Grundlage ist der Lehrplan Französisch Gymnasium Thüringen (Erprobungsfassung, Stand 07.09.2026). Französisch wird
dort als erste Fremdsprache im deutsch-französisch bilingualen Zug ab Klasse 5 und als zweite Fremdsprache ab
Klasse 6 unterrichtet. Dieses Paket folgt der zweiten Fremdsprache (Kapitel 3): Themenfelder (3.5.1: Persönliches,
Alltag, Schule, Wohn- und Lebensraum, Natur und Umwelt, Lebensweise, Frankreich und Frankophonie) und die Tabelle
„Sprachliche Mittel, Klassenstufe 7/8“ (passé composé, futur proche, Possessivbegleiter, Komparativ und Superlativ,
Objekt- und Relativpronomen). Zwei Themen wiederholen Klasse 6 (Artikel, Plural, Zahlen, Präsens, ne … pas,
est-ce que). Klasse 9/10 folgt den Tabellen „Klassenstufe 9“ und „Klassenstufe 10“ (imparfait und plus-que-parfait,
futur simple, conditionnel, si-Sätze Typ I und II, subjonctif nach il faut que / il est important que, Relativsätze mit
dont und lequel, mise en relief, Inversionsfrage, indirekte Frage und Rede, Konnektoren zum Argumentieren) und den
Themenfeldern Medien sowie Geschichte und Gegenwart. Alle Sätze sind für Lernorbit selbst geschrieben.

Französische Antworten nutzen exact=True (keine Tippfehler-Toleranz). variants() ergänzt dabei:
- den ersten Buchstaben groß und klein (Satzanfang zählt nicht),
- Antworten ohne ? ! am Ende und mit/ohne Leerzeichen davor,
- ' und ’ als Apostroph, oe statt œ,
- eine Schreibweise ohne Akzent, außer der Akzent ist Lernziel (strict=True: Vokabeln, Verbformen, Partizipien,
  à/a, où/ou). Das ç bleibt immer Pflicht.
"""
import json
import sys
import unicodedata

T = []
cur = {"topic": None, "n": 0}

_ACC = str.maketrans("áàâäéèêëíìîïóòôöúùûüÿÁÀÂÉÈÊËÎÏÔÛÙ", "aaaaeeeeiiiioooouuuuyAAAEEEEIIOUU")


def variants(answers, strict=False):
    out = []

    def push(x):
        x = x.strip()
        if x and x not in out:
            out.append(x)

    for a in answers:
        a = unicodedata.normalize("NFC", a).strip()
        base = a.rstrip("?!. ").strip()
        forms = [a, base]
        if a.endswith("?"):
            forms += [base + "?", base + " ?"]
        if a.endswith("!"):
            forms += [base + "!", base + " !"]
        if not strict:
            forms += [f.translate(_ACC) for f in forms]
        more = []
        for f in forms:
            more.append(f)
            more.append(f.replace("'", "’"))
            more.append(f.replace("’", "'"))
            more.append(f.replace("œ", "oe").replace("’", "'"))
            more.append(f.replace("œ", "oe").replace("'", "’"))
        for f in more:
            push(f)
            if f:
                push(f[0].upper() + f[1:])
                push(f[0].lower() + f[1:])
    return out


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", text=None, **kw):
    cur["n"] += 1
    t = {"id": f"fra-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


def fr(q, answers, explain, hint="", text=None, strict=False):
    """Französische Antwort: Schreibweise zählt."""
    add("short", q, explain, hint, text, answers=variants(answers, strict), exact=True)


def cloze(q, gaps, explain, hint="", text=None, strict=True):
    gaps = [variants(g, strict) for g in gaps]
    add("cloze", q, explain, hint, text, gaps=gaps, exact=True)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"fra-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


def _has_art(s):
    return s.split()[0] in ("le", "la", "les") or s.startswith("l'")


def vocab(words, tip="Lerne Nomen immer mit Artikel, dann weißt du das Genus."):
    """Vokabelliste [(französisch, deutsch, [deutsche Alternativen])]: abwechselnd Deutsch→Französisch (Akzente zählen)
    und Französisch→Deutsch, dazu Zuordnungen in Fünfergruppen."""
    for i, (s, d, alt) in enumerate(words):
        if i % 2 == 0:
            fr(f"Wie heißt „{d}“ auf Französisch?" + (" Schreib den Artikel mit." if _has_art(s) else ""),
               [s], f"„{d}“ heißt auf Französisch „{s}“." + (" Achte auf die Akzente." if s != s.translate(_ACC) else ""),
               tip, strict=True)
        else:
            short(f"Was bedeutet „{s}“ auf Deutsch?", [d] + alt, f"„{s}“ bedeutet „{d}“.")
    for k in range(0, len(words) - 2, 5):
        grp = words[k:k + 5]
        if len(grp) >= 3:
            match(f"Wortschatz, Teil {k // 5 + 1}: Ordne die französischen Wörter ihrer deutschen Bedeutung zu.",
                  [[s, d] for s, d, _ in grp], "Sprich die Wörter laut, wenn du sie lernst, und lerne sie mit Artikel.")


W6 = "Wiederholung aus Klasse 6 (erstes Lernjahr). Der Lehrplan baut in Klasse 7/8 darauf auf."
TOPICS = [
    {"id": "bases", "name": "Begrüßen, Artikel, Plural und Zahlen", "grade": "6", "note": W6},
    {"id": "present", "name": "Präsens: -er-Verben, être, avoir, aller, faire; ne … pas und Fragen", "grade": "6", "note": W6},
    {"id": "famille", "name": "Persönliches: Familie, Aussehen und Possessivbegleiter", "grade": "7/8"},
    {"id": "ecole", "name": "Schule, Uhrzeit und Schule in Frankreich", "grade": "7/8"},
    {"id": "loisirs", "name": "Freizeit, Hobbys und Verben auf -ir und -re", "grade": "7/8"},
    {"id": "manger", "name": "Essen, Einkaufen und Teilungsartikel", "grade": "7/8"},
    {"id": "ville", "name": "Wohnort, Stadt, Weg und Wetter", "grade": "7/8"},
    {"id": "futur", "name": "Pläne: futur composé (aller + Infinitiv)", "grade": "7/8"},
    {"id": "passe", "name": "Vergangenheit: passé composé mit avoir und être", "grade": "7/8"},
    {"id": "pronoms", "name": "Objektpronomen und Relativpronomen", "grade": "7/8"},
    {"id": "adjectifs", "name": "Adjektive: Angleichung, Komparativ und Superlativ", "grade": "7/8"},
    {"id": "france", "name": "Landeskunde: Frankreich und Frankophonie", "grade": "7/8"},
    {"id": "recit", "name": "Erzählen in der Vergangenheit: imparfait, passé composé und plus-que-parfait", "grade": "9/10"},
    {"id": "futur_simple", "name": "Zukunft: futur simple und si-Sätze (Typ I)", "grade": "9"},
    {"id": "conditionnel", "name": "Wünsche, Vorschläge und Hypothesen: conditionnel und si-Sätze (Typ II)", "grade": "9/10"},
    {"id": "subjonctif", "name": "subjonctif présent: il faut que, Wünsche und Gefühle", "grade": "10"},
    {"id": "pronoms_plus", "name": "Pronomen y und en, Relativpronomen dont und lequel, mise en relief", "grade": "9/10"},
    {"id": "discours", "name": "Fragen und Wiedergabe: Inversionsfrage, indirekte Frage und indirekte Rede", "grade": "9/10"},
    {"id": "medias", "name": "Medien, soziale Netzwerke und KI: Meinung äußern und argumentieren", "grade": "9/10"},
    {"id": "histoire", "name": "Geschichte und Gegenwart: Revolution, Résistance, Dekolonisation, Deutschland und Frankreich in Europa",
     "grade": "9/10"},
    {"id": "modes_vie", "name": "Modes de vie en transformation: Beziehungen, Engagement, Wohnen, Weltbild; subjonctif, gérondif, Passiv", "grade": "11/12"},
    {"id": "valeurs", "name": "Valeurs: Menschenrechte, Laizität, Migration und Integration; subjonctif nach Meinungsausdrücken", "grade": "11/12"},
    {"id": "franco_allemand", "name": "La France et l'Allemagne au cœur de l'Europe: Versöhnung, Einigung, Persönlichkeiten", "grade": "11/12"},
    {"id": "francophonie", "name": "La France et la francophonie: Regionen, Frankophonie, koloniales Erbe, politisches System", "grade": "11/12"},
    {"id": "individu", "name": "L'individu dans la société: Traditionen, Kunst, Musik, Literatur und Sport; si-Sätze Typ III", "grade": "11/12"},
    {"id": "travail", "name": "Le monde du travail: Berufsorientierung, Bewerbung, Arbeitsmarkt, Arbeitsbedingungen; conditionnel und si-Sätze", "grade": "11/12"},
    {"id": "medias_num", "name": "Les médias: Rolle der Medien, Desinformation, Datenschutz, KI und soziale Netzwerke", "grade": "11/12"},
    {"id": "mondialisation", "name": "Les enjeux de la mondialisation: Klimawandel, Nachhaltigkeit, Umwelt und Globalisierung", "grade": "11/12"},
    # @@TOP@@
]

# ------------------------------------------------------------------ Grundlagen (Klasse 6)
topic("bases")
vocab([
    ("le livre", "das Buch", ["Buch"]), ("la table", "der Tisch", []), ("le stylo", "der Kugelschreiber", ["der Kuli", "der Stift", "Füller"]),
    ("la fenêtre", "das Fenster", []), ("le cahier", "das Heft", []),
    ("la porte", "die Tür", ["die Tuer"]), ("l'ami", "der Freund", []), ("la maison", "das Haus", []),
    ("le chat", "die Katze", ["der Kater"]), ("le chien", "der Hund", []),
    ("la chaise", "der Stuhl", []), ("l'école", "die Schule", []), ("le garçon", "der Junge", []),
    ("la fille", "das Mädchen", ["die Tochter"]), ("le vélo", "das Fahrrad", ["das Rad"]),
    ("le sac", "die Tasche", ["der Rucksack", "die Schultasche"]), ("la photo", "das Foto", []),
    ("le jardin", "der Garten", []), ("la voiture", "das Auto", ["der Wagen"]), ("la musique", "die Musik", []),
])
mc("Wie begrüßt du deine Lehrerin am Morgen höflich?", ["Bonjour, madame.", "Salut !", "Coucou !", "Bonne nuit, madame."], 0,
   "Erwachsene, die man siezt, begrüßt man mit „Bonjour, madame/monsieur“. „Salut“ und „Coucou“ sagt man zu Freunden.")
mc("Was sagst du zum Abschied?", ["Au revoir !", "Bonjour !", "Merci !", "Pardon !"], 0, "„Au revoir“ heißt „Auf Wiedersehen“.")
tf("Mit „tu“ spricht man Freunde und Familie an, mit „vous“ Erwachsene, die man siezt.", True,
   "Richtig. „vous“ ist außerdem die Form für mehrere Personen (ihr).")
fr("Übersetze: Wie heißt du?", ["Comment tu t'appelles ?", "Tu t'appelles comment ?", "Comment t'appelles-tu ?"],
   "s'appeler: je m'appelle, tu t'appelles.", "s'appeler")
fr("Übersetze: Ich heiße Lea.", ["Je m'appelle Lea.", "Je m'appelle Léa."], "Je m'appelle … = Ich heiße …", "s'appeler")
fr("Übersetze: Wie alt bist du?", ["Tu as quel âge ?", "Quel âge as-tu ?", "Quel âge tu as ?"],
   "Im Französischen „hat“ man sein Alter: avoir … ans.", "avoir")
match("Ordne die Ausdrücke ihrer Bedeutung zu.", [["Bonjour", "Guten Tag"], ["Salut", "Hallo"], ["Au revoir", "Auf Wiedersehen"],
                                                  ["Merci", "Danke"], ["S'il te plaît", "Bitte (zu jemandem, den man duzt)"]],
      "Zu Erwachsenen, die man siezt, sagt man „s'il vous plaît“.")
mc("„Ça va ?“ bedeutet …", ["Wie geht's?", "Wie heißt du?", "Wo wohnst du?", "Wie alt bist du?"], 0,
   "Antworten: Ça va bien, merci. / Ça va. / Bof, ça ne va pas.")
mc("Welcher Artikel passt? ___ livre", ["le", "la", "les", "l'"], 0, "livre ist maskulin: le livre.")
mc("Welcher Artikel passt? ___ école", ["l'", "le", "la", "les"], 0,
   "Vor Vokal oder stummem h werden le und la zu l' (Elision): l'école, l'hôtel.", "Achte auf den ersten Buchstaben.")
mc("Welcher unbestimmte Artikel passt? ___ maison", ["une", "un", "des", "la"], 0, "maison ist feminin: une maison.")
cloze("Ergänze die unbestimmten Artikel: J'ai ___ chien et ___ tortue.", [["un"], ["une"]],
      "le chien → un chien (maskulin), la tortue → une tortue (feminin).")
tf("Im Französischen gibt es nur zwei Genera: maskulin und feminin.", True, "Richtig. Ein Neutrum wie „das“ gibt es nicht.")
tf("„le soleil“ ist im Französischen maskulin, obwohl es im Deutschen „die Sonne“ heißt.", True,
   "Richtig. Das Genus stimmt oft nicht mit dem Deutschen überein. Lerne deshalb immer den Artikel mit.")
mc("Was ist der Plural von „le livre“?", ["les livres", "les livre", "la livres", "des livre"], 0,
   "Artikel les und Plural-s am Nomen.")
fr("Bilde den Plural: le cheval", ["les chevaux"], "Nomen auf -al bilden den Plural meist auf -aux: le cheval → les chevaux.",
   "Endung -al", strict=True)
fr("Bilde den Plural: le gâteau", ["les gâteaux"], "Nomen auf -eau bekommen im Plural ein -x: les gâteaux.", strict=True)
fr("Bilde den Plural: un jeu", ["des jeux"], "Nomen auf -eu bekommen im Plural ein -x: des jeux. un → des.", strict=True)
fr("Bilde den Plural: le nez", ["les nez"], "Nomen auf -s, -x oder -z bleiben im Plural gleich: le nez → les nez.", strict=True)
tf("Das Plural-s am Nomen hört man beim Sprechen meistens nicht.", True,
   "Richtig. Man hört den Plural am Artikel: le livre [lə] – les livres [le].")
mc("Was ist der Plural von „un ami“?", ["des amis", "les ami", "des ami", "un amis"], 0, "un/une → des, dazu -s am Nomen.")
multi("Welche Nomen sind feminin?", ["la table", "la fenêtre", "le stylo", "la maison", "le jardin"], [0, 1, 3],
      "Feminine Nomen erkennt man am Artikel la/une.")
for n, w, alt in [(11, "onze", []), (15, "quinze", []), (17, "dix-sept", []), (21, "vingt et un", ["vingt-et-un"]),
                  (70, "soixante-dix", []), (80, "quatre-vingts", []), (90, "quatre-vingt-dix", []),
                  (71, "soixante et onze", ["soixante-et-onze"])]:
    fr(f"Schreib die Zahl {n} auf Französisch aus.", [w] + alt,
       f"{n} = {w}." + (" Ab 70 rechnet man: 60 + 10, 4 × 20 …" if n >= 70 else ""),
       "Bindestriche zwischen den Zahlwörtern unter 100, außer bei „et“." if n > 16 else "")
mc("Welche Zahl ist „quatre-vingt-dix-neuf“?", ["99", "89", "79", "94"], 0, "quatre-vingt-dix-neuf = 4 × 20 + 10 + 9 = 99.")
match("Ordne die Zahlen zu.", [["douze", "12"], ["seize", "16"], ["trente", "30"], ["cinquante", "50"], ["soixante", "60"]],
      "Die Zehner: dix, vingt, trente, quarante, cinquante, soixante.")
mc("Welche Form passt? „… des élèves de la classe 7b.“", ["Ce sont", "C'est", "Il est", "Elle est"], 0,
   "Vor einem Plural (des élèves) steht „ce sont“, vor einem Singular „c'est“.")
order("Bring das Gespräch in die richtige Reihenfolge.",
      ["Salut, je m'appelle Ben. Et toi ?", "Moi, c'est Mia. Ça va ?", "Ça va bien, merci. Et toi ?", "Très bien ! Au revoir, Ben !"],
      "Zuerst stellt man sich vor, dann fragt man nach dem Befinden, am Ende verabschiedet man sich.")
fr("Übersetze: Danke schön!", ["Merci beaucoup !"], "Danke schön = merci beaucoup (wörtlich: danke viel).")
mc("Was bedeutet „Il y a un chat dans le jardin.“?", ["Im Garten ist eine Katze.", "Die Katze ist ein Garten.",
                                                       "Ich habe eine Katze im Garten.", "Die Katze geht in den Garten."], 0,
   "il y a = es gibt / da ist.")
free("Stell dich auf Französisch vor: Name, Alter, Wohnort und etwas, das du gern machst (4–5 Sätze).",
     "Bonjour ! Je m'appelle Jonas. J'ai treize ans. J'habite à Jena, en Allemagne. J'aime le foot et la musique.",
     ["Name mit je m'appelle", "Alter mit avoir … ans", "Wohnort mit j'habite à", "eine Vorliebe mit j'aime", "Verben richtig konjugiert"])

# ------------------------------------------------------------------ Präsens (Klasse 6)
topic("present")
for pron, inf, form, ex in [
    ("je", "parler", "parle", "-er-Verben: je -e, tu -es, il -e, nous -ons, vous -ez, ils -ent."),
    ("tu", "jouer", "joues", "tu-Form der -er-Verben: -es (stumm)."),
    ("il", "regarder", "regarde", "il/elle/on-Form: -e."),
    ("nous", "habiter", "habitons", "nous-Form: -ons."),
    ("vous", "aimer", "aimez", "vous-Form: -ez."),
    ("elles", "chanter", "chantent", "ils/elles-Form: -ent (stumm)."),
    ("nous", "manger", "mangeons", "Bei manger bleibt das e vor -ons, damit das g weich ausgesprochen wird: nous mangeons."),
    ("nous", "commencer", "commençons", "Bei commencer wird c vor o zu ç, damit es wie [s] klingt: nous commençons."),
    ("ils", "travailler", "travaillent", "ils/elles-Form: -ent, das man nicht spricht."),
    ("tu", "être", "es", "être: je suis, tu es, il est, nous sommes, vous êtes, ils sont."),
    ("nous", "être", "sommes", "être: nous sommes."),
    ("vous", "être", "êtes", "être: vous êtes – mit Akzent."),
    ("ils", "être", "sont", "être: ils sont."),
    ("tu", "avoir", "as", "avoir: j'ai, tu as, il a, nous avons, vous avez, ils ont."),
    ("nous", "avoir", "avons", "avoir: nous avons."),
    ("elles", "avoir", "ont", "avoir: elles ont."),
    ("je", "aller", "vais", "aller: je vais, tu vas, il va, nous allons, vous allez, ils vont."),
    ("il", "aller", "va", "aller: il va."),
    ("vous", "aller", "allez", "aller: vous allez."),
    ("ils", "aller", "vont", "aller: ils vont."),
    ("je", "faire", "fais", "faire: je fais, tu fais, il fait, nous faisons, vous faites, ils font."),
    ("nous", "faire", "faisons", "faire: nous faisons."),
    ("vous", "faire", "faites", "faire: vous faites (nicht „faisez“)."),
    ("elles", "faire", "font", "faire: elles font."),
]:
    cloze(f"Setze die richtige Präsensform ein: {pron} ___ ({inf})", [[form]], ex, "Achte auf die Person.")
fr("Verneine: Je joue au foot.", ["Je ne joue pas au foot."], "ne vor das konjugierte Verb, pas dahinter.", "ne … pas")
fr("Verneine: Elle aime le café.", ["Elle n'aime pas le café."], "Vor Vokal wird ne zu n': elle n'aime pas.", "ne … pas")
fr("Verneine: Nous sommes à Paris.", ["Nous ne sommes pas à Paris."], "ne … pas umschließt das konjugierte Verb.", strict=True)
fr("Verneine: J'ai un frère.", ["Je n'ai pas de frère."], "Nach der Verneinung wird un/une/des zu de (d'): Je n'ai pas de frère.",
   "Was passiert mit „un“?")
mc("Wo stehen „ne“ und „pas“ im Präsens?", ["ne vor, pas nach dem konjugierten Verb", "beide vor dem Verb", "beide nach dem Verb",
                                             "ne nach, pas vor dem Verb"], 0, "Je ne parle pas. – ne und pas umschließen das Verb.")
tf("Vor einem Vokal wird „ne“ zu „n'“.", True, "Richtig: Je n'habite pas à Paris.")
tf("„Je n'ai pas un chien.“ ist die richtige Verneinung von „J'ai un chien.“", False,
   "Falsch. Nach pas wird un zu de: Je n'ai pas de chien.")
fr("Mach eine Frage mit „est-ce que“: Tu aimes le sport.", ["Est-ce que tu aimes le sport ?"],
   "est-ce que steht vor dem Aussagesatz, die Wortstellung bleibt gleich.", "Est-ce que …")
fr("Mach eine Frage mit „est-ce que“: Il habite à Lyon.", ["Est-ce qu'il habite à Lyon ?"],
   "Vor il/elle wird que zu qu': Est-ce qu'il …", "Elision", strict=True)
mc("Welche Frage ist richtig?", ["Est-ce que tu as un chat ?", "Est-ce tu as un chat ?", "Que est-ce tu as un chat ?",
                                 "Est-ce que as-tu un chat ?"], 0, "Est-ce que + Subjekt + Verb.")
match("Ordne die Fragewörter zu.", [["qui", "wer"], ["où", "wo"], ["quand", "wann"], ["pourquoi", "warum"], ["comment", "wie"]],
      "Fragewörter kann man mit est-ce que verbinden: Où est-ce que tu habites ?")
cloze("Ergänze das Fragewort: ___ est-ce que tu habites ? – À Erfurt.", [["Où"]],
      "Nach dem Ort fragt man mit „où“ (mit Akzent!). „ou“ ohne Akzent heißt „oder“.", "Akzent beachten")
tf("„ou“ ohne Akzent bedeutet „oder“, „où“ mit Akzent bedeutet „wo“.", True, "Richtig. Hier ist der Akzent bedeutungsunterscheidend.")
mc("Was bedeutet „Ils font du vélo.“?", ["Sie fahren Fahrrad.", "Sie haben ein Fahrrad.", "Sie kaufen ein Fahrrad.",
                                          "Sie reparieren das Fahrrad."], 0, "faire du vélo = Fahrrad fahren.")
match("Ordne die Formen von être zu.", [["je", "suis"], ["tu", "es"], ["il", "est"], ["nous", "sommes"], ["vous", "êtes"]],
      "être ist unregelmäßig. Diese Formen musst du auswendig lernen.")
match("Ordne die Formen von aller zu.", [["je", "vais"], ["tu", "vas"], ["nous", "allons"], ["vous", "allez"], ["ils", "vont"]],
      "aller ist unregelmäßig, obwohl es auf -er endet.")
order("Bring die Wörter in die richtige Reihenfolge.", ["Nous", "ne", "regardons", "pas", "la télé"],
      "Subjekt – ne – Verb – pas – Ergänzung.")
fr("Übersetze: Wir gehen ins Kino.", ["Nous allons au cinéma.", "On va au cinéma."], "à + le cinéma → au cinéma.", "aller à")
fr("Übersetze: Ich habe Hunger.", ["J'ai faim."], "Im Französischen „hat“ man Hunger: avoir faim.")
tf("„J'ai douze ans.“ heißt „Ich bin zwölf Jahre alt.“", True, "Richtig. Das Alter gibt man mit avoir an.")
mc("Welche Form passt? „Vous ___ français ?“ (être)", ["êtes", "es", "sont", "est"], 0, "être: vous êtes.")
multi("Welche Formen gehören zu „faire“?", ["fais", "font", "faites", "vont", "sont"], [0, 1, 2],
      "vont gehört zu aller, sont zu être.")
mc("Was bedeutet „On regarde un film ?“", ["Schauen wir einen Film?", "Man darf keinen Film schauen.", "Er schaut einen Film.",
                                          "Habt ihr einen Film geschaut?"], 0,
   "„on“ bedeutet in der Umgangssprache oft „wir“. Das Verb steht in der il-Form.")
free("Beschreibe deinen Nachmittag auf Französisch in 4 Sätzen im Präsens. Benutze mindestens einmal ne … pas.",
     "L'après-midi, je rentre à la maison. Je fais mes devoirs. Après, je joue au foot avec Ben. Je ne regarde pas la télé.",
     ["vier Sätze im Präsens", "Verben richtig konjugiert", "ne … pas richtig gesetzt"])

# ------------------------------------------------------------------ Familie und Personen
topic("famille")
vocab([
    ("le père", "der Vater", ["Papa"]), ("la mère", "die Mutter", ["Mama"]), ("le frère", "der Bruder", []),
    ("la sœur", "die Schwester", []), ("le grand-père", "der Großvater", ["der Opa", "Grossvater"]),
    ("la grand-mère", "die Großmutter", ["die Oma", "Grossmutter"]), ("l'oncle", "der Onkel", []), ("la tante", "die Tante", []),
    ("le cousin", "der Cousin", ["der Vetter"]), ("la cousine", "die Cousine", ["die Kusine"]),
    ("les parents", "die Eltern", []), ("l'enfant", "das Kind", []), ("le fils", "der Sohn", []),
    ("la fille", "die Tochter", ["das Mädchen"]), ("les cheveux", "die Haare", ["Haar"]),
    ("les yeux", "die Augen", []), ("grand", "groß", []), ("petit", "klein", []), ("drôle", "lustig", ["witzig", "komisch"]),
    ("timide", "schüchtern", []),
])
cloze("Ergänze den Possessivbegleiter: C'est ___ sœur. (meine)", [["ma"]], "sœur ist feminin: ma sœur.", "Genus des Nomens")
cloze("Ergänze den Possessivbegleiter: C'est ___ amie Lea. (meine)", [["mon"]],
      "Vor einem femininen Nomen mit Vokal steht mon statt ma: mon amie. So bleibt es gut aussprechbar.", "Vokal am Anfang")
cloze("Ergänze: C'est ___ frère. (sein)", [["son"]], "frère ist maskulin: son frère.")
cloze("Ergänze: C'est ___ mère. (ihre, von Mia)", [["sa"]],
      "Im Französischen richtet sich der Begleiter nach dem Nomen, nicht nach dem Besitzer: sa mère = seine oder ihre Mutter.")
cloze("Ergänze: Ce sont ___ parents. (unsere)", [["nos"]], "notre (Singular), nos (Plural).")
cloze("Ergänze: C'est ___ chien ? (euer)", [["votre"]], "votre (Singular), vos (Plural).")
cloze("Ergänze: Ben et Jonas aiment ___ grands-parents. (ihre)", [["leurs"]], "leur (Singular), leurs (Plural), wenn es mehrere Besitzer sind.")
cloze("Ergänze: Ben parle avec ___ école. (seine)", [["son"]], "école ist feminin, beginnt aber mit Vokal: son école.")
tf("„sa“ kann „sein“ oder „ihr“ bedeuten, je nachdem, wem etwas gehört.", True,
   "Richtig. sa mère = seine Mutter oder ihre Mutter. Nur das Genus des Nomens (mère: feminin) zählt.")
match("Ordne die Possessivbegleiter zu.", [["mon", "mein (vor maskulinem Nomen)"], ["ma", "meine (vor femininem Nomen)"],
                                           ["mes", "meine (Plural)"], ["notre", "unser/unsere (ein Gegenstand)"],
                                           ["leurs", "ihre (mehrere Besitzer, Plural)"]],
      "Die Begleiter richten sich nach Genus und Zahl des Nomens.")
for m, f in [("grand", "grande"), ("petit", "petite"), ("gentil", "gentille"), ("sportif", "sportive"),
             ("heureux", "heureuse"), ("beau", "belle")]:
    fr(f"Wie heißt die feminine Form von „{m}“?", [f], f"{m} → {f}.", "Endung beachten", strict=True)
cloze("Ergänze das Adjektiv in der richtigen Form: Ma sœur est ___ . (grand)", [["grande"]], "sœur ist feminin: grande.")
cloze("Ergänze das Adjektiv in der richtigen Form: Mes frères sont ___ . (petit)", [["petits"]], "Plural maskulin: petits.")
mc("Wie sagt man „Sie hat blaue Augen“?", ["Elle a les yeux bleus.", "Elle est les yeux bleus.", "Elle a les bleus yeux.",
                                           "Elle a l'œil bleu."], 0, "avoir les yeux + Farbe. Die Farbe steht hinter dem Nomen.")
mc("Was bedeutet „Il a les cheveux courts et bruns.“?", ["Er hat kurze, braune Haare.", "Er hat lange, braune Haare.",
                                                        "Er hat kurze, blonde Haare.", "Er ist klein und braun."], 0,
   "court = kurz, brun = braun. Haare beschreibt man mit avoir les cheveux …")
fr("Übersetze: Ich habe einen Bruder und zwei Schwestern.", ["J'ai un frère et deux sœurs."], "sœur, Plural sœurs.")
fr("Übersetze: Mein Vater heißt Thomas.", ["Mon père s'appelle Thomas."], "s'appeler: il s'appelle.")
mc("Wer ist „la femme de mon oncle“?", ["meine Tante", "meine Cousine", "meine Oma", "meine Schwester"], 0,
   "la femme = die Frau (Ehefrau). Die Frau meines Onkels ist meine Tante.")
mc("Wer ist „le frère de mon père“?", ["mon oncle", "mon cousin", "mon grand-père", "mon neveu"], 0, "Der Bruder des Vaters ist der Onkel.")
mc("Wer ist „le fils de ma tante“?", ["mon cousin", "mon frère", "mon oncle", "mon fils"], 0, "Der Sohn der Tante ist der Cousin.")
LEA = ("Je m'appelle Lea. J'ai treize ans et j'habite à Weimar avec ma mère, mon beau-père et mon petit frère Jonas. "
       "Jonas a huit ans. Il est drôle, mais un peu bavard. Ma grand-mère habite à Lyon. Elle est très gentille.")
mc("Wie alt ist Jonas?", ["acht Jahre", "dreizehn Jahre", "sechs Jahre", "elf Jahre"], 0, "Jonas a huit ans.", text=LEA)
tf("Lea wohnt bei ihrem Vater.", False, "Falsch. Sie wohnt mit ihrer Mutter, ihrem Stiefvater (beau-père) und ihrem Bruder.", text=LEA)
mc("Wo wohnt Leas Großmutter?", ["in Lyon", "in Weimar", "in Paris", "in Erfurt"], 0, "Ma grand-mère habite à Lyon.", text=LEA)
multi("Wie ist Jonas?", ["lustig", "ein bisschen gesprächig", "schüchtern", "sehr groß"], [0, 1],
      "Il est drôle, mais un peu bavard. bavard = gesprächig, schwatzhaft.", text=LEA)
order("Bring die Wörter in die richtige Reihenfolge.", ["Ma", "cousine", "a", "les", "cheveux", "longs"],
      "Begleiter – Nomen – Verb – Ergänzung. Das Adjektiv longs steht hinter cheveux.")
free("Beschreibe auf Französisch ein Familienmitglied: Name, Alter, Aussehen und Charakter (4–5 Sätze).",
     "Ma tante s'appelle Claire. Elle a trente-cinq ans. Elle est grande et elle a les cheveux longs et bruns. Elle est drôle et très gentille.",
     ["Name und Alter", "Aussehen mit être und avoir", "mindestens zwei Eigenschaften", "Adjektive angeglichen", "Possessivbegleiter richtig"])

# ------------------------------------------------------------------ Schule und Uhrzeit
topic("ecole")
vocab([
    ("la règle", "das Lineal", []), ("la gomme", "der Radiergummi", ["Radierer"]), ("le crayon", "der Bleistift", []),
    ("la trousse", "das Federmäppchen", ["die Federtasche", "das Mäppchen", "Etui"]), ("le cartable", "der Schulranzen", ["der Ranzen"]),
    ("le tableau", "die Tafel", []), ("l'élève", "der Schüler", ["die Schülerin"]), ("le cours", "die Unterrichtsstunde", ["der Unterricht", "die Stunde", "der Kurs"]),
    ("la récré", "die Pause", ["die Hofpause"]), ("les devoirs", "die Hausaufgaben", []),
    ("la cantine", "die Kantine", ["die Mensa", "Schulkantine"]), ("l'emploi du temps", "der Stundenplan", []),
    ("les maths", "Mathe", ["Mathematik"]), ("l'histoire", "Geschichte", ["die Geschichte"]), ("l'anglais", "Englisch", []),
    ("la géo", "Erdkunde", ["Geografie", "Geographie"]), ("le dessin", "Kunst", ["Zeichnen", "das Zeichnen", "die Zeichnung"]),
    ("la matière", "das Schulfach", ["das Fach"]), ("le contrôle", "die Klassenarbeit", ["der Test", "die Arbeit", "die Kontrolle"]),
    ("difficile", "schwierig", ["schwer"]),
], tip="Schulsachen: Lerne sie mit Artikel.")
for clock, ans, ex in [
    ("8:00 Uhr", ["Il est huit heures.", "huit heures"], "Volle Stunde: Il est … heures."),
    ("8:15 Uhr", ["Il est huit heures et quart.", "huit heures et quart", "Il est huit heures quinze.", "huit heures quinze"],
     "Viertel nach: et quart."),
    ("9:30 Uhr", ["Il est neuf heures et demie.", "neuf heures et demie", "Il est neuf heures trente.", "neuf heures trente"],
     "Halb: et demie (nach der Stunde)."),
    ("10:45 Uhr", ["Il est onze heures moins le quart.", "onze heures moins le quart", "Il est dix heures quarante-cinq.",
                   "dix heures quarante-cinq"], "Viertel vor elf: onze heures moins le quart."),
    ("12:00 Uhr mittags", ["Il est midi.", "midi", "Il est douze heures.", "douze heures"], "12 Uhr mittags = midi."),
    ("1:00 Uhr", ["Il est une heure.", "une heure"], "Bei 1 Uhr: une heure (Singular, feminin)."),
    ("7:50 Uhr", ["Il est huit heures moins dix.", "huit heures moins dix", "Il est sept heures cinquante.", "sept heures cinquante"],
     "Zehn vor acht: huit heures moins dix."),
    ("15:20 Uhr", ["Il est quinze heures vingt.", "quinze heures vingt", "Il est trois heures vingt.", "trois heures vingt"],
     "Offiziell zählt man bis 24: quinze heures vingt."),
]:
    fr(f"Wie spät ist es? Schreib die Uhrzeit auf Französisch: {clock}", ans, ex, "Il est … heure(s) …")
mc("Wie spät ist es? „Il est deux heures et demie.“", ["2:30 Uhr", "2:15 Uhr", "1:30 Uhr", "2:45 Uhr"], 0,
   "et demie = halb nach. Achtung: Im Deutschen sagt man „halb drei“.")
mc("Was bedeutet „Le cours commence à quelle heure ?“", ["Um wie viel Uhr beginnt der Unterricht?", "Wie spät ist es?",
                                                       "Wie lange dauert der Unterricht?", "Wann endet die Schule?"], 0,
   "commencer = beginnen, à quelle heure = um wie viel Uhr.")
match("Ordne die Wochentage zu.", [["lundi", "Montag"], ["mardi", "Dienstag"], ["mercredi", "Mittwoch"], ["jeudi", "Donnerstag"],
                                   ["vendredi", "Freitag"]], "Wochentage schreibt man im Französischen klein.")
fr("Wie heißt „Samstag“ auf Französisch?", ["samedi"], "samedi = Samstag. Wochentage schreibt man klein.", strict=True)
fr("Wie heißt „Sonntag“ auf Französisch?", ["dimanche"], "dimanche = Sonntag.", strict=True)
tf("Am collège in Frankreich zählen die Klassen rückwärts: sixième, cinquième, quatrième, troisième.", True,
   "Richtig. Nach der troisième geht es aufs lycée (seconde, première, terminale).")
order("Bring die Klassen des collège in die richtige Reihenfolge (von der ersten bis zur letzten).",
      ["la sixième", "la cinquième", "la quatrième", "la troisième"], "Man beginnt mit der sixième (etwa 11 Jahre).")
mc("Wie heißt die Prüfung am Ende des collège?", ["le brevet", "le bac", "le permis", "la licence"], 0,
   "Das brevet legt man am Ende der troisième ab. Das bac (baccalauréat) ist das Abitur.")
mc("Wie heißt die Schule nach dem collège, die zum bac führt?", ["le lycée", "l'école maternelle", "l'école primaire", "la crèche"], 0,
   "Das lycée dauert drei Jahre und endet mit dem bac.")
tf("In Frankreich gibt es Noten von 0 bis 20, und 20 ist die beste Note.", True, "Richtig. Ab 10 von 20 Punkten hat man bestanden.")
tf("Viele Schülerinnen und Schüler in Frankreich essen mittags in der Schulkantine.", True,
   "Richtig. Der Schultag dauert oft bis 16 oder 17 Uhr, deshalb ist die cantine wichtig.")
multi("Was kann in einer trousse liegen?", ["un crayon", "une gomme", "une règle", "une cantine"], [0, 1, 2],
      "la trousse = das Mäppchen. Die cantine ist die Kantine.")
cloze("Ergänze: À midi, je mange à la ___ .", [["cantine"]], "manger à la cantine = in der Kantine essen.")
mc("Was bedeutet „Ouvrez vos livres !“?", ["Öffnet eure Bücher!", "Schließt eure Bücher!", "Lest den Text!", "Hört zu!"], 0,
   "ouvrir = öffnen. Imperativ mit vous: Ouvrez !")
match("Ordne die Aufforderungen im Unterricht zu.", [["Écoutez !", "Hört zu!"], ["Répétez !", "Sprecht nach!"], ["Lisez !", "Lest!"],
                                                   ["Écrivez !", "Schreibt!"], ["Fermez la porte !", "Macht die Tür zu!"]],
      "Der Imperativ mit vous endet meist auf -ez.")
fr("Wie fragst du deine Lehrerin höflich: „Können Sie das wiederholen?“", ["Vous pouvez répéter, s'il vous plaît ?",
                                                                       "Vous pouvez répéter ?", "Pouvez-vous répéter ?",
                                                                       "Pouvez-vous répéter, s'il vous plaît ?"],
   "pouvoir: vous pouvez. Zu Erwachsenen benutzt man vous.", "pouvoir + répéter")
mc("Was bedeutet „Qu'est-ce que ça veut dire ?“", ["Was bedeutet das?", "Was willst du?", "Wer sagt das?", "Wie sagt man das?"], 0,
   "vouloir dire = bedeuten. Sehr nützlich im Unterricht!")
mc("„Ma matière préférée, c'est l'histoire.“ – Was ist das Lieblingsfach?", ["Geschichte", "Erdkunde", "Englisch", "Kunst"], 0,
   "l'histoire = Geschichte (das Schulfach), préféré = Lieblings-.")
free("Beschreibe auf Französisch deinen Schultag (4–5 Sätze): Wann beginnt die Schule, welche Fächer hast du, was magst du?",
     "Le lundi, l'école commence à sept heures et demie. J'ai maths, anglais et histoire. À midi, je mange à la cantine. "
     "J'aime l'anglais, mais les maths, c'est difficile.",
     ["Uhrzeit richtig", "mindestens drei Schulfächer", "Meinung mit j'aime / c'est …", "Verben im Präsens richtig"])

# ------------------------------------------------------------------ Freizeit
topic("loisirs")
vocab([
    ("le foot", "der Fußball", ["Fussball", "Fußball spielen"]), ("la natation", "das Schwimmen", []), ("la danse", "das Tanzen", ["der Tanz"]),
    ("le jeu vidéo", "das Videospiel", ["Computerspiel", "Konsolenspiel"]), ("la guitare", "die Gitarre", []),
    ("le piano", "das Klavier", ["Piano"]), ("la piscine", "das Schwimmbad", ["das Hallenbad", "das Freibad"]), ("le cinéma", "das Kino", []),
    ("la BD", "der Comic", ["das Comicheft"]), ("le roman", "der Roman", []),
    ("l'équipe", "die Mannschaft", ["das Team"]), ("le week-end", "das Wochenende", []), ("les vacances", "die Ferien", ["der Urlaub"]),
    ("lire", "lesen", []), ("dormir", "schlafen", []),
    ("sortir", "ausgehen", ["rausgehen", "hinausgehen", "weggehen"]), ("choisir", "wählen", ["auswählen", "aussuchen"]),
    ("attendre", "warten", ["erwarten"]), ("finir", "beenden", ["aufhören", "fertig machen", "zu Ende machen"]),
    ("répondre", "antworten", ["beantworten"]),
], tip="Bei Verben lernst du den Infinitiv.")
for pron, inf, form, ex in [
    ("je", "finir", "finis", "finir: je finis, tu finis, il finit, nous finissons, vous finissez, ils finissent."),
    ("nous", "finir", "finissons", "Im Plural bekommen Verben wie finir ein -iss-: nous finissons."),
    ("ils", "choisir", "choisissent", "choisir wie finir: ils choisissent."),
    ("vous", "choisir", "choisissez", "choisir wie finir: vous choisissez."),
    ("tu", "attendre", "attends", "attendre: j'attends, tu attends, il attend, nous attendons, vous attendez, ils attendent."),
    ("il", "attendre", "attend", "Bei -re-Verben hat die il-Form keine Endung: il attend."),
    ("nous", "répondre", "répondons", "répondre: nous répondons."),
    ("elles", "vendre", "vendent", "vendre: elles vendent."),
    ("je", "dormir", "dors", "dormir: je dors, tu dors, il dort, nous dormons, vous dormez, ils dorment."),
    ("ils", "dormir", "dorment", "dormir: ils dorment (ohne -iss-)."),
    ("tu", "sortir", "sors", "sortir: je sors, tu sors, il sort, nous sortons …"),
    ("nous", "partir", "partons", "partir: nous partons (ohne -iss-)."),
    ("je", "lire", "lis", "lire: je lis, tu lis, il lit, nous lisons, vous lisez, ils lisent."),
    ("ils", "lire", "lisent", "lire: ils lisent."),
]:
    cloze(f"Setze die richtige Präsensform ein: {pron} ___ ({inf})", [[form]], ex, "Verb auf -ir oder -re")
cloze("Ergänze: Je joue ___ foot.", [["au"]], "jouer à + le foot → jouer au foot (Sport, Spiele).")
cloze("Ergänze: Elle joue ___ guitare.", [["de la"]], "Bei Instrumenten: jouer de + la guitare → de la guitare.")
cloze("Ergänze: Nous jouons ___ tennis.", [["au"]], "jouer au tennis.")
cloze("Ergänze: Tu joues ___ piano ?", [["du"]], "jouer de + le piano → du piano.")
cloze("Ergänze: Il fait ___ natation.", [["de la"]], "faire de + la natation → de la natation.")
cloze("Ergänze: Ils font ___ vélo le dimanche.", [["du"]], "faire du vélo = Rad fahren.")
cloze("Ergänze: Je fais ___ escalade.", [["de l'"]], "Vor Vokal: de l'escalade (Klettern).")
tf("Bei Sport und Spielen sagt man „jouer à“, bei Musikinstrumenten „jouer de“.", True,
   "Richtig: jouer au foot, jouer aux cartes – aber jouer du piano, jouer de la guitare.")
mc("Was bedeutet „Je joue aux cartes.“?", ["Ich spiele Karten.", "Ich male Karten.", "Ich mag Karten.", "Ich kaufe Karten."], 0,
   "à + les → aux: jouer aux cartes.")
fr("Übersetze: Ich spiele gern Fußball.", ["J'aime jouer au foot.", "J'aime jouer au football.", "J'aime bien jouer au foot."],
   "gern machen = aimer + Infinitiv.", "aimer + Infinitiv")
mc("Was bedeutet „Je déteste danser.“?", ["Ich hasse Tanzen.", "Ich tanze gern.", "Ich tanze heute.", "Ich lerne tanzen."], 0,
   "détester = hassen, nicht mögen.")
order("Ordne von „mag ich gar nicht“ bis „mag ich sehr“.", ["je déteste", "je n'aime pas", "j'aime", "j'adore"],
      "détester < ne pas aimer < aimer < adorer.")
tf("„Je préfère le cinéma.“ heißt „Ich gehe lieber ins Kino / Ich mag das Kino lieber.“", True,
   "préférer = lieber mögen, bevorzugen.")
match("Wo macht man was? Ordne zu.", [["nager", "à la piscine"], ["regarder un film", "au cinéma"], ["emprunter un livre", "à la bibliothèque"],
                                       ["jouer au foot", "au stade"], ["faire les courses", "au supermarché"]],
      "à la / au / à l' – je nach Genus des Ortes.")
mc("Was bedeutet „Qu'est-ce que tu fais le week-end ?“", ["Was machst du am Wochenende?", "Wann ist Wochenende?",
                                                          "Wo bist du am Wochenende?", "Was hast du am Wochenende gemacht?"], 0,
   "faire = machen, im Präsens: tu fais.")
multi("Welche Verben werden wie „finir“ konjugiert (mit -iss- im Plural)?", ["choisir", "réussir", "dormir", "sortir"], [0, 1],
      "dormir und sortir haben kein -iss-: nous dormons, nous sortons.")
tf("Bei „attendre“ hört man in der il-Form das d nicht: il attend.", True, "Richtig. Das d am Ende ist stumm.")
free("Erzähle auf Französisch von deinen Hobbys (4–5 Sätze). Benutze jouer à/de oder faire de.",
     "Je joue au foot dans une équipe. Le mercredi, je fais de la natation. J'aime aussi jouer de la guitare. Je n'aime pas les jeux vidéo.",
     ["mindestens drei Hobbys", "jouer à / jouer de / faire de richtig", "eine Meinung (j'aime, je préfère …)", "Verben richtig konjugiert"])

# ------------------------------------------------------------------ Essen und Einkaufen
topic("manger")
vocab([
    ("le pain", "das Brot", []), ("le fromage", "der Käse", ["Kaese"]), ("la viande", "das Fleisch", []), ("le poisson", "der Fisch", []),
    ("les légumes", "das Gemüse", ["Gemuese"]), ("les fruits", "das Obst", ["die Früchte"]), ("la pomme", "der Apfel", []),
    ("la fraise", "die Erdbeere", []), ("le beurre", "die Butter", []), ("le lait", "die Milch", []),
    ("l'eau", "das Wasser", []), ("le jus d'orange", "der Orangensaft", ["O-Saft", "Apfelsinensaft"]), ("les frites", "die Pommes", ["Pommes frites"]),
    ("la baguette", "das Baguette", ["das Stangenweißbrot", "Stangenbrot"]), ("le croissant", "das Croissant", ["Hörnchen"]),
    ("le petit-déjeuner", "das Frühstück", []), ("le déjeuner", "das Mittagessen", []), ("le dîner", "das Abendessen", ["das Abendbrot"]),
    ("la boulangerie", "die Bäckerei", ["Baeckerei"]), ("la tomate", "die Tomate", []),
])
for q, g, ex in [
    ("Je mange ___ pain.", "du", "Teilungsartikel: de + le → du (eine unbestimmte Menge Brot)."),
    ("Tu bois ___ eau ?", "de l'", "Vor Vokal: de l'eau."),
    ("Elle achète ___ viande.", "de la", "viande ist feminin: de la viande."),
    ("Nous mangeons ___ frites.", "des", "Plural: des frites."),
    ("Je voudrais un kilo ___ tomates.", "de", "Nach Mengenangaben steht nur de: un kilo de tomates."),
    ("Il boit une bouteille ___ eau.", "d'", "Nach Mengenangaben steht de, vor Vokal d': une bouteille d'eau."),
    ("Je ne mange pas ___ viande.", "de", "Nach der Verneinung steht de: pas de viande."),
    ("Il y a beaucoup ___ fromage.", "de", "beaucoup de = viel, ohne Artikel."),
    ("J'adore ___ chocolat.", "le", "Nach aimer, adorer, détester steht der bestimmte Artikel: j'adore le chocolat."),
]:
    cloze("Ergänze den richtigen Artikel: " + q, [[g]], ex, "Teilungsartikel, Menge oder Verneinung?")
multi("Nach welchen Ausdrücken steht nur „de“ ohne Artikel?", ["beaucoup de", "un kilo de", "une bouteille de", "j'aime"], [0, 1, 2],
      "Nach Mengenangaben steht de. Nach aimer steht der bestimmte Artikel (j'aime le pain).")
tf("Nach „aimer“ steht der bestimmte Artikel: J'aime le fromage.", True, "Richtig, denn man spricht über die Sache allgemein.")
mc("Welcher Satz ist richtig?", ["Je n'ai pas de pain.", "Je n'ai pas du pain.", "Je n'ai de pas pain.", "Je ne pas ai de pain."], 0,
   "Verneinung: ne … pas de.")
mc("Was bedeutet „Ça fait combien ?“", ["Wie viel macht das?", "Wie viele Brote sind das?", "Wie spät ist es?", "Wie geht es dir?"], 0,
   "So fragt man an der Kasse nach dem Preis.")
match("Was kauft man wo? Ordne zu.", [["la boulangerie", "Brot und Croissants"], ["la boucherie", "Fleisch"],
                                       ["la poissonnerie", "Fisch"], ["la fromagerie", "Käse"], ["la pâtisserie", "Kuchen und Torten"]],
      "Viele Geschäfte enden auf -erie.")
order("Bring das Gespräch in der Bäckerei in die richtige Reihenfolge.",
      ["Bonjour, madame. Vous désirez ?", "Bonjour. Je voudrais deux croissants, s'il vous plaît.", "Voilà. Et avec ça ?",
       "C'est tout, merci. Ça fait combien ?", "Deux euros quarante, s'il vous plaît."],
      "Begrüßung – Wunsch – Nachfrage – Preis.")
fr("Übersetze: Ich hätte gern ein Kilo Tomaten.", ["Je voudrais un kilo de tomates."], "je voudrais = ich hätte gern (höflich).",
   "je voudrais")
fr("Übersetze: Ich esse keinen Fisch.", ["Je ne mange pas de poisson."], "Verneinung + de: pas de poisson.")
fr("Übersetze: Ich habe Durst.", ["J'ai soif."], "avoir soif = Durst haben.")
fr("Wie fragst du im Geschäft nach dem Preis? (eine Möglichkeit)", ["C'est combien ?", "Ça fait combien ?", "Ça coûte combien ?",
                                                                   "Combien ça coûte ?", "Combien est-ce que ça coûte ?"],
   "Alle diese Fragen sind üblich.")
short("Was bedeutet „Bon appétit !“?", ["Guten Appetit", "Guten Appetit!"], "Das sagt man vor dem Essen.")
mc("Was ist eine „tartine“?", ["eine Scheibe Brot mit Aufstrich", "ein Kuchen", "ein Getränk", "eine Suppe"], 0,
   "Zum Frühstück essen viele Kinder in Frankreich tartines mit Butter und Marmelade.")
mc("Was ist ein „croque-monsieur“?", ["ein überbackener Toast mit Schinken und Käse", "ein süßes Gebäck", "ein Fischgericht",
                                      "eine Gemüsesuppe"], 0, "Den croque-monsieur gibt es in vielen Cafés.")
tf("Die „ratatouille“ ist ein Gemüsegericht aus Südfrankreich.", True,
   "Richtig. Darin sind z. B. Zucchini, Aubergine, Paprika und Tomaten.")
tf("In Frankreich isst man abends (le dîner) oft erst gegen 19:30 oder 20 Uhr.", True,
   "Richtig. Das Abendessen ist oft warm und wird gemeinsam gegessen.")
free("Beschreibe auf Französisch dein Frühstück (3–4 Sätze). Benutze Teilungsartikel.",
     "Le matin, je mange du pain avec du beurre et de la confiture. Je bois du lait ou du jus d'orange. Je ne mange pas de fromage.",
     ["Lebensmittel mit du/de la/de l'/des", "ein Getränk", "eine Verneinung mit pas de"])

# ------------------------------------------------------------------ Stadt, Weg und Wetter
topic("ville")
vocab([
    ("la ville", "die Stadt", []), ("le village", "das Dorf", []), ("la rue", "die Straße", ["Strasse"]), ("la gare", "der Bahnhof", []),
    ("la place", "der Platz", []), ("le pont", "die Brücke", ["Bruecke"]), ("le musée", "das Museum", []), ("l'église", "die Kirche", []),
    ("la mairie", "das Rathaus", []), ("le magasin", "das Geschäft", ["der Laden", "Geschaeft"]), ("le marché", "der Markt", []),
    ("la bibliothèque", "die Bibliothek", ["die Bücherei", "Stadtbibliothek"]), ("le parc", "der Park", []),
    ("l'hôpital", "das Krankenhaus", ["das Hospital", "Klinik"]), ("à gauche", "links", ["nach links"]), ("à droite", "rechts", ["nach rechts"]),
    ("tout droit", "geradeaus", []), ("le feu", "die Ampel", ["das Feuer"]), ("il pleut", "es regnet", []),
    ("il fait beau", "das Wetter ist schön", ["es ist schön", "schönes Wetter", "es ist schönes Wetter"]),
], tip="Akzente gehören zur Schreibweise.")
mc("Was bedeutet „Il fait froid.“?", ["Es ist kalt.", "Es ist warm.", "Es ist windig.", "Es schneit."], 0, "froid = kalt, chaud = warm/heiß.")
match("Ordne die Wetterausdrücke zu.", [["Il fait chaud.", "Es ist heiß."], ["Il neige.", "Es schneit."], ["Il y a du vent.", "Es ist windig."],
                                         ["Il y a du soleil.", "Die Sonne scheint."], ["Il fait mauvais.", "Das Wetter ist schlecht."]],
      "Wetter beschreibt man oft mit il fait … oder il y a du …")
fr("Übersetze: Es ist kalt und es schneit.", ["Il fait froid et il neige."], "il fait froid, il neige.")
fr("Übersetze: Heute regnet es.", ["Aujourd'hui, il pleut.", "Aujourd'hui il pleut.", "Il pleut aujourd'hui."], "pleuvoir: il pleut.",
   "aujourd'hui")
match("Ordne die Jahreszeiten zu.", [["le printemps", "der Frühling"], ["l'été", "der Sommer"], ["l'automne", "der Herbst"],
                                     ["l'hiver", "der Winter"]], "Alle Jahreszeiten sind im Französischen maskulin.")
cloze("Ergänze: ___ été, il fait chaud.", [["En"]], "en été, en automne, en hiver – aber au printemps.", "Jahreszeit mit Vokal")
cloze("Ergänze: ___ printemps, il y a beaucoup de fleurs.", [["Au"]], "au printemps ist die Ausnahme (Konsonant am Anfang).")
mc("Was bedeutet „Tournez à gauche, puis allez tout droit.“?", ["Biegen Sie links ab, dann gehen Sie geradeaus.",
                                                              "Biegen Sie rechts ab, dann gehen Sie geradeaus.",
                                                              "Gehen Sie geradeaus, dann links.", "Biegen Sie links ab und dann rechts."], 0,
   "tourner à gauche = links abbiegen, puis = dann, tout droit = geradeaus.")
fr("Frag höflich (mit vous) nach dem Weg zum Bahnhof.", ["Pardon, où est la gare, s'il vous plaît ?", "Où est la gare, s'il vous plaît ?",
                                                        "Excusez-moi, où est la gare ?", "Pardon, où est la gare ?",
                                                        "Excusez-moi, où est la gare, s'il vous plaît ?",
                                                        "Pour aller à la gare, s'il vous plaît ?"],
   "Höflich: Pardon / Excusez-moi … s'il vous plaît.", "Où est …?")
mc("Was bedeutet „C'est loin ?“", ["Ist es weit?", "Ist es nah?", "Wo ist es?", "Ist es teuer?"], 0, "loin = weit, près = nah.")
for q, g, ex in [
    ("Je vais ___ cinéma.", "au", "à + le → au."),
    ("On va ___ piscine ?", "à la", "à + la bleibt à la."),
    ("Il va ___ hôpital.", "à l'", "Vor Vokal oder stummem h: à l'."),
    ("Tu vas ___ marché ?", "au", "à + le marché → au marché."),
    ("Nous allons ___ toilettes.", "aux", "à + les → aux."),
]:
    cloze("Ergänze: " + q, [[g]], ex, "à + Artikel")
cloze("Ergänze: La boulangerie est ___ la poste et la pharmacie. (zwischen)", [["entre"]], "entre = zwischen.")
cloze("Ergänze: Le chat est ___ la table. (unter)", [["sous"]], "sous = unter, sur = auf.")
cloze("Ergänze: Le parc est ___ l'école. (gegenüber von)", [["en face de"]], "en face de = gegenüber von.")
cloze("Ergänze: Le musée est ___ la gare. (neben)", [["à côté de"]], "à côté de = neben.")
tf("Vor Städtenamen steht „à“: J'habite à Erfurt.", True, "Richtig. Bei Ländern: en Allemagne, au Canada.")
cloze("Ergänze: J'habite ___ Allemagne.", [["en"]], "Vor femininen Ländern steht en: en Allemagne, en France.")
cloze("Ergänze: Mon cousin habite ___ Canada.", [["au"]], "Vor maskulinen Ländern steht au: au Canada, au Portugal.")
mc("Was bedeutet „Il y a un marché sur la place.“?", ["Auf dem Platz gibt es einen Markt.", "Der Markt ist neben dem Platz.",
                                                       "Ich gehe auf den Markt.", "Es gibt keinen Markt."], 0, "il y a = es gibt, sur = auf.")
tf("„à la campagne“ bedeutet „auf dem Land“.", True, "Richtig. Gegenteil: en ville (in der Stadt).")
order("Bring die Wegbeschreibung in eine sinnvolle Reihenfolge.", ["Sortez de la gare.", "Allez tout droit jusqu'au feu.",
                                                                  "Au feu, tournez à droite.", "Le musée est à côté de l'église."],
      "Erst losgehen, dann abbiegen, am Ende das Ziel beschreiben.")
free("Beschreibe auf Französisch deinen Wohnort (4–5 Sätze): Wo liegt er, was gibt es dort, was magst du?",
     "J'habite à Gotha, une petite ville en Thuringe. Il y a un château, un parc et une piscine. Le samedi, il y a un marché sur la place. "
     "J'aime ma ville, mais il n'y a pas de cinéma.",
     ["Ort mit j'habite à", "mindestens drei Orte mit il y a", "eine Meinung", "Verben richtig"])

# ------------------------------------------------------------------ futur composé
topic("futur")
for pron, inf, ans, ex in [
    ("je", "manger", "je vais manger", "aller im Präsens + Infinitiv: je vais manger."),
    ("tu", "jouer", "tu vas jouer", "tu vas + Infinitiv."),
    ("il", "partir", "il va partir", "il va + Infinitiv."),
    ("nous", "visiter", "nous allons visiter", "nous allons + Infinitiv."),
    ("vous", "faire", "vous allez faire", "vous allez + Infinitiv."),
    ("elles", "venir", "elles vont venir", "elles vont + Infinitiv."),
    ("on", "regarder", "on va regarder", "on wird wie il konjugiert: on va."),
    ("ils", "prendre", "ils vont prendre", "ils vont + Infinitiv."),
]:
    fr(f"Bilde das futur composé: {pron} ({inf})", [ans, ans.split(" ", 1)[1]], ex, "aller + Infinitiv", strict=True)
fr("Bilde das futur composé mit Verneinung: je (ne pas travailler)", ["je ne vais pas travailler"],
   "ne … pas umschließt die Form von aller: je ne vais pas travailler.", "Wo steht ne … pas?", strict=True)
fr("Bilde das futur composé mit Verneinung: tu (ne pas sortir)", ["tu ne vas pas sortir"],
   "ne … pas um aller: tu ne vas pas sortir.", strict=True)
mc("Wie bildet man das futur composé?", ["Präsens von aller + Infinitiv", "Präsens von avoir + Partizip",
                                         "Präsens von être + Infinitiv", "Infinitiv + Endung -ai"], 0,
   "Beispiel: Je vais partir. (Ich werde abfahren.)")
tf("Mit dem futur composé spricht man über Pläne und die nahe Zukunft.", True, "Richtig. Es heißt auch futur proche.")
tf("Im futur composé wird nur „aller“ konjugiert, das zweite Verb bleibt im Infinitiv.", True, "Richtig: nous allons jouer.")
tf("„Je vais à Paris.“ ist ein Satz im futur composé.", False,
   "Falsch. Das ist aller im Präsens mit Ortsangabe (Ich fahre nach Paris). Futur composé: Je vais aller à Paris.")
mc("Welcher Satz ist richtig verneint?", ["Je ne vais pas partir.", "Je ne vais partir pas.", "Je vais ne partir pas.",
                                         "Ne je vais pas partir."], 0, "ne … pas steht um die Form von aller.")
order("Bring die Wörter in die richtige Reihenfolge.", ["Ce soir", "nous", "allons", "regarder", "un film"],
      "Zeitangabe – Subjekt – aller – Infinitiv – Ergänzung.")
multi("Welche Zeitangaben zeigen auf die Zukunft?", ["demain", "la semaine prochaine", "ce soir", "hier", "l'année dernière"], [0, 1, 2],
      "hier (gestern) und l'année dernière (letztes Jahr) zeigen auf die Vergangenheit.")
match("Ordne die Zeitangaben zu.", [["demain", "morgen"], ["après-demain", "übermorgen"], ["la semaine prochaine", "nächste Woche"],
                                    ["ce soir", "heute Abend"], ["bientôt", "bald"]], "Diese Wörter passen gut zum futur composé.")
fr("Übersetze: Morgen werde ich ins Schwimmbad gehen.", ["Demain, je vais aller à la piscine.", "Demain je vais aller à la piscine.",
                                                         "Je vais aller à la piscine demain."], "je vais aller = ich werde gehen.",
   "aller + aller", strict=True)
fr("Übersetze: Wir werden Paris besuchen.", ["Nous allons visiter Paris.", "On va visiter Paris."], "visiter = besichtigen, besuchen (Ort).")
fr("Übersetze: Was wirst du am Wochenende machen?", ["Qu'est-ce que tu vas faire le week-end ?", "Qu'est-ce que tu vas faire ce week-end ?",
                                                     "Tu vas faire quoi le week-end ?", "Tu vas faire quoi ce week-end ?"],
   "Qu'est-ce que + tu vas faire …?")
mc("Was bedeutet „Il va pleuvoir.“?", ["Es wird regnen.", "Es regnet.", "Es hat geregnet.", "Er geht in den Regen."], 0,
   "pleuvoir = regnen. il va pleuvoir = futur composé.")
mc("Was bedeutet „Elles vont partir en vacances.“?", ["Sie werden in die Ferien fahren.", "Sie sind in die Ferien gefahren.",
                                                      "Sie fahren jeden Tag in die Ferien.", "Sie wollen keine Ferien."], 0,
   "elles vont partir = sie werden abfahren.")
mc("Was bedeutet „Je vais avoir quatorze ans.“?", ["Ich werde 14 Jahre alt.", "Ich bin 14 Jahre alt.", "Ich war 14 Jahre alt.",
                                                   "Ich habe 14 Freunde."], 0, "avoir … ans im futur composé.")
cloze("Ergänze die Form von aller: L'été prochain, mes parents ___ acheter une voiture.", [["vont"]], "mes parents = ils → vont.")
cloze("Ergänze die Form von aller: Est-ce que vous ___ venir à la fête ?", [["allez"]], "vous allez.")
cloze("Ergänze die Form von aller: Je ne ___ pas faire mes devoirs ce soir.", [["vais"]], "je vais.")
cloze("Ergänze die Form von aller: Tu ___ voir, c'est super !", [["vas"]], "tu vas voir = du wirst sehen.")
mc("Welche Form von aller passt? „Nous ___ jouer au tennis.“", ["allons", "allez", "vont", "vais"], 0, "nous allons.")
vocab([
    ("la mer", "das Meer", ["die See"]), ("la montagne", "das Gebirge", ["die Berge", "der Berg"]), ("la plage", "der Strand", []),
    ("le camping", "der Campingplatz", ["das Camping", "Zeltplatz"]), ("l'avion", "das Flugzeug", []),
    ("le train", "der Zug", ["die Bahn"]), ("la valise", "der Koffer", []), ("le voyage", "die Reise", []),
    ("l'hôtel", "das Hotel", []), ("rester", "bleiben", []),
    ("la fête", "das Fest", ["die Party", "die Feier"]), ("l'anniversaire", "der Geburtstag", []),
    ("le projet", "der Plan", ["das Projekt", "das Vorhaben"]), ("préparer", "vorbereiten", ["zubereiten"]),
    ("demain", "morgen", []),
], tip="Diese Wörter brauchst du, um über Pläne und Ferien zu sprechen.")
free("Was wirst du in den nächsten Ferien machen? Schreib 4 Sätze im futur composé.",
     "Pendant les vacances, je vais aller à la mer avec mes parents. Nous allons prendre le train. Je vais nager et lire. "
     "Je ne vais pas faire mes devoirs !",
     ["vier Sätze im futur composé", "aller richtig konjugiert", "zweites Verb im Infinitiv"])

# ------------------------------------------------------------------ passé composé
topic("passe")
for subj, inf, ans, ex in [
    ("je", "manger", "j'ai mangé", "avoir + Partizip. -er-Verben: -é."),
    ("tu", "finir", "tu as fini", "-ir-Verben wie finir: Partizip auf -i."),
    ("il", "vendre", "il a vendu", "-re-Verben wie vendre: Partizip auf -u."),
    ("nous", "regarder", "nous avons regardé", "nous avons + regardé."),
    ("vous", "faire", "vous avez fait", "faire → fait (unregelmäßig)."),
    ("ils", "prendre", "ils ont pris", "prendre → pris."),
    ("je", "avoir", "j'ai eu", "avoir → eu."),
    ("elle", "être", "elle a été", "être bildet das passé composé mit avoir: elle a été."),
    ("je", "voir", "j'ai vu", "voir → vu."),
    ("tu", "lire", "tu as lu", "lire → lu."),
    ("il", "écrire", "il a écrit", "écrire → écrit."),
    ("nous", "boire", "nous avons bu", "boire → bu."),
    ("elle", "aller", "elle est allée", "aller bildet das passé composé mit être. Das Partizip richtet sich nach dem Subjekt: allée."),
    ("ils", "partir", "ils sont partis", "partir mit être, Plural maskulin: partis."),
    ("Lea", "arriver", "Lea est arrivée", "arriver mit être, Lea ist weiblich: arrivée."),
    ("Ben et Jonas", "rester", "Ben et Jonas sont restés", "rester mit être, Plural maskulin: restés."),
    ("nous (Mia und Lea)", "sortir", "nous sommes sorties", "sortir mit être, Mia und Lea: feminin Plural → sorties."),
    ("il", "tomber", "il est tombé", "tomber mit être: il est tombé."),
    ("tu (Ben)", "rentrer", "tu es rentré", "rentrer mit être, Ben ist männlich: rentré."),
    ("elles", "venir", "elles sont venues", "venir → venu, mit être: elles sont venues."),
]:
    s0 = subj.split(" (")[0]
    alt = ans[len(s0):].strip() if ans.startswith(s0) else ans.split("'", 1)[1] if ans.startswith("j'") else ans
    fr(f"Bilde das passé composé: {subj} ({inf})", [ans, alt], ex, "avoir oder être? Partizip?", strict=True)
mc("Mit welchem Hilfsverb bildet „aller“ das passé composé?", ["être", "avoir", "aller", "faire"], 0, "Verben der Bewegung wie aller, venir, partir: être.")
mc("Mit welchem Hilfsverb bildet „rester“ das passé composé?", ["être", "avoir", "aller", "faire"], 0, "rester gehört zu den être-Verben: je suis resté(e).")
multi("Welche Verben bilden das passé composé mit être?", ["aller", "venir", "arriver", "manger", "faire"], [0, 1, 2],
      "Die meisten Verben nehmen avoir. Mit être: aller, venir, arriver, partir, rester, tomber, rentrer, naître …")
tf("Bei „être“ als Hilfsverb richtet sich das Partizip nach dem Subjekt.", True, "Richtig: Elle est partie. Ils sont partis.")
tf("Bei „avoir“ als Hilfsverb hängt man an das Partizip normalerweise kein -e für feminine Subjekte an: Elle a mangé.", True,
   "Richtig. Mit avoir bleibt das Partizip in der Regel unverändert.")
tf("Das passé composé benutzt man für abgeschlossene Handlungen in der Vergangenheit.", True, "Richtig: Hier, j'ai joué au foot.")
match("Ordne das Partizip dem Infinitiv zu.", [["faire", "fait"], ["prendre", "pris"], ["voir", "vu"], ["mettre", "mis"], ["être", "été"]],
      "Diese Partizipien sind unregelmäßig und müssen gelernt werden.")
match("Wie endet das Partizip bei regelmäßigen Verben?", [["parler (-er)", "parlé"], ["finir (-ir)", "fini"], ["vendre (-re)", "vendu"]],
      "-er → -é, -ir → -i, -re → -u.")
mc("Wie heißt das Partizip von „ouvrir“?", ["ouvert", "ouvri", "ouvru", "ouvré"], 0, "ouvrir → ouvert (unregelmäßig).")
for inf, p in [("dire", "dit"), ("pouvoir", "pu"), ("vouloir", "voulu")]:
    fr(f"Wie heißt das Partizip von „{inf}“?", [p], f"{inf} → {p}.", strict=True)
mc("Welche Form passt? „Elles sont ___ (arriver).“", ["arrivées", "arrivé", "arrivés", "arrivée"], 0,
   "être + feminin Plural: arrivées.")
fr("Verneine: J'ai mangé.", ["Je n'ai pas mangé."], "ne … pas umschließt das Hilfsverb.", "ne … pas um avoir", strict=True)
fr("Verneine: Elle est partie.", ["Elle n'est pas partie."], "ne … pas umschließt das Hilfsverb: n'est pas.", strict=True)
mc("Welcher Satz ist richtig?", ["Il n'a pas joué.", "Il n'a joué pas.", "Il ne pas a joué.", "Il a ne pas joué."], 0,
   "Im passé composé stehen ne … pas um das Hilfsverb.")
multi("Welche Zeitangaben passen zum passé composé?", ["hier", "la semaine dernière", "il y a deux jours", "demain"], [0, 1, 2],
      "demain (morgen) passt zur Zukunft.")
match("Ordne die Zeitangaben zu.", [["hier", "gestern"], ["avant-hier", "vorgestern"], ["la semaine dernière", "letzte Woche"],
                                    ["l'année dernière", "letztes Jahr"], ["ce matin", "heute Morgen"]], "dernier/dernière = letzter/letzte.")
PARIS = ("Samedi dernier, Jonas et sa sœur sont allés à Paris en train. Ils ont visité le Louvre et ils ont mangé des crêpes. "
         "Le soir, ils sont rentrés à Leipzig. Jonas a dormi dans le train.")
mc("Womit sind Jonas und seine Schwester nach Paris gefahren?", ["mit dem Zug", "mit dem Auto", "mit dem Flugzeug", "mit dem Bus"], 0,
   "en train = mit dem Zug.", text=PARIS)
mc("Was haben sie besichtigt?", ["den Louvre", "den Eiffelturm", "Notre-Dame", "Versailles"], 0, "Ils ont visité le Louvre.", text=PARIS)
tf("Jonas hat im Zug geschlafen.", True, "Jonas a dormi dans le train.", text=PARIS)
cloze("Ergänze im passé composé: Hier, nous ___ (regarder) un film.", [["avons regardé"]], "nous avons + regardé.")
cloze("Ergänze im passé composé: Mia ___ (aller) au cinéma.", [["est allée"]], "aller mit être, Mia ist weiblich: est allée.")
fr("Übersetze: Ich habe meine Hausaufgaben gemacht.", ["J'ai fait mes devoirs."], "faire → fait.", strict=True)
fr("Übersetze: Wir sind nach Frankreich gefahren. (Sprecher: Ben und Jonas)", ["Nous sommes allés en France.", "On est allés en France.",
                                                                               "On est allé en France."],
   "aller mit être, nous = Ben und Jonas → allés.", strict=True)
order("Bring die Wörter in die richtige Reihenfolge.", ["Hier", "nous", "avons", "visité", "le musée"], "Hilfsverb vor dem Partizip.")
mc("Was bedeutet „Ils sont venus.“?", ["Sie sind gekommen.", "Sie kommen.", "Sie werden kommen.", "Sie sind gegangen."], 0,
   "venir → venu, mit être.")
free("Erzähle auf Französisch von deinem letzten Wochenende (4–5 Sätze im passé composé).",
     "Samedi, j'ai joué au foot avec Ben. Après, nous sommes allés au cinéma. Dimanche, j'ai rendu visite à ma grand-mère. "
     "Le soir, j'ai lu une BD.",
     ["mindestens vier Verben im passé composé", "avoir und être richtig gewählt", "Partizipien richtig", "Zeitangaben"])

# ------------------------------------------------------------------ Pronomen
topic("pronoms")
for s, ans, ex in [
    ("Je regarde LE FILM.", ["Je le regarde."], "le film → le, vor dem Verb."),
    ("Tu aimes LA MUSIQUE ?", ["Tu l'aimes ?"], "la → l' vor Vokal."),
    ("Il cherche SES CLÉS.", ["Il les cherche."], "Plural: les."),
    ("Nous invitons LEA.", ["Nous l'invitons."], "Lea → la, vor Vokal l'."),
    ("Je téléphone À MA GRAND-MÈRE.", ["Je lui téléphone."], "téléphoner à qn → indirektes Objekt: lui."),
    ("Elle parle À SES PARENTS.", ["Elle leur parle."], "à + mehrere Personen → leur."),
    ("Je ne vois pas JONAS.", ["Je ne le vois pas."], "Das Pronomen steht zwischen ne und dem Verb."),
    ("On écrit À NOS AMIS.", ["On leur écrit."], "écrire à qn → leur."),
    ("Mia achète LES CROISSANTS.", ["Mia les achète."], "les croissants → les."),
    ("Vous connaissez MME MARTIN ?", ["Vous la connaissez ?"], "Mme Martin → la."),
    ("Je vais acheter LA BAGUETTE.", ["Je vais l'acheter."], "Bei aller + Infinitiv steht das Pronomen vor dem Infinitiv."),
    ("Il a mangé LE GÂTEAU.", ["Il l'a mangé."], "Im passé composé steht das Pronomen vor dem Hilfsverb."),
    ("Je donne un cadeau À JONAS.", ["Je lui donne un cadeau."], "donner qc à qn → lui."),
]:
    fr("Ersetze das großgeschriebene Satzglied durch ein Pronomen: " + s, ans, ex, "direkt (le/la/les) oder indirekt (lui/leur)?")
cloze("Ergänze das Pronomen: Tu m'aides ? – Oui, je ___ aide.", [["t'"]], "te vor Vokal → t'.")
cloze("Ergänze das Pronomen: Ben ___ appelle ce soir. (uns)", [["nous"]], "uns = nous.")
cloze("Ergänze das Pronomen: Le prof ___ explique la règle. (euch)", [["vous"]], "euch = vous.")
cloze("Ergänze das Pronomen: Mes grands-parents ? Je ___ rends visite le dimanche.", [["leur"]], "rendre visite à qn → leur (Plural).")
cloze("Ergänze das Pronomen: La télé ? Je ne ___ regarde pas souvent.", [["la"]], "la télé → la.")
mc("Welches Pronomen ersetzt „à mes amis“?", ["leur", "les", "lui", "eux"], 0, "à + Personen im Plural → leur.")
mc("Welches Pronomen ersetzt „la voiture“?", ["la", "lui", "le", "leur"], 0, "direktes Objekt, feminin: la.")
mc("Tu connais Ben ? – Oui, je ___ connais.", ["le", "lui", "la", "leur"], 0, "connaître qn → direktes Objekt: le.")
mc("„Je lui donne un cadeau.“ – „lui“ bedeutet hier …", ["ihm oder ihr", "ihn", "sie (Plural)", "uns"], 0,
   "lui steht für einen Mann oder eine Frau (indirektes Objekt).")
mc("„Je les invite.“ – Wen lade ich ein?", ["mehrere Personen", "nur eine Frau", "nur einen Mann", "niemanden"], 0, "les = sie (Plural).")
multi("Welche Pronomen sind indirekte Objektpronomen (für à + Person)?", ["lui", "leur", "le", "les"], [0, 1],
      "le und les sind direkte Objektpronomen.")
tf("Das Objektpronomen steht im Präsens vor dem konjugierten Verb.", True, "Richtig: Je le vois.")
tf("„leur“ als Objektpronomen bekommt nie ein -s.", True, "Richtig. Nur der Possessivbegleiter hat die Form leurs.")
tf("„aider“ hat im Französischen ein direktes Objekt: Je l'aide.", True, "Richtig. Anders als im Deutschen (ich helfe ihm).")
order("Bring die Wörter in die richtige Reihenfolge.", ["Je", "ne", "le", "vois", "pas"], "ne – Pronomen – Verb – pas.")
for q, g, ex in [
    ("C'est le garçon ___ habite à côté.", "qui", "qui ist Subjekt im Relativsatz (der Junge wohnt nebenan)."),
    ("Le livre ___ je lis est super.", "que", "que ist Objekt (ich lese das Buch)."),
    ("La ville ___ j'habite est petite.", "où", "où steht für einen Ort."),
    ("J'ai une amie ___ parle trois langues.", "qui", "Danach folgt direkt das Verb: qui."),
    ("Le film ___ nous avons vu était drôle.", "que", "nous ist Subjekt, der Film ist Objekt: que."),
    ("Le café ___ on se retrouve est près de la gare.", "où", "Ort → où."),
    ("C'est le musée ___ elle préfère.", "qu'", "que vor Vokal → qu'."),
    ("Le prof ___ m'aide est sympa.", "qui", "Subjekt im Relativsatz → qui."),
]:
    cloze("Ergänze das Relativpronomen (qui, que/qu' oder où): " + q, [[g]], ex, "Was folgt nach der Lücke?")
mc("Wann steht das Relativpronomen „qui“?", ["wenn es Subjekt des Relativsatzes ist", "wenn es direktes Objekt ist",
                                            "wenn es einen Ort bezeichnet", "immer nach Personen"], 0,
   "Nach qui folgt meist direkt das Verb.")
tf("„qui“ wird vor einem Vokal nie zu „qu'“ verkürzt.", True, "Richtig. Nur que wird zu qu'.")
match("Ordne jedem Pronomen seine Funktion zu.", [["qui", "Subjekt im Relativsatz"], ["que", "direktes Objekt im Relativsatz"],
                                                  ["où", "Ort oder Zeit im Relativsatz"], ["lui", "indirektes Objekt (Singular)"],
                                                  ["les", "direktes Objekt (Plural)"]], "Relativ- und Objektpronomen im Überblick.")
fr("Verbinde mit „qui“: J'ai un chien. Il s'appelle Rex.", ["J'ai un chien qui s'appelle Rex."], "Der Hund ist Subjekt: qui.")
fr("Verbinde mit „que“: Voilà la BD. Je lis la BD.", ["Voilà la BD que je lis."], "Die BD ist Objekt: que.")
fr("Verbinde mit „où“: C'est la ville. J'habite dans cette ville.", ["C'est la ville où j'habite."], "Ort: où.", strict=True)

# ------------------------------------------------------------------ Adjektive
topic("adjectifs")
vocab([
    ("rouge", "rot", []), ("vert", "grün", ["gruen"]), ("jaune", "gelb", []), ("noir", "schwarz", []), ("blanc", "weiß", ["weiss"]),
    ("bleu", "blau", []), ("gris", "grau", []), ("rapide", "schnell", []), ("lent", "langsam", []), ("cher", "teuer", ["lieb"]),
    ("lourd", "schwer", []), ("léger", "leicht", []), ("vieux", "alt", []), ("jeune", "jung", []), ("nouveau", "neu", []),
    ("beau", "schön", []), ("haut", "hoch", []), ("court", "kurz", []), ("long", "lang", []), ("intéressant", "interessant", []),
], tip="Lerne Adjektive mit der femininen Form: vert, verte.")
for m, f in [("long", "longue"), ("blanc", "blanche"), ("nouveau", "nouvelle"), ("vieux", "vieille"), ("cher", "chère"),
             ("gros", "grosse"), ("bon", "bonne"), ("intéressant", "intéressante")]:
    fr(f"Wie heißt die feminine Form von „{m}“?", [f], f"{m} → {f}.", "Manche Adjektive sind unregelmäßig.", strict=True)
fr("Wie heißt der maskuline Plural von „beau“?", ["beaux"], "beau → beaux (Plural mit -x).", strict=True)
fr("Wie heißt der maskuline Plural von „national“?", ["nationaux"], "-al → -aux: nationaux.", strict=True)
cloze("Ergänze den Vergleich: Ben est ___ grand ___ Jonas. (größer als)", [["plus"], ["que"]], "Komparativ: plus … que.")
cloze("Ergänze den Vergleich: Lea est ___ sportive ___ Mia. (genauso sportlich wie)", [["aussi"], ["que"]], "Gleichheit: aussi … que.")
cloze("Ergänze den Vergleich: Le train est ___ rapide ___ l'avion. (weniger schnell als)", [["moins"], ["que"]], "Weniger: moins … que.")
fr("Übersetze: Paris ist größer als Lyon.", ["Paris est plus grand que Lyon.", "Paris est plus grande que Lyon."],
   "plus + Adjektiv + que.", "plus … que")
mc("Wie heißt der Komparativ von „bon“ (gut)?", ["meilleur", "plus bon", "bonner", "plus meilleur"], 0, "bon → meilleur (unregelmäßig).")
cloze("Ergänze: Cette pizza est ___ que l'autre. (besser)", [["meilleure"]], "pizza ist feminin: meilleure.")
tf("„plus bon“ ist falsch; richtig ist „meilleur“.", True, "Richtig. bon – meilleur – le meilleur.")
cloze("Ergänze den Superlativ: Le mont Blanc est la montagne ___ ___ ___ de France. (höchste)", [["la"], ["plus"], ["haute"]],
      "Superlativ nach dem Nomen: la montagne la plus haute.")
cloze("Ergänze den Superlativ: La Loire est le fleuve ___ ___ ___ de France. (längste)", [["le"], ["plus"], ["long"]],
      "le fleuve le plus long.")
cloze("Ergänze: Lea est ___ ___ élève de la classe. (die beste)", [["la"], ["meilleure"]], "la meilleure = die beste.")
tf("Paris ist die größte Stadt Frankreichs: Paris est la plus grande ville de France.", True,
   "Richtig. Kurze Adjektive wie grand stehen auch im Superlativ vor dem Nomen.")
mc("Welcher Ausdruck ist richtig?", ["une petite maison", "une maison petite", "un petite maison", "une petit maison"], 0,
   "petit steht vor dem Nomen und wird angeglichen: une petite maison.")
mc("Welcher Ausdruck ist richtig?", ["un film intéressant", "un intéressant film", "une film intéressant", "un film intéressante"], 0,
   "Die meisten Adjektive stehen hinter dem Nomen.")
tf("Die meisten Adjektive stehen im Französischen hinter dem Nomen.", True, "Richtig: un pull rouge, une histoire drôle.")
multi("Welche Adjektive stehen meistens vor dem Nomen?", ["petit", "grand", "beau", "rouge", "intéressant"], [0, 1, 2],
      "Kurze, häufige Adjektive wie petit, grand, beau, jeune, vieux, bon stehen vorn. Farben stehen hinten.")
cloze("Ergänze die richtige Form von „beau“: C'est un ___ hôtel.", [["bel"]], "Vor maskulinem Nomen mit Vokal: bel (un bel hôtel).")
cloze("Ergänze die richtige Form von „vieux“: J'ai un ___ ami.", [["vieil"]], "Vor maskulinem Nomen mit Vokal: vieil.")
mc("Welche Form passt? „une robe ___“ (blau)", ["bleue", "bleu", "bleus", "bleues"], 0, "robe ist feminin Singular: bleue.")
mc("Was bedeutet „Mon vélo est moins cher que ton vélo.“?", ["Mein Fahrrad ist billiger als deins.", "Mein Fahrrad ist teurer als deins.",
                                                             "Mein Fahrrad ist genauso teuer wie deins.", "Mein Fahrrad ist das teuerste."], 0,
   "moins cher = weniger teuer, also billiger.")
match("Ordne zu.", [["plus … que", "mehr … als"], ["moins … que", "weniger … als"], ["aussi … que", "genauso … wie"],
                    ["le plus …", "am meisten …"]], "So vergleicht man im Französischen.")

# ------------------------------------------------------------------ Pronomen (Fortsetzung)
topic("pronoms")
cur["n"] = sum(1 for t in T if t["topic"] == "pronoms")
mc("Welcher Satz ist richtig?", ["Je l'aide.", "Je lui aide.", "Je aide lui.", "J'aide le."], 0,
   "aider qn hat ein direktes Objekt: Je l'aide (Ich helfe ihm/ihr).")
mc("Tu as téléphoné à Lea ? – Oui, je ___ ai téléphoné.", ["lui", "la", "l'", "leur"], 0, "téléphoner à qn → lui, auch im passé composé vor avoir.")
cloze("Ergänze das Pronomen: Tes devoirs ? Je vais ___ faire ce soir.", [["les"]], "les devoirs → les, vor dem Infinitiv.")
cloze("Ergänze das Pronomen: Ce pull ? Je ___ trouve super !", [["le"]], "le pull → le.")
mc("Ergänze: C'est l'homme ___ parle avec Ben.", ["qui", "que", "où", "qu'"], 0, "Nach der Lücke folgt das Verb parle: qui.")
mc("Ergänze: C'est la maison ___ mes grands-parents ont achetée.", ["que", "qui", "où", "leur"], 0,
   "mes grands-parents ist Subjekt, la maison ist Objekt: que.")
tf("Im Satz „Le parc où nous jouons est grand.“ steht „où“ für einen Ort.", True, "Richtig: der Park, in dem wir spielen.")

# ------------------------------------------------------------------ Landeskunde
topic("france")
mc("Wie heißt die Hauptstadt Frankreichs?", ["Paris", "Lyon", "Marseille", "Bordeaux"], 0, "Paris liegt an der Seine.")
mc("Welche große Hafenstadt liegt am Mittelmeer?", ["Marseille", "Brest", "Le Havre", "Lille"], 0,
   "Marseille ist die zweitgrößte Stadt Frankreichs und hat einen großen Mittelmeerhafen.")
mc("Welcher ist der längste Fluss Frankreichs?", ["die Loire", "die Seine", "die Rhône", "der Rhein"], 0,
   "Die Loire ist über 1000 km lang. An ihr liegen viele Schlösser.")
mc("Welcher Fluss fließt durch Paris?", ["die Seine", "die Loire", "die Garonne", "die Rhône"], 0, "Die Seine mündet in den Ärmelkanal.")
mc("Wie heißt der höchste Berg Frankreichs?", ["der Mont Blanc", "die Zugspitze", "das Matterhorn", "der Mont Ventoux"], 0,
   "Der Mont Blanc in den Alpen ist etwa 4800 m hoch.")
mc("Welches Gebirge liegt an der Grenze zu Spanien?", ["die Pyrenäen", "die Alpen", "die Vogesen", "das Zentralmassiv"], 0,
   "Die Pyrenäen trennen Frankreich und Spanien.")
mc("Wann ist der französische Nationalfeiertag?", ["am 14. Juli", "am 1. Mai", "am 3. Oktober", "am 11. November"], 0,
   "Le 14 juillet erinnert an den Sturm auf die Bastille.")
mc("Woran erinnert der 14. Juli?", ["an den Sturm auf die Bastille 1789", "an das Ende des Zweiten Weltkriegs",
                                    "an die Krönung Karls des Großen", "an die Gründung der EU"], 0,
   "Mit dem Sturm auf die Bastille begann die Französische Revolution.")
mc("Welche Farben hat die französische Flagge?", ["Blau, Weiß, Rot", "Rot, Weiß, Grün", "Blau, Gelb, Rot", "Schwarz, Rot, Gold"], 0,
   "Die Trikolore: bleu, blanc, rouge.")
mc("Wie lautet der Wahlspruch der Französischen Republik?", ["Liberté, Égalité, Fraternité", "Einigkeit und Recht und Freiheit",
                                                            "In Vielfalt geeint", "Dieu et mon droit"], 0,
   "Freiheit, Gleichheit, Brüderlichkeit – aus der Zeit der Revolution.")
mc("Wie heißt die französische Nationalhymne?", ["La Marseillaise", "Frère Jacques", "Sur le pont d'Avignon", "Au clair de la lune"], 0,
   "Die Marseillaise entstand 1792.")
mc("Mit welcher Währung bezahlt man in Frankreich?", ["mit dem Euro", "mit dem Franc", "mit dem Pfund", "mit dem Dollar"], 0,
   "Seit 2002 gibt es in Frankreich Euro-Bargeld, vorher den Franc.")
tf("Frankreich hat ungefähr 68 Millionen Einwohner.", True, "Richtig. Deutschland hat etwas mehr, etwa 83 Millionen.")
tf("Frankreich grenzt an Deutschland.", True, "Richtig, zum Beispiel am Rhein bei Straßburg.")
multi("Welche Länder sind Nachbarländer Frankreichs?", ["Belgien", "Spanien", "die Schweiz", "Österreich", "Polen"], [0, 1, 2],
      "Weitere Nachbarn: Luxemburg, Deutschland, Italien, Monaco, Andorra.")
mc("Welche Mittelmeerinsel gehört zu Frankreich?", ["Korsika", "Sardinien", "Mallorca", "Sizilien"], 0, "La Corse – Korsika.")
mc("Was ist „la Francophonie“?", ["die Gemeinschaft der Länder, in denen Französisch gesprochen wird", "ein französischer Radiosender",
                                  "die französische Nationalhymne", "ein Fest in Paris"], 0,
   "Französisch wird auf allen Kontinenten gesprochen.")
multi("In welchen Ländern ist Französisch Amtssprache?", ["Belgien", "die Schweiz", "Kanada", "Senegal", "Österreich"], [0, 1, 2, 3],
      "In Österreich spricht man Deutsch.")
mc("In welcher kanadischen Provinz spricht man vor allem Französisch?", ["Québec", "Ontario", "Alberta", "British Columbia"], 0,
   "Hauptstadt der Provinz ist die Stadt Québec, größte Stadt ist Montréal.")
mc("Auf welchem Kontinent leben die meisten Menschen, die Französisch sprechen?", ["Afrika", "Europa", "Amerika", "Asien"], 0,
   "In vielen Ländern Afrikas, z. B. Senegal, Elfenbeinküste oder Kamerun, ist Französisch eine wichtige Sprache.")
match("Ordne die Sehenswürdigkeiten in Paris zu.", [["la tour Eiffel", "Turm aus Eisen, 1889 gebaut"],
                                                    ["le Louvre", "großes Kunstmuseum mit der Mona Lisa"],
                                                    ["l'Arc de Triomphe", "Triumphbogen an den Champs-Élysées"],
                                                    ["Notre-Dame", "gotische Kathedrale auf einer Seine-Insel"],
                                                    ["le Sacré-Cœur", "weiße Kirche auf dem Montmartre"]],
      "Diese Orte besuchen jedes Jahr Millionen Touristen.")
mc("Welche Stadt ist bekannt für Flugzeugbau und Raumfahrt?", ["Toulouse", "Brest", "Dijon", "Lille"], 0,
   "In Toulouse hat Airbus seinen Hauptsitz.")
mc("Am Zusammenfluss welcher Flüsse liegt Lyon?", ["Rhône und Saône", "Seine und Marne", "Loire und Cher", "Rhein und Mosel"], 0,
   "Lyon ist die drittgrößte Stadt Frankreichs.")
tf("In Straßburg (Strasbourg) hat das Europäische Parlament seinen offiziellen Sitz.", True,
   "Richtig. Straßburg liegt im Elsass, direkt an der Grenze zu Deutschland.")
tf("Der Élysée-Vertrag von 1963 ist der deutsch-französische Freundschaftsvertrag.", True,
   "Richtig. Seitdem gibt es z. B. viele Städtepartnerschaften und Schüleraustausche.")
mc("Wer unterzeichnete 1963 den Élysée-Vertrag?", ["Charles de Gaulle und Konrad Adenauer", "Napoleon und Bismarck",
                                                   "Emmanuel Macron und Angela Merkel", "François Mitterrand und Helmut Kohl"], 0,
   "Der französische Präsident de Gaulle und der deutsche Bundeskanzler Adenauer.")
mc("Was ist die „Tour de France“?", ["ein Radrennen", "eine Segelregatta", "ein Marathon", "ein Autorennen"], 0,
   "Das berühmte Radrennen findet jedes Jahr im Juli statt und endet in Paris.")
mc("Was ist „la bise“ bei der Begrüßung?", ["Küsschen auf die Wangen", "ein fester Händedruck", "eine Verbeugung", "ein Winken"], 0,
   "Unter Freunden und in der Familie begrüßt man sich oft mit Wangenküsschen.")
tf("Das französische Festland (ohne Überseegebiete) ist seit 2016 in 13 Regionen eingeteilt.", True,
   "Richtig, z. B. Bretagne, Normandie, Grand Est oder Provence-Alpes-Côte d'Azur.")
short("Wie heißt die Hauptstadt Belgiens?", ["Brüssel", "Bruxelles", "Bruessel"], "In Brüssel spricht man vor allem Französisch.")
mc("Welche Länder verbindet der Tunnel unter dem Ärmelkanal?", ["Frankreich und Großbritannien", "Frankreich und Spanien",
                                                               "Frankreich und Italien", "Frankreich und Belgien"], 0,
   "Der Tunnel ist etwa 50 km lang. Der Zug heißt Eurostar.")
tf("Der TGV ist ein französischer Hochgeschwindigkeitszug.", True, "TGV = train à grande vitesse.")
mc("Welche Comicfigur stammt aus Frankreich?", ["Astérix", "Micky Maus", "Spider-Man", "Garfield"], 0,
   "Astérix ist ein Gallier, der gegen die Römer kämpft.")
mc("Wer schrieb „Der kleine Prinz“ (Le Petit Prince)?", ["Antoine de Saint-Exupéry", "Victor Hugo", "Jules Verne", "Molière"], 0,
   "Das Buch erschien 1943.")
mc("Welches Buch schrieb Jules Verne?", ["In 80 Tagen um die Welt", "Die drei Musketiere", "Der kleine Prinz", "Die Elenden"], 0,
   "Jules Verne schrieb viele Abenteuerromane. Die drei Musketiere ist von Alexandre Dumas.")
match("Ordne die Städte zu.", [["Paris", "Hauptstadt an der Seine"], ["Marseille", "Hafenstadt am Mittelmeer"],
                               ["Bordeaux", "Stadt an der Garonne, bekannt für Wein"], ["Lille", "Großstadt im Norden nahe Belgien"],
                               ["Nice", "Stadt an der Côte d'Azur"]], "Frankreich hat viele bedeutende Städte.")
order("Ordne die Städte von Norden nach Süden.", ["Lille", "Paris", "Lyon", "Marseille"], "Lille liegt ganz im Norden, Marseille am Mittelmeer.")
tf("Die Seine mündet in den Ärmelkanal.", True, "Richtig, bei Le Havre.")
mc("Wie viele Einwohner hat die Stadt Paris (ohne Vororte) ungefähr?", ["gut 2 Millionen", "20 Millionen", "500 000", "8 Millionen"], 0,
   "Mit dem ganzen Großraum sind es über 12 Millionen.")
vocab([
    ("le pays", "das Land", ["der Staat"]), ("la capitale", "die Hauptstadt", []), ("le fleuve", "der Fluss", ["der Strom"]),
    ("la région", "die Region", []), ("la frontière", "die Grenze", []), ("l'île", "die Insel", []),
    ("la côte", "die Küste", []), ("la forêt", "der Wald", []), ("le château", "das Schloss", ["die Burg"]), ("la tour", "der Turm", []),
], tip="Wörter für Erdkunde und Reisen. Achte auf die Akzente.")
free("Stell auf Französisch eine Stadt in Frankreich vor (4 Sätze): Wo liegt sie, was gibt es dort, was möchtest du sehen?",
     "Marseille est une grande ville dans le sud de la France. Elle est au bord de la mer Méditerranée. Il y a un grand port et "
     "beaucoup de plages. Je voudrais visiter le Vieux-Port.",
     ["Lage der Stadt", "mindestens zwei Sehenswürdigkeiten mit il y a", "ein Wunsch mit je voudrais", "Sätze verständlich"])

# ====================================================================== Klasse 9/10
# ------------------------------------------------------------------ Erzählen in der Vergangenheit (Kl. 9/10)
topic("recit")
for subj, inf, ans, ex in [
    ("je", "parler", "je parlais", "imparfait: Stamm der nous-Form (parl-ons) + -ais."),
    ("tu", "finir", "tu finissais", "nous finissons → Stamm finiss- + -ais."),
    ("il", "faire", "il faisait", "nous faisons → Stamm fais- + -ait."),
    ("nous", "chanter", "nous chantions", "nous-Form im imparfait: -ions."),
    ("vous", "avoir", "vous aviez", "nous avons → Stamm av- + -iez."),
    ("ils", "être", "ils étaient", "être hat im imparfait den Sonderstamm ét-: ils étaient."),
    ("elle", "prendre", "elle prenait", "nous prenons → Stamm pren- + -ait."),
    ("on", "aller", "on allait", "nous allons → Stamm all- + -ait (on wie il)."),
    ("je", "manger", "je mangeais", "Vor -ais bleibt das e, damit das g weich klingt: je mangeais."),
    ("je", "commencer", "je commençais", "Vor a wird c zu ç: je commençais."),
    ("nous", "lire", "nous lisions", "nous lisons → Stamm lis- + -ions."),
    ("elles", "vouloir", "elles voulaient", "nous voulons → Stamm voul- + -aient."),
    ("tu", "pouvoir", "tu pouvais", "nous pouvons → Stamm pouv- + -ais."),
    ("nous", "étudier", "nous étudiions", "Stamm étudi- + -ions: Deshalb schreibt man zwei i: nous étudiions."),
    ("vous", "dire", "vous disiez", "nous disons → Stamm dis- + -iez."),
    ("ils", "boire", "ils buvaient", "nous buvons → Stamm buv- + -aient."),
]:
    alt = ans.split(" ", 1)[1]
    fr(f"Bilde das imparfait: {subj} ({inf})", [ans, alt], ex, "Stamm der nous-Form im Präsens + Endung", strict=True)
fr("Bilde das imparfait: je (être)", ["j'étais", "étais"], "être: j'étais, tu étais, il était, nous étions, vous étiez, ils étaient.",
   "Sonderstamm ét-", strict=True)
fr("Bilde das imparfait: il (pleuvoir)", ["il pleuvait", "pleuvait"], "pleuvoir → il pleuvait (es regnete).", strict=True)
mc("Wie bildet man den Stamm des imparfait?", ["nous-Form des Präsens ohne -ons", "Infinitiv ohne -er/-ir/-re",
                                                "Partizip ohne Endung", "je-Form des Präsens"], 0,
   "Beispiel: nous finissons → finiss- → je finissais. Einzige Ausnahme: être (ét-).")
match("Ordne die Endungen des imparfait zu.", [["je", "-ais"], ["il / elle / on", "-ait"], ["nous", "-ions"], ["vous", "-iez"],
                                                ["ils / elles", "-aient"]],
      "je und tu haben beide -ais. -ais, -ait und -aient klingen gleich.")
tf("Die Formen „je parlais“, „il parlait“ und „ils parlaient“ klingen gleich.", True,
   "Richtig. Man hört überall [ɛ] am Ende; nur die Schreibung unterscheidet sich.")
mc("Wofür benutzt man das imparfait?", ["für Beschreibungen, Zustände und Gewohnheiten in der Vergangenheit",
                                        "für einmalige, abgeschlossene Handlungen", "nur für die Zukunft",
                                        "nur für Befehle"], 0,
   "Das imparfait malt den Hintergrund (Wie war es? Was war üblich?). Das passé composé erzählt die Ereignisse.")
mc("Welche Zeitform passt? „Quand j'étais petit, je ___ souvent chez ma grand-mère.“ (aller)",
   ["allais", "suis allé", "vais", "irai"], 0, "souvent und eine Gewohnheit in der Kindheit → imparfait.")
mc("Welche Zeitform passt? „Soudain, quelqu'un ___ à la porte.“ (frapper)", ["a frappé", "frappait", "frappe", "frappera"], 0,
   "soudain (plötzlich) leitet ein einmaliges Ereignis ein → passé composé.")
mc("Welche Zeitform passt? „Il ___ froid et la neige tombait.“ (faire)", ["faisait", "a fait", "fera", "fait"], 0,
   "Wetter als Hintergrund einer Erzählung → imparfait.")
multi("Welche Signalwörter deuten eher auf das imparfait hin?", ["d'habitude", "tous les jours", "souvent", "soudain", "tout à coup"],
      [0, 1, 2], "soudain und tout à coup (plötzlich) leiten einmalige Ereignisse ein → passé composé.")
multi("Welche Ausdrücke leiten eher ein einmaliges Ereignis (passé composé) ein?", ["un jour", "tout à coup", "à ce moment-là",
                                                                                     "chaque été", "autrefois"], [0, 1, 2],
      "chaque été (jeden Sommer) und autrefois (früher) beschreiben Gewohnheiten → imparfait.")
cloze("Setze die Verben ein: Je ___ (regarder) un film quand le téléphone ___ (sonner).", [["regardais"], ["a sonné"]],
      "Die laufende Handlung (Hintergrund) steht im imparfait, die neu einsetzende Handlung im passé composé.",
      "Was lief schon, was kam dazu?")
cloze("Setze die Verben ein: Quand nous ___ (arriver) à la plage, il ___ (pleuvoir).", [["sommes arrivés", "sommes arrivées"], ["pleuvait"]],
      "Ankommen ist ein einmaliges Ereignis (passé composé mit être), das Wetter ist Hintergrund (imparfait).")
cloze("Setze die Verben ein: Autrefois, Lea ___ (habiter) à Erfurt. En 2024, elle ___ (déménager) à Lyon.", [["habitait"], ["a déménagé"]],
      "autrefois → Zustand (imparfait); en 2024 → einmaliger Umzug (passé composé).")
cloze("Setze das Verb im imparfait ein: Pendant que Ben ___ (faire) ses devoirs, sa sœur jouait du piano.", [["faisait"]],
      "pendant que (während) verbindet zwei gleichzeitig ablaufende Handlungen → beide im imparfait.")
cloze("Setze das Verb ein: Chaque samedi, nous ___ (aller) au marché.", [["allions"]], "chaque samedi = Gewohnheit → imparfait.")
cloze("Setze das Verb ein: Hier soir, Jonas ___ (rentrer) à minuit.", [["est rentré"]],
      "hier soir + einmalige Handlung → passé composé; rentrer bildet es mit être.")
tf("In einer Erzählung beschreibt das imparfait oft den Hintergrund, das passé composé die Handlung im Vordergrund.", True,
   "Richtig. Man fragt: Wie war die Situation? (imparfait) – Was ist dann passiert? (passé composé)")
tf("„Il était une fois …“ ist der typische Anfang französischer Märchen und steht im imparfait.", True,
   "Richtig. Il était une fois … = Es war einmal …")
tf("Nach „soudain“ steht meistens das imparfait.", False, "Falsch. soudain leitet ein plötzliches Ereignis ein → passé composé.")
mc("Was bedeutet „Quand j'avais dix ans, je voulais devenir pilote.“?", ["Als ich zehn war, wollte ich Pilot werden.",
                                                                        "Mit zehn bin ich Pilot geworden.",
                                                                        "Wenn ich zehn bin, will ich Pilot werden.",
                                                                        "Ich war zehn, als ich Pilot wurde."], 0,
   "avais und voulais sind imparfait: Zustand und Wunsch in der Vergangenheit.")
fr("Übersetze: Als ich klein war, wohnte ich in Gera.", ["Quand j'étais petit, j'habitais à Gera.",
                                                       "Quand j'étais petite, j'habitais à Gera.",
                                                       "Quand j'étais petit j'habitais à Gera.",
                                                       "Quand j'étais petite j'habitais à Gera."],
   "Zustand und Wohnen in der Vergangenheit → imparfait.", "quand + imparfait")
fr("Übersetze: Früher spielten wir oft Karten.", ["Autrefois, nous jouions souvent aux cartes.", "Avant, nous jouions souvent aux cartes.",
                                                  "Autrefois, on jouait souvent aux cartes.", "Avant, on jouait souvent aux cartes.",
                                                  "Autrefois nous jouions souvent aux cartes.", "Avant nous jouions souvent aux cartes."],
   "Gewohnheit → imparfait. jouer à + les cartes → aux cartes.", "autrefois / avant")
VACANCES = ("L'été dernier, Mia était en vacances en Bretagne avec ses parents. Il faisait beau et la mer était calme. "
            "Tous les matins, Mia allait à la plage et elle nageait. Un jour, elle a trouvé un petit chien sur la plage. "
            "Il était seul et il avait faim. Mia lui a donné un morceau de pain et elle a appelé le numéro sur son collier. "
            "Une heure plus tard, la propriétaire est arrivée. Elle était très contente.")
mc("Wo war Mia im Urlaub?", ["in der Bretagne", "in der Provence", "in Paris", "in Belgien"], 0, "Mia était en vacances en Bretagne.",
   text=VACANCES)
tf("Mia ging jeden Morgen an den Strand.", True, "Tous les matins, Mia allait à la plage – eine Gewohnheit im imparfait.", text=VACANCES)
mc("Was hat Mia eines Tages gefunden?", ["einen kleinen Hund", "eine Katze", "ein Handy", "einen Geldbeutel"], 0,
   "Un jour, elle a trouvé un petit chien – ein einmaliges Ereignis im passé composé.", text=VACANCES)
multi("Welche Verben im Text stehen im imparfait?", ["faisait", "allait", "avait", "a trouvé", "est arrivée"], [0, 1, 2],
      "a trouvé und est arrivée sind passé composé (Ereignisse).", text=VACANCES)
mc("Warum steht „elle a appelé“ im passé composé?", ["weil es eine einmalige Handlung in der Geschichte ist",
                                                     "weil es eine Gewohnheit ist", "weil es das Wetter beschreibt",
                                                     "weil es in der Zukunft liegt"], 0,
   "Anrufen ist ein abgeschlossener Schritt der Handlung.", text=VACANCES)
for subj, ans, ex in [
    ("j' (manger)", ["j'avais mangé", "avais mangé"], "plus-que-parfait = imparfait von avoir + Partizip: j'avais mangé."),
    ("elle (partir)", ["elle était partie", "était partie"], "partir bildet es mit être, Angleichung: elle était partie."),
    ("nous (finir)", ["nous avions fini", "avions fini"], "nous avions + fini."),
    ("ils (arriver)", ["ils étaient arrivés", "étaient arrivés"], "arriver mit être, Plural maskulin: ils étaient arrivés."),
    ("tu (oublier)", ["tu avais oublié", "avais oublié"], "tu avais + oublié."),
    ("vous (voir)", ["vous aviez vu", "aviez vu"], "voir → vu: vous aviez vu."),
]:
    fr(f"Bilde das plus-que-parfait: {subj}", ans, ex, "imparfait von avoir/être + Partizip", strict=True)
mc("Wie bildet man das plus-que-parfait?", ["imparfait von avoir oder être + Partizip", "Präsens von avoir oder être + Partizip",
                                            "Präsens von aller + Infinitiv", "Infinitiv + Endungen -ais, -ait"], 0,
   "Wie das passé composé, nur steht das Hilfsverb im imparfait: j'avais vu, j'étais venu(e).")
tf("Das plus-que-parfait drückt aus, dass etwas vor einem anderen Ereignis in der Vergangenheit passiert war.", True,
   "Richtig. Es entspricht dem deutschen Plusquamperfekt (ich hatte gesehen).")
cloze("Setze das plus-que-parfait ein: Quand je suis arrivé à la gare, le train ___ déjà ___ (partir).", [["était"], ["parti"]],
      "Der Zug fuhr vor meiner Ankunft ab → plus-que-parfait mit être.", "Was geschah zuerst?")
cloze("Setze das plus-que-parfait ein: Ben n'avait pas faim parce qu'il ___ déjà ___ (manger).", [["avait"], ["mangé"]],
      "Das Essen lag vor dem Zeitpunkt der Erzählung → avait mangé.")
mc("Was bedeutet „Elle avait oublié ses clés.“?", ["Sie hatte ihre Schlüssel vergessen.", "Sie vergaß ihre Schlüssel.",
                                                  "Sie hat ihre Schlüssel vergessen.", "Sie wird ihre Schlüssel vergessen."], 0,
   "avait oublié = plus-que-parfait = hatte vergessen.")
match("Ordne die Zeitformen zu.", [["je jouais", "imparfait"], ["j'ai joué", "passé composé"], ["j'avais joué", "plus-que-parfait"],
                                   ["je vais jouer", "futur composé"], ["je joue", "présent"]],
      "Achte auf das Hilfsverb und seine Zeitform.")
order("Bring die Ereignisse in die zeitliche Reihenfolge (zuerst geschehen zuerst).",
      ["Jonas avait acheté des billets.", "Il est allé au concert avec Lea.", "Après le concert, ils ont mangé une pizza."],
      "avait acheté (plus-que-parfait) liegt vor den Ereignissen im passé composé.")
order("Bring die Erzählung in eine sinnvolle Reihenfolge.", ["Il était une fois un roi qui vivait dans un grand château.",
                                                             "Un jour, une jeune fille est arrivée au château.",
                                                             "Elle a demandé à parler au roi.",
                                                             "Finalement, le roi l'a aidée."],
      "Erst der Hintergrund (imparfait), dann die Ereignisse (passé composé), am Schluss finalement.")
match("Ordne die Erzähl-Konnektoren zu.", [["d'abord", "zuerst"], ["ensuite", "danach"], ["tout à coup", "plötzlich"],
                                           ["finalement", "schließlich"], ["pendant que", "während"]],
      "Mit diesen Wörtern gliedert man eine Erzählung.")
mc("Welcher Satz ist richtig?", ["Hier, il faisait beau et nous sommes allés au parc.", "Hier, il a fait beau et nous allions au parc une fois.",
                                 "Hier, il faisait beau et nous allons au parc.", "Hier, il fait beau et nous sommes allés au parc."], 0,
   "Wetter als Hintergrund → imparfait; einmaliger Ausflug → passé composé.")
fr("Übersetze: Ich las, als meine Mutter nach Hause kam.", ["Je lisais quand ma mère est rentrée.",
                                                          "Je lisais quand ma mère est rentrée à la maison.",
                                                          "Je lisais quand ma mère est arrivée à la maison.",
                                                          "Je lisais quand ma mère est arrivée."],
   "laufende Handlung → imparfait (lisais); neue Handlung → passé composé (est rentrée).", "imparfait + passé composé")
free("Erzähle auf Französisch ein Erlebnis aus deiner Kindheit (5–6 Sätze). Beschreibe den Hintergrund im imparfait und die Ereignisse im passé composé.",
     "Quand j'avais huit ans, j'habitais dans un petit village. Il y avait une rivière derrière notre maison. Un jour, je suis tombé "
     "dans l'eau. Mon frère m'a aidé à sortir. J'avais très peur, mais après, nous avons beaucoup ri.",
     ["Hintergrund und Zustände im imparfait", "Ereignisse im passé composé", "Hilfsverb und Partizip richtig",
      "Konnektoren (un jour, après, finalement)", "verständlicher Zusammenhang"])

# ------------------------------------------------------------------ futur simple und si-Sätze Typ I (Kl. 9)
topic("futur_simple")
for subj, inf, ans, ex in [
    ("je", "parler", "je parlerai", "Regelmäßig: Infinitiv + Endung: parler + -ai."),
    ("tu", "finir", "tu finiras", "finir + -as."),
    ("il", "vendre", "il vendra", "Bei -re-Verben fällt das e weg: vendr- + -a."),
    ("nous", "jouer", "nous jouerons", "jouer + -ons."),
    ("vous", "choisir", "vous choisirez", "choisir + -ez."),
    ("ils", "prendre", "ils prendront", "prendr- + -ont."),
    ("elle", "écrire", "elle écrira", "écrir- + -a."),
    ("nous", "partir", "nous partirons", "partir + -ons."),
    ("je", "être", "je serai", "être hat den Stamm ser-: je serai."),
    ("tu", "avoir", "tu auras", "avoir hat den Stamm aur-: tu auras."),
    ("il", "aller", "il ira", "aller hat den Stamm ir-: il ira."),
    ("nous", "faire", "nous ferons", "faire hat den Stamm fer-: nous ferons."),
    ("elles", "venir", "elles viendront", "venir hat den Stamm viendr-: elles viendront."),
    ("je", "pouvoir", "je pourrai", "pouvoir → pourr- (zwei r)."),
    ("vous", "voir", "vous verrez", "voir → verr- (zwei r)."),
    ("tu", "vouloir", "tu voudras", "vouloir → voudr-."),
    ("ils", "savoir", "ils sauront", "savoir → saur-."),
    ("je", "devoir", "je devrai", "devoir → devr-."),
    ("il", "falloir", "il faudra", "falloir gibt es nur mit il: il faudra (man wird … müssen)."),
    ("j'", "envoyer", "j'enverrai", "envoyer → enverr-: j'enverrai."),
    ("j'", "acheter", "j'achèterai", "acheter bekommt einen accent grave: j'achèterai."),
    ("tu", "appeler", "tu appelleras", "appeler verdoppelt das l: tu appelleras."),
]:
    alt = ans.split("'", 1)[1] if ans.startswith("j'") else ans.split(" ", 1)[1]
    fr(f"Bilde das futur simple: {subj} ({inf})", [ans, alt], ex, "Stamm + -ai, -as, -a, -ons, -ez, -ont", strict=True)
match("Ordne die Endungen des futur simple zu.", [["je", "-ai"], ["tu", "-as"], ["il / elle / on", "-a"], ["nous", "-ons"],
                                                  ["vous", "-ez"], ["ils / elles", "-ont"]],
      "Die Endungen sehen aus wie das Präsens von avoir: ai, as, a, (av)ons, (av)ez, ont.")
match("Ordne den Stamm im futur simple zu.", [["être", "ser-"], ["avoir", "aur-"], ["aller", "ir-"], ["faire", "fer-"], ["venir", "viendr-"]],
      "Diese unregelmäßigen Stämme musst du auswendig lernen. Die Endungen bleiben immer gleich.")
mc("Woraus bildet man das futur simple regelmäßiger Verben?", ["aus dem Infinitiv (bei -re ohne e) + Endung",
                                                               "aus der nous-Form des Präsens + Endung",
                                                               "aus avoir + Partizip", "aus aller + Infinitiv"], 0,
   "parler → je parlerai, finir → je finirai, prendre → je prendrai.")
tf("Im futur simple hört man vor der Endung immer ein r.", True,
   "Richtig: je parlerai, je serai, j'irai. Das r ist das Erkennungszeichen des futur simple.")
mc("Welche Form ist das futur simple von „aller“ (nous)?", ["nous irons", "nous allerons", "nous allons", "nous irions"], 0,
   "aller → ir-: nous irons. nous irions wäre conditionnel.")
mc("Welche Form ist richtig?", ["Demain, il fera beau.", "Demain, il faira beau.", "Demain, il fairera beau.", "Demain, il fera-t-il beau."], 0,
   "faire → fer-: il fera.")
tf("Das futur simple drückt eher feste Vorhersagen und spätere Ereignisse aus, das futur composé eher Pläne in naher Zukunft.", True,
   "Richtig. Im Alltag sind beide oft austauschbar: Je vais partir / Je partirai.")
cloze("Setze das futur simple ein: Dans vingt ans, nous ___ (habiter) peut-être sur Mars.", [["habiterons"]], "habiter + -ons.")
cloze("Setze das futur simple ein: L'année prochaine, Mia ___ (avoir) seize ans.", [["aura"]], "avoir → aur- + -a.")
cloze("Setze das futur simple ein: Je te ___ (téléphoner) ce soir.", [["téléphonerai"]], "téléphoner + -ai.")
cloze("Setze das futur simple ein: Vous ___ (être) les bienvenus !", [["serez"]], "être → ser- + -ez.")
mc("Welche Zeitformen stehen im si-Satz Typ I (reale Bedingung)?", ["si + présent, Hauptsatz im futur simple",
                                                                     "si + futur simple, Hauptsatz im présent",
                                                                     "si + imparfait, Hauptsatz im conditionnel",
                                                                     "si + futur simple, Hauptsatz im futur simple"], 0,
   "Beispiel: S'il pleut, je resterai à la maison.")
tf("Nach „si“ (wenn, falls) steht im Französischen nie das futur simple.", True,
   "Richtig: Si tu viens … (nicht: Si tu viendras …).")
for q, gaps, ex in [
    ("Si tu ___ (venir), nous ___ (faire) une fête.", [["viens"], ["ferons"]], "si + présent (viens), Hauptsatz im futur (ferons)."),
    ("S'il ___ (pleuvoir) demain, je ___ (rester) à la maison.", [["pleut"], ["resterai"]], "si + présent (pleut), Folge im futur (resterai)."),
    ("Si vous ___ (travailler) bien, vous ___ (réussir) l'examen.", [["travaillez"], ["réussirez"]], "Präsens im si-Satz, futur im Hauptsatz."),
    ("Si nous ___ (prendre) le train, nous ___ (arriver) plus vite.", [["prenons"], ["arriverons"]], "prendre: nous prenons; arriver → arriverons."),
    ("Si Ben ___ (avoir) le temps, il ___ (aller) au concert.", [["a"], ["ira"]], "avoir: il a; aller → ira."),
    ("Je t'___ (aider) si tu ___ (vouloir).", [["aiderai"], ["veux"]], "Der si-Satz kann auch hinten stehen: futur – si + présent."),
]:
    cloze("Ergänze den si-Satz (Typ I): " + q, gaps, ex, "si + présent → futur simple")
mc("Welcher Satz ist richtig?", ["Si tu as faim, je préparerai des pâtes.", "Si tu auras faim, je préparerai des pâtes.",
                                 "Si tu as faim, je préparais des pâtes.", "Si tu auras faim, je prépare des pâtes."], 0,
   "si + présent, Hauptsatz im futur simple.")
tf("Nach „quand“ steht im Französischen das futur simple, wenn die Handlung in der Zukunft liegt: Quand je serai grand, …", True,
   "Richtig. Anders als im Deutschen („Wenn ich groß bin …“) steht nach quand das futur.")
fr("Übersetze: Wenn ich groß bin, werde ich Ärztin. (quand)", ["Quand je serai grande, je serai médecin.",
                                                              "Quand je serai grande, je deviendrai médecin.",
                                                              "Quand je serai grande je serai médecin."],
   "Nach quand mit Zukunftsbezug steht das futur simple. Berufe ohne Artikel: je serai médecin.", "quand + futur simple")
fr("Übersetze: Wenn es morgen schön ist, gehen wir an den Strand. (futur simple)", ["S'il fait beau demain, nous irons à la plage.",
                                                                                   "S'il fait beau demain, on ira à la plage.",
                                                                                   "Si il fait beau demain, nous irons à la plage.",
                                                                                   "S'il fait beau demain nous irons à la plage."],
   "si + il → s'il; si + présent, Hauptsatz im futur simple.", "S'il fait beau …")
tf("Vor „il“ und „ils“ wird „si“ zu „s'“.", True, "Richtig: s'il, s'ils. Aber: si elle, si on.")
mc("Welche Form passt? „___ elle vient, on ira au cinéma.“", ["Si", "S'", "Se", "Ce"], 0, "Nur vor il/ils wird si zu s'. Vor elle bleibt si.")
AVENIR = ("Dans dix ans, Jonas aura vingt-cinq ans. Il espère qu'il travaillera comme ingénieur dans une entreprise d'énergie solaire. "
          "Il habitera peut-être au Canada, parce qu'il aime la nature et qu'il veut parler français tous les jours. "
          "S'il gagne assez d'argent, il achètera une petite maison au bord d'un lac. Mais d'abord, il devra passer son bac !")
mc("Welchen Beruf möchte Jonas haben?", ["Ingenieur", "Lehrer", "Koch", "Pilot"], 0, "Il travaillera comme ingénieur.", text=AVENIR)
mc("Warum möchte Jonas vielleicht in Kanada leben?", ["weil er die Natur mag und jeden Tag Französisch sprechen will",
                                                      "weil seine Familie dort wohnt", "weil es dort warm ist",
                                                      "weil er dort studieren muss"], 0,
   "… parce qu'il aime la nature et qu'il veut parler français tous les jours.", text=AVENIR)
tf("Jonas hat sein Abitur schon bestanden.", False, "Falsch: Mais d'abord, il devra passer son bac !", text=AVENIR)
multi("Welche Verben im Text stehen im futur simple?", ["aura", "travaillera", "habitera", "aime", "gagne"], [0, 1, 2],
      "aime und gagne stehen im Präsens (gagne im si-Satz).", text=AVENIR)
mc("Was bedeutet „Il faudra être patient.“?", ["Man wird geduldig sein müssen.", "Er wird geduldig sein.",
                                              "Man musste geduldig sein.", "Er ist nie geduldig."], 0, "il faudra = futur von il faut.")
match("Ordne die Zeitangaben für die Zukunft zu.", [["dans dix ans", "in zehn Jahren"], ["l'année prochaine", "nächstes Jahr"],
                                                    ["un jour", "eines Tages"], ["plus tard", "später"], ["à l'avenir", "in Zukunft"]],
      "Diese Ausdrücke stehen oft mit dem futur simple.")
order("Bring die Wörter in die richtige Reihenfolge.", ["Si", "tu", "viens", "nous", "irons", "au cinéma"],
      "si + Subjekt + présent, dann Subjekt + futur simple.")
fr("Übersetze: Ich werde dir eine Nachricht schicken.", ["Je t'enverrai un message."], "envoyer → enverr-; te → t' vor Vokal.",
   "envoyer, Pronomen vor dem Verb")
free("Wie stellst du dir dein Leben in 15 Jahren vor? Schreib 5 Sätze im futur simple, davon mindestens einen si-Satz.",
     "Dans quinze ans, j'aurai trente ans. J'habiterai dans une grande ville. Je travaillerai comme architecte. "
     "J'aurai peut-être un chien. Si j'ai assez d'argent, je ferai le tour du monde.",
     ["Verben im futur simple richtig", "unregelmäßige Stämme (aurai, serai, ferai …)", "ein si-Satz mit présent + futur",
      "Zeitangaben für die Zukunft"])

# ------------------------------------------------------------------ conditionnel und si-Sätze Typ II (Kl. 9/10)
topic("conditionnel")
for subj, inf, ans, ex in [
    ("je", "vouloir", "je voudrais", "conditionnel = Stamm des futur simple (voudr-) + Endungen des imparfait (-ais)."),
    ("tu", "pouvoir", "tu pourrais", "pourr- + -ais."),
    ("il", "aimer", "il aimerait", "aimer + -ait."),
    ("nous", "faire", "nous ferions", "fer- + -ions."),
    ("vous", "devoir", "vous devriez", "devr- + -iez."),
    ("ils", "être", "ils seraient", "ser- + -aient."),
    ("elle", "aller", "elle irait", "ir- + -ait."),
    ("on", "pouvoir", "on pourrait", "pourr- + -ait: on pourrait = man könnte / wir könnten."),
    ("nous", "venir", "nous viendrions", "viendr- + -ions."),
    ("tu", "prendre", "tu prendrais", "prendr- + -ais."),
    ("vous", "savoir", "vous sauriez", "saur- + -iez."),
    ("il", "falloir", "il faudrait", "faudr- + -ait: il faudrait = man müsste / man sollte."),
    ("elles", "finir", "elles finiraient", "finir + -aient."),
    ("je", "préférer", "je préférerais", "préférer + -ais. Die Akzente des Infinitivs bleiben."),
]:
    fr(f"Bilde das conditionnel présent: {subj} ({inf})", [ans, ans.split(" ", 1)[1]], ex, "Stamm des futur + -ais, -ait, -ions …",
       strict=True)
fr("Bilde das conditionnel présent: j' (avoir)", ["j'aurais", "aurais"], "aur- + -ais: j'aurais.", strict=True)
mc("Wie bildet man das conditionnel présent?", ["Stamm des futur simple + Endungen des imparfait",
                                                "Stamm des imparfait + Endungen des futur simple",
                                                "avoir + Partizip", "Infinitiv + Endungen des Präsens"], 0,
   "je parlerais = parler- (futur) + -ais (imparfait).")
mc("Welche Form ist conditionnel (nicht futur)?", ["je serais", "je serai", "je suis", "j'étais"], 0,
   "je serai (futur) endet auf -ai, je serais (conditionnel) auf -ais.")
mc("Welche Form ist futur simple (nicht conditionnel)?", ["nous irons", "nous irions", "nous allions", "nous allons"], 0,
   "nous irons (futur) – nous irions (conditionnel) – nous allions (imparfait) – nous allons (présent).")
match("Wofür benutzt man das conditionnel? Ordne die Beispiele zu.", [["Je voudrais un café, s'il vous plaît.", "höfliche Bitte"],
                                                                     ["Tu devrais dormir plus.", "Ratschlag"],
                                                                     ["On pourrait aller au cinéma ?", "Vorschlag"],
                                                                     ["J'aimerais visiter le Québec.", "Wunsch"],
                                                                     ["Si j'avais le temps, je lirais plus.", "irreale Bedingung"]],
      "Das conditionnel macht Aussagen höflicher, vorsichtiger oder hypothetisch.")
mc("Wie bittest du eine fremde Person am höflichsten um Hilfe?", ["Pourriez-vous m'aider, s'il vous plaît ?", "Aide-moi !",
                                                                  "Tu m'aides ?", "Vous m'aidez !"], 0,
   "pourriez-vous (conditionnel von pouvoir) + s'il vous plaît ist sehr höflich.")
fr("Gib einen Ratschlag mit „devoir“ im conditionnel: Du solltest mehr Wasser trinken.", ["Tu devrais boire plus d'eau.",
                                                                                      "Tu devrais boire davantage d'eau."],
   "tu devrais = du solltest. Nach plus steht de: plus d'eau.", "tu devrais + Infinitiv")
fr("Mach einen Vorschlag: Wir könnten ins Museum gehen. (mit on)", ["On pourrait aller au musée.", "On pourrait aller au musée ?"],
   "on pourrait + Infinitiv ist ein typischer Vorschlag.", "on pourrait")
fr("Übersetze höflich: Ich hätte gern eine Fahrkarte nach Lyon.", ["Je voudrais un billet pour Lyon.", "J'aimerais un billet pour Lyon.",
                                                                 "Je voudrais un billet pour Lyon, s'il vous plaît.",
                                                                 "J'aimerais un billet pour Lyon, s'il vous plaît."],
   "je voudrais / j'aimerais = ich hätte gern.", "je voudrais")
mc("Welche Zeitformen stehen im si-Satz Typ II (unwahrscheinliche oder irreale Bedingung)?",
   ["si + imparfait, Hauptsatz im conditionnel présent", "si + présent, Hauptsatz im futur simple",
    "si + conditionnel, Hauptsatz im imparfait", "si + futur simple, Hauptsatz im conditionnel"], 0,
   "Beispiel: Si j'étais riche, je voyagerais partout.")
tf("Nach „si“ steht nie das conditionnel.", True, "Richtig: Si j'avais … (nicht: Si j'aurais …).")
for q, gaps, ex in [
    ("Si j'___ (avoir) plus de temps, je ___ (faire) du théâtre.", [["avais"], ["ferais"]], "si + imparfait (avais), Folge im conditionnel (ferais)."),
    ("Si nous ___ (être) en vacances, nous ___ (aller) à la mer.", [["étions"], ["irions"]], "étions (imparfait) – irions (conditionnel)."),
    ("Si tu ___ (parler) plus lentement, je te ___ (comprendre) mieux.", [["parlais"], ["comprendrais"]], "parlais – comprendrais."),
    ("Si Lea ___ (pouvoir), elle ___ (adopter) un chien.", [["pouvait"], ["adopterait"]], "pouvait – adopterait."),
    ("Qu'est-ce que vous ___ (faire) si vous ___ (gagner) au loto ?", [["feriez"], ["gagniez"]], "Hauptsatz vorn: feriez (conditionnel) – si gagniez (imparfait)."),
    ("S'il ___ (faire) beau, on ___ (pouvoir) faire un pique-nique.", [["faisait"], ["pourrait"]], "faisait – pourrait."),
    ("Si j'___ (être) ministre de l'Environnement, je ___ (protéger) les forêts.", [["étais"], ["protégerais"]], "étais – protégerais."),
]:
    cloze("Ergänze den si-Satz (Typ II): " + q, gaps, ex, "si + imparfait → conditionnel")
mc("Welcher Satz ist richtig?", ["Si j'étais toi, je partirais.", "Si je serais toi, je partirais.", "Si j'étais toi, je partirai.",
                                 "Si je serais toi, je partais."], 0, "si + imparfait, Hauptsatz im conditionnel.")
mc("Was bedeutet „Si j'avais un vélo, j'irais à l'école à vélo.“?", ["Wenn ich ein Fahrrad hätte, würde ich mit dem Rad zur Schule fahren.",
                                                                   "Wenn ich ein Fahrrad habe, fahre ich mit dem Rad zur Schule.",
                                                                   "Als ich ein Fahrrad hatte, fuhr ich mit dem Rad zur Schule.",
                                                                   "Ich werde ein Fahrrad haben und zur Schule fahren."], 0,
   "si + imparfait + conditionnel = irreale Bedingung (hätte … würde).")
tf("„S'il pleut, je resterai à la maison.“ ist ein si-Satz vom Typ II.", False,
   "Falsch. si + présent + futur ist Typ I (reale Bedingung). Typ II: S'il pleuvait, je resterais à la maison.")
match("Ordne die si-Sätze ihrem Typ zu.", [["Si tu viens, je serai content.", "Typ I: wahrscheinlich, reale Bedingung"],
                                          ["Si tu venais, je serais content.", "Typ II: unwahrscheinlich oder irreal"],
                                          ["Si tu veux, viens !", "si + présent + Imperativ"]],
      "Typ I: présent + futur (oder Imperativ). Typ II: imparfait + conditionnel.")
fr("Übersetze: Wenn ich reich wäre, würde ich um die Welt reisen.", ["Si j'étais riche, je ferais le tour du monde.",
                                                                   "Si j'étais riche, je voyagerais autour du monde.",
                                                                   "Si j'étais riche, je voyagerais dans le monde entier.",
                                                                   "Si j'étais riche je ferais le tour du monde."],
   "si + imparfait (étais), conditionnel (ferais / voyagerais). faire le tour du monde = um die Welt reisen.", "Si j'étais …")
fr("Übersetze: Was würdest du an meiner Stelle machen?", ["Qu'est-ce que tu ferais à ma place ?", "Que ferais-tu à ma place ?",
                                                          "Tu ferais quoi à ma place ?"],
   "à ma place = an meiner Stelle; faire im conditionnel: tu ferais.", "à ma place")
cloze("Ergänze (au cas où + conditionnel): Prends un parapluie au cas où il ___ (pleuvoir).", [["pleuvrait"]],
      "au cas où (falls) steht mit dem conditionnel: au cas où il pleuvrait.")
tf("Nach „au cas où“ (falls) steht das conditionnel.", True, "Richtig: au cas où tu aurais besoin d'aide …")
mc("Was bedeutet „Il faudrait protéger la planète.“?", ["Man müsste den Planeten schützen.", "Man muss den Planeten nicht schützen.",
                                                       "Man hat den Planeten geschützt.", "Der Planet wird geschützt."], 0,
   "il faudrait = man müsste / man sollte (conditionnel von il faut).")
REVE = ("Si Ben pouvait choisir, il vivrait à Montréal. Il ferait du hockey sur glace en hiver et du canoë en été. "
        "Il parlerait français et anglais tous les jours. Ses parents, eux, préféreraient rester en Thuringe, "
        "parce qu'ils aiment leur travail et leurs amis.")
mc("Wo würde Ben gern leben?", ["in Montréal", "in Québec", "in Paris", "in Thüringen"], 0, "il vivrait à Montréal.", text=REVE)
multi("Was würde Ben in Kanada machen?", ["Eishockey spielen", "Kanu fahren", "Französisch und Englisch sprechen", "Ski springen"],
      [0, 1, 2], "hockey sur glace, canoë, français et anglais.", text=REVE)
tf("Bens Eltern würden lieber in Thüringen bleiben.", True, "Ses parents préféreraient rester en Thuringe.", text=REVE)
mc("Warum stehen die Verben im Text im conditionnel?", ["weil Ben sich ein Leben vorstellt, das nicht real ist",
                                                       "weil Ben schon in Montréal lebt", "weil es ein Befehl ist",
                                                       "weil die Geschichte in der Vergangenheit spielt"], 0,
   "Si Ben pouvait choisir … – eine Vorstellung, also conditionnel.", text=REVE)
order("Bring die Wörter in die richtige Reihenfolge.", ["Si", "j'avais", "le temps", "j'apprendrais", "l'espagnol"],
      "si + imparfait, dann conditionnel.")
match("Ordne die Ausdrücke zu.", [["je voudrais", "ich möchte / ich hätte gern"], ["j'aimerais", "ich würde gern"],
                                  ["tu devrais", "du solltest"], ["on pourrait", "wir könnten"], ["il faudrait", "man müsste"]],
      "Wichtige Ausdrücke im conditionnel.")
cloze("Ergänze das conditionnel: Tu ___ (pouvoir) fermer la fenêtre, s'il te plaît ?", [["pourrais"]],
      "Eine Bitte klingt mit dem conditionnel freundlicher: tu pourrais.")
mc("Welche Antwort passt? „Tu viens au match samedi ?“ – „J'___ bien, mais je dois travailler.“", ["aimerais", "aimerai", "aime", "aimais"], 0,
   "j'aimerais bien = ich würde gern (aber es geht nicht) → conditionnel.")
tf("„je parlerais“ und „je parlerai“ unterscheiden sich in der Schreibung nur durch das s am Ende.", True,
   "Richtig. conditionnel: -ais, futur: -ai. Achte beim Schreiben genau darauf.")
free("Was würdest du machen, wenn du einen Tag lang Bürgermeisterin oder Bürgermeister deiner Stadt wärst? Schreib 4–5 Sätze.",
     "Si j'étais maire de ma ville pendant un jour, je construirais une grande piste cyclable. Je ferais un parc pour les jeunes. "
     "Il y aurait des concerts gratuits le samedi. On pourrait aussi planter beaucoup d'arbres.",
     ["si-Satz mit imparfait", "Folgen im conditionnel", "unregelmäßige Stämme (ferais, aurait, pourrait …)", "mindestens drei Ideen"])

# ------------------------------------------------------------------ subjonctif présent (Kl. 10)
topic("subjonctif")
for subj, inf, ans, ex in [
    ("que je", "parler", "que je parle", "Stamm der ils-Form (ils parl-ent) + -e."),
    ("que tu", "finir", "que tu finisses", "ils finiss-ent → que tu finisses."),
    ("qu'il", "vendre", "qu'il vende", "ils vend-ent → qu'il vende."),
    ("que nous", "partir", "que nous partions", "nous- und vous-Form sehen aus wie das imparfait: que nous partions."),
    ("que vous", "lire", "que vous lisiez", "que vous lisiez (wie imparfait)."),
    ("qu'ils", "écrire", "qu'ils écrivent", "ils écriv-ent → qu'ils écrivent."),
    ("que je", "prendre", "que je prenne", "ils prenn-ent → que je prenne."),
    ("que tu", "venir", "que tu viennes", "ils vienn-ent → que tu viennes."),
    ("qu'elle", "dormir", "qu'elle dorme", "ils dorm-ent → qu'elle dorme."),
    ("que je", "mettre", "que je mette", "ils mett-ent → que je mette."),
    ("que tu", "être", "que tu sois", "être: que je sois, que tu sois, qu'il soit, que nous soyons, que vous soyez, qu'ils soient."),
    ("que nous", "être", "que nous soyons", "être: que nous soyons (mit y)."),
    ("qu'il", "avoir", "qu'il ait", "avoir: que j'aie, que tu aies, qu'il ait, que nous ayons, que vous ayez, qu'ils aient."),
    ("que vous", "avoir", "que vous ayez", "avoir: que vous ayez."),
    ("que tu", "aller", "que tu ailles", "aller: que j'aille, que tu ailles, qu'il aille, que nous allions …"),
    ("que je", "faire", "que je fasse", "faire: que je fasse, que nous fassions."),
    ("qu'on", "pouvoir", "qu'on puisse", "pouvoir: que je puisse, qu'on puisse."),
    ("que vous", "savoir", "que vous sachiez", "savoir: que je sache, que vous sachiez."),
    ("qu'ils", "vouloir", "qu'ils veuillent", "vouloir: que je veuille, qu'ils veuillent."),
]:
    verb = ans.split(" ", 2)[-1] if not ans.startswith("qu'") else ans.split(" ", 1)[1]
    fr(f"Bilde den subjonctif présent: {subj} … ({inf})", [ans, verb], ex, "Stamm der ils-Form + -e, -es, -e, -ions, -iez, -ent",
       strict=True)
fr("Bilde den subjonctif présent: que j' … (avoir)", ["que j'aie", "aie"], "avoir: que j'aie (mit e am Ende).", strict=True)
mc("Woraus bildet man den subjonctif regelmäßiger Verben?", ["aus dem Stamm der ils-Form im Präsens",
                                                             "aus dem Infinitiv", "aus dem Partizip", "aus dem Stamm des futur simple"], 0,
   "ils parlent → que je parle; ils finissent → que je finisse.")
match("Ordne die Endungen des subjonctif zu.", [["que je", "-e"], ["que tu", "-es"], ["qu'il / qu'elle", "-e (gleich wie je)"],
                                                ["que nous", "-ions"], ["que vous", "-iez"], ["qu'ils / qu'elles", "-ent"]],
      "Bei -er-Verben sehen je, tu, il und ils oft aus wie im Präsens: que je parle.")
mc("Nach welchem Ausdruck steht der subjonctif?", ["il faut que", "je pense que", "parce que", "il est sûr que"], 0,
   "il faut que (es ist nötig, dass) verlangt den subjonctif. Nach je pense que, parce que und il est sûr que steht der Indikativ.")
multi("Nach welchen Ausdrücken steht der subjonctif?", ["il faut que", "il est important que", "je veux que", "je suis content que",
                                                        "je sais que", "après que"], [0, 1, 2, 3],
      "Notwendigkeit, Wille und Gefühl lösen den subjonctif aus. Nach je sais que und après que steht der Indikativ.")
multi("Nach welchen Konjunktionen steht der subjonctif?", ["pour que", "bien que", "avant que", "parce que", "pendant que"], [0, 1, 2],
      "pour que (damit), bien que (obwohl), avant que (bevor) + subjonctif; parce que und pendant que + Indikativ.")
tf("Nach „je pense que“ steht im bejahten Satz der Indikativ: Je pense qu'il a raison.", True,
   "Richtig. Meinung im bejahten Satz → Indikativ.")
tf("„Je veux que je parte.“ ist ein richtiger Satz.", False,
   "Falsch. Bei gleichem Subjekt steht der Infinitiv: Je veux partir. Der subjonctif steht nur bei verschiedenen Subjekten: Je veux que tu partes.")
for q, g, ex in [
    ("Il faut que tu ___ (faire) tes devoirs.", ["fasses"], "il faut que + subjonctif: que tu fasses."),
    ("Il est important que nous ___ (être) à l'heure.", ["soyons"], "il est important que + subjonctif: que nous soyons."),
    ("Mes parents veulent que je ___ (rentrer) avant minuit.", ["rentre"], "vouloir que + subjonctif: que je rentre."),
    ("Je suis contente que tu ___ (venir) à ma fête.", ["viennes"], "Gefühl (être content que) + subjonctif: que tu viennes."),
    ("Le prof parle lentement pour que les élèves ___ (comprendre).", ["comprennent"], "pour que + subjonctif: qu'ils comprennent."),
    ("Bien qu'il ___ (pleuvoir), nous faisons une randonnée.", ["pleuve"], "bien que (obwohl) + subjonctif: qu'il pleuve."),
    ("Il faut qu'on ___ (aller) à la gare tout de suite.", ["aille"], "aller: qu'on aille."),
    ("J'ai peur que mon frère ___ (avoir) un accident.", ["ait"], "avoir peur que + subjonctif: qu'il ait."),
    ("Il est nécessaire que vous ___ (lire) ce texte.", ["lisiez"], "il est nécessaire que + subjonctif: que vous lisiez."),
    ("Je voudrais que tu me ___ (dire) la vérité.", ["dises"], "dire: ils disent → que tu dises."),
]:
    cloze("Setze den subjonctif ein: " + q, [g], ex, "Was löst den subjonctif aus?")
mc("Welche Form passt? „Je pense qu'elle ___ raison.“", ["a", "ait", "ayons", "avoir"], 0,
   "je pense que (bejaht) + Indikativ: elle a raison.")
mc("Welche Form passt? „Il faut que vous ___ patients.“", ["soyez", "êtes", "serez", "étiez"], 0, "il faut que + subjonctif: que vous soyez.")
mc("Welche Form passt? „Je sais qu'il ___ demain.“", ["vient", "vienne", "venir", "viennes"], 0, "je sais que + Indikativ: il vient.")
mc("Was bedeutet „Il faut que je parte.“?", ["Ich muss gehen.", "Ich will gehen.", "Ich bin gegangen.", "Man muss nicht gehen."], 0,
   "il faut que je … = ich muss …")
fr("Übersetze mit „il faut que“: Du musst dich beeilen.", ["Il faut que tu te dépêches."], "se dépêcher: que tu te dépêches.",
   "il faut que tu …")
fr("Übersetze: Ich möchte, dass du mir hilfst.", ["Je voudrais que tu m'aides.", "Je veux que tu m'aides.", "J'aimerais que tu m'aides."],
   "Verschiedene Subjekte (ich – du) → que + subjonctif.", "vouloir que")
fr("Übersetze: Es ist wichtig, dass wir die Umwelt schützen.", ["Il est important que nous protégions l'environnement.",
                                                              "Il est important qu'on protège l'environnement."],
   "il est important que + subjonctif: que nous protégions.", "il est important que")
VOYAGE = ("Chers élèves, pour notre voyage à Strasbourg, il faut que vous soyez à la gare à 7 heures. "
          "Il est important que chacun ait sa carte d'identité. Je voudrais que vous preniez un pique-nique pour le train. "
          "Il ne faut pas que vous oubliiez vos devoirs de vacances ! Bien que le programme soit chargé, nous aurons du temps libre. "
          "Mme Lefèvre")
mc("Um wie viel Uhr sollen die Schüler am Bahnhof sein?", ["um 7 Uhr", "um 8 Uhr", "um 6 Uhr", "um 9 Uhr"], 0,
   "il faut que vous soyez à la gare à 7 heures.", text=VOYAGE)
multi("Was sollen die Schüler mitnehmen?", ["den Personalausweis", "ein Picknick für den Zug", "ein Fahrrad", "einen Schlafsack"], [0, 1],
      "carte d'identité = Personalausweis; un pique-nique pour le train.", text=VOYAGE)
tf("Weil das Programm voll ist, gibt es keine Freizeit.", False,
   "Falsch: Bien que le programme soit chargé, nous aurons du temps libre (obwohl … werden wir Freizeit haben).", text=VOYAGE)
multi("Welche Verben im Brief stehen im subjonctif?", ["soyez", "ait", "preniez", "aurons"], [0, 1, 2],
      "aurons ist futur simple.", text=VOYAGE)
match("Ordne die Auslöser des subjonctif zu.", [["il faut que", "Notwendigkeit"], ["je veux que", "Wille"],
                                               ["je suis triste que", "Gefühl"], ["bien que", "Einräumung (obwohl)"],
                                               ["pour que", "Zweck (damit)"]],
      "Der subjonctif steht nach Ausdrücken, die keine reine Tatsache feststellen.")
order("Bring die Wörter in die richtige Reihenfolge.", ["Il faut", "que", "nous", "fassions", "attention"],
      "il faut que + Subjekt + subjonctif + Ergänzung. faire attention = aufpassen.")
mc("Welcher Satz ist richtig?", ["Je suis heureux que tu sois là.", "Je suis heureux que tu es là.", "Je suis heureux que tu seras là.",
                                 "Je suis heureux que tu être là."], 0, "Gefühl + que → subjonctif: que tu sois.")
free("Ein Austauschschüler kommt an deine Schule. Schreib ihm 4 Regeln oder Tipps mit „il faut que“ oder „il est important que“.",
     "Il faut que tu sois à l'école à 7 h 30. Il est important que tu aies toujours ta carte de cantine. Il faut que tu fasses tes "
     "devoirs tous les jours. Il est important que tu parles avec les autres élèves.",
     ["vier Sätze mit il faut que / il est important que", "Verben im subjonctif richtig", "unregelmäßige Formen (sois, aies, fasses)",
      "Tipps passen zur Situation"])

# ------------------------------------------------------------------ y, en, dont, lequel, mise en relief (Kl. 9/10)
topic("pronoms_plus")
for s, ans, ex in [
    ("Tu vas À PARIS ? – Oui, je vais à Paris.", ["Oui, j'y vais."], "à + Ort → y: j'y vais."),
    ("Vous habitez EN FRANCE ? – Non, nous n'habitons pas en France.", ["Non, nous n'y habitons pas."],
     "en France ist eine Ortsangabe → y. Mit Verneinung: n'y … pas."),
    ("Tu penses À TON EXAMEN ? – Oui, je pense à mon examen.", ["Oui, j'y pense."], "penser à + Sache → y."),
    ("Elle joue AU TENNIS ? – Oui, elle joue au tennis.", ["Oui, elle y joue."], "jouer à + Sache → y."),
    ("Tu as DES FRÈRES ? – Oui, j'ai deux frères.", ["Oui, j'en ai deux."], "Mengenangabe: en + Zahl am Ende: j'en ai deux."),
    ("Tu manges DE LA VIANDE ? – Non, je ne mange pas de viande.", ["Non, je n'en mange pas."], "de + Nomen (Teilungsartikel) → en."),
    ("Il boit DU CAFÉ ? – Oui, il boit beaucoup de café.", ["Oui, il en boit beaucoup."], "Mengenwort bleibt am Ende: il en boit beaucoup."),
    ("Vous parlez DE VOS VACANCES ? – Oui, nous parlons de nos vacances.", ["Oui, nous en parlons."], "parler de + Sache → en."),
    ("Tu reviens DE LA PISCINE ? – Oui, je reviens de la piscine.", ["Oui, j'en reviens."], "de + Ort (woher) → en."),
    ("On va AU CINÉMA ce soir ? – Oui, on va au cinéma ce soir.", ["Oui, on y va ce soir."], "à + Ort → y: on y va."),
]:
    fr("Ersetze das großgeschriebene Satzglied durch y oder en und schreib die Antwort neu: " + s,
       ans + [a.split(", ", 1)[1] for a in ans], ex, "à … → y, de … → en")
mc("Welches Pronomen ersetzt eine Ortsangabe mit „à“, „en“ oder „dans“?", ["y", "en", "le", "lui"], 0, "Je vais à Lyon. → J'y vais.")
mc("Welches Pronomen ersetzt „de + Nomen“ (z. B. bei Mengen)?", ["en", "y", "les", "leur"], 0, "Je mange des pommes. → J'en mange.")
mc("Tu as combien de cousins ? – J'___ ai trois.", ["en", "y", "les", "leur"], 0, "Mengenangabe mit Zahl → en: j'en ai trois.")
mc("Tu vas souvent à la bibliothèque ? – Oui, j'___ vais le mercredi.", ["y", "en", "la", "lui"], 0, "à la bibliothèque (Ort) → y.")
tf("„y“ ersetzt im Normalfall keine Personen. Statt „Je pense à Lea → J'y pense“ sagt man „Je pense à elle“.", True,
   "Richtig. Bei Personen nach penser à steht à + betontes Pronomen: à elle, à lui.")
tf("In „Il y a du pain ? – Oui, il y en a.“ stehen y und en zusammen.", True, "Richtig: il y en a = es gibt (davon).")
mc("Was bedeutet „Vas-y !“?", ["Los, mach schon! / Geh hin!", "Komm her!", "Hör auf!", "Pass auf!"], 0,
   "Vas-y = Los! (wörtlich: Geh dorthin!). Vor y bekommt der Imperativ von aller ein s.")
mc("Was bedeutet „J'en ai marre !“?", ["Ich habe die Nase voll!", "Ich habe Hunger!", "Ich habe genug Geld!", "Ich bin müde!"], 0,
   "en avoir marre (umgangssprachlich) = genug haben, die Nase voll haben.")
for q, g, ex in [
    ("C'est le livre ___ je t'ai parlé.", "dont", "parler de qc → dont (von dem)."),
    ("Voilà la fille ___ le père est pilote.", "dont", "dont ersetzt de + Nomen: le père de la fille → dont le père."),
    ("C'est un projet ___ nous sommes fiers.", "dont", "être fier de qc → dont."),
    ("Le stylo ___ j'ai besoin est sur la table.", "dont", "avoir besoin de qc → dont."),
    ("L'élève ___ parle est nouveau.", "qui", "Subjekt des Relativsatzes → qui."),
    ("Le film ___ tu regardes est en VO.", "que", "direktes Objekt → que."),
    ("La ville ___ je suis née s'appelle Suhl.", "où", "Ort → où."),
    ("Ce sont des amis ___ je me souviens bien.", "dont", "se souvenir de qn → dont."),
]:
    cloze("Ergänze das Relativpronomen (qui, que, où oder dont): " + q, [[g]], ex, "Welche Präposition verlangt das Verb?")
mc("Wann benutzt man das Relativpronomen „dont“?", ["wenn das Verb oder Nomen mit „de“ angeschlossen wird",
                                                    "wenn es Subjekt ist", "immer bei Orten", "wenn das Verb mit „à“ angeschlossen wird"], 0,
   "parler de, avoir besoin de, être content de, se souvenir de … → dont.")
fr("Verbinde mit „dont“: J'ai un ami. Le frère de cet ami joue au PSG.", ["J'ai un ami dont le frère joue au PSG."],
   "le frère de cet ami → dont le frère.", "de + Nomen → dont")
fr("Verbinde mit „dont“: Voilà le livre. J'ai besoin de ce livre.", ["Voilà le livre dont j'ai besoin."], "avoir besoin de → dont.")
for q, g, ex in [
    ("Voici la table sur ___ j'ai posé mon sac.", "laquelle", "Präposition + Sache, feminin Singular → laquelle."),
    ("C'est le stylo avec ___ j'écris.", "lequel", "Präposition + Sache, maskulin Singular → lequel."),
    ("Ce sont les raisons pour ___ je suis venu.", "lesquelles", "les raisons ist feminin Plural → lesquelles."),
    ("Les amis avec ___ je pars en vacances sont sympas.", "lesquels", "Bei Personen nach Präposition geht auch qui: avec qui. Hier: maskulin Plural → lesquels."),
]:
    cloze("Ergänze die richtige Form von lequel: " + q, [[g]], ex, "Genus und Zahl des Bezugswortes")
match("Ordne die Formen von „lequel“ zu.", [["lequel", "maskulin Singular"], ["laquelle", "feminin Singular"],
                                            ["lesquels", "maskulin Plural"], ["lesquelles", "feminin Plural"]],
      "lequel richtet sich nach dem Bezugswort und steht nach Präpositionen (avec, pour, sur, dans …).")
mc("Welche Form passt? „La raison pour ___ il est parti reste un mystère.“", ["laquelle", "lequel", "lesquels", "dont"], 0,
   "la raison ist feminin Singular → pour laquelle.")
for s, ans, ex in [
    ("Lea a gagné le concours. (Hebe „Lea“ hervor.)", ["C'est Lea qui a gagné le concours.", "C'est Léa qui a gagné le concours."],
     "Subjekt hervorheben: C'est … qui …"),
    ("J'aime surtout le chocolat. (Hebe „le chocolat“ hervor.)", ["C'est le chocolat que j'aime surtout.", "C'est surtout le chocolat que j'aime."],
     "Objekt hervorheben: C'est … que …"),
    ("Nous partons demain. (Hebe „demain“ hervor.)", ["C'est demain que nous partons."], "Zeitangabe hervorheben: C'est … que …"),
    ("Mes parents ont organisé la fête. (Hebe „mes parents“ hervor.)", ["Ce sont mes parents qui ont organisé la fête.",
                                                                       "C'est mes parents qui ont organisé la fête."],
     "Im Plural heißt es in der Schriftsprache ce sont … qui; umgangssprachlich auch c'est."),
]:
    fr("Mise en relief: " + s, ans, ex, "C'est … qui / C'est … que")
tf("Bei der mise en relief „C'est moi qui …“ richtet sich das Verb nach „moi“: C'est moi qui ai raison.", True,
   "Richtig. Das Verb nach qui richtet sich nach der hervorgehobenen Person: c'est moi qui ai, c'est toi qui as.")
mc("Welcher Satz hebt das Objekt hervor?", ["C'est ce film que je veux voir.", "C'est moi qui veux voir ce film.",
                                            "Je veux voir ce film.", "Ce film, il est bien."], 0,
   "C'est … que hebt ein Objekt hervor, C'est … qui das Subjekt.")
cloze("Ergänze qui oder que: C'est toi ___ as cassé le vase ?", [["qui"]], "Danach folgt das Verb (as) → qui (Subjekt).")
cloze("Ergänze ce qui oder ce que: ___ me plaît, c'est la musique.", [["Ce qui"]], "Subjekt des Satzes (… gefällt mir) → ce qui.",
      "Was gefällt? → Subjekt")
cloze("Ergänze ce qui oder ce que: ___ je préfère, ce sont les vacances.", [["Ce que"]], "je ist das Subjekt, also Objekt → ce que.")
fr("Ersetze das großgeschriebene Satzglied durch y oder en und schreib die Antwort neu: Tu t'intéresses À LA POLITIQUE ? – "
   "Oui, je m'intéresse à la politique.", ["Oui, je m'y intéresse.", "Je m'y intéresse."], "s'intéresser à + Sache → y; y steht nach m'.", "à … → y")
fr("Ersetze das großgeschriebene Satzglied durch y oder en und schreib die Antwort neu: Elle a acheté DES POMMES ? – "
   "Oui, elle a acheté des pommes.", ["Oui, elle en a acheté.", "Elle en a acheté."],
   "Im passé composé steht en vor dem Hilfsverb. Das Partizip wird nach en nicht angeglichen.", "de … → en")
mc("Welcher Satz ist richtig? (Ich bin dort gewesen / hingegangen.)", ["J'y suis allé.", "Je suis y allé.", "Je suis allé y.", "Y je suis allé."], 0,
   "Im passé composé stehen y und en vor dem Hilfsverb: j'y suis allé, j'en ai mangé.")
match("Ordne die Sätze ihrer Bedeutung zu.", [["J'y vais.", "Ich gehe hin."], ["J'en ai deux.", "Ich habe zwei davon."],
                                              ["J'y pense.", "Ich denke daran."], ["J'en parle.", "Ich spreche darüber."],
                                              ["Je n'en veux pas.", "Ich will nichts davon."]],
      "y steht für à + Sache/Ort, en für de + Sache oder Menge.")
fr("Übersetze: Das ist das Mädchen, dessen Bruder in meiner Klasse ist.", ["C'est la fille dont le frère est dans ma classe."],
   "dessen / deren → dont: la fille dont le frère …", "dont")
order("Bring die Wörter in die richtige Reihenfolge.", ["C'est", "le livre", "dont", "j'ai", "besoin"], "C'est + Nomen + dont + Relativsatz.")
order("Bring die Wörter in die richtige Reihenfolge.", ["Je", "n'", "y", "vais", "pas"], "ne – y – Verb – pas.")

# ------------------------------------------------------------------ Fragen, indirekte Frage und Rede (Kl. 9/10)
topic("discours")
for s, ans, ex in [
    ("Tu viens ce soir ?", ["Viens-tu ce soir ?"], "Inversion: Verb und Subjektpronomen tauschen den Platz, dazwischen ein Bindestrich."),
    ("Vous parlez anglais ?", ["Parlez-vous anglais ?"], "Parlez-vous …? ist die gehobene Form der Frage."),
    ("Il aime le jazz ?", ["Aime-t-il le jazz ?"], "Treffen zwei Vokale aufeinander (aime – il), schiebt man -t- ein: aime-t-il."),
    ("Elle a fini ses devoirs ?", ["A-t-elle fini ses devoirs ?"], "Im passé composé wird das Hilfsverb umgestellt: a-t-elle fini."),
    ("Où tu habites ?", ["Où habites-tu ?"], "Fragewort + Verb + Pronomen: Où habites-tu ?"),
    ("Quand vous partez ?", ["Quand partez-vous ?"], "Quand partez-vous ?"),
    ("Lea est malade ?", ["Lea est-elle malade ?", "Léa est-elle malade ?"],
     "Bei einem Nomen als Subjekt bleibt es vorn und wird als Pronomen wiederholt: Lea est-elle …?"),
    ("On va au cinéma ?", ["Va-t-on au cinéma ?"], "va + on: zwei Vokale → va-t-on."),
    ("Pourquoi tu ris ?", ["Pourquoi ris-tu ?"], "Pourquoi + Verb + Pronomen."),
]:
    fr("Bilde eine Inversionsfrage: " + s, ans, ex, "Verb-Subjekt mit Bindestrich, ggf. -t-")
match("Ordne die Fragen dem Sprachregister zu.", [["Tu viens ?", "Intonationsfrage: familiär, gesprochen"],
                                                  ["Est-ce que tu viens ?", "est-ce que: neutral"],
                                                  ["Viens-tu ?", "Inversion: gehoben, oft geschrieben"]],
      "Alle drei Fragen bedeuten „Kommst du?“. Sie unterscheiden sich im Register.")
tf("Bei der Inversion schiebt man ein -t- ein, wenn das Verb auf einen Vokal endet und das Pronomen mit einem Vokal beginnt.", True,
   "Richtig: parle-t-il, a-t-elle, va-t-on. Aber: est-il, font-ils (Verb endet auf Konsonant).")
mc("Welche Inversionsfrage ist richtig?", ["Mange-t-elle de la viande ?", "Mange-elle de la viande ?", "Mange-t'elle de la viande ?",
                                           "Elle mange-t-elle de la viande ?"], 0, "mange + elle → mange-t-elle.")
mc("Welche Frage ist am höflichsten und formellsten?", ["Pourriez-vous m'indiquer la gare ?", "Elle est où, la gare ?",
                                                        "La gare, c'est où ?", "Tu sais où est la gare ?"], 0,
   "Inversion + conditionnel + vous wirkt sehr höflich.")
for s, ans, ex in [
    ("Mia demande : « Tu viens à la fête ? »", ["Mia demande si je viens à la fête."], "Ja/Nein-Frage → si. tu wird aus Sicht des Erzählers zu je."),
    ("Ben demande : « Qu'est-ce que tu fais ? »", ["Ben demande ce que je fais."], "qu'est-ce que → ce que."),
    ("Lea demande : « Qu'est-ce qui se passe ? »", ["Lea demande ce qui se passe."], "qu'est-ce qui → ce qui."),
    ("Le prof demande : « Où habitez-vous ? »", ["Le prof demande où nous habitons.", "Le prof demande où j'habite."],
     "Fragewörter wie où bleiben. In der indirekten Frage gibt es keine Inversion."),
    ("Jonas demande : « Quand est-ce que le film commence ? »", ["Jonas demande quand le film commence."],
     "Fragewort bleibt, est-ce que fällt weg."),
    ("Ma mère demande : « Est-ce que tu as faim ? »", ["Ma mère demande si j'ai faim."], "est-ce que (Ja/Nein) → si; tu → je."),
    ("Il demande : « Pourquoi est-ce que tu es triste ? »", ["Il demande pourquoi je suis triste."], "pourquoi bleibt; tu es → je suis."),
]:
    fr("Forme in eine indirekte Frage um (Einleitung im Präsens): " + s, ans, ex, "si / ce que / ce qui / Fragewort")
match("Was wird in der indirekten Frage daraus? Ordne zu.", [["Est-ce que …? (Ja/Nein-Frage)", "si"],
                                                            ["Qu'est-ce que …?", "ce que"], ["Qu'est-ce qui …?", "ce qui"],
                                                            ["Où …?", "où"], ["Comment …?", "comment"]],
      "Fragewörter wie où, quand, comment, pourquoi bleiben unverändert.")
for q, g, ex in [
    ("Je voudrais savoir ___ tu as compris.", "si", "Ja/Nein-Frage → si."),
    ("Dis-moi ___ tu veux pour ton anniversaire.", "ce que", "Objekt (Was willst du?) → ce que."),
    ("Je ne sais pas ___ est arrivé.", "ce qui", "Subjekt (Was ist passiert?) → ce qui."),
    ("Elle me demande ___ je vais en vacances.", "où", "Ort → où."),
]:
    cloze("Ergänze si, ce que, ce qui oder où: " + q, [[g]], ex, "Welche direkte Frage steckt dahinter?")
tf("In der indirekten Frage steht keine Inversion und kein „est-ce que“.", True,
   "Richtig: Il demande où tu habites (nicht: où habites-tu).")
fr("Übersetze höflich: Ich würde gern wissen, ob der Zug Verspätung hat.", ["Je voudrais savoir si le train a du retard.",
                                                                          "J'aimerais savoir si le train a du retard.",
                                                                          "Je voudrais savoir si le train est en retard.",
                                                                          "J'aimerais savoir si le train est en retard."],
   "je voudrais savoir si … = ich würde gern wissen, ob …", "je voudrais savoir si")
for s, ans, ex in [
    ("Mia dit : « Je suis fatiguée. »", ["Mia dit qu'elle est fatiguée."], "je → elle; que vor Vokal → qu'."),
    ("Ben dit : « J'ai perdu mon portable. »", ["Ben dit qu'il a perdu son portable."], "je → il, mon → son."),
    ("Les élèves disent : « Nous aimons notre école. »", ["Les élèves disent qu'ils aiment leur école."], "nous → ils, notre → leur."),
    ("Le prof dit : « Fermez vos livres ! »", ["Le prof dit de fermer nos livres.", "Le prof nous dit de fermer nos livres.",
                                              "Le prof dit de fermer les livres."],
     "Aus einem Imperativ wird de + Infinitiv: Il dit de fermer …"),
    ("Lea me dit : « Viens avec moi ! »", ["Lea me dit de venir avec elle."], "Imperativ → de + Infinitiv; moi → elle."),
]:
    fr("Gib in indirekter Rede wieder (Einleitung im Präsens): " + s, ans, ex, "que + Pronomen und Begleiter anpassen")
mc("Was ändert sich, wenn die Einleitung im passé composé steht? „Il a dit : « Je suis malade. »“",
   ["Il a dit qu'il était malade.", "Il a dit qu'il est malade.", "Il a dit qu'il sera malade.", "Il a dit qu'il a été malade."], 0,
   "Nach einer Einleitung in der Vergangenheit wird présent zu imparfait (Zeitenfolge).")
match("Zeitenfolge nach einer Einleitung in der Vergangenheit: Ordne zu.", [["présent", "→ imparfait"], ["passé composé", "→ plus-que-parfait"],
                                                                          ["futur simple", "→ conditionnel présent"],
                                                                          ["futur composé", "→ allait + Infinitiv"]],
      "Nach il a dit / il disait verschieben sich die Zeiten in die Vergangenheit.")
cloze("Setze in die indirekte Rede: Elle a dit : « J'ai raté le bus. » → Elle a dit qu'elle ___ ___ le bus.", [["avait"], ["raté"]],
      "passé composé → plus-que-parfait: avait raté.")
cloze("Setze in die indirekte Rede: Il a dit : « Je viendrai demain. » → Il a dit qu'il ___ le lendemain.", [["viendrait"]],
      "futur simple → conditionnel: viendrait. demain → le lendemain (am nächsten Tag).")
cloze("Setze in die indirekte Rede: Ils ont dit : « Nous sommes contents. » → Ils ont dit qu'ils ___ contents.", [["étaient"]],
      "présent → imparfait: ils étaient.")
tf("Steht die Einleitung im Präsens (il dit que …), bleibt die Zeitform der direkten Rede gleich.", True,
   "Richtig: Il dit : « Je suis là. » → Il dit qu'il est là.")
match("Ordne die Verben des Sagens zu.", [["affirmer", "behaupten"], ["expliquer", "erklären"], ["répondre", "antworten"],
                                          ["raconter", "erzählen"], ["ajouter", "hinzufügen"]],
      "Mit verschiedenen Verben des Sagens wird eine Wiedergabe abwechslungsreicher.")
mc("Welches Verb leitet eine indirekte Frage ein?", ["se demander", "affirmer", "raconter", "ajouter"], 0,
   "se demander si … = sich fragen, ob …")
order("Bring die Wörter in die richtige Reihenfolge (indirekte Frage).", ["Je", "me demande", "pourquoi", "il", "ne répond pas"],
      "Einleitung – Fragewort – Subjekt – Verb (keine Inversion).")
fr("Bilde eine Inversionsfrage: Ils font du sport ?", ["Font-ils du sport ?"],
   "font endet auf t, deshalb braucht man kein zusätzliches -t-: font-ils.", "Verb-Subjekt mit Bindestrich")
tf("„Comment vas-tu ?“ ist eine Inversionsfrage.", True, "Richtig: Verb (vas) vor dem Pronomen (tu). Familiär: Comment tu vas ?")
mc("Wie lautet die indirekte Frage? Il m'a demandé : « Tu as fini ? »", ["Il m'a demandé si j'avais fini.", "Il m'a demandé si j'ai fini.",
                                                                        "Il m'a demandé si tu avais fini.", "Il m'a demandé que j'avais fini."], 0,
   "Ja/Nein-Frage → si; Einleitung in der Vergangenheit: passé composé → plus-que-parfait; tu → je.")
cloze("Setze in die indirekte Frage: Il m'a demandé : « Où vas-tu ? » → Il m'a demandé où j'___ .", [["allais"]],
      "Einleitung im passé composé: présent → imparfait (j'allais).")
INTERVIEW = ("Journaliste : Pourquoi avez-vous créé cette application ?\nSarah : Parce que beaucoup de jeunes jettent de la nourriture. "
             "Avec l'application, on peut donner ce qu'on ne mange pas.\nJournaliste : Combien de personnes l'utilisent ?\n"
             "Sarah : Environ deux mille, surtout des étudiants.")
mc("Wie gibt man die erste Frage des Journalisten indirekt wieder?", ["Le journaliste demande pourquoi elle a créé cette application.",
                                                                     "Le journaliste demande pourquoi a-t-elle créé cette application.",
                                                                     "Le journaliste demande si elle a créé cette application pourquoi.",
                                                                     "Le journaliste demande ce qu'elle a créé cette application."], 0,
   "Fragewort bleibt, keine Inversion, vous → elle.", text=INTERVIEW)
mc("Was sagt Sarah über die Nutzer?", ["Es sind etwa 2000, vor allem Studierende.", "Es sind etwa 200 Schüler.",
                                       "Niemand nutzt die App.", "Es sind vor allem Restaurants."], 0,
   "Environ deux mille, surtout des étudiants.", text=INTERVIEW)
fr("Gib den ersten Satz von Sarahs Antwort in indirekter Rede wieder. Beginne mit „Sarah explique que …“.",
   ["Sarah explique que beaucoup de jeunes jettent de la nourriture."], "Einleitung im Präsens → Zeitform bleibt.", text=INTERVIEW)
free("Gib ein kurzes Gespräch aus deinem Alltag in indirekter Rede wieder (4 Sätze). Benutze mindestens eine indirekte Frage.",
     "Ce matin, ma mère m'a demandé si j'avais pris mon sac de sport. J'ai répondu que je l'avais oublié. Elle m'a dit d'aller le chercher. "
     "Mon frère a demandé ce qui se passait.",
     ["Einleitung mit demander / dire / répondre", "mindestens eine indirekte Frage (si, ce que, où …)",
      "Pronomen angepasst", "Zeitenfolge beachtet, falls die Einleitung in der Vergangenheit steht"])

# ------------------------------------------------------------------ Medien und Argumentieren (Kl. 9/10)
topic("medias")
vocab([
    ("les réseaux sociaux", "die sozialen Netzwerke", ["soziale Netzwerke", "die sozialen Medien", "soziale Medien", "Social Media"]),
    ("l'écran", "der Bildschirm", []), ("le portable", "das Handy", ["das Smartphone", "das Mobiltelefon"]),
    ("l'appli", "die App", ["die Anwendung"]), ("la publicité", "die Werbung", ["die Reklame"]),
    ("l'information", "die Information", ["die Nachricht"]),
    ("la fausse information", "die Falschmeldung", ["die Fake News", "die Falschinformation"]),
    ("l'intelligence artificielle", "die künstliche Intelligenz", ["KI", "künstliche Intelligenz", "die KI"]),
    ("le harcèlement", "die Belästigung", ["das Mobbing", "Cybermobbing"]), ("la vie privée", "die Privatsphäre", ["das Privatleben"]),
    ("le mot de passe", "das Passwort", ["das Kennwort"]), ("télécharger", "herunterladen", ["downloaden"]),
    ("partager", "teilen", []), ("publier", "veröffentlichen", ["posten"]), ("s'abonner", "abonnieren", ["folgen"]),
    ("la source", "die Quelle", []), ("le journal", "die Zeitung", ["die Nachrichtensendung", "das Tagebuch"]),
    ("l'émission", "die Sendung", ["die Fernsehsendung", "die Radiosendung"]), ("dépendant", "abhängig", ["süchtig"]),
    ("fiable", "zuverlässig", ["verlässlich", "glaubwürdig", "vertrauenswürdig"]),
], tip="Wortschatz Medien: Lerne die Nomen mit Artikel.")
match("Ordne die Konnektoren ihrer Funktion zu.", [["d'abord", "erstens / zuerst (Einleitung)"], ["en outre", "außerdem (Ergänzung)"],
                                                   ["cependant", "jedoch (Gegensatz)"], ["donc", "also (Folge)"],
                                                   ["en conclusion", "abschließend (Schluss)"]],
      "Konnektoren gliedern einen argumentierenden Text.")
match("Ordne die Ausdrücke zur Meinungsäußerung zu.", [["à mon avis", "meiner Meinung nach"], ["il me semble que", "mir scheint, dass"],
                                                       ["je ne suis pas convaincu", "ich bin nicht überzeugt"],
                                                       ["au contraire", "im Gegenteil"], ["selon moi", "für mich / nach meiner Ansicht"]],
      "So kannst du deine Meinung abwechslungsreich ausdrücken.")
for q, g, ex in [
    ("Les réseaux sociaux sont utiles. ___, ils peuvent rendre dépendant. (jedoch)", ["Cependant", "Pourtant", "Toutefois"],
     "Gegensatz: cependant, pourtant, toutefois = jedoch."),
    ("Je passe trop de temps sur mon portable, ___ je vais limiter mon temps d'écran. (deshalb)", ["c'est pourquoi", "donc", "alors"],
     "Folge: c'est pourquoi, donc, alors."),
    ("___ part, Internet permet de s'informer ; d'autre part, il y a beaucoup de fausses informations. (einerseits)", ["D'une"],
     "d'une part … d'autre part = einerseits … andererseits."),
    ("Il faut vérifier les sources ___ certaines informations sont fausses. (denn)", ["car", "parce que"], "Begründung: car / parce que."),
    ("___, je pense que les avantages sont plus importants que les inconvénients. (abschließend)", ["En conclusion", "Pour conclure", "Finalement"],
     "Schluss: en conclusion, pour conclure."),
    ("Beaucoup de jeunes utilisent l'IA pour leurs devoirs, ___ pour traduire des textes. (zum Beispiel)", ["par exemple"],
     "Beispiel: par exemple."),
]:
    cloze("Ergänze den passenden Konnektor: " + q, [g], ex, "Welche Funktion hat die Stelle?", strict=False)
mc("Welcher Konnektor drückt einen Gegensatz aus?", ["pourtant", "donc", "ensuite", "car"], 0,
   "pourtant = dennoch, trotzdem. donc = also, ensuite = danach, car = denn.")
mc("Welcher Konnektor drückt eine Folge aus?", ["c'est pourquoi", "bien que", "d'abord", "par exemple"], 0,
   "c'est pourquoi = deshalb.")
mc("Welcher Ausdruck passt NICHT, um Zustimmung auszudrücken?", ["Je ne suis pas du tout d'accord.", "Tu as raison.", "Je suis d'accord avec toi.",
                                                                  "C'est vrai."], 0, "Je ne suis pas du tout d'accord = Ich bin überhaupt nicht einverstanden.")
order("Bring die Teile einer Argumentation in eine sinnvolle Reihenfolge.",
      ["Aujourd'hui, presque tous les jeunes ont un portable.", "D'une part, le portable permet de rester en contact avec ses amis.",
       "D'autre part, il peut nous empêcher de dormir assez.", "En conclusion, il faut l'utiliser de manière raisonnable."],
      "Einleitung – Argument – Gegenargument – Schluss.")
fr("Übersetze: Meiner Meinung nach sollte man die Quellen überprüfen.", ["À mon avis, on devrait vérifier les sources.",
                                                                       "À mon avis, il faudrait vérifier les sources.",
                                                                       "Selon moi, on devrait vérifier les sources.",
                                                                       "À mon avis on devrait vérifier les sources."],
   "à mon avis = meiner Meinung nach; on devrait = man sollte.", "à mon avis + on devrait")
fr("Übersetze: Ich glaube, dass das eine gute Idee ist.", ["Je crois que c'est une bonne idée.", "Je pense que c'est une bonne idée."],
   "je crois que / je pense que + Indikativ (bejaht).", "je crois que")
ECRANS = ("Selon une étude, les adolescents français de 13 à 17 ans passent en moyenne plus de quatre heures par jour devant un écran, "
          "en dehors de l'école. Beaucoup regardent des vidéos courtes ou discutent avec leurs amis. Les médecins conseillent de ne pas "
          "utiliser son portable une heure avant de dormir, car la lumière de l'écran peut perturber le sommeil. Certains collèges "
          "interdisent le portable pendant toute la journée. D'autres préfèrent apprendre aux élèves à l'utiliser de façon responsable.")
mc("Wie viel Zeit verbringen die Jugendlichen laut Text täglich vor einem Bildschirm (außerhalb der Schule)?",
   ["im Durchschnitt mehr als vier Stunden", "genau eine Stunde", "weniger als zwei Stunden", "zehn Stunden"], 0,
   "plus de quatre heures par jour en moyenne.", text=ECRANS)
mc("Was raten die Ärzte?", ["eine Stunde vor dem Schlafen das Handy nicht zu benutzen", "das Handy ganz abzuschaffen",
                            "nur kurze Videos zu schauen", "mehr mit Freunden zu chatten"], 0,
   "… de ne pas utiliser son portable une heure avant de dormir.", text=ECRANS)
mc("Warum soll man vor dem Schlafen kein Handy benutzen?", ["weil das Licht des Bildschirms den Schlaf stören kann",
                                                           "weil das Handy zu laut ist", "weil es zu teuer ist", "weil die Schule es verbietet"], 0,
   "car la lumière de l'écran peut perturber le sommeil.", text=ECRANS)
tf("Alle Schulen verbieten laut Text das Handy den ganzen Tag.", False,
   "Falsch: Certains collèges l'interdisent, d'autres préfèrent un usage responsable.", text=ECRANS)
multi("Welche dieser Wörter kommen im Text vor?", ["car", "selon", "cependant", "donc"], [0, 1],
      "car (denn) begründet, selon (laut) nennt eine Quelle. cependant und donc kommen nicht vor.", text=ECRANS)
tf("Texte, die eine künstliche Intelligenz (IA) schreibt, können Fehler enthalten und sollten überprüft werden.", True,
   "Richtig. Eine IA kann sich irren oder Quellen erfinden. Auf Französisch: L'IA peut se tromper.")
mc("Was bedeutet „Je suis plutôt contre.“?", ["Ich bin eher dagegen.", "Ich bin völlig dafür.", "Ich bin unentschieden.", "Ich bin dafür."], 0,
   "être pour = dafür sein, être contre = dagegen sein, plutôt = eher.")
tf("Eine „fausse information“ (fake news) erkennt man oft daran, dass keine zuverlässige Quelle genannt wird.", True,
   "Richtig. Man sollte prüfen: Wer hat das veröffentlicht? Gibt es andere Quellen?")
multi("Wie kann man eine Information überprüfen?", ["die Quelle suchen", "andere seriöse Medien vergleichen", "das Datum prüfen",
                                                     "sie sofort teilen"], [0, 1, 2], "Erst prüfen, dann teilen.")
mc("Was bedeutet „Il ne faut pas croire tout ce qu'on lit sur Internet.“?", ["Man darf nicht alles glauben, was man im Internet liest.",
                                                                            "Man muss alles glauben, was im Internet steht.",
                                                                            "Man darf nichts im Internet lesen.",
                                                                            "Man liest im Internet nur die Wahrheit."], 0,
   "il ne faut pas = man darf nicht; tout ce qu'on lit = alles, was man liest.")
cloze("Ergänze (ça me + Verb des Gefühls): Les publicités sur les vidéos, ça m'___ ! (nerven)", [["énerve"]],
      "ça m'énerve = das nervt mich. Muster aus dem Lehrplan: ça me choque / ça m'agace / ça me fait plaisir.")
free("Sollte das Handy in der Schule verboten werden? Schreib eine kurze Stellungnahme (5–6 Sätze) mit Argumenten, Gegenargumenten und Schluss.",
     "Aujourd'hui, beaucoup d'écoles discutent de l'interdiction du portable. D'une part, sans portable, les élèves se concentrent mieux "
     "et ils se parlent davantage pendant la récré. D'autre part, le portable peut être utile pour chercher des informations en cours. "
     "Cependant, il faut des règles claires. À mon avis, le portable devrait rester dans le sac, sauf si le professeur l'autorise. "
     "En conclusion, je suis pour une interdiction partielle.",
     ["Einleitung zum Thema", "mindestens ein Argument und ein Gegenargument", "Konnektoren (d'une part, cependant, donc …)",
      "eigene Meinung mit à mon avis / je pense que", "Schlusssatz"])

# ------------------------------------------------------------------ Geschichte und Gegenwart (Kl. 9/10)
topic("histoire")
vocab([
    ("la guerre", "der Krieg", []), ("la paix", "der Frieden", []), ("le roi", "der König", []), ("la liberté", "die Freiheit", []),
    ("l'égalité", "die Gleichheit", ["die Gleichberechtigung"]), ("le citoyen", "der Bürger", ["der Staatsbürger"]),
    ("les droits de l'homme", "die Menschenrechte", []), ("l'occupation", "die Besatzung", ["die Besetzung"]),
    ("la résistance", "der Widerstand", []), ("l'indépendance", "die Unabhängigkeit", []), ("la colonie", "die Kolonie", []),
    ("le traité", "der Vertrag", []), ("l'amitié", "die Freundschaft", []), ("l'Union européenne", "die Europäische Union", ["EU", "die EU"]),
    ("la réconciliation", "die Versöhnung", []),
], tip="Wortschatz Geschichte: Viele Wörter ähneln dem Deutschen oder Englischen.")
mc("In welchem Jahr begann die Französische Revolution?", ["1789", "1815", "1848", "1871"], 0,
   "Am 14. Juli 1789 stürmten Pariserinnen und Pariser die Bastille, ein Gefängnis und Symbol der Königsmacht.")
mc("Was wurde im August 1789 verkündet?", ["die Erklärung der Menschen- und Bürgerrechte", "die Abschaffung des Euro",
                                          "der Élysée-Vertrag", "das Frauenwahlrecht"], 0,
   "La Déclaration des droits de l'homme et du citoyen (26. August 1789).")
DECL = "« Les hommes naissent et demeurent libres et égaux en droits. » (Déclaration des droits de l'homme et du citoyen, 1789, article 1)"
mc("Was bedeutet dieser Satz?", ["Die Menschen werden frei und gleich an Rechten geboren und bleiben es.",
                                 "Alle Menschen müssen dem König gehorchen.", "Nur Bürger haben Rechte.",
                                 "Die Menschen sind von Geburt an verschieden."], 0,
   "naître = geboren werden, demeurer = bleiben, égaux en droits = gleich an Rechten.", text=DECL)
cloze("Ergänze das Wort aus dem Text: Les hommes naissent et demeurent libres et ___ en droits.", [["égaux"]],
      "égal → Plural maskulin: égaux (-al → -aux).", text=DECL)
tf("König Ludwig XVI. (Louis XVI) wurde während der Revolution 1793 hingerichtet.", True,
   "Richtig. 1792 wurde Frankreich zur Republik erklärt, 1793 wurde der König hingerichtet.")
mc("Wer krönte sich 1804 zum Kaiser der Franzosen?", ["Napoléon Bonaparte", "Louis XIV", "Charles de Gaulle", "Jeanne d'Arc"], 0,
   "Napoléon führte auch den Code civil (1804) ein, ein Gesetzbuch, das bis heute nachwirkt.")
tf("Olympe de Gouges veröffentlichte 1791 eine Erklärung der Rechte der Frau und Bürgerin.", True,
   "Richtig. Sie forderte gleiche Rechte für Frauen und wurde 1793 hingerichtet.")
order("Bring die Ereignisse in die zeitliche Reihenfolge.", ["Sturm auf die Bastille", "Erklärung der Menschen- und Bürgerrechte",
                                                             "Hinrichtung Ludwigs XVI.", "Kaiserkrönung Napoleons"],
      "1789 (Juli) – 1789 (August) – 1793 – 1804.")
mc("Seit wann war Frankreich im Zweiten Weltkrieg größtenteils von der deutschen Wehrmacht besetzt?", ["seit 1940", "seit 1914", "seit 1933", "seit 1945"], 0,
   "Im Juni 1940 wurde Frankreich besiegt. Der Norden und die Atlantikküste wurden besetzt, im Süden regierte zunächst das Vichy-Regime unter Pétain; ab 1942 besetzte die Wehrmacht auch den Süden.")
mc("Was war „la Résistance“?", ["der französische Widerstand gegen die deutsche Besatzung", "eine französische Zeitung",
                                "die Regierung in Vichy", "ein Friedensvertrag"], 0,
   "Frauen und Männer der Résistance sabotierten, versteckten Verfolgte und verbreiteten Informationen.")
mc("Von wo aus rief Charles de Gaulle am 18. Juni 1940 im Radio zum Widerstand auf?", ["aus London", "aus Paris", "aus Algier", "aus Berlin"], 0,
   "L'appel du 18 juin wurde über die BBC gesendet.")
tf("Jean Moulin war ein wichtiger Anführer der Résistance, der die Widerstandsgruppen vereinigte.", True,
   "Richtig. Er wurde 1943 verhaftet und starb an den Folgen der Folter.")
mc("Wann landeten die Alliierten in der Normandie (le Débarquement)?", ["am 6. Juni 1944", "am 14. Juli 1789", "am 8. Mai 1945",
                                                                     "am 11. November 1918"], 0,
   "Der D-Day leitete die Befreiung Frankreichs ein. Paris wurde im August 1944 befreit.")
tf("Französinnen durften 1945 zum ersten Mal landesweit wählen.", True,
   "Richtig. Das Frauenwahlrecht wurde 1944 eingeführt, 1945 wählten Frauen zum ersten Mal.")
mc("Was bedeutet „la décolonisation“?", ["die Unabhängigkeit ehemaliger Kolonien", "die Gründung neuer Kolonien",
                                         "der Bau von Kolonialstädten", "eine Wirtschaftskrise"], 0,
   "Nach 1945 wurden die meisten französischen Kolonien unabhängig.")
mc("In welchem Jahr wurden viele afrikanische Kolonien Frankreichs, z. B. Senegal und Mali, unabhängig?", ["1960", "1919", "1945", "1989"], 0,
   "1960 wird oft „das Afrikanische Jahr“ genannt.")
mc("Welches Land wurde 1962 nach einem langen Krieg von Frankreich unabhängig?", ["Algerien", "Kanada", "Belgien", "Vietnam"], 0,
   "Der Algerienkrieg dauerte von 1954 bis 1962.")
tf("Französisch ist in vielen afrikanischen Ländern bis heute Amtssprache, weil sie früher französische Kolonien waren.", True,
   "Richtig, z. B. in Senegal oder der Elfenbeinküste. Daneben werden dort viele afrikanische Sprachen gesprochen.")
mc("Wer verkündete am 9. Mai 1950 den Plan einer Montanunion, der als Beginn der europäischen Einigung gilt?",
   ["Robert Schuman", "Napoléon", "Victor Hugo", "Louis Pasteur"], 0,
   "Der 9. Mai ist heute Europatag. 1951 entstand die Europäische Gemeinschaft für Kohle und Stahl.")
multi("Welche Länder gründeten 1957 mit den Römischen Verträgen die Europäische Wirtschaftsgemeinschaft?",
      ["Frankreich", "Bundesrepublik Deutschland", "Italien", "Großbritannien", "Spanien"], [0, 1, 2],
      "Gründerstaaten: Frankreich, BR Deutschland, Italien, Belgien, Niederlande und Luxemburg.")
mc("Welche Organisation fördert seit 1963 Begegnungen und Austausch junger Deutscher und Franzosen?",
   ["das Deutsch-Französische Jugendwerk (DFJW / OFAJ)", "die NATO", "die UNESCO", "der Europarat"], 0,
   "Das DFJW (Office franco-allemand pour la Jeunesse) entstand nach dem Élysée-Vertrag.")
tf("2019 unterzeichneten Deutschland und Frankreich in Aachen einen neuen Freundschaftsvertrag.", True,
   "Richtig. Der Vertrag von Aachen ergänzt den Élysée-Vertrag von 1963.")
mc("Was ist „Arte“?", ["ein deutsch-französischer Kultursender", "eine französische Automarke", "ein Museum in Paris",
                       "ein Gesetz über Kunst"], 0, "Arte sendet seit 1992 Programme auf Deutsch und Französisch.")
tf("1984 reichten sich François Mitterrand und Helmut Kohl in Verdun die Hände, um an die Toten der Weltkriege zu erinnern.", True,
   "Richtig. Das Bild gilt als Symbol der deutsch-französischen Versöhnung.")
mc("Welche Französin erhielt als erster Mensch zwei Nobelpreise (Physik 1903, Chemie 1911)?", ["Marie Curie", "Simone Veil",
                                                                                                "Olympe de Gouges", "Jeanne d'Arc"], 0,
   "Marie Curie (geboren in Warschau) forschte in Paris zur Radioaktivität.")
mc("Wer wurde 1979 erste Präsidentin des direkt gewählten Europäischen Parlaments?", ["Simone Veil", "Marie Curie", "Coco Chanel",
                                                                                      "Édith Piaf"], 0,
   "Simone Veil überlebte als Jugendliche das Konzentrationslager Auschwitz und setzte sich später für Europa ein.")
mc("Welcher Wissenschaftler entwickelte 1885 eine Impfung gegen Tollwut?", ["Louis Pasteur", "Jules Verne", "Victor Hugo", "Robert Schuman"], 0,
   "Nach ihm ist auch das Pasteurisieren (Haltbarmachen durch Erhitzen) benannt.")
mc("Welchen Roman schrieb Victor Hugo?", ["Les Misérables", "Le Petit Prince", "Le Tour du monde en quatre-vingts jours",
                                          "Les Trois Mousquetaires"], 0, "Les Misérables (Die Elenden) erschien 1862.")
tf("Das Gesetz von 1905 trennte in Frankreich Kirche und Staat (laïcité).", True,
   "Richtig. Der Staat ist seitdem religiös neutral, die Religionsfreiheit ist garantiert.")
mc("Seit welchem Jahr gilt die Verfassung der Fünften Republik (Ve République)?", ["1958", "1789", "1918", "2002"], 0,
   "Sie entstand unter Charles de Gaulle und stärkt die Rolle des Präsidenten.")
match("Ordne die Daten den Ereignissen zu.", [["1789", "Beginn der Französischen Revolution"], ["1944", "Befreiung von Paris"],
                                              ["1962", "Unabhängigkeit Algeriens"], ["1963", "Élysée-Vertrag"], ["2002", "Euro-Bargeld in Frankreich"]],
      "Ein Zeitstrahl hilft, Ereignisse zu ordnen.")
match("Ordne die Persönlichkeiten zu.", [["Jeanne d'Arc", "Heldin im Hundertjährigen Krieg (15. Jh.)"],
                                         ["Louis XIV", "der „Sonnenkönig“, ließ Versailles ausbauen"],
                                         ["Marie Curie", "Physikerin und Chemikerin, zwei Nobelpreise"],
                                         ["Jean Moulin", "Anführer der Résistance"], ["Simone Veil", "Politikerin, Präsidentin des Europaparlaments"]],
      "Bedeutende Persönlichkeiten der französischen Geschichte.")
fr("Übersetze: Die Französische Revolution begann 1789.", ["La Révolution française a commencé en 1789.",
                                                         "La Révolution française commence en 1789."],
   "commencer im passé composé (a commencé) oder als historisches Präsens. Jahreszahlen: en 1789.", "en + Jahreszahl")
fr("Übersetze: Deutschland und Frankreich sind heute befreundet.", ["L'Allemagne et la France sont amies aujourd'hui.",
                                                                 "Aujourd'hui, l'Allemagne et la France sont amies.",
                                                                 "Aujourd'hui, la France et l'Allemagne sont amies.",
                                                                 "La France et l'Allemagne sont amies aujourd'hui."],
   "Ländernamen haben einen Artikel: l'Allemagne, la France. Beide sind feminin: amies.", "Länder mit Artikel")
free("Stell auf Französisch eine Persönlichkeit oder ein Ereignis aus der französischen Geschichte vor (4–5 Sätze).",
     "Marie Curie est née en 1867 à Varsovie. Elle a fait ses études à Paris. Avec son mari Pierre, elle a découvert le radium. "
     "Elle a reçu deux prix Nobel. Pour moi, c'est une femme très courageuse.",
     ["Daten und Orte richtig", "Vergangenheitszeiten richtig (passé composé / imparfait)", "eine eigene Bewertung", "verständliche Sätze"])

# ------------------------------------------------------------------ Modes de vie en transformation (Kl. 11/12)
topic("modes_vie")
vocab([
    ("l'engagement", "das Engagement", ["der Einsatz"]), ("le bénévolat", "das Ehrenamt", ["die ehrenamtliche Arbeit"]),
    ("la colocation", "die Wohngemeinschaft", ["die WG"]), ("le loyer", "die Miete", []),
    ("la solitude", "die Einsamkeit", []), ("l'amitié", "die Freundschaft", []),
    ("le fossé des générations", "der Generationenkonflikt", ["die Generationenkluft"]),
    ("s'épanouir", "sich entfalten", ["aufblühen"]), ("l'estime de soi", "das Selbstwertgefühl", ["das Selbstbewusstsein"]),
    ("le mode de vie", "die Lebensweise", ["der Lebensstil"]), ("la vision du monde", "das Weltbild", ["die Weltsicht"]),
    ("le logement", "die Wohnung", ["die Unterkunft", "das Wohnen"]), ("le voisinage", "die Nachbarschaft", []),
    ("l'adolescence", "die Jugend", ["die Pubertät"]), ("le couple", "das Paar", ["die Partnerschaft"]),
    ("la parentalité", "die Elternschaft", []), ("se confier", "sich anvertrauen", []),
    ("l'entraide", "die gegenseitige Hilfe", ["die Hilfsbereitschaft", "die Nachbarschaftshilfe"]),
    ("la quête de soi", "die Selbstfindung", ["die Suche nach sich selbst"]), ("vivre seul", "allein leben", ["alleine leben"]),
], tip="Wortschatz Lebensweisen: Lerne die Wörter in kleinen Sätzen, z. B. „Elle s'épanouit dans son travail.“")
TEXTV = ("Léa, 17 ans, habite en colocation avec deux amies depuis septembre. « Au début, je voulais surtout être indépendante, "
         "raconte-t-elle. Mais j'ai vite compris que vivre ensemble demande des compromis. » Chaque semaine, les trois jeunes femmes "
         "se retrouvent pour cuisiner, et le samedi, Léa fait du bénévolat dans une association qui aide des collégiens à faire "
         "leurs devoirs. « Cela me donne le sentiment d'être utile », dit-elle.")
mc("Pourquoi Léa a-t-elle choisi la colocation ?", ["Elle voulait être indépendante.", "Elle ne supportait plus ses parents.",
                                                  "Elle cherchait un loyer plus cher.", "Elle voulait vivre seule."], 0,
   "Im Text steht: « Au début, je voulais surtout être indépendante. »", text=TEXTV)
mc("Was hat Léa schnell gelernt?", ["Zusammenleben erfordert Kompromisse.", "Eine WG ist immer billiger.",
                                    "Allein leben ist einfacher.", "Freundschaften sind nicht wichtig."], 0,
   "« vivre ensemble demande des compromis ».", text=TEXTV)
tf("Léa arbeitet samstags ehrenamtlich in einem Verein.", True, "« le samedi, Léa fait du bénévolat dans une association ».", text=TEXTV)
tf("Die Wohngemeinschaft besteht aus vier Personen.", False,
   "Im Text wohnt Léa mit zwei Freundinnen zusammen, also zu dritt.", text=TEXTV)
short("Warum engagiert sich Léa? Antworte auf Deutsch in einem Satz.", ["Sie hat das Gefühl, nützlich zu sein.",
      "Sie möchte nützlich sein", "Es gibt ihr das Gefühl, nützlich zu sein", "Sie fühlt sich nützlich"],
      "« Cela me donne le sentiment d'être utile. »", "être utile", text=TEXTV)
cloze("Ergänze: Léa ___ en colocation depuis septembre. (habiter, Präsens)", [["habite"]],
      "Mit „depuis“ steht im Französischen das Präsens, wenn die Handlung noch andauert.", "depuis + Präsens")
cloze("Ergänze mit dem subjonctif: Il est important que les jeunes ___ des responsabilités. (prendre)", [["prennent"]],
      "Nach „il est important que“ steht der subjonctif. prendre → que ils prennent.", "Stamm von ils prennent")
cloze("Ergänze den subjonctif: Je veux que mes amis ___ à l'heure. (être: ils …)", [["soient"]],
      "vouloir que + subjonctif; être → qu'ils soient.", "être ist unregelmäßig")
mc("Welcher Satz ist richtig?", ["Il faut que nous allions plus souvent voir nos grands-parents.",
                                 "Il faut que nous allons plus souvent voir nos grands-parents.",
                                 "Il faut que nous irons plus souvent voir nos grands-parents.",
                                 "Il faut que nous aller plus souvent voir nos grands-parents."], 0,
   "Nach il faut que steht der subjonctif: aller → que nous allions.")
mc("Welche Konstruktion drückt Gleichzeitigkeit aus („während er sprach“)?", ["en parlant (gérondif)", "parlé", "pour parler",
                                                                          "après parler"], 0,
   "Das gérondif (en + participe présent) zeigt, dass zwei Handlungen gleichzeitig ablaufen: Il écoute de la musique en travaillant.")
fr("Bilde das gérondif von „faire“ (en …).", ["en faisant"], "faisant ist das participe présent (Stamm von nous faisons + -ant).",
   "nous faisons", strict=True)
fr("Bilde das gérondif von „finir“ (en …).", ["en finissant"], "Stamm nous finissons + -ant: finissant.", "nous finissons", strict=True)
cloze("Ergänze das gérondif: Elle se détend ___ de la musique. (écouter)", [["en écoutant"]],
      "en + écout-ant = en écoutant.", "en + -ant")
mc("Welcher Satz ist ein Passiv?", ["Les jeunes sont aidés par des bénévoles.", "Les jeunes aident des bénévoles.",
                                    "Les jeunes se sont aidés.", "Les jeunes vont aider des bénévoles."], 0,
   "Passiv = être + participe passé (+ par …). Das Partizip richtet sich nach dem Subjekt.")
cloze("Ergänze das Passiv: Cette association ___ par des étudiants. (fonder, Passé composé: sie wurde gegründet)", [["a été fondée"]],
      "être im passé composé (a été) + participe passé, das sich an association (feminin) anpasst: fondée.",
      "a été + Partizip")
mc("Was bedeutet „Ma colocataire m'a donné un coup de main.“?", ["Meine Mitbewohnerin hat mir geholfen.",
                                                                  "Meine Mitbewohnerin hat mich geschlagen.",
                                                                  "Meine Mitbewohnerin hat mir die Hand gegeben.",
                                                                  "Meine Mitbewohnerin ist ausgezogen."], 0,
   "donner un coup de main ist eine feste Wendung für „helfen“.")
match("Ordne die Beziehungen zu.", [["les grands-parents", "die Großeltern"], ["un ami d'enfance", "ein Jugendfreund"],
                                    ["un voisin", "ein Nachbar"], ["un colocataire", "ein Mitbewohner"],
                                    ["un conjoint", "ein Ehepartner"]], "Beziehungswortschatz für Texte über Generationen und Freunde.")
match("Ordne die Redewendung ihrer Bedeutung zu.", [["avoir le cafard", "niedergeschlagen sein"],
                                                    ["se sentir à l'aise", "sich wohlfühlen"],
                                                    ["tomber amoureux", "sich verlieben"],
                                                    ["perdre le fil", "den Faden verlieren"],
                                                    ["prendre son envol", "flügge werden"]],
      "Idiomatische Wendungen kann man nicht Wort für Wort übersetzen.")
order("Ordne die Sätze zu einer kurzen Argumentation über das Leben in der WG.",
      ["D'abord, la colocation permet de partager le loyer.", "Ensuite, on n'est jamais seul à la maison.",
       "Cependant, il faut accepter les habitudes des autres.", "En conclusion, la colocation convient à ceux qui aiment la vie en groupe."],
      "Einleitung/erstes Argument – weiteres Argument – Gegenargument – Schluss.")
mc("Welches Wort passt zu einem Gegensatz? „Il vit seul, ___ il ne se sent pas isolé.“", ["pourtant", "donc", "parce que", "ainsi"], 0,
   "pourtant (dennoch) drückt einen unerwarteten Gegensatz aus. donc/ainsi folgern, parce que begründet.")
cloze("Ergänze die Konzession: ___ elle soit très jeune, elle vit déjà seule. (obwohl, mit subjonctif)", [["Bien que"]],
      "bien que + subjonctif. Vor einem Vokal oder stummen h wird es zu „bien qu'“, vor „elle“ bleibt es „bien que“.", "obwohl")
tf("Nach „bien que“ steht der indicatif.", False, "Nach bien que steht immer der subjonctif: bien que + subjonctif.")
tf("„Quête de soi“ meint die Suche nach der eigenen Identität.", True, "quête = Suche; soi = sich selbst.")
mc("Wie sagt man höflich, dass man eine andere Meinung hat?", ["Je ne suis pas tout à fait d'accord avec toi.", "Tu as tort !",
                                                               "C'est nul, ce que tu dis.", "Tais-toi."], 0,
   "Höfliche Distanz: Je ne suis pas tout à fait d'accord / Je vois les choses autrement.")
fr("Übersetze: Viele Jugendliche engagieren sich ehrenamtlich.",
   ["Beaucoup de jeunes s'engagent comme bénévoles.", "Beaucoup de jeunes s'engagent bénévolement.",
    "Beaucoup d'adolescents s'engagent comme bénévoles.", "Beaucoup de jeunes font du bénévolat."],
   "s'engager = sich engagieren; bénévole = ehrenamtlich; beaucoup de ohne Artikel.", "beaucoup de + Nomen")
free("Beschreibe in 5–6 Sätzen, wie du dir deine Wohnsituation in zehn Jahren vorstellst. Begründe deine Wahl.",
     "Dans dix ans, j'aimerais habiter dans une grande ville, peut-être en colocation avec des amis. Je pense que c'est plus "
     "agréable, car on partage les frais et on ne se sent pas seul. Bien que ce soit parfois fatigant, j'apprécie la vie en groupe. "
     "Pourtant, j'espère aussi avoir un coin à moi pour me reposer. En conclusion, je veux un mode de vie qui me permette de "
     "m'épanouir.",
     ["Einleitung und Schluss", "mindestens zwei Argumente", "ein Konnektor (cependant, pourtant, car …)",
      "ein subjonctif oder ein gérondif", "verständliche Sätze"])

# ------------------------------------------------------------------ Valeurs (Kl. 11/12)
topic("valeurs")
vocab([
    ("la liberté d'expression", "die Meinungsfreiheit", ["die Redefreiheit"]), ("la solidarité", "die Solidarität", []),
    ("la laïcité", "der Laizismus", ["die Laizität", "die Trennung von Kirche und Staat"]),
    ("l'immigré", "der Einwanderer", ["der Immigrant", "die Einwanderin"]), ("le réfugié", "der Flüchtling", ["der Geflüchtete"]),
    ("l'intégration", "die Integration", []), ("la discrimination", "die Diskriminierung", []),
    ("l'égalité des chances", "die Chancengleichheit", []), ("le préjugé", "das Vorurteil", []),
    ("la tolérance", "die Toleranz", []), ("le droit de vote", "das Wahlrecht", []),
    ("la dignité", "die Würde", []), ("l'asile", "das Asyl", []), ("la croyance", "der Glaube", ["die Überzeugung"]),
    ("le devoir", "die Pflicht", []), ("l'accueil", "die Aufnahme", ["der Empfang"]),
    ("le racisme", "der Rassismus", []), ("l'engagement citoyen", "das bürgerschaftliche Engagement", ["das Bürgerengagement"]),
    ("vivre ensemble", "zusammenleben", []), ("s'intégrer", "sich integrieren", ["sich eingliedern"]),
], tip="Wortschatz Werte: Viele Begriffe kennst du aus Ethik oder Politik, lerne die französischen Entsprechungen mit Genus.")
DEVISE = ("La devise de la République française est « Liberté, Égalité, Fraternité ». Elle figure sur les bâtiments publics. "
          "L'article 1 de la Constitution de 1958 précise que la France est une République indivisible, laïque, démocratique et sociale.")
mc("Wie lautet die Devise der französischen Republik?", ["Liberté, Égalité, Fraternité", "Dieu et mon droit", "Liberté, Unité, Justice",
                                                       "Travail, Famille, Patrie"], 0,
   "Die Devise stammt aus der Revolutionszeit und steht heute in der Verfassung.", text=DEVISE)
tf("Nach dem Text steht die Devise auch an öffentlichen Gebäuden.", True,
   "« Elle figure sur les bâtiments publics. » (figurer sur = stehen auf)", text=DEVISE)
mc("Was bedeutet „indivisible“?", ["unteilbar", "unsichtbar", "unbesiegbar", "unveränderlich"], 0,
   "divisible/indivisible gehört zu diviser = teilen.", text=DEVISE)
mc("Was bedeutet „la laïcité“ in Frankreich?", ["Der Staat ist religiös neutral und garantiert die Religionsfreiheit.",
                                                 "Religion ist verboten.", "Eine Religion ist Staatsreligion.",
                                                 "Nur Katholiken dürfen Lehrer werden."], 0,
   "Laïcité beruht auf dem Gesetz von 1905: Trennung von Kirche und Staat, Gewissens- und Religionsfreiheit.")
tf("In Frankreich sind religiöse Zeichen für Schülerinnen und Schüler an öffentlichen Schulen durch ein Gesetz von 2004 eingeschränkt.", True,
   "Richtig: Gesetz von 2004 zu auffälligen religiösen Zeichen in öffentlichen Schulen. Man kann darüber lebhaft diskutieren.")
mc("Wer wirkte als französischer Jurist an der Allgemeinen Erklärung der Menschenrechte von 1948 mit?",
   ["René Cassin", "Napoléon Bonaparte", "Victor Hugo", "Louis Pasteur"], 0,
   "René Cassin gehörte zu den Autoren der Allgemeinen Erklärung der Menschenrechte von 1948 und erhielt 1968 den Friedensnobelpreis.")
match("Ordne den Wert seiner Definition zu.", [["la liberté", "Man darf frei handeln, solange man andere nicht schädigt"],
                                                ["l'égalité", "Alle haben dieselben Rechte"],
                                                ["la fraternité", "Zusammenhalt und Solidarität"],
                                                ["la tolérance", "Andere Meinungen respektieren"],
                                                ["la justice", "Gleiche Regeln, gerechte Entscheidungen"]],
      "Die Werte der Republik sind im Unterricht oft Thema von Diskussionen.")
cloze("Ergänze mit dem subjonctif: Il faut que chacun ___ les opinions des autres. (respecter)", [["respecte"]],
      "Subjonctif der -er-Verben: que je/il respecte (wie Indikativ), aber que nous respections.", "subjonctif")
cloze("Ergänze: Je suis content qu'il ___ le droit de vote. (avoir: il …)", [["ait"]],
      "Nach Gefühlsausdrücken wie être content que steht der subjonctif; avoir → qu'il ait.", "avoir ist unregelmäßig")
cloze("Ergänze: Il est nécessaire que les écoles ___ ouvertes à tous. (être: elles …)", [["soient"]],
      "il est nécessaire que + subjonctif: elles soient.", "être")
mc("Welcher Satz ist richtig?", ["Je pense que la tolérance est importante.", "Je pense que la tolérance soit importante.",
                                 "Je pense que la tolérance serait importante.", "Je pense que la tolérance sera important."], 0,
   "Nach „je pense que“ im bejahten Satz steht der indicatif. Bei „je ne pense pas que“ folgt der subjonctif.")
mc("Welcher Satz ist richtig?", ["Je ne pense pas que ce soit juste.", "Je ne pense pas que c'est juste.",
                                 "Je ne pense pas que ce sera juste.", "Je ne pense pas que ce serait juste."], 0,
   "Verneintes „penser que“ verlangt den subjonctif: que ce soit juste.")
tf("Nach „il est évident que“ steht der subjonctif.", False,
   "Nach Ausdrücken der Gewissheit (il est évident que, il est certain que) steht der indicatif.")
mc("Welche Struktur drückt eine Bedingung mit Möglichkeit aus („wenn ich Zeit hätte, würde ich helfen“)?",
   ["Si j'avais le temps, j'aiderais.", "Si j'aurais le temps, j'aiderais.", "Si j'ai eu le temps, j'aiderais.", "Si j'aurai le temps, j'aidais."], 0,
   "si + imparfait → conditionnel présent. Nach „si“ steht nie conditionnel.")
TEXTM = ("En 2015, des milliers de personnes ont fui la guerre et sont arrivées en Europe. Dans plusieurs villes, des habitants ont "
         "offert des repas, des vêtements ou des cours de langue. D'autres craignaient que l'accueil soit trop difficile. "
         "Le débat sur la migration oppose souvent la solidarité aux inquiétudes économiques, mais beaucoup pensent "
         "qu'une intégration réussie profite à toute la société.")
mc("Welche Haltung zeigen viele Bewohnerinnen und Bewohner nach dem Text?", ["Sie helfen mit Essen, Kleidung und Sprachkursen.",
                                                                              "Sie verlassen die Städte.", "Sie lehnen jede Hilfe ab.",
                                                                              "Sie sind nicht informiert."], 0,
   "Der Text nennt Mahlzeiten, Kleidung und Sprachkurse.", text=TEXTM)
tf("Im Text haben alle Menschen die Aufnahme der Geflüchteten begrüßt.", False,
   "„D'autres craignaient que l'accueil soit trop difficile“ zeigt, dass es auch Sorgen gab.", text=TEXTM)
short("Was bedeutet „craindre“ im Text? Antworte auf Deutsch.", ["fürchten", "befürchten", "Angst haben"],
      "craindre que + subjonctif = fürchten, dass …", text=TEXTM)
cloze("Ergänze den subjonctif: D'autres craignaient que l'accueil ___ trop difficile. (être)", [["soit"]],
      "Nach craindre que steht der subjonctif; être → qu'il/elle soit.", "être", text=TEXTM)
mc("Welche Aussage fasst den letzten Satz am besten zusammen?", ["Eine gelungene Integration nutzt der ganzen Gesellschaft.",
                                                                  "Migration ist immer ein Problem.",
                                                                  "Die Wirtschaft leidet unter Integration.",
                                                                  "Integration ist nicht möglich."], 0,
   "« une intégration réussie profite à toute la société ».", text=TEXTM)
match("Ordne die Begriffe zu.", [["un demandeur d'asile", "ein Asylbewerber"], ["la naturalisation", "die Einbürgerung"],
                                 ["un titre de séjour", "eine Aufenthaltserlaubnis"], ["un sans-papiers", "ein Mensch ohne Papiere"],
                                 ["la double nationalité", "die doppelte Staatsbürgerschaft"]],
      "Wichtige Begriffe aus dem Themenfeld Migration und Integration.")
mc("Was ist ein „préjugé“?", ["ein Urteil ohne genaue Kenntnis", "ein Gerichtsurteil", "eine Stellungnahme des Präsidenten", "ein Gesetz"], 0,
   "pré-jugé = vorgefasstes Urteil, z. B. über eine Gruppe.")
multi("Welche Formulierungen drücken eine Meinung aus?", ["À mon avis,", "Selon moi,", "Il est prouvé que", "Je trouve que"], [0, 1, 3],
      "À mon avis, selon moi und je trouve que sind persönlich. „Il est prouvé que“ stellt eine Tatsache dar.")
fr("Übersetze: Jeder hat das Recht auf Würde.", ["Chacun a droit à la dignité.", "Tout le monde a droit à la dignité.",
                                                "Chacun a le droit à la dignité.", "Chacun a le droit d'avoir de la dignité."],
   "avoir droit à + Nomen = ein Recht auf etwas haben.", "avoir droit à")
fr("Übersetze: Es ist wichtig, dass alle gleich behandelt werden.", ["Il est important que tous soient traités de la même manière.",
                                                                  "Il est important que tous soient traités de la même façon.",
                                                                  "Il est important que tout le monde soit traité de la même manière.",
                                                                  "Il est important que tout le monde soit traité de la même façon.",
                                                                  "Il est important que tous soient traités également."],
   "Subjonctif Passiv: que tous soient traités. tout le monde steht im Singular (soit traité).", "subjonctif + Passiv")
order("Ordne die Sätze zu einem kurzen Plädoyer für Toleranz.",
      ["Dans une société plurielle, les opinions diffèrent.", "Pourtant, chacun doit respecter la dignité de l'autre.",
       "C'est pourquoi la tolérance est indispensable.", "Il faut donc que nous apprenions à dialoguer."],
      "Ausgangslage – Gegensatz – Folgerung – Appell.")
free("Sollte die Schule Schülerinnen und Schüler zu bürgerschaftlichem Engagement verpflichten? Nimm in 6–8 Sätzen Stellung.",
     "À mon avis, l'école devrait proposer le bénévolat, mais ne pas l'imposer. D'une part, un engagement social aide à comprendre la "
     "solidarité. D'autre part, une obligation risque de décourager les jeunes. Bien que le temps libre soit limité, beaucoup de "
     "lycéens aimeraient aider. Il faut donc que l'école organise des projets volontaires. En conclusion, je suis pour un engagement libre.",
     ["klare Position", "zwei Argumente und ein Gegenargument", "Konnektoren", "ein subjonctif", "Schlusssatz"])

# ------------------------------------------------------------------ La France et l'Allemagne au cœur de l'Europe (Kl. 11/12)
topic("franco_allemand")
vocab([
    ("la réconciliation", "die Versöhnung", []), ("le jumelage", "die Städtepartnerschaft", ["die Partnerschaft"]),
    ("l'échange scolaire", "der Schüleraustausch", []), ("le traité", "der Vertrag", []),
    ("le couple franco-allemand", "das deutsch-französische Tandem", ["das deutsch-französische Paar"]),
    ("la construction européenne", "der europäische Einigungsprozess", ["die europäische Einigung"]),
    ("la monnaie unique", "die gemeinsame Währung", ["die Einheitswährung"]), ("le Parlement européen", "das Europäische Parlament", []),
    ("l'élargissement", "die Erweiterung", []), ("le marché commun", "der gemeinsame Markt", ["der Binnenmarkt"]),
    ("la frontière", "die Grenze", []), ("la mémoire", "die Erinnerung", ["das Gedächtnis"]),
    ("l'identité nationale", "die nationale Identität", []), ("le chancelier", "der Bundeskanzler", ["der Kanzler"]),
    ("le Bundestag", "der Bundestag", []), ("la coopération", "die Zusammenarbeit", ["die Kooperation"]),
    ("la chute du Mur", "der Mauerfall", ["der Fall der Mauer"]), ("l'amitié franco-allemande", "die deutsch-französische Freundschaft", []),
    ("l'ennemi héréditaire", "der Erbfeind", []), ("l'État membre", "der Mitgliedstaat", ["das Mitgliedsland"]),
], tip="Wortschatz Europa: Viele Wörter sind aus dem Lateinischen verwandt, achte auf das Genus.")
mc("Wann wurde der Élysée-Vertrag unterzeichnet?", ["1963", "1945", "1957", "1990"], 0,
   "Konrad Adenauer und Charles de Gaulle unterzeichneten ihn am 22. Januar 1963 in Paris.")
mc("Welche zwei Politiker unterzeichneten den Élysée-Vertrag?", ["Adenauer und de Gaulle", "Kohl und Mitterrand", "Merkel und Sarkozy", "Brandt und Pompidou"], 0,
   "Der Vertrag regelt regelmäßige Konsultationen und die Jugendarbeit (DFJW).")
mc("Welche Erklärung gilt als Gründungsmoment der europäischen Einigung (9. Mai 1950)?", ["die Schuman-Erklärung", "der Vertrag von Maastricht",
                                                                                            "die Charta der Vereinten Nationen", "der Code civil"], 0,
   "Robert Schuman schlug vor, die Kohle- und Stahlproduktion unter eine gemeinsame Behörde zu stellen. So sollte Krieg zwischen Frankreich und Deutschland „materiell unmöglich“ werden.")
order("Ordne diese Schritte der europäischen Integration zeitlich.", ["Schuman-Erklärung", "Römische Verträge", "Élysée-Vertrag",
                                                                      "Vertrag von Maastricht"],
      "1950 – 1957 – 1963 – 1992.")
mc("Welcher Vertrag von 1992 schuf die Europäische Union und bereitete den Euro vor?", ["der Vertrag von Maastricht", "der Vertrag von Versailles",
                                                                                      "der Vertrag von Rom", "der Vertrag von Aachen"], 0,
   "Der Vertrag von Maastricht trat 1993 in Kraft.")
tf("Der Euro wurde als Bargeld 2002 in Deutschland und Frankreich eingeführt.", True,
   "Richtig. Die gemeinsame Währung wurde 1999 als Buchgeld und 2002 als Bargeld eingeführt.")
mc("Was geschah am 9. November 1989?", ["Der Mauerfall in Berlin", "Der Élysée-Vertrag", "Die Einführung des Euro", "Der Beitritt Frankreichs zur EU"], 0,
   "La chute du Mur de Berlin führte zur deutschen Einheit am 3. Oktober 1990.")
tf("Frankreich und Deutschland sind beide Gründungsmitglieder der Europäischen Wirtschaftsgemeinschaft.", True,
   "Richtig. 1957 gründeten Frankreich, die BR Deutschland, Italien, Belgien, die Niederlande und Luxemburg die EWG.")
mc("Welches Ereignis von 1984 gilt als Symbol der Versöhnung?", ["Mitterrand und Kohl halten sich in Verdun an der Hand",
                                                                  "Der Bau der Berliner Mauer",
                                                                  "Die Gründung der NATO",
                                                                  "Die Eröffnung des Eurotunnels"], 0,
   "Verdun war 1916 Schauplatz einer der längsten Schlachten des Ersten Weltkriegs.")
tf("Deutsche und Franzosen sprechen heute von „l'ennemi héréditaire“, wenn sie ihre Beziehung beschreiben.", False,
   "Der Begriff beschrieb früher das Verhältnis; heute spricht man von Freundschaft und Partnerschaft.")
match("Ordne die Institutionen zu.", [["le DFJW / l'OFAJ", "Jugendwerk für Austausch"], ["Arte", "gemeinsamer Kultursender"],
                                      ["le Conseil des ministres franco-allemand", "regelmäßiges Regierungstreffen"],
                                      ["l'Université franco-allemande", "gemeinsame Hochschulabschlüsse"],
                                      ["la brigade franco-allemande", "gemeinsamer Truppenverband"]],
      "Deutschland und Frankreich arbeiten in vielen Bereichen institutionell zusammen.")
TEXTR = ("Chaque année, des milliers d'élèves participent à un échange scolaire entre l'Allemagne et la France. Jonas, 16 ans, a passé "
         "trois mois à Lyon. « J'ai d'abord eu du mal à comprendre les repas du soir, qui commencent très tard », raconte-t-il. "
         "Mais après quelques semaines, il a découvert qu'on pouvait parler de tout à table. Avant de rentrer, il a dit à sa famille "
         "d'accueil : « Je reviendrai l'été prochain ! »")
mc("Wie lange war Jonas in Lyon?", ["drei Monate", "drei Wochen", "ein Jahr", "ein Wochenende"], 0, "« trois mois à Lyon ».", text=TEXTR)
mc("Was fiel Jonas zuerst schwer?", ["Die späten Abendessen zu verstehen.", "Die Sprache der Lehrer.", "Das Wetter.", "Die Schulbücher."], 0,
   "« J'ai d'abord eu du mal à comprendre les repas du soir, qui commencent très tard ».", text=TEXTR)
tf("Jonas wollte nie wieder nach Frankreich zurückkehren.", False, "Er sagt: « Je reviendrai l'été prochain ! »", text=TEXTR)
short("Was entdeckte Jonas nach einigen Wochen am Esstisch? Antworte auf Deutsch.", ["Dass man über alles sprechen konnte",
      "Man konnte über alles reden", "Man kann am Tisch über alles sprechen", "Dass man über alles reden kann"],
      "« il a découvert qu'on pouvait parler de tout à table ».", text=TEXTR)
cloze("Ergänze das futur simple: Je ___ l'été prochain. (revenir)", [["reviendrai"]], "revenir hat den unregelmäßigen Stamm reviend-: je reviendrai.",
      "wie venir")
cloze("Ergänze das passé composé: Jonas ___ trois mois à Lyon. (passer)", [["a passé"]], "Das passé composé von passer mit Zeitangabe wird mit avoir gebildet.", "avoir")
mc("Welcher Satz im Passiv ist richtig?", ["L'échange est organisé par le lycée.", "L'échange organise par le lycée.",
                                           "L'échange est organiser par le lycée.", "L'échange a organisé le lycée."], 0,
   "être + participe passé: est organisé, mit par + Urheber.")
cloze("Ergänze das Passiv: Le traité ___ en 1963. (signer, passé composé Passiv)", [["a été signé"]],
      "Passiv im passé composé: a été + participe passé (signé, maskulin wegen le traité).", "a été + Partizip")
mc("Welche Konstruktion verwendet man, um zwei gleichzeitige Handlungen zu verbinden?", ["le gérondif (en + -ant)", "le futur simple", "le plus-que-parfait", "l'impératif"], 0,
   "Jonas apprend le français en vivant en France.")
fr("Bilde das gérondif von „vivre“ (en …).", ["en vivant"], "nous vivons → vivant.", "nous vivons", strict=True)
fr("Bilde das gérondif von „prendre“ (en …).", ["en prenant"], "nous prenons → prenant.", "nous prenons", strict=True)
cloze("Ergänze mit dem Relativpronomen dont: C'est un projet ___ les deux pays sont fiers. (stolz sein auf: être fier de)", [["dont"]],
      "être fier de + Nomen → dont: le projet dont les deux pays sont fiers.", "de + Nomen")
cloze("Ergänze mit lequel: Le pays dans ___ il a séjourné s'appelle la France. (dans + Relativpronomen, maskulin Sg.)", [["lequel"]],
      "Nach Präpositionen (dans, avec, pour …) steht bei Sachen lequel/laquelle/lesquels/lesquelles.", "pays = maskulin")
mc("Wie sagt man: „Ich freue mich, dass wir zusammenarbeiten.“", ["Je me réjouis que nous coopérions.", "Je me réjouis que nous coopérons.",
                                                                   "Je me réjouis que nous coopérerons.", "Je me réjouis que nous coopérerions."], 0,
   "Gefühle (se réjouir que) verlangen den subjonctif: que nous coopérions.")
multi("Welche Aussagen über die deutsch-französischen Beziehungen sind richtig?", ["Sie begannen nach 1945 mit der Versöhnung.",
                                                                                  "Der Élysée-Vertrag stärkte den Jugendaustausch.",
                                                                                  "Beide Länder gehören zur Eurozone.",
                                                                                  "Frankreich ist kein EU-Mitglied."], [0, 1, 2],
      "Frankreich ist Gründungsmitglied der EU. Alle anderen Aussagen stimmen.")
mc("Welcher Unterschied gilt politisch? Frankreich hat ein ... System.", ["semi-präsidentielles", "rein parlamentarisches", "monarchisches", "rätedemokratisches"], 0,
   "Der französische Präsident wird direkt gewählt und hat starke Befugnisse; Deutschland hat ein parlamentarisches System mit Bundeskanzler.")
tf("In Deutschland wird die Bundeskanzlerin bzw. der Bundeskanzler vom Bundestag gewählt.", True,
   "Richtig. In Frankreich wird der Präsident hingegen direkt vom Volk gewählt.")
fr("Übersetze: Die Zusammenarbeit zwischen Deutschland und Frankreich ist wichtig für Europa.",
   ["La coopération entre l'Allemagne et la France est importante pour l'Europe.",
    "La coopération entre la France et l'Allemagne est importante pour l'Europe.",
    "La coopération entre l'Allemagne et la France est essentielle pour l'Europe.",
    "La coopération entre la France et l'Allemagne est essentielle pour l'Europe."],
   "coopération ist feminin: importante. Länder mit Artikel.", "feminin")
match("Ordne die Persönlichkeiten zu.", [["Robert Schuman", "französischer Außenminister, Initiator der Montanunion"],
                                         ["Konrad Adenauer", "erster Bundeskanzler der BRD"],
                                         ["Charles de Gaulle", "Gründer der Fünften Republik"],
                                         ["Jean Monnet", "Mitgestalter der europäischen Einigung"],
                                         ["Simone Veil", "erste Präsidentin des direkt gewählten Europäischen Parlaments"]],
      "Ein paar bedeutende Persönlichkeiten der europäischen Geschichte.")
mc("Welche Stadt ist Sitz des Europäischen Parlaments (offizieller Sitz)?", ["Straßburg", "Paris", "Berlin", "Genf"], 0,
   "Das Parlament tagt in Straßburg (Strasbourg), Ausschüsse arbeiten in Brüssel.")
tf("Straßburg liegt direkt an der Grenze zu Deutschland.", True,
   "Richtig. Die Stadt liegt am Rhein; Kehl auf deutscher Seite ist über die Rheinbrücke erreichbar.")
free("Beschreibe in 5–6 Sätzen, warum die deutsch-französische Freundschaft für Europa wichtig ist.",
     "L'amitié franco-allemande est importante parce que les deux pays sont des moteurs de l'Europe. Après deux guerres mondiales, "
     "la réconciliation a permis la paix. Grâce aux échanges scolaires, les jeunes se connaissent mieux. Bien que les deux pays "
     "aient parfois des opinions différentes, ils cherchent toujours des compromis. À mon avis, cette coopération doit continuer.",
     ["Einleitung", "zwei historische oder aktuelle Argumente", "ein subjonctif oder Konnektor", "eigene Meinung", "verständliche Sätze"])

# ------------------------------------------------------------------ La France et la francophonie (Kl. 11/12)
topic("francophonie")
vocab([
    ("la francophonie", "die Frankophonie", []), ("la colonisation", "die Kolonisierung", ["die Kolonialisierung"]),
    ("l'héritage colonial", "das koloniale Erbe", []), ("l'indépendance", "die Unabhängigkeit", []),
    ("la province", "die Provinz", []), ("la région", "die Region", []), ("le département", "das Département", ["der Verwaltungsbezirk"]),
    ("la préfecture", "die Präfektur", []), ("le Siècle des lumières", "das Zeitalter der Aufklärung", ["die Aufklärung"]),
    ("la république", "die Republik", []), ("le président de la République", "der Staatspräsident", ["der französische Präsident"]),
    ("l'Assemblée nationale", "die Nationalversammlung", []), ("le Sénat", "der Senat", []),
    ("les élections", "die Wahlen", []), ("le suffrage universel", "das allgemeine Wahlrecht", []),
    ("l'outre-mer", "die Überseegebiete", ["Übersee"]), ("la langue officielle", "die Amtssprache", []),
    ("la diversité linguistique", "die Sprachenvielfalt", ["die sprachliche Vielfalt"]), ("le Maghreb", "der Maghreb", []),
    ("l'Afrique subsaharienne", "Subsahara-Afrika", ["das subsaharische Afrika"]),
], tip="Wortschatz Frankophonie: Lerne die Begriffe mit Beispielen aus Ländern, die du kennst.")
mc("Welche Hauptstadt hat Senegal?", ["Dakar", "Abidjan", "Tunis", "Kinshasa"], 0, "Dakar ist die Hauptstadt des Senegal; Abidjan ist die größte Stadt der Elfenbeinküste.")
mc("In welchem dieser Länder ist Französisch eine Amtssprache?", ["Kanada", "Marokko als alleinige Amtssprache", "Brasilien", "Indien als einzige Amtssprache"], 0,
   "In Kanada sind Englisch und Französisch Amtssprachen auf Bundesebene; Québec ist französischsprachig.")
mc("Welche Provinz Kanadas ist überwiegend französischsprachig?", ["Québec", "Alberta", "Ontario", "Manitoba"], 0, "In Québec ist Französisch die einzige Amtssprache der Provinz.")
mc("Welche Organisation vereint französischsprachige Länder und Regionen?", ["l'Organisation internationale de la Francophonie (OIF)", "die NATO",
                                                                            "der Europarat", "die OPEC"], 0,
   "Die OIF fördert Sprache, Kultur und Zusammenarbeit der Mitgliedsstaaten.")
tf("Französisch wird nur in Europa gesprochen.", False, "Die meisten Französischsprachigen leben heute in Afrika.")
match("Ordne das Land seiner Hauptstadt zu.", [["la Côte d'Ivoire", "Yamoussoukro"], ["le Sénégal", "Dakar"], ["le Maroc", "Rabat"],
                                               ["le Québec", "la ville de Québec"], ["la Belgique", "Bruxelles"]],
      "Hauptstadt der Elfenbeinküste: politisch Yamoussoukro, wirtschaftlich Abidjan.")
match("Ordne die französischen Regionen den Städten zu.", [["la Bretagne", "Rennes"], ["la Provence", "Marseille"],
                                                          ["l'Alsace", "Strasbourg"], ["l'Occitanie", "Toulouse"], ["la Normandie", "Rouen"]],
      "Frankreich ist in Regionen gegliedert, die teils eigene Sprachen und Traditionen haben.")
mc("Wie viele Regionen hat das französische Festland (Métropole) seit 2016?", ["13", "27", "9", "50"], 0,
   "Zusammenschlüsse haben die Zahl von 22 auf 13 verringert. Dazu kommen die Überseegebiete.")
tf("Paris ist nicht nur Hauptstadt, sondern auch politisches und kulturelles Zentrum Frankreichs.", True,
   "Frankreichs Zentralismus wird auch als „Paris et le désert français“ diskutiert. Heute wird die Rolle der Regionen gestärkt.")
mc("Was bezeichnet man mit „la province“ in der Alltagssprache?", ["alles außerhalb von Paris", "nur die Küste", "die Überseegebiete",
                                                                  "Nordfrankreich allein"], 0,
   "Im Gegensatz zu Paris spricht man von „la province“ und „les provinciaux“.")
TEXTK = ("Pendant la colonisation, la France a dirigé de nombreux territoires en Afrique, en Asie et dans les Caraïbes. Après 1945, "
         "des mouvements pour l'indépendance se sont développés. La plupart des colonies africaines sont devenues indépendantes en 1960. "
         "Aujourd'hui, le français reste une langue officielle dans plusieurs de ces pays, où il coexiste avec les langues locales. "
         "Certains politiques et historiens demandent que la France reconnaisse mieux son passé colonial.")
mc("Was geschah laut Text nach 1945?", ["Unabhängigkeitsbewegungen entstanden.", "Neue Kolonien wurden gegründet.",
                                       "Das Französische wurde verboten.", "Alle Kolonien blieben französisch."], 0,
   "« des mouvements pour l'indépendance se sont développés ».", text=TEXTK)
tf("Im Text steht, dass Französisch heute in allen ehemaligen Kolonien Amtssprache ist.", False,
   "Text: « dans plusieurs de ces pays » – nicht in allen.", text=TEXTK)
short("Welche Forderung nennen manche Politiker und Historiker laut Text? Antworte auf Deutsch.", ["Frankreich soll seine koloniale Vergangenheit besser anerkennen",
      "Frankreich soll sein koloniales Erbe besser anerkennen", "Dass Frankreich seine Kolonialvergangenheit besser anerkennt"],
      "« demandent que la France reconnaisse mieux son passé colonial » (subjonctif nach demander que).", text=TEXTK)
cloze("Ergänze den subjonctif: Certains demandent que la France ___ son passé colonial. (reconnaître)", [["reconnaisse"]],
      "reconnaître → que la France reconnaisse (Stamm nach ils reconnaissent).", "demander que + subjonctif", text=TEXTK)
mc("Welche Zeitform steht in „Après 1945, les mouvements se sont développés“?", ["passé composé", "imparfait", "futur simple", "plus-que-parfait"], 0,
   "se sont développés: passé composé eines reflexiven Verbs mit être.", text=TEXTK)
cloze("Ergänze das Partizip: Ces pays ___ indépendants en 1960. (devenir, passé composé)", [["sont devenus"]],
      "devenir wird mit être konjugiert; das Partizip passt sich dem Subjekt an: devenus.", "être + devenu(s)")
mc("Was bedeutet „la décolonisation“?", ["Prozess, in dem ehemalige Kolonien unabhängig wurden", "Gründung neuer Kolonien",
                                         "Teilung einer Stadt", "Handel mit Kolonialwaren"], 0,
   "Die Dekolonisation fand vor allem zwischen 1945 und den 1970er Jahren statt.")
mc("Welcher Krieg endete 1962 mit der Unabhängigkeit eines nordafrikanischen Landes von Frankreich?", ["la guerre d'Algérie", "la guerre de Cent Ans",
                                                                                                    "la guerre de Crimée", "la guerre de Sécession"], 0,
   "Der Algerienkrieg 1954–1962 forderte viele Opfer und prägt bis heute die Erinnerungskultur beider Länder.")
tf("Die Insel Réunion im Indischen Ozean gehört als Überseedepartement zu Frankreich.", True,
   "Richtig. Wie Martinique, Guadeloupe, Guyane und Mayotte ist sie Teil der Republik und der EU-Region „äußerste Randgebiete“.")
multi("Welche dieser Länder haben Französisch als (eine) Amtssprache?", ["Belgien", "die Schweiz", "Luxemburg", "Portugal", "Japan"], [0, 1, 2],
      "In Belgien, der Schweiz und Luxemburg gehört Französisch zu den Amtssprachen.")
mc("Welche Aufgabe hat der französische Präsident laut Verfassung der Fünften Republik?", ["Er ist direkt gewähltes Staatsoberhaupt mit großer Macht.",
                                                                                          "Er hat keine Befugnisse.",
                                                                                          "Er wird vom König ernannt.", "Er wird von den Gerichten gewählt."], 0,
   "Der Präsident wird für fünf Jahre vom Volk gewählt, ernennt den Premierminister und leitet die Außen- und Verteidigungspolitik.")
mc("Welche Kammern bilden das französische Parlament?", ["l'Assemblée nationale et le Sénat", "le Bundestag et le Bundesrat",
                                                        "le Conseil d'État et le Parlement européen", "la Cour de cassation et le Sénat"], 0,
   "Die Nationalversammlung wird direkt gewählt, der Senat indirekt.")
tf("Die Aufklärung (le Siècle des lumières) prägte die Ideen der Französischen Revolution.", True,
   "Denker wie Voltaire, Montesquieu und Rousseau forderten Freiheit, Gewaltenteilung und Volkssouveränität.")
match("Ordne die Aufklärer ihren Ideen zu.", [["Voltaire", "Kampf gegen Intoleranz"], ["Montesquieu", "Gewaltenteilung"],
                                              ["Rousseau", "Gesellschaftsvertrag"], ["Diderot", "Herausgeber der Encyclopédie"],
                                              ["Olympe de Gouges", "Rechte der Frau"]],
      "Aufklärer kritisierten Willkür und forderten Vernunft und Gleichheit.")
cloze("Ergänze mit dem Passiv: Le français ___ par des millions de personnes en Afrique. (parler, Präsens Passiv)", [["est parlé"]],
      "Passiv Präsens: être + participe passé. Singular le français → est parlé.", "est + Partizip")
cloze("Ergänze mit dem Passiv im imparfait: Autrefois, ces langues ___ à l'école. (interdire, Plural feminin)", [["étaient interdites"]],
      "imparfait Passiv: étaient + participe passé, feminin Plural.", "étaient + interdites")
fr("Übersetze: Die Regionen haben eigene Traditionen und Sprachen.", ["Les régions ont leurs propres traditions et langues.",
                                                                     "Les régions ont leurs propres traditions et leurs propres langues.",
                                                                     "Les régions ont des traditions et des langues propres."],
   "leurs propres = ihre eigenen. Plural von langue: langues.", "leurs propres")
fr("Übersetze: Paris ist die Hauptstadt Frankreichs.", ["Paris est la capitale de la France."], "capitale ist feminin: la capitale de la France.", "capitale")
mc("Welche Aussage über Mehrsprachigkeit in Afrika ist richtig?", ["Französisch existiert neben vielen Nationalsprachen.", "Es gibt nur eine Sprache.",
                                                                  "Französisch ersetzt alle anderen Sprachen.", "Es wird nur Französisch gelehrt."], 0,
   "In vielen Ländern wie dem Senegal sprechen die Menschen Wolof, Pulaar und weitere Sprachen neben dem Französischen.")
free("Welche Rolle sollte das Französische in ehemaligen Kolonien deiner Meinung nach spielen? Schreib 5–6 Sätze.",
     "À mon avis, le français peut être utile dans les pays francophones parce qu'il facilite la communication entre régions et avec "
     "l'étranger. Cependant, il ne faut pas oublier les langues locales. Bien qu'il soit pratique, le français ne doit pas remplacer ces langues. "
     "Il est donc important que l'école enseigne les deux. En conclusion, je plaide pour le plurilinguisme.",
     ["klare Position", "Pro und Contra", "Konnektoren", "ein subjonctif", "respektvoller Ton"])

# ------------------------------------------------------------------ L'individu dans la société (Kl. 11/12)
topic("individu")
vocab([
    ("la tradition", "die Tradition", []), ("la tendance", "der Trend", ["die Tendenz"]), ("le tableau", "das Gemälde", ["das Bild"]),
    ("le peintre", "der Maler", ["die Malerin"]), ("l'impressionnisme", "der Impressionismus", []),
    ("le surréalisme", "der Surrealismus", []), ("l'avant-garde", "die Avantgarde", []),
    ("le chanteur", "der Sänger", ["die Sängerin"]), ("le concert", "das Konzert", []),
    ("le roman", "der Roman", []), ("l'écrivain", "der Schriftsteller", ["die Schriftstellerin", "der Autor"]),
    ("l'exposition", "die Ausstellung", []), ("le sportif", "der Sportler", ["die Sportlerin"]),
    ("l'entraînement", "das Training", []), ("l'équipe", "die Mannschaft", ["das Team"]),
    ("la société multiculturelle", "die multikulturelle Gesellschaft", []), ("la valeur", "der Wert", []),
    ("l'identité", "die Identität", []), ("le patrimoine", "das Kulturerbe", ["das Erbe"]), ("le spectateur", "der Zuschauer", ["die Zuschauerin"]),
], tip="Wortschatz Kultur und Gesellschaft: Lerne ihn zusammen mit Beispielen aus Kunst, Musik und Sport.")
mc("Welche Künstlergruppe ist mit Claude Monet verbunden?", ["der Impressionismus", "der Surrealismus", "der Barock", "der Expressionismus"], 0,
   "Monets Bild „Impression, soleil levant“ (1872) gab der Bewegung ihren Namen.")
mc("Welche Bewegung verbindet man mit André Breton (Manifeste du surréalisme, 1924)?", ["der Surrealismus", "der Impressionismus", "der Realismus", "der Klassizismus"], 0,
   "Der Surrealismus will Traum und Unbewusstes künstlerisch ausdrücken.")
match("Ordne die Künstler ihrem Werk oder ihrer Kunstform zu.", [["Claude Monet", "Seerosenbilder"], ["Victor Hugo", "Les Misérables"],
                                                                  ["Édith Piaf", "Chansonsängerin"], ["Auguste Rodin", "Bildhauer („Der Denker“)"],
                                                                  ["Zinédine Zidane", "Fußballspieler, Weltmeister 1998"]],
      "Bedeutende Persönlichkeiten aus Kunst, Musik und Sport.")
mc("Was ist ein „chanson“?", ["ein französisches Lied", "ein Tanz", "ein Gedicht", "ein Gemälde"], 0, "Chansons erzählen oft Geschichten und haben eine lange Tradition in Frankreich.")
tf("Das Museum du Louvre in Paris zeigt unter anderem die Mona Lisa.", True, "Das Gemälde Leonardo da Vincis ist eines der bekanntesten der Welt.")
mc("Was ist die „Tour de France“?", ["ein großes Radrennen", "eine Tanzaufführung", "eine Reiseagentur", "ein Roman"], 0,
   "Das Radrennen findet seit 1903 jedes Jahr im Sommer statt.")
tf("Die Tour de France endet traditionell auf den Champs-Élysées in Paris.", True, "Sie endet seit den 1970er Jahren dort.")
TEXTA = ("Nina, 18 ans, joue du violon dans un orchestre de jeunes et suit un entraînement de natation trois fois par semaine. "
         "« Ce n'est pas toujours facile de tout concilier, admet-elle, mais le sport me donne de l'énergie et la musique me calme. » "
         "Ses parents l'encouragent, même s'ils auraient préféré qu'elle choisisse une seule activité. Pour elle, l'important "
         "n'est pas de gagner, mais de progresser.")
mc("Welche Aktivitäten übt Nina aus?", ["Geige und Schwimmen", "Klavier und Fußball", "Gesang und Tennis", "Malerei und Judo"], 0,
   "« joue du violon … entraînement de natation ».", text=TEXTA)
mc("Wie wirken Sport und Musik auf Nina?", ["Sport gibt ihr Energie, Musik beruhigt sie.", "Beides stresst sie.",
                                            "Sport beruhigt sie, Musik gibt ihr Energie.", "Beides langweilt sie."], 0,
   "« le sport me donne de l'énergie et la musique me calme ».", text=TEXTA)
tf("Ninas Eltern verbieten ihr eine der Aktivitäten.", False,
   "Sie ermutigen sie; sie hätten nur lieber, dass sie eine Aktivität wählt.", text=TEXTA)
cloze("Ergänze den subjonctif: Ses parents auraient préféré qu'elle ___ une seule activité. (choisir)", [["choisisse"]],
      "Nach préférer que steht der subjonctif; choisir → qu'elle choisisse.", "Stamm choisiss-", text=TEXTA)
mc("Welche Form ist das conditionnel passé von „préférer“ (ils)?", ["ils auraient préféré", "ils préféreraient", "ils avaient préféré", "ils ont préféré"], 0,
   "conditionnel passé = conditionnel von avoir/être + participe passé. Es drückt Wünsche aus, die nicht erfüllt wurden.", text=TEXTA)
short("Was ist für Nina wichtiger als zu gewinnen? Antworte auf Deutsch.", ["Fortschritte zu machen", "besser zu werden", "Sich zu verbessern", "Zu lernen und besser zu werden"],
      "« l'important n'est pas de gagner, mais de progresser ».", text=TEXTA)
cloze("Ergänze: Ses parents l'___ . (encourager, Präsens, Plural)", [["encouragent"]], "ils/elles encouragent; die Endung -ent ist stumm.", "-ent", text=TEXTA)
cloze("Ergänze das conditionnel passé: Si j'avais eu plus de temps, j'___ au concert. (aller)", [["serais allé", "serais allée"]],
      "Nach „si + plus-que-parfait“ folgt das conditionnel passé: aller → je serais allé(e).", "Typ III")
mc("Welche Konstruktion ist ein si-Satz vom Typ III (Irreales der Vergangenheit)?", ["Si elle avait répété, elle aurait gagné.", "Si elle répète, elle gagnera.",
                                                                                 "Si elle répétait, elle gagnerait.", "Si elle répétera, elle gagne."], 0,
   "Typ III: si + plus-que-parfait → conditionnel passé.")
cloze("Ergänze: Si elle ___ plus souvent, elle aurait gagné la compétition. (s'entraîner, plus-que-parfait)", [["s'était entraînée", "s’était entraînée"]],
      "Reflexive Verben bilden das plus-que-parfait mit être; das Partizip passt sich an: s'était entraînée.", "Typ III")
mc("Welche Tradition feiert Frankreich am 14. Juillet?", ["den Nationalfeiertag", "das Neujahr", "die Befreiung von Paris", "das Ende des Schuljahrs"], 0,
   "Am 14. Juli wird der Sturm auf die Bastille 1789 und das Föderationsfest 1790 gefeiert.")
tf("In Frankreich ist die Chandeleur (2. Februar) bekannt für Crêpes.", True, "Man isst Crêpes am Chandeleur, es ist ein Brauch mit christlichem Ursprung.")
mc("Wie nennt man eine Gesellschaft, in der Menschen verschiedener Herkunft zusammenleben?", ["une société multiculturelle", "une société monolingue", "une société isolée", "une société privée"], 0,
   "multi = viele, culturel = kulturell.")
multi("Welche Werte nennt der Lehrplan im Zusammenhang mit der Gesellschaft?", ["la démocratie", "la liberté", "la solidarité", "la dictature"], [0, 1, 2],
      "Demokratie, Freiheit und Solidarität werden dort genannt.")
fr("Übersetze: Die Musik hilft mir, mich zu entspannen.", ["La musique m'aide à me détendre.", "La musique m'aide à me relaxer."],
   "aider quelqu'un à + Infinitiv; me detendre mit reflexivem Pronomen.", "aider à")
fr("Übersetze: Ich habe das Bild gestern im Museum gesehen.", ["J'ai vu le tableau hier au musée.", "J'ai vu ce tableau hier au musée.",
                                                              "Hier, j'ai vu le tableau au musée.", "Hier, j'ai vu ce tableau au musée."],
   "voir → passé composé mit avoir: j'ai vu.", "voir")
order("Ordne die Etappen einer Bildbeschreibung.",
      ["Sur ce tableau, on voit un paysage au bord de l'eau.", "Au premier plan, il y a des barques.",
       "À l'arrière-plan, le soleil se lève.", "Cette œuvre crée une atmosphère calme."],
      "Einleitung – Vordergrund – Hintergrund – Wirkung.")
cloze("Ergänze mit lequel: Le tableau devant ___ nous nous arrêtons est de Monet. (maskulin Sg.)", [["lequel"]],
      "devant + Relativpronomen: lequel (le tableau = maskulin).", "maskulin")
cloze("Ergänze mit dont: L'artiste ___ je parle est célèbre. (parler de)", [["dont"]], "parler de qqn → dont: l'artiste dont je parle.", "de")
mc("Welche Aussage über Kunstströmungen ist richtig?", ["Der Impressionismus kam im 19. Jahrhundert auf.", "Der Surrealismus entstand im 15. Jahrhundert.",
                                                        "Der Impressionismus ist eine Musikrichtung des 21. Jahrhunderts.", "Der Expressionismus kommt aus China."], 0,
   "Impressionismus: ab ca. 1870; Surrealismus: ab 1924; Expressionismus: ab 1905 vor allem in Deutschland.")
free("Stelle in 5–6 Sätzen einen Künstler, eine Musikerin oder einen Sportler vor, den du bewunderst, und begründe deine Wahl.",
     "J'admire Zinédine Zidane parce qu'il a gagné la Coupe du monde en 1998. Il est un exemple de travail et de calme. Bien qu'il "
     "soit très célèbre, il reste modeste. À mon avis, il montre que le talent seul ne suffit pas, il faut aussi s'entraîner. "
     "C'est pourquoi je l'admire.",
     ["Person genannt und vorgestellt", "mindestens zwei Gründe", "eine Konstruktion mit Konnektor", "eigene Meinung", "verständliche Sätze"])

# ------------------------------------------------------------------ Le monde du travail (Kl. 11/12)
topic("travail")
vocab([
    ("l'orientation professionnelle", "die Berufsorientierung", ["die Berufsberatung"]), ("le métier", "der Beruf", []),
    ("le stage", "das Praktikum", []), ("l'apprentissage", "die Ausbildung", ["die Lehre"]),
    ("la candidature", "die Bewerbung", []), ("la lettre de motivation", "das Bewerbungsschreiben", ["das Motivationsschreiben", "der Motivationsbrief"]),
    ("le curriculum vitae", "der Lebenslauf", []), ("l'entretien d'embauche", "das Vorstellungsgespräch", ["das Bewerbungsgespräch"]),
    ("le chômage", "die Arbeitslosigkeit", []), ("l'emploi", "die Stelle", ["der Arbeitsplatz", "die Beschäftigung"]),
    ("le salaire", "das Gehalt", ["der Lohn"]), ("le contrat à durée indéterminée", "der unbefristete Arbeitsvertrag", ["der unbefristete Vertrag"]),
    ("le télétravail", "die Telearbeit", ["das Homeoffice", "das mobile Arbeiten"]), ("l'entreprise", "das Unternehmen", ["die Firma"]),
    ("le syndicat", "die Gewerkschaft", []), ("la grève", "der Streik", []),
    ("les conditions de travail", "die Arbeitsbedingungen", []), ("la retraite", "der Ruhestand", ["die Rente"]),
    ("le marché du travail", "der Arbeitsmarkt", []), ("l'innovation", "die Innovation", ["die Neuerung"]),
], tip="Wortschatz Arbeitswelt: Lerne Kollokationen wie „postuler à un emploi“ und „chercher un stage“.")
CV = ("Objet : candidature pour un stage de deux semaines\nMadame, Monsieur,\nActuellement élève en première, je souhaiterais "
      "découvrir le métier d'infirmière dans votre clinique. Je m'intéresse beaucoup aux sciences et je suis très motivée. "
      "Je suis à votre disposition pour un entretien et vous prie d'agréer, Madame, Monsieur, mes salutations distinguées.")
mc("Worum bewirbt sich die Absenderin?", ["um ein zweiwöchiges Praktikum", "um eine feste Stelle", "um ein Stipendium", "um einen Studienplatz"], 0,
   "« candidature pour un stage de deux semaines ».", text=CV)
mc("Welche Textsorte ist das?", ["ein formelles Bewerbungsschreiben", "eine E-Mail an Freunde", "ein Zeitungsartikel", "ein Dialog"], 0,
   "Man erkennt die Anrede „Madame, Monsieur“ und die förmliche Schlussformel.", text=CV)
tf("Die Absenderin interessiert sich für Naturwissenschaften.", True, "« Je m'intéresse beaucoup aux sciences ».", text=CV)
mc("Welche Schlussformel gehört in einen förmlichen Brief?", ["Veuillez agréer, Madame, Monsieur, mes salutations distinguées.",
                                                              "Bisous !", "À plus !", "Salut et à bientôt !"], 0,
   "Förmliche Briefe enden mit „Veuillez agréer … mes salutations distinguées“ oder „Cordialement“.")
mc("Welche Anrede ist korrekt, wenn du den Namen der Person nicht kennst?", ["Madame, Monsieur,", "Salut,", "Chère Léa,", "Hello,"], 0,
   "Förmliche Anrede ohne Namen: Madame, Monsieur.")
cloze("Ergänze mit dem conditionnel de politesse: Je ___ découvrir le métier d'infirmière. (souhaiter)", [["souhaiterais"]],
      "Das conditionnel présent drückt in formellen Briefen höflich einen Wunsch aus.", "-ais")
cloze("Ergänze: Je serais heureuse que vous ___ à ma candidature. (répondre)", [["répondiez"]],
      "Nach être heureux que steht der subjonctif; répondre → que vous répondiez.", "vous répondiez")
mc("Welche Formulierung wirkt in einem Bewerbungsgespräch angemessen?", ["Je serais ravi de rejoindre votre équipe.", "Je veux ce poste, c'est tout.",
                                                                         "Peu importe.", "Je ne sais pas ce que vous faites."], 0,
   "Höflich, motiviert, mit conditionnel.")
match("Ordne die Berufe zu.", [["un infirmier", "ein Krankenpfleger"], ["un ingénieur", "ein Ingenieur"], ["un avocat", "ein Rechtsanwalt"],
                                ["un boulanger", "ein Bäcker"], ["une institutrice", "eine Grundschullehrerin"]],
      "Viele Berufsbezeichnungen haben eine feminine Form: -ier/-ière, -eur/-euse, -teur/-trice.")
match("Ordne die Begriffe der Bedeutung zu.", [["le CDD", "befristeter Arbeitsvertrag"], ["le CDI", "unbefristeter Arbeitsvertrag"],
                                              ["le SMIC", "gesetzlicher Mindestlohn in Frankreich"], ["le Pôle emploi", "frühere Arbeitsagentur (heute France Travail)"],
                                              ["les congés payés", "bezahlter Urlaub"]],
      "Abkürzungen der französischen Arbeitswelt: CDD (contrat à durée déterminée), CDI (… indéterminée).")
mc("Wie viele Stunden beträgt die gesetzliche Wochenarbeitszeit in Frankreich?", ["35 Stunden", "48 Stunden", "40 Stunden", "30 Stunden"], 0,
   "Seit 2000 gilt die 35-Stunden-Woche; Überstunden sind erlaubt und werden besser bezahlt.")
tf("In Frankreich dürfen Arbeitnehmer streiken.", True, "Das Streikrecht ist in der Verfassung verankert.")
TEXTT = ("Depuis la crise sanitaire, le télétravail est devenu courant. Selon une étude, plus de la moitié des salariés souhaitent "
         "travailler à distance au moins un jour par semaine. Les avantages sont nombreux : moins de trajets, plus de flexibilité. "
         "Toutefois, certains employés disent se sentir isolés, et il est parfois difficile de séparer vie privée et vie professionnelle.")
mc("Welchen Vorteil nennt der Text?", ["weniger Wege und mehr Flexibilität", "höheres Gehalt", "längere Arbeitszeit", "mehr Reisen"], 0,
   "« moins de trajets, plus de flexibilité ».", text=TEXTT)
mc("Welchen Nachteil nennt der Text?", ["Manche fühlen sich isoliert.", "Das Internet ist zu langsam.", "Die Firmen verlieren Geld.", "Es gibt keine Nachteile."], 0,
   "« certains employés disent se sentir isolés ».", text=TEXTT)
tf("Laut Text will nur eine kleine Minderheit der Beschäftigten im Homeoffice arbeiten.", False,
   "« plus de la moitié des salariés » = mehr als die Hälfte.", text=TEXTT)
short("Was bedeutet „toutefois“? Antworte auf Deutsch.", ["jedoch", "allerdings", "dennoch", "trotzdem"], "toutefois ist ein Konnektor des Gegensatzes.", text=TEXTT)
cloze("Ergänze mit dem Relativpronomen: Voilà le métier ___ je rêve. (rêver de)", [["dont"]], "rêver de qqch → dont: le métier dont je rêve.", "rêver de")
cloze("Ergänze das futur simple: Dans dix ans, nous ___ tous plus à distance. (travailler)", [["travaillerons"]],
      "futur simple = Infinitiv + Endungen: nous travaillerons.", "-erons")
cloze("Ergänze: Si tu postules maintenant, tu ___ peut-être le poste. (obtenir, futur simple)", [["obtiendras"]],
      "Typ I: si + Präsens → futur simple. obtenir → tu obtiendras.", "wie tenir")
mc("Welcher Satz ist ein Typ-II-Satz?", ["Si j'avais plus d'expérience, je postulerais.", "Si j'ai plus d'expérience, je postulerai.",
                                          "Si j'avais eu plus d'expérience, j'aurais postulé.", "Si j'aurais plus d'expérience, je postulerais."], 0,
   "Typ II: si + imparfait → conditionnel présent.")
fr("Bilde das gérondif von „travailler“ (en …).", ["en travaillant"], "Stamm travaill- + -ant.", "nous travaillons", strict=True)
cloze("Ergänze das gérondif: Il apprend beaucoup ___ . (travailler dans une équipe: en …)", [["en travaillant"]], "Das gérondif zeigt die Art und Weise: Er lernt viel, indem er arbeitet.",
      "en + -ant")
fr("Übersetze: Ich möchte nach dem Abitur ein Studium beginnen.", ["Je voudrais commencer des études après le bac.", "Je voudrais commencer des études après le baccalauréat.",
                                                                  "Je voudrais faire des études après le bac.", "J'aimerais faire des études après le bac.",
                                                                  "J'aimerais commencer des études après le bac."],
   "bac = baccalauréat; des études (Plural). conditionnel für Wünsche.", "études")
fr("Übersetze: Er hat sich um ein Praktikum beworben.", ["Il a postulé à un stage.", "Il a posé sa candidature pour un stage.", "Il a postulé pour un stage."],
   "postuler à/pour = sich bewerben; faire acte de candidature.", "postuler")
mc("Welche Aussage über die berufliche Zukunft ist ein Argument für lebenslanges Lernen?", ["Berufe verändern sich durch neue Techniken.",
                                                                                         "Man lernt nur bis zum 20. Lebensjahr.",
                                                                                         "Technik hat keinen Einfluss.", "Berufe bleiben immer gleich."], 0,
   "Digitalisierung und künstliche Intelligenz verändern Berufsbilder.")
free("Beschreibe in 6–8 Sätzen deinen Wunschberuf und erkläre, warum er zu dir passt.",
     "Plus tard, j'aimerais devenir médecin. Je m'intéresse beaucoup à la biologie et j'aime aider les autres. Pour réaliser mon rêve, "
     "il faut que je fasse de longues études. Bien que ce soit difficile, je suis motivé. En faisant un stage à l'hôpital, "
     "je pourrai mieux voir si ce métier me convient. En conclusion, c'est un métier exigeant, mais passionnant.",
     ["Berufswunsch genannt", "Begründung", "subjonctif oder gérondif", "Konnektoren", "verständliche Sätze"])

# ------------------------------------------------------------------ Les médias (Kl. 11/12)
topic("medias_num")
vocab([
    ("les médias", "die Medien", []), ("la presse", "die Presse", []), ("le journaliste", "der Journalist", ["die Journalistin"]),
    ("la chaîne de télévision", "der Fernsehsender", ["der Sender"]), ("l'article", "der Artikel", []),
    ("la désinformation", "die Desinformation", ["die Falschinformation"]), ("l'objectivité", "die Objektivität", []),
    ("l'indépendance", "die Unabhängigkeit", []), ("la liberté de la presse", "die Pressefreiheit", []),
    ("la publicité", "die Werbung", []), ("les données personnelles", "die persönlichen Daten", ["die personenbezogenen Daten"]),
    ("la protection des données", "der Datenschutz", []), ("l'algorithme", "der Algorithmus", []),
    ("l'intelligence artificielle", "die künstliche Intelligenz", ["die KI"]), ("le réseau social", "das soziale Netzwerk", []),
    ("l'abonné", "der Abonnent", ["die Abonnentin"]), ("le droit à l'image", "das Recht am eigenen Bild", []),
    ("le harcèlement en ligne", "das Cybermobbing", ["die Belästigung im Internet", "das Mobbing im Internet"]),
    ("la source", "die Quelle", []), ("vérifier", "überprüfen", ["prüfen", "kontrollieren"]),
], tip="Wortschatz Medien: Viele Fachbegriffe ähneln dem Englischen, achte auf Genus und Schreibung.")
MED = ("Selon un sondage, les jeunes de 15 à 24 ans passent plus de trois heures par jour sur les réseaux sociaux. Beaucoup s'informent "
       "surtout par de courtes vidéos. Les experts mettent en garde : les algorithmes montrent souvent les contenus qui ressemblent à "
       "ce que l'on a déjà vu, ce qui peut enfermer les utilisateurs dans une « bulle ». Il est donc important que chacun compare "
       "plusieurs sources avant de croire une information.")
mc("Wie viel Zeit verbringen die Jugendlichen laut Umfrage täglich in sozialen Netzwerken?", ["mehr als drei Stunden", "weniger als eine Stunde", "genau eine Stunde", "den ganzen Tag"], 0,
   "« plus de trois heures par jour ».", text=MED)
mc("Woher beziehen viele junge Leute Informationen?", ["aus kurzen Videos", "aus Büchern", "aus dem Radio", "aus Lexika"], 0, "« s'informent surtout par de courtes vidéos ».", text=MED)
mc("Welche Gefahr nennen die Fachleute?", ["Algorithmen können Nutzer in einer „Blase“ einschließen.", "Algorithmen löschen alle Videos.",
                                           "Es gibt keine Gefahren.", "Netzwerke sind verboten."], 0,
   "« enfermer les utilisateurs dans une bulle ».", text=MED)
tf("Der Text empfiehlt, mehrere Quellen zu vergleichen.", True, "« il est important que chacun compare plusieurs sources ».", text=MED)
cloze("Ergänze den subjonctif: Il est important que chacun ___ plusieurs sources. (comparer)", [["compare"]],
      "il est important que + subjonctif; bei -er-Verben ist que il compare identisch mit dem Indikativ.", "subjonctif", text=MED)
cloze("Ergänze die Präposition: Les experts mettent ___ garde les utilisateurs. (warnen: mettre … garde)", [["en"]], "mettre en garde = warnen.", "feste Wendung", text=MED)
short("Was bedeutet „enfermer“? Antworte auf Deutsch.", ["einschließen", "einsperren", "gefangen halten"], "enfermer = einsperren, einschließen.", text=MED)
mc("Was bedeutet „Les médias doivent respecter la vie privée.“?", ["Medien müssen die Privatsphäre respektieren.", "Medien dürfen alles veröffentlichen.",
                                                                    "Medien sind privat.", "Medien gehören dem Staat."], 0,
   "la vie privée = Privatsphäre.")
multi("Welche Aussagen gehören zur Verantwortung der Medien?", ["Fakten prüfen", "Quellen nennen", "Persönlichkeitsrechte achten", "Gerüchte erfinden"], [0, 1, 2],
      "Seriöse Medien arbeiten mit überprüften Fakten und achten Persönlichkeitsrechte.")
match("Ordne die Medienarten zu.", [["la presse écrite", "Zeitungen und Zeitschriften"], ["la radio", "Hörfunk"], ["la télévision", "Fernsehen"],
                                    ["le podcast", "digitale Audiosendung"], ["le blog", "Online-Tagebuch"]],
      "Bekannte Medienarten und ihre Bedeutung.")
match("Ordne die französischen Medien zu.", [["Le Monde", "überregionale Tageszeitung"], ["France Inter", "öffentlich-rechtlicher Radiosender"],
                                            ["TV5 Monde", "internationaler frankophoner Fernsehsender"], ["Arte", "deutsch-französischer Kultursender"],
                                            ["RFI", "internationaler Radiosender"]],
      "Medien aus der französischsprachigen Welt.")
tf("Reporter ohne Grenzen (RSF) setzt sich für die Pressefreiheit ein.", True, "RSF wurde 1985 in Frankreich gegründet.")
mc("Welcher Grundsatz schützt in Frankreich die Meinungsfreiheit?", ["die Erklärung der Menschen- und Bürgerrechte von 1789", "der Code Napoléon allein",
                                                                      "das Gesetz von 1905 über die Trennung von Kirche und Staat",
                                                                      "die Verfassung von 1791 allein"], 0,
   "Artikel 11 der Erklärung von 1789 nennt die freie Mitteilung von Gedanken und Meinungen als eines der kostbarsten Rechte.")
mc("Welche Aussage über Datenschutz in der EU ist richtig?", ["Die DSGVO (RGPD) schützt persönliche Daten.", "Daten dürfen unbegrenzt gespeichert werden.",
                                                               "Es gibt keinen Datenschutz.", "Nur Frankreich hat Datenschutz."], 0,
   "RGPD = Règlement général sur la protection des données (DSGVO).")
cloze("Ergänze das Pronomen y/en: Tu as vérifié l'information ? Oui, je ___ ai vérifiée. (la)", [["l'"]], "Das direkte Objektpronomen la wird vor Vokal zu l'; das Partizip passt sich an: vérifiée.", "Objektpronomen")
cloze("Ergänze das Passiv: Cet article ___ par un journaliste. (écrire, Präsens Passiv)", [["est écrit"]], "Passiv Präsens: est + écrit (Partizip von écrire).", "être + écrit")
cloze("Ergänze das Passiv im Plural: Ces vidéos ___ par des millions de personnes. (regarder, Präsens Passiv)", [["sont regardées"]],
      "Passiv: être + participe passé; das Partizip richtet sich nach videos (feminin Plural): regardées.", "feminin Plural")
mc("Welcher Satz verwendet das participe présent richtig?", ["Les jeunes, utilisant les réseaux, s'informent vite.", "Les jeunes utilisants les réseaux s'informent vite.",
                                                             "Les jeunes utilisé les réseaux s'informent vite.", "Les jeunes en utilisé les réseaux s'informent vite."], 0,
   "Das participe présent ist unveränderlich (utilisant) und ersetzt oft einen Relativsatz.")
mc("Welche Struktur ersetzt „Comme il utilise les réseaux, …“?", ["Utilisant les réseaux, …", "Utilisé les réseaux, …", "Pour utiliser les réseaux, …", "Après utiliser les réseaux, …"], 0,
   "Das participe présent kann einen Grund oder eine Gleichzeitigkeit ausdrücken.")
fr("Bilde das participe présent von „savoir“.", ["sachant"], "savoir ist unregelmäßig: sachant (nicht savant).", "unregelmäßig", strict=True)
fr("Bilde das participe présent von „avoir“.", ["ayant"], "avoir → ayant; être → étant; savoir → sachant.", "unregelmäßig", strict=True)
fr("Übersetze: Man sollte Informationen überprüfen, bevor man sie teilt.", ["Il faut vérifier les informations avant de les partager.",
                                                                          "On devrait vérifier les informations avant de les partager.",
                                                                          "Il faudrait vérifier les informations avant de les partager."],
   "avant de + Infinitiv; das Pronomen les steht vor dem Infinitiv.", "avant de + Infinitiv")
fr("Übersetze: Die Werbung beeinflusst unsere Kaufentscheidungen.", ["La publicité influence nos décisions d'achat.", "La publicité influence nos choix d'achat."],
   "influencer qqch / influer sur qqch; décision d'achat = Kaufentscheidung.", "influencer")
mc("Wie nennt man Informationen, die absichtlich falsch verbreitet werden?", ["la désinformation", "l'information", "la formation", "la communication"], 0,
   "Désinformation = gezielt falsche Informationen. Misinformation (mésinformation) kann auch unabsichtlich sein.")
mc("Welche Frage hilft zu prüfen, ob eine Quelle seriös ist?", ["Qui a publié cette information et quand ?", "Combien de personnes l'ont aimée ?",
                                                                 "Est-ce que la photo est jolie ?", "Combien de mots contient-elle ?"], 0,
   "Herausgeber, Datum und weitere Quellen sind Prüfkriterien.")
free("Soziale Netzwerke: Chancen oder Risiken? Nimm in 6–8 Sätzen Stellung.",
     "Les réseaux sociaux offrent beaucoup de chances : on reste en contact avec ses amis et on découvre de nouvelles idées. "
     "Cependant, les algorithmes peuvent enfermer les utilisateurs dans une bulle, et le harcèlement en ligne est un vrai problème. "
     "À mon avis, il faut que les jeunes apprennent à vérifier les sources. Bien que les réseaux soient pratiques, ils ne doivent pas "
     "remplacer le contact réel. En conclusion, les risques sont réels, mais on peut les réduire avec de l'éducation aux médias.",
     ["Position", "Pro und Contra", "Konnektoren und subjonctif", "eigene Meinung", "Schluss"])

# ------------------------------------------------------------------ Les enjeux de la mondialisation (Kl. 11/12)
topic("mondialisation")
vocab([
    ("la mondialisation", "die Globalisierung", []), ("le changement climatique", "der Klimawandel", []),
    ("le réchauffement climatique", "die Erderwärmung", ["die globale Erwärmung"]), ("le développement durable", "die nachhaltige Entwicklung", ["die Nachhaltigkeit"]),
    ("les énergies renouvelables", "die erneuerbaren Energien", []), ("les gaz à effet de serre", "die Treibhausgase", []),
    ("la biodiversité", "die Artenvielfalt", ["die Biodiversität"]), ("la déforestation", "die Abholzung", ["die Entwaldung"]),
    ("la montée du niveau de la mer", "der Anstieg des Meeresspiegels", []), ("la sécheresse", "die Dürre", ["die Trockenheit"]),
    ("la consommation", "der Konsum", ["der Verbrauch"]), ("le commerce équitable", "der faire Handel", ["der Fairtrade-Handel"]),
    ("la délocalisation", "die Verlagerung ins Ausland", ["die Auslagerung"]), ("l'empreinte carbone", "der CO2-Fußabdruck", ["der ökologische Fußabdruck"]),
    ("le recyclage", "das Recycling", ["die Wiederverwertung"]), ("l'organisation non gouvernementale", "die Nichtregierungsorganisation", ["die NGO"]),
    ("la pollution", "die Verschmutzung", ["die Umweltverschmutzung"]), ("l'accord de Paris", "das Pariser Abkommen", ["das Klimaabkommen von Paris"]),
    ("la transition écologique", "die ökologische Wende", ["der ökologische Wandel"]), ("la sensibilisation", "die Sensibilisierung", ["die Aufklärung"]),
], tip="Wortschatz Umwelt: Lerne die Wörter in Gruppen zu Ursachen, Folgen und Lösungen.")
CLIM = ("Le changement climatique se manifeste par des étés plus chauds, des tempêtes plus fréquentes et la fonte des glaciers. "
        "En 2015, 195 pays ont adopté l'accord de Paris afin de limiter le réchauffement à bien moins de deux degrés. "
        "Pour y arriver, il faut que les pays réduisent leurs émissions de gaz à effet de serre. Les scientifiques affirment "
        "que chacun peut contribuer, par exemple en évitant l'avion pour de courts trajets.")
mc("Was ist das Ziel des Pariser Abkommens?", ["die Erderwärmung begrenzen", "den Handel erhöhen", "Atomwaffen verbieten", "Flughäfen bauen"], 0,
   "« limiter le réchauffement à bien moins de deux degrés ».", text=CLIM)
mc("Welche Folge des Klimawandels wird genannt?", ["das Abschmelzen der Gletscher", "kältere Sommer", "weniger Stürme", "mehr Schnee im Sommer"], 0,
   "« la fonte des glaciers ».", text=CLIM)
tf("Laut Text können auch einzelne Personen etwas beitragen.", True, "« chacun peut contribuer ».", text=CLIM)
cloze("Ergänze den subjonctif: Il faut que les pays ___ leurs émissions. (réduire)", [["réduisent"]], "réduire → que ils réduisent.", "subjonctif von réduire", text=CLIM)
cloze("Ergänze das gérondif: On peut contribuer ___ l'avion pour de courts trajets. (éviter: en …)", [["en évitant"]], "Das gérondif drückt die Art und Weise aus.", "en + -ant", text=CLIM)
short("Was bedeutet „afin de“? Antworte auf Deutsch.", ["um zu", "damit", "um … zu"], "afin de + Infinitiv = um … zu.", text=CLIM)
mc("Welche Ausdrucksweise passt zu einem Ziel? „... il faut des mesures concrètes.“", ["Pour que le climat reste stable,", "Bien que le climat reste stable,", "Parce que le climat reste stable,", "Dès que le climat reste stable,"], 0,
   "pour que + subjonctif drückt einen Zweck aus.")
cloze("Ergänze den subjonctif: Nous recyclons afin que la planète ___ propre. (rester)", [["reste"]], "afin que + subjonctif; rester → qu'elle reste.", "afin que + subjonctif")
mc("Welcher Satz ist richtig?", ["Bien que les énergies renouvelables soient chères, elles se développent.", "Bien que les énergies renouvelables sont chères, elles se développent.",
                                 "Bien que les énergies renouvelables seront chères, elles se développent.", "Bien que les énergies renouvelables étaient chères, elles se développent."], 0,
   "bien que + subjonctif présent: soient.")
match("Ordne Ursache und Folge zu.", [["la déforestation", "Verlust der Artenvielfalt"], ["les gaz à effet de serre", "Erderwärmung"],
                                      ["la pollution de l'eau", "Gefährdung der Gesundheit"], ["la surconsommation", "mehr Abfall"],
                                      ["la sécheresse", "Ernteausfälle"]],
      "Viele Umweltprobleme hängen zusammen.")
match("Ordne die Maßnahmen zu.", [["recycler", "Abfall wiederverwerten"], ["économiser l'énergie", "weniger Strom verbrauchen"],
                                 ["prendre le train", "umweltfreundlich reisen"], ["acheter local", "regionale Produkte kaufen"],
                                 ["planter des arbres", "CO2 binden"]],
      "Kleine Maßnahmen im Alltag.")
tf("Frankreich erzeugt einen großen Teil seines Stroms mit Kernenergie.", True,
   "Richtig, rund 60–70 Prozent. Die Rolle der Atomkraft wird in der Gesellschaft kontrovers diskutiert.")
tf("Der Klimagipfel von 2015, der das Abkommen von Paris beschloss, fand in Paris statt.", True, "Es war die COP21 im Dezember 2015.")
mc("Was ist „le commerce équitable“?", ["ein Handel mit fairen Preisen für Erzeuger", "ein Handel nur mit Luxusgütern", "ein Schwarzmarkt", "ein Handel ohne Regeln"], 0,
   "Fairer Handel will Erzeugern faire Preise und bessere Bedingungen garantieren.")
mc("Welche Gruppe von Ländern ist besonders vom Anstieg des Meeresspiegels bedroht?", ["kleine Inselstaaten", "Binnenländer in den Alpen", "Wüstenstädte", "Polarstationen"], 0,
   "Inselstaaten im Pazifik und im Indischen Ozean sind stark gefährdet.")
mc("Wofür steht „le développement durable“?", ["wirtschaftliche, soziale und ökologische Ziele gleichzeitig", "schnelles Wachstum um jeden Preis",
                                               "nur Umweltschutz ohne Wirtschaft", "reiner Konsum"], 0,
   "Nachhaltigkeit verbindet Wirtschaft, Soziales und Umwelt.")
mc("Welche Aussage über die Globalisierung ist richtig?", ["Sie verbindet Länder wirtschaftlich und kulturell.", "Sie betrifft nur Banken.",
                                                           "Sie verbietet den Handel.", "Sie endet an den Grenzen Europas."], 0,
   "Globalisierung = weltweite Verflechtung von Handel, Kommunikation, Kultur.")
cloze("Ergänze mit dem Relativpronomen dont: C'est un problème ___ on parle beaucoup. (parler de)", [["dont"]], "parler de qqch → dont.", "de")
cloze("Ergänze mit lequel/laquelle: La région dans ___ il habite souffre de sécheresse. (feminin Sg.)", [["laquelle"]], "dans + laquelle bei feminin Singular.", "région = feminin")
fr("Übersetze: Ich habe weniger Fleisch gegessen, damit ich die Umwelt schütze.", ["J'ai mangé moins de viande pour que je protège l'environnement.",
                                                                              "J'ai mangé moins de viande afin de protéger l'environnement.",
                                                                              "J'ai mangé moins de viande pour protéger l'environnement.",
                                                                              "J'ai mangé moins de viande afin que je protège l'environnement."],
   "Bei gleichem Subjekt steht pour/afin de + Infinitiv; bei verschiedenen Subjekten pour que + subjonctif.", "pour + Infinitiv")
fr("Übersetze: Die Abholzung ist eine große Gefahr für die Artenvielfalt.", ["La déforestation est un grand danger pour la biodiversité.",
                                                                           "La déforestation est une grande menace pour la biodiversité.",
                                                                           "La déforestation est un danger important pour la biodiversité."],
   "danger ist maskulin: un grand danger; menace ist feminin: une grande menace.", "Genus")
order("Ordne die Sätze zu einer Argumentation.", ["Le climat change à cause des activités humaines.", "Les conséquences sont déjà visibles dans le monde entier.",
                                                   "C'est pourquoi il faut agir rapidement.", "Chacun peut contribuer à protéger la planète."],
      "Ursache – Folgen – Handlungsbedarf – Appell.")
mc("Welche Zeitform steht in „Si nous n'agissons pas, la situation empirera.“?", ["futur simple", "imparfait", "conditionnel", "passé composé"], 0,
   "si + Präsens → futur simple (Typ I): empirera.")
cloze("Ergänze das conditionnel: Si tous les pays coopéraient, la situation ___ meilleure. (être)", [["serait"]], "Typ II: si + imparfait → conditionnel présent.", "Typ II")
free("Was sollte deine Schule für den Umweltschutz tun? Formuliere in 6–8 Sätzen mindestens drei konkrete Vorschläge.",
     "À mon avis, notre école devrait faire plus pour l'environnement. D'abord, il faut que nous recyclions mieux nos déchets. "
     "Ensuite, on pourrait installer des panneaux solaires sur le toit. De plus, afin de réduire la consommation d'énergie, on pourrait éteindre les lumières dans les salles vides. "
     "Bien que cela coûte de l'argent, ces mesures aideraient aussi à économiser à long terme.",
     ["drei konkrete Vorschläge", "Konnektoren", "ein subjonctif oder conditionnel", "Begründung", "verständliche Sätze"])

# @@NEU@@


def main(out):
    for t in T:
        if t["format"] == "match":
            assert len({p[1] for p in t["pairs"]}) == len(t["pairs"]), t["id"]
        if t["format"] == "mc":
            assert len(set(t["options"])) == len(t["options"]), t["id"]
    ids = [t["id"] for t in T]
    assert len(set(ids)) == len(ids), [i for i in ids if ids.count(i) > 1]
    qs = [json.dumps({k: v for k, v in t.items() if k not in ("id", "explain", "hint")}, sort_keys=True) for t in T]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    pack = {"subject": "franzoesisch", "version": 1, "title": "Französisch Klasse 6 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Französisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Klassenstufen 7/8, 9, 10 und Qualifikationsphase 11/12; Wiederholung aus Klasse 6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
