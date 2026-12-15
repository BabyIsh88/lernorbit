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


def main(out):
    qs = [json.dumps({k: v for k, v in t.items() if k not in ("id", "explain", "hint")}, sort_keys=True) for t in T]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    qq = [t["q"] for t in T]
    dq = {q for q in qq if qq.count(q) > 1}
    assert not dq, dq
    pack = {"subject": "russisch", "version": 1, "title": "Russisch Klasse 7/8 (Gymnasium Thüringen)",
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
