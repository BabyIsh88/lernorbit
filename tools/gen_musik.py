"""Erzeugt mathewelt/backend/mathewelt/packs/musik.json (Musik, Gymnasium Thüringen, Klasse 7/8).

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


def main(out):
    pack = {"subject": "musik", "version": 1, "title": "Musik Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Musik Gymnasium Thüringen, Klassenstufen 5–10 (Entwurf 2026), Abschnitt 2.2 Klassenstufe 7/8",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/musik.json")
