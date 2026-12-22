"""Erzeugt mathewelt/backend/mathewelt/packs/musik.json (Musik, Gymnasium Thüringen, Klasse 5 bis 10).

Aufruf: python tools/gen_musik.py mathewelt/backend/mathewelt/packs/musik.json

Grundlage ist der Lehrplan Musik für das Gymnasium Thüringen (Entwurf 2026, Klassenstufen 5 bis 10), Abschnitt 2.2
(Klassenstufe 7/8): Elementare Musiklehre, Musik und Form, Stimme und Gehör, Rock- und Popmusik, Barock und Klassik,
Musiktheater. Notenlehre und Instrumentenkunde aus Klasse 5/6 stehen als Wiederholung dabei.

Es gibt kein Audio: Alles Hörbare wird als Text beschrieben. Notennamen sind deutsch (h statt b, b = erniedrigtes h).
Antworten mit Notennamen, Akkorden und Tonarten sind strict (keine Tippfehler-Toleranz, sonst wäre „g-Dur“ fast
„d-Dur“); Groß- und Kleinschreibung zählt dabei nicht. Intervalle, Dreiklänge und Tonleitern prüft das Skript selbst.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"mus-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    t.update({k: v for k, v in kw.items() if v is not None})
    hint = hint or auto_hint(fmt, t)
    if hint:
        t["hint"] = hint
    t["explain"] = explain
    T.append(t)


def auto_hint(fmt, t):
    """Tipp, wenn keiner angegeben ist: eine falsche Antwort ausschließen, ein Paar oder den Anfang verraten."""
    if fmt == "mc":
        wrong = [o for i, o in enumerate(t["options"]) if i != t["answer"]]
        return f"Diese Antwort kannst du ausschließen: „{wrong[-1]}“."
    if fmt == "multi":
        n = len(t["answer"])
        return f"Es sind {n} Antworten richtig." if n > 1 else "Nur eine Antwort ist richtig."
    if fmt == "match":
        a, b = t["pairs"][0]
        return f"Zum Start: „{a}“ gehört zu „{b}“."
    if fmt == "order":
        return f"Am Anfang steht „{t['items'][0]}“."
    if fmt == "short":
        a = t["answers"][0]
        if len(a) > 3 and not a[0].isdigit():
            return f"Die Antwort beginnt mit „{a[0]}“."
    if fmt == "cloze":
        a = t["gaps"][0][0]
        if len(a) > 3 and not a[0].isdigit():
            return f"Die erste Lücke beginnt mit „{a[0]}“."
    return ""


def mc(q, options, answer, explain, hint=""):
    add("mc", q, explain, hint, options=options, answer=answer)


def multi(q, options, answer, explain, hint=""):
    add("multi", q, explain, hint, options=options, answer=answer)


def tf(q, answer, explain, hint=""):
    add("tf", q, explain, hint, answer=answer)


def short(q, answers, explain, hint="", strict=False):
    add("short", q, explain, hint, answers=answers, strict=True if strict else None)


def calc(q, answer, explain, hint=""):
    """Zahlantwort; das Zahlwort gilt auch."""
    words = {1: "eins", 2: "zwei", 3: "drei", 4: "vier", 5: "fünf", 6: "sechs", 7: "sieben", 8: "acht",
             10: "zehn", 11: "elf", 12: "zwölf", 16: "sechzehn"}
    ans = [str(answer)] + ([words[answer]] if answer in words else [])
    add("short", q, explain, hint, answers=ans, strict=True)


def cloze(q, gaps, explain, hint="", strict=False):
    add("cloze", q, explain, hint, gaps=gaps, strict=True if strict else None)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def free(q, model, criteria):
    cur["n"] += 1
    T.append({"id": f"mus-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
              "model": model, "criteria": criteria})


# ------------------------------------------------------------------ Musiktheorie zum Selbstprüfen
L = "cdefgah"
BASE = dict(c=0, d=2, e=4, f=5, g=7, a=9, h=11)
SPECIAL = {"b": ("h", -1), "es": ("e", -1), "as": ("a", -1)}
QUAL = {(1, 0): "reine Prime", (2, 1): "kleine Sekunde", (2, 2): "große Sekunde", (3, 3): "kleine Terz",
        (3, 4): "große Terz", (4, 5): "reine Quarte", (4, 6): "übermäßige Quarte", (5, 7): "reine Quinte",
        (5, 6): "verminderte Quinte", (6, 8): "kleine Sexte", (6, 9): "große Sexte", (7, 10): "kleine Septime",
        (7, 11): "große Septime"}


def pitch(n):
    n = n.lower()
    if n in SPECIAL:
        letter, acc = SPECIAL[n]
    else:
        letter, rest = n[0], n[1:]
        acc = rest.count("is") - rest.count("es")
        assert rest.replace("is", "").replace("es", "") == "", n
    return letter, (BASE[letter] + acc) % 12


def ivl(a, b):
    """Intervall aufwärts von a nach b (innerhalb einer Oktave)."""
    la, sa = pitch(a)
    lb, sb = pitch(b)
    return QUAL[((L.index(lb) - L.index(la)) % 7 + 1, (sb - sa) % 12)]


def triad(r, t, f):
    assert ivl(r, f) == "reine Quinte", (r, t, f)
    return {"große Terz": "Dur", "kleine Terz": "Moll"}[ivl(r, t)]


def scale_ok(notes, kind):
    steps = [(pitch(b)[1] - pitch(a)[1]) % 12 for a, b in zip(notes, notes[1:])]
    letters = [pitch(n)[0] for n in notes]
    assert all((L.index(b) - L.index(a)) % 7 == 1 for a, b in zip(letters, letters[1:])), notes
    want = [2, 2, 1, 2, 2, 2, 1] if kind == "Dur" else [2, 1, 2, 2, 1, 2, 2]
    assert steps == want, (notes, steps)


def tones(seq):
    """Erlaubte Schreibweisen einer Tonfolge: „g h d“, „g-h-d“, „g, h, d“, „ghd“ …"""
    out = []
    for sep in (" ", "-", " - ", " – ", ", ", ""):
        s = sep.join(seq)
        if s not in out:
            out.append(s)
    return out


def notes(q, seq, explain, hint=""):
    add("short", q, explain, hint, answers=tones(seq), strict=True)


def key(root, kind):
    """Schreibweisen von Tonart- und Akkordnamen, z. B. „G-Dur“, „G Dur“, „G“ oder „e-Moll“, „Em“."""
    r = root[0].upper() + root[1:] if kind == "Dur" else root
    out = [f"{r}{s}{kind}" for s in ("-", " ", "")]
    out += [f"{r}-{kind}-Dreiklang", f"{r}-{kind}-Akkord"]
    out.append(r if kind == "Dur" else f"{root[0].upper() + root[1:]}m")
    return out


def keyq(q, root, kind, explain, hint=""):
    add("short", q, explain, hint, answers=key(root, kind), strict=True)


W56 = "Wiederholung aus Klasse 5/6. Der Lehrplan verlangt, diese Grundlagen in Klasse 7/8 sicher anzuwenden."
TOPICS = [
    {"id": "notenlehre", "name": "Notenschrift, Stammtöne und Vorzeichen (Wiederholung)", "grade": "5/6", "note": W56},
    {"id": "instrumente", "name": "Instrumentenkunde (Wiederholung)", "grade": "5/6", "note": W56},
    {"id": "rhythmus", "name": "Notenwerte, Takte und Rhythmus", "grade": "7/8"},
    {"id": "tonleitern", "name": "Tonleitern und Tonarten: Dur und Moll", "grade": "7/8"},
    {"id": "intervalle", "name": "Intervalle", "grade": "7/8"},
    {"id": "dreiklaenge", "name": "Dreiklänge, Akkordsymbole, Kadenz und 4-Chord-Song", "grade": "7/8"},
    {"id": "form_blues", "name": "Motiv, Thema, Form und Blues", "grade": "7/8"},
    {"id": "stimme", "name": "Stimme und Gehör", "grade": "7/8"},
    {"id": "rockpop", "name": "Rock- und Popmusik", "grade": "7/8"},
    {"id": "barock", "name": "Barock: Bach und das Concerto grosso", "grade": "7/8"},
    {"id": "klassik", "name": "Wiener Klassik", "grade": "7/8"},
    {"id": "musiktheater", "name": "Musiktheater und Opernhaus", "grade": "7/8"},
    {"id": "notennamen", "name": "Notennamen lesen und erweitern", "grade": "7/8"},
]

# ================================================================== Notenschrift, Stammtöne, Vorzeichen (5/6)
topic("notenlehre")
mc("Aus wie vielen Linien besteht ein Notensystem?", ["5", "4", "6", "3"], 0,
   "Ein Notensystem hat fünf Linien und dazwischen vier Zwischenräume.")
notes("Schreibe die sieben Stammtöne in der richtigen Reihenfolge auf, beginnend mit c.", list("cdefgah"),
      "Die Stammtöne heißen c, d, e, f, g, a, h. Danach beginnt die Reihe wieder mit c.",
      "Im Deutschen heißt der Ton nach a nicht b.")
mc("Welcher Stammton folgt auf a, wenn man aufwärts geht?", ["h", "b", "c", "g"], 0,
   "Im Deutschen heißt der Stammton nach a „h“. Das „b“ ist bei uns das erniedrigte h.")
tf("Im Deutschen heißt der Stammton zwischen a und c „b“.", False,
   "Der Stammton heißt h. Das b ist ein abgeleiteter Ton: das um einen Halbton erniedrigte h. Im Englischen heißt h „B“.")
mc("Welcher Notenschlüssel heißt auch G-Schlüssel?", ["Violinschlüssel", "Bassschlüssel", "Altschlüssel", "Tenorschlüssel"], 0,
   "Der Violinschlüssel legt fest, wo das g' liegt: Er windet sich um die zweite Linie von unten.")
mc("Um welche Linie windet sich der Violinschlüssel?", ["um die 2. Linie von unten", "um die 1. Linie", "um die mittlere Linie",
   "um die oberste Linie"], 0, "Auf der zweiten Linie liegt im Violinschlüssel der Ton g'. Daher kommt der Name G-Schlüssel.")
mc("Wie nennt man den Bassschlüssel noch?", ["F-Schlüssel", "G-Schlüssel", "C-Schlüssel", "Tiefschlüssel"], 0,
   "Die zwei Punkte des Bassschlüssels umschließen die 4. Linie. Dort liegt der Ton f (kleines f).")
short("Wie heißen die kurzen Linien, mit denen man Noten über oder unter dem Notensystem schreibt?", ["Hilfslinien", "Hilfslinie"],
      "Mit Hilfslinien erweitert man das Notensystem nach oben und unten.")
mc("Wo steht das c' im Violinschlüssel?", ["auf der ersten Hilfslinie unter dem Notensystem", "auf der untersten Linie",
   "im ersten Zwischenraum", "auf der obersten Linie"], 0,
   "Das c' (eingestrichenes c) bekommt eine eigene kleine Hilfslinie unter dem Notensystem.")
match("Ordne den Linien im Violinschlüssel (von unten gezählt) die Töne zu.",
      [["1. Linie", "e'"], ["2. Linie", "g'"], ["3. Linie", "h'"], ["4. Linie", "d''"], ["5. Linie", "f''"]],
      "Auf den Linien liegen e' – g' – h' – d'' – f''. Jeder Ton ist eine Terz vom nächsten entfernt.",
      "Die 2. Linie gibt der Violinschlüssel vor.")
match("Ordne den Zwischenräumen im Violinschlüssel (von unten gezählt) die Töne zu.",
      [["1. Zwischenraum", "f'"], ["2. Zwischenraum", "a'"], ["3. Zwischenraum", "c''"], ["4. Zwischenraum", "e''"]],
      "Die Zwischenräume ergeben von unten f' – a' – c'' – e''.", "Ein Zwischenraum liegt immer einen Stammton über der Linie darunter.")
mc("Was bewirkt ein Kreuz (♯) vor einer Note?", ["Es erhöht den Ton um einen Halbton.", "Es erniedrigt den Ton um einen Halbton.",
   "Es erhöht den Ton um einen Ganzton.", "Es hebt ein Vorzeichen auf."], 0,
   "Das Kreuz erhöht um einen Halbton. Der Name bekommt dann die Endung -is, z. B. f → fis.")
mc("Was bewirkt ein b (♭) vor einer Note?", ["Es erniedrigt den Ton um einen Halbton.", "Es erhöht den Ton um einen Halbton.",
   "Es macht den Ton lauter.", "Es verlängert die Note."], 0,
   "Das b erniedrigt um einen Halbton. Meist bekommt der Name die Endung -es, z. B. d → des.")
short("Wie heißt das Zeichen (♮), das ein Kreuz oder ein b wieder aufhebt?", ["Auflösungszeichen", "Auflöser", "Auflösezeichen"],
      "Nach dem Auflösungszeichen gilt wieder der Stammton.")
short("Der Ton f wird mit einem Kreuz erhöht. Wie heißt er nun?", ["fis"],
      "Erhöhte Töne bekommen die Endung -is: f → fis.", strict=True)
short("Der Ton c wird mit einem Kreuz erhöht. Wie heißt er nun?", ["cis"], "c → cis.", strict=True)
short("Der Ton g wird mit einem Kreuz erhöht. Wie heißt er nun?", ["gis"], "g → gis.", strict=True)
short("Der Ton d wird mit einem b erniedrigt. Wie heißt er nun?", ["des"], "Erniedrigte Töne bekommen meist die Endung -es: d → des.",
      strict=True)
short("Der Ton e wird mit einem b erniedrigt. Wie heißt er nun?", ["es"],
      "Bei Vokalen fällt das e der Endung weg: aus e-es wird einfach es.", "Hier gibt es eine Ausnahme bei der Endung.", strict=True)
short("Der Ton a wird mit einem b erniedrigt. Wie heißt er nun?", ["as"], "a wird zu as (nicht „aes“).", strict=True)
short("Der Ton h wird um einen Halbton erniedrigt. Wie heißt er nun?", ["b"],
      "Das erniedrigte h heißt im Deutschen b. Das ist die wichtigste Ausnahme.", "Es ist der kürzeste Notenname überhaupt.", strict=True)
short("Der Ton h wird mit einem Kreuz erhöht. Wie heißt er nun?", ["his"],
      "h → his. Auf dem Klavier ist das dieselbe Taste wie c.", strict=True)
cloze("Erhöhte Töne bekommen die Endung ___, erniedrigte Töne meist die Endung ___.", [["is", "-is"], ["es", "-es"]],
      "fis, cis, gis … sind erhöht; des, ges, ces … sind erniedrigt.", strict=True)
tf("Ein Versetzungszeichen, das mitten im Stück vor einer Note steht, gilt bis zum Ende dieses Taktes.", True,
   "Nach dem Taktstrich gilt es nicht mehr – außer es steht als Vorzeichen am Anfang der Zeile.")
mc("Wie sind die schwarzen Tasten auf der Klaviatur angeordnet?", ["abwechselnd in Zweier- und Dreiergruppen",
   "immer einzeln zwischen zwei weißen Tasten", "in Vierergruppen", "in gleichmäßigen Abständen ohne Lücken"], 0,
   "Zweier- und Dreiergruppen wechseln sich ab. Daran findet man sich auf der Klaviatur zurecht.")
mc("Welche weiße Taste liegt direkt links neben der Zweiergruppe der schwarzen Tasten?", ["c", "d", "f", "a"], 0,
   "Links von den zwei schwarzen Tasten liegt immer ein c.", "Mit diesem Ton beginnt die C-Dur-Tonleiter.")
mc("Welche weiße Taste liegt direkt links neben der Dreiergruppe der schwarzen Tasten?", ["f", "c", "g", "h"], 0,
   "Links von den drei schwarzen Tasten liegt das f.")
multi("Zwischen welchen Stammtönen liegt auf der Klaviatur keine schwarze Taste?", ["e und f", "h und c", "c und d", "g und a"],
      [0, 1], "Zwischen e–f und h–c liegt nur ein Halbtonschritt, deshalb fehlt dort die schwarze Taste.")
mc("Welchen Abstand haben zwei direkt benachbarte Tasten auf dem Klavier (weiß oder schwarz)?", ["einen Halbton", "einen Ganzton",
   "eine Terz", "eine Oktave"], 0, "Von jeder Taste zur nächsten ist es ein Halbtonschritt – der kleinste Schritt auf dem Klavier.")
tf("fis und ges spielt man auf dem Klavier mit derselben Taste.", True,
   "Beide liegen auf der schwarzen Taste zwischen f und g. Ein Ton mit zwei Namen heißt enharmonische Verwechslung.")
short("Wie nennt man es, wenn ein Ton zwei verschiedene Namen haben kann, z. B. fis und ges?",
      ["enharmonische Verwechslung", "Enharmonik", "enharmonisch", "enharmonische Verwechselung"],
      "Fis und ges klingen auf dem Klavier gleich. Welchen Namen man schreibt, hängt von der Tonart ab.")
calc("Wie viele Halbtonschritte umfasst eine Oktave?", 12,
     "Von c bis zum nächsten c sind es 12 Halbtöne: 7 weiße und 5 schwarze Tasten.", "Zähle weiße und schwarze Tasten.")
short("Wie nennt man den Abstand von c nach d, der aus zwei Halbtönen besteht?", ["Ganzton", "Ganztonschritt", "ganzer Ton"],
      "Zwei Halbtöne ergeben einen Ganzton. Zwischen c und d liegt die schwarze Taste cis.")
mc("Welcher Ton liegt genau eine Oktave über c'?", ["c''", "c", "h'", "d''"], 0,
   "Eine Oktave höher hat der Ton denselben Namen, aber einen Strich mehr: c' → c''.")
match("Ordne die Dynamikzeichen ihrer Bedeutung zu.", [["pp", "sehr leise"], ["p", "leise"], ["mf", "mittellaut"], ["f", "laut"],
      ["ff", "sehr laut"]], "Die Zeichen kommen aus dem Italienischen: piano (leise), forte (laut), mezzo (halb).")
order("Ordne die Dynamikzeichen von leise nach laut.", ["pp", "p", "mp", "mf", "f", "ff"],
      "pianissimo – piano – mezzopiano – mezzoforte – forte – fortissimo.")
mc("Was bedeutet „crescendo“?", ["allmählich lauter werden", "allmählich leiser werden", "schneller werden", "langsamer werden"], 0,
   "Crescendo heißt „wachsend“. In Noten steht oft eine sich öffnende Gabel <.")
mc("Was bedeutet „decrescendo“?", ["allmählich leiser werden", "allmählich lauter werden", "plötzlich laut", "kurz und abgestoßen"], 0,
   "Decrescendo (oder diminuendo) heißt leiser werden. Zeichen: eine sich schließende Gabel >.")
match("Ordne die Tempobezeichnungen zu.", [["Largo", "sehr langsam, breit"], ["Andante", "gehend, ruhig"],
      ["Allegro", "schnell, munter"], ["Presto", "sehr schnell"]], "Tempobezeichnungen sind meist italienisch.")
order("Ordne die Tempobezeichnungen von langsam nach schnell.", ["Largo", "Adagio", "Andante", "Allegro", "Presto"],
      "Largo und Adagio sind langsam, Andante ist gehend, Allegro schnell, Presto sehr schnell.")
mc("Was bedeutet „staccato“ (Punkt über oder unter der Note)?", ["kurz und abgestoßen spielen", "gebunden spielen",
   "laut spielen", "die Note verlängern"], 0, "Staccato-Töne werden kurz gespielt, sodass kleine Lücken entstehen.")
mc("Was bedeutet „legato“?", ["Töne gebunden, ohne Lücke spielen", "Töne kurz abstoßen", "Töne sehr leise spielen",
   "Töne betonen"], 0, "Legato heißt gebunden. In Noten zeigt das oft ein Bogen über mehreren verschiedenen Tönen.")
mc("Was bedeutet eine Fermate (Bogen mit Punkt über der Note)?", ["Der Ton wird länger ausgehalten als notiert.",
   "Der Ton wird ausgelassen.", "Der Ton wird eine Oktave höher gespielt.", "Das Stück wird wiederholt."], 0,
   "Bei einer Fermate hält man den Ton nach Gefühl länger aus. Oft gibt der Dirigent das Ende an.")
match("Ordne die musikalischen Parameter zu.", [["Dynamik", "Lautstärke"], ["Tempo", "Geschwindigkeit"],
      ["Artikulation", "Art, wie Töne verbunden oder getrennt werden"], ["Tonhöhe", "hoch oder tief"],
      ["Klangfarbe", "typischer Klang eines Instruments oder einer Stimme"]],
      "Mit diesen Parametern kann man jede Musik beschreiben.")
mc("Was bedeutet „ritardando“?", ["langsamer werden", "schneller werden", "leiser werden", "lauter werden"], 0,
   "Ritardando (rit.) heißt allmählich langsamer. Das Gegenteil ist accelerando.")
mc("Was bedeutet „accelerando“?", ["schneller werden", "langsamer werden", "lauter werden", "wiederholen"], 0,
   "Accelerando (accel.) heißt allmählich schneller werden – wie beim Gasgeben im Auto (Akzelerator).")
tf("Grafische Notation stellt Musik mit Linien, Formen und Bildern statt mit Noten dar.", True,
   "Grafische Notation zeigt z. B. Lautstärke als Dicke einer Linie oder Tonhöhe als Höhe auf dem Blatt.")
mc("Eine Melodie geht Ton für Ton nach oben, ohne Sprünge. Wie verläuft sie?", ["schrittweise aufwärts", "sprunghaft abwärts",
   "gleichbleibend auf einem Ton", "wellenförmig"], 0, "Kleine Schritte von Ton zu Nachbarton nennt man schrittweise Bewegung.")
mc("Welchen Ton kennzeichnet der Bassschlüssel mit seinen beiden Punkten?", ["f (kleines f)", "g'", "c'", "a"], 0,
   "Die Punkte liegen um die 4. Linie. Dort steht im Bassschlüssel das kleine f.")
cloze("Die Tonhöhe einer Note erkennt man an ihrer Lage im ___. Der Notenschlüssel steht immer am ___ jeder Notenzeile.",
      [["Notensystem", "Notenliniensystem", "Liniensystem", "System", "Notenlinien"], ["Anfang", "Beginn"]],
      "Je höher die Note im System steht, desto höher klingt sie. Der Schlüssel legt die Tonhöhe fest.")
mc("In welcher Sprache sind die meisten Vortragsbezeichnungen wie forte, piano oder allegro?", ["Italienisch", "Latein",
   "Französisch", "Englisch"], 0, "Viele Fachbegriffe stammen aus Italien, wo im 17. Jahrhundert viel Musik gedruckt wurde.")
tf("Ein Ton im Notensystem klingt umso höher, je weiter oben er steht.", True,
   "Oben im System stehen hohe Töne, unten tiefe Töne.")
free("Beschreibe, wie du auf einer Klaviatur den Ton c findest, und erkläre, wie du von dort aus das f findest.",
     "Die schwarzen Tasten sind in Zweier- und Dreiergruppen angeordnet. Das c ist die weiße Taste direkt links neben der "
     "Zweiergruppe. Von c aus zählt man die weißen Tasten weiter: c, d, e, f. Das f liegt direkt links neben der Dreiergruppe.",
     ["c links neben der Zweiergruppe", "f über Abzählen oder Dreiergruppe gefunden"])
mc("Zwei Noten stehen auf derselben Linie, vor der zweiten steht ein Kreuz. Wie unterscheiden sich die Töne?",
   ["Der zweite Ton ist einen Halbton höher.", "Der zweite Ton ist eine Oktave höher.", "Sie klingen genau gleich.",
    "Der zweite Ton ist einen Halbton tiefer."], 0, "Das Kreuz erhöht um einen Halbton, die Lage im System bleibt gleich.")

# ================================================================== Instrumentenkunde (5/6)
topic("instrumente")
match("Ordne die Instrumente ihrer Gruppe zu.", [["Violine", "Streichinstrument"], ["Trompete", "Blechblasinstrument"],
      ["Klarinette", "Holzblasinstrument"], ["Pauke", "Schlaginstrument"], ["Gitarre", "Zupfinstrument"]],
      "Die Gruppen richten sich danach, wie der Ton erzeugt wird.")
mc("Die Querflöte ist meist aus Metall. Zu welcher Gruppe gehört sie trotzdem?", ["Holzblasinstrumente", "Blechblasinstrumente",
   "Schlaginstrumente", "Streichinstrumente"], 0,
   "Entscheidend ist die Tonerzeugung: Die Luft bricht sich an einer Kante. Früher waren Flöten aus Holz.",
   "Bei Blechbläsern schwingen die Lippen im Mundstück.")
mc("Zu welcher Instrumentengruppe gehört das Saxophon?", ["Holzblasinstrumente", "Blechblasinstrumente", "Tasteninstrumente",
   "Schlaginstrumente"], 0, "Das Saxophon ist aus Metall, aber der Ton entsteht wie bei der Klarinette mit einem Rohrblatt.")
mc("Wie entsteht der Ton bei Blechblasinstrumenten?", ["Die Lippen schwingen im Mundstück.", "Ein Rohrblatt schwingt.",
   "Die Luft bricht sich an einer Kante.", "Eine Saite wird gezupft."], 0,
   "Der Spieler presst die Lippen an das Mundstück und lässt sie beim Blasen schwingen („Lippen summen“).")
mc("Wie entsteht der Ton bei der Klarinette?", ["Ein einfaches Rohrblatt schwingt am Mundstück.", "Die Lippen schwingen im Kesselmundstück.",
   "Die Luft bricht sich an einer Kante.", "Zwei Rohrblätter schlagen gegeneinander."], 0,
   "Die Klarinette hat ein einfaches Rohrblatt, das auf das Mundstück geschnallt ist.")
mc("Welches Instrument wird mit einem Doppelrohrblatt gespielt?", ["Oboe", "Klarinette", "Querflöte", "Trompete"], 0,
   "Bei Oboe und Fagott schwingen zwei Rohrblätter gegeneinander.")
order("Ordne die Streichinstrumente von hoch nach tief.", ["Violine", "Viola (Bratsche)", "Violoncello", "Kontrabass"],
      "Je größer das Instrument, desto länger die Saiten und desto tiefer der Klang.")
short("Wie heißt die Viola noch?", ["Bratsche"], "Viola und Bratsche sind dasselbe Instrument. Sie klingt etwas tiefer als die Geige.")
short("Wie lautet die kurze Bezeichnung für das Violoncello?", ["Cello"], "Im Alltag sagt man fast immer Cello.")
mc("Womit streicht man die Saiten eines Streichinstruments?", ["mit einem Bogen, der mit Rosshaar bespannt ist",
   "mit einem Plektrum", "mit einem Schlägel", "mit einem Metallstab"], 0,
   "Der Bogen ist mit Pferdehaar bespannt. Damit es gut greift, reibt man es mit Kolophonium (Harz) ein.")
short("Wie heißt die Spielweise, bei der man die Saiten eines Streichinstruments mit den Fingern zupft?", ["pizzicato", "Pizzikato"],
      "Pizzicato (pizz.) heißt gezupft. Danach steht „arco“: wieder mit dem Bogen.")
mc("Wie entsteht der Ton beim Klavier?", ["Filzhämmerchen schlagen Saiten an.", "Saiten werden gezupft.",
   "Luft strömt durch Pfeifen.", "Metallplatten werden angeschlagen."], 0,
   "Beim Drücken einer Taste schlägt ein Hammer gegen die Saiten. Das Klavier hat also Saiten im Inneren.")
mc("Wie entsteht der Ton beim Cembalo?", ["Die Saiten werden durch kleine Kiele angerissen (gezupft).", "Hämmerchen schlagen die Saiten an.",
   "Luft strömt durch Pfeifen.", "Ein Bogen streicht über die Saiten."], 0,
   "Das Cembalo zupft die Saiten. Deshalb kann man auf ihm kaum lauter oder leiser spielen.")
mc("Wie entsteht der Ton bei der Orgel?", ["Luft strömt durch Pfeifen.", "Saiten werden angeschlagen.", "Fell wird angeschlagen.",
   "Lippen schwingen im Mundstück."], 0, "Ein Gebläse schickt Luft in die Pfeifen. Große Orgeln haben tausende Pfeifen.")
mc("Welches Blechblasinstrument verändert die Tonhöhe mit einem Zug statt mit Ventilen?", ["Posaune", "Trompete", "Tuba", "Horn"], 0,
   "Bei der Posaune verlängert der Zug das Rohr: Je weiter ausgezogen, desto tiefer der Ton.")
mc("Welches ist das tiefste Blechblasinstrument im Sinfonieorchester?", ["Tuba", "Trompete", "Horn", "Posaune"], 0,
   "Die Tuba hat das längste Rohr der Blechbläser und klingt am tiefsten.")
mc("Welches Holzblasinstrument klingt am tiefsten?", ["Fagott", "Oboe", "Querflöte", "Klarinette"], 0,
   "Das Fagott hat ein langes, geknicktes Rohr und spielt die Bassstimme der Holzbläser.")
mc("Welches Instrument spielt die höchsten Töne der Holzbläser?", ["Piccoloflöte", "Fagott", "Klarinette", "Oboe"], 0,
   "Die Piccoloflöte ist eine kleine Querflöte und klingt eine Oktave höher als die normale Flöte.")
multi("Welche Instrumente sind Schlaginstrumente?", ["Pauke", "Xylophon", "Triangel", "Harfe", "Horn"], [0, 1, 2],
      "Pauke, Xylophon und Triangel werden angeschlagen. Die Harfe wird gezupft, das Horn geblasen.")
mc("Welches Schlaginstrument hat eine bestimmte Tonhöhe und wird oft mit einem Pedal umgestimmt?", ["Pauke", "Becken",
   "Triangel", "kleine Trommel"], 0, "Die Pauke ist ein großer Kessel mit Fell. Mit dem Pedal spannt man das Fell stärker oder schwächer.")
tf("Ein Xylophon hat Klangplatten aus Holz.", True, "Xylon ist griechisch und heißt Holz. Ein Metallophon hat Metallplatten.")
tf("Die Harfe ist ein Streichinstrument.", False, "Die Harfe wird gezupft. Sie ist ein Zupfinstrument.")
match("Wie entsteht der Ton? Ordne zu.", [["Gitarre", "Saite wird gezupft"], ["Violine", "Saite wird gestrichen"],
      ["Trommel", "Fell wird angeschlagen"], ["Trompete", "Lippen schwingen im Mundstück"],
      ["Blockflöte", "Luft bricht sich an einer Kante"]], "Die Art der Tonerzeugung bestimmt die Instrumentengruppe.")
match("Instrumente kann man auch nach dem schwingenden Teil ordnen. Ordne zu.", [["Chordophon", "eine Saite schwingt"],
      ["Aerophon", "eine Luftsäule schwingt"], ["Membranophon", "ein gespanntes Fell schwingt"],
      ["Idiophon", "der Instrumentenkörper selbst schwingt"], ["Elektrophon", "der Klang entsteht elektronisch"]],
      "Diese Einteilung nutzen Musikwissenschaftler weltweit.", "chorda = Saite, aer = Luft, membrana = Haut")
mc("Zu welcher Gruppe gehört ein Becken (Metallscheibe) nach dem schwingenden Teil?", ["Idiophon", "Membranophon", "Chordophon",
   "Aerophon"], 0, "Beim Becken schwingt das Metall selbst. Es hat kein Fell und keine Saite.")
mc("Wozu dient der hohle Resonanzkörper einer Gitarre?", ["Er verstärkt den Klang der Saiten.", "Er stimmt die Saiten.",
   "Er macht den Ton höher.", "Er dämpft den Ton ab."], 0,
   "Die Saite allein ist sehr leise. Der Holzkörper schwingt mit und macht den Klang laut und voll.")
tf("Je kürzer der schwingende Teil einer Saite ist, desto höher klingt sie.", True,
   "Deshalb drückt man die Saite auf das Griffbrett: Der schwingende Teil wird kürzer, der Ton höher.")
tf("Je dicker eine Saite ist, desto tiefer klingt sie (bei gleicher Länge und Spannung).", True,
   "Dicke Saiten schwingen langsamer. Bei der Gitarre ist die dickste Saite die tiefste.")
cloze("Bei Saiteninstrumenten gilt: Je straffer eine Saite gespannt ist, desto ___ klingt sie.", [["höher", "hoher"]],
      "Beim Stimmen dreht man am Wirbel: mehr Spannung, höherer Ton.")
tf("Je länger die schwingende Luftsäule eines Blasinstruments ist, desto höher klingt der Ton.", False,
   "Es ist umgekehrt: Lange Rohre klingen tief (Tuba), kurze Rohre hoch (Piccoloflöte).")
mc("Wie viele Ventile hat eine Trompete normalerweise?", ["3", "1", "5", "7"], 0,
   "Mit drei Ventilen kann man das Rohr auf verschiedene Weise verlängern und so alle Töne spielen.")
mc("Wie viele Saiten hat eine normale Konzertgitarre?", ["6", "4", "5", "12"], 0, "Die Gitarre hat sechs Saiten: E – A – d – g – h – e'.")
mc("Wie viele Saiten hat eine Ukulele?", ["4", "6", "5", "3"], 0, "Die Ukulele hat vier Saiten und ist deshalb schnell zu lernen.")
mc("Wie viele Saiten hat eine Violine?", ["4", "5", "6", "3"], 0, "Die Geige hat vier Saiten: g, d', a', e''.")
mc("Welches Instrument gibt im Sinfonieorchester beim Stimmen meist den Ton a vor?", ["Oboe", "Pauke", "Tuba", "Harfe"], 0,
   "Die Oboe hat einen klaren, durchdringenden Ton, nach dem sich alle richten.")
short("Wie nennt man die Person, die ein Orchester leitet?", ["Dirigent", "Dirigentin", "Dirigent/in"],
      "Der Dirigent gibt Tempo und Einsätze vor und gestaltet die Musik.")
mc("Wo sitzen die Streicher meist im Sinfonieorchester?", ["vorn im Halbkreis um den Dirigenten", "ganz hinten",
   "hinter dem Schlagwerk", "auf einer Empore"], 0,
   "Die Streicher sind die größte Gruppe und sitzen vorn. Bläser und Schlagwerk sitzen weiter hinten.")
order("Ordne diese Holzblasinstrumente von hoch nach tief.", ["Piccoloflöte", "Querflöte", "Fagott", "Kontrafagott"],
      "Das Kontrafagott ist noch eine Oktave tiefer als das Fagott.")
order("Ordne diese Blechblasinstrumente von hoch nach tief.", ["Trompete", "Posaune", "Tuba"],
      "Die Trompete ist das höchste, die Tuba das tiefste Blechblasinstrument.")
mc("Welches dieser Instrumente ist ein Tasteninstrument?", ["Orgel", "Harfe", "Fagott", "Pauke"], 0,
   "Orgel, Klavier, Cembalo und Keyboard spielt man über Tasten.")
multi("Welche dieser Instrumente haben Saiten?", ["Klavier", "Harfe", "Kontrabass", "Xylophon", "Klarinette"], [0, 1, 2],
      "Auch im Klavier schwingen Saiten. Das Xylophon hat Holzplatten, die Klarinette ein Rohrblatt.")
short("Dieses Instrument ist aus Metall, hat ein Rohrblatt und ist nach dem Belgier Adolphe Sax benannt. Wie heißt es?",
      ["Saxophon", "Saxofon"], "Adolphe Sax erfand das Saxophon um 1840. Es ist im Jazz besonders beliebt.")
mc("Was bewirkt ein Dämpfer in der Trompete?", ["Der Klang wird leiser und verändert seine Farbe.", "Der Ton wird höher.",
   "Der Ton wird lauter.", "Das Instrument wird gestimmt."], 0, "Dämpfer machen den Klang leiser und z. B. näselnd oder weich.")
tf("Bei der Blockflöte verändert man die Tonhöhe durch Öffnen und Schließen der Grifflöcher.", True,
   "Sind alle Löcher zu, ist die Luftsäule am längsten und der Ton am tiefsten.")
short("Wie heißt die große Trommel des Schlagzeugs, die man mit einer Fußmaschine spielt?",
      ["Bassdrum", "Basstrommel", "große Trommel", "Kickdrum", "Kick", "Bass Drum"],
      "Die Bassdrum gibt in Rock und Pop den tiefen Grundschlag.")
match("Ordne die Instrumente ihrer Herkunft zu.", [["Djembe", "Westafrika"], ["Didgeridoo", "Australien"], ["Sitar", "Indien"],
      ["Dudelsack", "Schottland"], ["Balalaika", "Russland"]],
      "Viele Kulturen haben typische Instrumente. Heute klingen sie überall auf der Welt.")
mc("Was ist eine Djembe?", ["eine Trommel aus Westafrika", "eine indische Laute", "eine Flöte aus den Anden", "ein Blechblasinstrument"], 0,
   "Die Djembe ist eine kelchförmige Trommel, die mit den Händen gespielt wird.")
mc("Welche Instrumentengruppe gehört normalerweise NICHT zum klassischen Sinfonieorchester?", ["E-Gitarren", "Streicher",
   "Holzbläser", "Blechbläser"], 0, "E-Gitarren gehören zur Band. Im Sinfonieorchester spielen Streicher, Bläser und Schlagwerk.")
mc("Welches Instrument hat in seiner großen Konzertform 47 Saiten und sieben Pedale?", ["Harfe", "Klavier", "Kontrabass", "Gitarre"], 0,
   "Mit den Pedalen der Konzertharfe kann man Saiten um Halbtöne höher stimmen.")
free("Beschreibe ein Instrument, das man aus Alltagsgegenständen bauen kann, und erkläre, wie bei ihm der Ton entsteht.",
     "Beispiel: Gummibänder über eine offene Schachtel spannen. Zupft man ein Gummiband, schwingt es – ein Saiteninstrument "
     "(Chordophon). Straffere Gummis klingen höher. Andere Ideen: Flaschen mit Wasser anblasen (Aerophon) oder eine Dose als "
     "Trommel (Membranophon).", ["ein Instrument nachvollziehbar beschrieben", "Tonerzeugung richtig erklärt (was schwingt?)"])

# ================================================================== Notenwerte, Takte, Rhythmus (7/8)
topic("rhythmus")
match("Ordne den Notenwerten ihre Dauer im 4/4-Takt zu (eine Viertel = ein Schlag).",
      [["ganze Note", "4 Schläge"], ["halbe Note", "2 Schläge"], ["Viertelnote", "1 Schlag"],
       ["Achtelnote", "ein halber Schlag"], ["Sechzehntelnote", "ein Viertelschlag"]],
      "Jeder kürzere Notenwert ist genau halb so lang wie der vorige.")
order("Ordne die Notenwerte von lang nach kurz.", ["ganze Note", "halbe Note", "Viertelnote", "Achtelnote", "Sechzehntelnote"],
      "Ganze – Halbe – Viertel – Achtel – Sechzehntel: Jeder Wert ist halb so lang wie der vorige.")
calc("Wie viele Achtelnoten dauern zusammen so lange wie eine halbe Note?", 4,
     "Eine halbe Note = 2 Viertel = 4 Achtel.", "Rechne erst in Viertel um.")
calc("Wie viele Sechzehntelnoten dauern zusammen so lange wie eine Viertelnote?", 4,
     "Eine Viertel = 2 Achtel = 4 Sechzehntel.")
calc("Wie viele Achtelnoten dauern zusammen so lange wie eine ganze Note?", 8, "Eine ganze Note = 4 Viertel = 8 Achtel.")
calc("Wie viele Sechzehntelnoten dauern zusammen so lange wie eine ganze Note?", 16, "Eine ganze Note = 8 Achtel = 16 Sechzehntel.")
tf("Zwei Sechzehntelnoten dauern genauso lange wie eine Achtelnote.", True, "Eine Achtel lässt sich in zwei Sechzehntel teilen.")
mc("Wie sieht eine ganze Note aus?", ["hohler (weißer) Notenkopf ohne Hals", "hohler Notenkopf mit Hals",
   "ausgefüllter Notenkopf mit Hals", "ausgefüllter Notenkopf mit Hals und Fähnchen"], 0,
   "Die ganze Note hat als einzige keinen Notenhals.")
mc("Wie sieht eine halbe Note aus?", ["hohler (weißer) Notenkopf mit Hals", "hohler Notenkopf ohne Hals",
   "ausgefüllter Notenkopf mit Hals", "ausgefüllter Notenkopf mit zwei Fähnchen"], 0,
   "Die halbe Note hat einen hohlen Kopf und einen Hals.")
mc("Wie sieht eine Viertelnote aus?", ["ausgefüllter Notenkopf mit Hals, ohne Fähnchen", "hohler Notenkopf mit Hals",
   "ausgefüllter Notenkopf mit Hals und einem Fähnchen", "hohler Notenkopf ohne Hals"], 0,
   "Viertelnoten haben einen schwarzen Kopf und einen Hals, aber kein Fähnchen.")
mc("Woran erkennt man eine einzelne Achtelnote?", ["ausgefüllter Kopf, Hals und ein Fähnchen", "ausgefüllter Kopf, Hals und zwei Fähnchen",
   "hohler Kopf mit Hals", "ausgefüllter Kopf ohne Hals"], 0,
   "Ein Fähnchen = Achtel, zwei Fähnchen = Sechzehntel.")
short("Mehrere Achtelnoten werden oft durch einen dicken Strich verbunden statt durch Fähnchen. Wie heißt dieser Strich?",
      ["Balken", "Notenbalken", "Querbalken"], "Balken machen Notenbilder übersichtlicher, z. B. vier Achtel mit einem Balken.")
mc("Was bewirkt ein Punkt hinter einer Note?", ["Er verlängert die Note um die Hälfte ihres Wertes.",
   "Er verdoppelt die Länge der Note.", "Er verkürzt die Note um die Hälfte.", "Er bedeutet, dass die Note kurz gespielt wird."], 0,
   "Punktierte halbe Note = halbe + viertel. Achtung: Ein Punkt ÜBER der Note bedeutet dagegen staccato.")
calc("Wie viele Viertelschläge dauert eine punktierte halbe Note?", 3, "Halbe (2 Viertel) + die Hälfte davon (1 Viertel) = 3 Viertel.")
calc("Wie viele Achtel dauert eine punktierte Viertelnote?", 3, "Viertel (2 Achtel) + Hälfte (1 Achtel) = 3 Achtel.")
mc("Welche Notenwerte ergeben zusammen genau eine punktierte Viertelnote?", ["eine Viertel und eine Achtel",
   "zwei Viertel", "eine Viertel und eine Sechzehntel", "eine halbe und eine Achtel"], 0,
   "Der Punkt fügt die Hälfte des Notenwerts hinzu: Viertel + Achtel.")
mc("Was gibt die obere Zahl der Taktangabe an (z. B. die 3 bei 3/4)?", ["wie viele Schläge ein Takt hat",
   "welcher Notenwert einen Schlag bildet", "wie schnell das Stück ist", "wie viele Takte das Stück hat"], 0,
   "3/4: drei Schläge pro Takt.")
mc("Was gibt die untere Zahl der Taktangabe an (z. B. die 8 bei 6/8)?", ["welcher Notenwert gezählt wird",
   "wie viele Schläge ein Takt hat", "wie viele Takte wiederholt werden", "die Lautstärke"], 0,
   "6/8: Gezählt werden Achtelnoten, sechs pro Takt.")
calc("Wie viele Achtelnoten passen in einen 6/8-Takt?", 6, "Die obere Zahl sagt: sechs; die untere: Achtel.")
calc("Wie viele Viertelnoten passen in einen 3/4-Takt?", 3, "Drei Viertel pro Takt – typisch für den Walzer.")
mc("Welcher Takt ist typisch für den Walzer?", ["3/4-Takt", "4/4-Takt", "2/4-Takt", "6/8-Takt"], 0,
   "Der Walzer wird „eins – zwei – drei“ gezählt, mit Betonung auf der Eins.")
short("Für welchen Takt steht das Zeichen C am Anfang einer Notenzeile?",
      ["4/4", "4/4-Takt", "Viervierteltakt", "Vierviertel-Takt", "vier Viertel", "4/4 Takt"],
      "Das C steht für den 4/4-Takt. Ein durchgestrichenes C bedeutet 2/2-Takt (Alla breve).")
mc("Welche Zählzeiten sind im 4/4-Takt betont?", ["1 stark, 3 etwas schwächer", "2 und 4 gleich stark", "nur die 4",
   "alle gleich stark"], 0, "Die Eins ist der Schwerpunkt, die Drei ein Nebenschwerpunkt.")
short("Wie heißt der senkrechte Strich, der im Notensystem die Takte voneinander trennt?", ["Taktstrich", "Taktstriche"],
      "Am Ende eines Stücks steht ein Schlussstrich: ein dünner und ein dicker Strich.")
mc("Was ist ein Auftakt?", ["ein unvollständiger Takt vor dem ersten betonten Schlag", "der erste vollständige Takt",
   "eine Pause am Ende", "eine schnelle Einleitung des Orchesters"], 0,
   "Viele Lieder beginnen mit einem Auftakt, z. B. „O Tan-nen-baum“: „O“ ist der Auftakt.")
tf("Auftakt und letzter Takt eines Liedes ergeben zusammen meist einen vollständigen Takt.", True,
   "Der letzte Takt ist um die Länge des Auftakts verkürzt.")
match("Ordne den Pausenzeichen ihr Aussehen zu.", [["ganze Pause", "Balken, der unter der 4. Linie hängt"],
      ["halbe Pause", "Balken, der auf der 3. Linie liegt"], ["Viertelpause", "Zickzack-Zeichen"],
      ["Achtelpause", "schräger Strich mit einem Fähnchen"]],
      "Merkhilfe: Die ganze Pause ist „schwer“ und hängt, die halbe ist „leicht“ und liegt.")
tf("Eine Viertelpause dauert genauso lange wie eine Viertelnote.", True, "Zu jedem Notenwert gibt es eine gleich lange Pause.")
mc("Was bewirkt ein Haltebogen zwischen zwei Noten gleicher Tonhöhe?", ["Beide Noten werden als ein langer Ton ausgehalten.",
   "Beide Noten werden kurz gespielt.", "Die zweite Note wird lauter gespielt.", "Die Noten werden gebunden auf verschiedenen Tonhöhen gespielt."], 0,
   "Der Haltebogen addiert die Werte. So kann ein Ton auch über den Taktstrich hinaus klingen.")
calc("Eine Viertelnote ist mit einem Haltebogen an eine halbe Note gleicher Tonhöhe gebunden. Wie viele Viertelschläge klingt der Ton?",
     3, "1 + 2 = 3 Viertelschläge.")
mc("Was ist eine Triole?", ["drei Noten in der Zeit von zwei Noten gleichen Werts", "drei gleich hohe Noten",
   "ein Dreiklang", "drei Takte im 3/4-Takt"], 0, "Über der Triole steht eine kleine 3. Eine Achteltriole dauert so lange wie eine Viertel.")
cloze("Im 4/4-Takt füllen ___ Viertelnoten oder ___ halbe Noten einen Takt.", [["4", "vier"], ["2", "zwei"]],
      "4 × Viertel = 2 × Halbe = 1 × Ganze.")
calc("In einem 4/4-Takt stehen schon eine halbe Note und eine Viertelnote. Wie viele Achtelnoten fehlen noch?", 2,
     "Halbe + Viertel = 3 Viertel. Es fehlt eine Viertel = 2 Achtel.", "Rechne alles in Achtel um: Der Takt hat 8 Achtel.")
calc("In einem 3/4-Takt steht schon eine punktierte Viertelnote. Wie viele Achtelnoten fehlen noch?", 3,
     "Der Takt hat 6 Achtel. Die punktierte Viertel dauert 3 Achtel. Es fehlen 3 Achtel.")
calc("Man zählt „1 und 2 und 3 und 4 und“ und spielt auf jede Silbe einen Ton. Wie viele Achtelnoten sind das in einem Takt?", 8,
     "Jede Zahl und jedes „und“ ist eine Achtel: 8 Achtel im 4/4-Takt.")
mc("Was ist das Metrum?", ["der gleichmäßige Grundschlag (Puls) der Musik", "die Melodie eines Liedes", "die Lautstärke",
   "die Zahl der Instrumente"], 0, "Das Metrum läuft wie ein Herzschlag gleichmäßig weiter. Der Rhythmus spielt darüber.")
tf("Rhythmus und Metrum bedeuten genau dasselbe.", False,
   "Das Metrum ist der gleichmäßige Grundschlag. Der Rhythmus ist die Folge verschieden langer Töne darüber.")
short("Wie heißt das Gerät, das den Grundschlag gleichmäßig tickend vorgibt?", ["Metronom"],
      "Ein Metronom zeigt das Tempo in Schlägen pro Minute an.")
mc("Über den Noten steht „♩ = 60“. Was bedeutet das?", ["60 Viertelschläge pro Minute, also einer pro Sekunde",
   "60 Takte im Stück", "60 Sekunden Pause", "Das Stück dauert 60 Minuten."], 0,
   "Die Zahl gibt das Tempo in Schlägen pro Minute an (bpm, „beats per minute“).")
mc("Was ist eine Synkope?", ["eine Betonung, die auf eine unbetonte Zählzeit verschoben ist", "eine sehr lange Pause",
   "ein Takt mit sieben Schlägen", "eine Note mit Fermate"], 0,
   "Synkopen wirken überraschend und „schwungvoll“. Sie sind typisch für Jazz, Rock und Pop.")
tf("Synkopen kommen in Rock-, Pop- und Jazzmusik besonders häufig vor.", True, "Sie geben diesen Stilen ihren typischen Groove.")
mc("Was versteht man unter einem binären Rhythmus?", ["Der Grundschlag wird in zwei gleich lange Teile geteilt.",
   "Der Grundschlag wird in drei Teile geteilt.", "Es spielen zwei Instrumente.", "Das Stück hat zwei Teile."], 0,
   "Binär: „1 und 2 und“. Zwei gleich lange Achtel pro Viertel, wie in den meisten Marsch- und Rocksongs.")
mc("Was versteht man unter einem ternären Rhythmus?", ["Der Grundschlag wird in drei Teile geteilt.",
   "Der Grundschlag wird in zwei gleiche Teile geteilt.", "Das Stück steht im 3/4-Takt.", "Drei Instrumente spielen gleichzeitig."], 0,
   "Ternär: „1 – 2 – 3“ in jedem Schlag, z. B. Triolen, 6/8-Takt oder Swing.")
mc("Welche Taktart ist typisch ternär?", ["6/8-Takt", "2/4-Takt", "4/4-Takt mit geraden Achteln", "2/2-Takt"], 0,
   "Im 6/8-Takt gibt es zwei Hauptschläge, die jeweils in drei Achtel geteilt sind.")
tf("Im 6/8-Takt gibt es zwei Hauptbetonungen: auf der 1 und auf der 4.", True, "Man zählt: EINS zwei drei VIER fünf sechs.")
short("Wie heißt die ternäre Spielweise von Achteln (lang – kurz) im Jazz und Blues?",
      ["Swing", "swingend", "Swing-Achtel", "Swingachtel", "Shuffle", "Swing Feeling", "Swingfeeling"],
      "Beim Swing werden zwei Achtel ungleich lang gespielt, ungefähr wie eine Triole aus Viertel und Achtel.")
tf("Bei Swing-Achteln ist die erste Achtel länger als die zweite.", True, "Lang – kurz, lang – kurz: Das ergibt das wiegende Swing-Gefühl.")
mc("Ein Rocksong wird mit ganz gleichmäßigen Achteln gespielt („straight“). Welcher Rhythmus ist das?", ["binär", "ternär",
   "triolisch", "punktiert"], 0, "Gerade (straight) Achtel teilen den Schlag in zwei gleiche Teile: binär.")
mc("Was ist ein Ostinato?", ["eine kurze Figur, die ständig wiederholt wird", "ein einzelner, sehr hoher Ton",
   "ein Takt ohne Noten", "ein langsamer Schlussteil"], 0, "Ostinato kommt von „hartnäckig“. Ein Bass-Ostinato wiederholt sich immer wieder.")
match("Ordne die Taktarten zu.", [["3/4-Takt", "Walzer"], ["4/4-Takt", "die meisten Rock- und Popsongs"],
      ["2/4-Takt", "Polka und Marsch"], ["6/8-Takt", "zwei Hauptschläge, je in drei Achtel geteilt"]],
      "Die Taktart prägt den Charakter eines Stücks.")
mc("Wie zählt man einen 2/4-Takt?", ["1 – 2", "1 – 2 – 3", "1 – 2 – 3 – 4", "1 – 2 – 3 – 4 – 5 – 6"], 0,
   "Zwei Viertel pro Takt: „eins – zwei“, wie beim Marschieren links – rechts.")
mc("Lea klatscht: lang – kurz – kurz, lang – kurz – kurz … Die lange Note ist eine Viertel. Welche Notenwerte sind die kurzen?",
   ["Achtel", "Halbe", "Ganze", "Viertel"], 0, "Zwei kurze Noten in der Zeit einer Viertel sind zwei Achtel.")
free("Erkläre den Unterschied zwischen binärem und ternärem Rhythmus. Nenne zu beidem ein Beispiel.",
     "Beim binären Rhythmus wird jeder Grundschlag in zwei gleiche Teile geteilt („1 und 2 und“), z. B. bei einem Marsch oder bei geraden "
     "Rock-Achteln. Beim ternären Rhythmus wird der Schlag in drei Teile geteilt, z. B. im 6/8-Takt oder beim Swing im Jazz.",
     ["binär = Teilung in zwei, ternär = Teilung in drei", "zu beidem ein passendes Beispiel"])

# ================================================================== Tonleitern und Tonarten (7/8)
SCALES = [("C-Dur", "cdefgahc", "Dur"), ("G-Dur", ["g", "a", "h", "c", "d", "e", "fis", "g"], "Dur"),
          ("D-Dur", ["d", "e", "fis", "g", "a", "h", "cis", "d"], "Dur"), ("F-Dur", ["f", "g", "a", "b", "c", "d", "e", "f"], "Dur"),
          ("B-Dur", ["b", "c", "d", "es", "f", "g", "a", "b"], "Dur"), ("a-Moll", list("ahcdefga"), "Moll"),
          ("e-Moll", ["e", "fis", "g", "a", "h", "c", "d", "e"], "Moll"), ("h-Moll", ["h", "cis", "d", "e", "fis", "g", "a", "h"], "Moll"),
          ("d-Moll", ["d", "e", "f", "g", "a", "b", "c", "d"], "Moll"), ("g-Moll", ["g", "a", "b", "c", "d", "es", "f", "g"], "Moll")]
topic("tonleitern")
mc("Zwischen welchen Stufen liegen in einer Dur-Tonleiter die Halbtonschritte?", ["3–4 und 7–8", "2–3 und 5–6",
   "1–2 und 4–5", "4–5 und 6–7"], 0, "Dur: Ganz – Ganz – Halb – Ganz – Ganz – Ganz – Halb.",
   "Denke an C-Dur: e–f und h–c.")
mc("Zwischen welchen Stufen liegen in einer (natürlichen) Moll-Tonleiter die Halbtonschritte?", ["2–3 und 5–6", "3–4 und 7–8",
   "1–2 und 6–7", "4–5 und 7–8"], 0, "Moll: Ganz – Halb – Ganz – Ganz – Halb – Ganz – Ganz.", "Denke an a-Moll: h–c und e–f.")
cloze("Der Bauplan der Dur-Tonleiter lautet: Ganzton, Ganzton, ___, Ganzton, Ganzton, Ganzton, ___.",
      [["Halbton", "Halbtonschritt", "H"], ["Halbton", "Halbtonschritt", "H"]],
      "Die Halbtöne liegen zwischen der 3. und 4. sowie der 7. und 8. Stufe.")
for name, seq, kind in SCALES:
    seq = list(seq)
    scale_ok(seq, kind)
    notes(f"Schreibe die Töne der {name}-Tonleiter aufwärts auf (vom Grundton bis zum Grundton eine Oktave höher).", seq,
          f"{name}: {' – '.join(seq)}. " + ("Halbtöne zwischen 3–4 und 7–8." if kind == "Dur" else "Halbtöne zwischen 2–3 und 5–6."),
          "Baue nach dem Bauplan auf und setze Vorzeichen, wo ein Halbton- oder Ganztonschritt nicht passt.")
mc("Welches Vorzeichen hat G-Dur?", ["ein Kreuz: fis", "ein b: b", "kein Vorzeichen", "zwei Kreuze: fis und cis"], 0,
   "In G-Dur muss das f zu fis erhöht werden, damit zwischen 7. und 8. Stufe ein Halbton liegt.")
mc("Welche Vorzeichen hat D-Dur?", ["zwei Kreuze: fis und cis", "ein Kreuz: fis", "zwei b: b und es", "ein b: b"], 0,
   "D-Dur: d e fis g a h cis d.")
mc("Welches Vorzeichen hat F-Dur?", ["ein b: b", "ein Kreuz: fis", "zwei b: b und es", "kein Vorzeichen"], 0,
   "In F-Dur wird das h zu b, damit zwischen 3. und 4. Stufe ein Halbton liegt.")
mc("Welche Vorzeichen hat B-Dur?", ["zwei b: b und es", "ein b: b", "zwei Kreuze: fis und cis", "drei b: b, es und as"], 0,
   "B-Dur: b c d es f g a b.")
match("Ordne den Dur-Tonarten ihre Vorzeichen zu.", [["C-Dur", "keine Vorzeichen"], ["G-Dur", "fis"], ["D-Dur", "fis und cis"],
      ["F-Dur", "b"], ["B-Dur", "b und es"]], "Kreuze: fis, cis … b-Vorzeichen: b, es …")
match("Ordne den Moll-Tonarten ihre Vorzeichen zu.", [["a-Moll", "keine Vorzeichen"], ["e-Moll", "fis"], ["h-Moll", "fis und cis"],
      ["d-Moll", "b"], ["g-Moll", "b und es"]], "Jede Molltonart hat dieselben Vorzeichen wie ihre parallele Durtonart.")
tf("Parallele Tonarten (z. B. C-Dur und a-Moll) haben dieselben Vorzeichen.", True,
   "Sie benutzen dieselben Töne, beginnen aber auf einem anderen Grundton.")
mc("Wie findet man die parallele Molltonart zu einer Durtonart?", ["Man geht vom Grundton eine kleine Terz abwärts.",
   "Man geht eine Quinte aufwärts.", "Man erniedrigt den Grundton um einen Halbton.", "Man geht eine Oktave abwärts."], 0,
   "C-Dur → eine kleine Terz tiefer → a-Moll. Das ist auch die 6. Stufe der Durtonleiter.")
for q, r, k, ex in [("Wie heißt die parallele Molltonart zu C-Dur?", "a", "Moll", "C → kleine Terz abwärts → a. Beide ohne Vorzeichen."),
                    ("Wie heißt die parallele Molltonart zu G-Dur?", "e", "Moll", "G → kleine Terz abwärts → e. Beide mit fis."),
                    ("Wie heißt die parallele Molltonart zu D-Dur?", "h", "Moll", "D → kleine Terz abwärts → h. Beide mit fis und cis."),
                    ("Wie heißt die parallele Molltonart zu F-Dur?", "d", "Moll", "F → kleine Terz abwärts → d. Beide mit b."),
                    ("Wie heißt die parallele Molltonart zu B-Dur?", "g", "Moll", "B → kleine Terz abwärts → g. Beide mit b und es."),
                    ("Wie heißt die parallele Durtonart zu e-Moll?", "G", "Dur", "e → kleine Terz aufwärts → G. Beide mit fis."),
                    ("Welche Durtonart hat genau ein Kreuz als Vorzeichen?", "G", "Dur", "G-Dur hat das Vorzeichen fis."),
                    ("Welche Durtonart hat genau zwei b als Vorzeichen?", "B", "Dur", "B-Dur hat b und es."),
                    ("Welche Molltonart hat genau zwei Kreuze als Vorzeichen?", "h", "Moll", "h-Moll ist die Parallele zu D-Dur: fis und cis."),
                    ("Welche Molltonart hat genau ein b als Vorzeichen?", "d", "Moll", "d-Moll ist die Parallele zu F-Dur."),
                    ("Welche Molltonart hat keine Vorzeichen?", "a", "Moll", "a-Moll ist die Parallele zu C-Dur.")]:
    keyq(q, r, k, ex, "Parallele Tonarten liegen eine kleine Terz auseinander.")
mc("Was zeigt der Quintenzirkel?", ["die Tonarten, geordnet nach der Zahl ihrer Vorzeichen", "die Instrumente des Orchesters",
   "die Notenwerte von lang nach kurz", "die Epochen der Musikgeschichte"], 0,
   "Im Uhrzeigersinn geht es jeweils eine Quinte höher, und es kommt ein Kreuz dazu.")
order("Ordne die Durtonarten nach der Zahl ihrer Kreuze (0 bis 4).", ["C-Dur", "G-Dur", "D-Dur", "A-Dur", "E-Dur"],
      "Jede nächste Tonart liegt eine Quinte höher und hat ein Kreuz mehr.")
order("Ordne die Durtonarten nach der Zahl ihrer b-Vorzeichen (0 bis 3).", ["C-Dur", "F-Dur", "B-Dur", "Es-Dur"],
      "Jede nächste Tonart liegt eine Quinte tiefer und hat ein b mehr.")
mc("Welches Kreuz wird immer als erstes vorgezeichnet?", ["fis", "cis", "gis", "dis"], 0,
   "Reihenfolge der Kreuze: fis, cis, gis, dis …")
mc("Welches b wird immer als erstes vorgezeichnet?", ["b (das erniedrigte h)", "es", "as", "des"], 0,
   "Reihenfolge der b-Vorzeichen: b, es, as, des …")
short("Wie nennt man die Kreuze oder b, die am Anfang jeder Notenzeile direkt nach dem Schlüssel stehen?",
      ["Vorzeichen", "Generalvorzeichen", "Tonartvorzeichen", "Tonartvorzeichnung"],
      "Sie gelten für das ganze Stück in allen Oktaven. Zeichen mitten im Takt heißen Versetzungszeichen.")
short("Wie heißt der erste Ton einer Tonleiter, auf dem ein Stück meist auch endet?", ["Grundton", "Tonika"],
      "Der Grundton gibt der Tonart ihren Namen.")
calc("Wie viele verschiedene Töne hat eine Dur-Tonleiter (ohne den wiederholten Grundton oben)?", 7,
     "Sieben Töne, der achte ist wieder der Grundton eine Oktave höher.")
mc("Welcher Ton ist die 7. Stufe von G-Dur?", ["fis", "f", "e", "g"], 0, "G-Dur: g a h c d e fis g.")
mc("Welcher Ton ist die 7. Stufe von D-Dur?", ["cis", "c", "h", "d"], 0, "D-Dur: d e fis g a h cis d.")
mc("Welcher Ton gehört NICHT zur F-Dur-Tonleiter?", ["h", "b", "c", "e"], 0, "In F-Dur wird h zu b erniedrigt.")
mc("Welcher Ton gehört NICHT zur G-Dur-Tonleiter?", ["f", "fis", "h", "e"], 0, "In G-Dur wird f zu fis erhöht.")
mc("Welcher Ton gehört NICHT zur e-Moll-Tonleiter?", ["f", "fis", "h", "c"], 0, "e-Moll: e fis g a h c d e.")
tf("In C-Dur sind alle Töne Stammtöne – man spielt sie auf dem Klavier nur auf weißen Tasten.", True, "C-Dur hat keine Vorzeichen.")
mc("Wie wird Musik in Dur häufig empfunden?", ["hell, fröhlich, kräftig", "dunkel, traurig", "unheimlich und schräg", "ohne jeden Ausdruck"], 0,
   "Das ist eine typische Wirkung, aber keine feste Regel. Tempo und Rhythmus spielen auch mit.")
tf("Jedes Stück in Moll klingt traurig.", False,
   "Moll wirkt oft dunkler, aber schnelle Tänze in Moll können fröhlich und mitreißend klingen.")
mc("Was ist eine chromatische Tonleiter?", ["eine Tonleiter nur aus Halbtonschritten", "eine Tonleiter nur aus Ganztonschritten",
   "eine Tonleiter mit fünf Tönen", "eine Molltonleiter"], 0, "Chromatisch: alle 12 Halbtöne nacheinander, also alle weißen und schwarzen Tasten.")
mc("Was ist eine pentatonische Tonleiter (Pentatonik)?", ["eine Tonleiter aus fünf Tönen ohne Halbtonschritte",
   "eine Tonleiter aus sieben Tönen", "eine Tonleiter nur aus Halbtonschritten", "eine Tonleiter mit fünf Vorzeichen"], 0,
   "Penta heißt fünf. Pentatonik kommt in Volksmusik auf der ganzen Welt vor.")
notes("Schreibe die Töne der C-Dur-Pentatonik auf (beginnend mit c, ohne Wiederholung).", ["c", "d", "e", "g", "a"],
      "C-Dur ohne f und h ergibt c d e g a – ohne Halbtonschritte.", "Lass aus C-Dur die Töne weg, die einen Halbtonschritt bilden.")
tf("Die fünf schwarzen Tasten einer Oktave ergeben zusammen eine pentatonische Tonleiter.", True,
   "fis gis ais cis dis: Wer nur schwarze Tasten spielt, spielt pentatonisch.")
mc("Bei welcher Moll-Tonleiter wird die 7. Stufe um einen Halbton erhöht?", ["harmonisches Moll", "natürliches Moll",
   "Pentatonik", "chromatische Tonleiter"], 0, "In harmonisch a-Moll wird g zu gis. So entsteht ein Leitton zum Grundton.")
short("Wie nennt man den Ton, der einen Halbton unter dem Grundton liegt und stark zu ihm hinstrebt (in C-Dur das h)?",
      ["Leitton", "Leiteton"], "Der Leitton „leitet“ zum Grundton.")
free("Erkläre den Unterschied zwischen einer Dur- und einer Moll-Tonleiter. Gehe auf die Halbtonschritte und die Wirkung ein.",
     "In Dur liegen die Halbtonschritte zwischen der 3. und 4. sowie der 7. und 8. Stufe, in natürlichem Moll zwischen der 2. und 3. "
     "sowie der 5. und 6. Stufe. Deshalb ist die Terz über dem Grundton in Dur groß und in Moll klein. Dur klingt oft hell, Moll oft dunkler.",
     ["Lage der Halbtonschritte richtig", "Wirkung beschrieben"])


def ivnames(name):
    """Schreibweisen eines Intervallnamens: „große Terz“, „grosse Terz“, „gr. Terz“ …"""
    out = [name]
    q, stem = name.split()
    if q == "große":
        out += [f"grosse {stem}", f"gr. {stem}", f"gr {stem}"]
    elif q == "kleine":
        out += [f"kl. {stem}", f"kl {stem}"]
    elif q == "reine":
        out.append(stem)
    return out


def ivq(a, b, fine, explain, hint=""):
    name = ivl(a, b)
    if fine:
        q = f"Bestimme das Intervall genau (Feinbestimmung): von {a} aufwärts nach {b}."
        add("short", q, explain, hint, answers=ivnames(name), strict=True)
    else:
        q = f"Bestimme das Intervall (Grobbestimmung): von {a} aufwärts nach {b}."
        add("short", q, explain, hint, answers=[name.split()[1]], strict=True)


def above(q, a, name, b, explain):
    assert ivl(a, b) == name, (a, name, b)
    notes(q, [b], explain)


# ================================================================== Intervalle (7/8)
topic("intervalle")
match("Ordne den Intervallnamen (Prime bis Quarte) den Abstand in Tonstufen zu (der Ausgangston zählt mit).",
      [["Prime", "1 (gleicher Ton)"], ["Sekunde", "2"], ["Terz", "3"], ["Quarte", "4"]],
      "Die Namen kommen von lateinischen Ordnungszahlen: prima, secunda, tertia, quarta.")
match("Ordne den Intervallnamen (Quinte bis Oktave) den Abstand in Tonstufen zu (der Ausgangston zählt mit).",
      [["Quinte", "5"], ["Sexte", "6"], ["Septime", "7"], ["Oktave", "8"]],
      "quinta = fünfte, sexta = sechste, septima = siebte, octava = achte.")
order("Ordne die Intervalle vom kleinsten zum größten.", ["Prime", "Sekunde", "Terz", "Quarte", "Quinte", "Sexte", "Septime", "Oktave"],
      "Zähle die Stufen: 1 bis 8.")
G = "Zähle die Stammtöne ab: Der Ausgangston ist Nummer 1."
for a, b, ex in [("c", "e", "c-d-e: drei Stufen = Terz."), ("c", "g", "c-d-e-f-g: fünf Stufen = Quinte."),
                 ("d", "a", "d-e-f-g-a: fünf Stufen = Quinte."), ("e", "a", "e-f-g-a: vier Stufen = Quarte."),
                 ("f", "d", "f-g-a-h-c-d: sechs Stufen = Sexte."), ("g", "f", "g-a-h-c-d-e-f: sieben Stufen = Septime."),
                 ("a", "h", "a-h: zwei Stufen = Sekunde."), ("d", "g", "d-e-f-g: vier Stufen = Quarte."),
                 ("h", "d", "h-c-d: drei Stufen = Terz."), ("e", "c", "e-f-g-a-h-c: sechs Stufen = Sexte.")]:
    ivq(a, b, False, ex, G)
F3 = "Zähle die Halbtöne: große Terz = 4, kleine Terz = 3."
for a, b, ex in [("c", "e", "c–e: 4 Halbtöne = große Terz."), ("d", "f", "d–f: 3 Halbtöne = kleine Terz."),
                 ("e", "g", "e–g: 3 Halbtöne = kleine Terz."), ("f", "a", "f–a: 4 Halbtöne = große Terz."),
                 ("g", "h", "g–h: 4 Halbtöne = große Terz."), ("a", "c", "a–c: 3 Halbtöne = kleine Terz."),
                 ("d", "fis", "d–fis: 4 Halbtöne = große Terz. Das Kreuz macht die kleine Terz d–f groß."),
                 ("c", "es", "c–es: 3 Halbtöne = kleine Terz. Das b macht die große Terz c–e klein."),
                 ("g", "b", "g–b: 3 Halbtöne = kleine Terz."), ("h", "d", "h–d: 3 Halbtöne = kleine Terz.")]:
    ivq(a, b, True, ex, F3)
F7 = "Große Septime = Oktave minus 1 Halbton (11), kleine Septime = Oktave minus 2 Halbtöne (10)."
for a, b, ex in [("c", "h", "c–h: 11 Halbtöne = große Septime. Bis zum c fehlt nur ein Halbton."),
                 ("d", "c", "d–c: 10 Halbtöne = kleine Septime. Bis zum d fehlt ein Ganzton."),
                 ("g", "f", "g–f: 10 Halbtöne = kleine Septime."), ("f", "e", "f–e: 11 Halbtöne = große Septime.")]:
    ivq(a, b, True, ex, F7)
calc("Wie viele Halbtonschritte umfasst eine große Terz?", 4, "Große Terz = 2 Ganztöne = 4 Halbtöne, z. B. c–e.")
calc("Wie viele Halbtonschritte umfasst eine kleine Terz?", 3, "Kleine Terz = Ganzton + Halbton = 3 Halbtöne, z. B. a–c.")
calc("Wie viele Halbtonschritte umfasst eine reine Quinte?", 7, "c–g: c, cis, d, dis, e, f, fis, g – das sind 7 Schritte.")
calc("Wie viele Halbtonschritte umfasst eine große Septime?", 11, "Eine Oktave hat 12 Halbtöne, die große Septime einen weniger.")
calc("Wie viele Halbtonschritte umfasst eine kleine Septime?", 10, "Eine Oktave hat 12 Halbtöne, die kleine Septime zwei weniger.")
cloze("Eine große Terz besteht aus ___ Ganztönen.", [["2", "zwei"]], "c–d–e: zwei Ganztonschritte.")
tf("Eine kleine Terz ist genau einen Halbton kleiner als eine große Terz.", True, "3 statt 4 Halbtöne.")
above("Welcher Ton liegt eine große Terz über d?", "d", "große Terz", "fis", "d–e–fis: zwei Ganztöne. Ohne Kreuz (d–f) wäre es nur eine kleine Terz.")
above("Welcher Ton liegt eine große Terz über f?", "f", "große Terz", "a", "f–g–a: zwei Ganztöne.")
above("Welcher Ton liegt eine große Terz über g?", "g", "große Terz", "h", "g–a–h: zwei Ganztöne.")
above("Welcher Ton liegt eine kleine Terz über a?", "a", "kleine Terz", "c", "a–h (Ganzton) + h–c (Halbton) = kleine Terz.")
above("Welcher Ton liegt eine kleine Terz über e?", "e", "kleine Terz", "g", "e–f (Halbton) + f–g (Ganzton) = kleine Terz.")
above("Welcher Ton liegt eine reine Quinte über d?", "d", "reine Quinte", "a", "d–e–f–g–a: fünf Stufen, 7 Halbtöne.")
above("Welcher Ton liegt eine kleine Terz über g?", "g", "kleine Terz", "b", "g–a–b: Ganzton + Halbton. Mit h wäre es eine große Terz.")
match("Ordne den Intervallen eine typische Wirkung zu.", [["Sekunde", "reibend, eng"], ["Terz", "weich, wohlklingend"],
      ["Quinte", "leer, offen"], ["Septime", "spannungsvoll, will sich auflösen"], ["Oktave", "verschmelzend, fast wie ein Ton"]],
      "Wie ein Intervall wirkt, hört man am besten, wenn beide Töne gleichzeitig klingen.")
mc("Was ist eine Dissonanz?", ["ein spannungsreicher, reibender Zusammenklang", "ein besonders wohlklingender Zusammenklang",
   "ein sehr lauter Ton", "ein Ton ohne Vorzeichen"], 0, "Das Gegenteil ist die Konsonanz: ein ruhiger, wohlklingender Zusammenklang.")
multi("Welche Intervalle gelten als Dissonanzen?", ["Sekunde", "Septime", "Terz", "Oktave", "Quinte"], [0, 1],
      "Sekunden und Septimen reiben. Terz, Quinte und Oktave sind Konsonanzen.")
mc("Was unterscheidet ein melodisches von einem harmonischen Intervall?", ["Melodisch: Töne nacheinander; harmonisch: gleichzeitig.",
   "Melodisch: laut; harmonisch: leise.", "Melodisch: nur aufwärts; harmonisch: nur abwärts.", "Es gibt keinen Unterschied."], 0,
   "In einer Melodie folgen die Töne aufeinander, in einem Akkord klingen sie zusammen.")
mc("Im Notenbild liegen zwei Noten auf zwei direkt benachbarten Linien. Welches Intervall ist das?", ["Terz", "Sekunde", "Quarte",
   "Quinte"], 0, "Von Linie zu nächster Linie sind es drei Stufen (z. B. e'–g'), also eine Terz.")
mc("Eine Note liegt auf einer Linie, die andere im direkt darüberliegenden Zwischenraum. Welches Intervall ist das?", ["Sekunde",
   "Terz", "Prime", "Quarte"], 0, "Linie – nächster Zwischenraum = Nachbartöne = Sekunde.")
mc("Zwei Noten liegen auf Linien, und zwischen ihnen liegt genau eine weitere Linie. Welches Intervall ist das?", ["Quinte", "Terz",
   "Quarte", "Sexte"], 0, "Linie 1 → Linie 3, z. B. e'–h': fünf Stufen, also eine Quinte.")
match("Ordne den Liedanfängen das Anfangsintervall zu.", [["„Alle meine Entchen“ (Ton 1 → 2)", "Sekunde"],
      ["„Kuckuck, Kuckuck“ (Ruf abwärts)", "Terz"], ["„O Tannenbaum“ (Auftakt → erster Ton)", "Quarte"],
      ["„Morgen kommt der Weihnachtsmann“ (Ton 2 → 3)", "Quinte"]],
      "Mit bekannten Liedanfängen kann man sich Intervalle gut merken. Auch das Martinshorn (Tatü-tata) ist eine Quarte.")
tf("Bei einer Prime erklingt zweimal derselbe Ton.", True, "Prime heißt „erste“: Abstand null.")
short("Wie heißt das Intervall aus sechs Halbtonschritten, z. B. f–h?", ["Tritonus", "übermäßige Quarte", "verminderte Quinte"],
      "Tritonus heißt „drei Ganztöne“. Er klingt sehr spannungsvoll.")
mc("Was entsteht, wenn man zwei Terzen übereinanderschichtet?", ["ein Dreiklang", "eine Oktave", "eine Tonleiter", "ein Tritonus"], 0,
   "Grundton + Terz + noch eine Terz = Dreiklang, z. B. c–e–g.")
tf("Zwei Töne im Abstand einer Oktave tragen denselben Notennamen.", True, "c' und c'' heißen beide c, nur in einer anderen Oktavlage.")
free("Erkläre, wie du die Terz c–es genau bestimmst (Grob- und Feinbestimmung).",
     "Grobbestimmung: c–d–e sind drei Stufen, also eine Terz. Feinbestimmung: Ich zähle die Halbtöne: c–cis–d–es sind 3 Halbtöne. "
     "Also ist es eine kleine Terz.", ["Grobbestimmung über Stufen", "Feinbestimmung über Halbtöne: kleine Terz"])

# ================================================================== Dreiklänge, Kadenz, 4-Chord-Song (7/8)
topic("dreiklaenge")
mc("Aus welchen Tönen besteht ein Dreiklang in Grundstellung?", ["Grundton, Terz und Quinte", "Grundton, Sekunde und Quarte",
   "Grundton, Quarte und Oktave", "drei beliebigen Tönen"], 0, "Man schichtet zwei Terzen übereinander: z. B. c–e–g.")
mc("Wie ist ein Durdreiklang aufgebaut (von unten)?", ["große Terz + kleine Terz", "kleine Terz + große Terz",
   "große Terz + große Terz", "kleine Terz + kleine Terz"], 0, "Dur: unten groß, oben klein, z. B. c–e (groß), e–g (klein).")
mc("Wie ist ein Molldreiklang aufgebaut (von unten)?", ["kleine Terz + große Terz", "große Terz + kleine Terz",
   "große Terz + große Terz", "Quarte + Sekunde"], 0, "Moll: unten klein, oben groß, z. B. a–c (klein), c–e (groß).")
tf("Bei Dur- und Molldreiklängen ist der Abstand vom Grundton zur Quinte immer eine reine Quinte.", True,
   "Der Rahmen ist gleich. Den Unterschied macht nur die Terz.")
tf("Bei einem Dreiklang in Grundstellung liegt der Grundton unten.", True, "Liegt ein anderer Ton unten, spricht man von einer Umkehrung.")
mc("Wie sieht ein Dreiklang in Grundstellung im Notenbild aus?", ["drei Noten übereinander, alle auf Linien oder alle in Zwischenräumen",
   "drei Noten nebeneinander auf derselben Linie", "zwei Noten auf Linien, eine weit darüber", "drei Noten mit Haltebögen"], 0,
   "Weil Terzen geschichtet sind, liegen die Noten wie ein „Schneemann“ eng übereinander.")
TRI = [("C", "Dur", ["c", "e", "g"]), ("G", "Dur", ["g", "h", "d"]), ("D", "Dur", ["d", "fis", "a"]), ("F", "Dur", ["f", "a", "c"]),
       ("B", "Dur", ["b", "d", "f"]), ("A", "Dur", ["a", "cis", "e"]), ("a", "Moll", ["a", "c", "e"]), ("e", "Moll", ["e", "g", "h"]),
       ("d", "Moll", ["d", "f", "a"]), ("h", "Moll", ["h", "d", "fis"]), ("g", "Moll", ["g", "b", "d"])]
for r, k, seq in TRI:
    assert triad(*seq) == k, (r, seq)
    notes(f"Nenne die drei Töne des {r}-{k}-Dreiklangs in Grundstellung (von unten nach oben).", seq,
          f"{r}-{k}: {' – '.join(seq)}. " + ("Unten große, oben kleine Terz." if k == "Dur" else "Unten kleine, oben große Terz."),
          "Grundton, dann Terz, dann Quinte.")
for seq in (["g", "b", "d"], ["d", "fis", "a"], ["e", "g", "h"], ["f", "a", "c"], ["h", "d", "fis"], ["c", "es", "g"], ["b", "d", "f"],
            ["e", "gis", "h"]):
    k = triad(*seq)
    root = seq[0].upper() if k == "Dur" else seq[0]
    keyq(f"Bestimme den Dreiklang: {' – '.join(seq)}.", root, k,
         f"{seq[0]}–{seq[1]} ist eine {ivl(seq[0], seq[1])}, also ein {k}dreiklang auf {seq[0]}.",
         "Prüfe die untere Terz: groß = Dur, klein = Moll.")
mc("Was bedeutet das Akkordsymbol „Am“?", ["a-Moll-Dreiklang", "A-Dur-Dreiklang", "a-Moll-Tonleiter", "Ton a, mittellaut"], 0,
   "Ein kleines m hinter dem Buchstaben bedeutet Moll.")
match("Ordne den Akkordsymbolen die Dreiklänge zu.", [["C", "C-Dur"], ["Dm", "d-Moll"], ["Em", "e-Moll"], ["G", "G-Dur"],
      ["F", "F-Dur"]], "Großbuchstabe allein = Dur, mit m = Moll.")
tf("Steht im Akkordsymbol nur ein Großbuchstabe (z. B. D), ist ein Durdreiklang gemeint.", True, "Für Moll steht ein m dahinter: Dm.")
mc("Wodurch unterscheiden sich der C-Dur- und der c-Moll-Dreiklang?", ["nur durch die Terz: e bzw. es", "durch den Grundton",
   "durch die Quinte: g bzw. ges", "durch alle drei Töne"], 0, "C-Dur: c–e–g, c-Moll: c–es–g. Grundton und Quinte bleiben gleich.")
keyq("Im D-Dur-Dreiklang wird die Terz um einen Halbton erniedrigt. Welcher Dreiklang entsteht?", "d", "Moll",
     "d–fis–a wird zu d–f–a: Das ist d-Moll.", "Die untere Terz wird klein.")
keyq("Im a-Moll-Dreiklang wird die Terz um einen Halbton erhöht. Welcher Dreiklang entsteht?", "A", "Dur",
     "a–c–e wird zu a–cis–e: Das ist A-Dur.")
match("Ordne die Stufen der einfachen Kadenz ihren Namen zu.", [["I. Stufe", "Tonika"], ["IV. Stufe", "Subdominante"],
      ["V. Stufe", "Dominante"]], "Die drei Hauptdreiklänge einer Tonart heißen Tonika (T), Subdominante (S) und Dominante (D).")
cloze("Die einfache Kadenz besteht aus den Hauptdreiklängen ___ (I. Stufe), ___ (IV. Stufe) und ___ (V. Stufe).",
      [["Tonika", "T"], ["Subdominante", "S"], ["Dominante", "D"]], "Typische Folge: T – S – D – T.")
order("Bringe die Akkorde der einfachen Kadenz in die übliche Reihenfolge.", ["Tonika", "Subdominante", "Dominante", "Tonika (Schluss)"],
      "T – S – D – T: Von der Ruhe über die Spannung zurück zur Ruhe.")
mc("Welche Aufgabe hat die Dominante in der Kadenz?", ["Sie erzeugt Spannung und strebt zur Tonika zurück.",
   "Sie ist der Ruhepunkt am Schluss.", "Sie gibt das Tempo vor.", "Sie ersetzt die Melodie."], 0,
   "Nach der Dominante erwartet das Ohr die Tonika. Das nennt man einen Ganzschluss (D → T).")
mc("Welche Aufgabe hat die Tonika?", ["Sie ist das Zentrum und der Ruhepunkt der Tonart.", "Sie erzeugt die größte Spannung.",
   "Sie steht nie am Schluss.", "Sie ist immer ein Mollakkord."], 0, "Viele Lieder beginnen und enden auf der Tonika.")
for q, r, k, ex in [("Wie heißt die Subdominante (IV. Stufe) in C-Dur?", "F", "Dur", "C-Dur: c d e f … Die 4. Stufe ist f → F-Dur."),
                    ("Wie heißt die Dominante (V. Stufe) in C-Dur?", "G", "Dur", "Die 5. Stufe von C-Dur ist g → G-Dur."),
                    ("Wie heißt die Subdominante in G-Dur?", "C", "Dur", "G-Dur: g a h c … Die 4. Stufe ist c → C-Dur."),
                    ("Wie heißt die Dominante in G-Dur?", "D", "Dur", "Die 5. Stufe von G-Dur ist d → D-Dur."),
                    ("Wie heißt die Subdominante in D-Dur?", "G", "Dur", "D-Dur: d e fis g … Die 4. Stufe ist g → G-Dur."),
                    ("Wie heißt die Dominante in D-Dur?", "A", "Dur", "Die 5. Stufe von D-Dur ist a → A-Dur."),
                    ("Wie heißt die Subdominante in F-Dur?", "B", "Dur", "F-Dur: f g a b … Die 4. Stufe ist b → B-Dur."),
                    ("Wie heißt die Dominante in F-Dur?", "C", "Dur", "Die 5. Stufe von F-Dur ist c → C-Dur.")]:
    keyq(q, r, k, ex, "Zähle die Tonleiter ab: 4. Stufe = Subdominante, 5. Stufe = Dominante.")
notes("Nenne die Töne der Dominante in C-Dur (Grundstellung, von unten).", ["g", "h", "d"], "Die Dominante in C-Dur ist G-Dur: g – h – d.")
multi("Welche Akkorde gehören zur einfachen Kadenz in G-Dur?", ["G", "C", "D", "Am", "F"], [0, 1, 2],
      "T = G, S = C, D = D. F gehört nicht einmal zur Tonart G-Dur (dort gibt es fis).")
mc("Ein Lied steht in D-Dur. Mit welchen drei Akkorden kann man es oft schon begleiten?", ["D, G, A", "D, E, F", "C, F, G", "D, Em, Hm"], 0,
   "Tonika D, Subdominante G, Dominante A.")
mc("Welche Akkordfolge ist das typische Schema des 4-Chord-Songs in C-Dur?", ["C – G – Am – F", "C – F – G – C", "Am – Dm – E – Am",
   "C – D – E – F"], 0, "Stufen I – V – VI – IV. Mit diesen vier Akkorden lassen sich sehr viele Popsongs begleiten.")
mc("Welche Stufen benutzt das bekannte 4-Chord-Schema?", ["I – V – VI – IV", "I – IV – V – I", "I – II – III – IV", "VI – V – IV – III"], 0,
   "In C-Dur: C (I) – G (V) – Am (VI) – F (IV).")
mc("Welcher der vier Akkorde im 4-Chord-Song ist ein Mollakkord?", ["der Akkord auf der VI. Stufe", "der Akkord auf der I. Stufe",
   "der Akkord auf der V. Stufe", "der Akkord auf der IV. Stufe"], 0, "Die VI. Stufe in Dur ist ein Molldreiklang, z. B. Am in C-Dur.")
cloze("Der 4-Chord-Song in G-Dur lautet: G – ___ – ___ – C.", [["D", "D-Dur"], ["Em", "e-Moll", "e Moll", "E-Moll"]],
      "I – V – VI – IV in G-Dur: G – D – Em – C.", strict=True)
for q, r, ex in [("Welcher Dreiklang steht in C-Dur auf der VI. Stufe?", "a", "C-Dur: c d e f g a … → a–c–e = a-Moll."),
                 ("Welcher Dreiklang steht in G-Dur auf der VI. Stufe?", "e", "G-Dur: g a h c d e … → e–g–h = e-Moll."),
                 ("Welcher Dreiklang steht in D-Dur auf der VI. Stufe?", "h", "D-Dur: d e fis g a h … → h–d–fis = h-Moll."),
                 ("Welcher Dreiklang steht in F-Dur auf der VI. Stufe?", "d", "F-Dur: f g a b c d … → d–f–a = d-Moll.")]:
    keyq(q, r, "Moll", ex, "Zähle sechs Stufen ab und baue mit leitereigenen Tönen einen Dreiklang.")
tf("Der Mollakkord auf der VI. Stufe einer Durtonart ist der Tonikadreiklang ihrer parallelen Molltonart.", True,
   "In C-Dur ist das a-Moll, die Parallele zu C-Dur.")
mc("Wozu nutzt man die Kadenz in der Praxis besonders oft?", ["zur Liedbegleitung mit Gitarre, Klavier oder Keyboard",
   "zum Stimmen der Instrumente", "zum Bestimmen des Tempos", "zum Aufwärmen der Stimme"], 0,
   "Mit Tonika, Subdominante und Dominante kann man viele Volks- und Kinderlieder begleiten.")
match("Ordne den Dreiklängen ihre Töne zu.", [["C-Dur", "c – e – g"], ["c-Moll", "c – es – g"], ["G-Dur", "g – h – d"],
      ["e-Moll", "e – g – h"]], "Bei C-Dur und c-Moll ändert sich nur die Terz.")
free("Erkläre, warum viele Lieder mit der Folge Dominante → Tonika enden.",
     "Die Dominante baut Spannung auf. Sie enthält den Leitton (in C-Dur das h), der zum Grundton strebt. Erst die Tonika löst "
     "diese Spannung auf und wirkt wie ein Ruhepunkt. Deshalb klingt D → T wie ein Schlusspunkt (Ganzschluss).",
     ["Spannung der Dominante", "Auflösung/Ruhe in der Tonika"])

# ================================================================== Motiv, Thema, Form, Blues (7/8)
topic("form_blues")
mc("Was ist ein musikalisches Motiv?", ["die kleinste sinnvolle, wiedererkennbare Tonfolge eines Stücks", "ein ganzes Lied",
   "der Text eines Liedes", "ein Instrument, das die Melodie spielt"], 0,
   "Ein Motiv besteht oft nur aus 2 bis 4 Tönen mit einem typischen Rhythmus.")
mc("Was ist ein musikalisches Thema?", ["ein längerer, prägender melodischer Gedanke, oft aus Motiven gebaut", "die Überschrift eines Liedes",
   "ein einzelner Ton", "die Begleitung einer Melodie"], 0, "Ein Thema kehrt in einem Stück wieder und wird verarbeitet.")
tf("Beethovens 5. Sinfonie beginnt mit einem berühmten Motiv aus vier Tönen: drei kurze und ein langer.", True,
   "Dieses „Schicksalsmotiv“ prägt den ganzen ersten Satz.")
match("Ordne den Veränderungen eines Motivs ihre Beschreibung zu.", [["Wiederholung", "das Motiv erklingt genau gleich noch einmal"],
      ["Sequenz", "das Motiv wird auf einer anderen Tonstufe wiederholt"], ["Umkehrung", "aufwärts wird abwärts und umgekehrt"],
      ["Krebs", "das Motiv wird rückwärts gespielt"], ["Vergrößerung", "die Notenwerte werden verlängert"]],
      "Mit solchen Techniken entwickeln Komponisten aus einem kleinen Motiv ganze Stücke.")
mc("Das Motiv c–d–e erklingt danach als d–e–f und dann als e–f–g. Wie nennt man das?", ["Sequenz", "Krebs", "Umkehrung", "Wiederholung"], 0,
   "Eine Sequenz verschiebt das Motiv Stufe für Stufe.")
mc("Das Motiv c–d–e wird als e–d–c gespielt. Wie nennt man das?", ["Krebs", "Sequenz", "Vergrößerung", "Prime"], 0,
   "Rückwärts gelesen = Krebs (der Krebs läuft angeblich rückwärts).")
mc("Das Motiv c–d–e (aufwärts) wird als c–h–a (abwärts) gespielt. Wie nennt man das?", ["Umkehrung", "Krebs", "Sequenz", "Variation"], 0,
   "Bei der Umkehrung werden die Richtungen gespiegelt: Schritt aufwärts wird Schritt abwärts.")
mc("Ein Lied hat die Form A – B – A. Was bedeutet das?", ["Teil A kehrt nach einem anderen Teil B wieder.", "Es gibt drei gleiche Teile.",
   "Es gibt drei völlig verschiedene Teile.", "Das Lied hat drei Strophen."], 0, "Diese dreiteilige Liedform ist sehr häufig.")
calc("Ein Stück hat die Form A – A – B – A. Wie oft erklingt Teil A?", 3, "A kommt am Anfang zweimal und am Ende noch einmal vor.")
short("Wie heißt eine Form, bei der ein Teil A immer wiederkehrt und dazwischen neue Teile stehen (A – B – A – C – A)?", ["Rondo", "Rondeau"],
      "Rondo kommt von „Rundgesang“. Der wiederkehrende Teil heißt Refrain.")
mc("Was ist eine Variation?", ["Ein Thema wird mehrmals verändert wiederholt.", "Ein Stück wird rückwärts gespielt.",
   "Ein Lied ohne Text.", "Ein Lied mit nur einer Strophe."], 0, "Melodie, Rhythmus, Tempo oder Tonart werden verändert, das Thema bleibt erkennbar.")
mc("Was ist ein Kanon?", ["Mehrere Stimmen singen nacheinander versetzt dieselbe Melodie.", "Alle singen gleichzeitig dieselbe Melodie.",
   "Ein Lied mit Refrain.", "Ein Solo für eine Stimme."], 0, "Beispiel: „Bruder Jakob“. Die Stimmen passen übereinander, weil die Melodie dafür gebaut ist.")
mc("Was ist ein Strophenlied?", ["Alle Strophen haben dieselbe Melodie, aber einen anderen Text.", "Jede Strophe hat eine neue Melodie.",
   "Es hat nur eine Strophe.", "Es wird nur gesummt."], 0, "Die meisten Volkslieder sind Strophenlieder.")
mc("Was bedeutet „D. C. al Fine“ (Da capo al Fine)?", ["von vorn bis zum Wort „Fine“ spielen", "bis zum Ende leiser werden",
   "das Stück sofort beenden", "nur die letzte Zeile wiederholen"], 0, "Da capo heißt „vom Kopf“, also vom Anfang. Fine heißt Ende.")
mc("Was bedeutet ein doppelter Taktstrich mit zwei Punkten (Wiederholungszeichen)?", ["Der Abschnitt wird wiederholt.",
   "Das Stück ist zu Ende.", "Hier beginnt ein Solo.", "Hier ist eine Pause."], 0, "Zwischen den Wiederholungszeichen wird noch einmal gespielt.")
mc("Wozu dienen die Klammern „1.“ und „2.“ (Volta) über den letzten Takten eines Abschnitts?", ["Beim ersten Durchgang spielt man Klammer 1, bei der Wiederholung Klammer 2.",
   "Man spielt beide Klammern gleichzeitig.", "Sie zeigen die Strophennummer im Text.", "Sie geben die Lautstärke an."], 0,
   "So kann die Wiederholung ein anderes Ende haben.")
short("Wie nennt man den Schlussteil eines Stücks, der nach der eigentlichen Form noch angehängt wird?", ["Coda", "Koda", "Outro"],
      "Coda heißt „Schwanz“. In Popsongs sagt man Outro.")
cloze("Eine Periode ist ein zweiteiliger musikalischer Satz. Sie besteht aus ___ und ___.", [["Vordersatz"], ["Nachsatz"]],
      "Der Vordersatz endet offen (wie eine Frage), der Nachsatz geschlossen (wie eine Antwort).")
tf("Der Vordersatz einer Periode endet meist offen, der Nachsatz endet geschlossen auf dem Grundton.", True,
   "Man spricht von Halbschluss und Ganzschluss.")
mc("Wo und wann entstand der Blues?", ["bei Afroamerikanern im Süden der USA, Ende des 19. Jahrhunderts", "in Wien um 1780",
   "in England in den 1960er-Jahren", "in Jamaika um 1970"], 0,
   "Der Blues entstand aus Worksongs, Spirituals und afrikanischen Musiktraditionen.")
tf("Zu den Wurzeln des Blues gehören Arbeitslieder (Worksongs) und Spirituals.", True,
   "Diese Lieder sangen versklavte Menschen und ihre Nachfahren bei der Arbeit und im Gottesdienst.")
calc("Wie viele Takte hat das klassische Bluesschema?", 12, "Man spricht vom 12-taktigen Blues: drei Zeilen zu je vier Takten.")
calc("In wie viele Zeilen zu je vier Takten gliedert sich das 12-taktige Bluesschema?", 3, "3 × 4 = 12 Takte.")
order("Ordne die Zeilen des 12-taktigen Bluesschemas (Grundform).", ["Takte 1–4: I – I – I – I", "Takte 5–8: IV – IV – I – I",
      "Takte 9–12: V – IV – I – I"], "Es werden nur die drei Hauptstufen I, IV und V benutzt.")
mc("Welche Stufe steht im 12-taktigen Blues in Takt 5?", ["IV", "I", "V", "VI"], 0, "Takte 5 und 6 stehen auf der IV. Stufe (Subdominante).")
mc("Welche Stufe steht im 12-taktigen Blues in Takt 9?", ["V", "IV", "I", "II"], 0, "In Takt 9 steht die Dominante (V), dann folgt die IV.")
keyq("Ein Blues steht in C. Welcher Akkord kommt in Takt 5 (IV. Stufe)?", "F", "Dur", "IV. Stufe in C = F.")
keyq("Ein Blues steht in C. Welcher Akkord kommt in Takt 9 (V. Stufe)?", "G", "Dur", "V. Stufe in C = G (oft als G7 gespielt).")
match("Ein Blues steht in G. Ordne den Stufen die Akkorde zu.", [["I", "G"], ["IV", "C"], ["V", "D"]],
      "G-Dur: g a h c d … IV = C, V = D.")
mc("Welche Textform hat eine typische Bluesstrophe?", ["A – A – B: Zeile 1 wird wiederholt, Zeile 3 antwortet",
   "A – B – C: drei völlig verschiedene Zeilen", "nur eine einzige Zeile", "A – B – A – B wie im Gedicht"], 0,
   "Zwei gleiche Zeilen schildern ein Problem, die dritte bringt eine Antwort oder Pointe.")
multi("Welche Stufen der Tonleiter werden als „Blue Notes“ leicht erniedrigt?", ["3. Stufe", "5. Stufe", "7. Stufe", "1. Stufe", "4. Stufe"],
      [0, 1, 2], "Die erniedrigte Terz, Quinte und Septime geben dem Blues seinen typischen, „schmutzigen“ Klang.")
short("Wie heißt das Wechselspiel, bei dem ein Sänger oder Instrument „ruft“ und andere „antworten“?",
      ["Call and Response", "Call & Response", "Call-and-Response", "Ruf und Antwort", "Ruf-Antwort-Prinzip", "Ruf-Antwort"],
      "Call and Response stammt aus afrikanischer Musik und ist im Blues, Gospel und Pop wichtig.")
mc("Welche Stimmung haben viele traditionelle Blues-Texte?", ["Sie erzählen von Sorgen, Not und Sehnsucht.", "Sie sind immer lustige Tanzlieder.",
   "Sie preisen Könige.", "Sie sind Kirchengebete auf Latein."], 0, "„Blue“ heißt im Englischen auch traurig, niedergeschlagen.")
mc("Welche Instrumente spielten im frühen Blues oft eine Hauptrolle?", ["Gitarre und Mundharmonika", "Orgel und Pauke",
   "Harfe und Oboe", "Cembalo und Fagott"], 0, "Gitarre und Mundharmonika waren billig und leicht zu transportieren.")
tf("Rock'n'Roll und viele Rocksongs benutzen das 12-taktige Bluesschema.", True, "Der Blues ist eine der wichtigsten Wurzeln der Rockmusik.")
mc("Was bedeutet Improvisation?", ["Musik wird beim Spielen spontan erfunden.", "Musik wird genau nach Noten gespielt.",
   "Ein Stück wird auswendig gelernt.", "Ein Stück wird aufgenommen."], 0, "Im Blues und Jazz improvisiert man oft über das Bluesschema.")
mc("Was bedeutet das Akkordsymbol C7?", ["C-Dur-Dreiklang mit zusätzlicher kleiner Septime (c–e–g–b)", "C-Dur auf der 7. Stufe",
   "sieben C-Dur-Akkorde nacheinander", "c-Moll mit großer Septime"], 0, "Septakkorde wie C7, F7 und G7 klingen typisch nach Blues.")
notes("Nenne die vier Töne des Akkords C7 (von unten).", ["c", "e", "g", "b"], "C-Dur (c–e–g) plus kleine Septime über c: b.",
      "Die kleine Septime über c ist um einen Ganzton kleiner als die Oktave.")
mc("Was ist ein Walking Bass?", ["eine Basslinie, die gleichmäßig in Vierteln „läuft“", "ein Bass, der nur einen Ton hält",
   "ein Bassinstrument aus Afrika", "ein Tanzschritt"], 0, "Der Walking Bass ist typisch für Blues und Jazz.")
mc("Was ist ein Turnaround im Blues?", ["eine Wendung in den letzten Takten, die zurück zum Anfang führt", "das Umdrehen der Gitarre",
   "der erste Takt", "eine Pause in der Mitte"], 0, "Oft steht im letzten Takt die V. Stufe, damit es wieder von vorn losgeht.")
tf("Ein Blues kann man auf vielen Instrumenten oder mit einer DAW (Musiksoftware) spielen, weil nur drei Akkorde gebraucht werden.", True,
   "Die Hauptstufen I, IV und V reichen für das Grundschema.")
mc("Ein Popsong hat Strophen mit wechselndem Text und einen Teil, der immer gleich wiederkehrt. Wie heißt dieser Teil?",
   ["Refrain", "Intro", "Bridge", "Coda"], 0, "Der Refrain (englisch Chorus) ist meist der eingängigste Teil.")
tf("Eine Phrase ist ein musikalischer Abschnitt, der ähnlich wie ein Satz in der Sprache gebaut ist.", True,
   "Phrasen sind oft 2 oder 4 Takte lang; am Ende atmet man beim Singen.")
mc("Woran erkennt man ein Thema im Notentext wieder, auch wenn es verändert ist?", ["am typischen Rhythmus und Melodieverlauf",
   "an der Seitenzahl", "an der Taktart allein", "nur am Notenschlüssel"], 0,
   "Rhythmus und Melodiebogen bleiben meist erkennbar, auch wenn Tonhöhe oder Instrument wechseln.")
free("Beschreibe das 12-taktige Bluesschema in C. Nenne die Akkorde für alle drei Zeilen.",
     "Zeile 1 (Takt 1–4): C – C – C – C. Zeile 2 (Takt 5–8): F – F – C – C. Zeile 3 (Takt 9–12): G – F – C – C "
     "(oft mit G im letzten Takt als Turnaround). Es werden nur I (C), IV (F) und V (G) benutzt.",
     ["drei Zeilen à vier Takte", "Akkorde C, F, G an der richtigen Stelle"])
tf("Ein Kanon kann nur von genau zwei Stimmen gesungen werden.", False,
   "Viele Kanons sind drei- oder vierstimmig. Jede Stimme setzt einen Abschnitt später ein.")
short("Wie nennt man den einleitenden Teil eines Musikstücks vor dem eigentlichen Beginn der Melodie?",
      ["Einleitung", "Intro", "Vorspiel", "Introduktion"], "Bei Popsongs heißt er Intro, in der Oper Ouvertüre oder Vorspiel.")
match("Ordne den Formschemata ihren Namen zu.", [["A – B – A", "dreiteilige Liedform"], ["A – B – A – C – A", "Rondo"],
      ["A – A' – A'' – A'''", "Variationen"], ["A – A – B", "Barform"]],
      "Der Strich (A') zeigt, dass ein Teil verändert wiederkommt.")
calc("In welchem Takt kehrt das 12-taktige Bluesschema (Grundform) nach der IV. Stufe zum ersten Mal zur I. Stufe zurück?", 7,
     "Takte 5–6: IV, Takte 7–8: I.")

# ================================================================== Stimme und Gehör (7/8)
topic("stimme")
mc("Wo sitzen die Stimmlippen (Stimmbänder)?", ["im Kehlkopf", "in der Lunge", "in der Nase", "im Mittelohr"], 0,
   "Der Kehlkopf sitzt vorn am Hals. Bei Jungen sieht man ihn später als „Adamsapfel“.")
mc("Wie entsteht der Ton beim Singen?", ["Die Atemluft bringt die Stimmlippen zum Schwingen.", "Die Zunge schlägt gegen die Zähne.",
   "Die Lunge vibriert.", "Die Ohren erzeugen den Ton."], 0, "Die schwingenden Stimmlippen erzeugen den Grundton, Rachen, Mund und Nase formen den Klang.")
multi("Welche Körperräume verstärken als Resonanzräume den Stimmklang?", ["Rachen", "Mundraum", "Nasenraum", "Magen", "Kniegelenk"],
      [0, 1, 2], "Wie der Körper einer Gitarre verstärken diese Hohlräume den Ton.")
short("Wie heißt der große Atemmuskel unter der Lunge, der beim Singen die Atmung stützt?", ["Zwerchfell", "Diaphragma"],
      "Beim Einatmen senkt sich das Zwerchfell, der Bauch wölbt sich leicht nach vorn.")
mc("Welche Atmung ist für das Singen am günstigsten?", ["tiefe Atmung mit dem Zwerchfell (Bauch und Flanken weiten sich)",
   "hohe Atmung, bei der die Schultern hochgehen", "möglichst flache Atmung", "nur durch die Nase schnüffeln"], 0,
   "Die tiefe Zwerchfellatmung gibt der Stimme Kraft, ohne den Hals zu verkrampfen.")
short("Wie nennt man die Veränderung der Stimme während der Pubertät?", ["Stimmbruch", "Mutation", "Stimmwechsel"],
      "Fachwort: Mutation (lateinisch mutare = verändern).")
mc("Was passiert im Stimmbruch im Kehlkopf?", ["Kehlkopf und Stimmlippen wachsen, die Stimmlippen werden länger und dicker.",
   "Die Stimmlippen werden kürzer.", "Der Kehlkopf verschwindet.", "Die Lunge wird kleiner."], 0,
   "Längere, dickere Stimmlippen schwingen langsamer, deshalb klingt die Stimme tiefer.")
mc("Um wie viel sinkt die Sprech- und Singstimme bei Jungen im Stimmbruch ungefähr?", ["um etwa eine Oktave",
   "um etwa einen Halbton", "gar nicht", "um zwei Oktaven"], 0, "Bei Jungen sinkt die Stimme um etwa eine Oktave.")
tf("Auch bei Mädchen verändert sich die Stimme in der Pubertät: Sie wird etwas tiefer und voller.", True,
   "Bei Mädchen sinkt die Stimme nur um etwa eine Terz. Die Veränderung ist weniger auffällig.")
mc("Woran kann man den Stimmbruch bei Jungen hören?", ["Die Stimme „kippt“ manchmal zwischen hoch und tief und klingt rau.",
   "Die Stimme wird plötzlich sehr hoch.", "Man kann gar nicht mehr sprechen.", "Die Stimme klingt immer gleich."], 0,
   "Die Stimme muss sich an die neuen, längeren Stimmlippen gewöhnen.")
tf("Im Stimmbruch sollte man ganz aufhören zu singen.", False,
   "Man darf weiter singen, aber in einer bequemen Lage, nicht zu laut und ohne Pressen.")
mc("Wie sollte man im Stimmbruch singen?", ["in bequemer Lage, nicht zu laut und ohne zu pressen",
   "möglichst hoch, um die Stimme zu trainieren", "möglichst laut", "nur flüsternd"], 0,
   "Die Stimme ist in dieser Zeit empfindlich. Überlastung kann ihr schaden.")
short("Wie heißt die Pflege der Stimme, damit sie gesund bleibt?", ["Stimmhygiene", "Stimmpflege"],
      "Dazu gehören Trinken, Pausen, Aufwärmen und das Vermeiden von Schreien.")
multi("Was gehört zu einer guten Stimmhygiene?", ["viel Wasser trinken", "die Stimme vor dem Singen aufwärmen",
      "Pausen machen, wenn die Stimme müde ist", "häufig laut schreien", "ständig räuspern"], [0, 1, 2],
      "Schreien und häufiges Räuspern reizen die Stimmlippen.")
tf("Häufiges Räuspern schont die Stimme.", False, "Räuspern reibt die Stimmlippen hart aneinander. Besser: schlucken oder einen Schluck Wasser trinken.")
tf("Lange Zeit zu flüstern ist für eine heisere Stimme keine Erholung, sondern kann sie zusätzlich anstrengen.", True,
   "Beim Flüstern verkrampft man oft. Besser ist echte Stimmruhe oder leises, entspanntes Sprechen.")
mc("Welches Getränk ist für die Stimme am besten?", ["stilles Wasser oder milder Tee", "eiskalte Limo", "sehr heißer Kaffee",
   "Energydrink"], 0, "Die Schleimhäute brauchen Feuchtigkeit. Sehr kalte, heiße oder zuckrige Getränke sind ungünstig.")
mc("Warum sollte man die Stimme vor dem Singen aufwärmen?", ["damit Muskeln und Stimmlippen geschmeidig werden und nicht überlastet",
   "damit die Stimme höher wird", "damit man schneller singen kann", "damit der Chor lauter wird"], 0,
   "Wie Sportler wärmen sich Sängerinnen und Sänger auf.")
multi("Welche Übungen eignen sich zum Einsingen?", ["Lippenflattern (Lippenbremse)", "Summen auf „mmm“", "Gähnen und Dehnen",
      "laut schreien", "mit hochgezogenen Schultern singen"], [0, 1, 2],
      "Lockere, leichte Übungen wärmen die Stimme auf, ohne sie zu belasten.")
mc("Welche Körperhaltung ist zum Singen günstig?", ["aufrecht, locker, Füße hüftbreit, Schultern entspannt",
   "zusammengesackt auf dem Stuhl", "Kopf weit nach hinten gelegt", "Arme fest verschränkt"], 0,
   "Eine aufrechte, lockere Haltung lässt den Atem frei fließen.")
mc("Was macht man bei der „Sirene“ als Stimmübung?", ["auf einem Laut stufenlos von tief nach hoch und zurück gleiten",
   "möglichst laut einen Ton schreien", "nur die Lippen bewegen", "die Luft anhalten"], 0,
   "Die Sirene dehnt die Stimme sanft über den ganzen Stimmumfang.")
order("Ordne die Stimmlagen von hoch nach tief.", ["Sopran", "Alt", "Tenor", "Bass"], "Sopran und Alt sind Frauen- oder Kinderstimmen, Tenor und Bass Männerstimmen.")
match("Ordne den Stimmlagen zu.", [["Sopran", "hohe Frauen- oder Kinderstimme"], ["Alt", "tiefe Frauenstimme"],
      ["Tenor", "hohe Männerstimme"], ["Bass", "tiefe Männerstimme"]], "Dazwischen liegen Mezzosopran und Bariton.")
short("Wie heißt die mittlere Männerstimme zwischen Tenor und Bass?", ["Bariton"], "Der Bariton ist die häufigste Männerstimme.")
short("Wie heißt die mittlere Frauenstimme zwischen Sopran und Alt?", ["Mezzosopran", "Mezzo-Sopran", "Mezzo"],
      "Mezzo heißt „halb“ oder „mittel“.")
tf("Ein vierstimmiger gemischter Chor besteht meist aus Sopran, Alt, Tenor und Bass.", True, "Abgekürzt: SATB.")
mc("Welcher berühmte Knabenchor in Leipzig wurde einst von Johann Sebastian Bach als Kantor geleitet?", ["Thomanerchor",
   "Wiener Sängerknaben", "Dresdner Kreuzchor", "Regensburger Domspatzen"], 0, "Bach war ab 1723 Thomaskantor in Leipzig.")
mc("Was ist Schall?", ["Schwingungen, die sich z. B. durch die Luft ausbreiten", "ein Licht, das man hört", "ein elektrischer Strom",
   "ein besonders lauter Ton"], 0, "Schall entsteht, wenn etwas schwingt, und gelangt als Luftdruckwelle zum Ohr.")
match("Ordne die Teile des Ohres zu.", [["Ohrmuschel", "fängt den Schall ein"], ["Trommelfell", "gerät durch den Schall in Schwingung"],
      ["Gehörknöchelchen", "übertragen die Schwingungen ins Innenohr"], ["Hörschnecke", "wandelt Schwingungen in Nervensignale um"]],
      "Der Weg: Außenohr → Mittelohr → Innenohr → Hörnerv → Gehirn.")
order("Ordne den Weg des Schalls im Ohr.", ["Ohrmuschel", "Gehörgang", "Trommelfell", "Gehörknöchelchen", "Hörschnecke", "Hörnerv"],
      "Vom Außenohr über das Mittelohr ins Innenohr und dann zum Gehirn.")
multi("Wie heißen die drei Gehörknöchelchen im Mittelohr?", ["Hammer", "Amboss", "Steigbügel", "Zange", "Sattel"], [0, 1, 2],
      "Der Steigbügel ist der kleinste Knochen des menschlichen Körpers.")
mc("In welchem Teil des Ohres liegen die empfindlichen Haarsinneszellen?", ["in der Hörschnecke (Innenohr)", "in der Ohrmuschel",
   "im Trommelfell", "im Gehörgang"], 0, "Die Haarsinneszellen in der Schnecke wandeln Schwingungen in Nervensignale um.")
tf("Zerstörte Haarsinneszellen im Innenohr wachsen beim Menschen nicht wieder nach.", True,
   "Deshalb ist ein Gehörschaden durch Lärm dauerhaft.")
mc("In welcher Einheit misst man die Lautstärke (den Schallpegel)?", ["Dezibel (dB)", "Hertz (Hz)", "Watt (W)", "Meter (m)"], 0,
   "Je höher der Dezibel-Wert, desto lauter.")
mc("In welcher Einheit misst man die Frequenz, also wie viele Schwingungen pro Sekunde ein Ton hat?", ["Hertz (Hz)", "Dezibel (dB)",
   "Newton (N)", "Volt (V)"], 0, "Der Kammerton a' hat 440 Hz: 440 Schwingungen pro Sekunde.")
tf("Je mehr Schwingungen pro Sekunde ein Ton hat, desto höher klingt er.", True, "Hohe Frequenz = hoher Ton.")
calc("Wie viele Hertz hat der Kammerton a', nach dem Orchester meist stimmen?", 440, "a' = 440 Hz (manche Orchester stimmen auf 442 Hz).")
mc("Welchen Frequenzbereich kann ein junger Mensch ungefähr hören?", ["etwa 20 Hz bis 20 000 Hz", "etwa 1 Hz bis 100 Hz",
   "etwa 500 Hz bis 1000 Hz", "etwa 100 000 Hz bis 1 000 000 Hz"], 0,
   "Mit dem Alter sinkt die obere Grenze. Darüber liegt Ultraschall, darunter Infraschall.")
match("Ordne die Begriffe zu.", [["Ultraschall", "zu hoch für das menschliche Ohr"], ["Infraschall", "zu tief für das menschliche Ohr"],
      ["Tinnitus", "dauerndes Pfeifen oder Rauschen im Ohr"], ["Schmerzgrenze", "so laut, dass das Hören wehtut"]],
      "Fledermäuse nutzen Ultraschall, Elefanten können sich mit Infraschall verständigen.")
order("Ordne die Geräusche von leise nach laut.", ["Blätterrascheln", "normales Gespräch", "Straßenverkehr", "Rockkonzert direkt vor der Bühne"],
      "Etwa 20 dB, 60 dB, 80 dB und über 100 dB.")
mc("Ab welchem Schallpegel kann dauerhafter Lärm das Gehör schädigen?", ["ab etwa 85 dB", "ab etwa 20 dB", "ab etwa 40 dB",
   "erst ab 200 dB"], 0, "Je lauter und länger, desto gefährlicher. Bei Konzerten helfen Gehörschutzstöpsel.")
mc("Wie schützt du dein Gehör beim Musikhören mit Kopfhörern am besten?", ["Lautstärke niedrig halten und Hörpausen machen",
   "immer auf volle Lautstärke stellen", "Kopfhörer nur im Bett benutzen", "nur Bässe hören"], 0,
   "Eine Faustregel: höchstens 60 % Lautstärke und nicht länger als etwa 60 Minuten am Stück.")
tf("Ein Pfeifen im Ohr nach einem lauten Konzert ist ein Warnsignal des Gehörs.", True,
   "Es zeigt, dass die Haarsinneszellen überlastet waren. Dem Gehör dann Ruhe gönnen.")
mc("Warum klingt die eigene Stimme auf einer Aufnahme oft fremd?", ["Man hört sich selbst sonst auch über die Knochen im Kopf.",
   "Mikrofone verändern immer die Tonhöhe.", "Die Aufnahme ist immer zu leise.", "Weil man beim Aufnehmen schneller spricht."], 0,
   "Beim Sprechen leiten die Schädelknochen tiefe Anteile ins Ohr. Die Aufnahme zeigt, wie andere einen hören.")
mc("Was bedeutet „Intonation“ beim Singen?", ["die Genauigkeit der Tonhöhe (sauber oder unsauber singen)", "die Lautstärke",
   "die Aussprache des Textes", "das Einatmen"], 0, "Wer sauber intoniert, trifft die Töne genau.")
mc("Was ist der Stimmumfang?", ["der Bereich vom tiefsten bis zum höchsten Ton, den man singen kann", "die Lautstärke der Stimme",
   "die Länge der Stimmlippen", "die Zahl der Lieder, die man kennt"], 0, "Er wird oft in Oktaven angegeben.")
free("Mia ist morgen beim Chorkonzert und hat heute leichte Halsschmerzen. Gib ihr drei Tipps zur Stimmhygiene.",
     "Sie sollte viel stilles Wasser oder milden Tee trinken, die Stimme schonen (nicht schreien, nicht ständig räuspern, nicht lange "
     "flüstern) und sich vor dem Konzert sanft einsingen, z. B. mit Summen oder Lippenflattern. Wird es schlimmer, lieber pausieren.",
     ["mindestens drei passende Tipps", "keine schädlichen Ratschläge wie laut üben oder räuspern"])
tf("Die Stimmlippen eines erwachsenen Mannes sind länger als die eines Kindes.", True,
   "Längere Stimmlippen schwingen langsamer – deshalb sind Männerstimmen tiefer.")
short("Wie nennt man das Singen ohne Begleitung durch Instrumente?", ["a cappella", "acapella", "a capella", "a-cappella", "acappella"],
      "A cappella heißt „wie in der Kapelle“. Früher sang man in Kirchen oft ohne Instrumente.")

# ================================================================== Rock- und Popmusik (7/8)
topic("rockpop")
multi("Welche Musikrichtungen gehören zu den Wurzeln der Rock- und Popmusik?", ["Blues", "Gospel", "Country", "Barockoper", "Gregorianischer Choral"],
      [0, 1, 2], "Aus Blues, Rhythm and Blues, Gospel und Country entstand in den 1950er-Jahren der Rock'n'Roll.")
mc("In welchem Jahrzehnt entstand der Rock'n'Roll in den USA?", ["in den 1950er-Jahren", "in den 1920er-Jahren", "in den 1980er-Jahren",
   "um 1900"], 0, "Bekannte Musiker waren Elvis Presley, Chuck Berry und Little Richard.")
short("Welcher Sänger wurde als „King of Rock'n'Roll“ bezeichnet?", ["Elvis Presley", "Elvis", "Presley"],
      "Elvis Presley machte den Rock'n'Roll ab Mitte der 1950er-Jahre weltweit bekannt.")
mc("Aus welcher Stadt stammt die Band The Beatles?", ["Liverpool", "London", "New York", "Hamburg"], 0,
   "Die Beatles kamen aus Liverpool. Vor ihrem Durchbruch spielten sie oft in Hamburg.")
mc("Wo entstand der Hip-Hop in den 1970er-Jahren?", ["in der Bronx in New York", "in Liverpool", "in Wien", "in Jamaika"], 0,
   "Zum Hip-Hop gehören Rap, DJing, Breakdance und Graffiti.")
match("Ordne die Begriffe aus dem Hip-Hop zu.", [["Rap", "rhythmischer Sprechgesang"], ["DJ", "legt Platten auf und mischt Musik"],
      ["Scratching", "Platte wird hin und her bewegt, sodass ein Kratzgeräusch entsteht"], ["Sample", "kurzer Ausschnitt aus einer anderen Aufnahme"],
      ["Beat", "der rhythmische Grundgroove eines Songs"]], "Hip-Hop ist mehr als Musik: eine ganze Jugendkultur.")
mc("Aus welchem Land stammt der Reggae?", ["Jamaika", "Brasilien", "Irland", "Japan"], 0,
   "Der bekannteste Reggae-Musiker ist Bob Marley. Typisch: Betonung auf den unbetonten Zählzeiten (Offbeat).")
match("Ordne den Stilen ein typisches Merkmal zu.", [["Punk", "kurz, laut, einfach, rebellisch"], ["Heavy Metal", "stark verzerrte Gitarren, hohe Lautstärke"],
      ["Reggae", "betonter Offbeat, entspanntes Tempo"], ["Techno", "elektronisch, gleichmäßige Bassdrum auf jedem Schlag"],
      ["Soul", "gefühlvoller Gesang mit Gospel-Wurzeln"]], "Stile unterscheiden sich in Rhythmus, Klang, Instrumenten und Haltung.")
mc("Welches Instrument gehört NICHT zur typischen Rockband-Besetzung?", ["Harfe", "E-Gitarre", "E-Bass", "Schlagzeug"], 0,
   "Typisch sind Gesang, E-Gitarre(n), E-Bass, Schlagzeug und oft Keyboard.")
mc("Welche Aufgabe hat der E-Bass in einer Band?", ["Er spielt die tiefen Grundtöne und verbindet Rhythmus und Harmonie.",
   "Er spielt immer die Melodie.", "Er gibt mit Becken den Takt.", "Er singt die zweite Stimme."], 0,
   "Bass und Schlagzeug bilden zusammen die „Rhythmusgruppe“.")
match("Ordne die Teile des Schlagzeugs zu.", [["Bassdrum", "tiefe Trommel, mit dem Fuß gespielt"], ["Snare", "kleine Trommel mit Schnarrsaiten"],
      ["Hi-Hat", "zwei Becken, mit Fußpedal zusammengeklappt"], ["Tom-Toms", "Trommeln für Fills in verschiedenen Tonhöhen"],
      ["Crash-Becken", "lautes Becken für Akzente"]], "Ein Schlagzeuger spielt mit Händen und Füßen gleichzeitig.")
mc("Was ist der „Backbeat“ im Rock und Pop?", ["die Betonung auf den Zählzeiten 2 und 4", "die Betonung auf 1 und 3",
   "ein Solo am Ende", "ein Lied, das rückwärts gespielt wird"], 0, "Die Snare schlägt meist auf 2 und 4. Dazu klatscht man im Konzert.")
match("Ordne die Teile eines Popsongs zu.", [["Intro", "Einleitung am Anfang"], ["Strophe (Verse)", "erzählt die Geschichte, Text wechselt"],
      ["Refrain (Chorus)", "eingängiger Teil, kehrt mit gleichem Text wieder"], ["Bridge", "neuer Teil als Kontrast, meist nur einmal"],
      ["Outro", "Schlussteil"]], "Viele Songs folgen dem Schema Intro – Strophe – Refrain – Strophe – Refrain – Bridge – Refrain – Outro.")
order("Bringe den typischen Aufbau eines Popsongs in die richtige Reihenfolge.", ["Intro", "Strophe 1", "Refrain (1. Mal)", "Strophe 2",
      "Refrain (2. Mal)", "Bridge", "Refrain (3. Mal)", "Outro"], "Die Bridge bringt kurz vor Schluss Abwechslung, dann kommt der Refrain noch einmal.")
short("Wie nennt man die besonders eingängige Stelle eines Songs, die man sofort im Ohr behält?", ["Hook", "Hookline", "Ohrwurm"],
      "Die Hook (englisch: Haken) „hakt“ sich im Gedächtnis fest, oft im Refrain.")
mc("Was ist ein Riff?", ["eine kurze, oft wiederholte Tonfolge, meist auf der Gitarre", "ein langes Schlagzeugsolo",
   "eine Pause zwischen zwei Songs", "der Text eines Songs"], 0, "Riffs prägen viele Rocksongs und sind sofort wiedererkennbar.")
mc("Was ist eine Coverversion?", ["die neue Aufnahme eines Songs durch andere Musiker", "die Hülle einer CD",
   "die erste Aufnahme eines Songs", "ein Song ohne Gesang"], 0, "Wer einen Song covert, muss die Rechte der Urheber beachten.")
mc("Was bewirkt ein Verzerrer (Distortion) bei der E-Gitarre?", ["Der Klang wird rau, kräftig und „dreckig“.", "Die Gitarre wird leiser.",
   "Die Gitarre wird gestimmt.", "Die Saiten werden gewechselt."], 0, "Verzerrte Gitarren sind typisch für Rock und Metal.")
tf("Eine E-Gitarre braucht einen Verstärker, um laut gehört zu werden.", True,
   "Tonabnehmer wandeln die Saitenschwingung in elektrische Signale um, der Verstärker macht sie über Lautsprecher hörbar.")
short("Wie heißt Software, mit der man am Computer Musik aufnimmt, bearbeitet und mischt (Abkürzung)?",
      ["DAW", "Digital Audio Workstation", "digitale Audio-Workstation"], "DAW = Digital Audio Workstation.")
mc("Was macht ein Mischpult?", ["Es regelt Lautstärke und Klang mehrerer Instrumente und Mikrofone.", "Es stimmt die Gitarre.",
   "Es schreibt Noten.", "Es verkauft Tickets."], 0, "Am Mischpult entsteht der Gesamtklang einer Band.")
match("Ordne die Berufe der Musikbranche zu.", [["Produzent/Produzentin", "leitet die Aufnahme und formt den Klang eines Songs"],
      ["Tontechniker/Tontechnikerin", "bedient Mikrofone, Mischpult und Aufnahmetechnik"], ["Songwriter/Songwriterin", "schreibt Melodie und Text"],
      ["Manager/Managerin", "plant Termine, Verträge und die Karriere"], ["Veranstaltungstechniker/Veranstaltungstechnikerin", "baut Licht und Ton für Konzerte auf"]],
      "Hinter jedem Song arbeiten viele Menschen, nicht nur die Musiker.")
mc("Warum ist Popmusik ein wichtiger Teil der Jugendkultur?", ["Jugendliche drücken mit ihr Lebensgefühl, Meinungen und Zugehörigkeit aus.",
   "Weil sie nur in der Schule gespielt wird.", "Weil Erwachsene sie verboten haben.", "Weil sie immer ohne Text ist."], 0,
   "Musik, Kleidung und Stil zeigen oft, zu welcher Szene man gehört.")
mc("Was ist ein Protestsong?", ["ein Lied, das Kritik an Politik oder Gesellschaft übt", "ein Lied über das Wetter",
   "ein Lied ohne Gesang", "ein Kinderlied"], 0, "In den 1960er-Jahren sangen Musiker in den USA z. B. gegen den Vietnamkrieg.")
tf("Popsongs können Teil politischer und gesellschaftlicher Debatten sein, z. B. über Frieden, Umwelt oder Gerechtigkeit.", True,
   "Viele Songs greifen Themen ihrer Zeit auf und werden zu Hymnen von Bewegungen.")
mc("Was war das Woodstock-Festival 1969?", ["ein großes Open-Air-Festival in den USA, Symbol der Hippie- und Friedensbewegung",
   "eine Oper in Wien", "ein Barockkonzert", "ein Chorwettbewerb"], 0, "Rund 400 000 Menschen kamen zu dem Festival.")
tf("In der DDR brauchten Rockbands eine staatliche Spielerlaubnis, und Liedtexte wurden kontrolliert.", True,
   "Bands wie die Puhdys oder Karat waren erfolgreich, mussten aber mit Zensur leben.")
mc("Was ist die „Neue Deutsche Welle“?", ["eine Popmusikrichtung mit deutschen Texten Anfang der 1980er-Jahre",
   "ein Barockstil", "eine Sportart", "ein Radiosender"], 0, "Sie brachte viele deutschsprachige Songs in die Hitparaden.")
mc("Was sind die Charts?", ["Ranglisten der meistverkauften oder meistgestreamten Songs", "Noten für Schlagzeug",
   "Tanzschritte", "Konzertkarten"], 0, "Früher zählten Plattenverkäufe, heute auch Streams und Downloads.")
mc("Was bedeutet „Playback“ bei einem Auftritt?", ["Die Musik kommt von einer Aufnahme, statt live gespielt zu werden.",
   "Die Band spielt alles live.", "Das Publikum singt mit.", "Der Song wird rückwärts gespielt."], 0,
   "Beim Vollplayback singen die Künstler oft nur scheinbar.")
mc("Welcher Sender machte ab 1981 Musikvideos weltweit populär?", ["MTV", "BBC", "CNN", "ARD"], 0,
   "MTV (Music Television) zeigte rund um die Uhr Musikvideos.")
mc("Wie hören die meisten Jugendlichen heute Musik?", ["über Streamingdienste im Internet", "nur über Schallplatten",
   "nur im Konzertsaal", "über Telegrafen"], 0, "Streaming hat CD und Download weitgehend abgelöst.")
match("Ordne die Tonträger ihrer Zeit zu (Beginn der großen Verbreitung).", [["Schallplatte", "ab etwa 1900"], ["Musikkassette", "ab etwa 1970"],
      ["CD", "ab etwa 1985"], ["Streaming", "ab etwa 2010"]], "Jede neue Technik veränderte, wie Musik gehört und verkauft wird.")
short("Wie heißen die Becken des Schlagzeugs, die man mit einem Fußpedal zusammenschlägt?", ["Hi-Hat", "Hihat", "Hi Hat", "Charleston"],
      "Auf der Hi-Hat spielt der Schlagzeuger oft durchgehende Achtel.")
mc("Was ist ein „Fill“ beim Schlagzeug?", ["ein kurzer Übergang, oft auf den Toms, z. B. vor dem Refrain", "das Stimmen der Trommeln",
   "ein besonders leiser Schlag", "das Ende eines Konzerts"], 0, "Fills füllen Übergänge zwischen Songteilen.")
mc("Was ist „Leadgesang“?", ["die Hauptstimme eines Songs", "der Hintergrundchor", "ein Gitarrensolo", "der Text im Booklet"], 0,
   "Die Hintergrundstimmen heißen Backing Vocals.")
short("Wie nennt man die Hintergrundstimmen in einem Popsong?", ["Backing Vocals", "Backgroundgesang", "Background Vocals", "Chor",
      "Backgroundchor", "Hintergrundgesang"], "Backing Vocals unterstützen den Leadgesang, z. B. im Refrain.")
tf("Ein Popsong muss immer genau drei Minuten lang sein.", False, "Viele Songs sind etwa drei bis vier Minuten lang, aber das ist keine Regel.")
mc("Was ist ein Musikvideo?", ["ein kurzer Film zu einem Song, oft zur Werbung", "eine Notenausgabe", "eine Radiosendung",
   "ein Gitarrenverstärker"], 0, "Musikvideos sind heute vor allem auf Videoplattformen wichtig.")
mc("Was bedeutet „Offbeat“?", ["Betonung auf den Zählzeiten zwischen den Hauptschlägen", "ein Song ohne Takt",
   "ein Song in Moll", "ein schneller Schluss"], 0, "Im Reggae und Ska spielt die Gitarre auf die „und“-Zählzeiten.")
multi("Welche Merkmale sind typisch für Rockmusik?", ["E-Gitarre und Schlagzeug", "betonter Backbeat auf 2 und 4", "oft verzerrter Gitarrenklang",
      "Cembalo als Hauptinstrument", "Basso continuo"], [0, 1, 2], "Cembalo und Basso continuo gehören zur Barockmusik.")
mc("Wozu dient ein Click-Track bei Aufnahmen?", ["Er gibt allen Musikern über Kopfhörer ein gleichmäßiges Tempo vor.",
   "Er macht die Aufnahme lauter.", "Er verzerrt die Gitarre.", "Er ersetzt den Gesang."], 0, "Der Click ist ein Metronom im Kopfhörer.")
mc("Was regelt das Urheberrecht bei Musik?", ["Wer einen Song geschrieben hat, darf über seine Nutzung bestimmen und wird bezahlt.",
   "Jeder darf jeden Song kostenlos veröffentlichen.", "Nur Radiosender dürfen Musik hören.", "Musik darf nicht kopiert werden, auch nicht privat."], 0,
   "Für öffentliche Nutzung von Musik zahlt man Gebühren, die über eine Verwertungsgesellschaft an die Urheber gehen.")
tf("Ein fremder Song darf ohne Erlaubnis als Hintergrundmusik in ein eigenes, öffentlich hochgeladenes Video gesetzt werden.", False,
   "Dafür braucht man eine Lizenz oder lizenzfreie Musik. Das Urheberrecht schützt die Musiker.")
mc("Was ist ein Remix?", ["eine neu bearbeitete Fassung eines Songs, z. B. mit anderem Beat", "die erste Probe einer Band",
   "ein Song ohne Instrumente", "die Rückseite einer Schallplatte"], 0, "Remixe entstehen oft für Clubs und Tanzflächen.")
mc("Was ist typisch für Techno?", ["elektronisch erzeugte Klänge und eine gleichmäßige Bassdrum auf jedem Viertelschlag",
   "Gesang im Kirchenchor", "Akustikgitarre und Mundharmonika", "Streichquartett"], 0,
   "Techno entstand in den 1980er-Jahren in Detroit und wurde in Berlin nach dem Mauerfall sehr populär.")
order("Ordne die Stilrichtungen nach ihrer Entstehungszeit.", ["Blues", "Rock'n'Roll", "Punk", "Techno"],
      "Blues (um 1900), Rock'n'Roll (1950er), Punk (Mitte 1970er), Techno (1980er).")
free("Wähle einen Popsong, den du magst. Beschreibe seinen Aufbau (Songteile) und sage, worum es im Text geht.",
     "Beispiel: Der Song beginnt mit einem kurzen Intro auf dem Klavier. Es folgen Strophe 1 und der Refrain, dann Strophe 2 und noch einmal "
     "der Refrain. Nach einer ruhigeren Bridge kommt der Refrain ein letztes Mal, dann das Outro. Im Text geht es um Freundschaft.",
     ["mindestens drei Songteile in sinnvoller Reihenfolge", "Inhalt des Textes kurz beschrieben"])

# ================================================================== Barock: Bach und das Concerto grosso (7/8)
topic("barock")
mc("Welchen Zeitraum umfasst die Epoche des Barock in der Musik ungefähr?", ["etwa 1600 bis 1750", "etwa 1400 bis 1500",
   "etwa 1770 bis 1830", "etwa 1900 bis 1950"], 0, "Das Ende wird oft mit dem Todesjahr Johann Sebastian Bachs (1750) angegeben.")
mc("In welcher Stadt wurde Johann Sebastian Bach 1685 geboren?", ["Eisenach", "Leipzig", "Weimar", "Halle"], 0,
   "Bach wurde 1685 in Eisenach in Thüringen geboren. Sein Geburtshaus ist heute ein Museum.")
mc("Wofür schrieb Händel seine „Wassermusik“?", ["für eine Bootsfahrt des englischen Königs auf der Themse", "für ein Schwimmbad",
   "für eine Taufe in Leipzig", "für ein Theaterstück über das Meer"], 0, "1717 spielten Musiker auf einem Boot neben dem königlichen Schiff.")
calc("In welchem Jahr starb Johann Sebastian Bach?", 1750, "Bach starb 1750 in Leipzig. Mit seinem Tod endet nach üblicher Einteilung das Barock.")
mc("In welcher Stadt starb Bach und war dort fast 27 Jahre lang Thomaskantor?", ["Leipzig", "Eisenach", "Arnstadt", "Köthen"], 0,
   "Ab 1723 war Bach Thomaskantor in Leipzig: Er leitete den Thomanerchor und die Kirchenmusik der Stadt.")
order("Ordne Bachs Lebensstationen in der richtigen Reihenfolge.", ["Eisenach (Geburt)", "Ohrdruf (beim älteren Bruder)", "Arnstadt (Organist)",
      "Weimar (Hoforganist)", "Köthen (Hofkapellmeister)", "Leipzig (Thomaskantor)"],
      "Zwischen Arnstadt und Weimar war Bach noch kurz Organist in Mühlhausen.")
multi("Welche Orte in Thüringen sind Stationen in Bachs Leben?", ["Eisenach", "Arnstadt", "Weimar", "Mühlhausen", "Hamburg"], [0, 1, 2, 3],
      "Bach verbrachte über 30 Jahre seines Lebens in Thüringen. Hamburg gehört nicht dazu.")
mc("Warum kam Bach als Kind nach Ohrdruf?", ["Nach dem Tod seiner Eltern nahm ihn sein älterer Bruder auf.", "Er ging dort zur Universität.",
   "Er wurde dort Thomaskantor.", "Er war dort Hofkapellmeister."], 0, "Bach war mit 10 Jahren Waise. Sein Bruder Johann Christoph war Organist in Ohrdruf.")
tf("In Bachs Familie gab es über mehrere Generationen viele Musiker.", True,
   "In Thüringen war die Familie so bekannt, dass „Bach“ in Erfurt zeitweise ein anderes Wort für Musiker war.")
mc("Welches Instrument spielte Bach meisterhaft und für welches schrieb er viele Werke?", ["Orgel", "Trompete", "Gitarre", "Harfe"], 0,
   "Bach war einer der besten Organisten seiner Zeit. Berühmt ist z. B. die Toccata und Fuge d-Moll.")
match("Ordne Bachs Werke ihrer Art zu.", [["Brandenburgische Konzerte", "sechs Instrumentalkonzerte"], ["Matthäus-Passion", "Leidensgeschichte Jesu für Chor, Solisten und Orchester"],
      ["Weihnachtsoratorium", "sechs Kantaten für die Weihnachtszeit"], ["Das Wohltemperierte Klavier", "Präludien und Fugen in allen Tonarten"]],
      "Bach schrieb Kirchenmusik und Instrumentalmusik.")
mc("Wem widmete Bach 1721 seine sechs „Brandenburgischen Konzerte“?", ["dem Markgrafen von Brandenburg", "dem König von Frankreich",
   "dem Thomanerchor", "Georg Friedrich Händel"], 0, "Daher kommt der Name. Die Konzerte entstanden großteils in Bachs Köthener Zeit.")
mc("Welche Art von Musik schrieb Bach als Thomaskantor in Leipzig vor allem?", ["Kirchenmusik wie Kantaten und Passionen", "Opern",
   "Rocksongs", "Sinfonien"], 0, "Für die Gottesdienste brauchte er fast jeden Sonntag eine neue Kantate.")
tf("Bachs Musik war nach seinem Tod lange wenig bekannt und wurde 1829 durch eine Aufführung der Matthäus-Passion unter Felix Mendelssohn Bartholdy wiederentdeckt.",
   True, "Seitdem gilt Bach als einer der größten Komponisten überhaupt.")
mc("Welcher Komponist wurde ebenfalls 1685 geboren, stammt aus Halle und wurde in London berühmt?", ["Georg Friedrich Händel",
   "Antonio Vivaldi", "Wolfgang Amadeus Mozart", "Ludwig van Beethoven"], 0, "Händel schrieb z. B. den „Messias“ und die „Wassermusik“.")
mc("Welcher Komponist schrieb „Die vier Jahreszeiten“?", ["Antonio Vivaldi", "Johann Sebastian Bach", "Joseph Haydn", "Georg Philipp Telemann"], 0,
   "Vivaldi lebte in Venedig. „Die vier Jahreszeiten“ sind vier Violinkonzerte.")
match("Ordne die Barockkomponisten ihrer wichtigsten Wirkungsstadt zu.", [["Johann Sebastian Bach", "Leipzig"], ["Georg Friedrich Händel", "London"],
      ["Antonio Vivaldi", "Venedig"], ["Arcangelo Corelli", "Rom"], ["Georg Philipp Telemann", "Hamburg"]],
      "Barockmusiker arbeiteten an Höfen, in Kirchen und in Städten.")
mc("Welcher Komponist ist berühmt für seine Concerti grossi op. 6, darunter das „Weihnachtskonzert“?", ["Arcangelo Corelli",
   "Ludwig van Beethoven", "Elvis Presley", "Joseph Haydn"], 0, "Corelli prägte die Form des Concerto grosso in Rom.")
tf("Georg Philipp Telemann arbeitete auch einige Jahre in Eisenach.", True, "Telemann war von 1708 bis 1712 Kapellmeister in Eisenach.")
mc("Was ist ein Concerto grosso?", ["ein Konzert, in dem eine kleine Solistengruppe und das ganze Orchester sich abwechseln",
   "ein Konzert für ein einziges Soloinstrument ohne Orchester", "eine große Oper", "ein Lied für großen Chor"], 0,
   "Concerto grosso heißt „großes Konzert“. Typisch ist der Wechsel zwischen wenigen Solisten und allen.")
match("Ordne die Begriffe des Concerto grosso zu.", [["Concertino", "kleine Gruppe von Solisten"], ["Tutti (Ripieno)", "das ganze Orchester"],
      ["Basso continuo", "durchgehende Bassbegleitung, z. B. Cembalo und Cello"], ["Ritornell", "wiederkehrender Abschnitt des ganzen Orchesters"]],
      "Durch den Wechsel von Concertino und Tutti entsteht Kontrast.")
short("Wie heißt die kleine Solistengruppe im Concerto grosso?", ["Concertino", "Konzertino"],
      "Oft besteht das Concertino aus zwei Violinen und einem Violoncello.")
short("Wie nennt man im Concerto grosso das ganze Orchester (italienisch „alle“)?", ["Tutti", "Ripieno"],
      "Tutti heißt „alle“. Ein anderes Wort dafür ist Ripieno.")
mc("Welche Instrumente bilden typischerweise das Concertino in Corellis Concerti grossi?", ["zwei Violinen und ein Violoncello",
   "Trompete, Posaune und Tuba", "Klavier und Schlagzeug", "Gitarre und Bass"], 0, "Gegenüber stehen die Streicher des Tutti mit Basso continuo.")
mc("Was ist der Basso continuo (Generalbass)?", ["eine durchlaufende Bassstimme, über der ein Akkordinstrument Harmonien spielt",
   "ein besonders tiefer Sänger", "die lauteste Stelle des Stücks", "ein Schlaginstrument"], 0,
   "Meist spielen Cembalo oder Orgel und ein tiefes Streich- oder Blasinstrument. Zahlen über den Bassnoten zeigen die Akkorde an.")
mc("Welche Satzfolge ist bei barocken Konzerten (z. B. bei Vivaldi) häufig?", ["schnell – langsam – schnell", "langsam – langsam – langsam",
   "schnell – schnell – schnell – schnell", "nur ein einziger Satz"], 0, "Die drei Sätze bilden einen Kontrast: lebhaft, ruhig, lebhaft.")
mc("Was ist ein Ritornell?", ["ein wiederkehrender Abschnitt, den das ganze Orchester spielt", "ein Solo am Schluss",
   "ein langsamer Mittelsatz", "eine Pause zwischen den Sätzen"], 0, "Ritornell kommt von ritornare = zurückkehren.")
mc("Was versteht man unter Terrassendynamik?", ["stufenweiser Wechsel zwischen laut und leise ohne allmähliche Übergänge",
   "allmähliches Lauterwerden", "dauerndes Fortissimo", "Musik auf einer Terrasse"], 0,
   "Barockmusik wechselt oft plötzlich zwischen forte (Tutti) und piano (Solo), wie Stufen einer Terrasse.")
tf("Ein allmähliches Crescendo ist typisch für das Concerto grosso.", False,
   "Typisch ist die Terrassendynamik: Laut und leise wechseln stufenweise, z. B. zwischen Tutti und Concertino.")
mc("Welches Tasteninstrument gehört fest zum Basso continuo im Barock?", ["Cembalo", "E-Piano", "Akkordeon", "Synthesizer"], 0,
   "Das Cembalo zupft die Saiten und gibt dem Barockorchester seinen typischen, „glitzernden“ Klang.")
mc("Was ist eine Fuge?", ["ein mehrstimmiges Stück, in dem ein Thema nacheinander in allen Stimmen erscheint", "ein Lied mit Refrain",
   "ein schneller Tanz im 3/4-Takt", "ein Musikstück ohne Melodie"], 0, "Bach gilt als Meister der Fuge.")
short("Wie nennt man Musik, in der mehrere gleichberechtigte, selbstständige Stimmen gleichzeitig erklingen?", ["Polyphonie", "Polyfonie", "polyphon",
      "Mehrstimmigkeit"], "Poly = viel, phone = Stimme. Fugen und Kanons sind polyphon.")
mc("Woher stammt das Wort „Barock“ vermutlich?", ["von einem portugiesischen Wort für eine unregelmäßig geformte Perle", "von einem Komponisten namens Barock",
   "aus dem Englischen für „laut“", "von einer Stadt in Italien"], 0,
   "Später bezeichnete man damit den prunkvollen, verzierten Stil dieser Zeit.")
mc("Für wen schrieben Komponisten im Barock häufig ihre Musik?", ["für Fürstenhöfe und Kirchen", "für Streamingdienste",
   "nur für sich selbst", "für Fußballstadien"], 0, "Musiker waren meist bei einem Fürsten oder einer Kirche angestellt.")
mc("Welcher König gilt als Vorbild für die prunkvollen Fürstenhöfe des Barock?", ["Ludwig XIV. von Frankreich", "Karl der Große",
   "Heinrich VIII.", "Friedrich Barbarossa"], 0, "Der „Sonnenkönig“ ließ das Schloss Versailles bauen. Viele Fürsten ahmten seinen Hof nach.")
mc("Wann und wo entstanden die ersten Opern?", ["um 1600 in Italien", "um 1800 in Wien", "um 1950 in den USA", "um 1200 in Frankreich"], 0,
   "Eine der ersten bedeutenden Opern ist „L'Orfeo“ von Claudio Monteverdi (1607).")
tf("Bach hatte insgesamt 20 Kinder, von denen einige selbst berühmte Komponisten wurden.", True,
   "Bekannt sind z. B. Carl Philipp Emanuel und Johann Christian Bach. Etwa die Hälfte der Kinder starb früh.")
mc("Welche Stelle hatte Bach in Köthen, wo er viel Instrumentalmusik schrieb?", ["Hofkapellmeister beim Fürsten Leopold", "Thomaskantor",
   "Organist in einer Dorfkirche", "Opernsänger"], 0, "Am Köthener Hof brauchte man vor allem Instrumentalmusik, z. B. Konzerte und Suiten.")
tf("Bach wurde 1717 in Weimar für einige Wochen in Haft genommen, weil er ohne Erlaubnis nach Köthen wechseln wollte.", True,
   "Der Herzog wollte ihn nicht gehen lassen. Danach durfte Bach doch nach Köthen.")
mc("Woran erkennt man ein Concerto grosso beim Hören besonders gut?", ["am Wechsel zwischen wenigen Solisten und dem ganzen Orchester",
   "an einer E-Gitarre", "an einem Chor mit deutschem Text", "an einem Schlagzeugsolo"], 0,
   "Das Concertino klingt leiser und durchsichtiger, das Tutti voller und lauter.")
match("Ordne den Abschnitten im Concerto grosso ihren Klang zu.", [["Tutti", "voll und laut, alle spielen"],
      ["Concertino", "leiser und durchsichtig, nur wenige Solisten"], ["Basso continuo", "läuft unter beiden als Fundament mit"]],
      "Der Kontrast zwischen Tutti und Concertino prägt die Form.")
mc("Welches Gestaltungsprinzip prägt die Musik des Concerto grosso am stärksten?", ["Kontrast (laut – leise, viele – wenige)",
   "gleichbleibende Lautstärke", "freie Improvisation ohne Noten", "elektronische Klänge"], 0,
   "Concertare heißt auch „wetteifern“: Solisten und Orchester wetteifern miteinander.")
tf("Bach und Händel sind sich nie persönlich begegnet, obwohl sie im selben Jahr nicht weit voneinander geboren wurden.", True,
   "Bach versuchte zweimal, Händel zu treffen, verpasste ihn aber jeweils.")
mc("Was ist eine Suite im Barock?", ["eine Folge von verschiedenen Tänzen, z. B. Allemande, Courante, Sarabande, Gigue",
   "ein einzelnes Lied", "eine Oper in drei Akten", "ein Konzert für Orgel allein"], 0, "Die Tänze stehen meist in derselben Tonart, wechseln aber Tempo und Takt.")
mc("Was ist eine Kantate, wie Bach sie in Leipzig für die Gottesdienste schrieb?", ["ein mehrteiliges Gesangswerk mit Chören, Arien und Rezitativen",
   "ein Solostück für Laute", "ein Tanz im 3/4-Takt", "eine Fuge ohne Thema"], 0, "Bach schrieb über 200 Kantaten, die erhalten sind.")
tf("Antonio Vivaldi war Priester und unterrichtete Mädchen in einem Waisenhaus in Venedig im Musizieren.", True,
   "Wegen seiner roten Haare nannte man ihn den „roten Priester“. Viele seiner Konzerte schrieb er für dieses Mädchenorchester.")
cloze("Johann Sebastian Bach wurde ___ in ___ geboren und starb ___ in Leipzig.", [["1685"], ["Eisenach"], ["1750"]],
      "Bach ist der berühmteste Komponist aus Thüringen.")
free("Stelle Johann Sebastian Bach in drei bis vier Sätzen vor. Nenne mindestens zwei Lebensstationen und ein Werk.",
     "Johann Sebastian Bach wurde 1685 in Eisenach geboren und starb 1750 in Leipzig. Er war Organist in Arnstadt, Hoforganist in Weimar, "
     "Hofkapellmeister in Köthen und ab 1723 Thomaskantor in Leipzig. Zu seinen bekanntesten Werken gehören die Brandenburgischen Konzerte "
     "und die Matthäus-Passion.", ["mindestens zwei richtige Lebensstationen", "mindestens ein richtiges Werk"])

# ================================================================== Wiener Klassik (7/8)
topic("klassik")
mc("Welchen Zeitraum umfasst die Wiener Klassik ungefähr?", ["etwa 1770 bis 1830", "etwa 1600 bis 1750", "etwa 1850 bis 1900",
   "etwa 1950 bis 2000"], 0, "Sie endet etwa mit Beethovens Tod 1827.")
multi("Welche drei Komponisten zählen zur Wiener Klassik?", ["Joseph Haydn", "Wolfgang Amadeus Mozart", "Ludwig van Beethoven",
      "Johann Sebastian Bach", "Antonio Vivaldi"], [0, 1, 2], "Bach und Vivaldi gehören zum Barock.")
order("Ordne die Komponisten nach ihrem Geburtsjahr.", ["Johann Sebastian Bach", "Joseph Haydn", "Wolfgang Amadeus Mozart",
      "Ludwig van Beethoven"], "Bach 1685, Haydn 1732, Mozart 1756, Beethoven 1770.")
mc("In welcher Stadt wurde Wolfgang Amadeus Mozart 1756 geboren?", ["Salzburg", "Wien", "Bonn", "Leipzig"], 0,
   "Mozart wurde in Salzburg geboren und starb 1791 in Wien.")
mc("In welcher Stadt wurde Ludwig van Beethoven 1770 geboren?", ["Bonn", "Wien", "Salzburg", "Eisenach"], 0,
   "Beethoven zog als junger Mann nach Wien, wo er 1827 starb.")
match("Ordne die Komponisten ihrem Geburtsort zu.", [["Joseph Haydn", "Rohrau (Niederösterreich)"], ["Wolfgang Amadeus Mozart", "Salzburg"],
      ["Ludwig van Beethoven", "Bonn"]], "Gewirkt haben alle drei vor allem in Wien – daher der Name Wiener Klassik.")
mc("Was machte Mozart schon als Kind berühmt?", ["Er reiste als Wunderkind durch Europa und spielte vor Fürsten.", "Er gewann ein Gesangsturnier.",
   "Er erfand das Klavier.", "Er war Thomaskantor."], 0, "Sein Vater Leopold reiste mit ihm und seiner Schwester Nannerl an viele Höfe.")
short("Wie heißt das Verzeichnis, nach dem Mozarts Werke nummeriert werden (Abkürzung KV)?", ["Köchelverzeichnis", "Köchel-Verzeichnis", "Köchel"],
      "Ludwig von Köchel ordnete im 19. Jahrhundert Mozarts Werke. Beispiel: Eine kleine Nachtmusik, KV 525.")
match("Ordne die Werke ihrem Komponisten zu.", [["Die Zauberflöte", "Mozart"], ["Sinfonie mit dem Paukenschlag", "Haydn"],
      ["Für Elise", "Beethoven"], ["Brandenburgische Konzerte", "Bach"]], "Bach gehört zum Barock, die anderen drei zur Wiener Klassik.")
mc("Welches Werk von Mozart ist eine Serenade für Streicher mit vier Sätzen?", ["Eine kleine Nachtmusik", "Die vier Jahreszeiten",
   "Die Zauberflöte", "Der Messias"], 0, "Sätze: Allegro – Romanze – Menuett – Rondo.")
tf("Mozart hat sein Requiem nicht mehr vollenden können.", True, "Er starb 1791 während der Arbeit daran. Sein Schüler Süßmayr vollendete es.")
mc("Welches schwere Schicksal traf Beethoven ab etwa 30 Jahren?", ["Er wurde zunehmend taub.", "Er wurde blind.",
   "Er verlor eine Hand.", "Er konnte nicht mehr sprechen."], 0, "Trotzdem komponierte er weiter, z. B. seine 9. Sinfonie, als er fast völlig taub war.")
calc("Wie viele Sinfonien komponierte Beethoven?", 9, "Beethoven schrieb neun Sinfonien. Die 9. endet mit einem Chor.")
mc("Welche Melodie aus Beethovens 9. Sinfonie ist heute die Hymne der Europäischen Union?", ["„Ode an die Freude“", "„Für Elise“",
   "„Mondscheinsonate“", "„Kleine Nachtmusik“"], 0, "Der Text des Chors stammt von Friedrich Schiller, der lange in Weimar und Jena lebte.")
mc("Welche Melodie von Joseph Haydn ist heute die Melodie der deutschen Nationalhymne?", ["die Kaiserhymne „Gott erhalte Franz den Kaiser“",
   "die Ode an die Freude", "die Zauberflöten-Ouvertüre", "Für Elise"], 0, "Haydn schrieb die Melodie 1797. Der Text des Deutschlandlieds kam 1841 von Hoffmann von Fallersleben.")
short("Joseph Haydn schrieb über 100 Sinfonien. Welchen Spitznamen bekam er deshalb?", ["Vater der Sinfonie", "Vater der Symphonie",
      "Papa Haydn"], "Haydn hat die Form der Sinfonie entscheidend geprägt.")
mc("Für welche Fürstenfamilie arbeitete Haydn rund 30 Jahre lang als Kapellmeister?", ["Esterházy", "Medici", "Habsburg in Spanien",
   "Wettiner in Dresden"], 0, "Am Hof der Fürsten Esterházy hatte Haydn ein eigenes Orchester.")
mc("Was passiert in Haydns „Sinfonie mit dem Paukenschlag“ im langsamen Satz?", ["Nach einer leisen Melodie folgt plötzlich ein lauter Schlag.",
   "Die Pauke spielt das ganze Stück allein.", "Das Orchester verlässt die Bühne.", "Ein Chor setzt ein."], 0,
   "Haydn wollte damit angeblich schläfrige Zuhörer wecken.")
mc("Was geschieht am Ende von Haydns „Abschiedssinfonie“?", ["Die Musiker hören nacheinander auf und verlassen die Bühne.",
   "Alle spielen immer lauter.", "Der Dirigent singt.", "Das Publikum spielt mit."], 0,
   "Haydn zeigte so dem Fürsten, dass die Musiker endlich nach Hause zu ihren Familien wollten.")
order("Ordne die Sätze einer klassischen Sinfonie in der üblichen Reihenfolge.", ["schneller Kopfsatz", "langsamer Satz", "Menuett mit Trio",
      "schnelles Finale"], "Vier Sätze: schnell – langsam – tänzerisch – schnell.")
calc("Wie viele Sätze hat eine klassische Sinfonie meistens?", 4, "Schnell – langsam – Menuett – schnell.")
mc("In welchem Takt steht ein Menuett?", ["3/4-Takt", "4/4-Takt", "2/4-Takt", "6/8-Takt"], 0,
   "Das Menuett ist ein höfischer Tanz im 3/4-Takt. In der Mitte steht ein Trio, danach kehrt das Menuett wieder.")
order("Ordne die Teile der Sonatenhauptsatzform.", ["Exposition", "Durchführung", "Reprise", "Coda"],
      "Die Themen werden vorgestellt, verarbeitet und kehren wieder; die Coda schließt ab.")
match("Ordne die Teile der Sonatenhauptsatzform ihrer Aufgabe zu.", [["Exposition", "stellt Haupt- und Seitenthema vor"],
      ["Durchführung", "verarbeitet und verändert die Themen"], ["Reprise", "bringt die Themen wieder, nun in der Grundtonart"],
      ["Coda", "Schlussteil"]], "Diese Form steht meist im ersten Satz von Sinfonien, Sonaten und Streichquartetten.")
mc("Wie unterscheiden sich Haupt- und Seitenthema in der Exposition oft?", ["Sie bilden einen Kontrast, z. B. kraftvoll und gesanglich.",
   "Sie sind immer genau gleich.", "Das Seitenthema hat keine Melodie.", "Das Hauptthema ist immer leiser."], 0,
   "Der Kontrast macht die Form spannend. Das Seitenthema steht außerdem in einer anderen Tonart.")
match("Ordne die Besetzungen zu.", [["Streichquartett", "2 Violinen, Viola, Violoncello"], ["Klaviersonate", "Klavier allein"],
      ["Solokonzert", "Soloinstrument und Orchester"], ["Sinfonie", "großes Orchester ohne Solisten"]],
      "Haydn gilt auch als „Vater des Streichquartetts“.")
mc("Welches Tasteninstrument verdrängte in der Klassik das Cembalo?", ["das Hammerklavier (Fortepiano)", "die Orgel", "das Keyboard",
   "das Akkordeon"], 0, "Auf dem Hammerklavier kann man durch den Anschlag laut und leise spielen – daher der Name Pianoforte.")
mc("Welches Merkmal ist typisch für die Musik der Wiener Klassik?", ["klare, sangliche Melodien mit Begleitung und regelmäßigem Aufbau",
   "durchgehender Basso continuo mit Cembalo", "elektronische Klänge", "verzerrte Gitarren"], 0,
   "Die Melodie steht im Vordergrund, oft in Perioden aus 4 + 4 Takten.")
tf("In der Wiener Klassik entfiel der Basso continuo nach und nach.", True, "Die Harmonien wurden nun ausgeschrieben, z. B. als Alberti-Bass im Klavier.")
mc("Was ist ein Alberti-Bass?", ["eine Begleitung, die die Töne eines Akkords gebrochen in der Folge tief – hoch – mittel – hoch spielt",
   "ein besonders großer Kontrabass", "eine Bassstimme im Chor", "ein Instrument aus der Barockzeit"], 0,
   "Beispiel in C-Dur: c – g – e – g. Mozart nutzt ihn oft in Klaviersonaten.")
short("Wie nennt man Musik, bei der eine Melodiestimme im Vordergrund steht und die anderen Stimmen begleiten?",
      ["Homophonie", "Homofonie", "homophon"], "Das Gegenteil ist die Polyphonie mit gleichberechtigten Stimmen.")
mc("Welches Blasinstrument kam in der Klassik neu ins Orchester und wurde von Mozart besonders geschätzt?", ["Klarinette", "Blockflöte",
   "Saxophon", "Tuba"], 0, "Mozart schrieb z. B. ein Klarinettenkonzert und ein Klarinettenquintett.")
mc("Was ist die Solokadenz in einem klassischen Solokonzert?", ["ein virtuoser Abschnitt, in dem der Solist allein spielt",
   "die Akkordfolge T – S – D – T", "der Schlussapplaus", "ein Tanz im 3/4-Takt"], 0,
   "Das Orchester schweigt, der Solist zeigt sein Können. Danach setzt das Orchester wieder ein.")
mc("Welche geistige Bewegung prägte die Zeit der Wiener Klassik?", ["die Aufklärung", "die Reformation", "die Romantik des 20. Jahrhunderts",
   "der Barock"], 0, "Vernunft, Freiheit und Bildung für alle wurden wichtig. 1789 begann die Französische Revolution.")
mc("Wem widmete Beethoven ursprünglich seine 3. Sinfonie „Eroica“?", ["Napoleon Bonaparte", "Mozart", "Haydn", "dem König von Preußen"], 0,
   "Als Napoleon sich zum Kaiser krönte, strich Beethoven die Widmung wütend durch.")
tf("Beethoven war in seiner Jugend kurz Schüler von Joseph Haydn in Wien.", True, "Beethoven nahm ab 1792 Unterricht bei Haydn.")
mc("Welche Oper von Mozart hat den Vogelfänger Papageno als Figur?", ["Die Zauberflöte", "Fidelio", "Hänsel und Gretel", "Carmen"], 0,
   "Die Zauberflöte wurde 1791 in Wien uraufgeführt.")
mc("Welche einzige Oper komponierte Beethoven?", ["Fidelio", "Die Zauberflöte", "Don Giovanni", "Aida"], 0,
   "In „Fidelio“ befreit eine Frau ihren Mann aus dem Gefängnis – ein Werk über Freiheit.")
tf("Ein Schüler Mozarts, Johann Nepomuk Hummel, war später Hofkapellmeister in Weimar.", True,
   "Hummel wirkte ab 1819 in Weimar. Weimar war damals ein Zentrum der Kultur, mit Goethe und Schiller.")
mc("Woran erkennt man beim Hören ein Menuett?", ["an einem mäßigen Tanz im Dreiertakt", "an einem schnellen Marsch",
   "an einem Rocksong", "an freiem Sprechgesang"], 0, "Man zählt „eins – zwei – drei“ mit Betonung auf der Eins.")
mc("Was ist ein Rondo als Schlusssatz?", ["ein Satz, in dem ein Refrain mehrfach wiederkehrt (A – B – A – C – A)", "ein langsamer Trauermarsch",
   "eine Fuge", "eine Arie"], 0, "Rondo-Finale sind oft heiter und schnell, z. B. am Ende der „Kleinen Nachtmusik“.")
cloze("Die Wiener Klassik wird von drei Komponisten geprägt: Haydn, ___ und ___.", [["Mozart", "Wolfgang Amadeus Mozart"],
      ["Beethoven", "Ludwig van Beethoven"]], "Alle drei lebten und arbeiteten in Wien.")
mc("Welches Werk ist eine bekannte Klaviersonate von Beethoven?", ["Mondscheinsonate", "Die vier Jahreszeiten", "Wassermusik",
   "Weihnachtsoratorium"], 0, "Den Namen „Mondscheinsonate“ gab ihr erst ein Musikkritiker nach Beethovens Tod.")
tf("Mozart starb mit nur 35 Jahren.", True, "Mozart lebte von 1756 bis 1791.")
mc("Was war für Musiker in der Klassik neu im Vergleich zum Barock?", ["Einige arbeiteten als freie Künstler, nicht mehr nur für einen Fürsten.",
   "Sie mussten alle in Kirchen arbeiten.", "Sie durften keine Konzerte geben.", "Sie spielten nur noch Orgel."], 0,
   "Mozart und Beethoven lebten in Wien teilweise von Konzerten, Unterricht und Notenverkauf.")
free("Wähle ein mehrsätziges Werk der Wiener Klassik (z. B. Eine kleine Nachtmusik). Nenne Komponist, Besetzung und die Sätze.",
     "Eine kleine Nachtmusik von Wolfgang Amadeus Mozart (KV 525, 1787) ist eine Serenade für Streicher. Sie hat vier Sätze: "
     "1. Allegro (schnell, Sonatenhauptsatzform), 2. Romanze (langsam), 3. Menuett mit Trio, 4. Rondo (schnell).",
     ["Komponist und Besetzung richtig", "Satzfolge schnell – langsam – Menuett – schnell erkennbar"])
mc("Was ist das Trio in einem Menuett?", ["ein ruhigerer Mittelteil, nach dem das Menuett noch einmal erklingt", "ein Stück für genau drei Orchester",
   "der Schlussapplaus", "ein Solo für Pauke"], 0, "Form: Menuett – Trio – Menuett (A – B – A). Früher spielten im Trio oft nur drei Instrumente.")
tf("„Klassik“ bedeutet hier, dass diese Musik später als vorbildlich und mustergültig angesehen wurde.", True,
   "Im Alltag nennt man oft jede ältere Orchestermusik „Klassik“. Genau genommen ist die Wiener Klassik eine Epoche.")

# ================================================================== Musiktheater und Opernhaus (7/8)
topic("musiktheater")
mc("Was ist ein Mehrspartenhaus?", ["ein Theater mit mehreren Bereichen wie Oper, Schauspiel, Ballett und Konzert", "ein Kino mit vielen Sälen",
   "ein Musikgeschäft", "eine Musikschule"], 0, "In Thüringen gibt es mehrere solche Theater, z. B. in Weimar, Meiningen oder Gera und Altenburg.")
multi("Welche Sparten kann ein Mehrspartenhaus haben?", ["Musiktheater (Oper, Operette, Musical)", "Schauspiel", "Ballett/Tanz",
      "Konzert (Orchester)", "Fußball"], [0, 1, 2, 3], "Oft gibt es auch Puppentheater oder Kinder- und Jugendtheater.")
match("Ordne die Gattungen des Musiktheaters zu.", [["Oper", "fast alles wird gesungen, begleitet vom Orchester"],
      ["Operette", "heitere Handlung, gesungene Nummern und gesprochene Dialoge"], ["Musical", "Gesang, Tanz und Schauspiel, oft mit Pop- und Rockmusik"],
      ["Ballett", "Handlung wird nur durch Tanz und Musik erzählt"]], "Alle vier verbinden Musik und Bühne.")
short("Wie heißt der Text einer Oper (italienisch „Büchlein“)?", ["Libretto", "Textbuch"], "Der Autor des Librettos heißt Librettist.")
match("Ordne die Begriffe aus der Oper zu.", [["Arie", "Sologesang, der Gefühle ausdrückt"], ["Rezitativ", "sprechähnlicher Gesang, der die Handlung vorantreibt"],
      ["Ouvertüre", "Orchestereinleitung vor Beginn der Handlung"], ["Duett", "Gesang zu zweit"], ["Akt", "großer Abschnitt der Handlung"]],
      "Eine Oper ist aus solchen Nummern und Abschnitten aufgebaut.")
mc("Wo sitzt das Orchester bei einer Opernaufführung?", ["im Orchestergraben vor und unter der Bühne", "hinter dem Publikum",
   "auf dem Dach", "im Foyer"], 0, "So sieht das Publikum die Bühne frei, und die Musiker sehen den Dirigenten.")
match("Ordne die Räume eines Opernhauses ihrer Funktion zu.", [["Foyer", "Vorraum für das Publikum, z. B. in der Pause"],
      ["Zuschauerraum", "Plätze im Parkett und auf den Rängen"], ["Orchestergraben", "vertiefter Platz für das Orchester"],
      ["Hinterbühne", "Platz hinter der Hauptbühne für Kulissen"], ["Garderobe (Künstler)", "Raum, in dem sich Darsteller umziehen"]],
      "Viele Räume eines Theaters sieht das Publikum nie.")
short("Wie heißt der Raum hoch über der Bühne, in den Kulissen und Vorhänge an Seilen hochgezogen werden?", ["Schnürboden", "Schnuerboden"],
      "Vom Schnürboden aus können Bühnenbilder schnell herabgelassen werden.")
mc("Wozu dient der „Eiserne Vorhang“ im Theater?", ["Brandschutz: Er trennt im Notfall Bühne und Zuschauerraum.", "Er ist der Vorhang für die Pause.",
   "Er dämpft das Orchester.", "Er schützt vor Regen."], 0, "Er ist aus Stahl und wird vor jeder Vorstellung geprüft.")
mc("Was ist die Unterbühne?", ["der Raum unter der Bühne mit Versenkungen und Hebebühnen", "ein Kellerlager für Getränke",
   "der Platz für den Dirigenten", "die Kasse"], 0, "Durch Versenkungen können Darsteller oder Kulissen plötzlich auftauchen oder verschwinden.")
match("Ordne die Berufe am Theater zu.", [["Intendant/in", "leitet das ganze Theater und plant den Spielplan"],
      ["Regisseur/in", "erarbeitet die Inszenierung mit den Darstellern"], ["Bühnenbildner/in", "entwirft das Aussehen der Bühne"],
      ["Kostümbildner/in", "entwirft die Kleidung der Figuren"], ["Maskenbildner/in", "schminkt und frisiert die Darsteller, macht Perücken"]],
      "An einer Produktion arbeiten oft über hundert Menschen mit.")
match("Ordne weitere Theaterberufe zu.", [["Inspizient/in", "koordiniert den Ablauf der Vorstellung und gibt Zeichen"],
      ["Souffleur/Souffleuse", "flüstert den Darstellern bei Textlücken ein"], ["Dramaturg/in", "kümmert sich um Inhalt, Hintergründe und Programmheft"],
      ["Requisiteur/in", "besorgt und betreut die Gegenstände auf der Bühne"], ["Korrepetitor/in", "probt mit den Sängern am Klavier"]],
      "Viele dieser Berufe arbeiten hinter der Bühne.")
short("Wie heißt die Person, die während der Vorstellung am Pult neben der Bühne sitzt und alle Einsätze für Licht, Technik und Auftritte gibt?",
      ["Inspizient", "Inspizientin", "Inspizient/in"], "Der Inspizient ist sozusagen der „Fluglotse“ der Vorstellung.")
short("Wie heißt die Person, die einem Darsteller leise den Text vorsagt, wenn er stockt?", ["Souffleur", "Souffleuse", "Souffleur/Souffleuse"],
      "Souffler heißt auf Französisch „einflüstern“.")
mc("Wer leitet musikalisch eine Opernaufführung?", ["der Dirigent oder die Dirigentin", "der Inspizient", "die Maskenbildnerin",
   "der Requisiteur"], 0, "An großen Häusern ist der Chef der Musik der Generalmusikdirektor (GMD).")
mc("Welche Abteilung eines Theaters baut die Kulissen?", ["die Werkstätten, z. B. Schreinerei, Schlosserei und Malsaal", "die Kasse",
   "das Foyer", "der Orchestergraben"], 0, "Viele Theater bauen ihre Bühnenbilder selbst.")
mc("Was macht die Requisite?", ["Sie stellt Gegenstände bereit, die auf der Bühne benutzt werden, z. B. Becher oder Briefe.",
   "Sie schminkt die Darsteller.", "Sie spielt im Orchester.", "Sie verkauft Eintrittskarten."], 0, "Requisiten sind alle beweglichen Gegenstände im Spiel.")
mc("Wer arbeitet in der Maske?", ["Maskenbildnerinnen und Maskenbildner", "Bühnentechniker", "Musiker des Orchesters", "Platzanweiser"], 0,
   "In der Maske werden Darsteller geschminkt und bekommen Perücken oder Bärte.")
order("Ordne den Ablauf einer Musiktheaterproduktion.", ["Planung des Spielplans durch die Intendanz", "Entwürfe für Bühnenbild und Kostüme",
      "Proben mit Sängern und Orchester", "Generalprobe", "Premiere"], "Von der Idee bis zur ersten Vorstellung vergehen oft viele Monate.")
short("Wie heißt die erste öffentliche Vorstellung einer neuen Inszenierung?", ["Premiere"], "Bei einem ganz neuen Werk spricht man von Uraufführung.")
mc("Was ist die Generalprobe?", ["die letzte Probe vor der Premiere, die wie eine echte Vorstellung abläuft", "die erste Leseprobe",
   "eine Probe nur für das Orchester", "eine Probe ohne Kostüme"], 0, "Alles läuft wie am Abend: mit Kostümen, Licht und Orchester.")
mc("Was ist der Unterschied zwischen Uraufführung und Premiere?", ["Uraufführung: allererste Aufführung eines Werks überhaupt; Premiere: erste Vorstellung einer neuen Inszenierung",
   "Es gibt keinen Unterschied.", "Uraufführung ist immer im Freien.", "Premiere ist die letzte Vorstellung."], 0,
   "Die Zauberflöte wurde 1791 uraufgeführt, hat aber an jedem Theater immer wieder neue Premieren.")
short("Wie nennt man die Zeit von Spätsommer bis Frühsommer, in der ein Theater spielt?", ["Spielzeit", "Saison", "Theatersaison"],
      "Im Sommer haben die meisten Theater Ferien.")
mc("Wo sitzt das Publikum im Zuschauerraum auf der untersten Ebene?", ["im Parkett", "auf dem Rang", "in der Loge", "im Schnürboden"], 0,
   "Darüber liegen die Ränge. Logen sind kleine, abgetrennte Räume an der Seite.")
mc("Was ist der Chor in einer Oper?", ["eine Gruppe von Sängern, die z. B. Volk oder Soldaten darstellt", "der Dirigent", "der Text der Oper",
   "ein Raum im Keller"], 0, "Opernhäuser haben einen eigenen Opernchor.")
mc("Wer sind Statisten?", ["Darsteller ohne Text, die z. B. als Passanten auf der Bühne stehen", "die Hauptdarsteller",
   "die Orchestermusiker", "die Kritiker"], 0, "Statisten machen Bühnenszenen lebendig.")
mc("Welche Stimmlage hat die Königin der Nacht in Mozarts „Zauberflöte“?", ["Sopran (Koloratursopran)", "Bass", "Tenor", "Alt"], 0,
   "Ihre Rache-Arie reicht bis zum dreigestrichenen f und ist sehr schwer.")
mc("Welche Figur in der Zauberflöte ist ein Vogelfänger?", ["Papageno", "Tamino", "Sarastro", "Pamina"], 0,
   "Papageno ist eine lustige Figur mit einer Panflöte.")
mc("Welche Stimmlage singt Sarastro in der Zauberflöte?", ["Bass", "Sopran", "Tenor", "Alt"], 0, "Sarastro ist der weise Priester mit sehr tiefer Stimme.")
mc("Welche Märchenoper komponierte Engelbert Humperdinck?", ["Hänsel und Gretel", "Die Zauberflöte", "Fidelio", "Carmen"], 0,
   "Sie wurde 1893 in Weimar uraufgeführt – dirigiert von Richard Strauss.")
tf("Bei einer Opernvorstellung steht der Dirigent auf der Bühne zwischen den Sängern.", False,
   "Er steht am Pult im Orchestergraben. Die Sänger sehen ihn von der Bühne aus oder über Monitore.")
mc("Was ist eine Bauprobe?", ["Ein Bühnenbild wird früh mit einfachen Teilen probeweise aufgebaut, um es zu prüfen.",
   "Die Sänger proben auf einer Baustelle.", "Die letzte Probe vor der Premiere.", "Eine Probe für das Publikum."], 0,
   "So sieht man rechtzeitig, ob Größe, Wirkung und Sichtlinien stimmen, bevor die Werkstätten alles bauen.")
mc("Was wünscht man sich am Theater traditionell vor einer Vorstellung statt „Viel Glück“?", ["„Toi, toi, toi!“", "„Gute Nacht!“",
   "„Mahlzeit!“", "„Auf Wiedersehen!“"], 0, "Dazu spuckt man manchmal symbolisch über die linke Schulter. Bedanken soll man sich dafür nicht.")
mc("Welche Aufgabe hat die Ouvertüre?", ["Sie stimmt das Publikum vor Beginn der Handlung musikalisch ein.", "Sie beendet die Oper.",
   "Sie ist die Pause.", "Sie ist der Applaus."], 0, "Oft erklingen darin schon Melodien aus der Oper.")
mc("Was ist ein Rezitativ?", ["sprechähnlicher Gesang, der die Handlung erzählt", "eine lange Gefühlsarie", "ein Tanz", "ein Bühnenbild"], 0,
   "Im Rezitativ geht die Handlung weiter, in der Arie steht sie still und Gefühle werden gezeigt.")
tf("In einer Operette gibt es neben Gesang auch gesprochene Dialoge.", True, "Bekannt sind z. B. „Die Fledermaus“ von Johann Strauss.")
mc("Was ist typisch für ein Musical?", ["Gesang, Tanz und Schauspiel, oft mit Pop- und Rockmusik", "nur Orchestermusik ohne Gesang",
   "nur gesprochener Text", "Musik nur mit Orgel"], 0, "Musicals sind besonders in New York (Broadway) und London beliebt.")
multi("Welche Abteilungen gehören zur Bühnentechnik?", ["Beleuchtung", "Tontechnik", "Bühnenmaschinerie", "Kasse", "Kantine"], [0, 1, 2],
      "Die Bühnentechnik sorgt für Licht, Ton und bewegliche Bühnenteile.")
mc("Was ist eine Drehbühne?", ["eine Bühne, die sich drehen lässt, um schnell zwischen Bühnenbildern zu wechseln", "eine Tanzfläche im Foyer",
   "ein Platz für den Dirigenten", "ein Schrank für Kostüme"], 0, "So kann ein neues Bild sofort nach vorn gedreht werden.")
mc("Was macht ein Beleuchter oder eine Beleuchterin?", ["Scheinwerfer einrichten und das Licht für die Vorstellung steuern",
   "Noten kopieren", "Kostüme nähen", "die Sänger schminken"], 0, "Licht schafft Stimmungen: Tag, Nacht, Gewitter …")
mc("Wo arbeiten Schneiderinnen und Schneider im Theater?", ["in der Kostümabteilung", "im Orchestergraben", "im Schnürboden",
   "an der Kasse"], 0, "Dort werden Kostüme nach den Entwürfen der Kostümbildner genäht.")
mc("Was ist eine Probebühne?", ["ein Raum, in dem geprobt wird, während auf der Hauptbühne andere Stücke laufen", "die Bühne der Premiere",
   "ein Raum für das Publikum", "eine Bühne unter freiem Himmel"], 0, "Ein Theater spielt abends oft ein anderes Stück, als es tagsüber probt.")
tf("Ein Opernhaus spielt in einer Spielzeit meist mehrere verschiedene Stücke im Wechsel (Repertoire).", True,
   "So kann das Publikum an verschiedenen Abenden verschiedene Werke sehen.")
mc("Was macht die Intendanz eines Theaters?", ["Sie leitet das Haus und entscheidet über den Spielplan.", "Sie spielt die erste Geige.",
   "Sie schminkt die Sänger.", "Sie baut die Kulissen."], 0, "Der Intendant oder die Intendantin trägt die künstlerische Gesamtverantwortung.")
mc("Was ist ein Programmheft?", ["ein Heft mit Informationen zum Stück, zur Handlung und zu den Mitwirkenden", "die Partitur des Dirigenten",
   "eine Eintrittskarte", "ein Plan für die Pause"], 0, "Das Programmheft erstellt meist die Dramaturgie.")
mc("Was ist eine Partitur?", ["die Noten mit allen Stimmen untereinander, aus denen der Dirigent liest", "ein Kostümentwurf",
   "der Grundriss des Theaters", "die Liste der Zuschauer"], 0, "Jede Musikerin hat nur ihre eigene Stimme, der Dirigent sieht alle.")
mc("Welche Aufgabe hat die Platzanweiserin oder der Platzanweiser?", ["Sie oder er hilft dem Publikum, seine Plätze zu finden.",
   "Sie oder er dirigiert.", "Sie oder er singt im Chor.", "Sie oder er baut die Bühne."], 0, "Auch der Publikumsdienst gehört zum Theater.")
tf("Bei einer Opernaufführung wirken Musik, Gesang, Schauspiel, Bühnenbild, Kostüme und Licht zusammen.", True,
   "Deshalb nennt man die Oper auch ein „Gesamtkunstwerk“.")
free("Stell dir vor, du darfst einen Tag in einem Opernhaus mitarbeiten. Wähle einen Beruf, beschreibe seine Aufgaben und begründe deine Wahl.",
     "Ich möchte als Maskenbildnerin arbeiten. Maskenbildner schminken die Darsteller, machen Perücken und Bärte und verwandeln Sänger z. B. "
     "in alte Menschen oder Fabelwesen. Mich reizt daran, dass man genau arbeiten und kreativ sein muss.",
     ["Beruf mit passenden Aufgaben beschrieben", "persönliche Begründung"])

# >>> t1
# ================================================================== Synkopen und Quintenzirkel (9/10)
TOPICS.append({"id": "synkope_quinten", "name": "Synkopen und Quintenzirkel", "grade": "9/10"})
topic("synkope_quinten")
mc("Was ist eine Synkope?", ["Eine Note beginnt auf einer unbetonten Zeit und wird über die nächste betonte Zeit gehalten.",
   "Eine Pause am Taktanfang.", "Ein besonders lauter Schlusston.", "Eine Verzierung mit schnellen Wechselnoten."], 0,
   "Die Betonung wird gegen den Grundschlag verschoben. Dadurch klingt der Rhythmus „gegen den Takt“.")
mc("Wie erkennt man eine Synkope im Notenbild oft?", ["Ein Haltebogen verbindet eine unbetonte mit einer betonten Zählzeit.",
   "Über der Note steht ein Staccatopunkt.", "Der Takt wechselt in jedem Takt.", "Alle Noten haben denselben Wert."], 0,
   "Eine Note kann auch einfach länger notiert sein, etwa eine Viertel zwischen zwei Achteln, ohne dass ein Bogen nötig ist.")
tf("Bei einer Synkope wird eine Zählzeit betont, die im Takt normalerweise unbetont ist.", True,
   "Genau das erzeugt den „Stolper“-Effekt, der z. B. im Jazz und im Funk typisch ist.")
mc("Welche Zählzeiten sind im 4/4-Takt normalerweise betont?", ["Zählzeit 1 stark, Zählzeit 3 etwas schwächer", "Zählzeit 2 und 4",
   "nur Zählzeit 4", "alle gleich stark"], 0, "Die Betonung im 4/4-Takt ist schwer – leicht – halbschwer – leicht.")
mc("Welche Zählzeiten werden im 4/4-Takt bei Rock- und Popmusik oft vom Schlagzeug (Snare) betont?", ["2 und 4", "1 und 3", "nur 1", "nur 3"], 0,
   "Das nennt man Backbeat: Die Snare schlägt auf den eigentlich leichten Zeiten 2 und 4.")
short("Wie nennt man die Betonung der Zählzeiten 2 und 4 im 4/4-Takt in Rock und Pop?", ["Backbeat", "Back-Beat"],
      "Backbeat heißt wörtlich „Schlag nach hinten“. Er gibt der Musik ihren Drive.")
mc("Was bedeutet Offbeat?", ["Betonung der Zeiten zwischen den Grundschlägen, z. B. das „und“ beim Zählen", "ein Takt ohne Schlagzeug",
   "ein sehr langsamer Beat", "das Ausschalten der Musik"], 0,
   "Man zählt „1 und 2 und 3 und 4 und“. Beim Offbeat liegen die Akzente auf dem „und“. Im Reggae und Ska ist das typisch.")
match("Ordne Begriffe aus der Rhythmuslehre zu.", [["Synkope", "Betonung gegen den Grundschlag mit gehaltener Note"],
      ["Backbeat", "Betonung von 2 und 4 im 4/4-Takt"], ["Offbeat", "Betonung auf dem „und“ zwischen den Schlägen"],
      ["Auftakt", "Der Anfang liegt vor dem ersten vollen Takt"]], "Alle vier Begriffe beschreiben, wie Betonungen im Takt verteilt sind.")
cloze("Man zählt: 1 und 2 und 3 und 4 und. Die Betonung auf dem ___ nennt man ___.", [["und", "„und“"], ["Offbeat", "Off-Beat"]],
      "Reggae lebt vom Offbeat, meist gespielt von Gitarre oder Keyboard.")
mc("In welchem Musikstil sind Synkopen besonders typisch?", ["Jazz, Funk und Latin", "gregorianischer Choral", "Militärmärsche", "Kanon „Bruder Jakob“"], 0,
   "Der Jazz entstand aus Rhythmen, die gegen den Grundschlag spielen. Ragtime ist ein Beispiel dafür.")
mc("Welcher Musikstil des frühen 20. Jahrhunderts ist für seine synkopierte Klaviermusik bekannt?", ["Ragtime", "Gregorianik", "Minnesang", "Barock"], 0,
   "Scott Joplin ist der berühmteste Ragtime-Komponist. Seine Stücke haben eine gleichmäßige Bassbegleitung und eine synkopierte Melodie.")
mc("Wie bleibt der Grundschlag bei einer synkopierten Melodie hörbar?", ["Bass, Schlagzeug oder Begleitung spielen ihn gleichmäßig weiter.",
   "Er verschwindet vollständig.", "Er wird immer schneller.", "Er wird nur gesungen."], 0,
   "Der gleichmäßige Puls ist der Hintergrund, vor dem die Synkope als Reibung erst wirkt.")
mc("Ein Takt im 4/4: Achtel-Pause, dann Viertel, Viertel, Viertel, Achtel. Wo beginnen die Viertelnoten?", ["jeweils auf dem „und“ der Zählzeit",
   "genau auf den Zählzeiten 1, 2, 3", "nur auf Zählzeit 4", "überhaupt nicht im Takt"], 0,
   "Nach der Achtelpause beginnt die erste Viertel auf „1 und“, die zweite auf „2 und“ usw. Alle sind gegenüber dem Grundschlag verschoben, also synkopiert.")
tf("Eine Synkope kann man gut klatschen, wenn man dazu mit dem Fuß den Grundschlag tritt.", True,
   "Der Fuß hält den Puls, die Hände spielen den verschobenen Rhythmus dagegen.")
order("Ordne die Schritte, um einen synkopierten Rhythmus sicher zu klatschen.", ["Grundschlag mit dem Fuß gleichmäßig treten", "Rhythmus in Silben sprechen",
      "Rhythmus leise klatschen", "Rhythmus im Tempo mit Begleitung klatschen"], "Erst der Puls, dann der Rhythmus, dann das Tempo: So gelingt die Synkope sicher.")
mc("Wozu dient der Quintenzirkel?", ["Er zeigt die Verwandtschaft der Tonarten und ihre Vorzeichen.", "Er zeigt die Notenwerte.",
   "Er zeigt die Lautstärken.", "Er zeigt die Instrumente des Orchesters."], 0,
   "Man ordnet alle Tonarten im Kreis an, jeweils eine Quinte aufwärts. Vorzeichen und Verwandtschaft lassen sich ablesen.")
mc("Wie sind die Dur-Tonarten im Quintenzirkel angeordnet?", ["Von einer Tonart zur nächsten im Uhrzeigersinn geht es um eine Quinte aufwärts.",
   "Alphabetisch nach Namen.", "Nach dem Alter der Komponisten.", "Nach Tonhöhe der Stammtöne ohne Quinten."], 0,
   "C – G – D – A – E – H – Fis … Jede Tonart liegt eine reine Quinte über der vorherigen.")
order("Ordne die Dur-Tonarten im Quintenzirkel mit Kreuzvorzeichen, beginnend bei C-Dur.", ["C-Dur", "G-Dur", "D-Dur", "A-Dur", "E-Dur"],
      "Jede Quinte aufwärts bringt ein Kreuz mehr: 0, 1, 2, 3, 4 Kreuze.")
order("Ordne die Dur-Tonarten im Quintenzirkel mit B-Vorzeichen, beginnend bei C-Dur gegen den Uhrzeigersinn.", ["C-Dur", "F-Dur", "B-Dur", "Es-Dur", "As-Dur"],
      "Jede Quinte abwärts bringt ein b mehr: 0, 1, 2, 3, 4 b.")
match("Ordne die Dur-Tonarten ihren Vorzeichen zu.", [["G-Dur", "1 Kreuz (fis)"], ["D-Dur", "2 Kreuze (fis, cis)"], ["F-Dur", "1 b (b)"],
      ["B-Dur", "2 b (b, es)"], ["C-Dur", "keine Vorzeichen"]], "Diese fünf Tonarten haben höchstens 2 Vorzeichen, wie sie der Lehrplan für die einfache Kadenz verlangt.")
match("Ordne die Dur-Tonarten ihren Vorzeichen zu (mehr Vorzeichen).", [["A-Dur", "3 Kreuze"], ["E-Dur", "4 Kreuze"], ["Es-Dur", "3 b"],
      ["As-Dur", "4 b"], ["H-Dur", "5 Kreuze"]], "Zähle im Quintenzirkel von C aus: nach rechts Kreuze, nach links b.")
short("Wie viele Kreuze hat A-Dur?", ["3", "drei"], "Reihenfolge der Kreuze: fis, cis, gis. Das letzte Kreuz gis ist der Leitton der Tonart A-Dur.",
      "Zähle im Quintenzirkel: C, G, D, A.")
short("Wie viele b-Vorzeichen hat Es-Dur?", ["3", "drei"], "Es-Dur hat b, es, as. Im Quintenzirkel liegen davor F-Dur (1 b) und B-Dur (2 b).",
      "Zähle abwärts: C, F, B, Es.")
short("Nenne die zwei Kreuzvorzeichen von D-Dur in der richtigen Reihenfolge (zuerst fis).", ["fis cis", "fis, cis", "fis-cis", "fis und cis", "fis, cis", "fiscis"],
      "Die Reihenfolge der Kreuze lautet: fis, cis, gis, dis, ais, eis, his. Die Kreuze kommen immer in dieser Reihenfolge dazu.",
      "Das erste Kreuz ist immer fis.")
mc("Wie lautet die Reihenfolge der Kreuzvorzeichen?", ["fis – cis – gis – dis – ais – eis – his", "b – es – as – des – ges – ces – fes",
   "c – d – e – f – g – a – h", "fis – gis – ais – his – cis – dis – eis"], 0,
   "Die Kreuze folgen im Quintabstand aufwärts (fis → cis → gis …).")
mc("Wie lautet die Reihenfolge der b-Vorzeichen?", ["b – es – as – des – ges – ces – fes", "fis – cis – gis – dis – ais – eis – his",
   "b – as – es – des – ges – fes – ces", "es – b – as – des – ces – ges – fes"], 0,
   "Die b folgen im Quintabstand abwärts.")
tf("Die Kreuzvorzeichen kommen immer in der Reihenfolge fis, cis, gis, dis, ais, eis, his dazu.", True,
   "Die Reihenfolge ist fest. Man kann sie sich als Quintenfolge ab fis merken.")
mc("Wie findet man bei Kreuzvorzeichen die Dur-Tonart?", ["Der Ton einen Halbton über dem letzten Kreuz ist der Grundton.",
   "Der Ton einen Halbton unter dem letzten Kreuz ist der Grundton.", "Das erste Kreuz nennt den Grundton.",
   "Die Anzahl der Kreuze ergibt den Grundton in Buchstaben."], 0,
   "Beispiel: Vorzeichen fis, cis. Letztes Kreuz cis, ein Halbton höher ist d, also D-Dur.")
keyq("Welche Dur-Tonart hat die Vorzeichen fis, cis, gis, dis (letztes Kreuz dis)?", "e", "Dur",
     "Das letzte Kreuz ist dis. Ein Halbton darüber liegt e. Es ist E-Dur mit 4 Kreuzen.", "Gehe vom letzten Kreuz einen Halbton aufwärts.")
mc("Wie findet man bei b-Vorzeichen die Dur-Tonart (außer bei einem b)?", ["Das vorletzte b nennt die Tonart.", "Das letzte b nennt die Tonart.",
   "Der Halbton über dem ersten b nennt die Tonart.", "Man zählt die b als Buchstaben ab c."], 0,
   "Beispiel: b, es, as. Das vorletzte b ist es, also Es-Dur. Bei nur einem b ist es F-Dur (Sonderfall).")
keyq("Welche Dur-Tonart hat die Vorzeichen b, es, as, des (vorletztes b: as)?", "as", "Dur",
     "Das vorletzte b ist as. Es ist As-Dur mit 4 b.", "Das vorletzte b nennt die Tonart.")
keyq("Welche Dur-Tonart hat ein einziges b als Vorzeichen?", "f", "Dur", "Mit einem b ist es F-Dur. Hier hilft der Quintenzirkel: eine Quinte unter C.")
keyq("Welche Dur-Tonart hat keine Vorzeichen?", "c", "Dur", "C-Dur steht oben im Quintenzirkel und hat nur Stammtöne.")
match("Ordne die parallelen Tonarten zu (Dur – Moll mit gleichen Vorzeichen).", [["C-Dur", "a-Moll"], ["G-Dur", "e-Moll"], ["D-Dur", "h-Moll"],
      ["F-Dur", "d-Moll"], ["B-Dur", "g-Moll"]], "Die Moll-Parallele liegt eine kleine Terz unter dem Dur-Grundton.")
keyq("Wie heißt die Moll-Parallele zu G-Dur?", "e", "Moll", "G-Dur und e-Moll haben beide ein Kreuz (fis). Der Grundton e liegt eine kleine Terz unter g.",
     "Eine kleine Terz abwärts von g.")
keyq("Wie heißt die Moll-Parallele zu F-Dur?", "d", "Moll", "F-Dur und d-Moll haben beide ein b. Der Grundton d liegt eine kleine Terz unter f.")
short("Wie heißt die Dur-Parallele zu a-Moll?", ["C-Dur", "C Dur", "CDur", "C"], "a-Moll und C-Dur haben keine Vorzeichen. Der Dur-Grundton liegt eine kleine Terz über dem Moll-Grundton.",
      strict=True)
short("Wie heißt die Dur-Parallele zu h-Moll?", ["D-Dur", "D Dur", "DDur", "D"], "h-Moll und D-Dur haben beide zwei Kreuze (fis, cis). d liegt eine kleine Terz über h.",
      strict=True)
tf("Parallele Tonarten haben die gleichen Vorzeichen.", True, "Dur und Moll mit gleichen Vorzeichen heißen Paralleltonarten, z. B. C-Dur und a-Moll.")
mc("Welche Tonarten sind die nächstverwandten zu C-Dur?", ["G-Dur und F-Dur (Dominante und Subdominante) sowie a-Moll", "Fis-Dur und Ges-Dur",
   "H-Dur und Des-Dur", "E-Dur und As-Dur"], 0, "Im Quintenzirkel liegen G-Dur und F-Dur direkt neben C-Dur und unterscheiden sich nur um ein Vorzeichen.")
mc("Welche Funktion hat G-Dur in der Tonart C-Dur?", ["Dominante (Quinte über dem Grundton)", "Subdominante", "Tonika", "Leittonakkord"], 0,
   "Die Dominante steht im Quintenzirkel eine Station im Uhrzeigersinn neben der Tonika.")
mc("Welche Funktion hat F-Dur in der Tonart C-Dur?", ["Subdominante (Quinte unter dem Grundton)", "Dominante", "Tonika", "Mediante"], 0,
   "Die Subdominante liegt im Quintenzirkel eine Station gegen den Uhrzeigersinn neben der Tonika.")
tf("Die Akkorde der einfachen Kadenz C-Dur, F-Dur und G-Dur liegen im Quintenzirkel nebeneinander.", True,
   "F – C – G stehen direkt hintereinander. Das erklärt, warum diese drei Akkorde so gut zusammenpassen.")
mc("Welche drei Dur-Akkorde bilden die einfache Kadenz in D-Dur?", ["D-Dur, G-Dur, A-Dur", "D-Dur, E-Dur, H-Dur", "D-Dur, F-Dur, C-Dur", "D-Dur, A-Dur, Fis-Dur"], 0,
   "Tonika D, Subdominante G (Quarte über d), Dominante A (Quinte über d). Im Quintenzirkel stehen G – D – A nebeneinander.")
mc("Welche drei Dur-Akkorde bilden die einfache Kadenz in B-Dur?", ["B-Dur, Es-Dur, F-Dur", "B-Dur, C-Dur, D-Dur", "B-Dur, G-Dur, A-Dur", "B-Dur, F-Dur, H-Dur"], 0,
   "Tonika B, Subdominante Es (Quarte über b), Dominante F (Quinte über b).")
keyq("Wie heißt die Dominante in G-Dur (Dur-Dreiklang auf der Quinte)?", "d", "Dur", "Die Quinte über g ist d. In G-Dur ist D-Dur die Dominante.",
     "Zähle von g fünf Stammtöne aufwärts.")
keyq("Wie heißt die Subdominante in G-Dur?", "c", "Dur", "Die Quarte über g ist c. In G-Dur ist C-Dur die Subdominante.", "Zähle von g vier Stammtöne aufwärts.")
mc("Welche Stufen haben die Akkorde T – S – D – T in C-Dur?", ["C – F – G – C", "C – G – F – C", "C – D – E – C", "C – A – G – C"], 0,
   "T = C-Dur, S = F-Dur, D = G-Dur. Die Kadenz endet wieder auf der Tonika.")
mc("Was sind enharmonisch verwechselte Tonarten?", ["Tonarten, die gleich klingen, aber unterschiedlich notiert werden, z. B. Fis-Dur und Ges-Dur",
   "Tonarten mit gleichen Vorzeichen", "Tonarten, die immer Moll sind", "Tonarten ohne Grundton"], 0,
   "Am Klavier sind fis und ges dieselbe Taste. Fis-Dur hat 6 Kreuze, Ges-Dur 6 b. Dort schließt sich der Quintenzirkel.")
tf("Fis-Dur und Ges-Dur klingen am Klavier gleich.", True, "Sie liegen auf derselben Taste und heißen enharmonisch verwechselt.")
mc("Wie viele Vorzeichen hat Fis-Dur?", ["6 Kreuze", "4 Kreuze", "7 Kreuze", "6 b"], 0, "Alle Töne der Tonleiter bis auf h sind erhöht. Der Quintenzirkel hat unten die Stelle, an der Kreuze und b sich treffen.")
mc("Wie viele Dur-Tonarten gibt es im Quintenzirkel (ohne enharmonische Dopplungen)?", ["12", "7", "15", "24"], 0,
   "Zwölf Halbtöne ergeben zwölf Dur- und zwölf Moll-Tonarten. Der Kreis schließt sich nach zwölf Quinten.")
free("Erkläre in drei bis vier Sätzen, wie man mit dem Quintenzirkel die Vorzeichen von A-Dur und Es-Dur bestimmt und warum a-Moll zu C-Dur gehört.",
     "Man startet oben bei C-Dur ohne Vorzeichen. Geht man im Uhrzeigersinn, kommen pro Quinte Kreuze dazu: G, D, A, also hat A-Dur drei Kreuze "
     "(fis, cis, gis). Gegen den Uhrzeigersinn kommen b dazu: F, B, Es, also hat Es-Dur drei b (b, es, as). a-Moll gehört zu C-Dur, weil beide "
     "dieselben Vorzeichen (keine) haben. Der Moll-Grundton a liegt eine kleine Terz unter c.",
     ["A-Dur 3 Kreuze und Es-Dur 3 b", "Vorgehen mit dem Quintenzirkel erklärt", "a-Moll als Parallele von C-Dur erklärt"])
# <<< t1

# >>> t2
# ================================================================== Solokonzert und Romantik (9/10)
TOPICS.append({"id": "solokonzert", "name": "Solokonzert und Musik der Romantik", "grade": "9/10"})
topic("solokonzert")
mc("Was ist ein Solokonzert?", ["ein Werk, in dem ein Soloinstrument einem Orchester gegenübersteht", "ein Konzert nur für Gesang ohne Begleitung",
   "ein Konzert, bei dem alle Musiker gleichzeitig solo spielen", "ein Stück für ein einziges Instrument allein"], 0,
   "Der Solist oder die Solistin spielt im Wechsel und im Zusammenspiel mit dem Orchester. Beispiele sind Klavier-, Violin- und Cellokonzerte.")
mc("Aus wie vielen Sätzen besteht ein Solokonzert meistens?", ["drei", "zwei", "sechs", "ein einziger Satz"], 0,
   "Üblich ist die Folge schnell – langsam – schnell.")
order("Ordne die Sätze eines typischen Solokonzerts nach dem Tempo.", ["1. Satz: schnell", "2. Satz: langsam", "3. Satz: schnell (oft Rondo)"],
      "Der Kontrast der Sätze ist ein Grundprinzip.")
tf("Beim Solokonzert spielen Solist und Orchester abwechselnd und manchmal gleichzeitig.", True,
   "Mal ist der Solist im Vordergrund, mal begleitet das Orchester, mal antworten beide einander wie in einem Dialog.")
mc("Wie nennt man den Abschnitt, in dem der Solist ohne Orchester virtuos allein spielt?", ["Kadenz", "Coda", "Reprise", "Ouvertüre"], 0,
   "Früher improvisierten die Solisten die Kadenz. Später schrieben die Komponisten sie oft selbst auf.")
short("Wie heißt der Solistenteil ohne Orchester, der das Können des Solisten zeigt?", ["Kadenz", "Solokadenz", "Cadenza"],
      "Kadenz kommt von italienisch cadenza. Hier ist nicht die Akkordfolge T – S – D – T gemeint.")
mc("Welche beiden Bedeutungen hat das Wort „Kadenz“ in der Musik?", ["Akkordfolge T – S – D – T und virtuoser Solistenabschnitt", "Taktart und Tonart",
   "Lautstärke und Tempo", "Instrument und Stimme"], 0, "Welche Bedeutung gemeint ist, ergibt sich aus dem Zusammenhang.")
mc("Welcher Zeitraum wird als Romantik in der Musik bezeichnet?", ["etwa 1820 bis 1900", "etwa 1600 bis 1750", "etwa 1750 bis 1780", "etwa 1950 bis 2000"], 0,
   "Die Romantik folgt auf die Wiener Klassik und reicht bis ins späte 19. Jahrhundert.")
multi("Welche Merkmale gelten als typisch für die Musik der Romantik?", ["Ausdruck von Gefühlen und Sehnsucht", "Interesse an Natur, Märchen und Sagen",
      "größeres Orchester und große Dynamik", "ausschließlich Generalbass mit Cembalo", "ausschließlich elektronische Klänge"], [0, 1, 2],
      "Der Generalbass gehört zum Barock, elektronische Klänge zum 20. Jahrhundert.")
mc("Was bedeutet „Virtuose“?", ["ein Musiker mit außergewöhnlicher technischer Meisterschaft", "ein Komponist ohne Ausbildung",
   "ein Dirigent mit Taktstock", "ein Anfänger"], 0, "Der Begriff kommt vom italienischen virtù = Tugend, Tüchtigkeit.")
mc("Welcher Geiger galt im 19. Jahrhundert als der Inbegriff des Virtuosen?", ["Niccolò Paganini", "Johann Strauss", "Joseph Haydn", "Georg Friedrich Händel"], 0,
   "Paganini (1782–1840, geboren in Genua) beeindruckte mit seinen schwierigen Läufen, Flageoletts und Doppelgriffen.")
mc("Welcher Pianist und Komponist prägte als Virtuose das 19. Jahrhundert und lebte auch lange in Weimar?", ["Franz Liszt", "Joseph Haydn", "Claudio Monteverdi", "Johann Pachelbel"], 0,
   "Liszt (1811–1886) gab begeisterte Klavierabende und war später Hofkapellmeister in Weimar.")
match("Ordne die Virtuosen ihrem Instrument zu.", [["Niccolò Paganini", "Violine"], ["Franz Liszt", "Klavier"],
      ["Pablo Casals", "Violoncello"], ["Maurice André", "Trompete"]], "Im 19. Jahrhundert wurden Solisten zu gefeierten Stars.")
tf("Clara Schumann war eine der berühmtesten Pianistinnen des 19. Jahrhunderts und auch Komponistin.", True,
   "Sie lebte von 1819 bis 1896 und war mit dem Komponisten Robert Schumann verheiratet.")
mc("Warum entstanden in der Romantik besonders viele Virtuosenkonzerte?", ["Das Konzert wurde öffentlich und bürgerlich; das Publikum bewunderte Solisten.",
   "Es gab keine Orchester mehr.", "Alle Instrumente wurden verboten.", "Musik durfte nur noch in Kirchen erklingen."], 0,
   "Konzertsäle wie das Gewandhaus Leipzig entstanden, und das Bürgertum füllte sie. Stars wie Paganini und Liszt lockten viele Zuhörer.")
mc("Welches Violinkonzert ist eines der bekanntesten der Romantik?", ["Mendelssohns Violinkonzert in e-Moll", "Haydns Paukenschlag-Sinfonie",
   "Bachs Brandenburgisches Konzert Nr. 3", "Vivaldis „Frühling“"], 0, "Das Konzert entstand 1844 für den Geiger Ferdinand David.")
mc("In welcher Stadt wurde Felix Mendelssohn Bartholdy geboren?", ["Hamburg", "Wien", "Leipzig", "Dresden"], 0,
   "Mendelssohn lebte von 1809 bis 1847 und wirkte viele Jahre als Gewandhauskapellmeister in Leipzig.")
mc("Welche Besonderheit hat der Beginn von Mendelssohns Violinkonzert?", ["Die Solovioline setzt sofort ein, ohne lange Orchestereinleitung.",
   "Das Orchester spielt zehn Minuten allein.", "Ein Chor singt den Anfang.", "Zuerst spielt nur die Pauke."], 0,
   "In der Klassik begann das Orchester meist allein. Mendelssohn überrascht, indem die Violine ihr Hauptthema direkt anstimmt.")
tf("In Mendelssohns Violinkonzert gehen die drei Sätze fast ohne Pause ineinander über.", True,
   "Das war neu: Die Zuhörer sollten zwischen den Sätzen nicht klatschen, das Werk wirkt wie aus einem Guss.")
mc("Welches Violinkonzert der Romantik schrieb Johannes Brahms?", ["das Violinkonzert in D-Dur", "das Violinkonzert in e-Moll", "das Cellokonzert in h-Moll", "das Klavierkonzert in a-Moll"], 0,
   "Brahms schrieb es 1878 für den Geiger Joseph Joachim. Mendelssohns Konzert steht dagegen in e-Moll.")
mc("Welches Klavierkonzert in a-Moll ist besonders bekannt?", ["das von Edvard Grieg", "das von Joseph Haydn", "das von Antonio Vivaldi", "das von Claudio Monteverdi"], 0,
   "Das Klavierkonzert von Grieg (1868) beginnt mit einem dramatischen Paukenwirbel und einer abwärts laufenden Klavierkaskade. Auch Robert Schumann schrieb ein Klavierkonzert in a-Moll.")
mc("Aus welchem Land stammte Edvard Grieg?", ["Norwegen", "Spanien", "Italien", "Frankreich"], 0, "Grieg verwendete in seiner Musik oft norwegische Volksmusik.")
mc("Welches Instrument spielte der Solist in Dvořáks berühmtem Konzert in h-Moll?", ["Violoncello", "Violine", "Trompete", "Harfe"], 0,
   "Das Cellokonzert von Antonín Dvořák (1895) gehört zu den wichtigsten Cellokonzerten überhaupt.")
mc("Welcher russische Komponist schrieb das berühmte Klavierkonzert Nr. 1 in b-Moll?", ["Pjotr Iljitsch Tschaikowsky", "Edvard Grieg", "Antonín Dvořák", "Giuseppe Verdi"], 0,
   "Es beginnt mit einem kraftvollen Hornmotiv und mächtigen Klavierakkorden.")
match("Ordne die Komponisten der Romantik ihrem Herkunftsland zu.", [["Edvard Grieg", "Norwegen"], ["Antonín Dvořák", "Böhmen (heute Tschechien)"],
      ["Pjotr Tschaikowsky", "Russland"], ["Frédéric Chopin", "Polen"]], "Viele Romantiker verwendeten Volksmusik ihrer Heimat.")
mc("Was bedeutet „Nationalromantik“?", ["Komponisten verarbeiten Volksmusik und Sagen ihrer Heimat.", "Musik darf nur in einem Land gespielt werden.",
   "Musik wird für Staatsakte komponiert.", "Alle Komponisten schreiben in derselben Sprache."], 0,
   "Beispiele sind Grieg (Norwegen), Dvořák (Böhmen) und Smetana. Das Werk „Die Moldau“ gehört zu Smetanas Zyklus „Mein Vaterland“.")
mc("Was ist Programmmusik?", ["Instrumentalmusik, die eine Geschichte, ein Bild oder eine Stimmung schildern soll", "Musik für das Programmheft",
   "Musik ohne jeden Bezug zur Außenwelt", "Musik, die ein Computer erzeugt"], 0,
   "Die „Symphonie fantastique“ von Berlioz oder Smetanas „Moldau“ erzählen Geschichten ohne Worte.")
mc("Wie nennt man Musik ohne außermusikalisches Programm, die nur für sich selbst steht?", ["absolute Musik", "Programmmusik", "Filmmusik", "Gebrauchsmusik"], 0,
   "Beispiel: Eine Klaviersonate oder ein Streichquartett ohne Titel oder Handlung.")
tf("Das Klavier wurde in der Romantik größer und lauter, sodass es mit dem Orchester mithalten konnte.", True,
   "Gusseiserne Rahmen und kräftigere Saiten ermöglichten einen größeren Klang. Das passte zu den virtuosen Klavierkonzerten.")
mc("Welche Instrumentengruppe wurde im romantischen Orchester gegenüber der Klassik stark erweitert?", ["Blechbläser und Schlagwerk", "Zupfinstrumente wie die Laute", "Cembalo und Gamben", "Blockflöten"], 0,
   "Posaunen, Tuba, Harfe und viel Schlagwerk kamen dazu. Dadurch wurde der Klang gewaltiger.")
mc("Welche Aussage über die Dynamik der Romantik trifft zu?", ["Der Unterschied zwischen sehr leise und sehr laut wurde größer.",
   "Es wurde immer gleich laut gespielt.", "Dynamik war verboten.", "Es gab nur Terrassendynamik."], 0,
   "Romantiker nutzen von pianissimo bis fortissimo (und darüber hinaus) alle Möglichkeiten, um Gefühle auszudrücken.")
mc("Was bedeutet „Tempo rubato“?", ["das Tempo wird frei und ausdrucksvoll leicht verschoben", "streng gleichbleibendes Tempo",
   "sehr schnelles Tempo", "Musik ohne Taktstrich"], 0, "Rubato kommt von italienisch rubare = rauben: Zeit wird „geraubt“ und zurückgegeben.")
match("Ordne Begriffe zum Spiel des Solisten zu.", [["Doppelgriff", "zwei Saiten gleichzeitig streichen"], ["Flageolett", "hoher, flötenartiger Ton durch leichte Fingerberührung"],
      ["Pizzicato", "Saiten mit den Fingern zupfen"], ["Legato", "Töne gebunden spielen"]], "Viele dieser Techniken zeigen das virtuose Können.")
mc("Was bedeutet cantabile?", ["sangbar, gesanglich", "sehr schnell", "stoßend und kurz", "lautlos"], 0,
   "Langsame Sätze der Romantik haben oft eine gesangliche Melodie des Solisten.")
mc("Wie ist ein Solokonzertsatz im Dialog aufgebaut, wenn Orchester und Solist abwechselnd dasselbe Thema spielen?", ["Das Thema wandert zwischen den Partnern hin und her (Frage und Antwort).",
   "Sie spielen immer völlig unabhängig.", "Das Orchester schweigt immer.", "Der Solist schweigt immer."], 0,
   "Solist und Orchester führen einen musikalischen Dialog.")
order("Ordne die Schritte, um ein Solokonzert hörend zu erschließen.", ["Besetzung und Soloinstrument feststellen", "Wechsel von Tutti und Solo beobachten",
      "Parameter wie Tempo und Dynamik beschreiben", "Wirkung und Charakter deuten", "Einordnung in die Epoche"],
      "Vom Hören über das Beschreiben bis zum Deuten und Einordnen.")
tf("Man kann den Verlauf eines Solokonzerts mit einer grafischen Notation darstellen, z. B. mit Linien für Solist und Orchester.", True,
   "Dabei werden z. B. Tonhöhe als Höhe, Lautstärke als Dicke und Wechsel von Solo und Tutti als Farbwechsel gezeichnet.")
mc("Was zeigt eine grafische Notation beim Hören eines Solokonzerts typischerweise?", ["Tonhöhenverlauf, Lautstärke und Einsätze von Solist und Orchester",
   "die genaue Tonart", "den Namen aller Musiker", "den Preis der Eintrittskarte"], 0,
   "Sie hilft, den Aufbau zu verstehen, auch ohne klassische Noten.")
mc("Was bezeichnet „Tutti“ im Solokonzert?", ["den Abschnitt, in dem das ganze Orchester spielt", "ein Solo der Pauke", "die Stille vor dem Einsatz", "den Applaus"], 0,
   "Tutti heißt italienisch „alle“. Das Gegenstück ist das Solo.")
short("Wie nennt man den Musiker, der das Orchester leitet und nicht selbst ein Instrument im Orchester spielt?", ["Dirigent", "Dirigentin", "Dirigent/in"],
      "Beim Solokonzert muss der Dirigent Solist und Orchester gut zusammenführen.")
mc("Wer war Joseph Joachim?", ["ein berühmter Geiger der Romantik, mit dem Brahms und Mendelssohn zusammenarbeiteten", "ein Barockkomponist", "ein Opernsänger der Klassik",
   "ein Rockmusiker"], 0, "Joachim (1831–1907) war ein führender Geiger. Für ihn schrieb Brahms sein Violinkonzert.")
tf("Niccolò Paganini wurde zu Lebzeiten wegen seines spektakulären Spiels von manchen Zuhörern sogar für einen Teufelsbündler gehalten.", True,
   "Sein Spiel wirkte so unglaublich, dass man ihm übernatürliche Hilfe nachsagte. Er war ein Meister der Selbstinszenierung.")
mc("Welche Aufgabe hatten Soloauftritte in der Romantik auch für die Komponisten?", ["Sie zeigten die eigene Meisterschaft; viele Komponisten waren zugleich Virtuosen.",
   "Komponisten durften nicht auftreten.", "Sie spielten nur im Orchester.", "Sie arbeiteten nur im Verborgenen."], 0,
   "Liszt, Paganini und Chopin waren zugleich Komponisten und Interpreten.")
mc("Was ist eine Etüde?", ["ein Übungsstück, das eine bestimmte Technik trainiert", "eine Oper", "ein Kirchenlied", "ein Tanz im 3/4-Takt"], 0,
   "Romantische Komponisten wie Chopin und Liszt machten daraus Konzertstücke mit hohem künstlerischem Wert.")
cloze("Das Zusammenspiel von Solist und ___ ist das zentrale Merkmal des ___.", [["Orchester"], ["Solokonzerts", "Solokonzert", "Konzerts"]],
      "Soloinstrument und Orchester stehen sich gegenüber.")
cloze("Das Konzert hat meist ___ Sätze, die schnell, ___ und schnell sind.", [["drei", "3"], ["langsam"]], "Schnell – langsam – schnell ist die klassische Satzfolge.")
mc("Welche Epoche kam vor der Romantik?", ["die Wiener Klassik", "der Barock", "die Moderne", "die Renaissance"], 0, "Reihenfolge: Barock, Klassik, Romantik, Moderne.")
order("Ordne die Epochen zeitlich.", ["Barock", "Wiener Klassik", "Romantik", "Moderne"], "Die Epochen folgen aufeinander, überschneiden sich aber an den Rändern.")
free("Beschreibe in drei bis vier Sätzen, was ein Solokonzert ausmacht. Nenne mindestens zwei Merkmale und ein bekanntes Beispiel aus der Romantik.",
     "Ein Solokonzert stellt ein Soloinstrument einem Orchester gegenüber. Meist hat es drei Sätze (schnell – langsam – schnell). "
     "Solist und Orchester wechseln sich ab oder antworten einander, und in der Kadenz zeigt der Solist sein Können allein. "
     "Ein bekanntes Beispiel ist das Violinkonzert in e-Moll von Felix Mendelssohn Bartholdy.",
     ["mindestens zwei richtige Merkmale", "ein richtiges Beispiel aus der Romantik"])
# <<< t2
# >>> t3
# ================================================================== Volkslied und Kunstlied (9/10)
TOPICS.append({"id": "lied_kunstlied", "name": "Volkslied und Kunstlied", "grade": "9/10"})
topic("lied_kunstlied")
mc("Was kennzeichnet ein Volkslied?", ["Der Urheber ist oft unbekannt, es wurde mündlich weitergegeben und ist leicht singbar.",
   "Es ist immer von einem berühmten Komponisten für Klavier geschrieben.", "Es kann nur von Profis gesungen werden.", "Es hat immer ein Orchester als Begleitung."], 0,
   "Volkslieder wurden über Generationen weitergegeben und dabei oft leicht verändert.")
mc("Was kennzeichnet ein Kunstlied?", ["Komponist und Dichter sind bekannt, die Klavierbegleitung ist selbstständig gestaltet.", "Es ist immer anonym.",
   "Es wird nur im Chor gesungen.", "Es hat keine Begleitung."], 0, "Das Kunstlied wird für den Konzertsaal geschrieben und bewusst vom Komponisten gestaltet.")
match("Ordne jedem Liedtyp ein passendes Beispiel zu.", [["Volkslied, anonym überliefert", "Hänschen klein"], ["durchkomponiertes Kunstlied", "Der Erlkönig"],
      ["Liederzyklus", "Winterreise"], ["Kunstlied im Volkston", "Heidenröslein"]],
      "Typische Merkmale helfen beim Einordnen. Es gibt auch Mischformen.")
tf("Ein Volkslied hat meist einen kleinen Tonumfang und eine einfache Melodie.", True, "Das erleichtert das Singen und Weitergeben. Oft reicht der Umfang nur bis zu einer Oktave.")
tf("Ein Kunstlied hat immer genauso viele Strophen wie ein Volkslied und gleiche Begleitung in jeder Strophe.", False,
   "Im Kunstlied kann sich die Begleitung ständig verändern, um den Text auszudeuten (durchkomponiert).")
mc("Wie nennt man ein Lied, bei dem jede Strophe dieselbe Melodie hat?", ["Strophenlied", "durchkomponiertes Lied", "Liedzyklus", "Rezitativ"], 0,
   "Beim Strophenlied wiederholt sich die Musik für jede Strophe, nur der Text ändert sich.")
mc("Wie nennt man ein Lied, dessen Musik sich dem Textverlauf anpasst und nicht wiederholt?", ["durchkomponiertes Lied", "Strophenlied", "Kanon", "Rondo"], 0,
   "Hier folgt die Musik der Handlung des Gedichts. Bekanntes Beispiel ist „Der Erlkönig“.")
short("Wie nennt man mehrere zusammengehörige Lieder, die eine Geschichte erzählen oder ein Thema behandeln (z. B. „Die schöne Müllerin“)?", ["Liederzyklus", "Liedzyklus", "Zyklus"],
      "In einem Zyklus bauen die Lieder aufeinander auf. Schubert und Schumann haben berühmte Zyklen geschrieben.")
mc("Wer gilt als der wichtigste Komponist des deutschen Kunstlieds?", ["Franz Schubert", "Antonio Vivaldi", "Georg Friedrich Händel", "Claudio Monteverdi"], 0,
   "Schubert (1797–1828, Wien) schrieb über 600 Lieder.")
mc("In welcher Stadt lebte und starb Franz Schubert?", ["Wien", "Leipzig", "Weimar", "Salzburg"], 0, "Schubert wurde in Wien geboren und starb dort mit nur 31 Jahren.")
tf("Franz Schubert starb mit nur 31 Jahren.", True, "Er lebte von 1797 bis 1828 und hinterließ trotzdem ein riesiges Werk.")
mc("Von wem stammt der Text von Schuberts „Erlkönig“?", ["Johann Wolfgang von Goethe", "Friedrich Schiller", "Heinrich Heine", "Wilhelm Müller"], 0,
   "Goethe schrieb das Gedicht 1782 in Weimar. Schubert vertonte es mit 18 Jahren.")
match("Ordne die Lieder ihrem Dichter zu.", [["Erlkönig (Schubert)", "Johann Wolfgang von Goethe"], ["Die schöne Müllerin (Schubert)", "Wilhelm Müller"],
      ["Dichterliebe (Schumann)", "Heinrich Heine"], ["Der Mond ist aufgegangen", "Matthias Claudius"]], "Auch Dichter spielen im Kunstlied eine wichtige Rolle.")
mc("Welche Figuren treten in Schuberts „Erlkönig“ auf?", ["Erzähler, Vater, Kind und Erlkönig", "nur ein Erzähler", "Königin der Nacht und Papageno", "Tamino und Pamina"], 0,
   "Ein einziger Sänger gestaltet alle vier Rollen und verändert dazu Stimmfarbe und Lage.")
mc("Wie unterscheidet der Sänger im „Erlkönig“ die Figuren musikalisch?", ["durch Tonhöhe, Lautstärke und Ausdruck", "durch Verkleidung", "durch einen Chor", "durch Kostüme"], 0,
   "Das Kind singt hoch und angstvoll, der Vater tief und beruhigend, der Erlkönig lockend und leise.")
mc("Was stellt die schnelle Begleitung der rechten Hand im „Erlkönig“ dar?", ["den Galopp des Pferdes", "das Rauschen des Meeres", "eine Kirchenglocke", "Vogelgezwitscher"], 0,
   "Ständig wiederholte Oktaven in Triolen (jeweils drei Töne) erzeugen den jagenden, unheimlichen Rhythmus.")
mc("Was passiert in der Musik am Ende des „Erlkönig“?", ["Das Klavier hört auf, der Sänger spricht fast, und das Kind ist tot.", "Das Lied wird immer schneller.",
   "Ein Chor setzt ein.", "Es endet fröhlich in Dur."], 0, "Die letzten Worte „… das Kind war tot“ sind im Rezitativ gesetzt: ohne Galopp, wie nüchtern berichtet.")
tf("Im „Erlkönig“ ruft das Kind den Vater mehrmals, und seine Stimme wird dabei höher und eindringlicher.", True,
   "Dadurch steigt die Spannung. Das Kind hat Angst, während der Vater die Gefahr nicht erkennt.")
mc("Welche Besonderheit zeigt Schuberts „Heidenröslein“ (Text von Goethe)?", ["Es ist ein einfaches Strophenlied im Volkston.", "Es ist ein durchkomponiertes Opernstück.",
   "Es hat keinen Text.", "Es ist für Orchester allein."], 0, "Es klingt wie ein Volkslied, ist aber ein Kunstlied. Man nennt das „Lied im Volkston“.")
mc("Wie nennt man ein Kunstlied, das bewusst schlicht wie ein Volkslied klingt?", ["Lied im Volkston", "Oper", "Etüde", "Passion"], 0,
   "Beispiele: „Heidenröslein“, „Der Mond ist aufgegangen“ und die „Loreley“ von Friedrich Silcher.")
mc("Was ist ein Liederzyklus wie Schuberts „Winterreise“?", ["eine Folge von 24 Liedern über einen Wanderer in einer winterlichen Landschaft",
   "eine Oper in drei Akten", "ein Stück für Orchester", "eine Fuge für Klavier"], 0, "Text von Wilhelm Müller, Musik von Schubert (1827). Es geht um Einsamkeit und Sehnsucht.")
mc("Aus welcher Epoche stammt das Kunstlied von Schubert und Schumann?", ["Romantik", "Barock", "Renaissance", "Moderne"], 0, "Das Klavierlied blühte in der Romantik besonders auf.")
mc("Wer begleitet im Kunstlied üblicherweise den Sänger?", ["ein Klavier", "ein Sinfonieorchester", "eine Rockband", "kein Instrument, immer a cappella"], 0,
   "Das Klavier wird zu einem gleichwertigen Partner und deutet den Text aus.")
mc("Welche Berufsbezeichnung hat die Pianistin oder der Pianist, der in einem Liederabend den Sänger begleitet?", ["Liedbegleiter(in)", "Korrepetitor im Chor", "Dirigent", "Intendant"], 0,
   "Man sagt auch Klavierbegleiter. Die Rolle ist künstlerisch gleichberechtigt.")
mc("Wer sammelte im 19. Jahrhundert deutsche Volkslieder in der Sammlung „Des Knaben Wunderhorn“?", ["Achim von Arnim und Clemens Brentano", "Johann Sebastian Bach", "Franz Liszt", "Georg Friedrich Händel"], 0,
   "Die Sammlung erschien 1805 bis 1808 und prägte das Bild des „Volkslieds“ in der Romantik.")
mc("Wer prägte das Wort „Volkslied“ im 18. Jahrhundert?", ["Johann Gottfried Herder", "Joseph Haydn", "Robert Schumann", "Richard Wagner"], 0,
   "Herder sammelte Volkslieder verschiedener Länder und machte den Begriff bekannt. Er lebte ab 1776 in Weimar.")
mc("Welche Themen kommen in Volksliedern oft vor?", ["Liebe, Natur, Arbeit, Abschied und Alltag", "nur Technik und Raumfahrt", "nur Börsenkurse", "nur Rechtsvorschriften"], 0,
   "Das Leben der Menschen spiegelt sich in den Liedern.")
mc("Welches bekannte Lied hat den Text von Matthias Claudius?", ["„Der Mond ist aufgegangen“", "„Die Gedanken sind frei“", "„Hänschen klein“", "„Alle meine Entchen“"], 0,
   "Claudius schrieb das Abendlied 1779. Die bekannte Melodie stammt von Johann Abraham Peter Schulz (1790).")
tf("Die Melodie von „Der Mond ist aufgegangen“ stammt von Matthias Claudius.", False,
   "Claudius schrieb den Text, die gebräuchliche Melodie komponierte J. A. P. Schulz. Das Lied wirkt trotzdem wie ein Volkslied.")
mc("Welches Lied zählt zu den bekanntesten deutschen Volksliedern über Freiheit?", ["„Die Gedanken sind frei“", "„Der Erlkönig“", "„Dichterliebe“", "„Winterreise“"], 0,
   "Das Lied ist seit etwa 1800 bekannt und wurde in Freiheitsbewegungen gesungen. Es ist ein Volkslied, kein Kunstlied.")
tf("Beim Volkslied gibt es oft mehrere Fassungen, weil es mündlich überliefert wurde.", True, "Beim Weitersingen ändern sich Wörter und Melodien leicht.")
mc("Wie lang ist der Tonumfang eines typischen Volkslieds?", ["etwa eine Oktave oder weniger", "über drei Oktaven", "genau zwei Töne", "unbegrenzt"], 0,
   "Das macht das Mitsingen für alle leicht möglich.")
mc("Welches Merkmal passt zum Kunstlied?", ["Das Klavier malt Stimmungen und Bilder des Textes.", "Der Text ist immer anonym.", "Es gibt keinen Text.", "Es wird nur im Chor gesungen."], 0,
   "Beispiele: Das Klavier bildet das Spinnrad in „Gretchen am Spinnrad“ nach oder das Plätschern in „Die Forelle“.")
mc("Wovon handelt Schuberts Lied „Gretchen am Spinnrad“?", ["Gretchen sehnt sich nach Faust, während sie am Spinnrad sitzt.", "Ein Jäger geht auf die Jagd.",
   "Ein Fisch schwimmt im Bach.", "Ein Wanderer sucht Gold."], 0, "Die Begleitung bildet das drehende Spinnrad nach. Der Text stammt aus Goethes „Faust“.")
mc("Welcher Komponist schrieb den Liederzyklus „Dichterliebe“?", ["Robert Schumann", "Franz Schubert", "Johannes Brahms", "Joseph Haydn"], 0,
   "Schumann vertonte 1840 Gedichte von Heinrich Heine. 1840 war sein „Liederjahr“.")
tf("Robert Schumann war mit der Pianistin Clara Schumann verheiratet.", True, "Beide waren bedeutende Musiker der Romantik.")
mc("Wie nennt man die Stimmlage, in der „Winterreise“ ursprünglich geschrieben wurde?", ["Tenor (hohe Männerstimme)", "Bass", "Alt", "Kinderstimme"], 0,
   "Die Lieder werden heute auch von anderen Stimmlagen gesungen, meist transponiert.")
mc("Was bedeutet „transponieren“?", ["ein Stück in eine andere Tonhöhe oder Tonart übertragen", "ein Stück schneller spielen", "ein Stück lauter spielen", "ein Stück kürzen"], 0,
   "Man verschiebt alle Töne um dasselbe Intervall. Das hilft, wenn ein Lied für eine Stimme zu hoch oder zu tief liegt.")
order("Ordne die Schritte, um Volkslied und Kunstlied zu vergleichen.", ["beide Lieder hören", "Text und Inhalt erfassen", "Melodie, Begleitung und Form beschreiben",
      "Gemeinsamkeiten und Unterschiede sammeln", "Wirkung und Ausdruck begründen"], "So wird der Vergleich Schritt für Schritt nachvollziehbar.")
match("Ordne die Liedformen zu.", [["Strophenlied", "gleiche Melodie in jeder Strophe"], ["durchkomponiertes Lied", "Musik folgt dem Textverlauf, keine Wiederholung"],
      ["Liederzyklus", "mehrere Lieder, die zusammengehören"], ["Kanon", "dieselbe Melodie zeitversetzt von mehreren Stimmen"]], "Die Form passt zum Inhalt.")
mc("Was verbindet im Lied „Musik und Text“?", ["Die Musik betont, malt oder deutet die Aussage des Textes.", "Beides hat nichts miteinander zu tun.",
   "Der Text darf nie gesungen werden.", "Die Musik ist immer gleich laut."], 0,
   "Beispiele: Aufwärtsbewegung bei „Himmel“, tiefe Töne bei „Nacht“. Man nennt das Tonmalerei.")
short("Wie nennt man es, wenn die Musik Dinge oder Stimmungen aus dem Text nachahmt (z. B. Plätschern des Bachs)?", ["Tonmalerei", "Tonmalerei im Lied"], "Tonmalerei findet man oft im Kunstlied und in der Programmmusik.")
mc("Welches Hilfsmittel nutzt man, um den Text-Musik-Zusammenhang eines Liedes zu notieren?", ["eine Tabelle mit den Spalten Text, Melodie, Begleitung und Wirkung", "ein Kreuzworträtsel",
   "nur den Titel des Liedes", "eine Kalorientabelle"], 0, "Strukturiert zu vergleichen ist hilfreicher als nur den Gesamteindruck zu beschreiben.")
tf("Das Lied „Die Forelle“ von Schubert ist ein Beispiel für ein Kunstlied, das ein Bild aus der Natur in der Klavierbegleitung nachzeichnet.", True,
   "Im Klavier hört man das Plätschern des Bachs.")
cloze("Ein ___ ist anonym und mündlich überliefert, ein ___ stammt von einem bekannten Komponisten.", [["Volkslied"], ["Kunstlied"]],
      "Beide Formen haben ihren Platz: Das eine kommt aus der Überlieferung, das andere aus bewusster Gestaltung.")
cloze("Franz ___ schrieb den „Erlkönig“ nach einem Text von Johann Wolfgang von ___.", [["Schubert"], ["Goethe"]], "Der Erlkönig ist ein durchkomponiertes Lied.")
mc("Welcher Kinderlied-Klassiker ist ein Volkslied und kein Kunstlied?", ["„Hänschen klein“", "„Der Erlkönig“", "„Die Forelle“", "„Gretchen am Spinnrad“"], 0,
   "„Hänschen klein“ wurde mündlich überliefert und hat einen einfachen Aufbau.")
mc("Was ist eine Ballade?", ["ein erzählendes Gedicht mit dramatischer Handlung", "ein Tanz im 3/4-Takt", "ein Teil der Messe", "ein Marsch"], 0,
   "Der „Erlkönig“ ist eine Ballade, die Schubert als durchkomponiertes Lied vertonte.")
tf("Beim Kunstlied hat die Pianistin oder der Pianist nur eine unwichtige Nebenrolle.", False,
   "Im romantischen Lied ist das Klavier gleichwertig und gestaltet Stimmungen und Bilder des Textes mit.")
free("Vergleiche in vier bis fünf Sätzen ein Volkslied (z. B. „Hänschen klein“) mit einem Kunstlied (z. B. „Erlkönig“). Nenne mindestens drei Unterschiede.",
     "Das Volkslied „Hänschen klein“ ist anonym überliefert, hat eine einfache Melodie mit kleinem Umfang und jede Strophe klingt gleich. Man kann es leicht ohne Begleitung singen. "
     "Der „Erlkönig“ ist ein Kunstlied: Franz Schubert hat es nach einem Gedicht von Goethe komponiert. Es ist durchkomponiert, der Tonumfang ist groß, und das Klavier gestaltet mit "
     "schnellen Triolen den Ritt des Pferdes. Ein Sänger übernimmt vier Rollen. Das Volkslied ist eher gesellig, das Kunstlied eher dramatisch und für den Konzertsaal geschrieben.",
     ["mindestens drei richtige Unterschiede", "Beispiele korrekt zugeordnet"])
# <<< t3

# >>> t4
# ================================================================== Musik und Werbung (9/10)
TOPICS.append({"id": "werbung", "name": "Musik und Werbung", "grade": "9/10"})
topic("werbung")
mc("Welche Aufgabe hat Musik in der Werbung vor allem?", ["Sie weckt Aufmerksamkeit und Gefühle und macht ein Produkt einprägsam.", "Sie ersetzt die Produktinformationen vollständig.",
   "Sie darf nur am Ende eines Spots laufen.", "Sie dient ausschließlich der Beleuchtung."], 0,
   "Musik wirkt schnell und emotional und bleibt im Gedächtnis. Deshalb setzt Werbung sie gezielt ein.")
multi("Welche Funktionen kann Musik in einem Werbespot haben?", ["Aufmerksamkeit erregen", "Wiedererkennung der Marke fördern", "Stimmung und Gefühle erzeugen",
      "den Preis berechnen", "die Haltbarkeit des Produkts verlängern"], [0, 1, 2], "Musik beeinflusst Wahrnehmung und Stimmung, aber nicht den Preis oder das Produkt selbst.")
short("Wie nennt man eine kurze, einprägsame Melodie mit oder ohne Text, die für eine Marke wirbt?", ["Jingle", "Werbejingle"], "Jingles sind meist nur wenige Sekunden lang und bleiben als Ohrwurm im Kopf.")
short("Wie nennt man eine sehr kurze Tonfolge, die eine Marke akustisch erkennbar macht, z. B. beim Start eines Spots?", ["Soundlogo", "Sound-Logo", "Klanglogo", "Audiologo", "Audio-Logo", "Sound Logo"],
      "Ein Soundlogo besteht oft nur aus wenigen Tönen. Es funktioniert wie ein Logo, nur zum Hören.")
match("Ordne die Begriffe der Werbung zu.", [["Jingle", "kurze Werbemelodie, oft mit Text"], ["Slogan", "einprägsamer Werbespruch"], ["Soundlogo", "kurze Tonfolge als Erkennungszeichen"],
      ["Spot", "kurzer Werbefilm oder Werbehörfunk"]], "Diese Elemente werden oft kombiniert.")
mc("Was ist ein Ohrwurm?", ["eine Melodie, die man nicht mehr aus dem Kopf bekommt", "ein Instrument im Orchester", "ein Gehörschutz", "ein Tonstudio"], 0,
   "Einfache, wiederholte Melodien mit klarem Rhythmus werden besonders leicht zum Ohrwurm.")
multi("Welche Eigenschaften helfen einer Melodie, zum Ohrwurm zu werden?", ["Wiederholungen", "einfache, leicht singbare Melodie", "prägnanter Rhythmus",
      "sehr große Tonsprünge ohne Ordnung", "ständig wechselnde Taktarten"], [0, 1, 2], "Einfachheit und Wiederholung erleichtern das Merken.")
mc("Warum wiederholt Werbung oft dieselbe Musik?", ["Wiederholung erhöht die Wiedererkennung und das Vertrauen in die Marke.", "Weil es nur ein einziges Lied gibt.",
   "Weil Wiederholungen verboten sind.", "Weil niemand Neues kennt."], 0, "Was man oft hört, findet man oft vertraut und sympathisch. Das nennt man den Wiederholungseffekt.")
mc("Wie wirkt typischerweise schnelle, laute Musik in einem Spot?", ["aktivierend, energisch, dynamisch", "beruhigend und müde machend", "traurig und still", "feierlich und streng"], 0,
   "Tempo und Lautstärke beeinflussen Aktivierung und Stimmung.")
mc("Welche Musik passt am ehesten zu einem Spot für ein Entspannungsbad?", ["langsame, weiche Klänge in ruhiger Dynamik", "schnelle Techno-Beats", "laute Marschmusik", "Heavy Metal"], 0,
   "Ruhige Musik unterstützt das Gefühl von Wohlbefinden.")
match("Ordne den Eindruck der Musik zu.", [["langsames Tempo, weiche Streicher", "ruhig, beruhigend"], ["schnelles Tempo, Schlagzeug, Bass", "energisch, aktiv"],
      ["Moll, tiefe Töne, leise", "ernst, geheimnisvoll"], ["Dur, helle Töne, hüpfender Rhythmus", "fröhlich, leicht"]],
      "Auch wenn die Wirkung auch vom Hörer abhängt, gibt es typische Zuordnungen.")
mc("Wie wirkt Dur im Vergleich zu Moll meist auf Zuhörer?", ["Dur klingt oft heller und freundlicher, Moll oft ernster oder trauriger.", "Dur klingt immer traurig.",
   "Moll klingt immer fröhlich.", "Es gibt keinen Unterschied."], 0, "Die Wirkung ist kulturell geprägt, trotzdem erlebt man den Unterschied häufig so.")
mc("Welche Musik würde eine Luxusmarke für Uhren oder Autos typischerweise in einem Spot einsetzen?", ["elegante, klassische oder ruhige Musik", "laute Kinderlieder", "Marschmusik der Feuerwehr", "Geräusche eines Kühlschranks"], 0,
   "Musik soll zum Image der Marke und zur Zielgruppe passen.")
mc("Was bedeutet „Zielgruppe“ in der Werbung?", ["die Menschen, die man mit der Werbung erreichen möchte", "die Schauspieler im Spot", "der Standort der Fabrik", "der Name des Komponisten"], 0,
   "Musikstil und Sprache werden so gewählt, dass sie die Zielgruppe ansprechen.")
mc("Welche Musik würde ein Getränkehersteller für Jugendliche wahrscheinlich wählen?", ["aktuelle Popmusik oder Hip-Hop", "ein Kirchenchoral", "Barockmusik für Orgel", "eine Militärkapelle"], 0,
   "Der Musikgeschmack der Zielgruppe wird bewusst aufgegriffen. Dadurch fühlen sich die Zuschauer angesprochen.")
tf("Werbefirmen wählen Musik oft so aus, dass sie zum Image der Marke und zur Zielgruppe passt.", True,
   "Deshalb klingt ein Spot für Süßigkeiten anders als einer für eine Bank.")
mc("Wie nennt man Musik, die im Hintergrund läuft und nicht im Vordergrund auffällt?", ["Hintergrundmusik (Underscoring)", "Solokonzert", "Kadenz", "Etüde"], 0,
   "Sie unterstützt Bilder und Text, ohne die Aufmerksamkeit ganz auf sich zu ziehen.")
mc("Was ist eine bekannte Studie zur Wirkung von Musik im Supermarkt?", ["Bei französischer Musik kauften mehr Kunden französischen Wein, bei deutscher Musik deutschen Wein.",
   "Klassische Musik machte alle Waren billiger.", "Laute Musik löschte die Preise.", "Musik hatte keinerlei Wirkung auf irgendwen."], 0,
   "Die Studie von North und Hargreaves (1999) zeigt, dass Musik unbewusst Kaufentscheidungen beeinflussen kann.")
tf("Musik kann das Kaufverhalten beeinflussen, ohne dass Kunden es bewusst merken.", True,
   "Deshalb lohnt es sich, kritisch zu hören und die eigene Wirkung zu bemerken.")
mc("Was bedeutet „Slogan“?", ["ein kurzer, einprägsamer Werbespruch", "eine Melodie ohne Text", "ein Instrument", "ein Tonstudio"], 0, "Beispiel: ein kurzer Satz, der zur Marke gehört und oft gesungen oder gesprochen wird.")
mc("Welche Elemente zählen zu einer kriteriengeleiteten Spot-Analyse?", ["Bild, Text, Musik und ihr Zusammenspiel", "nur der Preis", "nur die Länge in Metern", "nur der Name des Schauspielers"], 0,
   "Man betrachtet Aufbau, Zielgruppe, Botschaft und die Wirkung jedes Mittels.")
order("Ordne die Schritte einer Werbespot-Analyse.", ["Spot ansehen und anhören", "Zielgruppe und Produkt bestimmen", "Musik nach Parametern beschreiben",
      "Zusammenspiel von Bild, Text und Musik deuten", "Wirkung bewerten"], "So geht man von der Beobachtung zur Deutung.")
mc("Welche musikalischen Parameter beschreibst du bei einer Werbemusik?", ["Tempo, Dynamik, Tonart, Instrumente, Rhythmus, Melodie", "nur den Namen des Komponisten",
   "nur das Datum der Aufnahme", "nur die Länge"], 0, "Die Parameter helfen, die Wirkung begründet zu beschreiben.")
short("Wie nennt man die Geschwindigkeit eines Musikstücks?", ["Tempo"], "Tempo wird in Schlägen pro Minute (BPM) gemessen oder mit Begriffen wie Allegro und Adagio bezeichnet.")
short("Wie nennt man die Lautstärke in der Musik?", ["Dynamik"], "Dynamik reicht von piano (leise) bis forte (laut).")
short("Wie nennt man die Klangfarbe der Instrumente, die zusammen erklingen?", ["Klangfarbe", "Timbre", "Instrumentation"], "Klangfarbe prägt den Charakter. Streicher klingen z. B. weicher als eine verzerrte E-Gitarre.")
tf("Ein Jingle muss immer mehrere Minuten lang sein.", False, "Jingles sind nur wenige Sekunden lang, damit man sie sich sofort merkt.")
mc("Wie lang ist ein typischer Fernsehspot ungefähr?", ["10 bis 30 Sekunden", "10 bis 30 Minuten", "2 Stunden", "5 Tage"], 0, "Weil die Zeit kurz ist, muss die Musik sofort wirken.")
mc("Was ist ein Storyboard?", ["eine Folge gezeichneter Bilder, die den Ablauf eines Spots oder Films planen", "ein Musikinstrument", "ein Notenblatt für Chor", "ein Tonstudio"], 0,
   "Man plant damit, wann Musik, Text und Bild zusammen einsetzen.")
order("Ordne die Schritte, um eine eigene kurze Werbemusik zu entwickeln.", ["Produkt und Zielgruppe festlegen", "Stimmung und Idee sammeln", "Melodie und Rhythmus entwerfen",
      "Aufnehmen oder musizieren", "Vorstellen und Rückmeldung einholen"], "Auch digitale Hilfsmittel wie Loops oder Apps können helfen.")
mc("Was ist ein Loop in der digitalen Musikproduktion?", ["ein kurzes Klangmuster, das sich ständig wiederholt", "ein Zungenbrecher", "ein Mikrofon", "ein Taktstock"], 0,
   "Mit Loops lassen sich schnell Rhythmus und Begleitung bauen, z. B. für einen Jingle.")
mc("Was ist ein Riff?", ["ein kurzes, einprägsames, wiederholtes Melodiemuster, oft auf der Gitarre", "ein Notenzeichen", "ein Orchester", "eine Oper"], 0,
   "Riffs eignen sich als Wiedererkennungszeichen, auch in der Werbung.")
tf("Beim Komponieren einer Werbemusik sollte man das Produkt und die Zielgruppe berücksichtigen.", True, "Musik, die nicht zur Zielgruppe passt, verfehlt ihre Wirkung.")
mc("Warum nutzen Spots oft bekannte Popsongs?", ["Weil die Zuhörer die Musik schon mit positiven Gefühlen verbinden.", "Weil sie kostenlos sind.", "Weil niemand sie kennt.", "Weil sie kürzer sind als Jingles."], 0,
   "Bekannte Songs übertragen ihre Wirkung auf das Produkt. Sie müssen aber lizenziert werden, das kostet oft viel Geld.")
mc("Wofür zahlen Werbefirmen, wenn sie einen bekannten Song im Spot verwenden?", ["Lizenzgebühren für Urheber und Rechteinhaber", "Eintritt in das Studio", "Strom", "Steuern für Instrumente"], 0,
   "Das Urheberrecht schützt Komponisten und Texter. Ohne Erlaubnis darf man ihre Werke nicht gewerblich nutzen.")
mc("Welche Organisation nimmt in Deutschland die Rechte der Komponisten und Textdichter bei Aufführung und Sendung wahr?", ["die GEMA", "die UNO", "die FIFA", "der TÜV"], 0,
   "Die GEMA sammelt Gebühren und verteilt sie an die Urheber.")
mc("Welche Aussage über Werbung trifft zu?", ["Werbung muss als Werbung erkennbar sein.", "Werbung darf sich als Nachrichten tarnen.", "Werbung darf nie Musik haben.", "Werbung ist immer neutral."], 0,
   "Das fordert u. a. das Wettbewerbsrecht. Auch Influencer müssen Werbung kennzeichnen.")
tf("Ein kritischer Umgang mit Werbung bedeutet, ihre Mittel zu erkennen und die eigene Reaktion zu hinterfragen.", True,
   "Wer weiß, wie Musik wirkt, kann besser entscheiden, ob er sich beeinflussen lässt.")
mc("Was ist mit „Emotionalisierung“ in der Werbung gemeint?", ["Gefühle werden angesprochen, damit Menschen das Produkt positiv erleben.", "Der Spot wird in Zahlen übersetzt.",
   "Es wird nur über Preise gesprochen.", "Es wird nur Technik erklärt."], 0, "Musik ist dafür sehr geeignet, weil sie Gefühle schnell auslöst.")
mc("Was bedeutet „Identifikation“ in der Werbung?", ["Zuschauer sollen sich mit den gezeigten Personen oder dem Lebensgefühl verbunden fühlen.", "Das Produkt wird nummeriert.",
   "Die Zuschauer müssen ihren Ausweis zeigen.", "Die Musik wird abgeschaltet."], 0, "Passende Musik unterstützt das Gefühl, „dazuzugehören“.")
mc("Welche Wirkung hat ein plötzlicher Stopp der Musik im Spot?", ["Er lenkt Aufmerksamkeit auf den folgenden Text oder die Botschaft.", "Er macht den Spot unsichtbar.", "Er verhindert jede Wirkung.", "Er löscht die Marke."], 0,
   "Auch Stille ist ein Gestaltungsmittel. Sie hebt etwas hervor.")
tf("Musik in der Werbung spricht vor allem die Gefühle an, nicht nur den Verstand.", True, "Gefühle sind oft entscheidend für Sympathie und Erinnerung.")
mc("Welche Stimme wirkt in einem Spot eher vertrauenerweckend?", ["eine ruhige, warme Stimme", "eine schnarrende, sehr schnelle Stimme", "Flüstern ohne Verständlichkeit", "eine verzerrte Roboterstimme"], 0,
   "Stimmen werden bewusst passend zur Botschaft ausgesucht. Sie sind Teil des Klangbilds.")
mc("Was ist eine Hook?", ["ein besonders einprägsamer Teil eines Songs, der den Hörer „einfängt“", "ein Haken am Notenpult", "eine Pause", "ein Ton ohne Tonhöhe"], 0,
   "Hooks findet man in Pop und Werbung. Sie bleiben schnell im Gedächtnis.")
cloze("Ein ___ ist eine kurze Werbemelodie, ein ___ ist ein Werbespruch.", [["Jingle"], ["Slogan"]], "Beide sollen sich einprägen. Zusammen bilden sie oft den Kern der Markenkommunikation.")
cloze("Wiederholung erzeugt ___ und macht Melodien zu ___.", [["Wiedererkennung", "Vertrautheit"], ["Ohrwürmern", "Ohrwurm"]], "Je öfter man etwas hört, desto leichter erkennt man es wieder.")
mc("Wie kann man bei einem Spot prüfen, ob die Musik wirkt?", ["Man schaut den Spot mit und ohne Ton und vergleicht den Eindruck.", "Man liest nur den Preis.",
   "Man zählt die Buchstaben.", "Man misst das Gewicht des Fernsehers."], 0, "Der Vergleich zeigt, wie viel die Musik zur Wirkung beiträgt.")
tf("Ohne Musik wirkt ein Werbespot immer genau gleich wie mit Musik.", False, "Musik verändert Stimmung, Tempo und Erinnerung erheblich.")
mc("Welche Aussage über Hörgewohnheiten ist richtig?", ["Musikgeschmack ist unterschiedlich und von Kultur, Alter und Erfahrung geprägt.", "Alle Menschen mögen dieselbe Musik.",
   "Musikgeschmack ist angeboren und nie veränderbar.", "Nur Kinder haben Musikgeschmack."], 0, "Darum arbeiten Werbeagenturen mit Zielgruppenanalysen.")
mc("Welche Vor- und Nachteile hat es, bekannte Klassikmelodien in Spots zu verwenden?", ["Sie sind bekannt und oft frei von Lizenzgebühren (wenn die Urheber lange tot sind), können aber ein abgenutztes Image haben.",
   "Sie sind immer verboten.", "Sie sind immer teurer als Popsongs.", "Es gibt keine Klassikmelodien."], 0,
   "Das Urheberrecht endet 70 Jahre nach dem Tod des Urhebers. Aufnahmen können dagegen eigene Rechte haben.")
free("Plane eine Werbemusik für eine neue, gesunde Pausenverpflegung an eurer Schule. Beschreibe in vier bis fünf Sätzen: Zielgruppe, Stimmung, Tempo, Instrumente und einen Slogan.",
     "Zielgruppe sind Schülerinnen und Schüler der Klassen 5 bis 10. Die Musik soll fröhlich und frisch klingen, in Dur und mit mittlerem bis schnellem Tempo (etwa 110 BPM). "
     "Ich würde Klatschen, Ukulele und ein leichtes Schlagzeug einsetzen. Der Slogan lautet: „Frisch geschnitten, gut gelaunt – starte stark in die Pause!“ "
     "Er wird am Ende gesungen und mit dem Soundlogo aus drei Tönen abgeschlossen.",
     ["Zielgruppe benannt", "Stimmung, Tempo und Instrumente passend gewählt", "Slogan oder Jingle-Idee vorhanden"])
# <<< t4


# >>> t5
# ================================================================== Musiknutzung im digitalen Raum (9/10)
TOPICS.append({"id": "musik_digital", "name": "Musiknutzung im digitalen Raum", "grade": "9/10"})
topic("musik_digital")
mc("Was versteht man unter Streaming?", ["Musik wird über das Internet direkt abgespielt, ohne dass die Datei dauerhaft gespeichert sein muss.", "Musik wird auf CDs gebrannt.",
   "Musik wird nur im Radio gesendet.", "Musik wird auf Papier gedruckt."], 0, "Bei Diensten wie Spotify oder Apple Music greift man auf einen Katalog zu, statt Dateien zu besitzen.")
mc("Was ist der Unterschied zwischen Streaming und Download?", ["Beim Download liegt die Datei dauerhaft auf dem Gerät, beim Streaming wird sie laufend übertragen.",
   "Es gibt keinen Unterschied.", "Streaming funktioniert ohne jede Technik.", "Download ist nur auf CDs möglich."], 0,
   "Bei vielen Streamingdiensten kann man Titel für die Offline-Nutzung zwischenspeichern, besitzt sie aber nicht.")
multi("Welche Formen digitaler Musiknutzung gibt es?", ["Streaming-Dienste", "Videoplattformen mit Musikvideos", "Kurzvideos mit Hintergrundmusik in sozialen Medien",
      "Kauf von Downloads", "Schallplatten ohne jede Elektronik"], [0, 1, 2, 3], "Die Schallplatte ist analog und gehört nicht zur digitalen Nutzung.")
mc("Welche Dateiformate sind verlustbehaftet komprimiert?", ["MP3 und AAC", "WAV und AIFF", "FLAC und ALAC", "nur CD-Rohdaten"], 0,
   "MP3 entfernt Klanganteile, die man kaum hört, und spart dadurch viel Platz. WAV ist unkomprimiert, FLAC komprimiert ohne Verlust.")
match("Ordne die Audioformate zu.", [["MP3", "verlustbehaftet komprimiert, kleine Datei"], ["WAV", "unkomprimiert, große Datei"], ["FLAC", "verlustfrei komprimiert"],
      ["MIDI", "keine Klangdatei, sondern Steuerbefehle für Instrumente"]], "Je nach Verwendung wählt man das passende Format.")
tf("Eine MIDI-Datei enthält die aufgenommenen Klänge selbst.", False, "Sie enthält nur Informationen wie Tonhöhe, Dauer und Lautstärke. Der Klang entsteht erst im Synthesizer oder der Software.")
mc("Welche Abtastrate hat eine Audio-CD?", ["44,1 kHz", "4,4 Hz", "440 kHz", "1 kHz"], 0,
   "Das heißt: 44 100-mal pro Sekunde wird das Signal gemessen. Nach dem Abtasttheorem reicht das für Frequenzen bis etwa 20 kHz.")
mc("Was bedeutet die Angabe „256 kbit/s“ bei einer Musikdatei?", ["Die Datenmenge pro Sekunde (Bitrate)", "die Länge des Titels", "die Lautstärke in Dezibel", "die Tonart"], 0,
   "Höhere Bitrate bedeutet meist bessere Klangqualität, aber auch eine größere Datei.")
mc("Was ist ein Algorithmus?", ["eine Folge von Rechenschritten, mit der ein Computer eine Aufgabe löst", "ein Musikinstrument", "ein Musikgenre", "ein Notenzeichen"], 0,
   "Musikempfehlungen werden mit Algorithmen berechnet.")
mc("Wie funktioniert die Empfehlung von Songs bei Streamingdiensten häufig?", ["Der Algorithmus nutzt dein Hörverhalten und das ähnlicher Nutzer.", "Ein Mitarbeiter ruft dich an.",
   "Die Titel werden zufällig ausgelost.", "Es gibt nur Titel in alphabetischer Reihenfolge."], 0,
   "Man nennt das kollaboratives Filtern: „Wer ähnliche Musik hört, mag oft auch weitere ähnliche Titel.“")
multi("Welche Daten können Streamingdienste für Empfehlungen verwenden?", ["gehörte und übersprungene Titel", "Likes und gespeicherte Playlists", "Tageszeit und Gerät",
      "dein Schulzeugnis", "Inhalt deines Kühlschranks"], [0, 1, 2], "Es geht um die Nutzung der App. Zeugnisse oder Kühlschrankinhalte sind für die Empfehlungen nicht relevant.")
mc("Was bedeutet „inhaltsbasierte Empfehlung“?", ["Titel werden nach Merkmalen wie Tempo, Stimmung oder Genre als ähnlich eingestuft.", "Titel werden nach dem Alphabet sortiert.",
   "Titel werden zufällig gewählt.", "Titel werden nach der Länge des Covers sortiert."], 0, "Der Algorithmus analysiert die Musik selbst oder die Beschreibung (Tags).")
mc("Was ist eine Filterblase?", ["Man bekommt vor allem Inhalte angezeigt, die dem eigenen bisherigen Geschmack ähneln, und sieht wenig anderes.", "Eine Blase in einem Wasserfilter.",
   "Ein Lautsprecher mit Filter.", "Ein besonderes Mikrofon."], 0,
   "Das kann dazu führen, dass man immer ähnliche Musik hört. Manche Dienste bieten bewusst Entdeckungslisten an.")
tf("Algorithmen können dazu führen, dass man immer ähnliche Musik empfohlen bekommt.", True, "Man kann bewusst anderes suchen, um den eigenen Horizont zu erweitern.")
mc("Wie kannst du algorithmische Empfehlungen kritisch nutzen?", ["Auch bewusst Neues suchen und die Empfehlungen hinterfragen.", "Nur noch Empfehlungen anhören.", "Nie wieder Musik hören.",
   "Alle Daten freigeben."], 0, "Wer weiß, wie Empfehlungen entstehen, kann besser entscheiden, was er hören will.")
mc("Welche Folge können algorithmisch gesteuerte Playlists für Künstler haben?", ["Wer oft vorgeschlagen wird, wird häufiger gehört und verdient mehr.", "Alle Künstler verdienen gleich viel.",
   "Künstler dürfen keine Musik mehr machen.", "Playlists haben keinen Einfluss."], 0,
   "Das beeinflusst, welche Musik bekannt wird.")
mc("Wie viel verdient eine Künstlerin ungefähr pro Stream bei vielen Diensten?", ["Bruchteile eines Cents", "mehrere Euro", "100 Euro", "gar nichts, weil nie bezahlt wird"], 0,
   "Deshalb sind viele Streams nötig, damit sich Musik finanziell lohnt. Der genaue Betrag unterscheidet sich je nach Dienst.")
mc("Was bedeutet „Urheberrecht“ in der Musik?", ["Der Urheber bestimmt, wie sein Werk genutzt und vervielfältigt werden darf.", "Jeder darf alles kopieren.", "Nur Staaten dürfen Musik hören.", "Musik gehört allen Menschen kostenlos."], 0,
   "Das Recht schützt Komponistinnen, Texter und ihre Werke. Es ist ein Ausgleich zwischen Schutz und Nutzung.")
mc("Wie lange gilt in Deutschland das Urheberrecht nach dem Tod des Urhebers?", ["70 Jahre", "5 Jahre", "ein Jahr", "unbegrenzt"], 0, "Danach ist ein Werk gemeinfrei. Das gilt für das Werk, nicht automatisch für jede Aufnahme.")
tf("Beethovens Kompositionen sind gemeinfrei, aber eine moderne Aufnahme davon kann trotzdem Rechte haben.", True,
   "Die Aufnahme leisten Interpreten und Produzenten. Deren Leistungsschutzrechte gelten ebenfalls für viele Jahrzehnte.")
mc("Darfst du ein beliebiges Lied aus dem Radio als Hintergrundmusik in ein Video einbauen, das du öffentlich online stellst?", ["Nein, dafür brauchst du in der Regel die Erlaubnis der Rechteinhaber.", "Ja, immer.",
   "Ja, wenn das Video kürzer als eine Minute ist.", "Ja, wenn du den Namen schreibst."], 0,
   "Auch kurze Ausschnitte sind meist geschützt. Plattformen erkennen geschützte Musik oft automatisch.")
mc("Was bedeutet „lizenzfreie“ Musik?", ["Man darf sie unter festgelegten Bedingungen nutzen, oft ohne laufende Gebühren pro Nutzung.", "Sie ist unhörbar.", "Sie darf nur in Schulen gespielt werden.", "Sie hat keinen Urheber."], 0,
   "Auch lizenzfreie Musik hat einen Urheber, die Lizenz regelt die Nutzung. Man muss die Bedingungen lesen.")
match("Ordne die Creative-Commons-Kürzel zu.", [["CC BY", "Nutzung erlaubt, wenn der Urheber genannt wird"], ["CC BY-SA", "Weitergabe unter gleichen Bedingungen"],
      ["CC BY-NC", "nur nicht kommerzielle Nutzung"], ["CC0", "Urheber verzichtet auf alle Rechte soweit möglich"]], "Creative-Commons-Lizenzen erlauben Nutzung unter klaren Bedingungen.")
short("Wie heißt die deutsche Verwertungsgesellschaft für Musikrechte?", ["GEMA"], "GEMA = Gesellschaft für musikalische Aufführungs- und mechanische Vervielfältigungsrechte.")
mc("Was ist ein Cover?", ["eine neue Aufnahme oder Aufführung eines Songs, den jemand anderes geschrieben hat", "ein Plattenhülle ohne Musik", "ein Stück ohne Melodie", "ein Instrumentenkoffer"], 0,
   "Wer ein Cover veröffentlicht, braucht dafür in der Regel Rechte. Häufig regeln das die Plattformen über Lizenzen.")
mc("Was ist ein Sample?", ["ein kurzer Ausschnitt einer Aufnahme, der in einem neuen Stück wiederverwendet wird", "ein Instrument", "eine Pause", "ein Taktstrich"], 0,
   "Auch für Samples braucht man grundsätzlich Rechte.")
mc("Was ist ein Remix?", ["eine neu abgemischte oder veränderte Fassung eines vorhandenen Titels", "ein Werbespruch", "eine Fuge", "eine Kadenz"], 0, "Remixe nutzen vorhandenes Material und brauchen dafür meist eine Lizenz.")
mc("Was ist die Privatkopie?", ["eine Kopie für den eigenen privaten Gebrauch, die unter bestimmten Bedingungen erlaubt ist", "das Hochladen auf eine öffentliche Plattform",
   "die Weitergabe an Tausende Fremde", "der Verkauf von Kopien"], 0, "Öffentliches Hochladen ist keine Privatkopie. Kopierschutz zu umgehen ist meist verboten.")
tf("Das Hochladen eines geschützten Songs in eine öffentliche Tauschbörse ist erlaubt, wenn man ihn selbst gekauft hat.", False,
   "Eigener Kauf erlaubt nicht die öffentliche Verbreitung. Das verletzt das Urheberrecht.")
mc("Wie nennt man das unerlaubte Kopieren und Verbreiten von Musik?", ["Raubkopie (Piraterie)", "Remix", "Streaming", "Arrangement"], 0,
   "Das kann Abmahnungen oder Schadensersatz nach sich ziehen.")
mc("Wie erkennen Plattformen oft geschützte Musik in hochgeladenen Videos?", ["durch automatische Erkennung mit Audio-Fingerabdrücken", "durch Zufall", "durch Wetterdaten", "gar nicht"], 0,
   "Ein digitaler „Fingerabdruck“ des Klangs wird mit Datenbanken verglichen.")
mc("Wie kannst du in eigenen Videos rechtssicher Musik einsetzen?", ["Eigene Musik, Musik mit passender Lizenz oder Musik aus der Plattform-Bibliothek verwenden.", "Beliebige Titel aus dem Radio.",
   "Alles, was auf einer CD ist.", "Nichts davon ist möglich."], 0, "Prüfe die Lizenzbedingungen und nenne die Quelle, wenn es verlangt wird.")
tf("Ein Musikstück mit der Angabe CC BY darf man verwenden, muss aber den Urheber nennen.", True, "Die Namensnennung ist die Grundbedingung dieser Lizenz.")
mc("Welche Rolle spielt Musik in sozialen Medien?", ["Sie schafft Stimmung und Wiedererkennung in Kurzvideos und kann Trends auslösen.", "Sie ist dort verboten.", "Sie hat keine Wirkung.", "Sie ersetzt alle Bilder."], 0,
   "Ein kurzer Ausschnitt kann sich als „Sound“ schnell verbreiten.")
mc("Wie wirkt Musik in digitalen Medien auf Emotionen?", ["Sie kann Gefühle verstärken und Aufmerksamkeit lenken.", "Sie hat nie Wirkung.", "Sie macht Bilder unsichtbar.", "Sie ersetzt Gespräche."], 0,
   "Man sollte sich bewusst machen, dass diese Wirkung auch zur Beeinflussung eingesetzt werden kann.")
tf("Playlists können gezielt Stimmungen unterstützen, z. B. zum Lernen, Sport oder Einschlafen.", True, "Deshalb ordnen Dienste Titel oft nach Aktivitäten und Stimmungen.")
mc("Wie kann Musik die eigene Identität beeinflussen?", ["Sie zeigt Zugehörigkeit zu Gruppen und Stilen und hilft, sich selbst auszudrücken.", "Gar nicht.", "Sie verändert die Körpergröße.", "Sie bestimmt das Gehalt."], 0,
   "Viele Jugendliche definieren sich über ihren Musikgeschmack, auch über Kleidung und Szene.")
mc("Was ist beim Hören mit Kopfhörern wichtig?", ["Lautstärke begrenzen und Hörpausen einplanen.", "Möglichst immer volle Lautstärke.", "Nur nachts hören.", "Nie Pausen machen."], 0,
   "Dauerhaft sehr laute Musik kann das Gehör schädigen. Ab etwa 85 dB droht bei längerem Hören Schaden.")
mc("Was ist ein Podcast?", ["eine Audioserie, die man online abrufen kann", "ein Instrument", "ein Musikstil", "ein Mikrofon"], 0, "Auch Podcasts nutzen Musik als Intro und Untermalung. Dafür gelten ebenfalls Rechte.")
mc("Was bedeutet Datenschutz bei Musikdiensten?", ["Der Schutz persönlicher Daten wie Hörverlauf und Standort.", "Der Schutz vor lauten Tönen.", "Der Schutz der Instrumente.", "Der Schutz der Noten vor Wasser."], 0,
   "Man sollte die Einstellungen prüfen und nur das teilen, was man teilen möchte.")
mc("Welche Chance und welches Risiko hat KI-generierte Musik?", ["Chance: schnelle Ideen; Risiko: ungeklärte Rechte und Konkurrenz zu menschlichen Musikern.",
   "Chance: keine; Risiko: keine.", "Sie ist immer verboten.", "Sie ersetzt automatisch alle Orchester."], 0,
   "Der Umgang ist noch im Wandel. Viele Fragen zum Urheberrecht sind offen.")
mc("Wer wird beim Streaming am häufigsten vergütet?", ["Rechteinhaber und Künstler anteilig nach Anzahl der Streams", "nur die Hörer", "nur die Internetanbieter", "niemand"], 0,
   "Ein Teil der Abo-Einnahmen wird nach Streams verteilt. Die Aufteilung ist umstritten.")
mc("Welches Vorgehen hilft dir, Quellen bei einer Präsentation sicher zu nutzen?", ["Quelle, Urheber und Lizenz notieren.", "Nichts notieren.", "Alles kopieren.", "Nur nach Aussehen auswählen."], 0,
   "So kannst du später nachweisen, was erlaubt war.")
order("Ordne die Schritte für ein rechtssicheres Video mit Musik.", ["Idee und Stimmung festlegen", "geeignete Musik mit passender Lizenz suchen", "Lizenzbedingungen lesen und einhalten",
      "Video erstellen", "Quelle und Urheber nennen"], "Rechte zu klären gehört zur Planung.")
cloze("Beim ___ wird Musik über das Internet abgespielt, beim ___ wird sie dauerhaft auf dem Gerät gespeichert.", [["Streaming", "Streamen"], ["Download", "Herunterladen"]],
      "Der Unterschied liegt im Besitz der Datei.")
cloze("Eine ___ ist eine Reihe von Rechenschritten, mit der Empfehlungen berechnet werden. Wer immer ähnliche Musik angezeigt bekommt, lebt in einer ___.", [["Algorithmus"], ["Filterblase"]],
      "Wer das weiß, kann bewusst gegensteuern.")
tf("Musik, die man bei einem Streamingdienst hört, gehört einem danach dauerhaft.", False, "Man erwirbt in der Regel nur ein Nutzungsrecht, solange das Abo besteht.")
free("Erkläre in vier bis fünf Sätzen, wie algorithmische Musikempfehlungen funktionieren und wie du kritisch damit umgehen kannst.",
     "Der Algorithmus sammelt Daten über mein Hörverhalten, zum Beispiel was ich höre, überspringe oder speichere. Er vergleicht mich mit anderen Nutzern und schlägt Titel vor, "
     "die diesen gefallen haben. So bekomme ich oft Musik, die dem Bisherigen ähnelt, und es kann eine Filterblase entstehen. Ich gehe kritisch damit um, indem ich auch bewusst "
     "Neues suche, Empfehlungen hinterfrage und meine Daten-Einstellungen prüfe.",
     ["Datenbasis der Empfehlung erklärt", "Filterblase oder Ähnlichkeit erwähnt", "kritischer Umgang beschrieben"])
# <<< t5

# >>> t6
# ================================================================== Pentatonik, Ganztonleiter, Polyrhythmik (10)
TOPICS.append({"id": "penta_ganzton", "name": "Pentatonik, Ganztonleiter und Polyrhythmik", "grade": "9/10"})
topic("penta_ganzton")


def _steps(seq):
    return [(pitch(b)[1] - pitch(a)[1]) % 12 for a, b in zip(seq, seq[1:])]


assert _steps(["c", "d", "e", "g", "a", "c"]) == [2, 2, 3, 2, 3]
assert _steps(["a", "c", "d", "e", "g", "a"]) == [3, 2, 2, 3, 2]
assert _steps(["g", "a", "h", "d", "e", "g"]) == [2, 2, 3, 2, 3]
assert _steps(["c", "d", "e", "fis", "gis", "ais", "c"]) == [2] * 6
assert _steps(["cis", "dis", "f", "g", "a", "h", "cis"]) == [2] * 6
mc("Was ist eine Pentatonik?", ["eine Tonleiter mit fünf Tönen pro Oktave", "eine Tonleiter mit sieben Tönen", "eine Tonleiter mit zwölf Tönen", "eine Tonleiter mit nur zwei Tönen"], 0,
   "Penta heißt fünf. Typisch ist das Fehlen von Halbtonschritten.")
mc("Wie viele verschiedene Töne enthält eine Pentatonik innerhalb einer Oktave?", ["5", "7", "6", "12"], 0, "Fünf Töne, danach beginnt die nächste Oktave mit dem Grundton.")
notes("Schreibe die C-Dur-Pentatonik aufwärts von c bis a auf.", ["c", "d", "e", "g", "a"], "Es fehlen die Töne f und h, also genau die beiden Töne, die in der Dur-Tonleiter an Halbtonschritten beteiligt sind.",
      "Lass f und h aus der Dur-Tonleiter weg.")
notes("Schreibe die a-Moll-Pentatonik aufwärts von a bis g auf.", ["a", "c", "d", "e", "g"], "Es sind dieselben Töne wie in der C-Dur-Pentatonik, nur mit a als Grundton.",
      "Es sind dieselben Töne wie in C-Dur-Pentatonik.")
notes("Schreibe die G-Dur-Pentatonik aufwärts von g bis e auf.", ["g", "a", "h", "d", "e"], "G-Dur hat die Töne g a h c d e fis. Ohne c und fis (4. und 7. Stufe) bleibt die Pentatonik.",
      "Lass die 4. und 7. Stufe weg.")
mc("Welche Stufen der Dur-Tonleiter lässt man weg, um die Dur-Pentatonik zu erhalten?", ["die 4. und die 7. Stufe", "die 1. und die 5. Stufe", "die 2. und die 3. Stufe", "die 6. und die 8. Stufe"], 0,
   "In C-Dur sind das f und h. Damit entfallen alle Halbtonschritte.")
mc("Welche Intervallfolge hat die Dur-Pentatonik (in Halbtönen)?", ["2 – 2 – 3 – 2 – 3", "2 – 2 – 1 – 2 – 2 – 2 – 1", "1 – 1 – 1 – 1 – 1", "3 – 3 – 3 – 3"], 0,
   "Zwei Ganztonschritte, eine kleine Terz, ein Ganzton, eine kleine Terz. Zusammen ergibt das 12 Halbtöne.")
tf("Die Pentatonik enthält keine Halbtonschritte.", True, "Dadurch klingt sie offen und kaum spannungsgeladen. Fast alles passt harmonisch zusammen.")
mc("Warum klingen fast alle Töne einer Pentatonik zusammen gut?", ["Es fehlen die Halbtonschritte, die starke Reibung erzeugen.", "Weil sie sehr laut gespielt werden.", "Weil sie nur auf der Orgel gespielt werden.", "Weil sie keinen Grundton haben."], 0,
   "Das erklärt, warum Kinder auf Orff-Instrumenten mit Pentatonik frei improvisieren können.")
mc("Was ist ein typisches Merkmal der Pentatonik bei den Instrumenten des Orff-Schulwerks?", ["Man nimmt Klangstäbe f und h weg, dann klingt alles harmonisch.", "Man spannt eine Saite mehr auf.", "Man spielt immer Moll.", "Man tauscht die Schlägel."], 0,
   "So kann man mit Xylophonen sofort improvisieren.")
mc("Welche Töne ergeben die schwarzen Tasten am Klavier?", ["eine Pentatonik (z. B. fis-gis-ais-cis-dis)", "eine Ganztonleiter", "eine Dur-Tonleiter", "eine Chromatik"], 0,
   "Die fünf schwarzen Tasten pro Oktave bilden die Pentatonik auf fis. Probiere sie am Klavier aus.")
mc("Wo kommt die Pentatonik vor?", ["in der Volksmusik vieler Kulturen, z. B. in Schottland, China und Afrika", "nur in der Oper des 19. Jahrhunderts", "nur in der Orgelmusik des Barock", "nirgends"], 0,
   "Weltweit findet man fünftönige Skalen. Auch in Spirituals und Gospel ist sie häufig.")
mc("In welchem Musikstil nutzen Gitarristen die Moll-Pentatonik besonders häufig?", ["Blues und Rock", "gregorianischer Choral", "Menuett", "Fuge"], 0,
   "Die Moll-Pentatonik ist die Grundlage vieler Gitarrensoli. Mit der „Blue Note“ (zusätzlichen verminderten Quinte) bekommt sie die Blues-Färbung.")
mc("Welcher Ton wird zur Moll-Pentatonik hinzugefügt, damit sie bluesig klingt?", ["die „Blue Note“ (verminderte Quinte)", "ein Halbton unter dem Grundton", "gar kein Ton", "die große Septime"], 0,
   "Bei a-Moll-Pentatonik ist es es. Dadurch entsteht die Blues-Tonleiter mit sechs Tönen.")
match("Ordne die Tonleitern ihrer Tonzahl pro Oktave zu.", [["Pentatonik", "5 Töne"], ["Ganztonleiter", "6 Töne"], ["Dur- oder Moll-Tonleiter", "7 Töne"], ["Chromatische Tonleiter", "12 Töne"]],
      "Alle Tonleitern teilen die Oktave unterschiedlich auf.")
mc("Auf welcher Tonleiter beruhen Melodien wie „Amazing Grace“ und viele schottische Lieder?", ["auf einer Pentatonik", "auf einer chromatischen Tonleiter", "auf einer Ganztonleiter", "auf einer Zwölftonreihe"], 0,
   "Das Lied lässt sich fast ganz mit fünf Tönen singen. Das ist typisch für viele Melodien aus Schottland und den Appalachen.")
mc("Wozu eignet sich die Pentatonik besonders gut?", ["zum freien Improvisieren, weil kaum Töne „falsch“ klingen", "zum Üben von Halbtonschritten", "für die Zwölftontechnik", "für Fugen"], 0,
   "Deshalb wird sie im Schulunterricht gern genutzt. Man sollte sie aber trotzdem bewusst gestalten.")
mc("Was ist eine Ganztonleiter?", ["eine Tonleiter mit sechs Tönen, die nur aus Ganztonschritten besteht", "eine Tonleiter mit nur Halbtonschritten", "eine Tonleiter mit fünf Tönen", "eine Dur-Tonleiter"], 0,
   "Sie teilt die Oktave in sechs gleiche Abschnitte zu je zwei Halbtönen.")
mc("Wie viele Halbtöne hat jeder Schritt einer Ganztonleiter?", ["2", "1", "3", "4"], 0, "Ein Ganzton entspricht zwei Halbtönen. Sechs Ganztöne ergeben zwölf Halbtöne, also eine Oktave.")
short("Wie viele Töne hat die Ganztonleiter innerhalb einer Oktave (ohne den Oktavton)?", ["6", "sechs"], "Sechs Ganztonschritte füllen die Oktave: 6 × 2 = 12 Halbtöne.")
add("short", "Schreibe die Ganztonleiter von c aufwärts (c, d, e, dann die Kreuztöne), bis vor das nächste c.",
    "Alle Schritte sind Ganztöne: c–d, d–e, e–fis, fis–gis, gis–ais, ais–c'. Zwischen e und fis liegt ein Ganzton, nicht ein Halbton.", "Nach e kommt fis, nicht f.",
    answers=tones(["c", "d", "e", "fis", "gis", "ais"]) + tones(["c", "d", "e", "fis", "gis", "b"]) + tones(["c", "d", "e", "ges", "as", "b"]), strict=True)
mc("Wie viele verschiedene Ganztonleitern gibt es (auf unterschiedlichen Tonhöhen)?", ["zwei", "eine", "zwölf", "sieben"], 0,
   "Beginnt man bei c und bei cis, hat man schon alle zwölf Töne verteilt. Jede andere Ganztonleiter nutzt dieselben Töne wie eine dieser beiden, nur mit anderem Anfangston.")
mc("Wie klingt die Ganztonleiter?", ["schwebend, ohne Zielton, ohne Leitton", "festlich und kraftvoll mit klarem Schluss", "wie ein Marsch", "wie ein Choral"], 0,
   "Alle Stufen sind gleich weit voneinander entfernt. Es gibt keinen Halbtonschritt zum Grundton, deshalb klingt die Tonart nicht „gefestigt“.")
tf("In der Ganztonleiter gibt es keinen Leitton.", True, "Der Leitton liegt einen Halbton unter dem Grundton. Weil es keine Halbtonschritte gibt, fehlt er.")
mc("Welcher Komponist verwendete die Ganztonleiter häufig, um schwebende, traumhafte Klänge zu erzeugen?", ["Claude Debussy", "Joseph Haydn", "Johann Sebastian Bach", "Georg Friedrich Händel"], 0,
   "Debussy (1862–1918) gilt als der wichtigste Komponist des Impressionismus. Ein Beispiel ist das Klavierstück „Voiles“.")
match("Ordne die Tonleitern ihrer Klangwirkung zu.", [["Dur", "hell, fest, mit Leitton"], ["Moll", "dunkler, ernster"], ["Pentatonik", "offen, ohne Spannungstöne"],
      ["Ganztonleiter", "schwebend, ohne Zielton"]], "Die Tonleiter bestimmt den Charakter einer Melodie mit.")
mc("Welches Intervall kommt in der Ganztonleiter nicht vor?", ["die reine Quinte", "die große Sekunde", "die große Terz", "der Tritonus"], 0,
   "Alle Abstände in der Ganztonleiter umfassen eine gerade Zahl von Halbtönen (2, 4, 6, 8, 10). Die reine Quinte hat 7 Halbtöne und kommt deshalb nicht vor.")
tf("Eine Ganztonleiter enthält den Tritonus zwischen Grundton und der vierten Tonleiterstufe (z. B. c – fis).", True,
   "Zwischen c und fis liegen drei Ganztöne, also sechs Halbtöne. Das ist ein Tritonus.")
mc("Was ist Polyrhythmik?", ["das gleichzeitige Erklingen verschiedener Rhythmen", "ein Rhythmus aus nur einem Schlag", "Musik ohne Rhythmus", "ein sehr langsames Tempo"], 0,
   "Poly bedeutet viele. Mehrere Rhythmen überlagern sich, obwohl sie den gleichen Grundpuls haben.")
mc("Was versteht man unter einem 3-gegen-2-Rhythmus?", ["Eine Stimme spielt drei gleichmäßige Schläge, während eine andere in derselben Zeit zwei spielt.", "Drei Takte gegen zwei Takte.",
   "Drei Sänger gegen zwei Sänger.", "Ein Takt mit der Zahl 32."], 0, "Beide Stimmen treffen sich nur am Anfang und am Ende des Zeitraums. Dazwischen reiben sich die Schläge aneinander.")
mc("Wie kann man 3 gegen 2 mit sechs gleich langen Zähleinheiten (1 2 3 4 5 6) zählen?", ["Zweier-Stimme auf 1 und 4, Dreier-Stimme auf 1, 3 und 5", "beide Stimmen auf 1, 2 und 3",
   "Zweier-Stimme auf 1 und 2, Dreier-Stimme auf 4, 5 und 6", "Zweier-Stimme auf 1 und 3, Dreier-Stimme auf 2, 4 und 6"], 0,
   "Man teilt die Zeit in sechs Einheiten. Zwei Schläge liegen dann im Abstand 3, drei Schläge im Abstand 2. Nur auf der 1 treffen sich beide Stimmen.")
tf("Beim 3-gegen-2 fallen die Schläge beider Stimmen zu Beginn zusammen.", True, "Danach laufen sie auseinander und treffen erst nach dem gemeinsamen Zeitraum wieder zusammen.")
mc("In welcher Musik spielt Polyrhythmik eine große Rolle?", ["in der Musik Westafrikas und im Jazz", "in der gregorianischen Gesangsmusik", "in der Kadenz des Barock", "im Menuett"], 0,
   "Trommelensembles in Westafrika überlagern oft mehrere Rhythmen, von denen jeder für sich einfach, aber zusammen komplex ist.")
mc("Wie nennt man das gleichzeitige Spielen verschiedener Taktarten oder Betonungsmuster?", ["Polymetrik", "Homophonie", "Monodie", "Tonmalerei"], 0,
   "Beispiel: Eine Stimme in 3/4, eine andere in 4/4. Nach 12 Schlägen treffen sich beide wieder.")
mc("Was ist ein Ostinato?", ["ein ständig wiederholtes musikalisches Muster", "eine einmalige Pause", "ein Schlusston", "ein Instrument"], 0,
   "Ostinati sind gute Grundlage für Polyrhythmik: Mehrere Muster werden übereinandergelegt.")
mc("Wie viele Taktschläge sind es, bis sich ein Muster in 3/4 und eines in 4/4 wieder gemeinsam am Taktanfang treffen?", ["12", "7", "6", "24"], 0,
   "Das kleinste gemeinsame Vielfache von 3 und 4 ist 12. Nach 12 Schlägen (4 Dreiviertel-Takte bzw. 3 Vierviertel-Takte) beginnen beide wieder zusammen.")
mc("Wie nennt man eine Verschiebung des Taktgefühls, bei der in einem 6/8-Takt statt zwei Dreiergruppen drei Zweiergruppen entstehen?", ["Hemiole", "Fuge", "Kanon", "Modulation"], 0,
   "Die Hemiole ist in der Barock- und Romantikmusik, aber auch in Latin-Rhythmen häufig.")
match("Ordne die Begriffe der Rhythmik zu.", [["Polyrhythmik", "mehrere Rhythmen gleichzeitig"], ["Synkope", "Betonung gegen den Grundschlag"], ["Ostinato", "ständig wiederholtes Muster"],
      ["Hemiole", "Wechsel zwischen 2 × 3 und 3 × 2 Zählzeiten"]], "Mit diesen Begriffen kann man auch komplexe Rhythmen beschreiben.")
mc("Welches Instrument des Orff-Instrumentariums eignet sich gut für Polyrhythmik im Klassenensemble?", ["Rhythmusinstrumente wie Claves, Cowbell, Trommeln und Shaker", "nur die Orgel", "nur die Harfe", "nur die Tuba"], 0,
   "Jede Gruppe übernimmt ein Muster. Gemeinsam ergibt sich ein dichtes Klangbild.")
tf("Beim Polyrhythmus muss jede Gruppe ihr eigenes Muster sicher halten und darf sich nicht von den anderen mitziehen lassen.", True,
   "Das erfordert Konzentration. Übungstipp: zuerst einzeln sicher, dann zu zweit, dann im Ensemble.")
order("Ordne die Schritte, um ein polyrhythmisches Ensemble einzuüben.", ["Grundpuls gemeinsam klatschen", "jede Gruppe übt ihr Muster allein", "zwei Gruppen verbinden ihre Muster",
      "alle Gruppen zusammen spielen", "im Tempo steigern"], "Vom einfachen Puls zur komplexen Überlagerung.")
mc("Wie erkennst du Polyrhythmik im Notenbild?", ["Übereinanderstehende Stimmen mit unterschiedlicher Gruppierung, z. B. Triolen gegen Achtel.", "an der Tonart", "am Notenschlüssel", "an der Zahl der Vorzeichen"], 0,
   "Beispiel: Die Klavier-Rechte hat Triolen, die linke Hand normale Achtel.")
mc("Welche Notation zeigt eine Triole?", ["drei Noten gleicher Länge mit einer 3 darüber, die in der Zeit von zwei Noten gespielt werden", "zwei Noten mit einer 2", "ein Taktwechsel", "ein Vorzeichen"], 0,
   "Die Triole ist die einfachste Möglichkeit, 3 gegen 2 zu schreiben.")
mc("Wie wird bei einer Achteltriole eine Viertelnote geteilt?", ["in drei gleich lange Teile", "in zwei gleich lange Teile", "in vier gleich lange Teile", "gar nicht"], 0,
   "Statt zwei Achteln erklingen drei gleich lange Noten. So entsteht 3 gegen 2.")
tf("Die chromatische Tonleiter besteht nur aus Halbtonschritten.", True, "Sie hat zwölf Töne pro Oktave. Pentatonik, Ganztonleiter und chromatische Tonleiter sind unterschiedliche Teilungen der Oktave.")
mc("Welcher Ton gehört nicht zur C-Dur-Pentatonik (c, d, e, g, a)?", ["h", "a", "g", "e"], 0, "Das h ist der Leitton, der zur Pentatonik nicht gehört.")
mc("Welche Töne gehören zur a-Moll-Pentatonik?", ["a, c, d, e, g", "a, h, c, d, e", "a, c, es, f, g", "a, h, d, f, g"], 0, "Alle Töne ohne h und f. Das entspricht der C-Dur-Pentatonik.")
mc("Welche Töne gehören zur Ganztonleiter auf d?", ["d, e, fis, gis, ais, c", "d, e, f, g, a, h", "d, es, f, g, a, b", "d, e, fis, g, a, h"], 0,
   "d–e, e–fis, fis–gis, gis–ais, ais–c, c–d: lauter Ganztöne.")
cloze("Eine ___ besteht aus fünf Tönen ohne Halbtonschritte, die ___ aus sechs Tönen mit lauter Ganztonschritten.", [["Pentatonik"], ["Ganztonleiter"]], "Beide Tonleitern klingen anders als Dur und Moll.")
cloze("Wenn mehrere Rhythmen gleichzeitig erklingen, spricht man von ___ . Das Verhältnis 3 : 2 nennt man auch ___ .", [["Polyrhythmik", "Polyrhythmus"], ["Hemiole", "Kreuzrhythmus"]],
      "Eine Hemiole kann auch im Takt entstehen, nicht nur als Überlagerung.")
free("Beschreibe in vier bis fünf Sätzen, wie sich Pentatonik und Ganztonleiter in Aufbau und Klang unterscheiden. Nenne je ein Beispiel für ihren Einsatz.",
     "Die Pentatonik hat fünf Töne pro Oktave und keine Halbtonschritte, z. B. c d e g a. Sie klingt offen und ruhig, man nutzt sie in der Volksmusik, im Blues und zum Improvisieren. "
     "Die Ganztonleiter hat sechs Töne, alle im Abstand eines Ganztons (c d e fis gis ais). Sie hat keinen Leitton und klingt schwebend. Debussy setzt sie im Impressionismus für traumhafte Stimmungen ein.",
     ["Anzahl der Töne richtig", "Klangunterschied beschrieben", "je ein Beispiel genannt"])
# <<< t6

# >>> t7
# ================================================================== Impressionismus und Expressionismus (10)
TOPICS.append({"id": "impr_expr", "name": "Impressionismus und Expressionismus: Aufbruch in die Moderne", "grade": "9/10"})
topic("impr_expr")
mc("Woher stammt der Name „Impressionismus“?", ["vom Gemälde „Impression, soleil levant“ („Eindruck, Sonnenaufgang“) von Claude Monet", "vom Komponisten Impression",
   "von einem Opernhaus in Paris", "vom lateinischen Wort für Lärm"], 0, "Ein Kritiker spottete 1874 über das Bild, der Name blieb. Impression heißt Eindruck.")
mc("Welches Ziel verfolgen impressionistische Künstler?", ["Sie wollen flüchtige Eindrücke, Stimmungen und Atmosphäre festhalten.", "Sie wollen die Wirklichkeit exakt abbilden.",
   "Sie wollen nur religiöse Themen darstellen.", "Sie wollen Noten abschaffen."], 0, "Licht, Wasser, Nebel und Farben stehen im Mittelpunkt, nicht klare Linien.")
mc("In welchem Land entstand der musikalische Impressionismus?", ["Frankreich", "Italien", "Österreich", "Russland"], 0, "Paris war das Zentrum der impressionistischen Malerei und Musik.")
mc("Wann blühte der Impressionismus in der Musik ungefähr?", ["etwa 1890 bis 1920", "etwa 1600 bis 1650", "etwa 1750 bis 1790", "etwa 1950 bis 1990"], 0,
   "Das ist die Zeit um die Jahrhundertwende.")
mc("Welcher Komponist gilt als wichtigster Vertreter des musikalischen Impressionismus?", ["Claude Debussy", "Ludwig van Beethoven", "Johann Sebastian Bach", "Richard Wagner"], 0,
   "Debussy lebte von 1862 bis 1918. Er wollte sich von deutscher Tradition lösen und eine eigene französische Klangsprache finden.")
mc("Welcher Komponist schrieb das Orchesterstück „Boléro“ (1928)?", ["Maurice Ravel", "Claude Debussy", "Arnold Schönberg", "Alban Berg"], 0,
   "Ravel (1875–1937) zeigt darin, wie ein einziges Thema durch ständig wechselnde Instrumente und ein langes Crescendo wirkt.")
match("Ordne die Werke ihrem Komponisten zu.", [["„La Mer“ (Das Meer)", "Claude Debussy"], ["„Boléro“", "Maurice Ravel"], ["„Pierrot lunaire“", "Arnold Schönberg"],
      ["„Wozzeck“", "Alban Berg"]], "Die ersten beiden gehören zum Impressionismus, die letzten zwei zum Expressionismus.")
multi("Welche Merkmale sind typisch für die Musik des Impressionismus?", ["Klangfarben und Stimmungen stehen im Vordergrund", "Ganztonleiter und Pentatonik", "unaufgelöste Akkorde, die schweben",
      "klare Kadenz T – S – D – T als Grundstruktur", "strenge Form wie Sonatenhauptsatz"], [0, 1, 2], "Traditionelle Formen und klare Kadenzen treten zurück.")
mc("Was bedeutet es, dass impressionistische Musik „Klangfarbe“ betont?", ["Die Wirkung entsteht durch die Mischung und Färbung der Instrumente, nicht nur durch Melodie.", "Die Noten werden bunt gedruckt.",
   "Das Orchester trägt farbige Kleidung.", "Es werden nur Farben besungen."], 0, "Debussy nutzt z. B. Harfe, Flöte, gedämpfte Streicher, um zarte, schimmernde Klänge zu erzeugen.")
mc("Was ist ein Merkmal der Harmonik im Impressionismus?", ["Akkorde werden wegen ihres Klangs verwendet und nicht immer aufgelöst.", "Es wird nur mit Dreiklängen gearbeitet.",
   "Es gibt keine Akkorde.", "Jeder Akkord muss in die Tonika führen."], 0, "Dissonante Klänge (z. B. Septakkorde, Nonenakkorde) dürfen als Klangfarbe stehen bleiben.")
mc("Was bedeutet Parallelverschiebung von Akkorden?", ["Ein Akkord wird in gleicher Form stufenweise nach oben oder unten verschoben.", "Zwei Instrumente spielen gleich laut.",
   "Der Takt wird verschoben.", "Zwei Stücke werden gleichzeitig gespielt."], 0, "Das war in klassischer Harmonielehre als „Parallelen“ verpönt, im Impressionismus ein bewusstes Klangmittel.")
mc("Wie wirken Takt und Rhythmus in impressionistischer Musik oft?", ["fließend und verschleiert, ohne starke Betonung der Taktschwerpunkte", "streng wie ein Marsch", "immer mit Schlagzeug", "ohne jede Bewegung"], 0,
   "Die Musik wirkt dadurch schwebend und fließend, ähnlich wie Wasser oder Licht.")
tf("In der impressionistischen Musik werden oft Ganztonleiter und Pentatonik verwendet.", True, "Beide Tonleitern haben keinen Leitton und klingen daher schwebend.")
mc("Welches Orchesterwerk von Debussy ist eine Folge von drei Klangbildern des Meeres?", ["„La Mer“", "„Der Messias“", "„Eine kleine Nachtmusik“", "„Die Moldau“"], 0,
   "Die drei „sinfonischen Skizzen“ zeigen das Meer zu verschiedenen Tageszeiten, im Spiel der Wellen und im Dialog von Wind und Meer.")
mc("Welches bekannte Klavierstück von Debussy trägt den Titel „Mondschein“ (französisch)?", ["„Clair de lune“", "„Für Elise“", "„Mondscheinsonate“", "„La Campanella“"], 0,
   "Das Stück stammt aus der „Suite bergamasque“. Es hat sanfte Klänge, fließende Begleitung und weich verschwimmende Harmonien.")
tf("Beethovens „Mondscheinsonate“ und Debussys „Clair de lune“ sind dasselbe Stück.", False, "Es sind zwei verschiedene Werke aus verschiedenen Epochen.")
mc("Welches Instrument ist im Impressionismus besonders beliebt für schimmernde Klänge?", ["Harfe", "Cembalo", "Pauke allein", "Blockflöte"], 0,
   "Die Harfe erzeugt perlende Klänge. Auch Celesta, Flöte und Glockenspiel werden häufig verwendet.")
mc("Wie ist „Boléro“ von Ravel aufgebaut?", ["Ein Thema wird immer wiederholt, aber durch neue Instrumente und ein langes Crescendo gesteigert.", "Er hat vier Sätze mit Sonatenform.",
   "Er besteht nur aus Gesang.", "Er hat keinen Rhythmus."], 0, "Eine kleine Trommel spielt dazu ständig dasselbe rhythmische Muster (Ostinato).")
tf("Im „Boléro“ ändern sich Tempo und Rhythmus nicht, nur Instrumentation und Lautstärke.", True,
   "Gerade das macht den Reiz aus: Die Steigerung entsteht durch Klangfarbe und Dynamik.")
mc("Was ist ein typischer Bildtitel bei impressionistischer Musik?", ["Titel mit Naturbildern wie „Segel“, „Nebel“ oder „Versunkene Kathedrale“", "Titel mit Zahlen wie „Sinfonie Nr. 5“",
   "reine Fachbegriffe wie „Fuge in g-Moll“", "Titel in Latein wie „Missa“"], 0, "Die Bilder regen die Fantasie an. Debussy schrieb Klavierstücke wie „Voiles“ (Segel) oder „La cathédrale engloutie“.")
mc("Welcher Maler gehört zum Impressionismus?", ["Claude Monet", "Edvard Munch", "Albrecht Dürer", "Leonardo da Vinci"], 0, "Monet malte z. B. die „Seerosen“. Munch gehört zum Expressionismus.")
mc("Was bedeutet „Expression“?", ["Ausdruck", "Eindruck", "Ausdauer", "Ausdehnung"], 0, "Impression = Eindruck von außen, Expression = Ausdruck von innen.")
match("Ordne die Begriffe zu.", [["Impressionismus", "flüchtiger Eindruck, Stimmung, Klangfarbe"], ["Expressionismus", "Ausdruck innerer Gefühle, oft Angst und Spannung"],
      ["Klangfarbe", "Mischung und Färbung der Instrumente"], ["Atonalität", "Musik ohne Grundton und Tonart"]], "Zwei Gegenbewegungen zur Spätromantik.")
mc("Wo entstand der musikalische Expressionismus vor allem?", ["Wien", "Paris", "London", "Madrid"], 0, "Wien war Zentrum der „Zweiten Wiener Schule“ um Arnold Schönberg.")
mc("Wann bildete sich der musikalische Expressionismus etwa heraus?", ["um 1905 bis 1925", "um 1500", "um 1700", "um 1990"], 0, "Das ist die Zeit vor und nach dem Ersten Weltkrieg.")
mc("Welche drei Komponisten bilden die „Zweite Wiener Schule“?", ["Arnold Schönberg, Alban Berg, Anton Webern", "Haydn, Mozart, Beethoven", "Bach, Händel, Vivaldi", "Debussy, Ravel, Satie"], 0,
   "Schönberg war der Lehrer, Berg und Webern seine Schüler. Die „Erste Wiener Schule“ war die Wiener Klassik.")
mc("Was ist typisch für den Expressionismus in der Musik?", ["extreme Gefühle wie Angst, Not und Verzweiflung werden in dissonanten, schroffen Klängen ausgedrückt", "heitere Tanzmusik in Dur",
   "streng barocke Fugen", "Werbejingles"], 0, "Die Musik will das Innere des Menschen offenlegen, auch Unangenehmes.")
multi("Welche Mittel nutzen expressionistische Komponisten?", ["starke Dissonanzen", "extreme Tonlagen und große Sprünge", "Sprechgesang", "klare Dur-Moll-Kadenzen", "Generalbass"], [0, 1, 2],
      "Kadenz und Generalbass gehören zu früheren Epochen.")
mc("Was ist Sprechgesang?", ["Eine Mischung aus Sprechen und Singen, bei der die Tonhöhe angedeutet, aber nicht genau gesungen wird.", "Gesang ohne Text", "Gesang nur mit Orgel", "Gesang im Chor mit vielen Stimmen"], 0,
   "Schönberg nutzte ihn in „Pierrot lunaire“ (1912). Die Sängerin spricht und singt dabei zugleich.")
mc("Was bedeutet „atonal“?", ["Die Musik hat kein tonales Zentrum, also keine Grundtonart.", "Die Musik hat keine Töne.", "Die Musik ist immer sehr laut.", "Die Musik hat keinen Rhythmus."], 0,
   "Alle zwölf Halbtöne sind gleichberechtigt. Es gibt keine Auflösung zur Tonika.")
tf("Atonale Musik hat keinen Grundton, auf den sich alles bezieht.", True, "Dadurch fehlt das gewohnte Gefühl von Spannung und Auflösung.")
mc("Welche Oper von Alban Berg erzählt von einem armen, gequälten Soldaten?", ["„Wozzeck“", "„Die Zauberflöte“", "„Carmen“", "„Hänsel und Gretel“"], 0,
   "Die Oper (1925) beruht auf einem Dramenfragment von Georg Büchner. Sie zeigt Armut, Gewalt und Verzweiflung.")
mc("Welches berühmte Gemälde gilt als Sinnbild des Expressionismus?", ["„Der Schrei“ von Edvard Munch", "„Mona Lisa“", "„Impression, soleil levant“", "„Die Sternennacht“"], 0,
   "Es zeigt Angst und Verzweiflung. Munch beeinflusste die expressionistische Malerei und Musik.")
mc("Was ist der Hauptunterschied zwischen Impressionismus und Expressionismus?", ["Impressionismus: Eindruck und Atmosphäre; Expressionismus: Ausdruck innerer Gefühle", "Impressionismus ist atonal, Expressionismus tonal",
   "Impressionismus kam aus Wien, Expressionismus aus Paris, sonst gibt es keine Unterschiede", "Es gibt keinen Unterschied"], 0,
   "Einer blickt nach außen auf Stimmung, der andere nach innen auf Seelenzustände.")
tf("Impressionistische Musik klingt meist schwebend und zart, expressionistische Musik oft schroff und angespannt.", True, "Das ist ein Vergleich von typischen Eindrücken. Es gibt auch Ausnahmen.")
match("Ordne den Stilrichtungen und Begriffen die passende Beschreibung zu.", [["Impressionismus", "verschwommene Klangflächen mit Harfe und Flöte"], ["Expressionismus", "Sprechgesang und extreme Sprünge"],
      ["Ganztonleiter", "schwebende Tonleiter ohne Leitton"], ["Atonalität", "kein Grundton, alle zwölf Töne gleichberechtigt"]], "Die Ordnung hilft beim Hörvergleich.")
mc("Was ist eine Klangfarbenmelodie?", ["Eine Melodie wird auf verschiedene Instrumente verteilt, sodass sich die Klangfarbe ständig ändert.", "Eine Melodie mit Farben im Notenbild.", "Eine Melodie ohne Instrumente.", "Eine Melodie in nur einer Tonlage."], 0,
   "Anton Webern und Arnold Schönberg nutzten diese Technik. Sie macht die Farbe selbst zum Gestaltungsmittel.")
mc("Welche Besonderheit zeigt Strawinskys „Le sacre du printemps“ (1913)?", ["Wuchtige, unregelmäßige Rhythmen und scharfe Klänge, die bei der Uraufführung einen Skandal auslösten", "ein Barocktanz", "ein Choral", "ein Wiegenlied"], 0,
   "Der Ballettabend in Paris sorgte für Tumult. Das Werk gilt als Meilenstein der Moderne.")
mc("Wie kann man den Verlauf impressionistischer Musik beim Hören gut beschreiben?", ["mit Begriffen wie fließend, schwebend, flirrend, farbig", "mit Begriffen wie streng, marschmäßig, laut", "gar nicht", "nur mit Zahlen"], 0,
   "Beschreibe Tempo, Dynamik, Klangfarbe und Wirkung.")
order("Ordne die Schritte, um ein Musikbeispiel der Moderne zu analysieren.", ["Musik mehrmals hören", "Eindrücke und Gefühle notieren", "Parameter wie Klangfarbe, Rhythmus und Harmonik beschreiben",
      "mit Epochenmerkmalen vergleichen", "zuordnen und begründen"], "Vom ersten Eindruck zur begründeten Einordnung.")
tf("Man kann ein impressionistisches Musikstück auch in ein Bild umsetzen, indem man Farben und Formen den Klängen zuordnet.", True,
   "Das ist auch eine Möglichkeit, die Wirkung auszudrücken, etwa mit Aquarellfarben.")
mc("Was kann man bei einem Notenbild des Impressionismus oft erkennen?", ["viele Vorzeichen, Pedalangaben, Akkorde in Parallelbewegung und freie Taktstruktur", "nur Viertelnoten in C-Dur",
   "keinerlei Dynamik", "nur Generalbassziffern"], 0, "Die Notation zeigt oft Klangfarben und Pedal. Rhythmus und Melodie sind frei gestaltet.")
mc("Wie wirkt es, wenn Akkorde ohne Auflösung nebeneinanderstehen?", ["schwebend und offen, ohne Zielpunkt", "streng und zielgerichtet", "wie eine Fanfare", "wie ein Marsch"], 0,
   "Der Verzicht auf Auflösung erzeugt Klangflächen statt Spannungsbögen.")
mc("Welche Entwicklung führt von der Spätromantik zur Moderne?", ["Die Tonalität wird immer stärker gelockert, bis hin zur Atonalität.", "Die Musik wird immer strenger tonal.", "Die Orchester werden immer kleiner.", "Es gibt keine Veränderung."], 0,
   "Wagners Chromatik führt zu Schönbergs Atonalität. Man spricht von der „Auflösung der Tonalität“.")
mc("Welche Aufgabe hat das rechte Pedal des Klaviers im Impressionismus?", ["Es hebt die Dämpfer auf, sodass die Töne nachklingen und ineinander verschmelzen.", "Es macht den Ton leiser, indem alle Saiten gedämpft werden.",
   "Es verstimmt das Klavier.", "Es schaltet ein Metronom ein."], 0, "So entstehen weiche, verschwimmende Klangflächen, wie sie Debussy liebt.")
mc("Welcher französische Komponist schrieb die ruhigen, schlichten „Gymnopédies“ für Klavier?", ["Erik Satie", "Franz Liszt", "Richard Wagner", "Antonio Vivaldi"], 0,
   "Satie (1866–1925) stand dem Impressionismus nahe und wirkte mit seiner nüchternen, ruhigen Musik auf viele Komponisten.")
short("Wie nennt man Musik ohne Grundton und ohne tonales Zentrum?", ["atonal", "Atonalität", "atonale Musik"], "Das Wort setzt sich aus a = nicht und Tonalität zusammen.")
cloze("Der ___ will flüchtige Eindrücke einfangen, der ___ dagegen innere Gefühle ausdrücken.", [["Impressionismus"], ["Expressionismus"]], "Eindruck gegen Ausdruck.")
cloze("Claude ___ schrieb „La Mer“, Arnold ___ schrieb „Pierrot lunaire“.", [["Debussy"], ["Schönberg", "Schoenberg"]], "Der eine steht für den Impressionismus, der andere für den Expressionismus.")
free("Vergleiche in vier bis fünf Sätzen Impressionismus und Expressionismus in der Musik. Nenne je ein Merkmal, einen Komponisten und ein Werk.",
     "Der Impressionismus aus Frankreich will Stimmungen und Eindrücke einfangen. Typisch sind schwebende Klangfarben, Ganztonleiter und unaufgelöste Akkorde. Claude Debussy schrieb z. B. „La Mer“. "
     "Der Expressionismus aus Wien drückt innere Zustände wie Angst und Not aus. Typisch sind schroffe Dissonanzen, extreme Tonlagen und Sprechgesang. Arnold Schönberg schrieb z. B. „Pierrot lunaire“.",
     ["je ein richtiges Merkmal", "je ein richtiger Komponist und ein richtiges Werk", "Unterschied Eindruck/Ausdruck erkennbar"])
# <<< t7

# >>> t8
# ================================================================== Zwölftontechnik und Atonalität (10)
TOPICS.append({"id": "zwoelfton", "name": "Von der Tonalität zur Atonalität: Zwölftontechnik", "grade": "9/10"})
topic("zwoelfton")
_N_SHARP = ["c", "cis", "d", "dis", "e", "f", "fis", "g", "gis", "a", "ais", "h"]
_N_FLAT = ["c", "des", "d", "es", "e", "f", "ges", "g", "as", "a", "b", "h"]
_N_MIX = ["c", "cis", "d", "es", "e", "f", "fis", "g", "gis", "a", "b", "h"]
ROW = [0, 3, 4, 7, 6, 9, 8, 10, 11, 1, 2, 5]  # c es e g fis a gis b h cis d f
assert sorted(ROW) == list(range(12))


def _names(seq, table):
    return [table[x % 12] for x in seq]


def row_answers(seq):
    out = []
    for table in (_N_MIX, _N_SHARP, _N_FLAT):
        for a in tones(_names(seq, table)):
            if a not in out:
                out.append(a)
    return out


def inv(seq):
    return [(2 * seq[0] - x) % 12 for x in seq]


def row_q(q, seq, explain, hint=""):
    add("short", q, explain, hint, answers=row_answers(seq), strict=True)


assert _names(ROW, _N_MIX) == ["c", "es", "e", "g", "fis", "a", "gis", "b", "h", "cis", "d", "f"]
assert _names(ROW[::-1], _N_MIX)[0] == "f"
assert _names(inv(ROW), _N_MIX)[:4] == ["c", "a", "gis", "f"]
mc("Was versteht man unter Tonalität?", ["Musik ist auf einen Grundton und eine Tonart bezogen.", "Musik ohne jeden Ton.", "Musik, die nur auf Schlaginstrumenten gespielt wird.", "Musik, die keine Melodie hat."], 0,
   "In tonaler Musik hat der Grundton (Tonika) eine zentrale Stellung. Von ihm gehen Spannung und Auflösung aus.")
mc("Was bedeutet Atonalität?", ["Die Musik hat keinen Grundton und keine Tonart.", "Die Musik hat keine Töne.", "Die Musik ist immer leise.", "Die Musik ist nur für Chor."], 0,
   "Alle zwölf Töne sind gleichberechtigt, es gibt kein tonales Zentrum.")
order("Ordne die Entwicklungsstufen von der Tonalität zur Zwölftonmusik.", ["Dur-Moll-Tonalität der Klassik", "Erweiterte Tonalität mit viel Chromatik in der Spätromantik", "freie Atonalität", "Zwölftontechnik"],
      "Schritt für Schritt wurde die Bindung an die Tonart gelockert und schließlich durch neue Ordnungsprinzipien ersetzt.")
mc("Welcher Akkord aus Wagners Oper „Tristan und Isolde“ (1859) gilt als Wegmarke zur Auflösung der Tonalität?", ["der „Tristan-Akkord“", "der C-Dur-Dreiklang", "der Quintenzirkel", "die Kadenz"], 0,
   "Er ist ein mehrdeutiger Klang, der nicht eindeutig in eine Tonart führt und sich nur zögernd auflöst.")
mc("Was ist Chromatik?", ["die Verwendung von Halbtonschritten, auch Tönen außerhalb der Tonart", "die Verwendung von Farben im Konzert", "eine Tonleiter mit nur Ganztönen", "eine Form der Pentatonik"], 0,
   "Viel Chromatik macht die Tonart unklarer. Die Spätromantik nutzte sie stark.")
mc("Wer entwickelte die Zwölftontechnik?", ["Arnold Schönberg", "Claude Debussy", "Giuseppe Verdi", "Joseph Haydn"], 0, "Schönberg (1874–1951) entwickelte das Verfahren ab etwa 1921 und stellte es 1923 vor.")
mc("Wo wurde Arnold Schönberg geboren?", ["in Wien", "in Paris", "in Weimar", "in Salzburg"], 0, "Er wuchs in Wien auf und lebte nach seiner Auswanderung bis zu seinem Tod 1951 in Los Angeles.")
mc("Was ist eine Zwölftonreihe?", ["eine festgelegte Folge aller zwölf Halbtöne, in der jeder Ton genau einmal vorkommt", "eine Reihe von zwölf Instrumenten", "eine Folge von zwölf Akkorden in C-Dur", "ein Rhythmus aus zwölf Schlägen"], 0,
   "Sie bildet die Grundlage des gesamten Stücks. Alle Töne der Reihe sind gleichberechtigt.")
tf("In einer Zwölftonreihe kommt jeder der zwölf Halbtöne genau einmal vor.", True, "Erst wenn alle zwölf Töne erklungen sind, darf ein Ton wiederkehren (Ausnahme: unmittelbare Wiederholung).")
short("Aus wie vielen Tönen besteht eine Zwölftonreihe?", ["12", "zwölf"], "Es sind alle zwölf Halbtöne einer Oktave: c, cis, d, es, e, f, fis, g, gis, a, b, h.")
mc("Welche Regel gilt in der Zwölftontechnik für die Wiederholung von Tönen?", ["Ein Ton soll erst wiederkehren, wenn alle anderen elf erklungen sind.", "Jeder Ton muss sofort dreimal wiederholt werden.",
   "Es dürfen nur sieben Töne verwendet werden.", "Alle Töne müssen gleichzeitig erklingen."], 0, "So entsteht kein Ton, der wie ein Grundton wirkt.")
mc("Warum wollte Schönberg mit der Reihe die Tonalität vermeiden?", ["Kein Ton sollte durch häufiges Erscheinen zum Grundton werden.", "Weil er Töne nicht mochte.", "Weil Noten teuer waren.", "Weil nur zwölf Instrumente zur Verfügung standen."], 0,
   "Die Reihe sorgt für Gleichberechtigung aller Töne und ersetzt die frühere Ordnung durch Tonart und Kadenz.")
match("Ordne die vier Grundformen der Reihe zu.", [["Original (Grundgestalt)", "die Reihe, wie sie zuerst aufgestellt wurde"], ["Krebs", "die Reihe rückwärts gelesen"],
      ["Umkehrung", "die Intervalle der Reihe in die Gegenrichtung gespiegelt"], ["Krebsumkehrung", "die umgekehrte Reihe rückwärts gelesen"]],
      "Aus einer Reihe entstehen vier Formen. Jede kann auf alle zwölf Töne transponiert werden.")
mc("Wie viele Formen einer Reihe erhält man, wenn man die vier Grundformen auf alle zwölf Anfangstöne transponiert?", ["48", "12", "24", "4"], 0, "4 Grundformen × 12 Transpositionen = 48 Reihenformen.")
calc("Wie viele verschiedene Reihenformen entstehen aus 4 Grundformen mit jeweils 12 Transpositionen?", 48, "4 × 12 = 48. Man nennt das den Reihenvorrat.")
row_q("Die Reihe lautet: c – es – e – g – fis – a – gis – b – h – cis – d – f. Schreibe den Krebs (rückwärts gelesen) auf.", ROW[::-1],
      "Man liest die Reihe von hinten nach vorn: f, d, cis, h, b, gis, a, fis, g, e, es, c.", "Beginne mit dem letzten Ton der Reihe.")
ku = inv(ROW)[::-1]
add("short", "Reihe: c – es – e – g – fis – a – gis – b – h – cis – d – f. Mit welchem Ton beginnt die Krebsumkehrung (Umkehrung der Reihe, rückwärts gelesen)?",
    "Die Umkehrung beginnt mit c und endet mit dem Ton " + _N_MIX[ku[0]] + ". Rückwärts gelesen beginnt die Krebsumkehrung also mit " + _N_MIX[ku[0]] + ".",
    "Bilde zuerst die Umkehrung, dann lies sie rückwärts.", answers=sorted({_N_MIX[ku[0]], _N_SHARP[ku[0]], _N_FLAT[ku[0]]}), strict=True)
row_q("Reihe: c – es – e – g – fis – a – … Schreibe die ersten vier Töne der Umkehrung (Spiegelung der Intervalle, Anfang bleibt c).", inv(ROW)[:4],
      "Die Intervalle der Reihe sind +3, +1, +3, −1 Halbtöne. In der Umkehrung gehen sie in die Gegenrichtung: −3, −1, −3, +1. Daraus folgt c – a – gis – f.",
      "Aus „aufwärts“ wird „abwärts“ und umgekehrt, mit denselben Abständen.")
mc("Wie wird die Umkehrung einer Reihe gebildet?", ["Jedes Intervall wird in die Gegenrichtung gespiegelt (aufwärts wird abwärts).", "Die Reihe wird rückwärts gelesen.", "Die Reihe wird lauter gespielt.", "Die Reihe wird in Dur umgewandelt."], 0,
   "Die Spiegelung entspricht dem Blick in einen Spiegel an der waagerechten Achse im Notenbild.")
mc("Wie wird der Krebs einer Reihe gebildet?", ["Die Reihe wird von hinten nach vorn gelesen.", "Die Intervalle werden gespiegelt.", "Jeder Ton wird verdoppelt.", "Die Reihe wird langsamer gespielt."], 0,
   "Der Name stammt vom Krebs, der rückwärts läuft. Schon in der Barockmusik gab es „Krebskanons“.")
tf("In der Zwölftontechnik darf man die Reihe auch gleichzeitig als Akkorde verwenden, nicht nur nacheinander als Melodie.", True,
   "Die Reihe kann horizontal (Melodie) und vertikal (Akkorde) verwendet werden. Wichtig ist die Reihenfolge der Töne.")
mc("Wie viele Töne enthält die chromatische Tonleiter innerhalb einer Oktave?", ["12", "7", "5", "6"], 0, "Sie umfasst alle Halbtöne und ist die Grundlage der Zwölftonreihen.")
mc("Welche zwei Schüler Schönbergs bildeten mit ihm die Zweite Wiener Schule?", ["Alban Berg und Anton Webern", "Claude Debussy und Maurice Ravel", "Franz Schubert und Robert Schumann", "Joseph Haydn und Wolfgang Amadeus Mozart"], 0,
   "Berg (1885–1935) und Webern (1883–1945) verwendeten die Zwölftontechnik auf unterschiedliche Weise.")
mc("Welcher Komponist verband die Zwölftontechnik mit tonalen Klängen, z. B. in seinem Violinkonzert „Dem Andenken eines Engels“?", ["Alban Berg", "Joseph Haydn", "Georg Friedrich Händel", "Giovanni Pierluigi da Palestrina"], 0,
   "Bergs Reihe enthält Dreiklänge und endet mit einem Ausschnitt aus einem Bach-Choral. So klingt sie weniger schroff als bei Schönberg.")
mc("Welche Merkmale haben viele Werke von Anton Webern?", ["sehr kurze, extrem verdichtete Stücke mit feinen Klangfarben", "lange, kitschige Märsche", "Opern mit Chor und Ballett", "Jazz-Improvisationen"], 0,
   "Seine Stücke dauern oft nur wenige Minuten. Die Klangfarbenmelodie spielt eine große Rolle.")
mc("Wie nennt man Schönbergs Musik zwischen etwa 1908 und 1921, bevor er die Zwölftontechnik fand?", ["freie Atonalität", "Barock", "Gregorianik", "Jazz"], 0,
   "In dieser Phase gab es keine feste Regel. Die Komponisten ordneten die Töne nach Gefühl und Ausdruck.")
mc("Wie nennt man die Weiterentwicklung der Zwölftontechnik nach 1945, bei der auch Rhythmus, Dynamik und Klangfarbe in Reihen geordnet werden?", ["serielle Musik", "Romantik", "Barockmusik", "Volksmusik"], 0,
   "Vertreter sind z. B. Pierre Boulez und Karlheinz Stockhausen. Die Idee, alles zu ordnen, wurde damit auf alle Parameter übertragen.")
mc("Was ist ein Cluster?", ["eng beieinanderliegende Töne, die zugleich erklingen und eine dichte Klangfläche bilden", "ein einzelner Ton", "ein Takt ohne Pause", "eine Liedstrophe"], 0,
   "Auf dem Klavier spielt man Cluster mit der Faust oder dem Unterarm. Sie wurden in der Neuen Musik beliebt.")
mc("Was bedeutet „Aleatorik“ in der Neuen Musik?", ["Einzelne Teile der Musik werden dem Zufall oder der Entscheidung der Spieler überlassen.", "Das Stück wird streng nach Zahlen berechnet.", "Das Stück hat keinen Anfang.", "Das Stück darf nur zu Weihnachten gespielt werden."], 0,
   "Das Wort stammt vom lateinischen alea = Würfel. John Cage und andere Komponisten nutzten sie.")
tf("In der Zwölftonmusik gibt es keine Konsonanz und Dissonanz mehr im alten Sinn, weil alle Intervalle als gleichwertig gelten.", True,
   "Die „Emanzipation der Dissonanz“ bedeutet, dass auch dissonante Klänge ohne Auflösung stehen dürfen.")
mc("Was bedeutet „Emanzipation der Dissonanz“?", ["Dissonanzen müssen nicht mehr in Konsonanzen aufgelöst werden.", "Dissonanzen sind verboten.", "Konsonanzen sind verboten.", "Es gibt keine Intervalle mehr."], 0,
   "Das war ein Schlüsselgedanke der Wiener Schule um Schönberg.")
mc("Wie reagierte das Publikum zu Beginn häufig auf Schönbergs Musik?", ["oft mit Unverständnis, Protest oder Skandalen", "immer mit Begeisterung", "gar nicht, weil sie nie gespielt wurde", "mit Tanzen"], 0,
   "Neue Hörerfahrungen brauchen Zeit. Das war schon bei früheren Neuerern so, z. B. bei Beethoven oder Strawinsky.")
mc("Warum verließ Schönberg Europa?", ["Er emigrierte 1933 aus Deutschland in die USA, nachdem seine Stellung in Berlin unmöglich geworden war.", "Er wollte nur Urlaub machen.",
   "Er gewann einen Wettbewerb in Südamerika.", "Er verlor sein Instrument."], 0, "Er unterrichtete später in Kalifornien und starb 1951 in Los Angeles.")
mc("Warum klingt Zwölftonmusik für viele Hörer ungewohnt?", ["Es fehlen Grundton, Kadenz und Auflösung, an die das Gehör gewöhnt ist.", "Weil sie zu leise ist.", "Weil sie nie live gespielt wird.", "Weil sie nur auf elektronischen Geräten erklingt."], 0,
   "Unser Hören ist stark durch Dur-Moll-Tonalität geprägt (Popmusik, Kinderlieder, Klassik).")
tf("Auch Filmmusik für Spannung und Horror nutzt oft atonale oder dissonante Klänge.", True, "So entsteht Unruhe. Die Mittel der Neuen Musik haben also auch im Alltag Spuren hinterlassen.")
mc("Welches Stück Schönbergs verwendet Sprechgesang und gilt als Meilenstein des Expressionismus?", ["„Pierrot lunaire“", "„Die Zauberflöte“", "„Der Messias“", "„Eine kleine Nachtmusik“"], 0,
   "Das Werk (1912) besteht aus 21 Melodramen für Sprechstimme und fünf Spieler.")
order("Ordne die Werke bzw. Ereignisse zeitlich.", ["Wagner: Oper „Tristan und Isolde“ (1859)", "Debussy: „Prélude à l'après-midi d'un faune“ (1894)", "Schönberg: „Pierrot lunaire“ (1912)",
      "Schönberg: erste Zwölftonwerke (um 1923)"], "Die Tonalität wird Stück für Stück gelockert.")
match("Ordne den Entwicklungsstufen ihren Kern zu.", [["Spätromantik", "viel Chromatik, Tonart wird unklar"], ["freie Atonalität", "keine Tonart, keine feste Regel"],
      ["Zwölftontechnik", "alle 12 Töne nach Reihe, keiner wird bevorzugt"], ["serielle Musik", "auch Rhythmus und Dynamik werden geordnet"]], "Die Entwicklung führt zu immer strengerer Ordnung.")
mc("Was ist Dodekaphonie?", ["ein anderes Wort für Zwölftonmusik", "ein Instrument", "eine Notenschrift", "ein Tanz"], 0, "Dodeka heißt zwölf, phonie bedeutet Klang.")
short("Wie nennt man die Technik, bei der eine Reihe aus allen zwölf Halbtönen die Grundlage bildet?", ["Zwölftontechnik", "Zwölftonmusik", "Dodekaphonie", "Zwölftonmethode", "12-Tontechnik", "12-Ton-Technik"],
      "Schönberg bezeichnete sie als „Komposition mit zwölf nur aufeinander bezogenen Tönen“.")
tf("Ein Stück in der Zwölftontechnik kann auch lebendig und ausdrucksvoll klingen, nicht nur „mathematisch“.", True,
   "Die Regeln legen nur die Töne fest. Rhythmus, Dynamik, Klangfarbe und Form liegen in der Gestaltung der Komponisten.")
mc("Wie kann man das Verfahren der Zwölftontechnik ausprobieren?", ["Man legt zwölf Karten mit den Tönen aus und spielt sie in beliebiger Reihenfolge, jeden Ton einmal.", "Man spielt nur C-Dur.", "Man schreibt keinen einzigen Ton auf.", "Man wiederholt nur den Grundton."], 0,
   "Mit Karten, Klangstäben oder einer App kann man eigene Reihen erfinden und ihre Formen bilden.")
mc("Welcher Komponist nutzte schon früh sehr viel Chromatik und beeinflusste Schönberg stark?", ["Richard Wagner", "Antonio Vivaldi", "Joseph Haydn", "Johann Pachelbel"], 0,
   "Wagners Chromatik („Tristan und Isolde“) trieb die Tonalität an ihre Grenzen.")
mc("Welche Aussage über die Reihe in einem Zwölftonstück stimmt?", ["Sie ist die Grundordnung, aus der Melodie und Begleitung abgeleitet werden.", "Sie ist nur ein Titel.", "Sie ist ein Schlusston.", "Sie hat keine Bedeutung."], 0,
   "Sie wirkt wie das Baumaterial des Stücks.")
tf("Die sieben Stammtöne c d e f g a h bilden eine vollständige Zwölftonreihe.", False, "Es fehlen fünf Töne (die Halbtöne dazwischen). Eine Zwölftonreihe braucht alle zwölf.")
tf("Die Umkehrung einer Reihe beginnt auf demselben Ton wie das Original.", True, "Nur die Richtung der folgenden Intervalle wird gespiegelt. Der Anfangston bleibt.")
mc("In der Reihe c – es – … folgt auf c der Ton es. Welches Intervall ist das?", ["kleine Terz", "große Terz", "große Sekunde", "reine Quarte"], 0,
   "Von c nach es sind es drei Halbtöne, also eine kleine Terz.")
cloze("In einer ___ kommt jeder der ___ Töne einmal vor. Die Form rückwärts nennt man ___.", [["Zwölftonreihe", "Reihe", "Tonreihe"], ["zwölf", "12"], ["Krebs"]], "Dazu kommen die Umkehrung und die Krebsumkehrung.")
cloze("Arnold ___ entwickelte die ___, Alban Berg und Anton ___ waren seine Schüler.", [["Schönberg", "Schoenberg"], ["Zwölftontechnik", "Zwölftonmusik"], ["Webern"]], "Zusammen bilden sie die Zweite Wiener Schule.")
free("Erkläre in vier bis fünf Sätzen, wie die Zwölftontechnik funktioniert und wodurch sie sich von der Dur-Moll-Tonalität unterscheidet.",
     "Bei der Zwölftontechnik legt man eine Reihe fest, in der alle zwölf Halbtöne genau einmal vorkommen. Aus der Reihe werden alle Töne des Stücks abgeleitet. Man darf sie auch in Umkehrung, im Krebs "
     "und in der Krebsumkehrung verwenden und auf jeden Ton transponieren. Kein Ton wird bevorzugt, deshalb gibt es keinen Grundton und keine Tonart. Die Dur-Moll-Tonalität dagegen ist auf einen Grundton "
     "bezogen und lebt von Spannung und Auflösung.",
     ["Reihe mit allen zwölf Tönen einmal erklärt", "mindestens eine Reihenform genannt", "Unterschied zur Tonalität (kein Grundton) erklärt"])
# <<< t8

# >>> t9
# ================================================================== Musical (10)
TOPICS.append({"id": "musical", "name": "Musical: Aufbau, Figuren und musikalische Mittel", "grade": "9/10"})
topic("musical")
mc("Was ist ein Musical?", ["ein Bühnenwerk, das Schauspiel, Gesang, Tanz und Musik verbindet", "ein Konzert ohne Handlung", "ein Film ohne Musik", "ein Lied für Chor allein"], 0,
   "Handlung wird durch gesprochene Szenen, Songs und Tanznummern erzählt.")
mc("Wo und wann entwickelte sich das Musical in seiner heutigen Form vor allem?", ["in den USA (New York) seit dem frühen 20. Jahrhundert", "in Wien im 18. Jahrhundert", "in Russland im 16. Jahrhundert", "in Afrika im 19. Jahrhundert"], 0,
   "Die Wurzeln liegen in Operette, Revue und Varieté. Der New Yorker Theaterbezirk Broadway wurde zum Zentrum.")
short("Wie heißt die berühmte Theaterstraße in New York, die als Zentrum des Musicals gilt?", ["Broadway"], "In London entspricht dem das West End.")
mc("Was ist das West End?", ["das Londoner Theaterviertel, ein weiteres Zentrum des Musicals", "ein Stadtteil in Berlin", "ein Opernhaus in Wien", "eine Musikschule in Paris"], 0,
   "Viele Musicals werden sowohl am Broadway als auch im West End gespielt.")
multi("Aus welchen Bestandteilen besteht ein Musical?", ["gesprochene Dialoge (Buch)", "Songs mit Text (Lyrics)", "Tanz und Choreografie", "Bühnenbild, Kostüme und Licht", "ein reines Orchesterkonzert ohne Darsteller"], [0, 1, 2, 3],
      "Alle Bereiche arbeiten zusammen.")
match("Ordne die Begriffe aus dem Musical zu.", [["Buch (Book)", "die gesprochenen Dialoge und die Handlung"], ["Lyrics", "die Texte der Songs"], ["Score", "die gesamte Musik des Werks"],
      ["Choreografie", "die Tanzbewegungen"]], "An einem Musical arbeiten Autor, Texter, Komponist und Choreograf zusammen.")
mc("Worin unterscheidet sich ein Musical meist von einer klassischen Oper?", ["Es gibt viele gesprochene Szenen und oft Pop-, Rock- oder Jazzstile; die Darsteller werden meist mit Mikrofonen verstärkt.", "Es gibt nur Musik und keinen Text.",
   "Es wird nie getanzt.", "Es wird immer auf Italienisch gesungen."], 0, "In der Oper wird fast alles gesungen, und man singt ohne Verstärkung. Die Grenzen sind aber fließend.")
mc("Wie nennt man Darsteller, die sowohl singen als auch tanzen und schauspielern können?", ["Musicaldarsteller („Triple Threat“)", "Dirigenten", "Statisten", "Souffleure"], 0, "Die Ausbildung dauert meist mehrere Jahre. Man trainiert Gesang, Schauspiel und Tanz.")
tf("In einem Musical werden Dialoge und Songs abwechselnd eingesetzt.", True, "Songs treiben die Handlung voran oder zeigen Gefühle. Dialoge erzählen oft den Rest der Szene.")
mc("Welche Aufgabe haben die Songs im Musical?", ["Sie erzählen Handlung, zeigen Gefühle und charakterisieren Figuren.", "Sie dienen nur zur Pause.", "Sie sind reine Werbung.", "Sie ersetzen immer das Bühnenbild."], 0,
   "Gute Songs gehören untrennbar zur Handlung.")
mc("Was ist ein „Ich-will-Song“ („I want song“)?", ["ein Lied, in dem eine Hauptfigur ihren Wunsch oder ihr Ziel ausdrückt", "ein Lied für das Publikum", "ein Lied nur für Chor", "ein Instrumentalstück"], 0,
   "Meist steht es früh im Stück. Es zeigt, was die Figur antreibt, und erzeugt Mitgefühl.")
mc("Was ist eine Ballade im Musical?", ["ein langsamer, gefühlvoller Song", "ein schneller Tanz", "ein Chorstück", "ein Dialogteil"], 0, "Hier geht es um Liebe, Sehnsucht oder Trauer. Der Gegenbegriff ist der Up-tempo-Song.")
mc("Was ist ein Up-tempo-Song?", ["ein schneller, energiegeladener Song", "ein sehr langsamer Song", "ein Song ohne Text", "ein Song ohne Takt"], 0, "Solche Nummern bringen Schwung in die Show.")
mc("Was versteht man unter einer Reprise im Musical?", ["Ein Lied oder Teil davon kehrt später in veränderter Situation wieder.", "Das Stück wird abgebrochen.", "Das Publikum singt mit.", "Alle Darsteller verlassen die Bühne."], 0,
   "Dieselbe Melodie bekommt durch den neuen Zusammenhang eine neue Bedeutung.")
mc("Was ist die Ouvertüre in einem Musical?", ["Orchesterstück vor der Handlung, oft mit Melodien aus dem Stück", "der Schlussapplaus", "der erste Dialog", "die Pause"], 0, "Sie stimmt das Publikum ein, ähnlich wie in der Oper.")
mc("Was ist ein Ensemble-Song?", ["ein Song, den mehrere oder alle Darsteller gemeinsam singen", "ein Solo", "ein Instrumentalstück", "ein Song ohne Text"], 0, "Beispiel: das Finale oder ein Song der Gruppe, etwa die Jets in „West Side Story“.")
mc("Wo sitzt das Orchester (die Band) bei einem Musical meist?", ["im Orchestergraben vor der Bühne", "auf der Bühne mit den Darstellern", "im Foyer", "auf dem Parkplatz"], 0, "Oft ist die Band kleiner als ein Opernorchester und enthält E-Gitarre, Keyboard und Schlagzeug.")
mc("Welche Musik wird in Musicals verwendet?", ["je nach Stück Pop, Rock, Jazz, Swing, Latin, Hip-Hop oder klassisch geprägte Musik", "nur gregorianischer Choral", "nur Barockmusik", "nur Märsche"], 0,
   "Der Stil richtet sich nach Zeit, Ort und Handlung.")
mc("Welches Musical von Leonard Bernstein erzählt „Romeo und Julia“ in New York?", ["„West Side Story“", "„Cats“", "„Das Phantom der Oper“", "„Der König der Löwen“"], 0,
   "Uraufführung 1957. Die Handlung spielt zwischen zwei rivalisierenden Jugendbanden.")
match("Ordne die Musicals ihren Komponisten zu.", [["West Side Story", "Leonard Bernstein"], ["Cats", "Andrew Lloyd Webber"], ["Der König der Löwen", "Elton John"], ["Hamilton", "Lin-Manuel Miranda"]],
      "Berühmte Namen im Musical: Komponisten, Texter und Choreografen.")
mc("Aus welcher Vorlage entstand das Musical „West Side Story“?", ["aus Shakespeares „Romeo und Julia“", "aus Goethes „Faust“", "aus Grimms Märchen", "aus Homers „Odyssee“"], 0,
   "Das Stück überträgt die tragische Liebe in das New York der 1950er-Jahre.")
mc("Welches Intervall steht am Anfang der Melodie von „Maria“ aus der „West Side Story“?", ["der Tritonus", "die Oktave", "die kleine Terz", "die Prim"], 0,
   "Der Tritonus (drei Ganztöne) klingt fremd und leuchtend. Bernstein nutzt ihn als typisches Motiv.")
mc("Welches Musical basiert auf Gedichten von T. S. Eliot und spielt unter Katzen?", ["„Cats“", "„West Side Story“", "„Hair“", "„Mamma Mia!“"], 0,
   "Andrew Lloyd Webber schrieb die Musik. „Memory“ wurde zum berühmtesten Song daraus.")
mc("Wo spielt das Musical „Das Phantom der Oper“?", ["in einem Pariser Opernhaus", "in einem Dorf in Afrika", "auf einem Raumschiff", "in einer Schule in London"], 0,
   "Das Musical von Andrew Lloyd Webber (1986) beruht auf einem Roman von Gaston Leroux.")
mc("Was ist ein Jukebox-Musical?", ["ein Musical, das bereits bekannte Songs eines Künstlers oder einer Band verwendet", "ein Musical, das in einem Musikautomaten spielt", "ein Musical ohne Gesang", "ein Musical für Kinder"], 0,
   "Beispiel: „Mamma Mia!“ mit Liedern der Gruppe ABBA.")
mc("Welches Musical verbindet Hip-Hop mit der Geschichte der Gründerzeit der USA?", ["„Hamilton“", "„Cats“", "„Das Phantom der Oper“", "„Starlight Express“"], 0,
   "Lin-Manuel Miranda schrieb Musik, Texte und Buch. Rap und Pop bestimmen den Klang.")
mc("Welches Musical in Bochum spielt auf Rollschuhen?", ["„Starlight Express“", "„Cats“", "„Hair“", "„Evita“"], 0,
   "Das Stück läuft dort seit 1988 und ist eines der erfolgreichsten Musicals in Deutschland.")
mc("Welche Art Musical entstand in den 1960ern und 70ern, mit Rockmusik als Basis (z. B. „Hair“, „Jesus Christ Superstar“)?", ["Rockmusical", "Barockoper", "Hymne", "Klaviersonate"], 0, "Sie verbanden Theater mit der Musik der Jugendkultur der Zeit.")
mc("Was bedeutet „en suite“ bei Musicalaufführungen?", ["Das Stück läuft über längere Zeit täglich oder mehrmals pro Woche am selben Haus.", "Das Stück läuft nur einmal.", "Das Stück wird ohne Pause gespielt.", "Das Stück wird nur im Freien gespielt."], 0,
   "Im Gegensatz dazu wechseln Opernhäuser im Repertoirebetrieb jeden Abend das Stück.")
mc("Wie lang ist ein typisches Musical?", ["etwa zwei bis drei Stunden mit Pause, meist in zwei Akten", "wenige Minuten", "mehrere Tage", "genau 30 Sekunden"], 0, "Zwei Akte sind verbreitet. Die Pause erlaubt Erholung für Publikum und Darsteller.")
order("Ordne den üblichen Ablauf eines Musicals.", ["Ouvertüre", "Eröffnungsnummer (Opening Number)", "Entwicklung der Handlung mit Songs und Dialogen", "Pause", "Finale mit Schlussapplaus"],
      "Der Aufbau folgt oft einem klaren Bogen: Einstieg, Konflikt, Höhepunkt, Auflösung.")
mc("Wie kann Musik eine Figur im Musical charakterisieren?", ["durch Tonart, Tempo, Rhythmus, Instrumentation und Melodie", "nur durch das Kostüm", "nur durch den Namen", "gar nicht"], 0,
   "Beispiel: Ein selbstbewusster Held singt oft in Dur, in schnellem Tempo und mit großem Tonumfang.")
mc("Wie wirkt es, wenn ein Bösewicht tiefe, dunkle Klänge, Moll und schwere Rhythmen bekommt?", ["bedrohlich und düster", "fröhlich und leicht", "komisch und kindlich", "neutral"], 0,
   "Komponisten nutzen solche Mittel, um Figuren sofort verständlich zu machen.")
mc("Was ist ein Leitmotiv?", ["ein musikalisches Motiv, das einer Figur, Idee oder Situation zugeordnet ist und wiederkehrt", "ein Abschnitt am Ende", "ein Taktstrich", "ein Instrument"], 0,
   "Es hilft dem Publikum, Personen und Gedanken zu erkennen. In vielen Musicals wird es als Wiedererkennungszeichen eingesetzt.")
match("Ordne die musikalischen Mittel ihrer typischen Wirkung zu.", [["schnelles Tempo und Dur", "fröhlich, energisch"], ["langsames Tempo und Moll", "traurig, nachdenklich"],
      ["tiefe Lage und dissonante Akkorde", "bedrohlich, unheimlich"], ["hohe Lage und leichte Begleitung", "zart, kindlich"]], "Die Wirkung hängt von Zusammenspiel der Mittel ab.")
tf("Ein Musical wird erst durch das Zusammenspiel von Handlung, Musik, Tanz und Bühne zum Gesamtkunstwerk.", True, "Jedes Element unterstützt die anderen.")
mc("Was ist eine Choreografie?", ["die geplante Abfolge von Tanzbewegungen", "eine Liedstrophe", "ein Orchesterstück", "ein Bühnenbild"], 0, "Der Choreograf erarbeitet sie mit den Tänzern. Bei der „West Side Story“ war Jerome Robbins der Choreograf.")
mc("Welche Rolle hat der Regisseur bei einem Musical?", ["Er oder sie leitet die szenische Gestaltung und bringt die Beteiligten zusammen.", "Er oder sie spielt im Orchester.", "Er oder sie schreibt nur die Lieder.", "Er oder sie verkauft die Karten."], 0,
   "Der Regisseur arbeitet eng mit Musikalischer Leitung, Choreografie und Ausstattung zusammen.")
mc("Welche Aufgabe hat die musikalische Leitung?", ["Sie probt die Musik mit Sängern und Band und dirigiert die Vorstellung.", "Sie schneidert die Kostüme.", "Sie entwirft Plakate.", "Sie baut die Bühne."], 0, "Die Person sorgt dafür, dass Gesang und Band zusammen stimmig klingen.")
mc("Wie nennt man eine Handlungsszene mit Dialog, Song und Bühnenbild im Musical, in der eine Entscheidung fällt?", ["Schlüsselszene (zentrale Handlungssituation)", "Pause", "Applaus", "Kasse"], 0,
   "Bei der Analyse betrachtet man Inhalt, Musik und Gestaltung gemeinsam.")
order("Ordne die Schritte, um eine Musicalszene zu analysieren.", ["Handlung und Situation der Szene klären", "Figuren und ihre Ziele bestimmen", "musikalische Mittel beschreiben", "Wirkung und Zusammenhang deuten", "Ergebnisse anschaulich darstellen"],
      "So werden Inhalt, Musik und Wirkung sinnvoll verbunden.")
tf("Eine Musicalszene kann man auch als Standbild, Storyboard oder Grafik darstellen.", True, "Das ist eine Möglichkeit, Inhalt, Musik und Gestaltung zu verbinden.")
mc("Welche Rolle spielen Licht und Ton in der Aufführung?", ["Licht lenkt den Blick und erzeugt Stimmung, Ton macht Gesang und Band klar hörbar.", "Sie spielen keine Rolle.", "Sie ersetzen das Orchester.", "Sie stören nur."], 0,
   "Das Team aus Technik und Ausstattung ist wichtig.")
mc("Warum tragen Musicaldarsteller oft kleine Mikrofone (Headsets)?", ["Damit sie bei Tanz und lauter Band gut zu verstehen sind.", "Damit sie telefonieren können.", "Weil sie sonst nicht singen dürfen.", "Zur Verzierung."], 0,
   "Verstärkung erlaubt auch leise Töne und natürlichen Ausdruck.")
mc("Warum beherrschen bei täglichen Vorstellungen oft mehrere Darsteller dieselbe Rolle („Cover“)?", ["Damit die Show auch bei einem Ausfall weiterlaufen kann.", "Alle spielen gleichzeitig dieselbe Rolle.", "Es gibt keine festen Rollen.", "Die Rolle wird nie wiederholt."], 0,
   "Bei täglichen Vorstellungen müssen Krankheitsfälle aufgefangen werden.")
mc("Welche Haltung hilft, wenn man eine Szene vor Publikum darstellt?", ["Aufmerksamkeit, Körperspannung und Ausdruck bewusst einsetzen", "möglichst unbeweglich bleiben", "das Publikum ignorieren", "so leise wie möglich flüstern"], 0,
   "Szenisches Spiel nutzt Körpersprache, Mimik und Stimme.")
cloze("Die Texte der Songs heißen ___, die gesprochenen Dialoge heißen ___.", [["Lyrics", "Songtexte"], ["Buch", "Book"]], "Zusammen mit der Musik und der Choreografie bilden sie das Stück.")
cloze("Die berühmte Theaterstraße in New York heißt ___, das Londoner Theaterviertel heißt ___.", [["Broadway"], ["West End", "Westend"]], "Dort laufen viele Uraufführungen und Wiederaufnahmen.")
free("Wähle eine Figur aus einem Musical, das du kennst (z. B. aus „König der Löwen“, „West Side Story“ oder „Hamilton“). Beschreibe in vier bis fünf Sätzen, wie die Musik die Figur charakterisiert.",
     "Im „König der Löwen“ ist Scar der Gegenspieler. Seine Musik ist tief, düster und eher langsam, oft mit scharfen, spöttischen Betonungen. Im Lied „Sei bereit“ singt er mit dunkler Stimme, "
     "begleitet von kräftigen Blechbläsern und marschartigem Rhythmus. Das wirkt bedrohlich und machthungrig. Simbas Musik ist dagegen heller und lebendiger, mit Dur und schnellem Tempo.",
     ["passende Figur und Musical genannt", "mindestens zwei musikalische Mittel beschrieben", "Wirkung nachvollziehbar erklärt"])
# <<< t9

# >>> t10
# ================================================================== Filmmusik (10)
TOPICS.append({"id": "filmmusik", "name": "Filmmusik: Funktionen, Techniken und Bild-Ton-Beziehung", "grade": "9/10"})
topic("filmmusik")
mc("Welche Aufgabe hat Filmmusik?", ["Sie unterstützt Stimmung, Handlung und Wirkung der Bilder.", "Sie ersetzt das Drehbuch.", "Sie dient nur der Pause.", "Sie ist immer unhörbar."], 0,
   "Musik beeinflusst, wie wir Bilder wahrnehmen: ob wir Angst haben, uns freuen oder traurig sind.")
multi("Welche Funktionen kann Musik im Film haben?", ["Gefühle und Atmosphäre erzeugen", "Spannung aufbauen", "Figuren oder Orte charakterisieren", "Schnitte und Szenen miteinander verbinden", "den Film länger machen, ohne dass man es merkt"], [0, 1, 2, 3],
      "Musik formt die Wirkung des Films. Die Filmlänge hängt nicht von ihr ab.")
mc("Wie wurden Stummfilme früher oft begleitet?", ["live im Kino, z. B. durch einen Pianisten oder eine Kinoorgel", "durch Radiosendungen", "durch Smartphones", "gar nicht"], 0,
   "Die Musik wurde improvisiert oder nach Notenmaterial für das jeweilige Kino gespielt.")
mc("Welcher Film gilt als erster erfolgreicher Tonfilm mit gesprochenen und gesungenen Szenen?", ["„The Jazz Singer“ (1927)", "„Star Wars“", "„Titanic“", "„Der Herr der Ringe“"], 0,
   "Mit dem Tonfilm kam Musik fest auf die Tonspur des Films.")
mc("Was bedeutet „diegetische Musik“?", ["Musik, die in der Filmwelt wirklich zu hören ist, z. B. aus einem Radio im Bild", "Musik nur für das Kinopublikum", "Musik ohne Instrumente", "stille Musik"], 0,
   "Die Figuren im Film können diese Musik hören.")
mc("Was bedeutet „nicht-diegetische Musik“ (Off-Musik)?", ["Musik, die nur das Publikum hört und die nicht Teil der Filmwelt ist", "Musik aus einem Radio im Bild", "Musik, die die Schauspieler selbst spielen", "Musik ohne Rhythmus"], 0,
   "Der klassische Filmscore ist nicht-diegetisch. Er verstärkt Wirkung und Gefühl.")
match("Ordne die Beispiele zu.", [["Eine Figur schaltet im Film das Radio ein, ein Song läuft.", "diegetische Musik"], ["Ein Orchester spielt, während die Helden durch den Wald reiten.", "nicht-diegetische Musik"],
      ["Straßenmusiker spielen im Hintergrund einer Szene.", "Musik aus der Filmwelt (Source Music)"], ["Streicher steigern die Spannung vor dem Angriff.", "Filmscore (Underscoring)"]],
      "Der Unterschied liegt darin, ob die Figuren die Musik hören können.")
tf("Ein Filmscore ist die komponierte Musik, die eigens für den Film geschrieben wird.", True, "Dazu zählen Themen, Leitmotive und Untermalung einzelner Szenen.")
mc("Was ist ein Leitmotiv im Film?", ["ein Thema, das einer Figur, einem Ort oder einer Idee zugeordnet ist und wiederkehrt", "ein einmaliger Knall", "ein Stummfilm", "ein Schnitt"], 0,
   "Beispiele: Der „Imperial March“ für Darth Vader in „Star Wars“ oder das Thema der Gemeinschaft in „Der Herr der Ringe“.")
mc("Wer komponierte die Musik zu „Star Wars“ (1977)?", ["John Williams", "Hans Zimmer", "Ennio Morricone", "Howard Shore"], 0,
   "Williams nutzte ein großes Orchester und viele Leitmotive.")
mc("Welcher deutsche Komponist schrieb u. a. die Filmmusik zu „Der König der Löwen“, „Fluch der Karibik“ und „Inception“?", ["Hans Zimmer", "Joseph Haydn", "Ludwig van Beethoven", "Karlheinz Stockhausen"], 0,
   "Zimmer wurde 1957 in Frankfurt am Main geboren und nutzt oft Synthesizer zusammen mit Orchester.")
mc("Für welche Art Filme wurde Ennio Morricone besonders bekannt?", ["Italowestern wie „Spiel mir das Lied vom Tod“", "Zeichentrickfilme mit Tieren", "Dokumentationen über Vögel", "Stummfilme aus Frankreich"], 0,
   "Seine Musik nutzte ungewöhnliche Klänge wie Pfeifen, E-Gitarre, Peitschenknall und Chor.")
mc("Von wem stammt die Musik zu „Der weiße Hai“ mit den zwei tiefen, immer schneller werdenden Tönen?", ["von John Williams", "von Hans Zimmer", "von Mozart", "von Bach"], 0,
   "Das Ostinato aus zwei im Halbton benachbarten Tönen erzeugt Spannung. Man hört die Gefahr, bevor man sie sieht.")
mc("Welche Wirkung hat ein Ostinato mit immer schnellerem Tempo?", ["steigende Spannung und Bedrohung", "Entspannung", "Langeweile", "Heiterkeit"], 0, "Das Gehör erwartet etwas. Tempo und Lautstärke steigern die Unruhe.")
mc("Welche Besonderheit hatte die Musik der Duschszene in Hitchcocks „Psycho“ (1960)?", ["Sie bestand nur aus Streichern mit schrillen, stechenden Klängen.", "Sie bestand nur aus Pop-Songs.", "Es gab gar keine Musik im Film.", "Es spielte ein Blasorchester."], 0,
   "Bernard Herrmann zeigte, wie wirkungsvoll ein reduzierter Streicherklang sein kann.")
match("Ordne die Filmkomponisten ihren bekannten Werken zu.", [["John Williams", "Star Wars"], ["Hans Zimmer", "Der König der Löwen"], ["Howard Shore", "Der Herr der Ringe"], ["Ennio Morricone", "Spiel mir das Lied vom Tod"]],
      "Jeder Komponist hat einen eigenen Klang.")
mc("Was bedeutet „Underscoring“?", ["unauffällige musikalische Untermalung einer Szene, oft unter Dialogen", "lautes Solo in der Mitte", "Musik nach dem Abspann", "das Weglassen von Bildern"], 0,
   "Underscoring wirkt oft unbewusst auf die Stimmung.")
mc("Was ist ein „Stinger“?", ["ein kurzer, lauter Akkord oder Schlag, der einen Schreck verstärkt", "ein sanftes Wiegenlied", "ein Abspannlied", "eine Pause"], 0, "Er unterstreicht plötzliche Ereignisse, z. B. im Horrorfilm.")
mc("Was versteht man unter „Mickey-Mousing“?", ["Die Musik folgt den Bewegungen im Bild sehr genau, z. B. ein Ton pro Schritt.", "Musik nur für Kinder", "Musik von Maus-Figuren", "Musik, die ganz fehlt"], 0,
   "Der Name stammt von frühen Zeichentrickfilmen mit Micky Maus. Heute wird das Verfahren auch im Realfilm bewusst oder humorvoll genutzt.")
mc("Wie nennt man es, wenn die Musik das Bild verstärkt und die gleiche Stimmung ausdrückt wie die Handlung?", ["Paraphrasierung", "Polarisierung", "Kontrapunktierung", "Modulation"], 0,
   "Beispiel: Zu einer traurigen Szene erklingt traurige Musik. Das Bild und die Musik sagen dasselbe.")
mc("Wie nennt man es, wenn die Musik einen Gegensatz zum Bild bildet, z. B. fröhliche Musik bei einer grausamen Szene?", ["Polarisierung (Kontrast)", "Paraphrasierung", "Modulation", "Imitation"], 0,
   "Gegensätze machen die Szene oft noch eindringlicher oder ironisch.")
mc("Was bedeutet Kontrapunktierung zwischen Bild und Ton?", ["Die Musik bringt eine eigene, zusätzliche Bedeutung ein, die im Bild nicht zu sehen ist.", "Die Musik wiederholt das Bild genau.", "Die Musik schweigt.", "Die Musik wird gedämpft."], 0,
   "Zum Beispiel kann ein Leitmotiv eine Gefahr ankündigen, bevor sie im Bild sichtbar ist.")
match("Ordne die Formen der Bild-Ton-Beziehung zu.", [["Paraphrasierung", "Musik verstärkt die Stimmung des Bildes"], ["Polarisierung", "Musik steht im Gegensatz zum Bild"],
      ["Kontrapunktierung", "Musik bringt zusätzliche Bedeutung ein"], ["Mickey-Mousing", "Musik folgt jeder Bewegung genau"]], "Mit diesen Begriffen beschreibt man das Zusammenspiel.")
tf("Stille kann in einem Film ein wirkungsvolles Gestaltungsmittel sein.", True, "Wenn die Musik plötzlich aussetzt, steigt die Aufmerksamkeit. Auch Stille bedeutet Gestaltung.")
mc("Welche Wirkung hat langsame, tiefe Streichermusik in einer Szene?", ["ernst, düster, spannungsvoll", "heiter und leicht", "sportlich", "komisch"], 0, "Tempo, Lage und Klangfarbe prägen den Eindruck.")
mc("Wie kann eine Filmszene mit schnellen Streichern, hohen Tönen und steigender Lautstärke wirken?", ["hektisch, bedrohlich", "ruhig", "gemütlich", "langweilig"], 0,
   "Hohe Töne und schnelle Bewegungen wirken schnell nervös.")
mc("Welche Instrumente werden oft für Heldenthemen in Abenteuerfilmen genutzt?", ["Blechbläser und Pauken", "nur Blockflöte", "ein Chor ohne Instrumente", "ein einzelnes Cembalo"], 0, "Sie wirken kraftvoll und festlich.")
mc("Wie lässt sich eine romantische Szene typischerweise musikalisch gestalten?", ["mit weichen Streichern, ruhiger Melodie und Dur oder sanfter Moll", "mit wildem Schlagzeug", "mit schreienden Gitarren", "mit lauten Sirenen"], 0,
   "Weiche Klänge unterstützen Nähe und Gefühl.")
mc("Welche Aufgabe hat Filmmusik für den Ort und die Zeit der Handlung?", ["Sie kann Region, Epoche oder Kultur andeuten, z. B. mit typischen Instrumenten.", "Gar keine.", "Sie ändert den Drehort.", "Sie ersetzt das Kostüm."], 0,
   "Beispiel: Dudelsack für Schottland oder Sitar für Indien. Man nennt das Lokalkolorit.")
mc("Was ist ein Synthesizer?", ["ein elektronisches Instrument, das Klänge erzeugt", "ein Streichinstrument", "ein Blasinstrument aus Holz", "ein Taktstock"], 0,
   "Synthesizer prägten Filmmusik seit den 1980er-Jahren, z. B. bei Vangelis („Blade Runner“) und später bei Hans Zimmer.")
mc("Was bedeutet „Sounddesign“ im Film?", ["Gestaltung von Geräuschen und Klangeffekten, die oft mit der Musik verschmelzen", "Gestaltung des Kinosaals", "Notenschrift", "Wahl der Kostüme"], 0,
   "Moderne Filmmusik und Sounddesign sind oft kaum zu trennen.")
mc("Wer legt zusammen mit der Regie fest, an welchen Stellen Musik einsetzt („Spotting“)?", ["Regie, Komponist und Musikabteilung gemeinsam", "der Hausmeister", "das Publikum", "der Kameramann allein"], 0,
   "Beim Spotting wird entschieden, wo Musik hilft und wo Stille besser wirkt.")
order("Ordne den Weg von der Idee zur Filmmusik.", ["Film ansehen und Spotting festlegen", "Themen und Klangwelt entwerfen", "Szenen vertonen (komponieren)", "Musik mit Orchester oder Sounds aufnehmen", "Musik im Film mischen"],
      "In der Praxis wird dies oft mehrfach wiederholt und angepasst.")
mc("Was ist eine Tonmischung (Mix)?", ["das Abstimmen von Dialogen, Geräuschen und Musik in der Lautstärke", "das Schneiden von Bildern", "das Schreiben der Noten", "das Anfertigen der Kostüme"], 0,
   "So bleiben Sprache und Musik gut verständlich.")
mc("Was ist ein Filmorchester wie das „Deutsche Filmorchester Babelsberg“?", ["ein Orchester, das auf Filmaufnahmen spezialisiert ist", "ein Orchester nur für Kinder", "ein Orchester nur für Konzerte im Freien", "ein Orchester ohne Dirigent"], 0,
   "Solche Orchester nehmen im Studio Musik zum Film auf, während der Film läuft.")
mc("Was ist ein Click-Track?", ["ein Taktgeber im Kopfhörer, damit die Musik genau zum Film passt", "ein Kameraklick", "ein Pausenzeichen", "ein Programmheft"], 0,
   "Der Dirigent hört Klicks im Tempo des Films und sorgt dafür, dass Musik und Szene zusammenpassen.")
tf("Dieselbe Szene kann mit verschiedener Musik völlig verschieden wirken.", True, "Ein Experiment: Stelle eine Szene mit traurigem und mit fröhlichem Ton nebeneinander und vergleiche.")
mc("Wie kannst du die Wirkung von Filmmusik am besten untersuchen?", ["Dieselbe Szene mit Ton, ohne Ton und mit anderer Musik vergleichen.", "Nur den Namen des Films lesen.", "Nur das Filmplakat ansehen.", "Den Film schneller abspielen."], 0,
   "So wird die Wirkung der Musik deutlich.")
mc("Welche Parameter beschreibt man bei einer Filmmusikanalyse?", ["Tempo, Dynamik, Instrumente, Tonlage, Rhythmus, Melodie", "Länge der Kinokarte", "Größe des Plakats", "Preis des Films"], 0,
   "Die Parameter beschreiben, wie Wirkung entsteht.")
mc("Was versteht man unter „Temp Track“?", ["vorläufige Musik, die beim Schnitt eingesetzt wird, bevor die eigentliche Musik komponiert ist", "ein schneller Film", "der Titel des Hauptsongs", "ein Musikinstrument"], 0,
   "Sie hilft, Stimmung und Tempo für den Komponisten sichtbar zu machen.")
mc("Welche Aufgabe hat der Titelsong in einem Film?", ["Er prägt Wiedererkennung und kann den Film bekannt machen.", "Er ersetzt die Handlung.", "Er läuft nur in der Pause.", "Er ist immer instrumental."], 0,
   "Beispiele sind bekannte Songs zu Abspann und Vorspann.")
tf("Zum Vertonen einer Filmszene kann man auch Apps oder Programme zur Musikproduktion nutzen.", True, "Digitale Hilfsmittel erlauben Loops, virtuelle Instrumente und genaues Anpassen an Schnitte.")
order("Ordne die Schritte, um eine kurze Filmszene selbst zu vertonen.", ["Szene ansehen und Stimmung festlegen", "wichtige Momente (Schnitte, Wendepunkte) markieren", "Klänge und Instrumente auswählen", "Musik zur Szene aufnehmen oder programmieren", "Ergebnis prüfen und verbessern"],
      "Gute Vertonung entsteht durch Ausprobieren und Hören.")
short("Wie nennt man die eigens für einen Film komponierte Musik (englisches Wort)?", ["Score", "Filmscore", "Film-Score", "Film Score"], "Der Score unterscheidet sich vom Soundtrack, der alle Songs und Musikstücke des Films umfassen kann.")
mc("Was bedeutet „Abspann“ bei einem Film?", ["die Namen der Mitwirkenden am Ende, oft mit Musik", "der erste Satz des Films", "die Werbung vor dem Film", "der Titel auf dem Plakat"], 0,
   "Im Abspann (Credits) läuft oft ein Titelsong oder eine Zusammenfassung der Filmmusik. Auch die Komponisten werden dort genannt.")
mc("Welche Klänge setzt man in Horrorfilmen häufig ein, um Unbehagen zu erzeugen?", ["hohe, dissonante Streicher, Cluster und plötzliche Pausen", "fröhliche Volkslieder", "Märsche in Dur", "Kinderchöre in C-Dur"], 0,
   "Dissonanzen und unvorhersehbare Wechsel halten die Zuschauer in Anspannung.")
cloze("Musik, die nur das Publikum hört, nennt man ___ Musik; Musik, die auch die Figuren hören, nennt man ___ Musik.", [["nicht-diegetische", "nichtdiegetische", "nicht diegetische"], ["diegetische"]], "Der Unterschied betrifft die Filmwelt.")
cloze("Ein ___ ist ein wiederkehrendes musikalisches Thema für eine Figur, wie der Imperial March für ___ in „Star Wars“.", [["Leitmotiv"], ["Darth Vader", "Vader"]], "Das Motiv erinnert das Publikum an die Figur und kann ihr Erscheinen ankündigen.")
free("Beschreibe in vier bis fünf Sätzen, wie Musik in einer Filmszene deiner Wahl wirkt. Nenne mindestens zwei musikalische Mittel und eine Funktion der Musik.",
     "In „Der weiße Hai“ kündigen zwei tiefe Töne im Wechsel das Auftauchen des Hais an. Das Tempo wird immer schneller und die Lautstärke wächst, deshalb steigt die Spannung. "
     "Musik und Bild bilden eine Einheit, und das Publikum weiß schon vor dem Angriff, dass Gefahr droht. Das Motiv ist ein Leitmotiv und erfüllt die Funktion, Spannung aufzubauen.",
     ["Film und Szene sinnvoll gewählt", "mindestens zwei musikalische Mittel genannt", "Funktion der Musik erklärt"])
# <<< t10

# 0.1.53: Notennamen lesen (Klassenbuch). Notenbilder: noten_<v|b><Stufe>[k|b], Stufe 00 = tiefster gezeichneter Ton
def notenbild(clef, step, acc=""):
    """Bildname. step 0 = unterste Linie, 1 = erster Zwischenraum … (Hilfslinien: kleiner 0, größer 8)."""
    return f"noten_{clef}{step + 4:02d}{acc}"


STAMM = "CDEFGAH"
LAGE = {-2: "auf der ersten Hilfslinie unter dem System", -1: "direkt unter der untersten Linie",
        0: "auf der untersten Linie", 1: "im ersten Zwischenraum von unten", 2: "auf der zweiten Linie von unten",
        3: "im zweiten Zwischenraum von unten", 4: "auf der mittleren Linie", 5: "im dritten Zwischenraum von unten",
        6: "auf der vierten Linie von unten", 7: "im obersten Zwischenraum", 8: "auf der obersten Linie",
        9: "direkt über der obersten Linie", 10: "auf der ersten Hilfslinie über dem System"}


def notenname(clef, step):
    """Stammton ohne Oktave: Violinschlüssel unterste Linie e', Bassschlüssel G."""
    return STAMM[(step + (2 if clef == "v" else 4)) % 7]


SCHL = {"v": "Violinschlüssel", "b": "Bassschlüssel"}
MERK = {"v": "Im Violinschlüssel liegt das g' auf der zweiten Linie von unten. Zähle von dort weiter.",
        "b": "Im Bassschlüssel liegt das f auf der vierten Linie von unten. Zähle von dort weiter."}


def note_short(clef, step):
    n = notenname(clef, step)
    short(f"Wie heißt diese Note im {SCHL[clef]}? (nur der Buchstabe)", [n], f"Die Note liegt {LAGE[step]}. Im {SCHL[clef]} ist das ein {n}.", MERK[clef], strict=True)
    T[-1]["image"] = notenbild(clef, step)


def note_mc(clef, step):
    n = notenname(clef, step)
    i = STAMM.index(n)
    mc(f"Wie heißt diese Note im {SCHL[clef]}?", [n, STAMM[(i + 1) % 7], STAMM[(i - 1) % 7], STAMM[(i + 3) % 7]], 0,
       f"Die Note liegt {LAGE[step]}. Im {SCHL[clef]} ist das ein {n}.", MERK[clef])
    T[-1]["image"] = notenbild(clef, step)


topic("notennamen")
mc("Wie heißt die Note auf der untersten Linie im Violinschlüssel?", ["e'", "g'", "f'", "c'"], 0, "Die unterste Linie im Violinschlüssel ist das e' (eingestrichenes e). Die fünf Linien heißen von unten e', g', h', d'', f''.", "Zähle vom g' auf der zweiten Linie zwei Töne abwärts.")
T[-1]["image"] = notenbild("v", 0)
for _s in (2, 3, 6, 7, 1):
    note_short("v", _s)
for _s in (4, 5, 8, -2):
    note_mc("v", _s)
for _s in (9, 10):
    note_short("v", _s)
for _s in (0, 2, 4, 6):
    note_short("b", _s)
for _s in (1, 3, 8, 10):
    note_mc("b", _s)
order("Ordne die Stammtöne aufwärts, beginne mit C.", ["C", "D", "E", "F", "G", "A", "H"], "Die sieben Stammtöne heißen C, D, E, F, G, A, H. Danach beginnt es wieder mit C.", "Nach dem G geht es wieder mit A los, dann kommt das H.")
order("Ordne die Linien im Violinschlüssel von unten nach oben.", ["E", "G", "H", "D", "F"], "Merksatz: Es geht hurtig durch Fleiß.", "Merksatz: Es geht hurtig durch Fleiß.")
order("Ordne die Zwischenräume im Violinschlüssel von unten nach oben.", ["F", "A", "C", "E"], "Die Zwischenräume heißen F, A, C, E. Das ergibt das englische Wort face (Gesicht).", "Es ergibt ein englisches Wort für Gesicht.")
order("Ordne die Linien im Bassschlüssel von unten nach oben.", ["G", "H", "D", "F", "A"], "Die Linien im Bassschlüssel heißen G, H, d, f, a.", "Von Linie zu Linie wird immer ein Ton übersprungen.")
short("Welcher Ton liegt im Violinschlüssel auf der Linie, um die sich der Schlüssel windet? (nur der Buchstabe)", ["G"], "Der Violinschlüssel heißt auch G-Schlüssel, weil er die Linie des g' zeigt.", "Der Schlüssel hat noch einen zweiten Namen mit diesem Buchstaben.", strict=True)
short("Welcher Ton liegt im Bassschlüssel zwischen den beiden Punkten? (nur der Buchstabe)", ["F"], "Der Bassschlüssel heißt auch F-Schlüssel. Die Punkte umrahmen die Linie des kleinen f.", "Der Schlüssel hat noch einen zweiten Namen mit diesem Buchstaben.", strict=True)
match("Ordne den Schlüsseln ihren zweiten Namen zu.", [["Violinschlüssel", "G-Schlüssel"], ["Bassschlüssel", "F-Schlüssel"]], "Der Schlüssel legt fest, auf welcher Linie das g' oder das f liegt.", "Der Violinschlüssel windet sich um die zweite Linie.")
mc("Wozu braucht man Hilfslinien?", ["für Noten, die über oder unter das Notensystem hinausgehen", "um den Takt zu zeigen", "um die Lautstärke anzugeben", "um Fehler durchzustreichen"], 0, "Ein Notensystem hat nur fünf Linien. Für höhere und tiefere Töne ergänzt man kurze Linien.", "Fünf Linien reichen nicht für alle Töne.")
mc("Wo liegt das c' (eingestrichenes c) im Violinschlüssel?", ["auf der ersten Hilfslinie unter dem System", "auf der mittleren Linie", "im obersten Zwischenraum", "auf der obersten Linie"], 0, "Das c' liegt knapp unter dem Violinsystem und knapp über dem Basssystem, genau dazwischen.", "Es liegt tiefer als das e' auf der untersten Linie.")
tf("Das c' liegt im Bassschlüssel auf der ersten Hilfslinie über dem System.", True, "Richtig. Im Violinschlüssel liegt derselbe Ton auf der ersten Hilfslinie darunter.", "Zähle vom f auf der vierten Linie weiter: g, a, h, c'.")
short("Aus wie vielen Linien besteht ein Notensystem?", ["5", "fünf"], "Fünf Linien und vier Zwischenräume.", "So viele Finger hat eine Hand.")
match("Was bewirken die Vorzeichen?", [["Kreuz (♯)", "einen Halbton höher"], ["b (♭)", "einen Halbton tiefer"], ["Auflösungszeichen (♮)", "hebt das Vorzeichen auf"]], "Das Vorzeichen steht vor der Note auf derselben Höhe.", "Ein Kreuz erhöht.")
for _n, _k, _b in (("C", "cis", "ces"), ("D", "dis", "des"), ("F", "fis", "fes"), ("G", "gis", "ges")):
    short(f"Wie heißt der Ton {_n} mit einem Kreuz (♯)?", [_k], f"Ein Kreuz erhöht um einen Halbton, an den Namen kommt -is: {_n} wird zu {_k}.", "Hänge an den Stammton die Silbe für „erhöht“ an.", strict=True)
short("Wie heißt der Ton H mit einem b (♭)?", ["b"], "Die Ausnahme: Das erniedrigte H heißt im Deutschen einfach B, nicht „hes“.", "Es ist eine Ausnahme und nur ein Buchstabe.", strict=True)
short("Wie heißt der Ton E mit einem b (♭)?", ["es"], "Bei Vokalen fällt das e der Silbe weg: Es statt „ees“.", "Nur zwei Buchstaben.", strict=True)
short("Wie heißt der Ton A mit einem b (♭)?", ["as"], "Bei Vokalen fällt das e der Silbe weg: As statt „aes“.", "Nur zwei Buchstaben.", strict=True)
short("Wie heißt der Ton D mit einem b (♭)?", ["des"], "Ein b erniedrigt um einen Halbton, an den Namen kommt -es.", "Hänge -es an.", strict=True)
for _s, _a, _n, _e in ((1, "k", "fis", "F mit Kreuz: fis"), (5, "k", "cis", "C mit Kreuz: cis"), (4, "b", "b", "H mit b heißt B, das ist die Ausnahme")):
    short("Wie heißt diese Note mit Vorzeichen im Violinschlüssel?", [_n], f"Die Note liegt {LAGE[_s]}. {_e}.", "Bestimme erst den Stammton, dann das Vorzeichen.", strict=True)
    T[-1]["image"] = notenbild("v", _s, _a)
mc("Welche beiden Namen gehören auf dem Klavier zur selben schwarzen Taste?", ["fis und ges", "fis und as", "cis und es", "gis und b"], 0, "Fis liegt einen Halbton über F, Ges einen Halbton unter G: dieselbe Taste. Man nennt das enharmonische Verwechslung.", "Die Taste liegt zwischen F und G.")
multi("Zwischen welchen Stammtönen liegt nur ein Halbton, also keine schwarze Taste?", ["E und F", "H und C", "C und D", "F und G", "A und H"], [0, 1], "Zwischen E und F sowie H und C gibt es auf dem Klavier keine schwarze Taste.", "Stell dir die Klaviatur vor: Wo fehlt die schwarze Taste?")
mc("Wie heißt ein Ton, der acht Tonstufen höher denselben Namen trägt?", ["Oktave", "Terz", "Quinte", "Sekunde"], 0, "Von c' bis c'' ist es eine Oktave. Beide Töne heißen C.", "octo ist lateinisch und heißt acht.")
match("Ordne die Schreibweise der Oktavlage zu.", [["C", "großes C"], ["c", "kleines c"], ["c'", "eingestrichenes c"], ["c''", "zweigestrichenes c"]], "Jeder Strich bedeutet eine Oktave höher.", "Zähle die Striche.")

multi("Welche Namen gehören zu Linien im Violinschlüssel?", ["E", "G", "H", "A", "C"], [0, 1, 2], "Auf den Linien stehen E, G, H, D, F. A und C liegen in den Zwischenräumen.", "Denke an den Merksatz „Es geht hurtig durch Fleiß“.")
cloze("Der Notenschlüssel für tiefe Töne heißt ___.", [["Bassschlüssel", "Bass-Schlüssel", "F-Schlüssel"]], "Im Bassschlüssel schreibt man zum Beispiel Kontrabass, Tuba und die linke Hand am Klavier.", "Er heißt wie eine tiefe Männerstimme.")
free("Erkläre, wie du den Namen einer unbekannten Note im Violinschlüssel herausfindest.", "Ich schaue zuerst auf den Schlüssel. Der Violinschlüssel zeigt mir das g' auf der zweiten Linie. Von dort zähle ich Linie, Zwischenraum, Linie weiter und sage dabei die Stammtöne: g, a, h, c, d. Steht ein Vorzeichen davor, ändere ich den Namen, zum Beispiel f zu fis.", ["Der Schlüssel als Ausgangspunkt ist genannt.", "Linien und Zwischenräume werden abwechselnd gezählt.", "Vorzeichen sind erwähnt."])


def main(out):
    pack = {"subject": "musik", "version": 1, "title": "Musik Klasse 5 bis 10 (Gymnasium Thüringen)",
            "source": "Lehrplan Musik Gymnasium Thüringen, Klassenstufen 5–10 (Entwurf 2026), Abschnitte 2.2 (Klasse 7/8), 2.3 (Klasse 9) und 2.4 (Klasse 10)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/musik.json")
