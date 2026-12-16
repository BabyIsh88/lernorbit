"""Erzeugt mathewelt/backend/mathewelt/packs/russisch.json (Russisch, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_russisch.py mathewelt/backend/mathewelt/packs/russisch.json

Grundlage ist der Lehrplan Russisch Gymnasium Thüringen (Erprobungsfassung 2026), Russisch als zweite Fremdsprache
ab Klasse 6. Themen: Themenfelder (Persönliches, Alltag, Schule, Wohn- und Lebensraum, Lebensweise) und die Tabellen
„Sprachliche Mittel“ für Klasse 6 und 7/8 (Personalpronomen, у меня есть / нет + Genitiv, Possessivstrukturen,
Präsens, Imperativ, Präpositionen в/на, Akkusativ, Präteritum, zusammengesetztes Futur, Aspekte, Nebensätze mit
что/потому что). Zwei Themen wiederholen Klasse 6 (kyrillische Schrift, Begrüßen und Vorstellen). Alle Sätze sind für
Lernorbit selbst geschrieben.

Russische Antworten nutzen exact=True (keine Tippfehler-Toleranz). variants() ergänzt dabei:
- е statt ё (ё wird in Texten oft ohne Punkte geschrieben),
- den ersten Buchstaben groß und klein (Satzanfang zählt nicht),
- Antworten ohne ? ! am Ende und ohne Kommas.
Betonungszeichen werden nie verlangt. Antworten auf Deutsch sind tolerant (Tippfehler erlaubt).
"""
import json
import sys
import unicodedata

T = []
cur = {"topic": None, "n": 0}
P = "rus"


