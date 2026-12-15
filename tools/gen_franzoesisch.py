"""Erzeugt mathewelt/backend/mathewelt/packs/franzoesisch.json (Französisch, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_franzoesisch.py mathewelt/backend/mathewelt/packs/franzoesisch.json

Grundlage ist der Lehrplan Französisch Gymnasium Thüringen (Erprobungsfassung, Stand 07.09.2026). Französisch wird
dort als erste Fremdsprache im deutsch-französisch bilingualen Zug ab Klasse 5 und als zweite Fremdsprache ab
Klasse 6 unterrichtet. Dieses Paket folgt der zweiten Fremdsprache (Kapitel 3): Themenfelder (3.5.1: Persönliches,
Alltag, Schule, Wohn- und Lebensraum, Natur und Umwelt, Lebensweise, Frankreich und Frankophonie) und die Tabelle
„Sprachliche Mittel, Klassenstufe 7/8“ (passé composé, futur proche, Possessivbegleiter, Komparativ und Superlativ,
Objekt- und Relativpronomen). Zwei Themen wiederholen Klasse 6 (Artikel, Plural, Zahlen, Präsens, ne … pas,
est-ce que). Alle Sätze sind für Lernorbit selbst geschrieben.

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
    pack = {"subject": "franzoesisch", "version": 1, "title": "Französisch Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Französisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Wiederholung aus Klasse 6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