def variants(answers):
    out = []

    def push(x):
        x = x.strip()
        if x and x not in out:
            out.append(x)

    for a in answers:
        a = unicodedata.normalize("NFC", a)
        forms = [a, a.rstrip("?!.").strip()]
        forms += [f.replace(",", "") for f in forms]
        forms += [f.replace("ё", "е").replace("Ё", "Е") for f in forms]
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
    t = {"id": f"{P}-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


def ru(q, answers, explain, hint="", text=None):
    """Russische Antwort in kyrillischer Schrift: Schreibweise zählt."""
    add("short", q, explain, hint, text, answers=variants(answers), exact=True)


def cloze(q, gaps, explain, hint="", text=None, exact=True):
    if exact:
        add("cloze", q, explain, hint, text, gaps=[variants(g) for g in gaps], exact=True)
    else:
        add("cloze", q, explain, hint, text, gaps=gaps)


def match(q, pairs, explain, hint=""):
    assert len({p[1] for p in pairs}) == len(pairs), q
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"{P}-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


def vocab(words, label, tip=""):
    """Vokabelliste [(russisch | [russisch, Alternativen], deutsch, [deutsche Alternativen])]: abwechselnd
    Deutsch→Russisch und Russisch→Deutsch, dazu Zuordnungen in Fünfergruppen."""
    for i, (r, d, alt) in enumerate(words):
        rs = r if isinstance(r, list) else [r]
        if i % 2 == 0:
            ru(f"Wie heißt „{d}“ auf Russisch? Schreib in kyrillischen Buchstaben.", rs,
               f"„{d}“ heißt auf Russisch „{rs[0]}“.", tip or "Betonungszeichen musst du nicht schreiben.")
        else:
            short(f"Was bedeutet „{rs[0]}“ auf Deutsch?", [d] + alt, f"„{rs[0]}“ bedeutet „{d}“.")
    for k in range(0, len(words) - 2, 5):
        grp = words[k:k + 5]
        if len(grp) >= 3:
            match(f"{label}, Teil {k // 5 + 1}: Ordne die russischen Wörter ihrer deutschen Bedeutung zu.",
                  [[(r[0] if isinstance(r, list) else r), d] for r, d, _ in grp],
                  "Lerne neue Wörter am besten laut: Lesen, Sprechen und Schreiben zusammen hilft beim Merken.")


W6 = "Wiederholung aus Klasse 6 (erstes Lernjahr). Der Lehrplan baut in Klasse 7/8 darauf auf."
TOPICS = [
    {"id": "alphabet", "name": "Kyrillische Schrift und Lesen", "grade": "6", "note": W6},
    {"id": "begruessung", "name": "Begrüßen, Vorstellen und Höflichkeit", "grade": "6", "note": W6},
    {"id": "familie", "name": "Familie, Genus und Possessivpronomen", "grade": "7/8"},
    {"id": "schule", "name": "Schule, Unterricht und Plural", "grade": "7/8"},
    {"id": "verben", "name": "Verben im Präsens: e- und i-Konjugation", "grade": "7/8"},
    {"id": "freizeit", "name": "Freizeit, Hobbys und Meinungen", "grade": "7/8"},
    {"id": "essen", "name": "Essen, Trinken und Akkusativ", "grade": "7/8"},
    {"id": "stadt", "name": "Stadt, Wohnort und Präpositiv", "grade": "7/8"},
    {"id": "zahlen", "name": "Zahlen, Alter, Uhrzeit und Wochentage", "grade": "7/8"},
    {"id": "zeiten", "name": "Vergangenheit und Zukunft", "grade": "7/8"},
]

# ------------------------------------------------------------------ Kyrillische Schrift (6)
topic("alphabet")
SOUNDS = [
    ("В", "w (wie in „Wasser“)"), ("Н", "n (wie in „Nase“)"), ("Р", "gerolltes r"), ("С", "stimmloses s (wie in „Bus“)"),
    ("У", "u (wie in „Uhr“)"), ("Х", "ch (wie in „Bach“)"), ("Ж", "stimmhaftes sch (wie in „Garage“)"),
    ("З", "stimmhaftes s (wie in „Sonne“)"), ("Ц", "z (wie in „Zeit“)"), ("Ч", "tsch (wie in „Matsch“)"),
    ("Ш", "sch (wie in „Schule“)"), ("Щ", "langes, weiches sch (schtsch)"), ("Й", "kurzes j (wie in „Mai“)"),
    ("Я", "ja"), ("Ю", "ju"), ("Ё", "jo"), ("Э", "e (wie in „Ende“)"), ("Ы", "dumpfes i (Zunge weit hinten)"),
]
for i, (b, s) in enumerate(SOUNDS):
    others = [SOUNDS[(i + k) % len(SOUNDS)][1] for k in (3, 7, 11)]
    mc(f"Wie spricht man den kyrillischen Buchstaben „{b}“ aus?", [s] + others, 0,
       f"„{b}“ ({b.lower()}) spricht man als {s}.",
       "Vorsicht: Manche Buchstaben sehen aus wie lateinische, klingen aber anders." if b in "ВНРСУХ" else "")
for s, b, opts in [("sch (wie in „Schule“)", "Ш", ["Ш", "Щ", "Ж", "Ч"]), ("tsch", "Ч", ["Ч", "Ц", "Ш", "Х"]),
                   ("z (wie in „Zeit“)", "Ц", ["Ц", "З", "С", "Ч"]), ("w", "В", ["В", "Б", "У", "Ф"]),
                   ("ja", "Я", ["Я", "Ю", "Ё", "Й"]), ("ch (wie in „Bach“)", "Х", ["Х", "К", "Ч", "Ж"])]:
    mc(f"Welcher Buchstabe steht für den Laut „{s}“?", opts, 0, f"Den Laut „{s}“ schreibt man mit „{b}“.")
READ = [("такси", "Taxi", []), ("парк", "Park", []), ("театр", "Theater", []), ("музей", "Museum", []),
        ("футбол", "Fußball", ["Fussball"]), ("компьютер", "Computer", ["Rechner"]), ("телефон", "Telefon", ["Handy"]),
        ("шоколад", "Schokolade", []), ("радио", "Radio", []), ("банан", "Banane", []), ("хоккей", "Hockey", ["Eishockey"]),
        ("кафе", "Café", ["Cafe", "Kaffeehaus"]), ("лампа", "Lampe", []), ("ракета", "Rakete", []), ("автобус", "Bus", ["Autobus", "Omnibus"])]
for w, d, alt in READ:
    short(f"Lies das russische Wort laut. Welches deutsche Wort steckt darin? {w.upper()}", [d] + alt,
          f"{w.upper()} ({w}) liest man ungefähr wie das deutsche Wort „{d}“. Solche Wörter heißen Internationalismen.",
          "Lies Buchstabe für Buchstabe und sprich das Wort laut aus.")
WRITE = [("dom", "Haus", "дом"), ("kot", "Kater", "кот"), ("sup", "Suppe", "суп"), ("sok", "Saft", "сок"),
         ("mama", "Mama", "мама"), ("papa", "Papa", "папа"), ("tort", "Torte", "торт"), ("nos", "Nase", "нос")]
for lat, d, r in WRITE:
    ru(f"Schreib das russische Wort für „{d}“ in kyrillischen Buchstaben. Es klingt wie „{lat}“.", [r],
       f"„{lat}“ schreibt man kyrillisch „{r}“.", "Viele kyrillische Buchstaben wie а, о, к, м, т sehen aus wie lateinische.")
match("Ordne jedem Großbuchstaben den passenden Kleinbuchstaben zu.",
      [["Б", "б"], ["Д", "д"], ["Ж", "ж"], ["Я", "я"], ["Г", "г"]],
      "Bei den meisten kyrillischen Buchstaben sieht der Kleinbuchstabe aus wie ein kleiner Großbuchstabe. Ausnahmen sind z. B. б und д.")
match("Ordne die Buchstaben ihrem Laut zu.",
      [["Е", "je"], ["Ё", "jo"], ["Ю", "ju"], ["Я", "ja"], ["Э", "e"]],
      "Е, Ё, Ю und Я stehen am Wortanfang und nach Vokalen für j + Vokal. Э ist ein reines e.")
tf("Das russische Alphabet hat 33 Buchstaben.", True,
   "Richtig: 33 Buchstaben, davon 10 Vokalbuchstaben, 21 Konsonantenbuchstaben und zwei Zeichen ohne eigenen Laut (ъ, ь).")
tf("Das Weichheitszeichen „ь“ hat keinen eigenen Laut.", True,
   "Richtig. „ь“ macht den Konsonanten davor weich, z. B. in „тетрадь“ (Heft).")
tf("Im Russischen schreibt man Nomen wie im Deutschen groß.", False,
   "Falsch. Im Russischen schreibt man nur Satzanfänge und Namen groß: „Это школа.“ – aber „школа“ klein.")
tf("In Büchern und Zeitungen wird „ё“ oft ohne die zwei Punkte als „е“ gedruckt.", True,
   "Richtig. Man muss das Wort kennen, um zu wissen, dass es „jo“ heißt, z. B. „ещё“ oder „еще“.")
tf("Ein unbetontes „о“ spricht man fast wie „a“, z. B. in „молоко“ (malako).", True,
   "Richtig. Das nennt man Akanje. Nur das betonte о klingt wie o.")
tf("Die kyrillische Schrift ist nach dem Gelehrten Kyrill benannt.", True,
   "Richtig. Kyrill und sein Bruder Method lebten im 9. Jahrhundert. Die kyrillische Schrift wurde später nach Kyrill benannt.")
order("Bringe die Buchstaben in die Reihenfolge des Alphabets.", ["А", "Б", "В", "Г", "Д"],
      "Das russische Alphabet beginnt mit А, Б, В, Г, Д, Е, Ё, Ж, З …")
order("Bringe diese Buchstaben in die Reihenfolge des Alphabets.", ["Р", "С", "Т", "У", "Ф"],
      "… П, Р, С, Т, У, Ф, Х, Ц, Ч, Ш, Щ …")
order("Bringe die letzten Buchstaben des Alphabets in die richtige Reihenfolge.", ["Ш", "Щ", "Э", "Ю", "Я"],
      "Das Alphabet endet mit … Ш, Щ, Ъ, Ы, Ь, Э, Ю, Я.")
multi("Welche Buchstaben sehen aus wie lateinische, klingen aber anders?", ["В", "Н", "Р", "С", "К", "М"], [0, 1, 2, 3],
      "В = w, Н = n, Р = r, С = s. К und М klingen wie im Deutschen.", "Denk an „РЕСТОРАН“ (Restaurant).")
multi("Welche Buchstaben sind Vokalbuchstaben?", ["А", "Ы", "Л", "Я", "Т", "Ю"], [0, 1, 3, 5],
      "Л und Т sind Konsonanten. А, Ы, Я und Ю sind Vokalbuchstaben.")
cloze("Ergänze den fehlenden Buchstaben: шко___а (Schule)", [["л"]], "„школа“ – das л klingt wie ein dunkles l.")
cloze("Ergänze den fehlenden Buchstaben: ___ай (Tee)", [["ч"]], "„чай“ spricht man „tschai“.")
cloze("Ergänze den fehlenden Buchstaben: тетра___ь (Heft)", [["д"]], "„тетрадь“ – am Wortende klingt д wie t.")
mc("Was bewirkt das Weichheitszeichen „ь“?", ["Es macht den Konsonanten davor weich.", "Es wird wie „i“ gesprochen.",
                                              "Es zeigt eine Frage an.", "Es macht das Wort zum Plural."], 0,
   "Beispiel: „брат“ (Bruder) und „брать“ (nehmen) unterscheiden sich durch das weiche т.")
mc("Wie heißt die Stadt „МОСКВА“ auf Deutsch?", ["Moskau", "Minsk", "Murmansk", "Odessa"], 0,
   "МОСКВА spricht man „Maskwa“. Auf Deutsch heißt die Stadt Moskau.")

# ------------------------------------------------------------------ Begrüßen (6)
topic("begruessung")
vocab([("здравствуйте", "Guten Tag (förmlicher Gruß)", ["Guten Tag", "Hallo", "Grüß Gott", "Seien Sie gegrüßt"]),
       ("привет", "Hallo (unter Freunden)", ["Hallo", "Hi", "Servus"]),
       ("до свидания", "Auf Wiedersehen", []),
       ("пока", "Tschüss", ["Ciao", "bis dann"]),
       ("спасибо", "danke", ["Dankeschön", "danke schön"]),
       ("пожалуйста", "bitte", ["bitte schön", "bitteschön", "gern geschehen"]),
       ("извините", "Entschuldigen Sie", ["Entschuldigung", "Verzeihung", "Entschuldigt"]),
       ("доброе утро", "Guten Morgen", []),
       ("добрый вечер", "Guten Abend", []),
       ("спокойной ночи", "Gute Nacht", []),
       ("как дела?", "Wie geht's?", ["wie geht es", "wie geht es dir", "wie gehts"]),
       ("хорошо", "gut", ["okay"]),
       ("плохо", "schlecht", []),
       ("нормально", "ganz gut (es geht)", ["normal", "es geht", "geht so", "in Ordnung", "ganz gut"]),
       ("очень приятно", "Freut mich (sehr angenehm)", ["freut mich", "sehr angenehm", "sehr erfreut", "angenehm"]),
       ("до встречи", "Bis bald (bis zum Treffen)", ["bis bald", "bis zum nächsten Mal", "bis zum Treffen"]),
       ("кто", "wer", []),
       ("что", "was", []),
       ("где", "wo", []),
       ("откуда", "woher", [])], "Grüße und Fragewörter")
match("Ordne die Personalpronomen zu.",
      [["я", "ich"], ["ты", "du"], ["он", "er"], ["она", "sie (eine Person)"], ["мы", "wir"], ["они", "sie (mehrere)"]],
      "вы bedeutet „ihr“ oder die höfliche Anrede „Sie“.")
match("Ordne jeder Frage die passende Antwort zu.",
      [["Как тебя зовут?", "Меня зовут Бен."], ["Сколько тебе лет?", "Мне тринадцать лет."], ["Откуда ты?", "Я из Германии."],
       ["Как дела?", "Спасибо, хорошо."], ["Где ты живёшь?", "Я живу в Йене."]],
      "Diese Fragen brauchst du, wenn du jemanden kennenlernst.")
mc("Du triffst morgens deine Lehrerin. Wie begrüßt du sie?", ["Здравствуйте!", "Привет!", "Пока!", "Спокойной ночи!"], 0,
   "Erwachsene begrüßt man höflich mit „Здравствуйте!“. „Привет!“ sagt man zu Freunden.")
mc("Dein Freund geht nach Hause. Was sagst du?", ["Пока!", "Здравствуйте!", "Доброе утро!", "Спасибо!"], 0,
   "„Пока!“ ist das lockere „Tschüss“ unter Freunden.")
mc("Wie fragst du einen Freund nach seinem Namen?", ["Как тебя зовут?", "Как вас зовут?", "Сколько тебе лет?", "Откуда ты?"], 0,
   "„Как тебя зовут?“ – wörtlich: Wie ruft man dich? Mit „вас“ fragst du höflich einen Erwachsenen.")
mc("Welches Pronomen benutzt du, wenn du mit deiner Lehrerin sprichst?", ["вы", "ты", "она", "они"], 0,
   "Erwachsene, die man nicht gut kennt, spricht man mit „вы“ (Sie) an.")
mc("Welches Pronomen ersetzt „Бен“?", ["он", "она", "оно", "они"], 0, "Бен ist ein Junge: он (er).")
mc("Welches Pronomen ersetzt „Мия“?", ["она", "он", "мы", "вы"], 0, "Мия ist ein Mädchen: она (sie).")
mc("Welches Pronomen ersetzt „Мия и Бен“?", ["они", "мы", "вы", "она"], 0, "Mehrere Personen: они (sie).")
mc("Welches Pronomen ersetzt „Лея и я“?", ["мы", "они", "вы", "я"], 0, "Lea und ich = wir: мы.")
mc("Lehrerin Anna Iwanowna: Was ist „Iwanowna“?", ["der Vatersname (ihr Vater heißt Iwan)", "ihr Nachname",
                                                   "ihr Spitzname", "der Name ihrer Stadt"], 0,
   "Russen haben einen Vatersnamen (отчество). Lehrkräfte spricht man mit Vorname und Vatersname an.")
mc("Jemand sagt „Спасибо!“. Was antwortest du?", ["Пожалуйста!", "Здравствуйте!", "До свидания!", "Извините!"], 0,
   "„Пожалуйста“ heißt hier „Bitte schön / gern geschehen“.")
tf("Einen fremden Erwachsenen spricht man auf Russisch mit „ты“ an.", False,
   "Falsch. Fremde Erwachsene spricht man mit „вы“ an. „ты“ sagt man zu Freunden, Familie und Kindern.")
tf("Auf „Спасибо!“ kann man auch „Не за что!“ antworten.", True,
   "Richtig. „Не за что“ heißt „keine Ursache“.")
tf("In „что“ spricht man das „ч“ wie „sch“ aus: „schto“.", True, "Richtig. Das ist eine Ausnahme: что = „schto“.")
tf("„Здравствуйте“ kann man zu jeder Tageszeit sagen.", True,
   "Richtig. „Доброе утро“, „Добрый день“ und „Добрый вечер“ hängen dagegen von der Tageszeit ab.")
cloze("Меня ___ Лея.", [["зовут"]], "„Меня зовут …“ heißt „Ich heiße …“.", "Wörtlich: Mich ruft man …")
cloze("Я ___ Германии.", [["из"]], "„из“ + Genitiv bedeutet „aus“: Я из Германии.")
cloze("Как у ___ дела? (dir)", [["тебя"]], "„Как у тебя дела?“ = Wie geht es dir?")
cloze("Очень ___! (Freut mich!)", [["приятно"]], "„Очень приятно!“ sagt man, wenn man jemanden kennenlernt.")
cloze("___ свидания!", [["до"]], "„До свидания!“ = Auf Wiedersehen!")
ru("Sag auf Russisch: Ich heiße Mia.", ["Меня зовут Мия.", "Меня зовут Миа.", "Я Мия."],
   "„Меня зовут Мия.“", "Beginne mit „Меня …“.")
ru("Frage einen Freund auf Russisch: Wie heißt du?", ["Как тебя зовут?"], "„Как тебя зовут?“")
ru("Sag auf Russisch: Ich komme aus Deutschland.", ["Я из Германии."], "„из“ + Genitiv: Германия → Германии.")
ru("Sag auf Russisch: Ich bin zwölf Jahre alt. Schreib die Zahl als Wort.", ["Мне двенадцать лет."],
   "Das Alter sagt man mit dem Dativ: мне (mir) двенадцать лет.", "Wörtlich: Mir sind zwölf Jahre.")
order("Bringe den Dialog in die richtige Reihenfolge.",
      ["Привет, Лея!", "Привет, Бен! Как дела?", "Спасибо, хорошо. А у тебя?", "Тоже хорошо.", "Ну, пока!"],
      "Ein typisches Gespräch: Begrüßung, Frage nach dem Befinden, Antwort, Verabschiedung.")
order("Ordne die Wörter zu einer Frage: Wie heißt du?", ["Как", "тебя", "зовут?"], "Как тебя зовут?")
multi("Welche Ausdrücke sind Verabschiedungen?", ["До свидания!", "Пока!", "До встречи!", "Здравствуйте!", "Привет!"], [0, 1, 2],
      "Здравствуйте und Привет sind Begrüßungen.")
free("Stell dich auf Russisch vor: Name, Alter, Herkunft, Wohnort und wie es dir geht (4–5 Sätze).",
     "Привет! Меня зовут Бен. Мне тринадцать лет. Я из Германии. Я живу в Гере. У меня всё хорошо.",
     ["Name mit „Меня зовут“", "Alter mit „Мне … лет“", "Herkunft mit „Я из …“", "kyrillisch geschrieben"])

# ------------------------------------------------------------------ Familie (7/8)
topic("familie")
vocab([("мама", "Mama", []), ("папа", "Papa", []), (["мать", "мама"], "Mutter", []), ("отец", "Vater", ["Papa"]),
       ("брат", "Bruder", []), ("сестра", "Schwester", []), ("бабушка", "Oma (Großmutter)", ["Oma", "Großmutter"]),
       ("дедушка", "Opa (Großvater)", ["Opa", "Großvater"]), ("сын", "Sohn", []), ("дочь", "Tochter", []),
       ("семья", "Familie", []), ("родители", "Eltern", []), ("дядя", "Onkel", []), ("тётя", "Tante", []),
       ("друг", "Freund", ["ein Freund"]), ("подруга", "Freundin", ["eine Freundin"]), ("собака", "Hund", []),
       ("кошка", "Katze", []), ("муж", "Ehemann", ["Mann", "Ehemann"]), ("жена", "Ehefrau", ["Frau", "Ehefrau"])],
      "Familie")
G3 = ["maskulin", "feminin", "neutrum"]
for w, g, why in [("сестра", 1, "Wörter auf -а sind meist feminin."), ("брат", 0, "Wörter auf Konsonant sind maskulin."),
                  ("окно", 2, "Wörter auf -о sind neutrum."), ("папа", 0, "папа endet auf -а, bezeichnet aber einen Mann: maskulin."),
                  ("семья", 1, "Wörter auf -я sind meist feminin."), ("дочь", 1, "дочь endet auf -ь. Diese Wörter muss man lernen: дочь ist feminin."),
                  ("море", 2, "Wörter auf -е sind neutrum."), ("музей", 0, "Wörter auf -й sind maskulin.")]:
    mc(f"Welches Genus hat „{w}“?", G3, g, why, "Schau auf die Endung – und darauf, wen das Wort bezeichnet.")
tf("Nomen auf „-ь“ können maskulin oder feminin sein.", True,
   "Richtig: „учитель“ (Lehrer) ist maskulin, „тетрадь“ (Heft) und „дочь“ sind feminin.")
match("Ordne die Endung dem Genus zu.", [["Konsonant oder -й (брат, музей)", "maskulin"], ["-а oder -я (сестра, семья)", "feminin"],
                                          ["-о oder -е (окно, море)", "neutrum"]],
      "Die Endung im Nominativ Singular verrät meist das Genus.")
for q, g, ex in [("Это ___ мама. (meine)", "моя", "мама ist feminin: моя."), ("Это ___ брат. (mein)", "мой", "брат ist maskulin: мой."),
                 ("Это ___ родители. (meine)", "мои", "родители ist Plural: мои."), ("Это ___ сестра? (deine)", "твоя", "сестра ist feminin: твоя."),
                 ("Где ___ дедушка? (dein)", "твой", "дедушка ist maskulin (ein Mann): твой."),
                 ("Это ___ окно. (mein)", "моё", "окно ist neutrum: моё."), ("Это ___ семья. (unsere)", "наша", "семья ist feminin: наша.")]:
    cloze(q, [[g]], ex, "Das Possessivpronomen richtet sich nach dem Genus des Nomens.")
mc("Wie sagt man „Das ist ihr Bruder.“ (der Bruder von Mia)?", ["Это её брат.", "Это его брат.", "Это их брат.", "Это моя брат."], 0,
   "её = ihr (von einer Frau), его = sein, их = ihr (von mehreren).")
tf("Die Possessivpronomen „его“, „её“ und „их“ verändern sich nicht.", True,
   "Richtig: его мама, его брат, его родители – immer gleich.")
mc("Wie spricht man „его“ aus?", ["jewo", "jego", "ego", "jeko"], 0, "In der Endung -ого/-его spricht man г wie w: jewo.")
ru("Sag auf Russisch: Ich habe einen Bruder.", ["У меня есть брат."], "„у меня есть“ + Nominativ = ich habe.",
   "Wörtlich: Bei mir ist ein Bruder.")
ru("Frage auf Russisch: Hast du eine Schwester?", ["У тебя есть сестра?"], "„У тебя есть …?“ = Hast du …?")
cloze("У меня нет ___. (брат)", [["брата"]], "Nach „нет“ steht der Genitiv: брат → брата.", "Maskulin: Endung -а.")
cloze("У меня нет ___. (сестра)", [["сестры"]], "Feminin auf -а: Genitiv auf -ы: сестра → сестры.")
cloze("У меня нет ___. (собака)", [["собаки"]], "Nach к schreibt man и statt ы: собака → собаки.", "Denk an die Rechtschreibregel nach г, к, х.")
mc("Wie sagt man „Ich habe keine Katze.“?", ["У меня нет кошки.", "У меня нет кошка.", "У меня есть кошки.", "Я нет кошка."], 0,
   "„нет“ + Genitiv: кошка → кошки.")
multi("Welche Wörter bezeichnen männliche Personen?", ["папа", "дедушка", "дядя", "тётя", "дочь"], [0, 1, 2],
      "папа, дедушка und дядя enden auf -а/-я, sind aber maskulin, weil sie Männer bezeichnen.")
match("Ordne die Adjektive ihrer Bedeutung zu.", [["высокий", "groß (gewachsen)"], ["весёлый", "lustig"], ["добрый", "gutherzig"],
                                                ["умный", "klug"], ["маленький", "klein"]],
      "Adjektive richten sich nach dem Nomen: весёлый брат, весёлая сестра.")
cloze("Это моя ___ сестра. (младший)", [["младшая"]], "сестра ist feminin: младшая (jüngere).")
cloze("Мой ___ брат. (старший)", [["старший"]], "брат ist maskulin: старший (älterer).")
short("Was bedeutet „старший брат“?", ["älterer Bruder", "großer Bruder", "der ältere Bruder"], "старший = älter.")
mc("Welche Form passt? „Моя мама очень ___.“", ["добрая", "добрый", "доброе", "добрые"], 0, "мама ist feminin: добрая.")
order("Ordne die Wörter zu einem Satz: Ich habe einen älteren Bruder.", ["У", "меня", "есть", "старший", "брат."],
      "У меня есть старший брат.")
order("Ordne von der ältesten zur jüngsten Generation.", ["дедушка", "папа", "сын"],
      "Opa – Papa – Sohn.")
free("Beschreibe auf Russisch deine Familie oder eine ausgedachte Familie (4–5 Sätze).",
     "У меня есть мама, папа и брат. Мою маму зовут Анна. Мой брат старший, ему пятнадцать лет. У меня нет сестры. У нас есть собака.",
     ["„у меня есть“ / „нет“ + Genitiv", "Possessivpronomen richtig", "Namen mit „зовут“", "kyrillisch geschrieben"])

# ------------------------------------------------------------------ Schule (7/8)
topic("schule")
vocab([("школа", "Schule", []), ("класс", "Klasse", []), ("учитель", "Lehrer", []), ("учительница", "Lehrerin", []),
       ("ученик", "Schüler", []), ("ученица", "Schülerin", []), ("урок", "Unterrichtsstunde", ["Stunde", "Lektion", "Unterricht"]),
       ("ручка", "Kugelschreiber", ["Kuli", "Füller", "Stift"]), ("карандаш", "Bleistift", []), ("тетрадь", "Heft", []),
       ("книга", "Buch", []), ("учебник", "Lehrbuch", ["Schulbuch"]), ("рюкзак", "Rucksack", ["Schulranzen", "Ranzen"]),
       ("доска", "Tafel", []), ("перемена", "Pause", []), ("расписание", "Stundenplan", ["Plan"]),
       ("домашнее задание", "Hausaufgabe", ["Hausaufgaben"]), ("оценка", "Note", ["Zensur", "Schulnote"]),
       ("линейка", "Lineal", []), ("словарь", "Wörterbuch", [])], "Schule")
match("Ordne die Schulfächer zu.", [["математика", "Mathematik"], ["история", "Geschichte"], ["биология", "Biologie"],
                                    ["физкультура", "Sport"], ["музыка", "Musik"]],
      "Viele Fächer klingen ähnlich wie im Deutschen. физкультура ist die Abkürzung für „Körperkultur“.")
match("Ordne die Sprachen und Fächer zu.", [["немецкий язык", "Deutsch"], ["английский язык", "Englisch"], ["русский язык", "Russisch"],
                                            ["география", "Geografie"], ["химия", "Chemie"]],
      "язык heißt „Sprache“: немецкий язык = deutsche Sprache.")
for sg, pl, why in [("книга", "книги", "Nach г schreibt man и statt ы."), ("ручка", "ручки", "Nach к schreibt man и statt ы."),
                    ("урок", "уроки", "Nach к schreibt man и statt ы."), ("класс", "классы", "Maskulin auf Konsonant: + ы."),
                    ("тетрадь", "тетради", "Wörter auf -ь: ь → и."), ("школа", "школы", "Feminin auf -а: а → ы."),
                    ("карандаш", "карандаши", "Nach ш schreibt man и statt ы."), ("учебник", "учебники", "Nach к: и."),
                    ("парта", "парты", "Feminin auf -а: а → ы."), ("окно", "окна", "Neutrum auf -о: о → а."),
                    ("учитель", "учителя", "Ausnahme: учитель → учителя (Betonung auf der Endung)."),
                    ("словарь", "словари", "Wörter auf -ь: ь → и."), ("ученица", "ученицы", "Feminin auf -а: а → ы.")]:
    ru(f"Bilde den Plural: {sg}", [pl], f"{sg} → {pl}. {why}", "Endungen -ы/-и (maskulin, feminin), -а/-я (neutrum).")
mc("Nach welchen Buchstaben schreibt man im Plural „и“ statt „ы“?", ["г, к, х, ж, ш, ч, щ", "б, в, д, з", "а, о, у", "л, м, н, р"], 0,
   "Das ist die Rechtschreibregel der sieben Buchstaben: Nach г, к, х, ж, ш, ч, щ steht nie ы.")
tf("Nach „ш“ schreibt man nie „ы“.", True, "Richtig: карандаш → карандаши.")
tf("In Russland beginnt das Schuljahr am 1. September.", True,
   "Richtig. Der 1. September heißt „День знаний“ (Tag des Wissens).")
mc("Welche Note ist in Russland die beste?", ["5 (пять, отлично)", "1 (один)", "6 (шесть)", "3 (три)"], 0,
   "In Russland ist 5 die beste Note („отлично“), 2 bedeutet „schlecht“.")
tf("An russischen Schulen gibt es 11 Klassenstufen.", True,
   "Richtig. Die allgemeinbildende Schule geht in Russland bis zur 11. Klasse.")
match("Ordne die Sätze für den Unterricht zu.", [["Ты можешь повторить вопрос?", "Kannst du die Frage wiederholen?"],
                                                 ["Что это значит?", "Was bedeutet das?"], ["Как сказать по-русски …?", "Wie sagt man auf Russisch …?"],
                                                 ["Я не понимаю.", "Ich verstehe nicht."], ["Можно выйти?", "Darf ich hinausgehen?"]],
      "Mit diesen Sätzen kannst du im Unterricht nachfragen.")
cloze("Я ___ русский язык. (lernen)", [["изучаю", "учу"]], "„изучать“ oder „учить“ + Akkusativ: Ich lerne Russisch.")
mc("Wie fragst du nach einer Person auf einem Foto?", ["Кто это?", "Что это?", "Где это?", "Как это?"], 0,
   "Nach Personen (und Tieren) fragt man mit „кто“, nach Dingen mit „что“.")
mc("Was bedeutet „У нас сейчас урок математики.“?", ["Wir haben jetzt Mathestunde.", "Wir hatten Mathe.",
                                                     "Morgen haben wir Mathe.", "Mathe gefällt uns."], 0,
   "сейчас = jetzt; урок математики = Mathestunde.")
mc("Was ist „дневник“ in einer russischen Schule?", ["Hausaufgaben- und Notenheft", "Stundenplan", "Schultasche", "Klassenraum"], 0,
   "Im дневник stehen Hausaufgaben und Noten; die Eltern unterschreiben ihn.")
ru("Sag auf Russisch: Das ist mein Heft.", ["Это моя тетрадь."], "тетрадь ist feminin: моя тетрадь.", "Achtung Genus: тетрадь endet auf -ь.")
order("Ordne die Wörter: Wir haben heute sechs Stunden.", ["Сегодня", "у нас", "шесть", "уроков."],
      "Сегодня у нас шесть уроков. Nach шесть steht der Genitiv Plural.")
multi("Welche Dinge sind Schulsachen?", ["ручка", "тетрадь", "линейка", "собака", "суп"], [0, 1, 2], "собака = Hund, суп = Suppe.")
free("Beschreibe auf Russisch deinen Schultag oder dein Lieblingsfach (3–5 Sätze).",
     "Я учусь в седьмом классе. Мой любимый урок – биология, потому что это интересно. В рюкзаке у меня книги, тетради и ручка.",
     ["Schulwortschatz", "Begründung mit „потому что“", "kyrillisch geschrieben"])

# ------------------------------------------------------------------ Verben (7/8)
topic("verben")
PR = ["я", "ты", "он", "мы", "вы", "они"]
VERBS = {
    "читать": ["читаю", "читаешь", "читает", "читаем", "читаете", "читают"],
    "делать": ["делаю", "делаешь", "делает", "делаем", "делаете", "делают"],
    "знать": ["знаю", "знаешь", "знает", "знаем", "знаете", "знают"],
    "слушать": ["слушаю", "слушаешь", "слушает", "слушаем", "слушаете", "слушают"],
    "играть": ["играю", "играешь", "играет", "играем", "играете", "играют"],
    "работать": ["работаю", "работаешь", "работает", "работаем", "работаете", "работают"],
    "говорить": ["говорю", "говоришь", "говорит", "говорим", "говорите", "говорят"],
    "смотреть": ["смотрю", "смотришь", "смотрит", "смотрим", "смотрите", "смотрят"],
    "любить": ["люблю", "любишь", "любит", "любим", "любите", "любят"],
    "учить": ["учу", "учишь", "учит", "учим", "учите", "учат"],
    "жить": ["живу", "живёшь", "живёт", "живём", "живёте", "живут"],
    "писать": ["пишу", "пишешь", "пишет", "пишем", "пишете", "пишут"],
}
SENT = [("читать", 0, "Я ___ книгу."), ("читать", 4, "Вы ___ журнал?"), ("делать", 1, "Что ты ___?"), ("делать", 5, "Они ___ домашнее задание."),
        ("знать", 0, "Я не ___."), ("знать", 3, "Мы ___ ответ."), ("слушать", 2, "Бен ___ музыку."), ("слушать", 4, "Вы ___ радио?"),
        ("играть", 3, "Мы ___ в футбол."), ("играть", 1, "Ты ___ на гитаре?"), ("работать", 2, "Папа ___ в банке."),
        ("работать", 5, "Мои родители ___ в Эрфурте."),
        ("говорить", 0, "Я ___ по-русски."), ("говорить", 5, "Они ___ по-немецки."), ("смотреть", 1, "Ты ___ телевизор?"),
        ("смотреть", 3, "Мы ___ фильм."), ("любить", 0, "Я ___ шоколад."), ("любить", 2, "Мия ___ музыку."),
        ("учить", 0, "Я ___ слова."), ("учить", 4, "Вы ___ русский язык?"), ("жить", 1, "Где ты ___?"), ("жить", 5, "Они ___ в Москве."),
        ("писать", 0, "Я ___ письмо."), ("писать", 2, "Лея ___ сообщение.")]
for inf, k, s in SENT:
    e = "e-Konjugation" if inf in ("читать", "делать", "знать", "слушать", "играть", "работать") else \
        "i-Konjugation" if inf in ("говорить", "смотреть", "любить", "учить") else "unregelmäßig (Stammwechsel)"
    cloze(f"{s} ({inf})", [[VERBS[inf][k]]],
          f"{inf} ({e}): {PR[k]} {VERBS[inf][k]}. Formen: " + ", ".join(VERBS[inf][:3]) + " …",
          "Wer handelt? Daraus folgt die Endung.")
for inf, k in [("читать", 5), ("говорить", 2), ("смотреть", 4), ("жить", 3), ("писать", 1), ("любить", 1)]:
    ru(f"Konjugiere: {PR[k]} ({inf})", [VERBS[inf][k]], f"{PR[k]} {VERBS[inf][k]}.")
for inf in ("говорить", "читать", "смотреть", "делать"):
    mc(f"Zu welcher Konjugation gehört „{inf}“?", ["e-Konjugation", "i-Konjugation"], 0 if inf in ("читать", "делать") else 1,
       f"{inf}: " + ", ".join(VERBS[inf][:2]) + f" … – {'Endungen mit е: -ешь, -ет' if inf in ('читать', 'делать') else 'Endungen mit и: -ишь, -ит'}.",
       "Verben auf -ать gehören meist zur e-, viele Verben auf -ить zur i-Konjugation.")
match("e-Konjugation: Ordne die Endungen zu (читать).", [["я", "-ю"], ["ты", "-ешь"], ["он/она", "-ет"], ["мы", "-ем"], ["вы", "-ете"],
                                                       ["они", "-ют"]],
      "читаю, читаешь, читает, читаем, читаете, читают.")
match("i-Konjugation: Ordne die Endungen zu (говорить).", [["я", "-ю"], ["ты", "-ишь"], ["он/она", "-ит"], ["мы", "-им"], ["вы", "-ите"],
                                                          ["они", "-ят"]],
      "говорю, говоришь, говорит, говорим, говорите, говорят.")
tf("Bei „любить“ wird in der я-Form ein „л“ eingeschoben: я люблю.", True, "Richtig: люблю, aber любишь, любит …")
tf("Im Präsens endet die ты-Form immer auf „-шь“.", True, "Richtig: читаешь, говоришь, живёшь, пишешь.")
tf("Bei „писать“ ändert sich der Stamm: я пишу.", True, "Richtig: с wird zu ш: пишу, пишешь, пишет …")
tf("„учить“ hat in der я-Form die Endung „-ю“: я учю.", False,
   "Falsch. Nach ч schreibt man у: я учу, они учат.")
mc("Wie heißt „sie (mehrere) sprechen“?", ["они говорят", "они говорют", "они говорит", "они говорим"], 0, "i-Konjugation: они -ят.")
mc("Welche Form ist richtig? „Мы ___ в Йене.“", ["живём", "живим", "живут", "жить"], 0, "жить: мы живём (е statt ё geht auch).")
mc("Was bedeutet „Я не понимаю.“?", ["Ich verstehe nicht.", "Ich weiß es.", "Ich spreche nicht.", "Ich lese nicht."], 0,
   "не vor dem Verb verneint: понимать = verstehen.")
cloze("Я ___ понимаю. (nicht)", [["не"]], "Verneinung: не steht direkt vor dem Verb.")
match("Ordne die Verben ihrer Bedeutung zu.", [["читать", "lesen"], ["слушать", "hören"], ["смотреть", "schauen"], ["писать", "schreiben"],
                                              ["говорить", "sprechen"], ["жить", "wohnen"]],
      "Lerne Verben mit zwei Formen: читать – читаешь, говорить – говоришь.")
cloze("Я ___ спать. (хотеть)", [["хочу"]], "хотеть ist unregelmäßig: хочу, хочешь, хочет, хотим, хотите, хотят.")
cloze("Мы ___ гулять. (хотеть)", [["хотим"]], "хотеть: мы хотим – im Plural wie die i-Konjugation.")
ru("Konjugiere: мы (учить)", ["учим"], "учить: я учу, ты учишь, мы учим.")
mc("Welche Form ist richtig? „Ты ___ по-русски?“", ["говоришь", "говорешь", "говорит", "говорите"], 0, "i-Konjugation: ты говоришь.")
order("Ordne die Wörter: Sprichst du Russisch?", ["Ты", "говоришь", "по-русски?"], "Ты говоришь по-русски? Die Frage erkennt man an der Satzmelodie.")

# ------------------------------------------------------------------ Freizeit (7/8)
topic("freizeit")
vocab([("свободное время", "Freizeit", ["freie Zeit"]), ("хобби", "Hobby", []), ("бассейн", "Schwimmbad", ["Schwimmhalle", "Becken"]),
       ("стадион", "Stadion", []), ("фильм", "Film", []), ("гитара", "Gitarre", []), ("пианино", "Klavier", ["Piano"]),
       ("шахматы", "Schach", []), ("плавать", "schwimmen", []), ("танцевать", "tanzen", []), ("рисовать", "malen", ["zeichnen"]),
       ("гулять", "spazieren gehen", ["spazieren", "bummeln", "draußen spielen"]), ("кататься на велосипеде", "Rad fahren", ["Fahrrad fahren", "radfahren"]),
       ("фотографировать", "fotografieren", []), ("петь", "singen", []), ("компьютерные игры", "Computerspiele", ["Videospiele"]),
       ("выходные", "Wochenende", []), ("концерт", "Konzert", []), ("друзья", "Freunde", []),
       ("кататься на коньках", "Schlittschuh laufen", ["Schlittschuh fahren", "Eislaufen"])], "Freizeit")
for de, r, opts, ex in [("Ich spiele Fußball.", "Я играю в футбол.", ["Я играю в футбол.", "Я играю на футбол.", "Я играю футболе.", "Я играю в футболе."],
                         "Sport: играть в + Akkusativ."),
                        ("Ich spiele Gitarre.", "Я играю на гитаре.", ["Я играю на гитаре.", "Я играю в гитару.", "Я играю гитара.", "Я играю на гитара."],
                         "Instrument: играть на + Präpositiv."),
                        ("Wir spielen Schach.", "Мы играем в шахматы.", ["Мы играем в шахматы.", "Мы играем на шахматах.", "Мы играем шахматы.", "Мы играют в шахматы."],
                         "Spiel: играть в + Akkusativ."),
                        ("Mia spielt Klavier.", "Мия играет на пианино.", ["Мия играет на пианино.", "Мия играет в пианино.", "Мия играю на пианино.", "Мия играет пианино."],
                         "Instrument: на + Präpositiv. пианино verändert sich nicht.")]:
    mc(f"Wie sagt man „{de}“?", opts, 0, ex, "Sport und Spiele: в. Musikinstrumente: на.")
cloze("Я играю ___ теннис.", [["в"]], "Sport: играть в + Akkusativ.")
cloze("Бен играет ___ пианино.", [["на"]], "Instrument: играть на.")
cloze("Мия играет на ___. (гитара)", [["гитаре"]], "на + Präpositiv: гитара → гитаре.")
cloze("Лея играет в ___. (хоккей)", [["хоккей"]], "хоккей ist maskulin und unbelebt: Akkusativ = Nominativ.")
cloze("Мне ___ музыка. (gefällt)", [["нравится"]], "Singular: мне нравится + Nominativ.")
cloze("Мне ___ фильмы. (gefallen)", [["нравятся"]], "Plural: мне нравятся.")
tf("„Мне нравится“ bedeutet wörtlich „Mir gefällt“.", True, "Richtig. Wer etwas mag, steht im Dativ: мне, тебе, ему, ей.")
match("Ordne die Gefühle und Bewertungen zu.", [["мне интересно", "ich finde es spannend"], ["мне скучно", "mir ist langweilig"],
                                                ["мне весело", "ich habe Spaß"], ["мне холодно", "mir ist kalt"]],
      "мне + Adverb drückt ein Gefühl oder eine Bewertung aus.")
ru("Sag auf Russisch: Ich schwimme gern.", ["Я люблю плавать."], "я люблю + Infinitiv = ich mache etwas gern.")
ru("Sag auf Russisch: Ich tanze gern.", ["Я люблю танцевать."], "я люблю + Infinitiv.")
cloze("Я люблю футбол, ___ ___ это интересно. (weil)", [["потому"], ["что"]], "„потому что“ = weil.")
mc("Was bedeutet „Я думаю, что это скучно.“?", ["Ich denke, dass das langweilig ist.", "Ich finde das spannend.",
                                                 "Ich weiß nicht, ob das langweilig ist.", "Das war langweilig."], 0,
   "„Я думаю, что …“ = Ich denke, dass … – so äußerst du deine Meinung.")
mc("Was bedeutet „Мне кажется, …“?", ["Mir scheint, … / Ich glaube, …", "Ich sage, …", "Mir gefällt, …", "Ich muss, …"], 0,
   "„Мне кажется“ ist eine vorsichtige Meinungsäußerung.")
mc("Was bedeutet „Давай пойдём в кино!“?", ["Lass uns ins Kino gehen!", "Ich war im Kino.", "Geh ins Kino!", "Das Kino ist zu."], 0,
   "„Давай …“ leitet einen Vorschlag ein: Lass uns …!")
match("Ordne die Reaktionen zu.", [["Да, конечно!", "Ja, natürlich!"], ["Может быть.", "Vielleicht."], ["Нет, я не думаю.", "Nein, das glaube ich nicht."],
                                  ["Хорошая идея!", "Gute Idee!"]],
      "So stimmst du zu oder lehnst ab.")
mc("Wie fragst du: „Was machst du in deiner Freizeit?“", ["Что ты делаешь в свободное время?", "Где ты живёшь?",
                                                           "Сколько тебе лет?", "Что ты делал вчера?"], 0,
   "в свободное время = in der Freizeit.")
tf("„Хобби“ verändert seine Form nicht.", True, "Richtig. Fremdwörter auf -и/-о wie хобби, кино, пианино werden nicht dekliniert.")
order("Ordne die Wörter: Am Wochenende spiele ich Tennis.", ["В выходные", "я", "играю", "в теннис."], "В выходные я играю в теннис.")
multi("Welche Hobbys spielt man mit „играть на“?", ["гитара", "пианино", "скрипка", "футбол", "шахматы"], [0, 1, 2],
      "Instrumente (Gitarre, Klavier, Geige): на. Sport und Spiele: в.")
free("Schreibe auf Russisch über deine Hobbys: Was machst du gern und warum? (3–5 Sätze)",
     "В свободное время я играю в футбол и играю на гитаре. Я люблю рисовать. Мне нравится музыка, потому что это весело.",
     ["играть в / на richtig", "„я люблю“ oder „мне нравится“", "Begründung mit „потому что“"])

# ------------------------------------------------------------------ Essen (7/8)
topic("essen")
vocab([("хлеб", "Brot", []), ("молоко", "Milch", []), ("сок", "Saft", []), ("вода", "Wasser", []), ("чай", "Tee", []),
       ("кофе", "Kaffee", []), ("сыр", "Käse", []), ("масло", "Butter", ["Öl"]), ("яблоко", "Apfel", []), ("мясо", "Fleisch", []),
       ("рыба", "Fisch", []), ("суп", "Suppe", []), ("каша", "Brei", ["Grütze", "Getreidebrei"]), ("салат", "Salat", []),
       ("мороженое", "Eis (Speiseeis)", ["Eis", "Speiseeis", "Eiscreme"]), ("торт", "Torte", ["Kuchen"]),
       ("завтрак", "Frühstück", []), ("обед", "Mittagessen", []), ("ужин", "Abendessen", ["Abendbrot"]), ("колбаса", "Wurst", [])],
      "Essen und Trinken")
for w, a in [("вода", "воду"), ("каша", "кашу"), ("рыба", "рыбу"), ("колбаса", "колбасу"), ("пицца", "пиццу"),
             ("сок", "сок"), ("молоко", "молоко"), ("суп", "суп"), ("чай", "чай"), ("мороженое", "мороженое")]:
    fem = w.endswith("а")
    cloze(f"Я хочу ___. ({w})", [[a]],
          f"Akkusativ: {w} → {a}. " + ("Feminin auf -а: Endung -у." if fem else "Maskulin (unbelebt) und neutrum: Akkusativ = Nominativ."),
          "Feminine Wörter auf -а bekommen im Akkusativ -у.")
tf("Im Akkusativ ändern feminine Nomen ihre Endung: -а wird zu -у, -я wird zu -ю.", True, "Richtig: вода → воду, неделя → неделю.")
tf("Unbelebte maskuline Nomen (z. B. „сок“) verändern sich im Akkusativ nicht.", True, "Richtig: Я пью сок.")
mc("Welcher Satz ist richtig?", ["Я ем рыбу.", "Я ем рыба.", "Я ем рыбы.", "Я ем рыбой."], 0, "есть + Akkusativ: рыба → рыбу.")
EAT = ["ем", "ешь", "ест", "едим", "едите", "едят"]
DRINK = ["пью", "пьёшь", "пьёт", "пьём", "пьёте", "пьют"]
cloze("Что ты ___ на завтрак? (есть)", [["ешь"]], "есть (essen) ist unregelmäßig: я ем, ты ешь, он ест, мы едим, вы едите, они едят.")
cloze("Мия ___ суп. (есть)", [["ест"]], "есть: он/она ест.")
cloze("Мы ___ чай. (пить)", [["пьём"]], "пить: я пью, ты пьёшь, он пьёт, мы пьём, вы пьёте, они пьют.")
cloze("Они ___ молоко. (пить)", [["пьют"]], "пить: они пьют.")
cloze("Я ___ сок. (пить)", [["пью"]], "пить: я пью.")
match("Ordne die Sätze für Tisch und Restaurant zu.", [["Приятного аппетита!", "Guten Appetit!"], ["Счёт, пожалуйста.", "Die Rechnung, bitte."],
                                                       ["Можно меню?", "Kann ich die Speisekarte haben?"], ["Я хочу пить.", "Ich habe Durst."],
                                                       ["Я хочу есть.", "Ich habe Hunger."]],
      "Mit „Можно …?“ bittest du höflich um etwas.")
match("Ordne die russischen Gerichte zu.", [["борщ", "Suppe mit Roter Bete"], ["блины", "dünne Pfannkuchen"], ["пельмени", "gefüllte Teigtaschen"],
                                             ["сметана", "saure Sahne"], ["квас", "Getränk aus Brot"]],
      "Diese Speisen gehören zur russischen Küche.")
mc("Was isst man traditionell zur „Масленица“ (Butterwoche vor der Fastenzeit)?", ["блины", "борщ", "пельмени", "мороженое"], 0,
   "Zur Масленица backt man Pfannkuchen (блины). Sie sind rund und golden wie die Sonne.")
tf("Борщ ist eine Suppe, die durch Rote Bete rot wird.", True, "Richtig. Oft isst man ihn mit сметана (saurer Sahne).")
order("Bringe die Mahlzeiten in die Reihenfolge des Tages.", ["завтрак", "обед", "ужин"], "Frühstück – Mittagessen – Abendessen.")
order("Bringe das Gespräch im Café in die richtige Reihenfolge.",
      ["Здравствуйте! Что вы хотите?", "Я хочу чай и блины, пожалуйста.", "Пожалуйста. Приятного аппетита!", "Спасибо! Счёт, пожалуйста."],
      "Bestellen, bekommen, bezahlen.")
ru("Sag auf Russisch: Ich möchte Wasser.", ["Я хочу воду.", "Я хочу воды."], "вода → воду (Akkusativ). „воды“ (etwas Wasser) ist auch richtig.")
ru("Frage auf Russisch: Was möchtest du?", ["Что ты хочешь?"], "хотеть: я хочу, ты хочешь.")
mc("Was bedeutet „Мне нравится этот торт.“?", ["Mir schmeckt diese Torte.", "Ich backe eine Torte.", "Ich möchte keine Torte.",
                                               "Die Torte ist alt."], 0, "мне нравится = mir gefällt / mir schmeckt.")
multi("Welche Wörter sind Getränke?", ["чай", "сок", "кофе", "хлеб", "сыр"], [0, 1, 2], "хлеб = Brot, сыр = Käse.")
tf("„Кофе“ ist im Russischen maskulin, obwohl es auf -е endet.", True, "Richtig: Man sagt „чёрный кофе“. Das ist eine Ausnahme.")
mc("Welche Form passt? „Я не ем ___.“ (мясо)", ["мясо", "мяса", "мясу", "мясом"], 0,
   "мясо ist neutrum: Akkusativ = Nominativ. (In verneinten Sätzen hört man auch „мяса“, im Unterricht lernst du zuerst „мясо“.)")

# ------------------------------------------------------------------ Stadt (7/8)
topic("stadt")
vocab([("город", "Stadt", []), ("улица", "Straße", []), ("площадь", "Platz", []), ("магазин", "Geschäft", ["Laden"]),
       ("кинотеатр", "Kino", ["Kinotheater", "Lichtspielhaus"]), ("библиотека", "Bibliothek", ["Bücherei"]), ("больница", "Krankenhaus", ["Klinik"]),
       ("аптека", "Apotheke", []), ("вокзал", "Bahnhof", []), ("остановка", "Haltestelle", []), ("трамвай", "Straßenbahn", []),
       ("почта", "Post", ["Postamt"]), ("гостиница", "Hotel", []), ("рынок", "Markt", []), ("церковь", "Kirche", []),
       ("мост", "Brücke", []), ("река", "Fluss", []), ("деревня", "Dorf", []), ("здание", "Gebäude", []), ("музей", "Museum", [])],
      "Stadt")
for prep, w, a, why in [("в", "город", "городе", "maskulin: + е"), ("в", "школа", "школе", "-а → -е"), ("в", "парк", "парке", "+ е"),
                        ("в", "Москва", "Москве", "-а → -е"), ("в", "Германия", "Германии", "-ия → -ии"),
                        ("в", "библиотека", "библиотеке", "-а → -е"), ("в", "музей", "музее", "-й → -е"),
                        ("на", "улица", "улице", "-а → -е"), ("на", "площадь", "площади", "-ь (feminin) → -и"),
                        ("на", "вокзал", "вокзале", "+ е"), ("на", "почта", "почте", "-а → -е"), ("на", "стадион", "стадионе", "+ е")]:
    cloze(f"Я сейчас {prep} ___. ({w})", [[a]], f"Wo? {prep} + Präpositiv: {w} → {a} ({why}).",
          "Auf die Frage „где?“ (wo?) folgt der Präpositiv, meist mit der Endung -е.")
mc("Welche Präposition passt? „Мы ___ вокзале.“", ["на", "в", "из", "к"], 0, "Man sagt „на вокзале“, „на почте“, „на стадионе“ – das muss man lernen.")
mc("Welche Präposition passt? „Бен ___ школе.“", ["в", "на", "из", "у"], 0, "в школе = in der Schule.")
mc("Welche Frage passt zu „В школу.“?", ["Куда ты идёшь?", "Где ты?", "Откуда ты?", "Кто ты?"], 0,
   "куда? = wohin? Dann folgt в/на + Akkusativ: в школу. где? = wo? → в школе.")
tf("„Где“ fragt nach dem Ort (wo?), „куда“ nach der Richtung (wohin?).", True, "Richtig: Где ты? – В парке. Куда ты идёшь? – В парк.")
mc("Du fährst mit dem Bus in die Stadt. Welches Verb passt?", ["ехать (я еду)", "идти (я иду)", "жить (я живу)", "стоять (я стою)"], 0,
   "идти = zu Fuß gehen, ехать = fahren.")
cloze("Я ___ в школу пешком. (gehe)", [["иду"]], "идти: я иду, ты идёшь, они идут. пешком = zu Fuß.")
cloze("Мы ___ на автобусе. (fahren)", [["едем"]], "ехать: я еду, ты едешь, мы едем, они едут.")
match("Ordne die Wegbeschreibungen zu.", [["направо", "nach rechts"], ["налево", "nach links"], ["прямо", "geradeaus"],
                                          ["далеко", "weit weg"], ["близко", "in der Nähe"]],
      "Как пройти к вокзалу? – Идите прямо, потом направо.")
mc("Was bedeutet „Как пройти к вокзалу?“", ["Wie komme ich zum Bahnhof?", "Wo ist der Bahnhof?", "Wann fährt der Zug?",
                                           "Ist der Bahnhof weit?"], 0, "So fragst du nach dem Weg.")
match("Ordne die Sehenswürdigkeiten ihrer Stadt zu.", [["Красная площадь", "Moskau"], ["Эрмитаж", "Sankt Petersburg"],
                                                       ["Вартбург", "Eisenach"], ["Эрфуртский собор", "Erfurt"]],
      "Der Rote Platz liegt in Moskau, die Eremitage (ein Kunstmuseum) in Sankt Petersburg.")
tf("Die Wolga (Волга) ist der längste Fluss Europas.", True, "Richtig. Sie ist etwa 3500 km lang und fließt ins Kaspische Meer.")
tf("Der Baikalsee (Байкал) ist der tiefste See der Erde.", True, "Richtig. Er ist über 1600 m tief und liegt in Sibirien.")
mc("Wie heißt die Hauptstadt Russlands auf Russisch?", ["Москва", "Санкт-Петербург", "Казань", "Новосибирск"], 0,
   "Москва (Moskau) ist die Hauptstadt. Санкт-Петербург ist die zweitgrößte Stadt.")
cloze("Столица Тюрингии – ___.", [["Эрфурт"]], "Die Hauptstadt Thüringens ist Erfurt.")
ru("Sag auf Russisch: Ich wohne in Deutschland.", ["Я живу в Германии."], "в + Präpositiv: Германия → Германии.")
ru("Frage auf Russisch: Wo wohnst du?", ["Где ты живёшь?"], "жить: ты живёшь (auch: живешь).")
multi("Welche Orte stehen mit „на“?", ["вокзал", "почта", "стадион", "школа", "музей"], [0, 1, 2],
      "на вокзале, на почте, на стадионе – aber в школе, в музее.")
order("Ordne die Wörter: Im Zentrum gibt es ein Museum.", ["В центре", "есть", "музей."], "В центре есть музей. есть = es gibt.")
mc("Was bedeutet „В городе есть метро.“?", ["In der Stadt gibt es eine U-Bahn.", "Die Stadt ist groß.", "Ich fahre mit der U-Bahn.",
                                           "Die U-Bahn ist neu."], 0, "есть = es gibt.")
free("Beschreibe auf Russisch deinen Wohnort (3–5 Sätze): Wo wohnst du, was gibt es dort, wohin gehst du gern?",
     "Я живу в Йене. Это небольшой город в Тюрингии. В городе есть музей, парк и кинотеатр. Я люблю гулять в парке.",
     ["в/на + Präpositiv", "„есть“ für „es gibt“", "Stadtwortschatz"])

# ------------------------------------------------------------------ Zahlen (7/8)
topic("zahlen")
NUMS = [(1, "один"), (2, "два"), (3, "три"), (4, "четыре"), (5, "пять"), (6, "шесть"), (7, "семь"), (8, "восемь"), (9, "девять"),
        (10, "десять"), (11, "одиннадцать"), (12, "двенадцать"), (13, "тринадцать"), (14, "четырнадцать"), (15, "пятнадцать"),
        (16, "шестнадцать"), (17, "семнадцать"), (18, "восемнадцать"), (19, "девятнадцать"), (20, "двадцать"), (30, "тридцать"),
        (40, "сорок"), (50, "пятьдесят"), (90, "девяносто"), (100, "сто")]
for i, (n, w) in enumerate(NUMS):
    if i % 2 == 0:
        ru(f"Schreib die Zahl {n} als Wort auf Russisch.", [w], f"{n} = {w}.", "Kyrillisch schreiben; Betonungszeichen brauchst du nicht.")
    else:
        short(f"Welche Zahl ist „{w}“? Schreib sie als Ziffer.", [str(n)], f"{w} = {n}.")
mc("Wie heißt 25 auf Russisch?", ["двадцать пять", "пятьдесят два", "двенадцать пять", "двадцать пятый"], 0, "Zehner + Einer: двадцать пять.")
mc("Wie heißt 40 auf Russisch?", ["сорок", "четырнадцать", "четыредцать", "четыреста"], 0, "40 ist eine Ausnahme: сорок.")
cloze("Мне тринадцать ___.", [["лет"]], "Ab 5 (und 11–20) sagt man „лет“: мне тринадцать лет.")
cloze("Мне двадцать один ___.", [["год"]], "Nach 1 (auch 21, 31 …): год.")
cloze("Брату три ___.", [["года"]], "Nach 2, 3, 4: года.")
mc("Welche Form passt? „Сестре четыре ___.“", ["года", "лет", "год", "годы"], 0, "2, 3, 4 → года.")
tf("Man sagt „мне пять лет“.", True, "Richtig. Nach 5–20 steht „лет“.")
cloze("Сейчас пять ___.", [["часов"]], "Uhrzeit: 1 – час, 2–4 – часа, 5–20 – часов.")
cloze("Сейчас три ___.", [["часа"]], "Nach 2, 3, 4: часа.")
mc("Was fragt man mit „Который час?“", ["Wie spät ist es?", "Wie alt bist du?", "Wie viel kostet das?", "Welcher Tag ist heute?"], 0,
   "„Который час?“ oder „Сколько времени?“ = Wie spät ist es?")
mc("Wie sagt man „um zwei Uhr“?", ["в два часа", "на два часа", "два часов", "в два час"], 0, "„в“ + Uhrzeit: в два часа.")
match("Ordne die Wochentage zu (1).", [["понедельник", "Montag"], ["вторник", "Dienstag"], ["среда", "Mittwoch"], ["четверг", "Donnerstag"]],
      "вторник kommt von второй (zweiter), четверг von четыре (vier).")
match("Ordne die Wochentage zu (2).", [["пятница", "Freitag"], ["суббота", "Samstag"], ["воскресенье", "Sonntag"]],
      "пятница kommt von пять (fünf).")
order("Bringe die Wochentage in die richtige Reihenfolge.", ["понедельник", "вторник", "среда", "четверг", "пятница"],
      "Die russische Woche beginnt mit dem Montag.")
cloze("Я играю в теннис в ___. (суббота)", [["субботу"]], "„am“ + Wochentag: в + Akkusativ: суббота → субботу.")
cloze("Урок русского языка в ___. (среда)", [["среду"]], "в + Akkusativ: среда → среду.")
ru("Sag auf Russisch: am Montag", ["в понедельник"], "понедельник ist maskulin: Akkusativ = Nominativ.")
tf("Die Währung in Russland heißt Rubel (рубль).", True, "Richtig. Ein Rubel hat 100 Kopeken (копейка).")
mc("Was bedeutet „Сколько это стоит?“", ["Wie viel kostet das?", "Wie spät ist es?", "Wie viele sind das?", "Wo steht das?"], 0,
   "стоить = kosten.")
match("Ordne Zahl und Wort zu.", [["7", "семь"], ["8", "восемь"], ["17", "семнадцать"], ["70", "семьдесят"]],
      "семь, семнадцать (7 + 10), семьдесят (7 × 10).")
short("Welche Zahl ist „тридцать семь“? Schreib sie als Ziffer.", ["37"], "тридцать (30) + семь (7) = 37.")
ru("Schreib die Zahl 60 als Wort auf Russisch.", ["шестьдесят"], "60 = шестьдесят (шесть + десят).")
tf("Für 1 Uhr sagt man meist einfach „час“: Сейчас час.", True, "Richtig. „один“ lässt man bei der Uhrzeit meist weg.")
free("Schreibe auf Russisch, wann du in dieser Woche was machst (3–4 Sätze mit Wochentag und Uhrzeit).",
     "В понедельник в три часа я играю в футбол. Во вторник у меня урок музыки. В субботу в десять часов я иду в бассейн.",
     ["в + Wochentag im Akkusativ", "Uhrzeit mit час/часа/часов"])

# ------------------------------------------------------------------ Vergangenheit und Zukunft (7/8)
topic("zeiten")
for s, a, ex in [("Вчера Бен ___ книгу. (читать)", "читал", "Бен ist männlich: -л."), ("Вчера Мия ___ книгу. (читать)", "читала", "Мия ist weiblich: -ла."),
                 ("В субботу мы ___ в футбол. (играть)", "играли", "Plural: -ли."), ("Лея ___ дома. (быть)", "была", "быть: был, была, было, были."),
                 ("Бен ___ в школе. (быть)", "был", "быть, männlich: был."), ("Они ___ фильм. (смотреть)", "смотрели", "Plural: -ли."),
                 ("Мама ___ письмо. (писать)", "писала", "weiblich: -ла."), ("Раньше мой дедушка ___ в Москве. (жить)", "жил", "männlich: жил."),
                 ("Вчера Бен ___ в кино. (ходить)", "ходил", "ходить = hingehen (und zurück): ходил."),
                 ("Вчера погода ___ хорошая. (быть)", "была", "погода ist feminin: была."), ("Это ___ интересно. (быть)", "было", "это / neutrum: было."),
                 ("Мия и Лея ___ музыку. (слушать)", "слушали", "Mehrere Personen: -ли.")]:
    cloze(s.replace(". (", ". (Präteritum von "), [[a]], f"Präteritum: Infinitivstamm + л/ла/ло/ли. {ex}", "Die Endung richtet sich nach Geschlecht und Zahl, nicht nach der Person.")
tf("Im russischen Präteritum richtet sich die Endung nach dem Geschlecht: он читал, она читала.", True,
   "Richtig. Es gibt nur vier Formen: -л, -ла, -ло, -ли.")
match("Ordne die Formen von „быть“ (Präteritum) zu.", [["он", "был"], ["она", "была"], ["оно", "было"], ["они", "были"]],
      "быть im Präteritum: был, была, было, были.")
mc("Mia sagt: „Gestern habe ich gelesen.“ Was ist richtig?", ["Вчера я читала.", "Вчера я читал.", "Вчера я читали.", "Вчера я читаю."], 0,
   "Mia ist ein Mädchen: я читала.")
mc("Was ist richtig? „Бен ___ в магазин.“ (ging)", ["пошёл", "пошла", "пошли", "пошло"], 0,
   "пойти ist unregelmäßig: он пошёл, она пошла, они пошли.")
cloze("У меня ___ собака. (hatte)", [["была"]], "У меня была собака: собака ist feminin → была.")
cloze("Вчера у нас ___ урок. (hatten)", [["был"]], "урок ist maskulin → был.")
for k, f in enumerate(["буду", "будешь", "будет", "будем", "будете", "будут"]):
    p = ["Завтра я ___ читать.", "Что ты ___ делать летом?", "Мия ___ играть в теннис.", "Мы ___ смотреть фильм.",
         "Вы ___ работать?", "Они ___ жить в Москве."][k]
    cloze(p, [[f]], f"Futur: быть (буду, будешь …) + Infinitiv. Hier: {f}.", "Die Form von быть richtet sich nach der Person.")
match("Ordne die Futur-Formen von „быть“ zu.", [["я", "буду"], ["ты", "будешь"], ["он/она", "будет"], ["мы", "будем"], ["вы", "будете"],
                                                ["они", "будут"]],
      "Zusammengesetztes Futur: я буду играть = ich werde spielen.")
mc("Was bedeutet „Летом я буду играть в теннис.“?", ["Im Sommer werde ich Tennis spielen.", "Im Sommer habe ich Tennis gespielt.",
                                                     "Im Sommer spiele ich nie Tennis.", "Ich spiele jetzt Tennis."], 0, "буду + Infinitiv = Futur.")
match("Ordne die Zeitangaben zu.", [["вчера", "gestern"], ["сегодня", "heute"], ["завтра", "morgen"], ["летом", "im Sommer"],
                                    ["на прошлой неделе", "letzte Woche"]],
      "Zeitangaben zeigen, ob etwas vergangen, gegenwärtig oder zukünftig ist.")
mc("Welcher Satz steht in der Zukunft?", ["Завтра я буду дома.", "Вчера я был дома.", "Сейчас я дома.", "Я была дома."], 0, "завтра + буду = Zukunft.")
mc("„читать – прочитать“: Was drückt „прочитать“ aus?", ["dass man fertig gelesen hat (vollendet)", "dass man oft liest",
                                                         "dass man gerade liest", "dass man nicht liest"], 0,
   "Das ist der vollendete (perfektive) Aspekt: Я прочитал книгу = Ich habe das Buch ausgelesen.")
mc("Welcher Satz sagt, dass das Buch zu Ende gelesen ist?", ["Я прочитала книгу.", "Я читала книгу.", "Я буду читать книгу.", "Я читаю книгу."], 0,
   "прочитать (perfektiv) = fertig lesen.")
tf("Mit „буду“ + Infinitiv bildet man das Futur von unvollendeten Verben wie „читать“.", True,
   "Richtig: я буду читать. Perfektive Verben bilden das Futur anders (я прочитаю).")
order("Bringe die Geschichte in die richtige Reihenfolge.", ["Сначала я позавтракал.", "Потом я пошёл в школу.", "Наконец я пришёл домой."],
      "сначала = zuerst, потом = dann, наконец = schließlich.")
order("Bringe Mias Tag in die richtige Reihenfolge.", ["Утром Мия была в школе.", "Днём она обедала.", "Вечером она смотрела фильм."],
      "утром = morgens, днём = mittags/tagsüber, вечером = abends.")
ru("Sag auf Russisch (als Junge): Ich war im Kino.", ["Я был в кино."], "Junge: я был. кино ist unveränderlich.")
ru("Sag auf Russisch: Morgen werde ich lesen.", ["Завтра я буду читать.", "Я буду читать завтра."], "буду + Infinitiv.")
short("Was bedeutet „На прошлой неделе мы были в Москве.“?", ["Letzte Woche waren wir in Moskau.", "Vergangene Woche waren wir in Moskau.",
                                                          "In der letzten Woche waren wir in Moskau."], "были = waren; на прошлой неделе = letzte Woche.")
cloze("Вчера я (Бен) ___ домашнее задание. (делать)", [["делал"]], "Бен ist männlich: делал.")
cloze("Вчера Мия ___ на гитаре. (играть)", [["играла"]], "Мия ist weiblich: играла.")
cloze("Летом мы ___ в Москве. (быть)", [["были"]], "мы → Plural: были.")
cloze("Раньше бабушка ___ в деревне. (жить)", [["жила"]], "бабушка ist weiblich: жила.")
ru("Sag auf Russisch (als Mädchen): Ich habe ein Buch gelesen.", ["Я читала книгу.", "Я прочитала книгу."], "Mädchen: я читала / прочитала.")
mc("Welche Form passt? „Вчера у нас не ___ урока.“", ["было", "был", "была", "были"], 0,
   "„не было“ + Genitiv bedeutet „es gab nicht / wir hatten nicht“. Diese Form ist immer neutrum.")
tf("Die Präteritumformen richten sich nach der Person (я, ты, мы) wie im Präsens.", False,
   "Falsch. Sie richten sich nach Geschlecht und Zahl: я читал (Junge), я читала (Mädchen), мы читали.")
short("Was bedeutet „Что ты делал вчера?“", ["Was hast du gestern gemacht?", "Was hast du gestern getan?", "Was machtest du gestern?"],
      "делал = Präteritum von делать (machen); вчера = gestern.")
ru("Frage auf Russisch: Was wirst du morgen machen?", ["Что ты будешь делать завтра?", "Что ты будешь завтра делать?",
                                                       "Что будешь делать завтра?", "Завтра что ты будешь делать?"], "будешь + Infinitiv.")
match("Ordne die passende Präteritumform zu.", [["Бен (жить)", "жил"], ["Лея (жить)", "жила"], ["родители (жить)", "жили"],
                                                ["радио (работать)", "работало"]], "-л (männlich), -ла (weiblich), -ло (neutrum), -ли (Plural).")
mc("Was bedeutet „сначала“?", ["zuerst", "danach", "schließlich", "gestern"], 0, "сначала = zuerst, потом = dann, наконец = schließlich.")
multi("Welche Formen sind Präteritum?", ["играл", "читала", "были", "буду", "читаю"], [0, 1, 2], "Präteritum erkennst du am -л.")
free("Schreibe auf Russisch, was du am letzten Wochenende gemacht hast und was du nächstes Wochenende machen wirst (4–5 Sätze).",
     "В субботу я был в бассейне. Потом я смотрел фильм. В воскресенье мы были у бабушки. В следующие выходные я буду играть в футбол.",
     ["Präteritum mit richtiger Endung (-л/-ла/-ли)", "Futur mit буду + Infinitiv", "Zeitangaben und Konnektoren"])


# <<<BEGIN aspekte
# ------------------------------------------------------------------ Aspekte (9/10)
TOPICS.append({"id": "aspekte", "name": "Verbalaspekt: unvollendet und vollendet", "grade": "9/10"})
topic("aspekte")
ASP = [("читать", "прочитать", "lesen"), ("писать", "написать", "schreiben"), ("делать", "сделать", "machen"),
       ("решать", "решить", "lösen, entscheiden"), ("покупать", "купить", "kaufen"), ("открывать", "открыть", "öffnen"),
       ("брать", "взять", "nehmen"), ("говорить", "сказать", "sagen"), ("давать", "дать", "geben"),
       ("видеть", "увидеть", "sehen"), ("понимать", "понять", "verstehen"), ("начинать", "начать", "anfangen"),
       ("заканчивать", "закончить", "beenden"), ("отвечать", "ответить", "antworten"), ("спрашивать", "спросить", "fragen"),
       ("получать", "получить", "bekommen"), ("забывать", "забыть", "vergessen"), ("помогать", "помочь", "helfen"),
       ("готовить", "приготовить", "zubereiten"), ("звонить", "позвонить", "anrufen")]
for k in range(0, 20, 5):
    match(f"Ordne jedem unvollendeten Verb sein vollendetes Verb zu (Teil {k // 5 + 1}).",
          [[a, b] for a, b, _ in ASP[k:k + 5]],
          "Die meisten Aspektpaare bildet man mit einer Vorsilbe (читать – прочитать) oder mit einem anderen Stamm (брать – взять).")
for a, b, de in [ASP[i] for i in (0, 1, 2, 3, 4, 5, 8, 9, 12, 13, 15, 19)]:
    ru(f"Nenne das vollendete Verb (Infinitiv) zu „{a}“ ({de}).", [b],
       f"{a} (unvollendet) – {b} (vollendet).", "Oft hilft eine Vorsilbe wie про-, на-, с-, по-, за-.")
mc("Welche Frage beantwortet ein unvollendetes Verb typischerweise?", ["Was hast du gemacht? / Wie lange?", "Hast du es geschafft? (Ergebnis)",
                                                                    "Wann genau ist es passiert? (einmalig, abgeschlossen)", "Keine davon"], 0,
   "Der unvollendete Aspekt (несовершенный вид) beschreibt Dauer, Wiederholung oder den Vorgang selbst: Что ты делал?")
mc("Welcher Satz betont das Ergebnis?", ["Вчера я прочитал эту книгу.", "Вчера я читал эту книгу.", "Я каждый день читаю.", "Я люблю читать."], 0,
   "Der vollendete Aspekt sagt, dass die Handlung abgeschlossen ist: прочитал = ausgelesen.")
mc("Welcher Satz beschreibt eine Gewohnheit?", ["Каждое утро Мия пьёт чай.", "Вчера Мия выпила чай.", "Завтра Мия выпьет чай.", "Мия уже выпила чай."], 0,
   "каждое утро = jeden Morgen: Wiederholung verlangt den unvollendeten Aspekt (пьёт).")
mc("Welcher Satz drückt eine Dauer aus („zwei Stunden lang“)?", ["Бен два часа писал письмо.", "Бен написал письмо.",
                                                                  "Бен сразу написал письмо.", "Бен напишет письмо."], 0,
   "Bei Zeitdauer (два часа) steht der unvollendete Aspekt: писал.")
mc("Welches Signalwort passt zum vollendeten Aspekt?", ["уже (schon) mit einem Ergebnis: Я уже сделал", "обычно (gewöhnlich)", "часто (oft)", "всегда (immer)"], 0,
   "обычно, часто, всегда, каждый день weisen auf Wiederholung hin, also auf den unvollendeten Aspekt.")
mc("Welches Signalwort passt zum unvollendeten Aspekt?", ["часто", "вдруг", "сразу", "наконец"], 0,
   "часто (oft) = Wiederholung. вдруг (plötzlich), сразу (sofort) und наконец (endlich) passen zu einer einmaligen, abgeschlossenen Handlung.")
mc("Mia fragt: „Ты уже ___ домашнее задание?“ (schon gemacht)", ["сделал", "делал", "делаешь", "будешь делать"], 0,
   "Das Ergebnis zählt (schon fertig): vollendet, сделал.")
mc("Welcher Satz ist richtig? „Er hat gestern den ganzen Abend gelesen.“", ["Вчера он весь вечер читал.", "Вчера он весь вечер прочитал.",
                                                                          "Вчера он весь вечер прочитает.", "Вчера он весь вечер будет читать."], 0,
   "весь вечер = Dauer: unvollendet читал.")
mc("Welche Form bildet das einfache Futur von „прочитать“?", ["я прочитаю", "я буду прочитать", "я буду прочитаю", "я прочитал"], 0,
   "Vollendete Verben haben kein zusammengesetztes Futur. Ihre Präsensformen haben Zukunftsbedeutung: я прочитаю = ich werde (es) auslesen.")
mc("Welche Form ist das zusammengesetzte Futur?", ["я буду читать", "я прочитаю", "я читал", "я прочитал"], 0,
   "буду + Infinitiv gibt es nur beim unvollendeten Verb.")
mc("„Я обычно ___ в семь часов.“ (вставать / встать)", ["встаю", "встану", "встал", "встанет"], 0,
   "обычно = gewöhnlich: Wiederholung, daher unvollendet: встаю.")
mc("„Завтра я ___ тебе. (позвонить)“ Welche Form passt (einmaliger Anruf)?", ["позвоню", "звоню", "буду звонить", "позвонил"], 0,
   "Ein einzelner Anruf in der Zukunft: vollendet, позвоню.")
mc("Welcher Aspekt steht nach „начинать“ (anfangen) im Infinitiv?", ["der unvollendete (Я начинаю читать)", "der vollendete (Я начинаю прочитать)",
                                                                  "beide gleich gut", "keiner"], 0,
   "Nach Phasenverben wie начинать, продолжать, кончать steht immer ein unvollendeter Infinitiv.")
mc("Welcher Satz ist richtig? „Ich lese gern.“", ["Я люблю читать.", "Я люблю прочитать.", "Я люблю прочитал.", "Я люблю прочитаю."], 0,
   "Nach любить steht der unvollendete Infinitiv, weil es um die Tätigkeit im Allgemeinen geht.")
for q, ans, ex in [("Вчера Мия ___ письмо и сразу отправила его. (написать)", "написала", "Mia ist weiblich: написала (vollendet, einmalig)."),
                   ("Бен весь день ___ в саду. (работать)", "работал", "весь день = Dauer: unvollendet, männlich: работал."),
                   ("Лея ___ эту задачу за пять минут. (решить)", "решила", "за пять минут = in fünf Minuten fertig: vollendet, weiblich: решила."),
                   ("Мы долго ___ фильм. (смотреть)", "смотрели", "долго = lange: unvollendet, Plural: смотрели."),
                   ("Завтра Бен ___ новую куртку. (купить)", "купит", "einmaliger Kauf in der Zukunft: vollendet, 3. Person: купит."),
                   ("Я сегодня ещё не ___. (позавтракать)", "позавтракал", "Ergebnis fehlt (noch nicht gefrühstückt): vollendet, als Junge: позавтракал.")]:
    cloze(q, [[ans]], ex, "Dauer oder Wiederholung: unvollendet. Einmalig und abgeschlossen: vollendet.")
for q, ans, ex in [("Завтра я ___ эту книгу. (прочитать)", "прочитаю", "Futur vollendet: прочитаю."),
                   ("Ты ___ мне письмо? (написать, Futur)", "напишешь", "написать: я напишу, ты напишешь, он напишет."),
                   ("Мы ___ этот тест. (сдать, Futur)", "сдадим", "сдать wie дать: я сдам, ты сдашь, мы сдадим."),
                   ("Они ___ новую квартиру. (найти, Futur)", "найдут", "найти: я найду, ты найдёшь, они найдут."),
                   ("Я ___ тебе завтра. (помочь, Futur)", "помогу", "помочь: я помогу, ты поможешь, он поможет."),
                   ("Лея ___ ответ. (сказать, Futur)", "скажет", "сказать: я скажу, ты скажешь, она скажет.")]:
    cloze(q, [[ans]], ex, "Vollendete Verben bilden das Futur mit den Präsensendungen.")
tf("Vollendete Verben bilden das Futur mit „буду“ + Infinitiv.", False,
   "Falsch. Nur unvollendete Verben bilden so das Futur (буду читать). Vollendete Verben: прочитаю.")
tf("Der unvollendete Aspekt kann eine Handlung beschreiben, die sich wiederholt.", True,
   "Richtig: Он каждый день бегает.")
tf("„Я прочитал книгу“ bedeutet, dass das Buch gelesen ist.", True, "Richtig. Der vollendete Aspekt zeigt ein abgeschlossenes Ergebnis.")
tf("Vollendete Verben haben ein Präsens („Er liest gerade“).", False,
   "Falsch. Die Präsensformen eines vollendeten Verbs bedeuten Zukunft: он прочитает = er wird (es) lesen.")
tf("Das Wort „всегда“ (immer) passt zu einem vollendeten Verb.", False,
   "Falsch. всегда, обычно und каждый день weisen auf Wiederholung hin: unvollendet.")
tf("Bei einer Negation wie „Я не читал эту книгу“ steht oft der unvollendete Aspekt, wenn man nur sagt, dass man es nie getan hat.", True,
   "Richtig: Ein „Nie getan“ nennt nur die Tätigkeit. Mit vollendetem Aspekt sagt man dagegen: Ich habe es nicht geschafft.")
order("Bringe die Wörter in die richtige Reihenfolge: Gestern habe ich das ganze Buch ausgelesen.", ["Вчера", "я", "прочитал", "всю книгу."],
      "Вчера я прочитал всю книгу. Das Ergebnis (ganzes Buch) verlangt den vollendeten Aspekt.")
order("Bringe in die richtige Reihenfolge: Erst habe ich gegessen, dann habe ich angerufen.", ["Сначала я поел,", "потом", "позвонил", "другу."],
      "Aufeinanderfolgende abgeschlossene Handlungen stehen im vollendeten Aspekt.")
multi("Welche Verben sind vollendet?", ["сделать", "делать", "написать", "писать", "решить"], [0, 2, 4],
      "делать und писать sind unvollendet.")
multi("Welche Signalwörter passen zum unvollendeten Aspekt?", ["всегда", "каждый день", "вдруг", "сразу", "часто"], [0, 1, 4],
      "вдруг (plötzlich) und сразу (sofort) gehören zu einmaligen, abgeschlossenen Handlungen.")
short("Was bedeutet „Я решил эту задачу“ im Unterschied zu „Я решал эту задачу“?", ["Ich habe die Aufgabe gelöst", "Ich habe die Aufgabe gelöst (Ergebnis)",
                                                                                "die Aufgabe ist gelöst", "ich habe sie gelöst"],
      "решил (vollendet) = ich habe sie gelöst. решал (unvollendet) = ich habe daran gearbeitet, ob gelöst oder nicht.")
ru("Sag auf Russisch (als Mädchen): Ich habe den Brief geschrieben.", ["Я написала письмо.", "Я написала письмо"],
   "Ergebnis erreicht: написала (vollendet).")
ru("Sag auf Russisch (als Junge): Ich habe lange gelesen.", ["Я долго читал."], "долго = lange, Dauer: читал (unvollendet).")
free("Schreibe auf Russisch 4–5 Sätze: Was machst du jeden Tag (unvollendet) und was hast du gestern fertig gemacht (vollendet)?",
     "Каждый день я делаю домашнее задание и читаю. Вчера я сделал математику и прочитал главу в книге. Потом я позвонил другу.",
     ["unvollendete Verben bei Wiederholung", "vollendete Verben bei Ergebnis", "Präteritum mit richtiger Endung", "kyrillisch geschrieben"])
# <<<END aspekte


# <<<BEGIN reflexiv
# ------------------------------------------------------------------ Reflexive Verben (9/10)
TOPICS.append({"id": "reflexiv", "name": "Reflexive Verben und Kurzform des Passivpartizips", "grade": "9/10"})
topic("reflexiv")
RF = {
    "учиться": ["учусь", "учишься", "учится", "учимся", "учитесь", "учатся"],
    "заниматься": ["занимаюсь", "занимаешься", "занимается", "занимаемся", "занимаетесь", "занимаются"],
    "интересоваться": ["интересуюсь", "интересуешься", "интересуется", "интересуемся", "интересуетесь", "интересуются"],
    "собираться": ["собираюсь", "собираешься", "собирается", "собираемся", "собираетесь", "собираются"],
    "возвращаться": ["возвращаюсь", "возвращаешься", "возвращается", "возвращаемся", "возвращаетесь", "возвращаются"],
    "встречаться": ["встречаюсь", "встречаешься", "встречается", "встречаемся", "встречаетесь", "встречаются"],
}
RSENT = [("учиться", 0, "Я ___ в школе. (учиться)"), ("учиться", 2, "Мия хорошо ___. (учиться)"),
         ("учиться", 5, "Мои друзья ___ в гимназии. (учиться)"), ("заниматься", 0, "Я ___ спортом. (заниматься)"),
         ("заниматься", 1, "Ты ___ танцами? (заниматься)"), ("заниматься", 3, "Мы ___ музыкой. (заниматься)"),
         ("интересоваться", 0, "Я ___ историей. (интересоваться)"), ("интересоваться", 2, "Лея ___ искусством. (интересоваться)"),
         ("собираться", 3, "Мы ___ поехать в Москву. (собираться)"), ("собираться", 4, "Вы ___ в кино? (собираться)"),
         ("возвращаться", 0, "Я ___ домой в пять часов. (возвращаться)"), ("возвращаться", 5, "Они ___ в субботу. (возвращаться)"),
         ("встречаться", 1, "Ты часто ___ с друзьями? (встречаться)"), ("встречаться", 3, "Мы ___ каждую неделю. (встречаться)")]
for inf, k, s in RSENT:
    cloze(s, [[RF[inf][k]]], f"{inf}: " + ", ".join(RF[inf][:3]) + f" … Hier: {RF[inf][k]}. Nach Vokal steht -сь, nach Konsonant -ся.",
          "Nach der Endung -ю/-ешься: -сь nach Vokal, -ся nach Konsonant.")
mc("Welche Schreibung ist richtig? „ich lerne“", ["я учусь", "я учуся", "я учусся", "я учюсь"], 0,
   "Nach einem Vokal (-у) schreibt man -сь: я учусь. Nach Konsonant oder -ь steht -ся: он учится, ты учишься.")
mc("Welche Form ist richtig? „Он ___ в университете.“ (учиться)", ["учится", "учиться", "учется", "учитьса"], 0,
   "In der 3. Person Singular schreibt man -тся: учится. Mit weichem Zeichen schreibt man im Infinitiv -ться.")
mc("Wie unterscheidet man „он учится“ und „учиться“ in der Schrift?", ["3. Person: -тся; Infinitiv: -ться", "3. Person: -ться; Infinitiv: -тся", "kein Unterschied", "nur durch die Betonung"],
   0, "Die Frage -тся (он учится) und -ться (хочу учиться) ist eine typische Rechtschreibfalle. Test: Frage что делает? (-тся) oder что делать? (-ться).")
cloze("Мия любит ___. (учиться, Infinitiv)", [["учиться"]], "Nach любит steht der Infinitiv: -ться.")
cloze("Бен хорошо ___ в школе. (учиться, 3. Person)", [["учится"]], "Auf die Frage „что делает?“ schreibt man -тся.")
mc("Welcher Satz passt? „Jonas trieb Sport.“", ["Бен занимался спортом.", "Бен занималась спортом.", "Бен занимается спортом.", "Бен занимались спортом."], 0,
   "Männlich, Präteritum: занимался (-ся nach Konsonant).")
mc("Welcher Satz passt? „Lea trieb Sport.“", ["Лея занималась спортом.", "Лея занимался спортом.", "Лея занимается спортом.", "Лея занимались спортом."], 0,
   "Weiblich, Präteritum: занималась (-сь nach Vokal).")
mc("Welcher Satz passt? „Mia und Ben trieben Sport.“", ["Мия и Бен занимались спортом.", "Мия и Бен занимался спортом.", "Мия и Бен занималась спортом.", "Мия и Бен занимаются спортом."], 0,
   "Plural, Präteritum: занимались.")
ru("Schreib das Präteritum (weiblich) von „учиться“.", ["училась"], "учиться: учился, училась, училось, учились.")
ru("Schreib das Präteritum (Plural) von „встречаться“.", ["встречались"], "встречаться: встречался, встречалась, встречалось, встречались.")
ru("Konjugiere: ты (одеваться)", ["одеваешься"], "одеваться: одеваюсь, одеваешься, одевается …")
ru("Konjugiere: вы (готовиться)", ["готовитесь"], "готовиться: готовлюсь, готовишься, готовится, готовимся, готовитесь, готовятся.")
ru("Schreib das reflexive Verb für „sich freuen“ (Infinitiv).", ["радоваться"], "радоваться: я радуюсь, ты радуешься.")
ru("Schreib das reflexive Verb für „lachen“ (Infinitiv).", ["смеяться"], "смеяться: я смеюсь, ты смеёшься, они смеются.")
ru("Sag auf Russisch: Ich interessiere mich für Musik.", ["Я интересуюсь музыкой."], "интересоваться + Instrumental: музыка → музыкой.")
ru("Sag auf Russisch: Wir treiben Sport.", ["Мы занимаемся спортом."], "заниматься + Instrumental: спорт → спортом.")
for q, a, ex in [("Я интересуюсь ___. (история)", "историей", "интересоваться + Instrumental: история → историей."),
                 ("Бен увлекается ___. (футбол)", "футболом", "увлекаться + Instrumental: футбол → футболом."),
                 ("Мия пользуется ___. (телефон)", "телефоном", "пользоваться + Instrumental: телефон → телефоном."),
                 ("Мы занимаемся ___. (музыка)", "музыкой", "заниматься + Instrumental: музыка → музыкой."),
                 ("Лея занимается ___. (теннис)", "теннисом", "заниматься + Instrumental: теннис → теннисом."),
                 ("Я интересуюсь ___. (искусство)", "искусством", "интересоваться + Instrumental: искусство → искусством.")]:
    cloze(q, [[a]], ex, "Viele reflexive Verben verlangen den Instrumental (womit? / wofür?).")
match("Ordne die reflexiven Verben ihrer Bedeutung zu.", [["смеяться", "lachen"], ["улыбаться", "lächeln"], ["бояться", "sich fürchten"],
                                                         ["находиться", "sich befinden"], ["казаться", "scheinen"]],
      "Manche Verben gibt es nur mit -ся. Sie haben im Deutschen oft kein „sich“.")
match("Ordne den Verben das richtige Instrument oder den richtigen Kasus zu.", [["заниматься", "+ Instrumental (спортом)"], ["интересоваться", "+ Instrumental (музыкой)"],
                                                                               ["бояться", "+ Genitiv (собак)"], ["готовиться", "+ к + Dativ (к экзамену)"]],
      "Auch reflexive Verben haben feste Rektionen.")
tf("Reflexive Verben haben im Russischen die Endung „-ся“ oder „-сь“.", True, "Richtig: -ся nach Konsonant, -сь nach Vokal.")
tf("Alle reflexiven Verben bedeuten, dass man etwas mit sich selbst macht.", False,
   "Falsch. Bei vielen steht -ся ohne „sich“-Bedeutung: учиться (lernen), смеяться (lachen). Manche sind wechselseitig: встречаться = sich treffen.")
tf("Man sagt „Я интересуюсь музыка“.", False, "Falsch. интересоваться verlangt den Instrumental: музыкой.")
tf("Das Verb „нравиться“ ist reflexiv und der Mensch, dem etwas gefällt, steht im Dativ.", True, "Richtig: Мне нравится музыка.")
tf("Bei „мыться“ (sich waschen) ändert sich die Bedeutung durch -ся: мыть heißt waschen (etwas), мыться heißt sich waschen.", True,
   "Richtig: Я мою руки – я моюсь.")
mc("Welcher Satz ist richtig? „Wir treffen uns um fünf.“", ["Мы встречаемся в пять часов.", "Мы встречаем в пять часов.", "Мы встречаемся на пять часов.", "Мы встречаюсь в пять часов."], 0,
   "встречаться (sich treffen) ist reflexiv; мы встречаемся.")
mc("Welche Bedeutung hat „Мы встретились в парке“?", ["Wir haben uns im Park getroffen.", "Wir haben den Park getroffen.", "Wir treffen uns morgen.", "Wir fahren in den Park."], 0,
   "встретиться (vollendet) = sich treffen.")
mc("Welche Form ist richtig? „Он ___ вечером домой.“ (вернуться, Präteritum)", ["вернулся", "вернулась", "вернулись", "вернулось"], 0,
   "Männlich: вернулся (-ся nach Konsonant).")
mc("Welche Form ist richtig? „Она ___ в семь часов.“ (проснуться)", ["проснулась", "проснулся", "проснулись", "проснуться"], 0,
   "Weiblich: -лась.")
mc("Welche Satzform ist ein Kurzpartizip (Passiv)?", ["Дверь закрыта.", "Дверь закрывается.", "Дверь закрывала.", "Дверь закрытая."], 0,
   "закрыта = Kurzform des Partizips Präteritum Passiv: Zustand nach der Handlung („ist geschlossen“).")
mc("Welches Kurzpartizip passt? „Магазин ___ до десяти часов.“ (открыть)", ["открыт", "открыта", "открыто", "открыты"], 0,
   "магазин ist maskulin: открыт.")
mc("Welches Kurzpartizip passt? „Окно ___.“ (открыть)", ["открыто", "открыт", "открыта", "открыты"], 0, "окно ist neutrum: открыто.")
mc("Welches Kurzpartizip passt? „Библиотека ___.“ (закрыть)", ["закрыта", "закрыт", "закрыто", "закрыты"], 0, "библиотека ist feminin: закрыта.")
mc("Welches Kurzpartizip passt? „Все уроки ___.“ (закончить → закончены)", ["закончены", "закончен", "закончена", "закончено"], 0, "Plural: -ы.")
for q, a, ex in [("Письмо ___. (написать)", "написано", "письмо ist neutrum: написано."),
                 ("Задача ___. (решить)", "решена", "задача ist feminin: решена."),
                 ("Дом ___ в 1990 году. (построить)", "построен", "дом ist maskulin: построен."),
                 ("Книги ___ на русском языке. (написать)", "написаны", "Plural: написаны.")]:
    cloze(q, [[a]], ex, "Das Kurzpartizip richtet sich nach Genus und Zahl des Subjekts.")
ru("Sag auf Russisch: Das Museum ist geschlossen.", ["Музей закрыт."], "музей ist maskulin: закрыт.")
ru("Sag auf Russisch: Die Tür ist offen.", ["Дверь открыта."], "дверь ist feminin: открыта.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich bereite mich auf die Prüfung vor.", ["Я", "готовлюсь", "к", "экзамену."],
      "готовиться к + Dativ: экзамен → экзамену.")
order("Bringe in die richtige Reihenfolge: Mia interessiert sich für Kunst.", ["Мия", "интересуется", "искусством."], "интересоваться + Instrumental.")
multi("Welche Verben sind reflexiv?", ["учиться", "читать", "смеяться", "готовить", "улыбаться"], [0, 2, 4], "готовить (etwas zubereiten) und читать sind nicht reflexiv.")
free("Schreibe 4–5 Sätze auf Russisch: Wofür interessierst du dich, was machst du in der Freizeit und worauf bereitest du dich vor?",
     "Я интересуюсь историей и музыкой. Я занимаюсь спортом два раза в неделю. Мы встречаемся с друзьями в субботу. Сейчас я готовлюсь к тесту по русскому языку.",
     ["reflexive Verben richtig konjugiert (-ся/-сь)", "Instrumental nach интересоваться/заниматься", "kyrillisch geschrieben"])
# <<<END reflexiv


# <<<BEGIN vergleich
# ------------------------------------------------------------------ Aussehen, Charakter, Komparativ (9/10)
TOPICS.append({"id": "vergleich", "name": "Personen beschreiben und vergleichen: Komparativ und Superlativ", "grade": "9/10"})
topic("vergleich")
vocab([("внешность", "Aussehen", ["Äußeres"]), ("характер", "Charakter", ["Wesen"]), ("волосы", "Haare", []), ("глаза", "Augen", []),
       ("рост", "Körpergröße", ["Größe", "Wuchs"]), ("куртка", "Jacke", []), ("джинсы", "Jeans", []), ("платье", "Kleid", []),
       ("свитер", "Pullover", ["Sweater"]), ("кроссовки", "Turnschuhe", ["Sportschuhe", "Sneaker"]), ("носить", "tragen", ["anhaben"]),
       ("честный", "ehrlich", []), ("вежливый", "höflich", []), ("щедрый", "großzügig", []), ("ленивый", "faul", []),
       ("трудолюбивый", "fleißig", ["arbeitsam"]), ("терпеливый", "geduldig", []), ("общительный", "kontaktfreudig", ["gesellig", "kommunikativ"]),
       ("скромный", "bescheiden", []), ("похожий", "ähnlich", [])], "Aussehen, Kleidung und Charakter")
CMP = [("большой", "больше", "groß"), ("маленький", "меньше", "klein"), ("хороший", "лучше", "gut"), ("плохой", "хуже", "schlecht"),
       ("высокий", "выше", "hoch / groß gewachsen"), ("низкий", "ниже", "niedrig"), ("дорогой", "дороже", "teuer"),
       ("дешёвый", "дешевле", "billig"), ("старый", "старше", "alt (bei Personen: älter)"), ("молодой", "моложе", "jung"),
       ("быстрый", "быстрее", "schnell"), ("лёгкий", "легче", "leicht")]
for a, c, de in CMP:
    ru(f"Schreib den Komparativ von „{a}“ ({de}).", [c], f"{a} → {c}.", "Manche Komparative sind unregelmäßig und muss man lernen.")
match("Ordne dem Adjektiv seinen Komparativ zu.", [["близкий", "ближе"], ["далёкий", "дальше"], ["короткий", "короче"], ["тихий", "тише"], ["громкий", "громче"]],
      "Bei diesen Adjektiven wechselt der Stammkonsonant: к/г/х → ч/ж/ш, ск → щ.")
match("Ordne dem Adjektiv seinen Komparativ mit „-ее“ zu.", [["красивый", "красивее"], ["интересный", "интереснее"], ["сильный", "сильнее"], ["умный", "умнее"], ["добрый", "добрее"]],
      "Der Komparativ auf -ее ist die häufigste Bildung: Stamm + -ее. Er verändert sich nicht.")
cloze("Лея выше ___. (Бен)", [["Бена"]], "Nach dem Komparativ kann der Genitiv stehen: Бен → Бена.", "Alternativ mit „чем“: выше, чем Бен.")
cloze("Мой брат старше ___. (я)", [["меня"]], "я im Genitiv = меня.")
cloze("Эта куртка дороже, ___ та. (als)", [["чем"]], "Mit „чем“ vergleicht man mit dem Nominativ: дороже, чем та куртка.")
cloze("Сегодня холоднее, ___ вчера. (als)", [["чем"]], "Vor einem Adverb wie вчера braucht man „чем“.")
cloze("Он говорит ___, чем я. (schneller: быстро)", [["быстрее"]], "Der Komparativ des Adverbs ist gleich: быстро → быстрее.")
cloze("Бен играет ___ меня. (besser)", [["лучше"]], "хорошо → лучше.")
cloze("Эта задача ___, чем та. (leichter)", [["легче"]], "лёгкий → легче (Wechsel г → ч).")
cloze("Лея самая ___ в классе. (hochgewachsen: высокий)", [["высокая"]], "самый richtet sich im Genus nach dem Nomen: самая высокая.")
cloze("Это самый ___ фильм. (interessant: интересный)", [["интересный"]], "самый + Adjektiv in der Langform: самый интересный.")
cloze("Мия – самая ___ ученица. (fleißig: трудолюбивая)", [["трудолюбивая"]], "ученица ist feminin: самая трудолюбивая.", "Das Adjektiv steht im Femininum.")
mc("Welcher Satz ist richtig? „Ben ist älter als Mia.“", ["Бен старше Мии.", "Бен старше Мия.", "Бен старший Мии.", "Бен старше чем Мии."], 0,
   "Komparativ + Genitiv: Мия → Мии. (Alternativ: Бен старше, чем Мия.)")
mc("Welcher Satz ist richtig? „Das Wetter ist heute besser als gestern.“", ["Сегодня погода лучше, чем вчера.", "Сегодня погода хороша, чем вчера.", "Сегодня погода лучший, чем вчера.", "Сегодня погода более хорошо, чем вчера."], 0,
   "лучше = besser (Komparativ von хороший / хорошо).")
mc("Welcher Superlativ ist richtig? „der schnellste Läufer“", ["самый быстрый бегун", "быстрее бегун", "самый быстрее бегун", "быстрый бегунее"], 0,
   "самый + Langform des Adjektivs: самый быстрый.")
mc("Welcher Ausdruck bedeutet „der beste Freund“?", ["лучший друг", "самый хорошо друг", "хороше друг", "хуже друг"], 0,
   "лучший ist der Superlativ von хороший. Man kann auch „самый хороший“ sagen.")
mc("Was bedeutet „Он умнее всех в классе“?", ["Er ist der Klügste in der Klasse.", "Er ist dümmer als alle.", "Er ist so klug wie alle.", "Er ist nicht klug."], 0,
   "Komparativ + всех (Genitiv Plural von все) = „als alle“, also der Beste in dieser Eigenschaft.")
mc("Welche Form ist der Komparativ von „плохой“?", ["хуже", "плохее", "худший", "плоше"], 0,
   "плохой → хуже (Komparativ); худший ist der Superlativ.")
mc("Welches Wort passt zu „Бен ___ Мии на два года.“ (älter)", ["старше", "старый", "старший", "самый старый"], 0,
   "Bei „um zwei Jahre älter“ steht старше + на + Akkusativ.")
mc("Was bedeutet „Они очень похожи“?", ["Sie sehen sich sehr ähnlich.", "Sie sind sehr verschieden.", "Sie sind sehr schön.", "Sie mögen sich."], 0,
   "похожий = ähnlich. Они похожи = Sie sind sich ähnlich.")
tf("Der Komparativ auf „-ее“ verändert sich nicht nach Genus und Zahl.", True, "Richtig: Бен умнее, Мия умнее, они умнее.")
tf("Nach einem Komparativ muss immer „чем“ stehen.", False, "Falsch. Man kann auch den Genitiv benutzen: Бен выше Лены. Aber „чем“ ist immer möglich.")
tf("Vor „чем“ steht ein Komma.", True, "Richtig: Он быстрее, чем я. Vor „чем“ im Vergleich steht ein Komma.")
tf("„лучше“ ist der Komparativ von „хороший“.", True, "Richtig. Auch der Komparativ des Adverbs „хорошо“ lautet лучше.")
tf("„Самый“ wird im Superlativ nicht dekliniert.", False, "Falsch. самый richtet sich nach dem Nomen: самый большой, самая большая, самое большое, самые большие.")
order("Bringe die Wörter in die richtige Reihenfolge: Mia ist die Größte in der Klasse.", ["Мия", "самая", "высокая", "в классе."],
      "Мия самая высокая в классе.")
order("Bringe die Wörter in die richtige Reihenfolge: Dieses Buch ist interessanter als das Heft.", ["Эта книга", "интереснее,", "чем", "тетрадь."],
      "Эта книга интереснее, чем тетрадь.")
multi("Welche Komparative sind unregelmäßig?", ["лучше", "хуже", "красивее", "больше", "сильнее"], [0, 1, 3],
      "красивее und сильнее sind regelmäßig (-ее). лучше, хуже, больше muss man lernen.")
ru("Sag auf Russisch: Ich bin älter als mein Bruder.", ["Я старше брата.", "Я старше, чем мой брат.", "Я старше моего брата."],
   "Komparativ + Genitiv (брат → брата) oder mit чем.")
ru("Sag auf Russisch: Mia ist die Klügste.", ["Мия самая умная."], "самая + feminine Langform: умная.")
free("Beschreibe auf Russisch zwei Personen (z. B. Mia und Jonas oder Menschen aus deiner Familie): Aussehen, Kleidung, Charakter und Vergleich (4–6 Sätze).",
     "Мия высокая, у неё тёмные волосы и карие глаза. Она носит джинсы и свитер. Мия очень добрая и общительная. Бен ниже Мии, но он самый быстрый в классе. Он честнее, чем я думал.",
     ["Aussehen, Kleidung und Charakter", "Komparativ oder Superlativ", "Adjektive richtig angeglichen", "kyrillisch geschrieben"])
# <<<END vergleich


# <<<BEGIN satz
# ------------------------------------------------------------------ Satzgefüge (9/10)
TOPICS.append({"id": "satz", "name": "Satzgefüge: что, чтобы, если (бы) und который", "grade": "9/10"})
topic("satz")
for q, a, ex in [("Я знаю, ___ Бен дома.", "что", "что leitet einen Inhaltssatz ein: Ich weiß, dass …"),
                 ("Мия не пришла, ___ она больна.", "потому что", "потому что = weil; es antwortet auf die Frage „почему?“."),
                 ("___ у меня будет время, я позвоню тебе.", "Если", "если = wenn / falls (Bedingung)."),
                 ("___ я был маленьким, мы жили в деревне.", "Когда", "когда = als / wenn (Zeit)."),
                 ("Лея пошла в магазин, ___ купить хлеб.", "чтобы", "чтобы = um zu / damit (Ziel, Zweck)."),
                 ("Он сказал, ___ придёт позже.", "что", "Nach Verben des Sagens steht что."),
                 ("Я не знаю, придёт ___ он.", "ли", "ли leitet eine indirekte Ja-Nein-Frage ein: Ich weiß nicht, ob er kommt."),
                 ("Мы остались дома, ___ шёл дождь.", "потому что", "потому что begründet: Wir blieben zu Hause, weil es regnete."),
                 ("Я хочу, ___ ты пришёл на мой день рождения.", "чтобы", "Nach хотеть, чтобы + Präteritumform, wenn ein anderes Subjekt handelt."),
                 ("___ я знал это раньше, я бы помог тебе.", "Если бы", "если бы + Präteritum drückt eine unwirkliche Bedingung aus: Wenn ich das früher gewusst hätte …")]:
    cloze(q, [[a]], ex, "Welche Beziehung besteht zwischen den beiden Sätzen: Grund, Bedingung, Zeit, Ziel?")
for q, a, ex in [("Это девочка, ___ живёт рядом. (который)", "которая", "девочка ist feminin Nominativ Singular (sie wohnt): которая."),
                 ("Книга, ___ я читаю, очень интересная. (который)", "которую", "Akkusativ feminin (ich lese sie): которую."),
                 ("Мой друг, с ___ я играю в шахматы, живёт в Эрфурте. (который)", "которым", "с + Instrumental maskulin: с которым."),
                 ("У девочки, у ___ есть собака, зовут Лея. (который)", "которой", "у + Genitiv feminin: у которой."),
                 ("Люди, ___ живут в этом доме, добрые. (который)", "которые", "Plural Nominativ: которые."),
                 ("Город, в ___ я живу, небольшой. (который)", "котором", "в + Präpositiv maskulin: в котором."),
                 ("Это друг, ___ я подарил книгу. (который)", "которому", "Dativ maskulin (ich schenkte ihm): которому."),
                 ("Фильм, ___ мы смотрели вчера, был скучным. (который)", "который", "фильм ist maskulin und unbelebt: Akkusativ = Nominativ: который.")]:
    cloze(q, [[a]], ex, "„который“ richtet sich im Genus und in der Zahl nach dem Bezugswort, der Kasus hängt vom Nebensatz ab.")
mc("Welche Konjunktion gehört in den Satz: „Ich lerne Russisch, weil ich nach Russland reisen möchte.“?", ["потому что", "чтобы", "если", "когда"], 0,
   "Hier wird ein Grund genannt: потому что = weil. чтобы hieße „um zu“ und nennt ein Ziel.")
mc("Welcher Satz bedeutet „Ich lerne Russisch, um nach Russland reisen zu können“?", ["Я учу русский язык, чтобы ездить в Россию.", "Я учу русский язык, потому что ездить в Россию.",
                                                                                 "Я учу русский язык, если ездить в Россию.", "Я учу русский язык, что ездить в Россию."], 0,
   "чтобы + Infinitiv bei gleichem Subjekt: um … zu.")
mc("Welcher Satz bedeutet „Ich will, dass du anrufst“?", ["Я хочу, чтобы ты позвонил.", "Я хочу, что ты позвонил.", "Я хочу, чтобы ты позвонить.", "Я хочу, потому что ты позвонил."], 0,
   "хотеть, чтобы + Präteritumform bei verschiedenen Subjekten (я … ты).")
mc("Welcher Satz ist richtig? „Wenn es morgen regnet, bleiben wir zu Hause.“", ["Если завтра будет дождь, мы останемся дома.", "Когда завтра будет дождь, мы остались дома.",
                                                                               "Если завтра был дождь, мы останемся дома.", "Чтобы завтра будет дождь, мы останемся дома."], 0,
   "Reale Bedingung in der Zukunft: если + Futur (будет), im Hauptsatz Futur (останемся).")
mc("Welcher Satz drückt eine unwirkliche Bedingung aus?", ["Если бы у меня было время, я пошёл бы в кино.", "Если у меня будет время, я пойду в кино.", "Когда у меня есть время, я хожу в кино.", "У меня нет времени."], 0,
   "если бы + Präteritum, Hauptsatz mit бы: Wenn ich Zeit hätte, ginge ich ins Kino.")
mc("Wo steht in einem russischen Satzgefüge das Komma?", ["vor jeder Konjunktion des Nebensatzes (что, потому что, если, когда)", "nur vor „и“",
                                                         "nie, wie im Englischen", "nur vor „но“"], 0,
   "Ein Nebensatz wird im Russischen immer durch ein Komma abgetrennt, anders als im Englischen, wo oft keins steht.")
mc("„Он не знает, что делать.“ Was bedeutet das?", ["Er weiß nicht, was er tun soll.", "Er weiß nicht, dass er etwas tut.", "Er tut nichts.", "Er weiß, was er tun muss."], 0,
   "что делать? = was tun? / was soll man tun? (Infinitiv-Frage).")
mc("Was bedeutet „когда“ in „Когда ты придёшь?“?", ["wann", "als", "weil", "damit"], 0,
   "Als Fragewort bedeutet когда „wann“; als Konjunktion „als / wenn“.")
mc("Welche Form passt? „Девочка, ___ играет на пианино, моя сестра.“", ["которая", "который", "которое", "которые"], 0, "девочка: feminin, Singular, Subjekt im Nebensatz: которая.")
mc("Welche Form ist richtig? „Мальчик, ___ я встретил вчера, мой брат.“", ["которого", "который", "которому", "которым"], 0,
   "мальчик ist belebt, Akkusativ = Genitiv: которого (ich traf ihn).")
mc("Was ist der Unterschied zwischen „потому что“ und „поэтому“?", ["потому что = weil, поэтому = deshalb", "потому что = deshalb, поэтому = weil", "kein Unterschied", "beides = obwohl"], 0,
   "Я не пошёл, потому что болел. – Я болел, поэтому не пошёл.")
match("Ordne die Konjunktionen ihrer Bedeutung zu.", [["что", "dass"], ["потому что", "weil"], ["если", "wenn / falls"], ["чтобы", "damit / um zu"], ["хотя", "obwohl"]],
      "Mit diesen Konjunktionen bildest du Nebensätze. Das Komma steht davor.")
match("Ordne die Verbindungswörter zu.", [["поэтому", "deshalb"], ["затем", "danach"], ["однако", "jedoch"], ["тем не менее", "trotzdem"], ["кроме того", "außerdem"]],
      "Solche Verbindungswörter verknüpfen Sätze und machen Texte flüssiger.")
tf("In „Я знаю, что он дома“ steht vor „что“ ein Komma.", True, "Richtig: Vor что als Konjunktion steht immer ein Komma.")
tf("Nach „чтобы“ steht bei verschiedenen Subjekten ein Infinitiv.", False, "Falsch. Bei verschiedenen Subjekten folgt die Präteritumform: Я хочу, чтобы ты пришёл. Der Infinitiv steht nur bei gleichem Subjekt.")
tf("„который“ verändert sich nach Genus, Zahl und Kasus.", True, "Richtig: который, которая, которое, которые, которого, которой …")
tf("„если бы“ drückt eine reale Bedingung in der Zukunft aus.", False, "Falsch. если бы steht für Unwirkliches oder Irreales („hätte“). Reale Bedingung: если + Indikativ.")
tf("In „Если будет дождь, мы останемся дома“ steht nach „если“ das Futur.", True,
   "Richtig. Im Russischen steht nach если bei zukünftigem Geschehen das Futur (anders als im Deutschen mit Präsens).")
order("Bringe die Wörter in die richtige Reihenfolge: Ich weiß, dass du gut Russisch sprichst.", ["Я", "знаю,", "что", "ты", "хорошо", "говоришь", "по-русски."],
      "Я знаю, что ты хорошо говоришь по-русски.")
order("Bringe in die richtige Reihenfolge: Das Buch, das ich lese, ist interessant.", ["Книга,", "которую", "я", "читаю,", "интересная."],
      "Книга, которую я читаю, интересная. Der Relativsatz wird durch Kommas eingeschlossen.")
order("Bringe in die richtige Reihenfolge: Wenn es warm ist, gehen wir spazieren.", ["Если", "тепло,", "мы", "пойдём", "гулять."],
      "Если тепло, мы пойдём гулять.")
ru("Sag auf Russisch: Ich glaube, dass das richtig ist.", ["Я думаю, что это правильно.", "Я считаю, что это правильно."], "думать / считать, что … = glauben/meinen, dass …")
ru("Sag auf Russisch: Ich bleibe zu Hause, weil ich krank bin.", ["Я остаюсь дома, потому что я болен.", "Я остаюсь дома, потому что я больна.", "Я остаюсь дома, потому что болею.", "Я сижу дома, потому что болею.",
                                                                  "Я остаюсь дома, потому что я болею."],
   "потому что + Satz mit Grund.")
ru("Sag auf Russisch: Wenn ich Zeit habe, lese ich.", ["Если у меня есть время, я читаю.", "Когда у меня есть время, я читаю."], "если / когда + Präsens.")
ru("Schreib „obwohl“ auf Russisch.", ["хотя"], "хотя = obwohl.")
multi("Welche Wörter leiten einen Nebensatz ein?", ["что", "потому что", "если", "поэтому", "и"], [0, 1, 2], "поэтому ist ein Adverb (deshalb), keine Konjunktion; и verbindet Hauptsätze.")
mc("Wie gibt man „Er sagte: ‚Ich komme später.‘“ in indirekter Rede wieder?", ["Он сказал, что придёт позже.", "Он сказал, что я приду позже.", "Он сказал: придёт позже.", "Он сказал, чтобы придёт позже."], 0,
   "Indirekte Rede: что + Aussage. Die Person wechselt von „ich“ zu „er“; im Russischen bleibt die Zeitform wie in der direkten Rede (Futur: придёт).")
mc("Wie gibt man „Mia fragte: ‚Wo wohnst du?‘“ in indirekter Rede wieder?", ["Мия спросила, где я живу.", "Мия спросила, что я живу где.", "Мия спросила, чтобы я живу.", "Мия спросила: где ты живёшь, что."], 0,
   "Indirekte Frage mit Fragewort: Komma + Fragewort (где), Personenform angepasst.")
cloze("Мия спросила, ___ я живу. (wo)", [["где"]], "Indirekte Fragen bleiben bei dem Fragewort: где, когда, почему.")
cloze("Бен пошёл в библиотеку, ___ взять книгу. (um zu)", [["чтобы"]], "чтобы + Infinitiv bei gleichem Subjekt.")
cloze("Мне нужно, ___ ты помог мне. (dass)", [["чтобы"]], "Nach нужно / хочу / прошу bei anderem Subjekt: чтобы + Präteritum.")
free("Schreibe auf Russisch 4–5 Sätze mit Nebensätzen (что, потому что, если, который) über deinen Alltag oder deine Pläne.",
     "Я думаю, что русский язык интересный. Я учу его, потому что хочу поехать в Москву. Если у меня будет время, я буду читать книги. Мой друг, который живёт в Эрфурте, тоже учит русский язык.",
     ["mindestens drei verschiedene Konjunktionen", "Komma vor dem Nebensatz", "который richtig angeglichen", "kyrillisch geschrieben"])
# <<<END satz


# <<<BEGIN bewegung
# ------------------------------------------------------------------ Verben der Bewegung (9/10)
TOPICS.append({"id": "bewegung", "name": "Verben der Bewegung, Wege und Reisen", "grade": "9/10"})
topic("bewegung")
BW = [("идти", "ходить", "zu Fuß gehen"), ("ехать", "ездить", "fahren"), ("лететь", "летать", "fliegen"),
      ("бежать", "бегать", "laufen / rennen"), ("плыть", "плавать", "schwimmen")]
match("Ordne die Bewegungsverben (zielgerichtet = „in eine Richtung“) ihrer Bedeutung zu.",
      [["идти", "gehen (jetzt, in eine Richtung)"], ["ехать", "fahren (jetzt, in eine Richtung)"], ["лететь", "fliegen (jetzt, in eine Richtung)"],
       ["бежать", "laufen (jetzt, in eine Richtung)"], ["плыть", "schwimmen (jetzt, in eine Richtung)"]],
      "Diese fünf Verben beschreiben eine Bewegung in eine bestimmte Richtung, die gerade stattfindet.")
match("Ordne jedem zielgerichteten Verb sein nicht zielgerichtetes Gegenstück zu.",
      [[a, b] for a, b, _ in BW], "Das zweite Verb steht für Wiederholung, Gewohnheit, Hin- und Rückweg oder allgemeine Fähigkeit.")
for q, a, ex in [("Сейчас я ___ в школу. (идти)", "иду", "Eine Bewegung in diesem Moment: идти → я иду."),
                 ("Я каждый день ___ в школу. (ходить)", "хожу", "Wiederholung: ходить → я хожу."),
                 ("Мы сейчас ___ на автобусе в Эрфурт. (ехать)", "едем", "Jetzt, ein Ziel: ехать → мы едем."),
                 ("Летом мы часто ___ на море. (ездить)", "ездим", "Oft = Wiederholung: ездить → мы ездим."),
                 ("Самолёт ___ в Москву. (лететь)", "летит", "Jetzt, ein Ziel: лететь → он летит."),
                 ("Птицы умеют ___. (летать)", "летать", "Fähigkeit: летать (Infinitiv)."),
                 ("Лея ___ быстро. (бегать, Fähigkeit)", "бегает", "Allgemeine Fähigkeit / Gewohnheit: бегать → она бегает."),
                 ("Смотри, Бен ___ к нам! (бежать)", "бежит", "Jetzt, in unsere Richtung: бежать → он бежит."),
                 ("Вчера я ___ в кино. (ходить, Präteritum, männlich)", "ходил", "Hin und zurück: ходить → ходил."),
                 ("Мия ___ в школу, когда начался дождь. (идти, Präteritum)", "шла", "идти: шёл, шла, шло, шли. Mia ist weiblich: шла."),
                 ("Мы ___ по парку. (идти, Präteritum)", "шли", "Plural: шли."),
                 ("Они ___ на велосипедах. (ехать, Präteritum)", "ехали", "ехать: ехал, ехала, ехали.")]:
    cloze(q, [[a]], ex, "zielgerichtet = jetzt, eine Richtung (идти, ехать …); nicht zielgerichtet = Gewohnheit, Hin und zurück, Fähigkeit.")
for q, a, ex in [("Завтра я ___ в Москву. (приехать)", "приеду", "приехать: я приеду, ты приедешь, они приедут."),
                 ("Бен ___ из дома в восемь часов. (выйти, Präteritum)", "вышел", "выйти: вышел, вышла, вышли."),
                 ("Мия ___ домой в шесть часов. (прийти, Präteritum)", "пришла", "прийти: пришёл, пришла, пришли."),
                 ("Мы ___ в музей в субботу. (пойти, Futur)", "пойдём", "пойти: я пойду, ты пойдёшь, мы пойдём."),
                 ("Автобус ___ в пять часов. (уйти, Präteritum, maskulin)", "ушёл", "уйти: ушёл, ушла, ушли (weggehen).")]:
    cloze(q, [[a]], ex, "Mit Vorsilbe wird aus dem Bewegungsverb ein Verb mit Richtung: при- (ankommen), у- (weggehen), вы- (herausgehen), в- (hineingehen).")
match("Ordne die Verben mit Vorsilbe ihrer Bedeutung zu.", [["приехать", "ankommen (mit Fahrzeug)"], ["уйти", "weggehen"], ["войти", "hineingehen"], ["выйти", "hinausgehen"], ["перейти", "hinübergehen"]],
      "Die Vorsilbe bestimmt die Richtung: при- hin zu, у- weg, в- hinein, вы- heraus, пере- hinüber.")
match("Ordne der Frage die richtige Präposition zu.", [["Куда? (Richtung)", "в/на + Akkusativ"], ["Где? (Ort)", "в/на + Präpositiv"], ["Откуда? (Herkunft)", "из/с + Genitiv"], ["К кому? (zu einer Person)", "к + Dativ"]],
      "Diese Zuordnung gilt für Orte und Personen.")
mc("Welcher Satz ist richtig? „Ich gehe zu meinem Freund.“", ["Я иду к другу.", "Я иду у друга.", "Я иду от друга.", "Я иду друга."], 0, "к + Dativ = zu einer Person: к другу.")
mc("Welcher Satz ist richtig? „Ich komme von meiner Oma.“", ["Я иду от бабушки.", "Я иду к бабушке.", "Я иду у бабушки.", "Я иду бабушку."], 0, "от + Genitiv = von einer Person weg: от бабушки.")
mc("Welcher Satz ist richtig? „Ich bin bei meiner Oma.“", ["Я у бабушки.", "Я к бабушке.", "Я от бабушки.", "Я в бабушке."], 0, "у + Genitiv = bei einer Person: у бабушки.")
mc("Welche Präposition passt? „Мы гуляем ___ городу.“ (durch die Stadt, ohne festes Ziel)", ["по", "через", "в", "из"], 0, "по + Dativ: sich ohne festes Ziel in einem Raum bewegen: гулять по городу.")
mc("Welche Präposition passt? „Мы идём ___ улицу.“ (über die Straße)", ["через", "по", "от", "к"], 0, "через + Akkusativ = über / durch: через улицу.")
mc("Welcher Satz ist richtig? „Ich fliege aus Berlin nach Moskau.“", ["Я лечу из Берлина в Москву.", "Я лечу в Берлина из Москву.", "Я лечу от Берлин в Москве.", "Я лечу из Берлин на Москву."], 0,
   "из + Genitiv (откуда?), в + Akkusativ (куда?).")
mc("Welches Verb passt? „Wir fahren mit dem Zug nach Berlin.“", ["Мы едем в Берлин на поезде.", "Мы идём в Берлин на поезде.", "Мы летим в Берлин на поезде.", "Мы плывём в Берлин на поезде."], 0,
   "Mit Fahrzeug: ехать; на + Präpositiv für das Verkehrsmittel: на поезде.")
mc("Was bedeutet „Как добраться до вокзала?“", ["Wie komme ich zum Bahnhof?", "Wo fährt der Zug?", "Wann kommt der Zug an?", "Wer geht zum Bahnhof?"], 0, "добраться до + Genitiv = hingelangen; до вокзала = bis zum Bahnhof.")
mc("Was bedeutet „Идите прямо, потом налево“?", ["Gehen Sie geradeaus, dann links.", "Gehen Sie links, dann geradeaus.", "Fahren Sie geradeaus, dann rechts.", "Bleiben Sie hier."], 0, "прямо = geradeaus, налево = nach links.")
mc("Welcher Ausdruck beschreibt „an der Ampel“?", ["у светофора", "к светофору", "от светофора", "через светофор"], 0, "У + Genitiv bedeutet „bei / an“: у светофора.")
mc("Wie sagt man „die Fahrkarte“ auf Russisch?", ["билет", "вокзал", "поезд", "платформа"], 0, "билет = Fahrkarte (auch Eintrittskarte).")
mc("Wie heißt „die Abfahrt“ auf Russisch?", ["отправление", "прибытие", "пересадка", "остановка"], 0, "отправление = Abfahrt; прибытие = Ankunft; пересадка = Umsteigen.")
tf("„идти“ und „ходить“ bedeuten dasselbe und können immer ausgetauscht werden.", False, "Falsch. идти = jetzt in eine Richtung, ходить = Gewohnheit, Hin und zurück, Fähigkeit.")
tf("„Вчера я ходил в театр“ bedeutet, dass ich wieder zurück bin.", True, "Richtig. Das nicht zielgerichtete Verb im Präteritum zeigt Hin- und Rückweg.")
tf("Nach „куда?“ steht in/на + Präpositiv.", False, "Falsch. Nach куда? (wohin) steht в/на + Akkusativ: в школу. Nach где? steht der Präpositiv: в школе.")
tf("Mit „пешком“ sagt man, dass man zu Fuß geht.", True, "Richtig: Я иду в школу пешком.")
tf("Das Wort „пересадка“ bedeutet „Umsteigen“.", True, "Richtig: Нужна пересадка в Москве = Man muss in Moskau umsteigen.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich fahre jeden Tag mit dem Bus zur Schule.", ["Я", "езжу", "в школу", "на автобусе", "каждый день."],
      "Я езжу в школу на автобусе каждый день. Wiederholung: ездить.")
order("Bringe die Reise in die richtige Reihenfolge.", ["Мы собрали чемоданы.", "Мы приехали на вокзал.", "Мы сели в поезд.", "Поезд приехал в Берлин."],
      "Koffer packen, zum Bahnhof fahren, einsteigen, ankommen. (Hinweis: приехать = ankommen.)")
order("Bringe die Wörter in die richtige Reihenfolge: Wie komme ich zum Museum?", ["Как", "пройти", "к", "музею?"], "Как пройти к музею? музей → музею (к + Dativ).")
multi("Welche Verben sind zielgerichtet (jetzt, in eine Richtung)?", ["идти", "ходить", "ехать", "ездить", "лететь"], [0, 2, 4], "ходить und ездить stehen für Wiederholung und Hin- und Rückweg.")
ru("Sag auf Russisch: Ich gehe jeden Tag zu Fuß zur Schule.", ["Я каждый день хожу в школу пешком.", "Я хожу в школу пешком каждый день.", "Каждый день я хожу в школу пешком.", "Я хожу пешком в школу каждый день."],
   "Wiederholung: ходить; пешком = zu Fuß.")
ru("Sag auf Russisch: Wir fliegen nach Moskau.", ["Мы летим в Москву."], "Jetzt/geplantes Ziel: лететь; куда? в + Akkusativ: Москва → Москву.")
ru("Frage auf Russisch: Wohin gehst du?", ["Куда ты идёшь?"], "куда? = wohin; идти: ты идёшь.")
ru("Frage auf Russisch: Woher kommst du?", ["Откуда ты?", "Откуда ты приехал?", "Откуда ты приехала?", "Откуда ты пришёл?", "Откуда ты пришла?"], "откуда? = woher.")
cloze("Лея ___ в бассейн по средам. (ходить)", [["ходит"]], "по средам = jeden Mittwoch: Wiederholung, ходить → она ходит.")
cloze("Над озером ___ птица. (лететь)", [["летит"]], "Jetzt, in eine Richtung: лететь → она летит.")
ru("Sag auf Russisch: Er ist weggefahren (männlich).", ["Он уехал."], "уехать (vollendet): уехал, уехала, уехали.")
free("Schreibe auf Russisch 4–5 Sätze über eine Reise (echt oder ausgedacht): Wohin, womit, wann, wie lange?",
     "В июле мы ездили в Москву. Мы ехали на поезде два дня. Потом мы ходили в музей и гуляли по центру. Мне очень понравилось. В следующем году я поеду в Санкт-Петербург.",
     ["Bewegungsverben richtig gewählt", "куда? mit Akkusativ", "Verkehrsmittel mit на + Präpositiv", "kyrillisch geschrieben"])
# <<<END bewegung


# <<<BEGIN meinung
# ------------------------------------------------------------------ Meinung und Argumentation (9/10)
TOPICS.append({"id": "meinung", "name": "Meinung äußern, argumentieren und diskutieren", "grade": "9/10"})
topic("meinung")
vocab([("во-первых", "erstens", []), ("во-вторых", "zweitens", []), ("наконец", "schließlich", ["endlich", "zum Schluss"]),
       ("например", "zum Beispiel", ["beispielsweise", "z. B."]), ("кроме того", "außerdem", ["darüber hinaus", "zudem"]),
       ("однако", "jedoch", ["allerdings", "aber"]), ("тем не менее", "trotzdem", ["dennoch", "nichtsdestotrotz"]),
       ("к сожалению", "leider", []), ("к счастью", "zum Glück", ["glücklicherweise"]), ("наоборот", "im Gegenteil", ["umgekehrt"]),
       ("в заключение", "zum Schluss", ["abschließend", "zusammenfassend", "zum Abschluss"]), ("прежде всего", "vor allem", ["zuallererst", "vor allen Dingen"]),
       ("согласен", "einverstanden", ["ich stimme zu", "einverstanden (männlich)"]), ("против", "dagegen", ["gegen"]),
       ("возможно", "möglich", ["vielleicht", "möglicherweise"]), ("конечно", "natürlich", ["selbstverständlich", "klar", "sicher"]),
       ("важно", "wichtig", []), ("правильно", "richtig", ["korrekt"]), ("мнение", "Meinung", ["Ansicht"]), ("довод", "Argument", ["Beweisgrund", "Begründung"])],
      "Meinung und Argumentation")
for q, a, ex in [("По ___ мнению, это хорошая идея. (мой)", "моему", "по + Dativ: по моему мнению = meiner Meinung nach."),
                 ("На ___ взгляд, этот фильм интересный. (мой)", "мой", "на мой взгляд = meiner Ansicht nach (на + Akkusativ)."),
                 ("С ___ точки зрения, ты прав. (моя)", "моей", "с моей точки зрения = aus meiner Sicht (с + Genitiv feminin)."),
                 ("Я ___, что спорт полезен. (считать)", "считаю", "Я считаю, что … = Ich bin der Ansicht, dass …"),
                 ("Мия, ты ___ со мной? (einverstanden, Frage an ein Mädchen)", "согласна", "Frage an ein Mädchen: Ты согласна со мной?"),
                 ("Я полностью ___ с тобой. (согласен, männlicher Sprecher)", "согласен", "Männlich: согласен, weiblich: согласна, Plural: согласны."),
                 ("Я не ___ в этом. (уверен, männlicher Sprecher)", "уверен", "Ich bin mir nicht sicher: Я не уверен / уверена."),
                 ("С одной ___, это дорого. (сторона)", "стороны", "с одной стороны = einerseits (с + Genitiv)."),
                 ("С другой ___, это очень полезно. (сторона)", "стороны", "с другой стороны = andererseits.")]:
    cloze(q, [[a]], ex, "Feste Wendungen musst du als Ganzes lernen.")
match("Ordne die Redemittel ihrer Funktion zu.", [["Я считаю, что …", "Meinung äußern"], ["Я согласен", "zustimmen"], ["Я не согласен", "widersprechen"],
                                                  ["Я не уверена", "Zweifel ausdrücken"], ["Давай договоримся", "Vorschlag machen"]],
      "Mit solchen Wendungen führst du ein Gespräch gezielt.")
match("Ordne die Ausdrücke dem Deutschen zu.", [["на мой взгляд", "meiner Ansicht nach"], ["по-моему", "meiner Meinung nach"], ["с моей точки зрения", "aus meiner Sicht"],
                                               ["я считаю", "ich meine"], ["мне кажется", "mir scheint"]],
      "Alle Wendungen sind gleichwertig. Sie unterscheiden sich im Register: по-моему ist besonders gebräuchlich im Gespräch.")
mc("Wie sagt man höflich „Ich bin anderer Meinung“?", ["Я не совсем согласен с тобой.", "Ты ничего не понимаешь!", "Это глупо.", "Я с тобой согласен."], 0,
   "не совсем согласен = nicht ganz einverstanden: eine höfliche Form des Widerspruchs.")
mc("Welche Wendung leitet eine Schlussfolgerung ein?", ["Итак, …", "Во-первых, …", "Например, …", "С одной стороны, …"], 0,
   "Итак = also / somit. Es fasst zusammen. Во-первых zählt auf, например gibt ein Beispiel.")
mc("Welcher Ausdruck beginnt eine Aufzählung von Argumenten?", ["Во-первых, …", "В заключение, …", "Наконец, …", "Итак, …"], 0,
   "Во-первых = erstens. Danach kommen во-вторых, в-третьих und наконец.")
mc("Welcher Ausdruck gehört an das Ende eines Vortrags?", ["В заключение скажу, что …", "Во-первых, …", "Начнём с того, что …", "Например, …"], 0,
   "В заключение = abschließend.")
mc("Wie sagt man „Man darf hier nicht rauchen“?", ["Здесь нельзя курить.", "Здесь нужно курить.", "Здесь можно курить.", "Здесь стоит курить."], 0,
   "нельзя + Infinitiv = man darf nicht / es ist verboten.")
mc("Wie sagt man „Man muss pünktlich sein“?", ["Нужно быть пунктуальным.", "Нельзя быть пунктуальным.", "Можно быть пунктуальным.", "Нужен быть пунктуальным."], 0,
   "нужно + Infinitiv = man muss / es ist nötig.")
mc("Was bedeutet „Стоит попробовать“?", ["Es lohnt sich, es zu probieren.", "Man darf es nicht probieren.", "Man muss es probieren.", "Er steht und probiert."], 0,
   "стоит + Infinitiv = es lohnt sich, … (auch Empfehlung).")
mc("Welche Antwort drückt Zustimmung aus?", ["Да, ты прав.", "Нет, это неправда.", "Не думаю.", "Вряд ли."], 0, "прав = du hast recht. (Mädchen: права, Plural: правы.)")
mc("Welche Antwort drückt Zweifel aus?", ["Не уверен, что это так.", "Конечно, это так.", "Совершенно верно.", "Именно так."], 0,
   "Я не уверен(а), что … = Ich bin nicht sicher, dass …")
mc("Welcher Satz begründet eine Meinung?", ["Я за это, потому что это экономит время.", "Я за это.", "Я не знаю.", "Это всё."], 0,
   "Eine Meinung wird mit „потому что“ oder „поэтому“ begründet.")
mc("Was bedeutet „Я за то, чтобы мы начали сейчас“?", ["Ich bin dafür, dass wir jetzt anfangen.", "Ich bin dagegen, dass wir jetzt anfangen.", "Ich möchte nicht anfangen.", "Wir haben schon angefangen."], 0,
   "я за = ich bin dafür; я против = ich bin dagegen.")
mc("Wie bittet man jemanden, seine Meinung zu sagen?", ["Что ты об этом думаешь?", "Что ты делаешь?", "Где ты живёшь?", "Когда ты придёшь?"], 0,
   "Что ты об этом думаешь? = Was denkst du darüber? (думать о + Präpositiv: об этом).")
mc("Mit welchem Wort antwortet man höflich auf „Спасибо за помощь!“?", ["Не за что!", "Пожалуйста, за что?", "Нет, спасибо!", "Извините!"], 0, "Не за что! = Keine Ursache!")
mc("Welche Wendung leitet einen Gegensatz ein?", ["Однако …", "Кроме того, …", "Например, …", "Итак, …"], 0, "однако = jedoch. кроме того = außerdem (Ergänzung).")
tf("„Я считаю, что …“ kann man verwenden, um eine Meinung zu äußern.", True, "Richtig: Я считаю, что школа должна начинаться позже.")
tf("Vor „что“ in „Я думаю, что …“ steht ein Komma.", True, "Richtig. Vor Nebensätzen steht im Russischen immer ein Komma.")
tf("„Нельзя“ bedeutet „man muss“.", False, "Falsch. нельзя = man darf nicht. нужно = man muss. можно = man darf.")
tf("Ein Mädchen sagt „Я согласна“, ein Junge „Я согласен“.", True, "Richtig: Kurzadjektive richten sich nach dem Geschlecht des Sprechers.")
tf("„Тем не менее“ bedeutet „deshalb“.", False, "Falsch. тем не менее = trotzdem. „Deshalb“ heißt поэтому.")
order("Bringe die Argumentation in die richtige Reihenfolge.", ["Я думаю, что школьная форма не нужна.", "Во-первых, каждый хочет выглядеть по-своему.",
                                                              "Во-вторых, форма стоит дорого.", "Итак, я против школьной формы."],
      "Thesis, erstens, zweitens, Schluss. Die Wendungen во-первых, во-вторых und итак geben dem Text eine Struktur.")
order("Bringe die Wörter in die richtige Reihenfolge: Meiner Meinung nach ist das richtig.", ["По моему", "мнению,", "это", "правильно."], "По моему мнению, это правильно.")
order("Bringe in die richtige Reihenfolge: Einerseits ist das teuer, andererseits praktisch.", ["С одной стороны,", "это дорого,", "с другой стороны,", "это практично."],
      "С одной стороны, это дорого, с другой стороны, это практично.")
ru("Sag auf Russisch: Ich bin nicht deiner Meinung.", ["Я не согласен с тобой.", "Я не согласна с тобой.", "Я с тобой не согласен.", "Я с тобой не согласна."],
   "согласен/согласна с + Instrumental: с тобой.")
ru("Sag auf Russisch: Meiner Meinung nach ist das interessant.", ["По моему мнению, это интересно.", "По-моему, это интересно.", "На мой взгляд, это интересно."],
   "по моему мнению / по-моему / на мой взгляд.")
ru("Sag auf Russisch: Du hast recht (zu einem Jungen).", ["Ты прав."], "прав = recht haben (männlich).")
multi("Welche Ausdrücke leiten eine Meinung ein?", ["Я считаю, что …", "На мой взгляд, …", "Во-первых, …", "С моей точки зрения, …", "Например, …"], [0, 1, 3],
      "Во-первых gliedert Argumente, например gibt ein Beispiel.")
free("Schreibe eine kurze Stellungnahme auf Russisch (5–6 Sätze): Soll die Schule später beginnen? Nenne deine Meinung und zwei Argumente.",
     "Я считаю, что школа должна начинаться позже. Во-первых, ученикам нужно больше спать. Во-вторых, утром многие плохо думают. С другой стороны, родители рано идут на работу. Тем не менее, я за то, чтобы школа начиналась в девять часов. В заключение скажу, что это было бы полезно для всех.",
     ["klare Meinung", "mindestens zwei Argumente mit во-первых / во-вторых", "mindestens ein Konnektor (однако, поэтому, тем не менее)", "kyrillisch geschrieben"])
# <<<END meinung


# <<<BEGIN medien
# ------------------------------------------------------------------ Medien (9/10)
TOPICS.append({"id": "medien", "name": "Medien, soziale Netzwerke und künstliche Intelligenz", "grade": "9/10"})
topic("medien")
vocab([("интернет", "Internet", []), ("сайт", "Webseite", ["Website", "Internetseite", "Seite"]), ("приложение", "App", ["Anwendung", "Applikation"]),
       ("сообщение", "Nachricht", ["Mitteilung"]), ("социальные сети", "soziale Netzwerke", ["soziale Medien", "Netzwerke"]),
       ("пользователь", "Nutzer", ["Benutzer", "Anwender"]), ("пароль", "Passwort", ["Kennwort"]), ("видео", "Video", []),
       ("газета", "Zeitung", []), ("журнал", "Zeitschrift", ["Magazin"]), ("новости", "Nachrichten", ["Neuigkeiten"]), ("реклама", "Werbung", []),
       ("скачать", "herunterladen", ["downloaden", "runterladen"]), ("искусственный интеллект", "künstliche Intelligenz", ["KI"]),
       ("личные данные", "persönliche Daten", ["Personendaten", "private Daten"]), ("безопасность", "Sicherheit", []),
       ("зависимость", "Abhängigkeit", ["Sucht"]), ("источник", "Quelle", []), ("ложная информация", "Falschinformation", ["Fake News", "falsche Information", "Desinformation"]),
       ("проверять", "überprüfen", ["prüfen", "kontrollieren"]), ("переписываться", "chatten", ["Nachrichten schreiben", "sich schreiben", "korrespondieren"]),
       ("делиться", "teilen", ["etwas teilen", "sich austauschen"]), ("искать", "suchen", []), ("телеканал", "Fernsehsender", ["Sender", "TV-Kanal"])],
      "Medien")
for q, a, ex in [("Я смотрю фильм по ___. (телевизор)", "телевизору", "смотреть по телевизору: по + Dativ bei Übertragungsmitteln."),
                 ("Мы слушаем музыку по ___. (радио)", "радио", "по радио: радио verändert sich nicht."),
                 ("Я разговариваю с бабушкой по ___. (телефон)", "телефону", "по телефону = am Telefon (по + Dativ)."),
                 ("Бен читает новости в ___. (интернет)", "интернете", "в интернете = im Internet (Präpositiv)."),
                 ("Мия пишет сообщения в ___. (чат)", "чате", "в чате: Präpositiv, Betonung auf der Endung."),
                 ("Я узнал это из ___. (газета)", "газеты", "из + Genitiv: из газеты = aus der Zeitung."),
                 ("Мы часто пользуемся ___. (телефон)", "телефоном", "пользоваться + Instrumental: телефон → телефоном."),
                 ("Лея пользуется ___. (интернет)", "интернетом", "пользоваться + Instrumental: интернет → интернетом."),
                 ("Я проверяю информацию в разных ___. (источник, Plural)", "источниках", "в + Präpositiv Plural: в источниках.")]:
    cloze(q.replace(" . (", ". ("), [[a]], ex, "Fragen: где? (в + Präpositiv), по чему? (по + Dativ), чем? (Instrumental).")
mc("Wie sagt man „Ich schreibe eine Nachricht“?", ["Я пишу сообщение.", "Я читаю сообщение.", "Я скачиваю сообщение.", "Я пишусь сообщение."], 0, "писать сообщение = eine Nachricht schreiben.")
mc("Was bedeutet „Не публикуй личные данные в интернете!“?", ["Veröffentliche keine persönlichen Daten im Internet!", "Lies keine Nachrichten im Internet!", "Kaufe nichts im Internet!", "Schreibe nicht an Freunde!"], 0,
   "публиковать = veröffentlichen; личные данные = persönliche Daten.")
mc("Welcher Rat ist vernünftig?", ["Проверяй информацию в нескольких источниках.", "Верь всему, что пишут в интернете.", "Давай всем свой пароль.", "Не читай новости никогда."], 0,
   "Wichtig bei Medien: Quellen prüfen, Daten schützen, kritisch bleiben.")
mc("Was bedeutet „Я провожу в телефоне два часа в день“?", ["Ich verbringe zwei Stunden pro Tag am Handy.", "Ich habe zwei Handys.", "Ich telefoniere zwei Minuten.", "Ich kaufe ein Handy."], 0,
   "проводить время = Zeit verbringen.")
mc("Wie sagt man auf Russisch „Das Foto ist im Netz“?", ["Фото в сети.", "Фото из сети.", "Фото к сети.", "Фото на сеть."], 0, "в сети = im Netz (Präpositiv).")
mc("Welches Wort bezeichnet ein soziales Netzwerk?", ["социальная сеть", "радиостанция", "телепрограмма", "почтовая марка"], 0, "социальная сеть = soziales Netzwerk.")
mc("Welcher Satz sagt etwas Positives über das Internet?", ["Интернет помогает быстро найти информацию.", "Интернет всегда опасен.", "В интернете нет полезного.", "Интернет делает всех глупыми."], 0,
   "Der erste Satz nennt einen Vorteil (помогает, быстро найти информацию).")
mc("Welcher Satz nennt ein Risiko?", ["Социальные сети могут вызывать зависимость.", "Интернет экономит время.", "Видео помогает учиться.", "Так можно общаться с друзьями."], 0,
   "зависимость = Abhängigkeit: ein Risiko der Mediennutzung.")
mc("Was bedeutet „К искусственному интеллекту нужно относиться критически“?", ["Man sollte künstlicher Intelligenz kritisch begegnen.", "KI ist immer falsch.", "KI ist verboten.", "KI kann alles besser."], 0,
   "относиться критически = kritisch gegenüber stehen.")
mc("Mit welchem Wort fragt man nach der Quelle? „___ вы это узнали?“", ["Откуда", "Куда", "Когда", "Почему"], 0, "Откуда вы это узнали? = Woher wissen Sie das?")
mc("Welche Form passt? „Это моя сестра, я часто пишу ___.“", ["ей", "её", "она", "ней"], 0, "писать + Dativ (jemandem schreiben): сестра → ей.")
mc("Welche Form ist richtig? „Я пишу сообщение ___.“ (dem Freund)", ["другу", "друга", "друг", "другом"], 0, "писать кому? Dativ: друг → другу.")
tf("„Газета“ und „журнал“ sind Printmedien.", True, "Richtig: Beide erscheinen gedruckt (heute oft auch online).")
tf("Auf Russisch sagt man „смотреть телевизор“ und „слушать радио“.", True, "Richtig: Man schaut Fernsehen und hört Radio.")
tf("„Новости“ ist im Russischen immer im Singular.", False, "Falsch. новости hat nur die Pluralform (Nachrichten); Singular: новость (eine Nachricht).")
tf("„Реклама“ bedeutet „Rezension“.", False, "Falsch. реклама = Werbung. Eine Rezension heißt рецензия oder отзыв.")
tf("Man sollte sein Passwort anderen nicht weitergeben.", True, "Richtig: Не говори пароль другим.")
match("Ordne die Medien ihrer Funktion zu.", [["газета", "gedruckte Nachrichten"], ["радио", "Hörfunk"], ["телевидение", "Fernsehen"], ["блог", "Online-Tagebuch"], ["мессенджер", "Chat-Programm"]],
      "Medien kann man lesen, hören oder sehen.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich lese Nachrichten im Internet.", ["Я", "читаю", "новости", "в интернете."], "Я читаю новости в интернете.")
order("Bringe in die richtige Reihenfolge: Man sollte Informationen prüfen.", ["Нужно", "проверять", "информацию", "в источниках."], "Нужно проверять информацию в источниках. нужно + Infinitiv.")
multi("Welche Wörter gehören zu den Massenmedien?", ["телевидение", "газета", "радио", "пароль", "блокнот"], [0, 1, 2], "пароль = Passwort, блокнот = Notizblock.")
ru("Sag auf Russisch: Ich benutze oft das Internet.", ["Я часто пользуюсь интернетом."], "пользоваться + Instrumental: интернет → интернетом.")
ru("Sag auf Russisch: Ich schreibe meinem Freund.", ["Я пишу другу.", "Я пишу своему другу.", "Я пишу моему другу."], "писать + Dativ.")
free("Schreibe auf Russisch 4–5 Sätze: Wie nutzt du Medien (Handy, Internet, soziale Netzwerke)? Nenne einen Vorteil und ein Risiko.",
     "Я часто пользуюсь телефоном. Я переписываюсь с друзьями и смотрю видео. Интернет помогает быстро найти информацию. Но социальные сети могут вызывать зависимость. Поэтому я считаю, что нужно ограничивать время.",
     ["Mediennutzung beschrieben", "Vorteil und Risiko", "пользоваться + Instrumental oder в/по + Fall", "kyrillisch geschrieben"])
# <<<END medien


# <<<BEGIN umwelt
# ------------------------------------------------------------------ Natur und Umwelt (9/10)
TOPICS.append({"id": "umwelt", "name": "Natur, Wetter und Umweltschutz", "grade": "9/10"})
topic("umwelt")
vocab([("природа", "Natur", []), ("окружающая среда", "Umwelt", []), ("погода", "Wetter", []), ("климат", "Klima", []), ("лес", "Wald", []),
       ("озеро", "See", []), ("гора", "Berg", []), ("дерево", "Baum", []), ("цветок", "Blume", ["Blüte"]), ("животное", "Tier", []),
       ("дождь", "Regen", []), ("снег", "Schnee", []), ("ветер", "Wind", []), ("туман", "Nebel", []), ("гроза", "Gewitter", []),
       ("мусор", "Müll", ["Abfall"]), ("загрязнение", "Verschmutzung", ["Umweltverschmutzung"]), ("охрана природы", "Naturschutz", ["Umweltschutz"]),
       ("сортировать", "sortieren", ["trennen"]), ("экономить", "sparen", ["einsparen"]), ("беречь", "schützen", ["schonen", "bewahren"]),
       ("переработка", "Recycling", ["Wiederverwertung", "Verwertung"]), ("потепление", "Erwärmung", ["Erderwärmung"]), ("заповедник", "Naturschutzgebiet", ["Reservat", "Schutzgebiet"])],
      "Natur und Umwelt")
for q, a, ex in [("Зимой ___ снег. (идти)", "идёт", "Beim Wetter sagt man: идёт дождь / идёт снег."),
                 ("Вчера весь день ___ дождь. (идти, Präteritum)", "шёл", "дождь ist maskulin: шёл дождь. Bei снег ebenso: шёл снег; bei гроза: шла."),
                 ("Сегодня сильный ___. (ветер)", "ветер", "дует ветер / сильный ветер = starker Wind."),
                 ("Сегодня очень ___. (kalt)", "холодно", "Wetterprädikativ auf -о: холодно, тепло, жарко, прохладно."),
                 ("Летом на улице ___. (heiß)", "жарко", "жарко = heiß."),
                 ("Сегодня температура ___ пять градусов. (minus)", "минус", "минус пять градусов = minus fünf Grad."),
                 ("___ мы ездим на море. (im Sommer)", "Летом", "Jahreszeiten stehen im Instrumental: летом, зимой, весной, осенью."),
                 ("___ листья жёлтые. (im Herbst)", "Осенью", "осень → осенью (Instrumental)."),
                 ("___ на улице холодно. (im Winter)", "Зимой", "зима → зимой (Instrumental)."),
                 ("___ в лесу много цветов. (im Frühling)", "Весной", "весна → весной (Instrumental)."),
                 ("Мне очень ___ . (kalt)", "холодно", "мне + Adverb drückt ein Gefühl aus: Мне холодно."),
                 ("Надо ___ мусор. (sortieren)", "сортировать", "надо + Infinitiv = man muss: надо сортировать мусор."),
                 ("Нельзя ___ мусор в лесу. (wegwerfen)", "бросать", "нельзя + unvollendeter Infinitiv: нельзя бросать мусор = man darf keinen Müll wegwerfen."),
                 ("Мы должны ___ воду. (sparen)", "экономить", "должен + Infinitiv: Мы должны экономить воду.")]:
    cloze(q.replace(" . (", ". ("), [[a, "выбрасывать"] if a == "бросать" else [a]], ex, "Achte auf die Wetterverben und -adverbien: идёт дождь, холодно, жарко.")
mc("Wie sagt man „Es regnet“?", ["Идёт дождь.", "Дождь ест.", "Дождь холодно.", "Дождь жарко."], 0, "идёт дождь (wörtlich: der Regen geht).")
mc("Wie sagt man „Es ist sonnig“?", ["Светит солнце.", "Солнце идёт.", "Солнце дует.", "Идёт солнце."], 0, "светит солнце = die Sonne scheint.")
mc("Was bedeutet „На улице пасмурно“?", ["Draußen ist es bewölkt.", "Draußen ist es sonnig.", "Draußen ist es windig.", "Draußen schneit es."], 0, "пасмурно = bewölkt, trüb.")
mc("Welche Jahreszeit ist „зима“?", ["Winter", "Sommer", "Frühling", "Herbst"], 0, "зима = Winter, весна = Frühling, лето = Sommer, осень = Herbst.")
mc("Was bedeutet „Мы бережём природу“?", ["Wir schützen die Natur.", "Wir beobachten die Natur.", "Wir zerstören die Natur.", "Wir kennen die Natur."], 0, "беречь = schützen; бережём = wir schützen.")
mc("Welcher Vorschlag hilft der Umwelt?", ["Ездить в школу на велосипеде.", "Оставлять свет включённым.", "Бросать пластик в реку.", "Не сортировать мусор."], 0,
   "Radfahren spart Energie und vermeidet Abgase.")
mc("Was bedeutet „возобновляемая энергия“?", ["erneuerbare Energie", "teure Energie", "Atomenergie", "Energieverbrauch"], 0, "возобновляемый = erneuerbar (Wind, Sonne, Wasser).")
mc("Welche Aussage über das Klima ist richtig?", ["Климат – это обычная погода в регионе за много лет.", "Климат – это погода на сегодня.", "Климат – это сорт травы.", "Климат – это прогноз на завтра."], 0,
   "Wetter = kurzfristig, Klima = langfristig.")
mc("Welcher Satz ist richtig? „Ich möchte, dass wir die Umwelt schützen.“", ["Я хочу, чтобы мы берегли природу.", "Я хочу, что мы бережём природу.", "Я хочу, чтобы мы бережём природу.", "Я хочу, чтобы мы беречь природу."], 0,
   "чтобы + Präteritumform (берегли) bei verschiedenen Subjekten.")
mc("Welche Form passt? „Бен ___ о природе.“ (заботиться, Präsens)", ["заботится", "заботиться", "заботился", "заботятся"], 0, "заботиться о + Präpositiv: er sorgt für die Natur.")
mc("Welche Präposition passt? „Мы идём ___ лес.“", ["в", "на", "из", "от"], 0, "в лес (куда? в + Akkusativ).")
mc("Welche Präposition passt? „Мы были ___ озере.“", ["на", "в", "из", "к"], 0, "на озере = am See (feste Verbindung).")
mc("Welche Präposition passt? „Они живут ___ горах.“", ["в", "на", "из", "у"], 0, "в горах = in den Bergen; aber на горе = auf dem Berg.")
tf("Beim Wetter sagt man auf Russisch „Идёт дождь“ (wörtlich: Der Regen geht).", True, "Richtig. Das Verb идти wird auch für Regen und Schnee benutzt.")
tf("„Летом“ bedeutet „im Sommer“.", True, "Richtig. Jahreszeiten als Zeitangabe stehen im Instrumental: летом, зимой, весной, осенью.")
tf("„Охрана природы“ bedeutet Umweltverschmutzung.", False, "Falsch. охрана природы = Naturschutz; загрязнение = Verschmutzung.")
tf("Ein Naturschutzgebiet heißt auf Russisch „заповедник“.", True, "Richtig. Der Baikalsee und viele andere Gebiete sind Schutzgebiete.")
tf("Der Satz „Нельзя бросать мусор“ bedeutet, dass man Müll wegwerfen soll.", False, "Falsch. нельзя = man darf nicht; Mülltrennung und Sauberkeit sind gemeint.")
match("Ordne die Wetterwörter zu.", [["идёт дождь", "es regnet"], ["идёт снег", "es schneit"], ["дует ветер", "der Wind weht"], ["светит солнце", "die Sonne scheint"], ["облачно", "bewölkt"]],
      "Viele Wetterausdrücke bestehen aus Verb + Nomen.")
match("Ordne den Monat dem Deutschen zu.", [["январь", "Januar"], ["март", "März"], ["май", "Mai"], ["сентябрь", "September"], ["декабрь", "Dezember"]],
      "Monate schreibt man klein: январь, февраль, март …")
order("Bringe die Jahreszeiten in die richtige Reihenfolge (beginne mit dem Frühling).", ["весна", "лето", "осень", "зима"], "Frühling, Sommer, Herbst, Winter.")
order("Bringe die Wörter in die richtige Reihenfolge: Wir sortieren zu Hause den Müll.", ["Мы", "дома", "сортируем", "мусор."], "Мы дома сортируем мусор.")
order("Bringe in die richtige Reihenfolge: Es ist wichtig, die Natur zu schützen.", ["Важно", "беречь", "природу."], "Важно беречь природу. Das Wort „важно“ bildet mit dem Infinitiv einen unpersönlichen Satz.")
multi("Welche Dinge gehören zum Umweltschutz?", ["сортировать мусор", "экономить воду", "ездить на велосипеде", "оставлять свет", "бросать пластик"], [0, 1, 2], "Licht anlassen und Plastik wegwerfen schaden der Umwelt.")
ru("Sag auf Russisch: Heute ist es kalt.", ["Сегодня холодно."], "холодно = kalt.")
ru("Sag auf Russisch: Im Winter schneit es.", ["Зимой идёт снег."], "зима → зимой; идёт снег.")
ru("Sag auf Russisch: Wir sparen Wasser.", ["Мы экономим воду."], "экономить + Akkusativ: вода → воду.")
free("Schreibe auf Russisch 4–5 Sätze: Welche Jahreszeit magst du am liebsten, wie ist das Wetter, und was kannst du für die Umwelt tun?",
     "Я больше всего люблю лето, потому что тепло и светит солнце. Зимой часто идёт снег. Я думаю, что нужно беречь природу. Дома мы сортируем мусор и экономим воду. Я езжу в школу на велосипеде.",
     ["Wetter und Jahreszeit beschrieben", "ein Vorschlag zum Umweltschutz mit нужно / надо / можно", "kyrillisch geschrieben"])
# <<<END umwelt


# <<<BEGIN beruf
# ------------------------------------------------------------------ Schule, Beruf, Zukunftspläne (9/10)
TOPICS.append({"id": "beruf", "name": "Berufe, Praktikum und Zukunftspläne", "grade": "9/10"})
topic("beruf")
vocab([("профессия", "Beruf", []), ("врач", "Arzt", ["Ärztin", "Mediziner"]), ("инженер", "Ingenieur", []), ("программист", "Programmierer", ["Informatiker"]),
       ("повар", "Koch", []), ("продавец", "Verkäufer", []), ("водитель", "Fahrer", ["Busfahrer", "Kraftfahrer"]), ("юрист", "Jurist", ["Rechtsanwalt", "Anwalt"]),
       ("журналист", "Journalist", []), ("архитектор", "Architekt", []), (["стажировка", "практика"], "Praktikum", ["Praxisphase"]),
       ("университет", "Universität", ["Uni"]), ("профессиональная подготовка", "Berufsausbildung", ["Ausbildung", "berufliche Ausbildung"]), ("экзамен", "Prüfung", ["Examen"]),
       ("зарплата", "Gehalt", ["Lohn", "Verdienst"]), ("резюме", "Lebenslauf", ["CV"]), ("собеседование", "Vorstellungsgespräch", ["Bewerbungsgespräch", "Interview"]),
       ("работодатель", "Arbeitgeber", []), ("коллега", "Kollege", ["Kollegin"]), ("мечтать", "träumen", ["wünschen"]), ("поступать в университет", "ein Studium aufnehmen", ["studieren", "an die Uni gehen", "sich an der Uni einschreiben", "zur Uni zugelassen werden"]),
       ("опыт", "Erfahrung", [])], "Berufe und Ausbildung")
for q, a, ex in [("Мой отец работает ___. (врач)", "врачом", "работать + Instrumental: врач → врачом."),
                 ("Я хочу стать ___. (программист)", "программистом", "стать + Instrumental: программист → программистом."),
                 ("Мия мечтает стать ___. (журналист)", "журналистом", "стать + Instrumental: журналист → журналистом."),
                 ("Бен работает ___. (повар)", "поваром", "работать + Instrumental: повар → поваром."),
                 ("Моя мама работает ___. (учительница)", "учительницей", "feminin auf -а: Instrumental -ой/-ей: учительница → учительницей."),
                 ("Раньше дедушка был ___. (инженер)", "инженером", "быть im Präteritum + Instrumental: инженер → инженером."),
                 ("Лея мечтает ___ врачом. (работать)", "работать", "мечтать + Infinitiv: Лея träumt davon, Ärztin zu werden/arbeiten."),
                 ("Я мечтаю о ___ работе. (интересный)", "интересной", "мечтать о + Präpositiv feminin: о работе, интересной."),
                 ("Мы собираемся ___ в университет. (поступить)", "поступить", "собираться + Infinitiv = vorhaben, planen."),
                 ("Я хочу ___ экзамен без ошибок. (сдать)", "сдать", "сдать экзамен = eine Prüfung bestehen (vollendet).")]:
    cloze(q, [[a]], ex, "Berufe stehen nach работать, стать und быть im Instrumental.")
mc("Welcher Satz ist richtig? „Mia möchte Ärztin werden.“", ["Мия хочет стать врачом.", "Мия хочет стать врач.", "Мия хочет быть врач.", "Мия хочет врачом."], 0,
   "стать + Instrumental: врач → врачом. Auch für Frauen oft in der männlichen Form.")
mc("Welcher Satz ist richtig? „Mein Vater arbeitet als Ingenieur.“", ["Мой отец работает инженером.", "Мой отец работает инженер.", "Мой отец работает в инженер.", "Мой отец работает инженера."], 0,
   "работать + Instrumental: инженер → инженером.")
mc("Welche Form passt? „Он хочет стать ___.“ (Lehrer)", ["учителем", "учитель", "учителя", "учителю"], 0, "Nach стать steht der Instrumental: учитель → учителем.")
mc("Was bedeutet „У меня практика в больнице“?", ["Ich mache ein Praktikum im Krankenhaus.", "Ich bin im Krankenhaus krank.", "Ich arbeite nie.", "Ich habe Ferien."], 0, "практика = Praktikum; в больнице = im Krankenhaus.")
mc("Wie bewirbt man sich formell in einem Brief? Anrede für eine unbekannte Frau:", ["Уважаемая госпожа …!", "Привет, …!", "Эй, …!", "Дорогая подруга!"], 0,
   "В официальном письме: Уважаемый господин …! / Уважаемая госпожа …!")
mc("Welche Schlussformel passt zu einem formellen Brief?", ["С уважением,", "Пока!", "Целую,", "До скорого!"], 0, "С уважением = mit freundlichen Grüßen.")
mc("Welches Pronomen benutzt man im formellen Brief?", ["Вы (groß geschrieben)", "ты", "они", "он"], 0, "Im Brief an eine Person schreibt man höflich Вы / Вас / Вам groß.")
mc("Was bedeutet „Я хочу поступить в университет“?", ["Ich möchte an einer Universität studieren (aufgenommen werden).", "Ich habe die Universität abgeschlossen.", "Ich unterrichte an der Universität.", "Die Universität ist teuer."], 0, "поступить в университет = sich erfolgreich bewerben, zum Studium zugelassen werden.")
mc("Welcher Beruf passt? „Er repariert Autos.“", ["механик", "повар", "журналист", "архитектор"], 0, "механик = Mechaniker.")
mc("Welcher Beruf passt? „Sie schreibt Artikel für eine Zeitung.“", ["журналист(ка)", "водитель", "продавец", "повар"], 0, "журналист = Journalist.")
mc("Welcher Beruf passt? „Er entwirft Gebäude.“", ["архитектор", "юрист", "повар", "врач"], 0, "архитектор = Architekt.")
mc("Welche Frage stellt der Arbeitgeber im Bewerbungsgespräch?", ["Почему вы хотите работать у нас?", "Какая сегодня погода?", "Сколько стоит билет?", "Где находится вокзал?"], 0, "Typische Frage: Warum möchten Sie bei uns arbeiten?")
mc("Wie antwortet man höflich auf die Frage nach den Stärken?", ["Я ответственный и общительный человек.", "Не знаю.", "Мне всё равно.", "Это не ваше дело."], 0, "ответственный = verantwortungsbewusst; общительный = kontaktfreudig.")
tf("Nach „работать“ steht der Beruf im Instrumental: Он работает учителем.", True, "Richtig: учитель → учителем.")
tf("Berufsbezeichnungen haben im Russischen immer eine eigene weibliche Form.", False, "Falsch. Bei врач, инженер, программист ist die männliche Form üblich, auch für Frauen. Mit учительница, актриса gibt es weibliche Formen.")
tf("Im formellen Brief schreibt man „Вы“ mit großem Anfangsbuchstaben.", True, "Richtig: Вы, Вас, Вам zeigen Höflichkeit gegenüber einer Einzelperson.")
tf("„Зарплата“ bedeutet „Lebenslauf“.", False, "Falsch. зарплата = Gehalt. Lebenslauf heißt резюме.")
tf("Man kann in Russland bis zur 11. Klasse zur Schule gehen.", True, "Richtig. Die allgemeine Schulbildung dauert bis zur 11. Klasse.")
match("Ordne die Berufe zu.", [["врач", "Arzt"], ["повар", "Koch"], ["водитель", "Fahrer"], ["юрист", "Jurist"], ["продавец", "Verkäufer"]],
      "Diese Berufsbezeichnungen sind männlich, werden aber oft auch für Frauen benutzt.")
match("Ordne die Wörter aus der Arbeitswelt zu.", [["резюме", "Lebenslauf"], ["собеседование", "Vorstellungsgespräch"], ["стажировка", "Praktikum"], ["зарплата", "Gehalt"], ["опыт", "Erfahrung"]],
      "Wichtige Wörter für Bewerbung und Praktikum.")
order("Bringe die Schritte einer Bewerbung in die richtige Reihenfolge.", ["Я нашёл объявление.", "Я написал резюме.", "Я пошёл на собеседование.", "Мне сказали, что я принят."],
      "Anzeige finden, Lebenslauf schreiben, Gespräch, Zusage.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich möchte Informatiker werden.", ["Я", "хочу", "стать", "программистом."], "Я хочу стать программистом.")
order("Bringe in die richtige Reihenfolge: Ein Praktikum ist eine gute Erfahrung.", ["Практика", "–", "это", "хороший", "опыт."], "Практика – это хороший опыт.")
multi("Welche Wörter nennen Berufe?", ["врач", "повар", "стол", "архитектор", "карандаш"], [0, 1, 3], "стол = Tisch, карандаш = Bleistift.")
ru("Sag auf Russisch: Mein Bruder möchte Koch werden.", ["Мой брат хочет стать поваром."], "стать + Instrumental: повар → поваром.")
ru("Sag auf Russisch: Ich mache ein Praktikum.", ["У меня практика.", "Я прохожу практику.", "Я на практике.", "Я прохожу стажировку.", "У меня стажировка."], "Praktikum: практика / стажировка.")
free("Schreibe auf Russisch 4–6 Sätze: Welchen Beruf möchtest du später ausüben oder welches Praktikum würdest du gern machen? Nenne Gründe.",
     "Я хочу стать врачом, потому что мне нравится помогать людям. Для этого нужно хорошо учиться и поступить в университет. Сейчас я хочу сделать практику в больнице. Я думаю, что это интересный опыт.",
     ["Beruf im Instrumental nach стать/работать", "Begründung mit потому что", "Plan mit хотеть/собираться", "kyrillisch geschrieben"])
# <<<END beruf


# <<<BEGIN kultur
# ------------------------------------------------------------------ Kunst, Kultur und Feste (9/10)
TOPICS.append({"id": "kultur", "name": "Kunst, Literatur, Musik und Feste", "grade": "9/10"})
topic("kultur")
vocab([("литература", "Literatur", []), ("писатель", "Schriftsteller", ["Autor", "Dichter"]), ("поэт", "Dichter", ["Lyriker"]), ("роман", "Roman", []),
       ("стихотворение", "Gedicht", []), ("сказка", "Märchen", []), ("композитор", "Komponist", []), ("балет", "Ballett", []), ("картина", "Gemälde", ["Bild"]),
       ("художник", "Maler", ["Künstler"]), ("выставка", "Ausstellung", []), ("театр", "Theater", []), ("спектакль", "Aufführung", ["Theaterstück", "Vorstellung"]),
       ("праздник", "Fest", ["Feiertag", "Feier"]), ("подарок", "Geschenk", []), ("ёлка", "Tannenbaum", ["Weihnachtsbaum", "Neujahrsbaum", "Tanne"]),
       ("Новый год", "Neujahr", ["Silvester", "das neue Jahr"]), ("Рождество", "Weihnachten", []), ("поздравлять", "gratulieren", ["beglückwünschen"]),
       ("традиция", "Tradition", []), ("обычай", "Brauch", ["Sitte"]), ("гостеприимный", "gastfreundlich", ["gastfreundschaftlich"]), ("угощать", "bewirten", ["einladen", "bewirten, anbieten", "anbieten"])],
      "Kunst, Kultur und Feste")
match("Ordne die Werke ihren Schöpfern zu.", [["Евгений Онегин", "Alexander Puschkin"], ["Война и мир", "Lew Tolstoi"], ["Преступление и наказание", "Fjodor Dostojewski"],
                                              ["Вишнёвый сад", "Anton Tschechow"], ["Лебединое озеро", "Pjotr Tschaikowski"]],
      "Puschkin (Versroman), Tolstoi (Roman), Dostojewski (Roman), Tschechow (Theaterstück), Tschaikowski (Ballett).")
match("Ordne die Kulturorte ihrer Stadt zu.", [["Большой театр", "Moskau"], ["Эрмитаж", "Sankt Petersburg"], ["Вартбург", "Eisenach"], ["Цвингер", "Dresden"]],
      "Das Bolschoi-Theater steht in Moskau, die Eremitage in Sankt Petersburg, die Wartburg in Thüringen, der Zwinger in Dresden.")
match("Ordne die Feste dem Datum zu.", [["Новый год", "31. Dezember / 1. Januar"], ["Рождество (православное)", "7. Januar"], ["Международный женский день", "8. März"], ["День знаний", "1. September"]],
      "In Russland wird Neujahr stärker gefeiert als Weihnachten; das orthodoxe Weihnachtsfest ist am 7. Januar.")
match("Ordne die Speisen zu.", [["пирожок", "gefülltes Teiggebäck"], ["окрошка", "kalte Suppe mit Kwas"], ["гречневая каша", "Buchweizenbrei"], ["оливье", "Salat mit Mayonnaise zu Neujahr"], ["блин", "dünner Pfannkuchen"]],
      "Russische Küche: oft Suppen, Brei, Teigspeisen und Salate.")
mc("Wer schrieb den Versroman „Евгений Онегин“?", ["Alexander Puschkin", "Lew Tolstoi", "Anton Tschechow", "Maxim Gorki"], 0, "Puschkin (1799–1837) gilt als Begründer der modernen russischen Literatursprache.")
mc("Welches Ballett stammt von Pjotr Tschaikowski?", ["Der Nussknacker", "Romeo und Julia (von Prokofjew)", "Der Feuervogel (von Strawinsky)", "Sylvia (von Delibes)"], 0,
   "Tschaikowski schrieb Schwanensee, Dornröschen und Der Nussknacker. Die anderen Beispiele stammen von anderen Komponisten.")
mc("Wer ist Baba Jaga?", ["eine Hexe aus russischen Märchen", "eine Prinzessin", "eine Köchin", "ein Zar"], 0, "Баба-Яга lebt im Märchen in einer Hütte auf Hühnerbeinen.")
mc("Was ist der „Колобок“?", ["ein rundes Brötchen aus einem Märchen, das davonrollt", "ein Fluss", "eine Stadt", "ein Instrument"], 0, "Колобок ist eine bekannte Märchenfigur: ein rundes Gebäck, das vor Tieren davonrollt.")
mc("Was gehört zu Neujahr in Russland?", ["Дед Мороз und Снегурочка", "Osterhase und Eier", "Heilige Drei Könige", "Nikolausstiefel"], 0, "Дед Мороз (Väterchen Frost) und seine Enkelin Снегурочка bringen Geschenke.")
mc("Wann feiert die russisch-orthodoxe Kirche Weihnachten?", ["am 7. Januar", "am 24. Dezember", "am 6. Dezember", "am 1. Mai"], 0, "Die orthodoxe Kirche richtet sich nach dem julianischen Kalender: Weihnachten am 7. Januar.")
mc("Was isst man zur Масленица?", ["блины", "мороженое", "пельмени", "хлеб с колбасой"], 0, "Blinis sind die traditionelle Speise der Butterwoche (Масленица).")
mc("Was ist ein „самовар“?", ["ein Gefäß zum Teekochen", "ein Musikinstrument", "ein Kleidungsstück", "ein Auto"], 0, "Der Samowar erhitzt Wasser für Tee; Teetrinken ist ein wichtiger Teil der Gastfreundschaft.")
mc("Welches Instrument gehört zur russischen Volksmusik?", ["балалайка", "саксофон", "банджо", "волынка"], 0, "Die Balalaika ist ein dreisaitiges Zupfinstrument mit dreieckigem Korpus.")
mc("Wie sagt man auf Russisch „Frohe Weihnachten“?", ["С Рождеством!", "С днём рождения!", "С Новым годом!", "С праздником!"], 0, "С Рождеством! (Mit Weihnachten). С Новым годом! = Frohes neues Jahr.")
mc("Welche Formel sagt man zum Geburtstag?", ["С днём рождения!", "С Рождеством!", "С Новым годом!", "С Пасхой!"], 0, "С днём рождения! = Alles Gute zum Geburtstag.")
mc("Wie sagt man „Prost!“ beim Anstoßen?", ["За здоровье!", "Приятного аппетита!", "Спокойной ночи!", "До свидания!"], 0, "За здоровье! = Auf die Gesundheit!")
mc("Was bedeutet „Хлеб да соль!“?", ["Ein traditioneller Gruß an Tisch und Gäste (Brot und Salz).", "Ein Kochrezept.", "Ein Schimpfwort.", "Ein Lied."], 0, "Brot und Salz stehen traditionell für Gastfreundschaft.")
mc("Du kommst zu einer Familie zu Besuch. Was sagt die Gastgeberin, wenn du in die Wohnung kommst?", ["Проходите, пожалуйста!", "До свидания!", "Спокойной ночи!", "Не за что!"], 0, "Проходите, пожалуйста! = Kommen Sie bitte herein!")
mc("Wie nennt man ein Theaterstück im Russischen?", ["пьеса", "стихотворение", "газета", "сказка"], 0, "пьеса = Theaterstück; Tschechow schrieb пьесы.")
mc("Was kann man in einer „Третьяковская галерея“ sehen?", ["Gemälde", "Flugzeuge", "Tiere", "Autos"], 0, "Die Tretjakow-Galerie in Moskau zeigt vor allem russische Kunst.")
tf("Ein „пирожок“ ist ein kleines gefülltes Gebäck.", True, "Richtig. Pirogi und Pirozhki werden mit Kohl, Kartoffeln, Fleisch oder Obst gefüllt.")
tf("Lew Tolstoi schrieb „Война и мир“.", True, "Richtig: Der Roman erschien im 19. Jahrhundert.")
tf("„Чебурашка“ ist eine bekannte Zeichentrickfigur.", True, "Richtig. Die Figur geht auf ein Kinderbuch von Eduard Uspenski zurück.")
tf("In Russland ist Silvester wichtiger als Weihnachten.", True, "Richtig. Neujahr mit Tannenbaum, Geschenken und Feuerwerk ist das wichtigste Familienfest.")
tf("„Я люблю театр“ bedeutet „Ich liebe das Kino“.", False, "Falsch. театр = Theater, кино = Kino.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich gratuliere dir zum Geburtstag.", ["Я", "поздравляю", "тебя", "с днём рождения!"], "Я поздравляю тебя с днём рождения! поздравлять кого с чем?")
order("Bringe die Einladung zum Geburtstag in die richtige Reihenfolge.", ["Привет! Приходи ко мне на день рождения!", "Спасибо за приглашение! Когда?", "В субботу в шесть часов.", "Хорошо, я приду."],
      "Einladung, Dank, Zeit, Zusage.")
order("Bringe die Wörter in die richtige Reihenfolge: Mia liest gern Märchen.", ["Мия", "любит", "читать", "сказки."], "Мия любит читать сказки.")
multi("Welche Wörter gehören zu Neujahr?", ["ёлка", "подарки", "Дед Мороз", "блины"], [0, 1, 2], "блины gehören eher zur Масленица.")
cloze("Я люблю читать ___. (Gedichte)", [["стихи", "стихотворения"]], "стихи = Gedichte (Plural).")
cloze("Мы поздравляем маму ___ 8 марта. (mit dem Frauentag: с)", [["с"]], "поздравлять кого с чем: поздравляю тебя с праздником.")
cloze("Мия пригласила нас ___ день рождения. (auf: на)", [["на"]], "пригласить на + Akkusativ: на день рождения.")
cloze("Он подарил мне ___. (книга)", [["книгу"]], "подарить + Akkusativ: книга → книгу.")
cloze("Я подарю ___ цветы. (мама)", [["маме"]], "подарить + Dativ: маме.")
ru("Wünsche auf Russisch: Alles Gute zum Geburtstag!", ["С днём рождения!"], "С днём рождения! Der Instrumental/Genitivform: с днём.")
ru("Wünsche auf Russisch: Frohes neues Jahr!", ["С Новым годом!"], "С Новым годом! (Instrumental).")
ru("Schreib das Wort „Märchen“ auf Russisch.", ["сказка"], "сказка = Märchen.")
free("Schreibe auf Russisch 4–5 Sätze über ein Fest, das du gern feierst: Wann, mit wem, was isst man, welche Geschenke gibt es?",
     "Я люблю Новый год. Мы празднуем его дома с семьёй. У нас есть ёлка, и мы дарим друг другу подарки. Мама готовит салат и торт. Мы поздравляем друг друга и желаем счастья.",
     ["Fest benannt und beschrieben", "поздравлять / дарить richtig verwendet", "kyrillisch geschrieben"])
# <<<END kultur


# <<<BEGIN geografie
# ------------------------------------------------------------------ Geografie, Städte und Persönlichkeiten (9/10)
TOPICS.append({"id": "geografie", "name": "Geografie, Städte und bedeutende Persönlichkeiten", "grade": "9/10"})
topic("geografie")
vocab([("страна", "Land", ["Staat"]), ("столица", "Hauptstadt", []), ("граница", "Grenze", []), ("территория", "Gebiet", ["Territorium", "Fläche"]), ("море", "Meer", []),
       ("река", "Fluss", []), ("озеро", "See", []), ("горы", "Gebirge", ["Berge"]), ("равнина", "Ebene", []), ("тайга", "Taiga", []), ("степь", "Steppe", []),
       ("остров", "Insel", []), ("население", "Bevölkerung", ["Einwohner"]), ("жители", "Einwohner", ["Bewohner"]), ("достопримечательность", "Sehenswürdigkeit", []),
       ("путешествие", "Reise", []), ("турист", "Tourist", []), ("экскурсия", "Führung", ["Ausflug", "Exkursion"]), ("памятник", "Denkmal", ["Monument"]),
       ("крепость", "Festung", []), ("метро", "U-Bahn", ["Metro"]), ("учёный", "Wissenschaftler", ["Gelehrter", "Forscher"]), ("изобретатель", "Erfinder", [])],
      "Geografie und Reisen")
match("Ordne die Stadt dem Land zu.", [["Москва", "Russland"], ["Минск", "Belarus"], ["Астана", "Kasachstan"], ["Тбилиси", "Georgien"], ["Ереван", "Armenien"]],
      "Das sind Hauptstädte von Staaten, in denen Russisch oft als Verkehrssprache verstanden wird.")
match("Ordne die Sehenswürdigkeit dem Ort zu.", [["Красная площадь", "Moskau"], ["Эрмитаж", "Sankt Petersburg"], ["Байкал", "Sibirien"], ["Золотое кольцо", "Zentralrussland"]],
      "Der Rote Platz liegt in Moskau, die Eremitage in Sankt Petersburg, der Baikalsee in Sibirien, der Goldene Ring umfasst alte Städte um Moskau.")
match("Ordne die Persönlichkeit ihrer Leistung zu.", [["Юрий Гагарин", "erster Mensch im Weltraum (1961)"], ["Дмитрий Менделеев", "Periodensystem der Elemente"],
                                                      ["Михаил Ломоносов", "Gründer der Moskauer Universität (1755)"], ["Валентина Терешкова", "erste Frau im All (1963)"],
                                                      ["Пётр Первый", "Gründer von Sankt Petersburg (1703)"]],
      "Wichtige Persönlichkeiten aus Wissenschaft, Raumfahrt und Geschichte.")
match("Ordne die Landschaft dem Namen zu.", [["Урал", "Gebirge zwischen Europa und Asien"], ["Волга", "längster Fluss Europas"], ["Байкал", "tiefster See der Erde"], ["Сибирь", "großer Teil Nordasiens"]],
      "Der Ural gilt als traditionelle Grenze zwischen Europa und Asien.")
for q, a, ex in [("Столица России – ___.", "Москва", "Hauptstadt ist Москва."),
                 ("Самая длинная река Европы – ___.", "Волга", "Die Wolga ist etwa 3530 km lang."),
                 ("Самое глубокое озеро мира – ___.", "Байкал", "Baikal: über 1600 m tief."),
                 ("Санкт-Петербург стоит на реке ___.", "Неве", "Die Stadt liegt an der Newa: на Неве (Präpositiv)."),
                 ("Юрий Гагарин полетел в космос в ___ году. (1961)", "1961", "Am 12. April 1961 flog Gagarin als erster Mensch ins All."),
                 ("Санкт-Петербург основал Пётр ___. (Erster)", "Первый", "Пётр Первый (Peter I., Peter der Große) gründete die Stadt 1703."),
                 ("Мы едем на ___ в Санкт-Петербург. (Zug)", "поезде", "ехать на поезде (на + Präpositiv)."),
                 ("Москва – ___ город России. (der größte)", "самый большой", "самый большой = der größte; die Stadt hat mehr als zehn Millionen Einwohner."),
                 ("В Москве есть ___. (Metro: метро)", "метро", "метро bleibt unverändert; Moskauer Metro-Stationen sind berühmt.")]:
    cloze(q, [[a]], ex, "Kenne die wichtigsten geografischen Fakten.")
mc("Auf welchen Kontinenten liegt Russland?", ["in Europa und Asien", "nur in Afrika", "nur in Südamerika", "in Australien"], 0,
   "Russland erstreckt sich über Osteuropa und Nordasien; der Ural trennt traditionell die beiden Teile.")
mc("Wie viele Zeitzonen hat Russland?", ["11", "2", "5", "20"], 0, "Russland hat 11 Zeitzonen und ist das flächengrößte Land der Erde.")
mc("Was ist die „Транссибирская магистраль“?", ["die Transsibirische Eisenbahn", "ein Fluss in Sibirien", "ein Gebirge", "ein Flughafen"], 0, "Die Transsibirische Eisenbahn verbindet Moskau mit Wladiwostok (rund 9300 km).")
mc("Wo liegt „Байкал“?", ["in Sibirien", "in Moskau", "am Schwarzen Meer", "im Ural"], 0, "Der Baikalsee in Südsibirien enthält etwa ein Fünftel des Süßwassers der Erde (an der Oberfläche).")
mc("Welche Städte gehören zum „Золотое кольцо“ (Goldenen Ring)?", ["Суздаль und Владимир", "Мурманск und Якутск", "Сочи und Казань", "Новосибирск und Омск"], 0,
   "Der Goldene Ring ist eine Touristenroute durch alte Städte nordöstlich von Moskau, darunter Susdal und Wladimir.")
mc("Welche Stadt liegt am Schwarzen Meer und ist ein beliebter Urlaubsort?", ["Сочи", "Новосибирск", "Якутск", "Мурманск"], 0, "Sotschi liegt am Schwarzen Meer in Südrussland.")
mc("Wie sagt man „Ich möchte eine Stadtführung machen“?", ["Я хочу пойти на экскурсию по городу.", "Я хочу купить город.", "Я хочу жить экскурсия.", "Я хочу экскурсии город."], 0,
   "экскурсия по городу = Stadtrundgang (по + Dativ).")
mc("Was bedeutet „Где находится музей?“", ["Wo befindet sich das Museum?", "Wann öffnet das Museum?", "Wie teuer ist das Museum?", "Wer ist im Museum?"], 0, "находиться = sich befinden.")
mc("Welche Frage stellt man im Tourismusbüro?", ["Сколько стоит экскурсия?", "Где мой рюкзак?", "Как тебя зовут?", "Сколько тебе лет?"], 0, "Сколько стоит …? = Wie viel kostet …?")
mc("Welches Wort bezeichnet „Touristin“?", ["туристка", "турист", "туристы", "туристов"], 0, "туристка = weiblich. Plural: туристы.")
mc("Wer entwickelte das Periodensystem?", ["Dmitri Mendelejew", "Albert Einstein", "Marie Curie", "Isaac Newton"], 0, "Mendelejew (1834–1907) ordnete 1869 die Elemente.")
mc("Was verbindet Walentina Tereschkowa mit dem Weltraum?", ["Sie war die erste Frau im All.", "Sie baute die erste Rakete.", "Sie entdeckte den Mars.", "Sie landete auf dem Mond."], 0, "1963 flog sie mit Wostok 6.")
tf("Russland ist flächenmäßig das größte Land der Erde.", True, "Richtig. Die Fläche beträgt über 17 Millionen km².")
tf("Moskau liegt an der Newa.", False, "Falsch. Moskau liegt an der Moskwa. An der Newa liegt Sankt Petersburg.")
tf("Der Ural gilt traditionell als Grenze zwischen Europa und Asien.", True, "Richtig.")
tf("Die Wolga fließt in die Ostsee.", False, "Falsch. Die Wolga mündet ins Kaspische Meer.")
tf("Sankt Petersburg wurde 1703 gegründet.", True, "Richtig. Der Gründer war Zar Peter I.")
order("Bringe die Wörter in die richtige Reihenfolge: Wir fahren mit dem Zug nach Moskau.", ["Мы", "едем", "в Москву", "на поезде."], "Мы едем в Москву на поезде.")
order("Bringe die Stationen in die richtige Reihenfolge einer Reise: Berlin – Moskau – Sankt Petersburg.", ["Берлин", "Москва", "Санкт-Петербург"], "Eine mögliche Reiseroute von West nach Nordwest über Moskau.")
order("Bringe die Wörter in die richtige Reihenfolge: Ich war in Sankt Petersburg im Museum.", ["Я", "был", "в музее", "в Санкт-Петербурге."], "Я был в музее в Санкт-Петербурге.")
multi("Welche Städte liegen in Russland?", ["Москва", "Казань", "Новосибирск", "Минск", "Астана"], [0, 1, 2], "Минск ist die Hauptstadt von Belarus, Астана die von Kasachstan.")
ru("Schreib den russischen Namen für „Sankt Petersburg“.", ["Санкт-Петербург"], "Санкт-Петербург, im Alltag oft kurz Питер.")
ru("Schreib den russischen Namen für den Fluss „Wolga“.", ["Волга"], "Волга – längster Fluss Europas.")
ru("Frage auf Russisch: Wo ist der Rote Platz?", ["Где находится Красная площадь?", "Где Красная площадь?"], "Где находится …? oder kürzer: Где …?")
free("Schreibe auf Russisch 4–5 Sätze über eine Stadt oder Region im postsowjetischen Raum, die du gern besuchen würdest (Lage, Sehenswürdigkeiten, Grund).",
     "Я хочу поехать в Санкт-Петербург. Это красивый город на реке Неве. Там есть Эрмитаж и много мостов. Я думаю, что это интересно, потому что я люблю искусство. Туда можно поехать на поезде.",
     ["Stadt benannt und beschrieben", "Sehenswürdigkeiten", "Begründung", "kyrillisch geschrieben"])
# <<<END geografie































































# <<<BEGIN partizip
TOPICS.append({"id": "partizip", "name": "Partizipien und Partizipialkonstruktionen", "grade": "11/12"})
topic("partizip")
PZ_H = "Erst Aktiv oder Passiv, dann Zeitstufe: Das Suffix verrät die Form."
for q, a, ex in [
    ("Девочка, ___ книгу, сидит у окна. (читать, Partizip Präsens Aktiv, weiblich)", "читающая", "читать (I): читают → читающ-: читающая. Das Partizip richtet sich nach девочка (weiblich, Nominativ)."),
    ("Студент, ___ в библиотеке, готовится к экзамену. (работать, männlich)", "работающий", "работают → работающий (I-Konjugation: -ющ-)."),
    ("Люди, ___ в этом доме, очень дружные. (жить, Plural)", "живущие", "живут → живущие. Bei der I-Konjugation steht -ущ-/-ющ-."),
    ("Ребёнок, ___ музыку, улыбается. (слушать, männlich)", "слушающий", "слушают → слушающий."),
    ("Учитель, ___ новую тему, пишет на доске. (объяснять, männlich)", "объясняющий", "объясняют → объясняющий."),
    ("Мальчик, ___ у окна, — мой друг. (стоять, männlich)", "стоящий", "стоять gehört zur II-Konjugation: стоят → стоящий (-ящ-)."),
    ("Девочка, ___ по улице, поёт. (идти, weiblich)", "идущая", "идти (I): идут → идущая."),
    ("Ученик, ___ из Москвы, рассказал о поездке. (вернуться, Partizip Präteritum Aktiv, männlich)", "вернувшийся", "Das Partizip Präteritum Aktiv hat -вш-; bei reflexiven Verben bleibt -ся: вернувшийся."),
    ("Девочка, ___ письмо, улыбается. (получить, Partizip Präteritum Aktiv, weiblich)", "получившая", "получить → получивший, получившая (-вш- nach Vokal)."),
    ("Автор, ___ эту книгу, живёт в Санкт-Петербурге. (написать, männlich)", "написавший", "написать → написавший (Suffix -вш-)."),
    ("Студенты, ___ экзамен, радуются. (сдать, Plural)", "сдавшие", "сдать → сдавший, Plural сдавшие."),
    ("Письмо, ___ вчера, лежит на столе. (написать, Partizip Präteritum Passiv, Neutrum)", "написанное", "письмо ist Neutrum: написанное (Suffix -нн-)."),
    ("Книга, ___ Мией, очень интересная. (прочитать, Partizip Präteritum Passiv, weiblich)", "прочитанная", "прочитать → прочитанный, прочитанная. Der Handelnde steht im Instrumental: Мией."),
    ("Картина, ___ известным художником, висит в музее. (нарисовать, weiblich)", "нарисованная", "Verben auf -ать/-ять bilden das Partizip mit -нн-: нарисованная."),
    ("Дом, ___ в прошлом году, очень красивый. (построить, männlich)", "построенный", "Verben auf -ить bilden das Partizip mit -енн-: построенный."),
    ("Окно, ___ ветром, скрипит. (открыть, Neutrum)", "открытое", "Verben auf -ыть bilden das Partizip mit -т-: открытое."),
    ("Дверь, ___ на ключ, не открывается. (закрыть, weiblich)", "закрытая", "закрыть → закрытый, закрытая (Suffix -т-)."),
    ("Проблема, ___ нашим классом, важна для всех. (обсуждать, Partizip Präsens Passiv, weiblich)", "обсуждаемая", "Das Partizip Präsens Passiv hat -ем-/-им-: обсуждаемая. Es kommt fast nur bei unvollendeten Verben vor."),
    ("Это мой ___ певец. (любить, Partizip Präsens Passiv, männlich: Lieblings-)", "любимый", "любимый (von любить) ist zum Adjektiv geworden: Lieblings-."),
]:
    cloze(q, [[a]], ex, PZ_H)
for q, a, ex in [
    ("Дом ___ в 1990 году. (построить, Kurzform, männlich)", "построен", "Die Kurzform des Partizips hat keinen Kasus und steht als Prädikat: дом построен."),
    ("Книга ___ известным писателем. (написать, Kurzform, weiblich)", "написана", "Kurzform weiblich: написана."),
    ("Магазин ___ на ремонт. (закрыть, Kurzform, männlich)", "закрыт", "Kurzform männlich: закрыт (ohne Endung)."),
    ("Окна ___. (открыть, Kurzform, Plural)", "открыты", "Kurzform Plural: открыты."),
]:
    cloze(q, [[a]], ex, "Die Kurzform wird wie eine Kurzform des Adjektivs gebildet: ohne Endung, -а, -о, -ы.")
mc("Welches Suffix kennzeichnet das Partizip Präsens Aktiv bei Verben der I-Konjugation?", ["-ущ-/-ющ-", "-ащ-/-ящ-", "-вш-/-ш-", "-нн-/-енн-"], 0, "I-Konjugation: -ущ-/-ющ- (читающий). II-Konjugation: -ащ-/-ящ- (говорящий).")
mc("Welches Suffix kennzeichnet das Partizip Präsens Aktiv bei Verben der II-Konjugation?", ["-ащ-/-ящ-", "-ущ-/-ющ-", "-ем-/-им-", "-т-"], 0, "говорить → говорящий, спать → спящий.")
mc("Welches Suffix zeigt das Partizip Präteritum Aktiv?", ["-вш-/-ш-", "-ущ-/-ющ-", "-ем-/-им-", "-енн-"], 0, "написавший, принёсший: Zeit Vergangenheit, Handelnder ist das Bezugswort.")
mc("Welche Suffixe bilden das Partizip Präteritum Passiv?", ["-нн-, -енн-, -т-", "-вш-, -ш-", "-ущ-, -ющ-", "-ем-, -им-"], 0, "Beispiele: прочитанный, построенный, открытый.")
mc("Welche Form passt? „Я вижу девочку, ___ книгу.“ (читать, Akkusativ)", ["читающую", "читающая", "читающей", "читающим"], 0, "Das Partizip stimmt in Genus, Zahl und Kasus mit девочку überein: Akkusativ Singular weiblich → читающую.")
mc("Wodurch lässt sich „который“ im Relativsatz „Девочка, которая читает книгу, …“ ersetzen?", ["Девочка, читающая книгу, …", "Девочка, читавшая книгу, …", "Девочка, читаемая книгу, …", "Девочка, читая книгу, …"], 0, "Gleichzeitig, Aktiv, weiblich Nominativ: читающая. читая wäre ein unveränderliches Adverbialpartizip.")
mc("Welcher Satz ist richtig gezeichnet? Die Partizipialgruppe steht nach dem Bezugswort.", ["Книга, написанная Леей, лежит на столе.", "Книга написанная Леей лежит на столе.", "Книга, написанная Леей лежит на столе.", "Книга написанная Леей, лежит на столе."], 0, "Eine Partizipialgruppe nach dem Bezugswort wird von Kommas eingeschlossen.")
mc("Welcher Satz ist richtig gezeichnet? Die Partizipialgruppe steht vor dem Bezugswort.", ["Написанное Леей письмо лежит на столе.", "Написанное Леей, письмо лежит на столе.", "Написанное, Леей письмо лежит на столе.", "Написанное Леей письмо, лежит на столе."], 0, "Steht die Partizipialgruppe vor dem Bezugswort, setzt man keine Kommas.")
mc("Welches Partizip gehört zum vollendeten Verb „решить“ (Passiv, männlich)?", ["решённый", "решающий", "решаемый", "решивший"], 0, "решить → решённый (Passiv Präteritum). решающий ist Aktiv Präsens (vom Verb решать).")
mc("Was unterscheidet das Partizip vom Adverbialpartizip?", ["Das Partizip richtet sich nach dem Bezugswort, das Adverbialpartizip ist unveränderlich.", "Das Partizip ist unveränderlich, das Adverbialpartizip wird dekliniert.", "Beide verändern sich nach Genus und Kasus.", "Es gibt keinen Unterschied."], 0, "читающий мальчик, читающая девочка – aber immer читая (unveränderlich).")
mc("Welches Partizip gehört zu „писать“ (Präsens Aktiv, männlich)?", ["пишущий", "писающий", "писавший", "писанный"], 0, "я пишу, они пишут → пишущий (Konsonantenwechsel der Verbform bleibt).")
tf("Das Partizip Präsens Passiv wird meist von vollendeten Verben gebildet.", False, "Falsch. Es wird fast nur von unvollendeten Verben gebildet (читаемый, любимый).")
tf("Die Kurzform des Partizips Passiv wird nicht dekliniert.", True, "Richtig. Sie hat nur Genus und Zahl: построен, построена, построено, построены.")
tf("Ein Partizip stimmt mit seinem Bezugswort in Genus, Zahl und Kasus überein.", True, "Richtig, es verhält sich wie ein Adjektiv.")
tf("In „Книга, прочитанная Мией, …“ steht Мией im Genitiv.", False, "Falsch. Der Handelnde beim Passivpartizip steht im Instrumental.")
tf("Reflexive Verben verlieren im Partizip das -ся.", False, "Falsch. Das -ся bleibt immer, auch nach Vokal: вернувшийся, учащийся.")
match("Ordne dem Verb das Partizip Präsens Aktiv (männlich) zu.", [["делать", "делающий"], ["говорить", "говорящий"], ["думать", "думающий"], ["спать", "спящий"], ["видеть", "видящий"]], "Man nimmt die 3. Person Plural und ersetzt -т durch -щий.")
match("Ordne dem vollendeten Verb das Partizip Präteritum Passiv (männlich) zu.", [["купить", "купленный"], ["забыть", "забытый"], ["прочитать", "прочитанный"], ["построить", "построенный"], ["открыть", "открытый"]], "-ить → -енный, -ать → -анный, -ыть → -тый.")
match("Ordne dem deutschen Partizip das russische zu.", [["lesend", "читающий"], ["geschrieben", "написанный"], ["gebaut", "построенный"], ["sprechend", "говорящий"], ["geöffnet", "открытый"]], "Aktiv-Partizipien tun etwas, Passiv-Partizipien erleiden etwas.")
order("Bringe die Wörter in die richtige Reihenfolge: Der Student, der ein Buch liest, sitzt in der Bibliothek.", ["Студент,", "читающий книгу,", "сидит", "в библиотеке."], "Студент, читающий книгу, сидит в библиотеке.")
order("Bringe die Wörter in die richtige Reihenfolge: Der von Lea geschriebene Brief kam gestern an.", ["Письмо,", "написанное Леей,", "пришло", "вчера."], "Письмо, написанное Леей, пришло вчера.")
order("Bringe die Wörter in die richtige Reihenfolge: Der Junge, der aus Moskau zurückgekehrt ist, hat von der Reise erzählt.", ["Мальчик,", "вернувшийся из Москвы,", "рассказал", "о поездке."], "Мальчик, вернувшийся из Москвы, рассказал о поездке.")
multi("Welche Wörter sind Partizipien?", ["читающий", "читая", "прочитанный", "читать", "чтение"], [0, 2], "читая ist ein Adverbialpartizip, читать der Infinitiv, чтение ein Substantiv.")
multi("Welche Formen sind Partizipien Präteritum Passiv?", ["написанный", "построенный", "пишущий", "закрытый", "читавший"], [0, 1, 3], "пишущий ist Präsens Aktiv, читавший Präteritum Aktiv.")
ru("Sag auf Russisch: das gelesene Buch", ["прочитанная книга"], "книга ist weiblich, deshalb прочитанная.", "Partizip Passiv, weiblich.")
ru("Schreib das Partizip Präteritum Aktiv von „прийти“ (männlich).", ["пришедший"], "прийти → пришедший (Stamm приш-).")
ru("Schreib das Partizip Präteritum Aktiv von „вырасти“ (männlich).", ["выросший"], "вырасти → выросший.")
ru("Schreib das Partizip Präsens Aktiv von „расти“ (männlich).", ["растущий"], "растут → растущий.")
ru("Schreib das Partizip Präsens Passiv von „изучать“ (männlich).", ["изучаемый"], "изучать → изучаемый: -ем- bei I-Konjugation.")
free("Schreibe auf Russisch 4–5 Sätze mit mindestens zwei Partizipialkonstruktionen (z. B. „Студент, читающий …“, „Книга, написанная …“) über eine Person oder ein Buch, die dich beeindruckt haben.",
     "Я хочу рассказать о писателе, написавшем известный роман. Книга, прочитанная мной летом, мне очень понравилась. Девочка, живущая в этом романе, мечтает о путешествиях. Люди, читающие эту книгу, часто думают о дружбе.",
     ["mindestens zwei Partizipialkonstruktionen", "Kommas richtig gesetzt", "Endungen stimmen mit dem Bezugswort überein", "kyrillisch geschrieben"])
# <<<END partizip

# <<<BEGIN deepr
TOPICS.append({"id": "deepr", "name": "Adverbialpartizip (деепричастие) und Satzverkürzung", "grade": "11/12"})
topic("deepr")
DP_H = "Unvollendet: Stamm der 3. Person Plural + -я. Vollendet: Infinitiv ohne -ть + -в (reflexiv: -вшись)."
for q, a, ex in [
    ("___ книгу, Мия слушала музыку. (читать)", "читая", "читать → читают → читая. Gleichzeitig zur Haupthandlung, unvollendetes Verb."),
    ("___ по парку, Бен слушал музыку. (гулять)", "гуляя", "гуляют → гуляя."),
    ("___ домой, Лея купила хлеб. (возвращаться)", "возвращаясь", "Reflexive Verben bekommen -сь nach dem Vokal: возвращаясь."),
    ("Он ответил, ___. (улыбаться)", "улыбаясь", "улыбаться → улыбаясь (gleichzeitig)."),
    ("Они шли по улице и ___. (смеяться)", "смеясь", "смеются → смеясь."),
    ("Бен читает, ___ на диване. (лежать)", "лёжа", "Seltene Form: лежать → лёжа (mit ё)."),
    ("___ на стуле, Мия пишет письмо. (сидеть)", "сидя", "сидеть → сидя. Nach -ж-, -ч-, -ш-, -щ- steht -а statt -я (лёжа)."),
    ("___ в Германии, он выучил немецкий язык. (жить)", "живя", "жить → живут → живя."),
    ("___ новые слова, Лея пользуется словарём. (изучать)", "изучая", "изучают → изучая."),
    ("___ задание, Бен позвонил другу. (сделать)", "сделав", "Vollendetes Verb: сделать → сделав (-ть fällt weg, -в kommt dazu). Die Handlung ist vorher abgeschlossen."),
    ("___ письмо, Мия пошла на почту. (написать)", "написав", "написать → написав."),
    ("___ из школы, Лея пошла в кино. (вернуться)", "вернувшись", "Reflexive vollendete Verben: -вшись: вернувшись."),
    ("___ в Москву, Джонас остановился в гостинице. (приехать)", "приехав", "приехать → приехав."),
    ("___ домой, Мия сразу села за уроки. (прийти)", "придя", "Verben auf -ти bilden das vollendete Adverbialpartizip mit -я: прийти → придя."),
    ("___ книгу, Бен вышел из библиотеки. (взять)", "взяв", "взять → взяв."),
    ("___ завтрак, они пошли в школу. (закончить)", "закончив", "закончить → закончив."),
    ("___ рано, Лея успела на поезд. (встать)", "встав", "встать → встав."),
    ("Хорошо ___, Бен ответил на вопрос. (подумать)", "подумав", "подумать → подумав."),
    ("Не ___ ответа, Бен молчал. (знать)", "зная", "Nicht + Adverbialpartizip schreibt man getrennt: не зная."),
    ("___ экзамен, они радовались. (сдать)", "сдав", "сдать → сдав."),
    ("___ по мосту, Лея фотографировала реку. (идти)", "идя", "идти → идут → идя."),
    ("___ рано, Бен всегда приходит вовремя. (вставать)", "вставая", "Bei Verben auf -вать bleibt -ва-: вставать → вставая."),
    ("___ к дому, Мия увидела друга. (подходить)", "подходя", "подходят → подходя."),
    ("Лея слушает радио, ___ зарядку. (делать)", "делая", "делают → делая."),
]:
    cloze(q, [[a]], ex, DP_H)
mc("Was drückt das Adverbialpartizip der unvollendeten Verben (читая) aus?", ["eine gleichzeitige Nebenhandlung", "eine Handlung vor der Haupthandlung", "eine Handlung in der Zukunft", "einen Wunsch"], 0, "Unvollendet = gleichzeitig: Читая, она слушала музыку.")
mc("Was drückt das Adverbialpartizip der vollendeten Verben (прочитав) aus?", ["eine Handlung, die vor der Haupthandlung abgeschlossen ist", "eine gleichzeitige Handlung", "eine andauernde Handlung", "eine Bedingung"], 0, "Vollendet = vorzeitig: Прочитав книгу, он лёг спать.")
mc("Welcher Satz ist grammatisch richtig?", ["Читая книгу, Мия слушала музыку.", "Читая книгу, музыка играла.", "Читая книгу, дождь шёл.", "Читая книгу, было тихо."], 0, "Das Adverbialpartizip gehört zum Subjekt des Hauptsatzes. Nur Мия kann lesen.")
mc("Wie ersetzt man „Когда Лея вернулась домой, она села за уроки.“ durch ein Adverbialpartizip?", ["Вернувшись домой, Лея села за уроки.", "Возвращаясь домой, Лея села за уроки.", "Вернувшая домой, Лея села за уроки.", "Вернувшийся домой, Лея села за уроки."], 0, "Die Handlung ist abgeschlossen (vollendet), also -вшись.")
mc("Wie ersetzt man „Когда Мия идёт в школу, она слушает музыку.“?", ["Идя в школу, Мия слушает музыку.", "Пойдя в школу, Мия слушает музыку.", "Идущая в школу, Мия слушает музыку.", "Шедшая в школу, Мия слушает музыку."], 0, "Gleichzeitigkeit: unvollendet: идя.")
mc("Welche Form ist richtig? „von lesen“ (Adverbialpartizip, unvollendet)", ["читая", "читав", "читающий", "читаю"], 0, "читать → читая.")
mc("Wie schreibt man „ohne zu wissen“ als Adverbialpartizip?", ["не зная", "незная", "не знав", "не знающий"], 0, "Nicht wird mit dem Adverbialpartizip meist getrennt geschrieben: не зная.")
mc("Wie wird das Adverbialpartizip im Satz abgetrennt?", ["Es wird durch Kommas abgetrennt.", "Es wird nie abgetrennt.", "Es steht in Klammern.", "Es steht nach einem Doppelpunkt."], 0, "Адвербиальные обороты werden mit Kommas abgetrennt: Мия, улыбаясь, вошла.")
mc("Welche Form ist das Adverbialpartizip von „проснуться“?", ["проснувшись", "просыпаясь", "проснувшийся", "проснувся"], 0, "Vollendet und reflexiv: проснувшись.")
mc("Welche Form ist das Adverbialpartizip von „готовить“?", ["готовя", "готовая", "готовав", "готовящий"], 0, "готовят → готовя.")
tf("Das Adverbialpartizip verändert sich nach Genus, Zahl und Kasus.", False, "Falsch. Es ist unveränderlich.")
tf("Subjekt von Haupt- und Adverbialpartizipialsatz müssen dasselbe sein.", True, "Richtig. Sonst entstehen Fehler wie „Читая книгу, зазвонил телефон.“")
tf("Von vollendeten Verben bildet man das Adverbialpartizip mit -я/-а.", False, "Falsch. Vollendete Verben bilden es meist mit -в/-вши(сь) (прочитав), unvollendete mit -я/-а.")
tf("Das Adverbialpartizip „улыбаясь“ hat die Reflexivpartikel -сь.", True, "Richtig: nach Vokal -сь.")
tf("„Смотря“ und „идя“ gehören beide zu unvollendeten Verben.", True, "Richtig: смотреть und идти sind unvollendet; deshalb gleichzeitig.")
match("Ordne dem Verb das Adverbialpartizip (unvollendet) zu.", [["читать", "читая"], ["делать", "делая"], ["говорить", "говоря"], ["слушать", "слушая"], ["жить", "живя"]], "Stamm der 3. Person Plural + -я.")
match("Ordne dem vollendeten Verb das Adverbialpartizip zu.", [["прочитать", "прочитав"], ["написать", "написав"], ["увидеть", "увидев"], ["закончить", "закончив"], ["купить", "купив"]], "Infinitiv ohne -ть + -в.")
match("Ordne dem reflexiven Verb das Adverbialpartizip zu.", [["вернуться", "вернувшись"], ["одеться", "одевшись"], ["проснуться", "проснувшись"], ["остановиться", "остановившись"], ["улыбаться", "улыбаясь"]], "Vollendet: -вшись; unvollendet: -ясь.")
order("Bringe die Wörter in die richtige Reihenfolge: Als Mia nach Hause zurückkehrte, kochte sie Tee.", ["Вернувшись", "домой,", "Мия", "заварила", "чай."], "Вернувшись домой, Мия заварила чай.")
order("Bringe die Wörter in die richtige Reihenfolge: Jonas ging und hörte Musik.", ["Бен", "шёл,", "слушая", "музыку."], "Бен шёл, слушая музыку.")
order("Bringe die Wörter in die richtige Reihenfolge: Nachdem Lea das Buch gelesen hatte, gab sie es zurück.", ["Прочитав", "книгу,", "Лея", "вернула", "её."], "Прочитав книгу, Лея вернула её.")
multi("Welche Wörter sind Adverbialpartizipien?", ["читая", "прочитав", "читающий", "читал", "вернувшись"], [0, 1, 4], "читающий ist ein Partizip, читал eine Präteritumform.")
multi("In welchen Sätzen passt das Adverbialpartizip zum Subjekt?", ["Улыбаясь, Мия вошла в класс.", "Открыв окно, в комнате стало свежо.", "Сдав экзамен, Бен пошёл домой.", "Идя по улице, начался дождь."], [0, 2], "In 2 und 4 fehlt ein passendes Subjekt für die Nebenhandlung.")
ru("Schreib das Adverbialpartizip von „помогать“.", ["помогая"], "помогать → помогая.")
ru("Schreib das Adverbialpartizip von „принести“ (vollendet).", ["принеся"], "принести → принеся.")
ru("Schreib das Adverbialpartizip von „одеться“ (vollendet).", ["одевшись"], "одеться → одевшись.")
ru("Sag auf Russisch: lächelnd (von улыбаться)", ["улыбаясь"], "улыбаться → улыбаясь.")
ru("Sag auf Russisch: Nachdem sie das Buch gelesen hatte, schlief Mia ein. (Adverbialpartizip)", ["Прочитав книгу, Мия заснула.", "Прочитав книгу, Мия уснула."], "Прочитав = vorzeitig, vollendet.", "Gebrauche прочитав.")
free("Schreibe auf Russisch 4–5 Sätze über deinen Schulweg oder einen Ausflug. Benutze mindestens zwei Adverbialpartizipien (z. B. „слушая музыку“, „вернувшись домой“).",
     "Идя в школу, я слушаю музыку. Приехав на вокзал, я встречаю друзей. Разговаривая, мы идём к автобусу. Вернувшись домой, я сразу делаю уроки.",
     ["mindestens zwei Adverbialpartizipien", "gleiches Subjekt in beiden Teilsätzen", "Kommas richtig gesetzt", "kyrillisch geschrieben"])
# <<<END deepr

# <<<BEGIN pref
TOPICS.append({"id": "pref", "name": "Präfigierte Verben der Bewegung", "grade": "11/12"})
topic("pref")
PF_H = "Achte auf das Präfix (Richtung), die Zeit und den Aspekt: -ходить/-езжать = unvollendet, -йти/-ехать = vollendet."
for q, a, ex in [
    ("Вчера Мия ___ в Москву. (приехать, weiblich)", "приехала", "при- = Ankunft: приехать, приехала."),
    ("Каждый день Бен ___ в школу в восемь часов. (приходить, 3. Person)", "приходит", "Regelmäßige Handlung → unvollendet: приходит."),
    ("Завтра мы ___ из Берлина. (уехать, 1. Person Plural)", "уедем", "у- = Weggehen/Wegfahren: уехать → уедем."),
    ("Бен ___ в комнату, и все замолчали. (войти, männlich)", "вошёл", "в- = hinein: войти → вошёл."),
    ("Лея ___ из дома в семь часов. (выйти, weiblich)", "вышла", "вы- = heraus: выйти → вышла."),
    ("Он ___ к окну и посмотрел на улицу. (подойти, männlich)", "подошёл", "под- = sich nähern: подойти → подошёл (mit к + Dativ)."),
    ("Мы ___ через мост. (перейти, Plural)", "перешли", "пере- = hinüber: перейти → перешли."),
    ("Автобус ___ мимо школы. (проехать, männlich)", "проехал", "про- = vorbei/durch: проехать → проехал (мимо + Genitiv)."),
    ("Мия ___ до вокзала пешком. (дойти, weiblich)", "дошла", "до- = bis zu einem Ziel: дойти → дошла (до + Genitiv)."),
    ("Автобус ___ к остановке. (подъехать, männlich)", "подъехал", "Vor е steht ъ: подъехать → подъехал."),
    ("Каждое лето мы ___ к бабушке. (приезжать, 1. Person Plural)", "приезжаем", "ехать-Verben bilden das Imperfektiv mit -езжать: приезжаем."),
    ("Мои соседи ___ в другой город. (переехать, Plural, Präteritum)", "переехали", "переехать heißt hier „umziehen“."),
    ("Мальчик ___ из комнаты. (выбежать, männlich)", "выбежал", "вы- + бежать → выбежал."),
    ("Бен часто ___ ко мне после школы. (заходить, 3. Person)", "заходит", "за- = kurz vorbeischauen: заходить, захожу, заходит."),
    ("Мама ___ с работы в шесть часов. (приходить, 3. Person)", "приходит", "Regelmäßig → приходит."),
    ("Лея ___ из автобуса на следующей остановке. (выходить, 3. Person)", "выходит", "выходить = aussteigen/hinausgehen (unvollendet)."),
    ("Туристы ___ в отель вечером. (приехать, Plural, Präteritum)", "приехали", "приехать, приехали."),
    ("Мия ___ ко мне на день рождения. (прийти, weiblich)", "пришла", "прийти (Präteritum): пришёл, пришла, пришло, пришли."),
    ("Вы уже ___ до центра? (доехать, Plural, Präteritum)", "доехали", "доехать = ankommen bis …: доехали до центра."),
    ("Урок закончился, и ученики ___ из класса. (выйти, Plural)", "вышли", "выйти → вышли."),
    ("Мальчик ___ от окна. (отойти, männlich)", "отошёл", "от- = sich entfernen: отойти → отошёл."),
    ("Туристы ___ через площадь. (пройти, Plural)", "прошли", "пройти → прошли."),
]:
    cloze(q, [[a]], ex, PF_H)
for q, a, ex in [
    ("Бен вышел ___ дома. (Präposition)", "из", "вы- verlangt из + Genitiv: вышел из дома."),
    ("Мы подошли ___ музею. (Präposition)", "к", "под- verlangt к + Dativ: подошли к музею."),
    ("Автобус проехал ___ школы. (Präposition)", "мимо", "про- passt zu мимо + Genitiv."),
    ("Лея дошла ___ парка. (Präposition)", "до", "до- verlangt до + Genitiv."),
    ("Они пришли ___ нам. (Präposition)", "к", "К Personen sagt man при- + к + Dativ: пришли к нам."),
    ("Мы перешли ___ улицу. (Präposition)", "через", "пере- passt zu через + Akkusativ."),
]:
    cloze(q, [[a]], ex, "Das Präfix und die Präposition passen zusammen.")
mc("Welches Präfix bezeichnet eine Ankunft?", ["при-", "у-", "вы-", "от-"], 0, "при-: прийти, приехать.")
mc("Welches Präfix bezeichnet das Weggehen?", ["у-", "при-", "в-", "до-"], 0, "у-: уйти, уехать.")
mc("Wie sagt man „hinausgehen“?", ["выйти", "войти", "уйти", "пройти"], 0, "вы- = hinaus. войти = hineingehen.")
mc("Wie sagt man „die Straße überqueren“?", ["перейти улицу", "пройти улицу", "дойти улицу", "зайти улицу"], 0, "пере- = hinüber; перейти улицу / через улицу.")
mc("Welches Verb passt: „Der Bus fährt am Haus vorbei“?", ["Автобус проезжает мимо дома.", "Автобус приезжает мимо дома.", "Автобус уезжает мимо дома.", "Автобус въезжает мимо дома."], 0, "про- + мимо: проезжать мимо дома.")
mc("Was ist der Unterschied zwischen „Он вышел из дома“ und „Он ушёл из дома“?", ["вышел = ging hinaus (kann zurückkehren), ушёл = ging weg", "Beide Verben sind identisch", "вышел = ist angekommen, ушёл = ist hineingegangen", "ушёл bedeutet „hinaufgehen“"], 0, "выйти betont die Richtung nach draußen, уйти das Weggehen von einem Ort.")
mc("Welche Form ist das unvollendete Verb zu „приехать“?", ["приезжать", "приезжить", "приезжаться", "приехивать"], 0, "ехать-Verben: -езжать.")
mc("Welche Form ist das unvollendete Verb zu „уйти“?", ["уходить", "уйдить", "уходать", "уходеть"], 0, "-йти (vollendet) ↔ -ходить (unvollendet).")
mc("Was bedeutet „зайти“ in „Я зайду к тебе вечером“?", ["kurz vorbeischauen", "weit weggehen", "umziehen", "ausruhen"], 0, "заходить/зайти: kurz hineingehen oder vorbeikommen.")
mc("Wie schreibt man das Präteritum von „въехать“ (männlich) richtig?", ["въехал", "вьехал", "вехал", "въэхал"], 0, "Vor е, ё, ю, я steht nach hartem Präfix ein ъ: въехал, подъехал.")
tf("Bei Verben mit Präfix ist -йти vollendet (прийти), -ходить unvollendet (приходить).", True, "Richtig. So entstehen die Aspektpaare.")
tf("Das Verb „уходить“ ist ein vollendetes Verb.", False, "Falsch. уходить ist unvollendet, vollendet ist уйти.")
tf("Nach пере- steht oft через + Akkusativ.", True, "Richtig: перейти через дорогу.")
tf("„приезжать“ und „приехать“ bilden ein Aspektpaar.", True, "приезжать (unvollendet), приехать (vollendet).")
tf("„Дойти до вокзала“ bedeutet, am Bahnhof vorbeizugehen.", False, "Falsch. Das heißt, bis zum Bahnhof zu gehen; Vorbeigehen wäre пройти мимо.")
match("Ordne dem Präfix die Grundbedeutung zu.", [["при-", "Ankommen"], ["у-", "Weggehen"], ["в-", "Hineingehen"], ["вы-", "Hinausgehen"], ["пере-", "Überqueren"], ["про-", "Vorbeigehen"]], "Die Präfixe geben die Richtung der Bewegung an.")
match("Ordne dem Verb die deutsche Bedeutung zu.", [["подойти", "herangehen"], ["отойти", "sich entfernen"], ["дойти", "bis zum Ziel gelangen"], ["зайти", "vorbeischauen"], ["въехать", "hineinfahren"]], "Das Präfix ändert die Richtung.")
match("Ordne dem vollendeten Verb das unvollendete zu.", [["прийти", "приходить"], ["уехать", "уезжать"], ["выйти", "выходить"], ["перейти", "переходить"], ["подъехать", "подъезжать"]], "Vollendet = Ergebnis, unvollendet = Wiederholung oder Prozess.")
order("Bringe die Wörter in die richtige Reihenfolge: Mia kam gestern in Moskau an.", ["Вчера", "Мия", "приехала", "в Москву."], "Вчера Мия приехала в Москву.")
order("Bringe die Wörter in die richtige Reihenfolge: Jonas überquerte vorsichtig die Straße.", ["Бен", "перешёл", "через дорогу", "осторожно."], "Бен перешёл через дорогу осторожно.")
order("Bringe die Wörter in die richtige Reihenfolge: Lea ging um sieben aus dem Haus.", ["Лея", "вышла", "из дома", "в семь часов."], "Лея вышла из дома в семь часов.")
multi("Welche dieser Verben der Bewegung sind vollendet?", ["прийти", "приходить", "уехать", "уезжать", "выйти"], [0, 2, 4], "приходить und уезжать sind unvollendet.")
multi("Welche Verben passen zu „из + Genitiv“?", ["выйти", "уйти", "уехать", "выехать", "подойти"], [0, 1, 2, 3], "подойти verlangt к + Dativ.")
ru("Sag auf Russisch: Er ist gekommen. (zu Fuß, männlich)", ["Он пришёл."], "прийти → пришёл.")
ru("Sag auf Russisch: Sie ist weggefahren. (weiblich)", ["Она уехала."], "уехать → уехала.")
ru("Schreib das unvollendete Verb zu „выйти“.", ["выходить"], "выйти – выходить.")
ru("Schreib das unvollendete Verb zu „приехать“.", ["приезжать"], "приехать – приезжать.")
ru("Schreib das unvollendete Verb zu „перейти“.", ["переходить"], "перейти – переходить.")
ru("Sag auf Russisch: Wir sind in Weimar angekommen.", ["Мы приехали в Веймар."], "приехать + в + Akkusativ.")
ru("Sag auf Russisch: Er ging am Haus vorbei.", ["Он прошёл мимо дома."], "пройти мимо + Genitiv.")
free("Schreibe 4–5 Sätze auf Russisch über eine Reise oder einen Ausflug und verwende mindestens vier präfigierte Verben der Bewegung (z. B. приехать, выйти, подойти, перейти).",
     "Летом мы приехали в Санкт-Петербург. Мы вышли из поезда и пошли к метро. Мы подошли к реке и перешли через мост. Потом мы зашли в музей. Вечером мы уехали домой.",
     ["mindestens vier passende Verben", "Präpositionen und Kasus stimmen", "Aspekt passt zur Situation", "kyrillisch geschrieben"])
# <<<END pref

# <<<BEGIN praep
TOPICS.append({"id": "praep", "name": "Präpositionen und Kasus sicher gebrauchen", "grade": "11/12"})
topic("praep")
PR_H = "Frage zuerst: Wo? Wohin? Woher? Dann wählst du Präposition und Kasus."
for q, a, ex in [
    ("Мия поехала ___ Москву.", "в", "Wohin? в + Akkusativ: в Москву."),
    ("Бен приехал ___ Москвы.", "из", "Woher? из + Genitiv: из Москвы."),
    ("Мы отдыхали ___ Урале.", "на", "Mit Gebirgen und Regionen wie Урал, Кавказ, Алтай steht на."),
    ("Он вернулся ___ работы.", "с", "Das Gegenteil von на ist с: на работе – с работы."),
    ("Я иду ___ другу.", "к", "Zu einer Person: к + Dativ."),
    ("Мы гуляем ___ парку.", "по", "Bewegung durch einen Raum: по + Dativ."),
    ("___ меня есть брат.", "У", "Besitz: у меня есть …"),
    ("Подарок ___ мамы.", "от", "Von einer Person: от + Genitiv."),
    ("Книга лежит ___ столом.", "под", "Wo? под + Instrumental: unter dem Tisch."),
    ("Лампа висит ___ столом.", "над", "над + Instrumental: über dem Tisch."),
    ("___ уроком мы повторили слова.", "Перед", "перед + Instrumental: vor dem Unterricht."),
    ("Магазин находится ___ банком и школой.", "между", "между + Instrumental: zwischen Bank und Schule."),
    ("Мы опоздали ___ дождя.", "из-за", "из-за + Genitiv nennt einen (meist negativen) Grund."),
    ("___ дождь мы пошли гулять. (trotz)", "несмотря на", "несмотря на + Akkusativ: trotz des Regens."),
    ("___ помощи друга Мия сдала экзамен. (dank)", "благодаря", "благодаря + Dativ nennt einen positiven Grund."),
    ("___ урока мы пошли домой.", "после", "после + Genitiv: nach der Stunde."),
    ("___ каникул я читал много книг. (während)", "во время", "во время + Genitiv: während der Ferien."),
    ("Я купил подарок ___ мамы.", "для", "для + Genitiv: für die Mutter."),
    ("Мы говорим ___ книге.", "о", "о + Präpositiv: über das Buch."),
    ("Все пришли, ___ Бена. (außer)", "кроме", "кроме + Genitiv: außer Jonas."),
    ("Он купил молоко ___ сока. (anstelle von)", "вместо", "вместо + Genitiv."),
    ("Мы приехали ___ вокзал.", "на", "на вокзал – на вокзале – с вокзала: Bahnhof gehört zu den на-Wörtern."),
    ("Дети играют ___ площадке.", "на", "Spielplatz: на площадке."),
    ("Мия и Лея сидят ___ диване.", "на", "Auf einer Oberfläche: на + Präpositiv."),
]:
    cloze(q, [[a]], ex, PR_H)
for q, a, ex in [
    ("Мы говорим о ___. (книга)", "книге", "о + Präpositiv: о книге."),
    ("Я иду к ___. (друг)", "другу", "к + Dativ: к другу."),
    ("Он поехал в Берлин без ___. (деньги)", "денег", "без + Genitiv; Genitiv Plural von деньги: денег."),
    ("Бен стоит перед ___. (дом)", "домом", "перед + Instrumental."),
    ("Мы гуляем по ___. (город)", "городу", "по + Dativ."),
    ("Из-за ___ мы остались дома. (дождь)", "дождя", "из-за + Genitiv."),
    ("После ___ мы пошли в кино. (урок)", "урока", "после + Genitiv."),
    ("Во время ___ я много читал. (каникулы)", "каникул", "Genitiv Plural: каникул."),
    ("Мия купила подарок для ___. (сестра)", "сестры", "для + Genitiv."),
    ("Я скучаю по ___. (дом)", "дому", "скучать по + Dativ: по дому."),
    ("Лея мечтает о ___. (путешествие)", "путешествии", "о + Präpositiv; Wörter auf -ие haben -ии."),
    ("Мы встретились у ___. (театр)", "театра", "у + Genitiv: beim Theater."),
    ("Мы приехали благодаря ___ друга. (помощь)", "помощи", "Dativ von помощь: помощи."),
    ("Они пошли на ___. (концерт)", "концерт", "на + Akkusativ bei Bewegung: на концерт."),
]:
    cloze(q, [[a]], ex, "Frage nach dem Kasus der Präposition.")
mc("Welchen Kasus verlangt „благодаря“?", ["Dativ", "Genitiv", "Akkusativ", "Instrumental"], 0, "благодаря помощи, благодаря тебе.")
mc("Welchen Kasus verlangt „несмотря на“?", ["Akkusativ", "Dativ", "Genitiv", "Präpositiv"], 0, "несмотря на дождь, несмотря на трудности.")
mc("Welchen Kasus verlangt „из-за“?", ["Genitiv", "Dativ", "Akkusativ", "Instrumental"], 0, "из-за погоды, из-за тебя.")
mc("Veranstaltung: Welcher Satz ist richtig?", ["Я был на концерте.", "Я был в концерте.", "Я был на концерту.", "Я был в концерту."], 0, "Veranstaltungen verlangen на + Präpositiv: на концерте, на уроке, на выставке.")
mc("Richtung: Welcher Satz ist richtig?", ["Мы едем на Кавказ.", "Мы едем в Кавказ.", "Мы едем в Кавказе.", "Мы едем на Кавказе."], 0, "Wohin? на + Akkusativ: на Кавказ.")
mc("Lage zwischen zwei Orten: Welcher Satz ist richtig?", ["Он стоит между школой и парком.", "Он стоит между школу и парк.", "Он стоит между школе и парке.", "Он стоит между школы и парка."], 0, "между + Instrumental.")
mc("Welche Form ist richtig? „Wir sprechen über diese Frage.“", ["Мы говорим об этом вопросе.", "Мы говорим о этом вопросе.", "Мы говорим об этот вопрос.", "Мы говорим о этот вопрос."], 0, "Vor Vokalen (э, а, и, о, у) steht об: об этом.")
mc("Welche Präposition passt? „Ich gehe zu meiner Oma.“", ["к бабушке", "в бабушку", "на бабушку", "у бабушке"], 0, "Zu Personen: к + Dativ.")
tf("Благодаря verlangt den Genitiv.", False, "Falsch. благодаря + Dativ.")
tf("Из-за + Genitiv nennt oft einen negativen Grund.", True, "Richtig. Für einen positiven Grund nimmt man благодаря.")
tf("Vor Wörtern mit Anfangsvokal wird о zu об.", True, "Richtig: об этом, об истории, aber о книге.")
tf("Die Präposition „по“ verlangt in „по городу“ den Dativ.", True, "Richtig: ходить по городу.")
match("Ordne der Präposition den Kasus zu.", [["после", "Genitiv"], ["благодаря", "Dativ"], ["несмотря на", "Akkusativ"], ["над", "Instrumental"], ["при", "Präpositiv"]], "Ein fester Kasus gehört zu jeder dieser Präpositionen.")
match("Ordne der Präposition die deutsche Bedeutung zu.", [["вместо", "anstelle von"], ["кроме", "außer"], ["во время", "während"], ["перед", "vor"], ["между", "zwischen"]], "Die Bedeutung bestimmt die Präposition.")
match("Ordne das Satzglied der deutschen Bedeutung zu.", [["из-за погоды", "wegen des Wetters"], ["несмотря на холод", "trotz der Kälte"], ["благодаря тебе", "dank dir"], ["без сахара", "ohne Zucker"], ["для друзей", "für Freunde"]], "Jeweils Präposition und Kasus lernen.")
order("Bringe die Wörter in die richtige Reihenfolge: Dank der Hilfe des Freundes hat Mia die Prüfung bestanden.", ["Благодаря", "помощи", "друга", "Мия", "сдала", "экзамен."], "Благодаря помощи друга Мия сдала экзамен.")
order("Bringe die Wörter in die richtige Reihenfolge: Trotz des Regens gingen wir spazieren.", ["Несмотря на", "дождь,", "мы", "пошли", "гулять."], "Несмотря на дождь, мы пошли гулять.")
order("Bringe die Wörter in die richtige Reihenfolge: Nach dem Unterricht gingen wir nach Hause.", ["После", "урока", "мы", "пошли", "домой."], "После урока мы пошли домой.")
multi("Welche Präpositionen verlangen den Genitiv?", ["без", "для", "из-за", "после", "к"], [0, 1, 2, 3], "к verlangt den Dativ.")
multi("Welche Präpositionen verlangen den Dativ?", ["к", "благодаря", "по", "над", "перед"], [0, 1, 2], "над und перед verlangen den Instrumental.")
ru("Sag auf Russisch: wegen des Wetters", ["из-за погоды"], "из-за + Genitiv: погоды.")
ru("Sag auf Russisch: trotz der Kälte", ["несмотря на холод"], "несмотря на + Akkusativ: холод.")
ru("Sag auf Russisch: während des Unterrichts", ["во время урока"], "во время + Genitiv: урока.")
ru("Sag auf Russisch: statt Tee", ["вместо чая"], "вместо + Genitiv: чая.")
free("Schreibe 4–5 Sätze auf Russisch über deinen Schultag. Verwende mindestens vier verschiedene Präpositionen (z. B. после, перед, во время, благодаря, из-за).",
     "Перед уроком я встречаю друзей. Во время урока мы работаем в группах. После школы я иду к другу. Благодаря помощи друга я быстро делаю уроки. Из-за дождя мы часто сидим дома.",
     ["mindestens vier Präpositionen", "passende Kasus", "Satzbau verständlich", "kyrillisch geschrieben"])
# <<<END praep

# <<<BEGIN werte
TOPICS.append({"id": "werte", "name": "Werte, Menschenrechte, Migration und Engagement", "grade": "11/12"})
topic("werte")
vocab([("права человека", "Menschenrechte", []), ("свобода", "Freiheit", []), ("демократия", "Demokratie", []),
       ("равенство", "Gleichheit", ["Gleichberechtigung"]), ("уважение", "Respekt", ["Achtung"]),
       ("солидарность", "Solidarität", []), ("ответственность", "Verantwortung", []), ("обязанность", "Pflicht", []),
       ("право", "Recht", []), ("мигрант", "Migrant", ["Migrantin"]), ("беженец", "Flüchtling", []),
       ("интеграция", "Integration", []), ("толерантность", "Toleranz", []),
       ("доброволец", "Freiwilliger", ["Freiwillige", "Ehrenamtlicher", "Freiwilliger Helfer"]),
       ("выборы", "Wahlen", ["Wahl"]), ("дискриминация", "Diskriminierung", [])], "Gesellschaft und Werte")
for q, a, ex in [
    ("Мы уважаем права ___. (человек)", "человека", "права человека: Genitiv Singular nach права."),
    ("Каждый человек имеет право ___ образование.", "на", "иметь право на + Akkusativ."),
    ("Волонтёры помогают ___. (беженцы, Dativ)", "беженцам", "помогать + Dativ: беженцам."),
    ("Мия участвует ___ школьных выборах.", "в", "участвовать в + Präpositiv: в выборах."),
    ("Я не согласен ___ этим мнением.", "с", "соглашаться/быть согласным с + Instrumental."),
    ("Нужно бороться ___ равенство.", "за", "бороться за + Akkusativ."),
    ("Мы отвечаем ___ свои поступки.", "за", "отвечать за + Akkusativ."),
    ("Уважение ___ другим людям важно для общества.", "к", "уважение к + Dativ."),
    ("Бен заботится ___ старших соседях.", "о", "заботиться о + Präpositiv."),
    ("Мы живём в ___ обществе. (демократический)", "демократическом", "в + Präpositiv, Neutrum: в демократическом обществе."),
    ("Все люди ___ перед законом. (равный, Kurzform Plural)", "равны", "Kurzform Plural: равны."),
    ("Свобода слова — одно из основных ___. (право, Genitiv Plural)", "прав", "Genitiv Plural: прав."),
    ("Все люди рождаются ___ и равными. (свободный, Instrumental Plural)", "свободными", "рождаться + Instrumental: свободными и равными."),
    ("Лея гордится своим ___. (друг, Instrumental)", "другом", "гордиться + Instrumental."),
]:
    cloze(q, [[a]], ex, "Beachte, welchen Kasus das Verb oder die Präposition verlangt.")
mc("Was bedeutet „демократия“?", ["Herrschaft des Volkes", "Herrschaft eines Einzelnen", "Herrschaft des Reichtums", "Herrschaft der Armee"], 0, "Demokratie kommt aus dem Griechischen: demos = Volk, kratos = Herrschaft.")
mc("Welcher Satz beschreibt Migration am besten?", ["Menschen verlegen ihren Wohnsitz in ein anderes Land oder eine andere Region.", "Menschen besuchen ein Museum.", "Menschen wechseln innerhalb einer Firma das Büro.", "Menschen machen eine kurze Wanderung."], 0, "Миграция = Wechsel des Wohnorts über größere Entfernungen oder Grenzen.")
mc("Was bedeutet „интеграция“ in der Gesellschaft?", ["Aufnahme und gleichberechtigte Teilhabe", "Trennung von Gruppen", "Verbot von Sprachen", "Verlassen des Landes"], 0, "Integration meint Teilhabe an Bildung, Arbeit und Gesellschaft.")
mc("Welche Konstruktion mit „helfen“ ist richtig?", ["помогать беженцам", "помогать беженцев", "помогать беженцами", "помогать о беженцах"], 0, "помогать verlangt den Dativ.")
mc("Welche Konstruktion mit „respektieren“ ist richtig?", ["уважать мнение других", "уважать мнению других", "уважать о мнении других", "уважать с мнением других"], 0, "уважать + Akkusativ.")
mc("Wie widerspricht man höflich?", ["Я с вами не совсем согласен.", "Я полностью согласен.", "Это не моё дело.", "Мне всё равно."], 0, "Höflich widersprechen: не совсем согласен, на мой взгляд …")
mc("Welche Wendung bedeutet „sich ehrenamtlich engagieren“?", ["заниматься волонтёрской работой", "получать зарплату", "сдавать экзамен", "готовить обед"], 0, "Волонтёрская работа ist freiwillig und meist unbezahlt.")
mc("Was ist ein „закон“?", ["eine allgemein verbindliche Regel des Staates", "ein privater Wunsch", "eine Meinung im Internet", "ein Tagebucheintrag"], 0, "Закон = Gesetz.")
tf("„Беженец“ bezeichnet einen Menschen, der vor Krieg oder Verfolgung flieht.", True, "Richtig.")
tf("„Право“ und „обязанность“ bedeuten dasselbe.", False, "Falsch. право = Recht, обязанность = Pflicht.")
tf("Das Verb „уважать“ steht mit dem Dativ.", False, "Falsch. уважать кого? что? (Akkusativ).")
tf("Das Verb „помогать“ verlangt den Dativ.", True, "Richtig: помогать кому?")
tf("Wer ehrenamtlich arbeitet, arbeitet meist freiwillig und unbezahlt.", True, "Richtig. Freiwilligenarbeit lebt vom Engagement.")
tf("In einer Demokratie wählen die Bürger ihre Vertreter in Wahlen.", True, "Richtig.")
match("Ordne dem Verb ein passendes Beispiel zu.", [["помогать", "помогать людям"], ["уважать", "уважать мнение"], ["заботиться", "заботиться о семье"], ["гордиться", "гордиться другом"], ["бороться", "бороться за равенство"]], "Jedes Verb verlangt einen anderen Kasus oder eine feste Präposition.")
match("Ordne dem Nomen das Gegenteil zu.", [["свобода", "несвобода"], ["равенство", "неравенство"], ["толерантность", "нетерпимость"], ["право", "обязанность"], ["война", "мир"]], "Gegenteile helfen beim Behalten.")
order("Bringe die Wörter in die richtige Reihenfolge: Jeder Mensch hat ein Recht auf Freiheit.", ["Каждый человек", "имеет право", "на свободу."], "Каждый человек имеет право на свободу.")
order("Bringe die Wörter in die richtige Reihenfolge: Die Freiwilligen helfen den Flüchtlingen in unserer Stadt.", ["Волонтёры", "помогают", "беженцам", "в нашем городе."], "Волонтёры помогают беженцам в нашем городе.")
order("Bringe die Wörter in die richtige Reihenfolge: Respekt vor anderen ist die Grundlage der Demokratie.", ["Уважение", "к другим —", "основа", "демократии."], "Уважение к другим — основа демократии.")
multi("Welche Wörter bezeichnen Personen oder Personengruppen?", ["мигрант", "беженец", "доброволец", "свобода", "закон"], [0, 1, 2], "свобода und закон sind abstrakte Begriffe.")
multi("Welche Nomen enden auf -ость?", ["солидарность", "ответственность", "толерантность", "свобода", "обязанность"], [0, 1, 2, 4], "свобода endet auf -а.")
ru("Sag auf Russisch: Jeder hat das Recht auf Bildung.", ["Каждый имеет право на образование.", "Каждый человек имеет право на образование."], "иметь право на + Akkusativ.")
ru("Sag auf Russisch: Ich helfe Flüchtlingen.", ["Я помогаю беженцам."], "помогать + Dativ.")
ru("Sag auf Russisch: Wir respektieren die Meinung anderer.", ["Мы уважаем мнение других."], "уважать + Akkusativ; других: Genitiv Plural.")
ru("Sag auf Russisch: Ich bin damit nicht einverstanden. (männlich)", ["Я с этим не согласен.", "Я не согласен с этим."], "согласен с + Instrumental.")
ru("Sag auf Russisch: Ich arbeite ehrenamtlich als Freiwilliger.", ["Я работаю волонтёром.", "Я работаю добровольцем.", "Я занимаюсь волонтёрской работой.", "Я занимаюсь волонтёрством."], "работать + Instrumental der Funktion: волонтёром.")
free("Schreibe 5–6 Sätze auf Russisch: Warum ist ehrenamtliches Engagement für eine Gesellschaft wichtig? Gib mindestens zwei Gründe an.",
     "Я думаю, что волонтёрская работа очень важна. Во-первых, волонтёры помогают людям, которым нужна помощь. Во-вторых, молодые люди учатся ответственности и солидарности. Кроме того, такая работа объединяет людей из разных стран. Поэтому я считаю, что каждый может участвовать.",
     ["Meinung formuliert", "mindestens zwei Gründe", "Redemittel (во-первых, потому что …)", "kyrillisch geschrieben"])
# <<<END werte

# <<<BEGIN beziehungen
TOPICS.append({"id": "beziehungen", "name": "Deutschland und die postsowjetischen Länder: Geschichte und Zusammenarbeit", "grade": "11/12"})
topic("beziehungen")
vocab([("сотрудничество", "Zusammenarbeit", ["Kooperation"]), ("договор", "Vertrag", []),
       ("объединение", "Vereinigung", ["Wiedervereinigung", "Einigung"]), ("холодная война", "Kalter Krieg", []),
       ("Советский Союз", "Sowjetunion", []), ("распад", "Zerfall", ["Auflösung"]),
       ("переселенец", "Aussiedler", ["Umsiedler", "Übersiedler", "Spätaussiedler"]), ("примирение", "Versöhnung", []),
       ("взаимопонимание", "Verständigung", ["gegenseitiges Verständnis", "Völkerverständigung"]),
       ("город-побратим", "Partnerstadt", ["Partnerstädte"]), ("посольство", "Botschaft", []), ("стена", "Mauer", ["Wand"]),
       ("обмен", "Austausch", []), ("дружба", "Freundschaft", []), ("отношения", "Beziehungen", ["Verhältnis"]),
       ("двусторонний", "bilateral", ["zweiseitig"])], "Beziehungen und Geschichte")
for q, a, ex in [
    ("Вторая мировая война в Европе закончилась в ___ году. (Jahreszahl)", "1945", "Am 8./9. Mai 1945 endete der Krieg in Europa."),
    ("Берлинская стена пала в ___ году. (Jahreszahl)", "1989", "Am 9. November 1989 öffnete sich die Mauer."),
    ("Германия объединилась в ___ году. (Jahreszahl)", "1990", "Der Tag der Deutschen Einheit ist der 3. Oktober 1990."),
    ("Советский Союз распался в ___ году. (Jahreszahl)", "1991", "Ende 1991 entstanden unabhängige Staaten."),
    ("Германия была разделена на ФРГ и ГДР в ___ году. (Jahreszahl)", "1949", "1949 entstanden die Bundesrepublik und die DDR."),
    ("Берлинскую стену построили в ___ году. (Jahreszahl)", "1961", "Der Bau begann am 13. August 1961."),
    ("Канцлер ___ подписал в 1970 году Московский договор. (Nachname)", "Брандт", "Willy Brandt prägte die „Neue Ostpolitik“."),
    ("Михаил ___ начал политику перестройки. (Nachname)", "Горбачёв", "Gorbatschow (1931–2022) leitete Reformen ein; 1990 erhielt er den Friedensnobelpreis."),
    ("Гамбург и ___ — города-побратимы. (Stadt)", "Санкт-Петербург", "Die Städtepartnerschaft besteht seit 1957."),
    ("Столица Беларуси — ___.", "Минск", "Hauptstadt von Belarus."),
    ("Столица Казахстана — ___.", "Астана", "Hauptstadt von Kasachstan."),
    ("Столица Грузии — ___.", "Тбилиси", "Hauptstadt von Georgien."),
    ("Столица Армении — ___.", "Ереван", "Hauptstadt von Armenien."),
    ("Столица Азербайджана — ___.", "Баку", "Hauptstadt von Aserbaidschan."),
    ("Столица Латвии — ___.", "Рига", "Hauptstadt von Lettland."),
    ("Столица Литвы — ___.", "Вильнюс", "Hauptstadt von Litauen."),
    ("Германия сотрудничает ___ многими странами. (Präposition)", "с", "сотрудничать с + Instrumental."),
    ("Школьный обмен помогает лучше понимать ___ ___. (einander)", "друг друга", "друг друга: einander (Akkusativ)."),
    ("Многие переселенцы приехали ___ Казахстана. (Präposition)", "из", "приехать из + Genitiv."),
]:
    if q.count("___") == 2:
        cloze(q, [["друг"], ["друга"]], ex, "Merke dir друг друга als feste Wendung.")
    else:
        cloze(q, [[a]], ex, "Überlege, welche Epoche oder welches Land gemeint ist.")
mc("Wann endete der Zweite Weltkrieg in Europa?", ["1945", "1939", "1949", "1961"], 0, "1945; 1939 war der Beginn des Krieges.")
mc("Wann fiel die Berliner Mauer?", ["1989", "1961", "1990", "1949"], 0, "9. November 1989. 1961 begann der Bau.")
mc("Welches Land war nicht Teil der Sowjetunion?", ["Polen", "Estland", "Georgien", "Armenien"], 0, "Polen war ein Nachbarstaat, aber keine Sowjetrepublik.")
mc("Was bedeutete „перестройка“ in der Politik Gorbatschows?", ["Umgestaltung, Umbau", "Wiedervereinigung", "Weltraumfahrt", "Währungsunion"], 0, "Перестройка = Umbau; гласность = Offenheit.")
mc("Wer war Katharina II. (Екатерина Вторая)?", ["eine deutsche Prinzessin, die Zarin Russlands wurde", "eine Opernsängerin", "die erste Frau im All", "eine Naturforscherin"], 0, "Sophie von Anhalt-Zerbst regierte Russland von 1762 bis 1796.")
mc("Wer bereiste 1829 den Ural und Sibirien?", ["Alexander von Humboldt", "Johann Wolfgang von Goethe", "Bertolt Brecht", "Friedrich Schiller"], 0, "Humboldt unternahm eine Forschungsreise durch das Russische Reich.")
mc("Was ist ein „город-побратим“?", ["eine Partnerstadt", "eine Hauptstadt", "ein Dorf", "eine Grenzstadt"], 0, "Städtepartnerschaften fördern den Austausch von Schulen, Vereinen und Bürgern.")
mc("Wer sind „российские немцы“?", ["Menschen deutscher Herkunft, deren Vorfahren in Russland siedelten", "Touristen aus Deutschland", "Diplomaten", "Studierende in Moskau"], 0, "Viele von ihnen kamen seit den 1990er-Jahren als Spätaussiedler nach Deutschland.")
mc("Welcher Satz drückt aus, dass der Austausch nützlich ist?", ["Школьный обмен помогает взаимопониманию.", "Школьный обмен запрещает дружбу.", "Школьный обмен закрывает границу.", "Школьный обмен не нужен."], 0, "помогать + Dativ: помогает взаимопониманию.")
tf("Die Berliner Mauer fiel am 9. November 1989.", True, "Richtig.")
tf("Deutschland wurde im Jahr 1949 wiedervereinigt.", False, "Falsch. 1949 entstanden BRD und DDR, die Wiedervereinigung war 1990.")
tf("Die Sowjetunion löste sich 1991 auf.", True, "Richtig.")
tf("Hamburg und Sankt Petersburg sind seit 1957 Partnerstädte.", True, "Richtig.")
tf("Russisch ist die einzige Amtssprache aller postsowjetischen Länder.", False, "Falsch. Viele Länder haben eigene Staatssprachen, Russisch ist dort oft Verkehrssprache.")
tf("Schüleraustausche können zur Verständigung zwischen Ländern beitragen.", True, "Richtig.")
match("Ordne dem Jahr das Ereignis zu.", [["1945", "Ende des Zweiten Weltkriegs in Europa"], ["1949", "Gründung von BRD und DDR"], ["1961", "Bau der Berliner Mauer"], ["1989", "Fall der Berliner Mauer"], ["1990", "Deutsche Einheit"], ["1991", "Auflösung der Sowjetunion"]], "Merke dir die großen Jahreszahlen der Nachkriegsgeschichte.")
match("Ordne dem Land die Hauptstadt zu.", [["Беларусь", "Минск"], ["Грузия", "Тбилиси"], ["Армения", "Ереван"], ["Казахстан", "Астана"], ["Азербайджан", "Баку"]], "Hauptstädte kann man kyrillisch lesen üben.")
match("Ordne der Person ihre Bedeutung zu.", [["Вилли Брандт", "Bundeskanzler der Neuen Ostpolitik"], ["Михаил Горбачёв", "Politiker der Perestroika"], ["Екатерина Вторая", "Zarin deutscher Herkunft"], ["Александр фон Гумбольдт", "Forschungsreise durch Russland 1829"], ["Дмитрий Шостакович", "Komponist, schrieb in Sachsen ein Streichquartett"]], "Bedeutende Persönlichkeiten verbinden die Länder.")
order("Bringe die Ereignisse in zeitliche Reihenfolge.", ["Ende des Zweiten Weltkriegs", "Bau der Berliner Mauer", "Fall der Berliner Mauer", "Deutsche Einheit", "Auflösung der Sowjetunion"], "1945, 1961, 1989, 1990, 1991.")
order("Bringe die Wörter in die richtige Reihenfolge: Der Schüleraustausch fördert die Verständigung.", ["Школьный обмен", "помогает", "взаимопониманию."], "Школьный обмен помогает взаимопониманию.")
order("Bringe die Wörter in die richtige Reihenfolge: Hamburg und Sankt Petersburg sind Partnerstädte.", ["Гамбург и Санкт-Петербург", "—", "города-побратимы."], "Гамбург и Санкт-Петербург — города-побратимы.")
multi("Welche Sprachen gehören zu den ostslawischen Sprachen?", ["русский", "украинский", "белорусский", "польский", "чешский"], [0, 1, 2], "Polnisch und Tschechisch sind westslawisch.")
multi("Welche Städte sind Hauptstädte ehemaliger Sowjetrepubliken?", ["Минск", "Тбилиси", "Варшава", "Ереван", "Прага"], [0, 1, 3], "Warschau und Prag liegen in Polen und Tschechien.")
ru("Sag auf Russisch: Die Berliner Mauer", ["Берлинская стена"], "стена ist weiblich: Берлинская стена.")
ru("Sag auf Russisch: die deutsche Wiedervereinigung", ["объединение Германии", "воссоединение Германии"], "объединение + Genitiv: Германии.")
ru("Sag auf Russisch: Wir arbeiten zusammen.", ["Мы сотрудничаем."], "сотрудничать, сотрудничаем.")
ru("Sag auf Russisch: Schüleraustausch", ["школьный обмен", "обмен школьниками"], "обмен: Austausch.")
free("Schreibe 5–6 Sätze auf Russisch: Warum sind Schüleraustausch oder Städtepartnerschaften für Länder wichtig? Nenne mindestens zwei Vorteile.",
     "Школьный обмен очень важен. Ученики знакомятся с жизнью в другой стране и узнают новую культуру. Они улучшают язык и находят друзей. Города-побратимы организуют концерты, выставки и встречи. Такое сотрудничество помогает взаимопониманию.",
     ["mindestens zwei Vorteile", "passender Wortschatz (обмен, сотрудничество …)", "verständliche Sätze", "kyrillisch geschrieben"])
# <<<END beziehungen

# <<<BEGIN arbeit
TOPICS.append({"id": "arbeit", "name": "Arbeitswelt, Studium, Wissenschaft und Technik", "grade": "11/12"})
topic("arbeit")
vocab([("резюме", "Lebenslauf", ["Bewerbungsunterlagen"]), ("собеседование", "Vorstellungsgespräch", ["Bewerbungsgespräch"]),
       ("работодатель", "Arbeitgeber", []), ("сотрудник", "Mitarbeiter", ["Mitarbeiterin", "Angestellter"]),
       ("безработица", "Arbeitslosigkeit", []), ("зарплата", "Gehalt", ["Lohn"]), ("стипендия", "Stipendium", []),
       ("специальность", "Fachrichtung", ["Studienfach", "Spezialgebiet", "Fach"]), ("диплом", "Diplom", ["Abschluss", "Abschlusszeugnis"]),
       ("исследование", "Forschung", ["Untersuchung"]), ("изобретение", "Erfindung", []), ("открытие", "Entdeckung", []),
       ("учёный", "Wissenschaftler", ["Wissenschaftlerin", "Gelehrter", "Forscher"]), ("рабочее место", "Arbeitsplatz", []),
       ("удалённая работа", "Homeoffice", ["Fernarbeit", "Arbeit von zu Hause", "Home-Office"]), ("вуз", "Hochschule", ["Universität", "Hochschulen"])],
      "Arbeit und Wissenschaft")
for q, a, ex in [
    ("После школы Мия хочет ___ в университет. (поступить)", "поступить", "Nach хочет steht der Infinitiv; поступить (vollendet) = aufgenommen werden."),
    ("Бен хочет стать ___. (врач, Instrumental)", "врачом", "стать + Instrumental: врачом."),
    ("Лея работает ___. (программист, Instrumental)", "программистом", "работать + Instrumental der Berufsbezeichnung."),
    ("Мия мечтает стать ___. (учёный, Instrumental)", "учёным", "учёный wird wie ein Adjektiv dekliniert: учёным."),
    ("Он интересуется ___. (физика, Instrumental)", "физикой", "интересоваться + Instrumental."),
    ("Я хочу изучать ___. (медицина, Akkusativ)", "медицину", "изучать + Akkusativ: медицину."),
    ("Мы поступаем ___ университет.", "в", "поступать в + Akkusativ."),
    ("Учёные работают ___ новым лекарством.", "над", "работать над + Instrumental."),
    ("Робот помогает ___ в работе. (человек, Dativ)", "человеку", "помогать + Dativ."),
    ("Мы подаём заявление ___ работу.", "на", "подавать заявление на + Akkusativ."),
    ("Она получила стипендию ___ хорошие оценки.", "за", "получить что-то за + Akkusativ."),
    ("Зарплата зависит ___ профессии.", "от", "зависеть от + Genitiv."),
    ("Многие студенты работают ___ учёбы. (während)", "во время", "во время + Genitiv."),
    ("Когда я окончу школу, я ___ в университет. (поступить, 1. Person Singular, Futur)", "поступлю", "Vollendet: я поступлю."),
    ("Бен ___ практику в июле. (проходить, 3. Person Singular)", "проходит", "проходить практику = ein Praktikum absolvieren."),
    ("Вчера Мия ___ на собеседование. (пойти, weiblich)", "пошла", "пойти → пошёл, пошла, пошли."),
    ("Она ___ новую работу. (найти, weiblich, Präteritum)", "нашла", "найти → нашёл, нашла."),
    ("Он уже ___ диплом. (получить, männlich, Präteritum)", "получил", "получить, получил."),
    ("Лея ___ в университете. (учиться, 3. Person Singular)", "учится", "-тся nach der Frage что делает?"),
    ("Через пять лет я ___ инженером. (стать, 1. Person Singular, Futur)", "стану", "стать, стану, станешь, станет."),
    ("Изобретение ___ изменило мир. (компьютер, Genitiv)", "компьютера", "Genitiv Singular von компьютер: компьютера."),
    ("Московский университет основал в 1755 году Михаил ___. (Nachname)", "Ломоносов", "Lomonossow (1711–1765) war Gelehrter und Dichter."),
    ("Первый искусственный спутник Земли запустили в ___ году. (Jahreszahl)", "1957", "„Sputnik 1“ startete am 4. Oktober 1957."),
    ("Искусственный интеллект помогает ___. (врачи, Dativ)", "врачам", "помогать + Dativ Plural: врачам."),
]:
    cloze(q, [[a]], ex, "Überlege: Welche Wortform oder Präposition verlangt das Verb?")
mc("Welches Dokument beschreibt Ausbildung und Berufserfahrung?", ["резюме", "диплом", "стипендия", "собеседование"], 0, "Das резюме wird einer Bewerbung beigefügt.")
mc("Welcher Satz ist richtig? „Ich möchte Ärztin werden.“", ["Я хочу стать врачом.", "Я хочу стать врач.", "Я хочу стать врача.", "Я хочу стать врачу."], 0, "стать + Instrumental.")
mc("Welcher Satz mit „arbeiten an“ ist richtig?", ["Учёные работают над проектом.", "Учёные работают на проект.", "Учёные работают о проекте.", "Учёные работают с проектом над."], 0, "работать над + Instrumental.")
mc("Was bedeutet „удалённая работа“?", ["Arbeit von zu Hause oder von einem anderen Ort aus", "Arbeit im Ausland", "Nachtschicht", "Ferienjob"], 0, "удалённый = entfernt.")
mc("Wofür steht „вуз“?", ["höhere Bildungseinrichtung", "Vorstellungsgespräch", "Wirtschaftsverband", "Berufsschule"], 0, "вуз = высшее учебное заведение.")
mc("Welche Person gilt als Mathematikerin und war eine der ersten Professorinnen Europas?", ["Софья Ковалевская", "Анна Ахматова", "Валентина Терешкова", "Мария Кюри"], 0, "Sofja Kowalewskaja (1850–1891) lehrte in Stockholm.")
mc("Wer gilt als Pionier der Raumfahrttheorie?", ["Константин Циолковский", "Иван Павлов", "Антон Чехов", "Пётр Чайковский"], 0, "Ziolkowski (1857–1935) entwickelte grundlegende Ideen zur Raketentechnik.")
mc("Welchen Satz sagt man bei einer Bewerbung?", ["Я подаю заявление на эту работу.", "Я нашёл эту работу вчера.", "Я не люблю работу.", "Я закончил университет."], 0, "подавать заявление = sich bewerben/einen Antrag stellen.")
tf("Ein Stipendium ist eine finanzielle Unterstützung für Studierende oder Schüler.", True, "Richtig: стипендия.")
tf("„Безработица“ bedeutet, dass viele Menschen eine feste Arbeit haben.", False, "Falsch. безработица = Arbeitslosigkeit.")
tf("Nach „работать над“ steht der Genitiv.", False, "Falsch. работать над + Instrumental.")
tf("Nach „стать“ steht meist der Instrumental.", True, "Richtig: стать врачом.")
tf("Michail Lomonossow gilt als Gründer der Moskauer Universität (1755).", True, "Richtig.")
tf("Der erste Satellit hieß „Sputnik“.", True, "Richtig. спутник = Begleiter/Satellit.")
match("Ordne dem Beruf die Tätigkeit zu.", [["врач", "лечит людей"], ["учитель", "учит детей"], ["программист", "пишет программы"], ["журналист", "пишет статьи"], ["архитектор", "проектирует здания"]], "Berufe und Tätigkeiten gehören zusammen.")
match("Ordne der Person ihre wissenschaftliche Leistung zu.", [["Ломоносов", "Moskauer Universität 1755"], ["Циолковский", "Theorie der Raumfahrt"], ["Королёв", "Konstrukteur sowjetischer Raketen"], ["Ковалевская", "Mathematikerin und Professorin"], ["Павлов", "Nobelpreis für Physiologie 1904"]], "Wissenschaftler aus Russland haben die Welt geprägt.")
match("Ordne dem Verb die typische Wendung zu.", [["работать над", "работать над проектом"], ["поступить", "поступить в университет"], ["заниматься", "заниматься наукой"], ["интересоваться", "интересоваться техникой"], ["зависеть", "зависеть от опыта"]], "Die Rektion muss man als Wendung lernen.")
order("Bringe die Wörter in die richtige Reihenfolge: Mia hat sich um ein Praktikum beworben.", ["Мия", "подала", "заявление", "на практику."], "Мия подала заявление на практику.")
order("Bringe die Wörter in die richtige Reihenfolge: Die Wissenschaftler arbeiten an einem neuen Medikament.", ["Учёные", "работают", "над новым", "лекарством."], "Учёные работают над новым лекарством.")
order("Bringe die Wörter in die richtige Reihenfolge: Nach der Schule möchte Jonas Informatik studieren.", ["После школы", "Бен", "хочет", "изучать", "информатику."], "После школы Бен хочет изучать информатику.")
multi("Welche Wörter bezeichnen Berufe?", ["врач", "программист", "учёный", "диплом", "зарплата"], [0, 1, 2], "диплом und зарплата sind keine Berufe.")
multi("Welche Wörter gehören zum Bereich Wissenschaft?", ["исследование", "открытие", "изобретение", "зарплата", "собеседование"], [0, 1, 2], "зарплата und собеседование gehören zur Arbeitswelt.")
ru("Sag auf Russisch: Ich möchte Ärztin werden.", ["Я хочу стать врачом."], "стать + Instrumental.")
ru("Sag auf Russisch: Er arbeitet als Ingenieur.", ["Он работает инженером."], "работать + Instrumental.")
ru("Sag auf Russisch: Ich schreibe einen Lebenslauf.", ["Я пишу резюме."], "резюме ist unveränderlich (Neutrum).")
ru("Sag auf Russisch: Ich interessiere mich für Technik.", ["Я интересуюсь техникой."], "интересоваться + Instrumental.")
ru("Sag auf Russisch: Er hat ein Vorstellungsgespräch.", ["У него собеседование."], "У него + Nominativ des Besitzes.")
free("Schreibe 5–6 Sätze auf Russisch: Welchen Beruf oder welches Studium kannst du dir vorstellen? Nenne mindestens zwei Gründe.",
     "После школы я хочу изучать информатику. Мне нравится работать с компьютером. Я хочу стать программистом, потому что эта профессия интересная и хорошо оплачивается. Кроме того, программисты могут работать удалённо. Сначала я хочу пройти практику в компании.",
     ["Berufs- oder Studienwunsch genannt", "mindestens zwei Gründe", "passende Kasus (стать + Instrumental)", "kyrillisch geschrieben"])
# <<<END arbeit

# <<<BEGIN epochen
TOPICS.append({"id": "epochen", "name": "Epochen der Kunst und Literatur: Romantik, Realismus, Impressionismus", "grade": "11/12"})
topic("epochen")
vocab([("роман", "Roman", []), ("рассказ", "Erzählung", ["Kurzgeschichte"]), ("сюжет", "Handlung", ["Sujet", "Plot"]),
       ("поэт", "Dichter", ["Dichterin"]), ("писатель", "Schriftsteller", ["Schriftstellerin", "Autor"]),
       ("скульптор", "Bildhauer", ["Bildhauerin"]), ("портрет", "Porträt", ["Portrait"]),
       ("произведение", "Werk", ["Kunstwerk"]), ("герой", "Held", ["Figur", "Hauptfigur"]), ("эпоха", "Epoche", ["Zeitalter"]),
       ("впечатление", "Eindruck", []), ("пейзаж", "Landschaft", ["Landschaftsbild"]), ("жанр", "Genre", []),
       ("направление", "Richtung", ["Strömung", "Stilrichtung"]), ("драматург", "Dramatiker", ["Dramatikerin"]),
       ("реализм", "Realismus", [])], "Kunst und Literatur")
for q, a, ex in [
    ("«Евгений Онегин» написал Александр ___. (Nachname)", "Пушкин", "Puschkin (1799–1837) gilt als Begründer der modernen russischen Literatursprache."),
    ("«Война и мир» написал Лев ___. (Nachname)", "Толстой", "Tolstoi (1828–1910), der Roman erschien 1869."),
    ("«Преступление и наказание» написал Фёдор ___. (Nachname)", "Достоевский", "Dostojewski (1821–1881), psychologischer Realismus."),
    ("«Отцы и дети» написал Иван ___. (Nachname)", "Тургенев", "Turgenew (1818–1883), Roman von 1862."),
    ("«Вишнёвый сад» написал Антон ___. (Nachname)", "Чехов", "Tschechow (1860–1904) war Arzt und Schriftsteller."),
    ("«Герой нашего времени» написал Михаил ___. (Nachname)", "Лермонтов", "Lermontow (1814–1841), ein Dichter der Romantik."),
    ("«Мёртвые души» написал Николай ___. (Nachname)", "Гоголь", "Gogol (1809–1852)."),
    ("«Бурлаки на Волге» нарисовал Илья ___. (Nachname)", "Репин", "Repin (1844–1930) gehörte zu den Realisten."),
    ("«Девятый вал» нарисовал Иван ___. (Nachname)", "Айвазовский", "Aiwasowski (1817–1900) war ein Marinemaler der Romantik."),
    ("Балет «Лебединое озеро» написал Пётр ___. (Nachname)", "Чайковский", "Tschaikowski (1840–1893), Komponist der Romantik."),
    ("«Картинки с выставки» написал Модест ___. (Nachname)", "Мусоргский", "Mussorgski (1839–1881)."),
    ("«Девочку с персиками» нарисовал Валентин ___. (Nachname)", "Серов", "Serow (1865–1911), das Bild von 1887 zeigt impressionistische Einflüsse."),
    ("Константин ___ — русский импрессионист. (Nachname)", "Коровин", "Korowin (1861–1939) malte Licht und Stimmung."),
    ("Пушкин родился в ___ году. (Jahreszahl)", "1799", "Puschkin wurde 1799 in Moskau geboren."),
    ("Толстой написал «Войну и мир» в девятнадцатом ___. (Jahrhundert, Präpositiv)", "веке", "в веке: Präpositiv von век."),
    ("Реалисты изображают жизнь такой, ___ она есть. (wie)", "какая", "такой, какая она есть."),
    ("Чайковский — известный русский ___. (Beruf)", "композитор", "композитор = Komponist."),
    ("Мия любит читать ___ Чехова. (рассказ, Akkusativ Plural)", "рассказы", "Akkusativ Plural unbelebt: рассказы."),
    ("Картина ___ известным художником. (нарисовать, Kurzform, weiblich)", "нарисована", "Kurzform weiblich: нарисована."),
    ("Роман ___ в 1869 году. (написать, Kurzform, männlich)", "написан", "Kurzform männlich: написан."),
    ("Лея интересуется ___. (живопись, Instrumental)", "живописью", "интересоваться + Instrumental: живописью."),
    ("Мы смотрим картины ___ художников. (русский, Genitiv Plural)", "русских", "Genitiv Plural: русских."),
    ("Бен читает книгу ___ Достоевском. (о)", "о", "о + Präpositiv: о Достоевском."),
    ("Музей находится ___ Санкт-Петербурге. (в)", "в", "в + Präpositiv: в Санкт-Петербурге."),
]:
    cloze(q, [[a]], ex, "Denke an den Autor, das Werk oder die Epoche.")
mc("Welche Epoche betont Gefühl, Natur und die Sehnsucht des Einzelnen?", ["Romantik", "Realismus", "Naturalismus", "Klassizismus"], 0, "Romantik (романтизм): Gefühl, Fantasie, Natur.")
mc("Welche Epoche will die Wirklichkeit möglichst genau darstellen?", ["Realismus", "Romantik", "Impressionismus", "Barock"], 0, "Реализм zeigt Alltag und Gesellschaft wirklichkeitsnah.")
mc("Was ist typisch für den Impressionismus?", ["flüchtige Licht- und Stimmungseindrücke", "genaue Details ohne Licht", "streng geometrische Formen", "nur religiöse Themen"], 0, "Impressionisten malten den Augenblick, oft im Freien.")
mc("Was ist typisch für den Naturalismus?", ["Milieu und Vererbung bestimmen den Menschen; schonungslose Darstellung", "Flucht in Märchenwelten", "strenge Verse und antike Götter", "nur Landschaftsbilder"], 0, "Натурализм schildert soziale Not und Umstände sehr nüchtern, z. B. in Gorkis „На дне“.")
mc("Wer starb 1837 nach einem Duell?", ["Александр Пушкин", "Лев Толстой", "Антон Чехов", "Фёдор Достоевский"], 0, "Puschkin wurde in einem Duell verwundet.")
mc("Welcher Autor war von Beruf Arzt?", ["Антон Чехов", "Николай Гоголь", "Иван Тургенев", "Лев Толстой"], 0, "Tschechow praktizierte als Arzt und schrieb nebenbei.")
mc("Warum beginnt „Война и мир“ mit französischen Sätzen?", ["Der Adel sprach im 19. Jahrhundert oft Französisch.", "Tolstoi konnte nicht Russisch.", "Der Roman wurde in Paris gedruckt.", "Es war ein Fehler im Druck."], 0, "Die westeuropäische, vor allem französische Kultur prägte die Oberschicht.")
mc("Welche Stadt ließ Peter I. als „Fenster nach Europa“ gründen?", ["Санкт-Петербург", "Казань", "Новосибирск", "Сочи"], 0, "Sankt Petersburg entstand ab 1703.")
mc("Wer malte „Утро в сосновом лесу“?", ["Иван Шишкин", "Илья Репин", "Валентин Серов", "Василий Кандинский"], 0, "Schischkin (1832–1898) war ein Meister der Waldlandschaft.")
mc("Welcher Komponist schuf „Картинки с выставки“?", ["Модест Мусоргский", "Пётр Чайковский", "Сергей Рахманинов", "Дмитрий Шостакович"], 0, "Das Klavierwerk von 1874 erinnert an Bilder eines Freundes.")
mc("Wer sind die „передвижники“?", ["Maler, die ihre Ausstellungen durch das Land schickten", "Eisenbahnarbeiter", "Wanderschauspieler", "Zirkuskünstler"], 0, "Передвижники (die Wanderer) zeigten realistische Gemälde in vielen Städten.")
mc("Welcher Satz mit „gefallen“ ist richtig?", ["Мне нравится картина этого художника.", "Мне нравится картину этого художника.", "Я нравится картина этого художника.", "Мне нравятся картина этого художника."], 0, "Das Subjekt картина steht im Nominativ, die Person im Dativ: мне.")
tf("Der Realismus will die Wirklichkeit möglichst genau darstellen.", True, "Richtig.")
tf("Impressionisten malen vor allem flüchtige Eindrücke von Licht und Stimmung.", True, "Richtig.")
tf("Tschaikowski war ein berühmter Maler.", False, "Falsch. Tschaikowski war Komponist.")
tf("Puschkin gilt als Begründer der modernen russischen Literatursprache.", True, "Richtig.")
tf("Dostojewski schrieb das Theaterstück „Der Kirschgarten“.", False, "Falsch. Das schrieb Tschechow.")
tf("Westeuropäische Kulturen beeinflussten Kunst und Alltag in Russland.", True, "Richtig, z. B. Architektur, Sprache, Mode, Musik.")
match("Ordne dem Werk den Autor zu.", [["Евгений Онегин", "Пушкин"], ["Война и мир", "Толстой"], ["Отцы и дети", "Тургенев"], ["Вишнёвый сад", "Чехов"], ["Преступление и наказание", "Достоевский"], ["На дне", "Горький"]], "Die großen Werke des 19. und frühen 20. Jahrhunderts.")
match("Ordne der Epoche das Merkmal zu.", [["романтизм", "Gefühl, Natur, Sehnsucht"], ["реализм", "wirklichkeitsgetreue Darstellung"], ["импрессионизм", "Licht und flüchtiger Eindruck"], ["натурализм", "Milieu und Vererbung bestimmen das Leben"]], "Jede Epoche setzt andere Schwerpunkte.")
match("Ordne dem Künstler sein bekanntes Werk oder Genre zu.", [["Репин", "Gemälde „Treidler an der Wolga“"], ["Чайковский", "Ballett „Schwanensee“"], ["Мусоргский", "„Bilder einer Ausstellung“"], ["Айвазовский", "Meeresmalerei"], ["Серов", "Porträtmalerei"]], "Künstler und Werke einprägen.")
order("Bringe die Wörter in die richtige Reihenfolge: Puschkin schrieb den Roman „Eugen Onegin“.", ["Пушкин", "написал", "роман", "«Евгений Онегин»."], "Пушкин написал роман «Евгений Онегин».")
order("Bringe die Wörter in die richtige Reihenfolge: Mia liest gern Erzählungen von Tschechow.", ["Мия", "любит", "читать", "рассказы", "Чехова."], "Мия любит читать рассказы Чехова.")
order("Bringe die Wörter in die richtige Reihenfolge: Die Realisten zeigen das Leben, wie es ist.", ["Реалисты", "показывают", "жизнь", "такой,", "какая она есть."], "Реалисты показывают жизнь такой, какая она есть.")
multi("Welche Autoren gehören zur russischen Literatur des 19. Jahrhunderts?", ["Пушкин", "Толстой", "Достоевский", "Чехов", "Шекспир"], [0, 1, 2, 3], "Shakespeare lebte im 16./17. Jahrhundert in England.")
multi("Welche Namen gehören zu Komponisten?", ["Чайковский", "Мусоргский", "Рахманинов", "Репин", "Пушкин"], [0, 1, 2], "Repin war Maler, Puschkin Dichter.")
ru("Sag auf Russisch: Mein Lieblingsschriftsteller ist Tschechow.", ["Мой любимый писатель — Чехов.", "Мой любимый писатель - Чехов.", "Мой любимый писатель Чехов."], "писатель ist männlich: мой любимый писатель.")
ru("Sag auf Russisch: Das Bild gefällt mir.", ["Картина мне нравится.", "Мне нравится картина.", "Эта картина мне нравится.", "Мне нравится эта картина."], "нравиться + Dativ: мне.")
ru("Sag auf Russisch: Ich lese einen Roman.", ["Я читаю роман."], "читать + Akkusativ: роман.")
ru("Schreib das russische Wort für „Impressionismus“.", ["импрессионизм"], "импрессионизм schreibt man mit doppeltem с und einem н.")
ru("Schreib das russische Wort für „Romantik“ (Epoche).", ["романтизм"], "романтизм endet auf -изм.")
free("Schreibe 5–6 Sätze auf Russisch über ein Buch, ein Gemälde oder ein Musikstück aus dem russischsprachigen Raum, das du kennst oder kennenlernen möchtest. Nenne Epoche oder Stil und eine eigene Meinung.",
     "Я хочу рассказать о романе «Война и мир» Льва Толстого. Это произведение эпохи реализма. В романе описаны жизнь людей и война с Наполеоном. Мне кажется, что герои очень живые. Я думаю, что эту книгу интересно читать и сегодня.",
     ["Werk und Autor genannt", "Epoche oder Stil genannt", "eigene Meinung", "kyrillisch geschrieben"])
# <<<END epochen


def main(out):
    qs = [json.dumps({k: v for k, v in t.items() if k not in ("id", "explain", "hint")}, sort_keys=True) for t in T]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    qq = [t["q"] for t in T]
    dq = {q for q in qq if qq.count(q) > 1}
    assert not dq, dq
    pack = {"subject": "russisch", "version": 1, "title": "Russisch Klasse 6 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Russisch (zweite Fremdsprache ab Klasse 6) Gymnasium Thüringen, Erprobungsfassung 2026; "
                      "Wiederholung aus Klasse 6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")
    for tp in TOPICS:
        print(tp["id"], sum(1 for t in T if t["topic"] == tp["id"]))


if __name__ == "__main__":
    main(sys.argv[1])
