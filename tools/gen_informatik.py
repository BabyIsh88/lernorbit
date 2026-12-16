"""Erzeugt mathewelt/backend/mathewelt/packs/informatik.json (Informatik Gymnasium Thüringen, Wahlpflicht Klasse 9/10).

Aufruf: python tools/gen_informatik.py mathewelt/backend/mathewelt/packs/informatik.json

Programmausschnitte stehen als Text (Feld text, wird mit Zeilenumbrüchen angezeigt) über der Frage.
Die Ausgaben der Python-Ausschnitte, die SQL-Ergebnisse, Umrechnungen, Wahrheitswerte und
Caesar-Texte rechnet dieses Skript selbst aus, damit die hinterlegten Lösungen sicher stimmen.
Antworten mit Ziffer vorn und Buchstaben dahinter (z. B. „3F“) bekommen exact=True, sonst würde
die Prüfung „3“ als Zahl mit fehlender Einheit gelten lassen.
"""
import contextlib
import io
import json
import re
import sqlite3
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", text=None, **kw):
    cur["n"] += 1
    t = {"id": f"inf-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


_NUMBER = re.compile(r"-?\d+(?:[.,]\d+)?")


def _safe(a):
    """Zahl + Text (z. B. „1A“, „1 2“) würde auch die Zahl allein gelten lassen: dann exact nutzen."""
    a = a.strip()
    ok = _NUMBER.fullmatch(a) or re.fullmatch(r"-?\d+(?:[.,]\d+)?\s+[A-Za-zÄÖÜäöü/]+", a) or not re.match(r"-?\d", a)
    assert ok, f"unsichere Antwort {a!r}: exact=True nutzen"


def short(q, answers, explain, hint="", text=None, exact=False):
    if exact:
        add("short", q, explain, hint, text, answers=answers, exact=True)
    else:
        for a in answers:
            _safe(a)
        add("short", q, explain, hint, text, answers=answers)


def calc(q, answer, explain, hint="", text=None):
    """Rechenaufgabe: answer wie „16 s“, die Zahl allein gilt auch."""
    add("short", q, explain, hint, text, answers=[answer], strict=True)


def cloze(q, gaps, explain, hint="", text=None, exact=False):
    if not exact:
        for g in gaps:
            for a in g:
                _safe(a)
    kw = {"exact": True} if exact else {}
    add("cloze", q, explain, hint, text, gaps=gaps, **kw)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint="", text=None):
    add("order", q, explain, hint, text, items=items)


def free(q, model, criteria, text=None):
    cur["n"] += 1
    t = {"id": f"inf-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
         "model": model, "criteria": criteria}
    if text:
        t["text"] = text
    T.append(t)


# ------------------------------------------------------------------ Rechen-Helfer


def run(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().rstrip("\n")


def out(q, code, explain, hint="", also=(), pick="all"):
    """Ausgabe eines Python-Ausschnitts vorhersagen. pick: all (einzeilig), last (letzte Zeile), count (Zeilen)."""
    res = run(code)
    lines = res.split("\n")
    if pick == "last":
        ans = lines[-1]
    elif pick == "count":
        ans = str(len(lines))
    else:
        assert len(lines) == 1, (q, res)
        ans = res
    short(q, [ans, *also], explain, hint, text=code)
    return ans


def boolwert(v):
    return ["1", "wahr", "true"] if v else ["0", "falsch", "false"]


def hexvar(h):
    return list(dict.fromkeys([h.upper(), h.lower(), "0x" + h.upper(), "0x" + h.lower()]))


def caesar(s, k):
    r = ""
    for ch in s.upper():
        r += chr((ord(ch) - 65 + k) % 26 + 65) if ch.isalpha() else ch
    return r


def casevar(s):
    return [s.upper(), s.lower(), s.capitalize()]


TOPICS = [
    {"id": "algorithmen", "name": "Algorithmen und Kontrollstrukturen", "grade": "9/10"},
    {"id": "variablen", "name": "Variablen, Datentypen und Fehlersuche", "grade": "9/10"},
    {"id": "zahlensysteme", "name": "Binär- und Hexadezimalzahlen", "grade": "9/10"},
    {"id": "logik", "name": "Logik und Boolesche Ausdrücke", "grade": "9/10"},
    {"id": "information", "name": "Information, Codierung und Kompression", "grade": "9/10"},
    {"id": "datenbanken", "name": "Datenbanken und SQL", "grade": "9/10"},
    {"id": "netzwerke", "name": "Netzwerke und Internetprotokolle", "grade": "9/10"},
    {"id": "verschluesselung", "name": "Verschlüsselung und Kryptologie", "grade": "9/10"},
    {"id": "sicherheit", "name": "Datenschutz und IT-Sicherheit", "grade": "9/10"},
    {"id": "modellierung", "name": "Modellierung: Objekte, Klassen und Automaten", "grade": "9/10"},
]

# ------------------------------------------------------------------ Algorithmen
topic("algorithmen")
mc("Was ist ein Algorithmus?",
   ["eine eindeutige, endliche Folge von ausführbaren Schritten zur Lösung eines Problems",
    "ein besonders schneller Computer", "ein Fehler in einem Programm", "eine Programmiersprache"], 0,
   "Ein Algorithmus ist eine Handlungsvorschrift. Er muss nicht am Computer laufen, auch ein Kochrezept ähnelt einem Algorithmus.")
match("Ordne jeder Eigenschaft eines Algorithmus ihre Bedeutung zu.",
      [["endlich", "Die Beschreibung ist endlich lang und er hält nach endlich vielen Schritten an."],
       ["eindeutig", "Nach jedem Schritt ist klar, welcher Schritt als Nächstes kommt."],
       ["ausführbar", "Jeder Schritt kann vom Ausführenden tatsächlich ausgeführt werden."],
       ["allgemein gültig", "Er löst eine ganze Klasse gleichartiger Probleme, nicht nur einen Einzelfall."]],
      "Diese vier Eigenschaften nennt der Lehrplan. Nur wenn alle erfüllt sind, spricht man von einem Algorithmus.")
mc("Eine Anleitung sagt: „Salze nach Geschmack.“ Welche Eigenschaft eines Algorithmus ist verletzt?",
   ["Eindeutigkeit", "Endlichkeit", "Allgemeingültigkeit", "Ausführbarkeit"], 0,
   "„Nach Geschmack“ lässt offen, wie viel Salz genau gemeint ist. Zwei Personen würden verschieden handeln.")
mc("Eine Anleitung endet mit: „Gehe zurück zu Schritt 1.“ Es gibt keine Abbruchbedingung. Welche Eigenschaft fehlt?",
   ["Endlichkeit (der Ablauf hält nie an)", "Ausführbarkeit", "Allgemeingültigkeit", "Eindeutigkeit"], 0,
   "Ohne Abbruchbedingung läuft die Wiederholung unendlich lange. Das nennt man Endlosschleife.")
mc("Ein Schritt lautet: „Fliege zum Mond und zurück.“ Welche Eigenschaft ist für einen Schüler als Ausführenden verletzt?",
   ["Ausführbarkeit", "Endlichkeit", "Eindeutigkeit", "Allgemeingültigkeit"], 0,
   "Jeder Schritt muss vom Ausführenden auch wirklich erledigt werden können.")
mc("Ein Programm kann nur die Summe von 3 und 4 berechnen, keine anderen Zahlen. Welche Eigenschaft fehlt ihm?",
   ["Allgemeingültigkeit", "Endlichkeit", "Eindeutigkeit", "Ausführbarkeit"], 0,
   "Ein guter Algorithmus löst eine ganze Problemklasse, hier: die Summe beliebiger zwei Zahlen.")
match("Ordne die algorithmischen Grundbausteine zu.",
      [["Sequenz", "Anweisungen werden nacheinander ausgeführt."],
       ["Verzweigung", "Abhängig von einer Bedingung wird der eine oder andere Teil ausgeführt."],
       ["Wiederholung", "Ein Teil wird mehrmals ausgeführt."]],
      "Mit diesen drei Kontrollstrukturen lässt sich jeder Algorithmus aufbauen.")
mc("Welche Kontrollstruktur steckt in „Wenn es regnet, nimm einen Schirm mit, sonst eine Sonnenbrille.“?",
   ["zweiseitige Verzweigung", "Sequenz", "Zählschleife", "Endlosschleife"], 0,
   "„Wenn … sonst …“ ist eine zweiseitige Verzweigung (if … else).")
mc("Welche Kontrollstruktur passt zu „Rühre so lange, bis der Teig glatt ist.“?",
   ["bedingte Wiederholung", "einseitige Verzweigung", "Sequenz", "Zählschleife mit fester Anzahl"], 0,
   "Wie oft gerührt wird, steht vorher nicht fest. Es hängt von einer Bedingung ab.")
mc("Welche Kontrollstruktur passt zu „Mache 10 Liegestütze.“?",
   ["Zählschleife (Wiederholung mit fester Anzahl)", "Verzweigung", "bedingte Wiederholung mit unbekannter Anzahl",
    "Sequenz ohne Wiederholung"], 0,
   "Die Anzahl der Wiederholungen steht vorher fest. In Python schreibt man dafür for i in range(10).")
out("Was gibt das Programm aus?", "x = 3\nx = x + 4\nprint(x)",
    "Zuerst ist x = 3, dann wird x um 4 erhöht: 3 + 4 = 7.", "Gehe Zeile für Zeile vor.")
out("Was gibt das Programm aus?", "a = 5\nb = 2\na = a * b\nb = a - b\nprint(b)",
    "a wird 5 · 2 = 10. Dann ist b = 10 − 2 = 8.", "Notiere nach jeder Zeile die Werte von a und b.")
out("Was gibt das Programm aus?", "s = 0\nfor i in range(1, 5):\n    s = s + i\nprint(s)",
    "range(1, 5) liefert 1, 2, 3, 4 (die 5 nicht). 1 + 2 + 3 + 4 = 10.", "range(1, 5) endet vor der 5.")
out("Was gibt das Programm aus?", "z = 0\nfor i in range(6):\n    z = z + 2\nprint(z)",
    "range(6) läuft sechsmal (0 bis 5). Jedes Mal kommen 2 dazu: 6 · 2 = 12.", "Wie oft läuft die Schleife?")
out("Wie viele Zeilen gibt das Programm aus?", "for i in range(3, 9):\n    print(i)",
    "range(3, 9) liefert 3, 4, 5, 6, 7, 8. Das sind 6 Zahlen.", "Die obere Grenze 9 gehört nicht dazu.", pick="count")
out("Welche Zahl gibt das Programm als Letztes aus?", "for i in range(0, 20, 5):\n    print(i)",
    "Die Schrittweite ist 5: 0, 5, 10, 15. Die 20 gehört nicht mehr dazu.", "Der dritte Wert in range ist die Schrittweite.", pick="last")
out("Was gibt das Programm aus?", "n = 7\nif n % 2 == 0:\n    print(\"gerade\")\nelse:\n    print(\"ungerade\")",
    "7 % 2 ist der Rest von 7 : 2, also 1. Die Bedingung ist falsch, deshalb läuft der else-Teil.",
    "% berechnet den Rest bei der Division.")
out("Was gibt das Programm aus?", "temp = 18\nif temp > 25:\n    print(\"warm\")\nelif temp > 15:\n    print(\"mild\")\nelse:\n    print(\"kalt\")",
    "18 ist nicht größer als 25, aber größer als 15. Also wird „mild“ ausgegeben.",
    "Die Bedingungen werden von oben nach unten geprüft. Die erste wahre gewinnt.")
out("Was gibt das Programm aus?", "punkte = 15\nif punkte >= 15:\n    print(\"bestanden\")\nelse:\n    print(\"nicht bestanden\")",
    ">= bedeutet „größer oder gleich“. 15 >= 15 ist wahr.", "Achte auf das Gleichheitszeichen in >=.")
out("Was gibt das Programm aus?", "x = 1\nwhile x < 50:\n    x = x * 3\nprint(x)",
    "x wird 3, 9, 27, 81. Bei 81 ist x < 50 falsch, die Schleife endet. Ausgegeben wird 81.",
    "Die Bedingung wird erst geprüft, wenn ein Durchlauf fertig ist.")
out("Was gibt das Programm aus?", "k = 100\nanzahl = 0\nwhile k > 1:\n    k = k // 2\n    anzahl = anzahl + 1\nprint(anzahl)",
    "k wird 50, 25, 12, 6, 3, 1. Das sind 6 Halbierungen.", "// ist die ganzzahlige Division.")
out("Was gibt das Programm aus?", "wort = \"\"\nfor buchstabe in \"ABC\":\n    wort = buchstabe + wort\nprint(wort)",
    "Jeder neue Buchstabe wird vorn angefügt: A, dann BA, dann CBA. So dreht man einen Text um.",
    "Der neue Buchstabe kommt vor das bisherige Wort.")
out("Was gibt das Programm aus?", "zahlen = [4, 9, 2, 7]\ngroesste = zahlen[0]\nfor z in zahlen:\n    if z > groesste:\n        groesste = z\nprint(groesste)",
    "Das ist die Suche nach dem Maximum: Jede Zahl wird mit dem bisher größten Wert verglichen. Das Maximum ist 9.",
    "Der Merker groesste wird nur größer, nie kleiner.")
out("Was gibt das Programm aus?", "zahlen = [3, 8, 5, 8, 1]\nzaehler = 0\nfor z in zahlen:\n    if z == 8:\n        zaehler = zaehler + 1\nprint(zaehler)",
    "Die 8 kommt zweimal in der Liste vor. Der Zähler wird nur bei z == 8 erhöht.", "Zähle, wie oft die Bedingung wahr ist.")
out("Was gibt das Programm aus?", "p = 1\nfor i in range(1, 5):\n    p = p * i\nprint(p)",
    "p = 1 · 1 · 2 · 3 · 4 = 24. Das ist 4! (4 Fakultät).", "Hier wird multipliziert, nicht addiert.")
out("Was gibt das Programm aus?", "a = 12\nb = 18\nwhile b != 0:\n    rest = a % b\n    a = b\n    b = rest\nprint(a)",
    "Das ist der euklidische Algorithmus. Er berechnet den größten gemeinsamen Teiler: ggT(12, 18) = 6.",
    "Verfolge a, b und rest in einer Tabelle.")
out("Was gibt das Programm aus?", "summe = 0\nfor i in range(1, 11):\n    if i % 3 == 0:\n        summe = summe + i\nprint(summe)",
    "Durch 3 teilbar sind 3, 6 und 9. Ihre Summe ist 18.", "Nur Zahlen mit Rest 0 bei Division durch 3 zählen.")
out("Was gibt das Programm aus?", "x = 10\nif x > 5:\n    x = x - 5\nif x > 5:\n    x = x - 5\nprint(x)",
    "Nach der ersten Verzweigung ist x = 5. 5 > 5 ist falsch, deshalb bleibt x = 5.",
    "Das sind zwei einzelne if-Anweisungen hintereinander.")
out("Wie oft wird „Hallo“ ausgegeben?", "for i in range(3):\n    for j in range(4):\n        print(\"Hallo\")",
    "Die innere Schleife läuft 4-mal, und das bei jedem der 3 Durchläufe der äußeren: 3 · 4 = 12.",
    "Verschachtelte Schleifen: Anzahlen multiplizieren.", pick="count")
short("Wie heißt eine Wiederholung, deren Bedingung nie falsch wird, sodass das Programm nie anhält?",
      ["Endlosschleife", "Endlos-Schleife", "unendliche Schleife"],
      "Eine Endlosschleife entsteht etwa bei while True ohne break oder wenn die Schleifenvariable nie verändert wird.")
mc("Warum ist dieses Programm fehlerhaft?", ["Die Variable i wird nie verändert, die Schleife endet nie.",
   "print darf nicht in einer Schleife stehen.", "i darf nicht 0 sein.", "while braucht immer eine Zahl dahinter."], 0,
   "In der Schleife fehlt i = i + 1. So bleibt i < 5 immer wahr.", "Was ändert sich bei jedem Durchlauf?",
   text="i = 0\nwhile i < 5:\n    print(i)")
cloze("Ergänze, damit das Programm die Zahlen 1 bis 10 ausgibt: for i in range(1, ___):",
      [["11"]], "Die obere Grenze bei range gehört nicht dazu. Für 10 als letzte Zahl braucht man 11.",
      "range(a, b) endet bei b − 1.")
cloze("In Python steht hinter if, else, for und while ein ___. Die Anweisungen im Block werden ___ (eingerückt).",
      [["Doppelpunkt"], ["eingerückt", "nach rechts eingerückt"]],
      "Python erkennt an der Einrückung, welche Zeilen zum Block gehören.")
mc("Wofür steht in einem Struktogramm ein Dreieck oben in einem Block mit zwei Spalten „ja“ und „nein“?",
   ["eine Verzweigung", "eine Zählschleife", "eine Eingabe", "das Programmende"], 0,
   "Das Dreieck mit der Bedingung teilt den Block in den Ja-Zweig und den Nein-Zweig.")
mc("Welches Symbol steht in einem Programmablaufplan (PAP) für eine Bedingung (Verzweigung)?",
   ["Raute", "Rechteck", "Oval", "Kreis mit Pfeil"], 0,
   "Rauten stehen im PAP für Entscheidungen, Rechtecke für Anweisungen, Ovale für Start und Ende.")
match("Ordne die Begriffe der Python-Schreibweise zu.",
      [["Zählschleife", "for i in range(5):"], ["bedingte Wiederholung", "while x < 5:"],
       ["Verzweigung", "if x < 5:"], ["Ausgabe", "print(x)"]],
      "for wiederholt eine feste Anzahl, while solange die Bedingung gilt, if verzweigt.")
order("Bringe die Phasen des Problemlösens in die richtige Reihenfolge.",
      ["Problem analysieren", "Lösung entwerfen", "Implementieren (programmieren)", "Testen und reflektieren"],
      "Erst verstehen, dann planen, dann umsetzen, dann prüfen. Der Lehrplan nennt Entwerfen, Implementieren, Reflektieren.")
order("Lineare Suche: Bringe die Schritte in die richtige Reihenfolge.",
      ["Beginne beim ersten Element der Liste.", "Vergleiche das Element mit dem gesuchten Wert.",
       "Stimmt es überein, melde den Fund und höre auf.", "Sonst gehe zum nächsten Element und vergleiche erneut.",
       "Ist die Liste zu Ende, melde: nicht gefunden."],
      "Die lineare Suche prüft jedes Element der Reihe nach.")
calc("Eine Liste hat 1000 Einträge. Wie viele Vergleiche braucht die lineare Suche höchstens?", "1000",
     "Im schlechtesten Fall steht der Wert ganz hinten oder fehlt. Dann wird jedes Element einmal verglichen.")
mc("Welche Voraussetzung braucht die binäre Suche?", ["Die Liste muss sortiert sein.", "Die Liste darf nur Zahlen enthalten.",
   "Die Liste muss genau 100 Einträge haben.", "Die Liste muss im Internet gespeichert sein."], 0,
   "Die binäre Suche halbiert den Suchbereich. Das geht nur, wenn man weiß, ob der Wert links oder rechts liegen muss.")
calc("Wie viele Vergleiche braucht die binäre Suche in einer sortierten Liste mit 1024 Einträgen höchstens ungefähr?", "10",
     "Jeder Vergleich halbiert den Bereich: 1024 → 512 → … → 1. Das sind 10 Halbierungen, denn 2¹⁰ = 1024.",
     "Wie oft kann man 1024 halbieren, bis 1 übrig bleibt?")
tf("Ein Algorithmus muss immer am Computer ausgeführt werden.", False,
   "Auch Menschen führen Algorithmen aus, etwa beim schriftlichen Addieren.")
tf("Bei einer while-Schleife kann es vorkommen, dass der Schleifenkörper kein einziges Mal ausgeführt wird.", True,
   "Ist die Bedingung schon am Anfang falsch, wird der Block übersprungen.")
tf("Ein Kochrezept mit genauen Mengen- und Zeitangaben hat Ähnlichkeit mit einem Algorithmus.", True,
   "Es beschreibt eine endliche Folge von Schritten, die zu einem Ergebnis führt.")
tf("Es gibt Probleme, die grundsätzlich von keinem Algorithmus gelöst werden können.", True,
   "Ein bekanntes Beispiel ist das Halteproblem: Kein Programm kann für jedes beliebige Programm sicher entscheiden, ob es irgendwann anhält.")
mc("Beim Bubblesort werden benachbarte Zahlen verglichen und vertauscht, wenn sie falsch herum stehen. Wie sieht [5, 2, 4] nach dem ersten kompletten Durchgang aus?",
   ["[2, 4, 5]", "[2, 5, 4]", "[5, 4, 2]", "[4, 2, 5]"], 0,
   "5 > 2: tauschen → [2, 5, 4]. 5 > 4: tauschen → [2, 4, 5]. Die größte Zahl ist nach hinten „aufgestiegen“.")
multi("Welche Bedingungen sind für x = 6 wahr?", ["x > 5", "x % 2 == 0", "x == 7", "x <= 6", "x != 6"], [0, 1, 3],
      "6 > 5 stimmt, 6 ist gerade, 6 <= 6 stimmt. x == 7 und x != 6 sind falsch.")
mc("Was beschreibt dieser Algorithmus?", ["das Vertauschen der Werte von a und b", "das Addieren von a und b",
   "das Löschen von a", "das Verdoppeln von b"], 0,
   "Mit der Hilfsvariable h wird a zwischengespeichert. Danach haben a und b ihre Werte getauscht.",
   "Spiele es mit a = 1 und b = 2 durch.", text="h = a\na = b\nb = h")
free("Beschreibe einen Algorithmus aus deinem Alltag (z. B. Zähneputzen oder Weg zur Schule) in nummerierten Schritten. Verwende mindestens eine Verzweigung oder Wiederholung.",
     "Beispiel Zähneputzen: 1. Zahnbürste nehmen. 2. Zahnpasta auftragen. 3. Wiederhole 30-mal: eine Stelle putzen. 4. Wenn Zahnpasta im Mund ist, ausspülen. 5. Bürste abspülen.",
     ["Schritte sind nummeriert und eindeutig", "mindestens eine Verzweigung oder Wiederholung", "Ablauf endet"])
free("Erkläre den Unterschied zwischen einer for-Schleife und einer while-Schleife an je einem Beispiel.",
     "for wiederholt eine vorher bekannte Anzahl (z. B. 10-mal einen Ton spielen). while wiederholt, solange eine Bedingung gilt; die Anzahl ist vorher oft unbekannt (z. B. würfeln, bis eine 6 fällt).",
     ["for: feste Anzahl", "while: abhängig von Bedingung", "zwei passende Beispiele"])

# ------------------------------------------------------------------ Variablen und Datentypen
topic("variablen")
mc("Was ist eine Variable in einem Programm?", ["ein benannter Speicherplatz für einen Wert, der sich ändern kann",
   "ein fester Wert, der nie geändert werden darf", "ein Fehler im Programm", "eine Schleife"], 0,
   "Eine Variable hat einen Namen und einen Wert. Der Wert kann sich während des Programms ändern.")
mc("Was bewirkt die Zeile x = 5 in Python?", ["Die Variable x bekommt den Wert 5.", "Es wird geprüft, ob x gleich 5 ist.",
   "x wird um 5 erhöht.", "Es wird 5 ausgegeben."], 0,
   "Ein einzelnes = ist eine Wertzuweisung. Zum Vergleichen nutzt man ==.", "Einfaches = oder doppeltes ==?")
match("Ordne die Werte ihrem Python-Datentyp zu.",
      [["42", "int (ganze Zahl)"], ["3.14", "float (Kommazahl)"], ["\"Hallo\"", "str (Zeichenkette)"], ["True", "bool (Wahrheitswert)"]],
      "int = integer, float = Gleitkommazahl, str = string, bool = boolean.")
mc("Welcher Datentyp passt am besten für die Anzahl der Schüler einer Klasse?", ["int", "float", "str", "bool"], 0,
   "Anzahlen sind ganze Zahlen. Es gibt keine halben Schüler.")
mc("Welcher Datentyp passt am besten für die Körpergröße in Metern, z. B. 1,62?", ["float", "int", "bool", "str"], 0,
   "Kommazahlen speichert man als float. In Python schreibt man dabei einen Punkt: 1.62.")
mc("Welcher Datentyp passt für die Antwort auf „Hat Lea ein Haustier?“?", ["bool", "int", "float", "str"], 0,
   "Ja/Nein-Werte sind Wahrheitswerte: True oder False.")
mc("Welcher Datentyp passt für eine Postleitzahl wie 07743?", ["str (Zeichenkette)", "int", "float", "bool"], 0,
   "Mit Postleitzahlen rechnet man nicht. Als int ginge die führende 0 verloren. Deshalb speichert man sie als Text.",
   "Was würde mit der 0 vorn passieren?")
out("Was gibt das Programm aus?", "print(\"3\" + \"4\")",
    "Zwei Zeichenketten werden mit + aneinandergehängt: aus \"3\" und \"4\" wird \"34\", nicht 7.",
    "Die Anführungszeichen machen aus den Zahlen Text.")
out("Was gibt das Programm aus?", "print(3 + 4)", "Ohne Anführungszeichen sind 3 und 4 Zahlen. Sie werden addiert.")
out("Was gibt das Programm aus?", "print(\"ab\" * 3)", "Eine Zeichenkette mal 3 wird dreimal wiederholt: ababab.",
    "* wiederholt Text.")
out("Was gibt das Programm aus?", "print(17 // 5)", "// ist die ganzzahlige Division: 17 : 5 = 3 Rest 2. Ergebnis: 3.")
out("Was gibt das Programm aus?", "print(17 % 5)", "% liefert den Rest der Division: 17 : 5 = 3 Rest 2.")
out("Was gibt das Programm aus?", "print(7 / 2)", "/ ist die normale Division. Das Ergebnis ist die Kommazahl 3.5.",
    "Das Ergebnis ist ein float.", also=("3,5",))
out("Was gibt das Programm aus?", "print(2 ** 5)", "** ist der Potenzoperator: 2⁵ = 32.")
out("Was gibt das Programm aus?", "print(int(\"12\") + 3)", "int(\"12\") wandelt den Text in die Zahl 12 um. 12 + 3 = 15.")
out("Was gibt das Programm aus?", "print(str(12) + \"3\")", "str(12) macht aus der Zahl den Text \"12\". Text + Text wird verkettet: 123.")
out("Was gibt das Programm aus?", "print(len(\"Informatik\"))", "len zählt die Zeichen. „Informatik“ hat 10 Buchstaben.")
out("Was gibt das Programm aus?", "wort = \"Python\"\nprint(wort[0])", "Python beginnt beim Zählen mit 0. wort[0] ist das erste Zeichen.",
    "Der erste Index ist 0, nicht 1.")
out("Was gibt das Programm aus?", "wort = \"Python\"\nprint(wort[-1])", "Der Index −1 bezeichnet das letzte Zeichen.")
out("Was gibt das Programm aus?", "noten = [2, 1, 3, 2]\nprint(noten[2])", "Die Indizes sind 0, 1, 2, 3. Am Index 2 steht die 3.",
    "Zähle ab 0.")
out("Was gibt das Programm aus?", "noten = [2, 1, 3, 2]\nprint(len(noten))", "Die Liste hat vier Einträge.")
out("Was gibt das Programm aus?", "x = 4\ny = x\nx = 9\nprint(y)",
    "y bekommt den Wert, den x in diesem Moment hat (4). Dass x später 9 wird, ändert y nicht.")
out("Was gibt das Programm aus?", "a = 2\nb = 3\na, b = b, a\nprint(a)", "a, b = b, a vertauscht die Werte. a ist jetzt 3.")
out("Was gibt das Programm aus?", "zaehler = 10\nzaehler += 5\nzaehler -= 2\nprint(zaehler)",
    "+= 5 erhöht um 5 (15), -= 2 verringert um 2 (13).")
out("Was gibt das Programm aus?", "name = \"Mia\"\nprint(\"Hallo \" + name)", "Die Zeichenketten werden verbunden. Das Leerzeichen steht im ersten Text.")
out("Was gibt das Programm aus?", "print(type(3.0).__name__)", "3.0 hat einen Dezimalpunkt, also ist es ein float, obwohl der Wert ganzzahlig ist.")
out("Was gibt das Programm aus?", "print(10 > 3)", "Ein Vergleich liefert einen Wahrheitswert. 10 > 3 ist wahr.", also=("wahr",))
out("Was gibt das Programm aus?", "print(round(2.567, 1))", "round(x, 1) rundet auf eine Nachkommastelle: 2,567 → 2,6.", also=("2,6",))
cloze("In Python vergleicht man mit ___ auf Gleichheit, mit ___ auf Ungleichheit.", [["=="], ["!="]],
      "Ein einzelnes = ist die Zuweisung. Zum Vergleich braucht man ==, für „ungleich“ !=.", exact=True)
match("Ordne die Fehlermeldungen der Ursache zu.",
      [["SyntaxError", "Die Schreibweise verstößt gegen die Regeln der Sprache, z. B. fehlender Doppelpunkt."],
       ["NameError", "Eine Variable wird benutzt, die es nicht gibt."],
       ["TypeError", "Werte passender Typen fehlen, z. B. Text + Zahl."],
       ["ZeroDivisionError", "Es wird durch 0 geteilt."],
       ["IndentationError", "Die Einrückung stimmt nicht."]],
      "Fehlermeldungen helfen bei der Fehlersuche. Lies immer zuerst die letzte Zeile der Meldung.")
mc("Welche Fehlermeldung erzeugt dieses Programm?", ["TypeError", "SyntaxError", "NameError", "ZeroDivisionError"], 0,
   "Ein Text (str) und eine Zahl (int) können nicht mit + verbunden werden. Lösung: str(alter).",
   text="alter = 14\nprint(\"Ich bin \" + alter + \" Jahre alt\")")
mc("Welche Fehlermeldung erzeugt dieses Programm?", ["NameError", "TypeError", "SyntaxError", "ZeroDivisionError"], 0,
   "Die Variable heißt punkte, im print steht aber Punkte. Python unterscheidet Groß- und Kleinschreibung.",
   "Vergleiche die Schreibweise der Variablennamen genau.", text="punkte = 20\nprint(Punkte)")
mc("Welcher Fehler steckt in dem Programm?", ["Hinter der Bedingung fehlt der Doppelpunkt.", "x darf nicht 3 sein.",
   "print muss großgeschrieben werden.", "Es fehlt eine Schleife."], 0,
   "Richtig wäre: if x > 2:  – das ist ein Syntaxfehler.", text="x = 3\nif x > 2\n    print(\"groß\")")
match("Ordne zu: Syntax oder Semantik?",
      [["Syntax", "Regeln, wie ein Programm geschrieben werden muss (Grammatik)"],
       ["Semantik", "Bedeutung dessen, was eine Anweisung bewirkt"]],
      "Ein Programm kann syntaktisch korrekt sein und trotzdem das Falsche tun (semantischer bzw. logischer Fehler).")
mc("Ein Programm soll den Durchschnitt von 4 und 6 ausgeben, gibt aber 7.0 aus. Was für ein Fehler liegt vor?",
   ["ein logischer (semantischer) Fehler", "ein Syntaxfehler", "ein NameError", "kein Fehler"], 0,
   "Das Programm läuft ohne Meldung, rechnet aber falsch: 4 + 6 / 2 = 7. Richtig wäre (4 + 6) / 2 = 5.",
   "Punktrechnung vor Strichrechnung!", text="print(4 + 6 / 2)")
multi("Welche Variablennamen sind in Python erlaubt?", ["punkte_gesamt", "2te_zahl", "zahl2", "mein name", "_wert"], [0, 2, 4],
      "Namen dürfen nicht mit einer Ziffer beginnen und keine Leerzeichen enthalten. Unterstriche sind erlaubt.")
tf("In Python sind die Variablen alter und Alter dieselbe Variable.", False,
   "Python unterscheidet Groß- und Kleinschreibung. Das sind zwei verschiedene Variablen.")
tf("Die Anweisung x = x + 1 ist in der Mathematik als Gleichung falsch, im Programm aber sinnvoll.", True,
   "Im Programm heißt das: Berechne x + 1 und speichere das Ergebnis wieder in x.")
tf("Der Wert einer Variablen kann während eines Programms mehrmals geändert werden.", True,
   "Genau dafür sind Variablen da. Ein unveränderlicher Wert heißt Konstante.")
tf("input() liefert in Python immer eine Zeichenkette, auch wenn eine Zahl eingetippt wird.", True,
   "Will man damit rechnen, muss man umwandeln, z. B. int(input()).")
short("Mit welcher Python-Funktion wandelt man den Text \"25\" in die ganze Zahl 25 um?", ["int", "int()", "int(\"25\")"],
      "int() wandelt in eine ganze Zahl um, float() in eine Kommazahl, str() in Text.")
short("Wie heißt der Datentyp für Wahrheitswerte in Python?", ["bool", "boolean", "Boolean"],
      "bool hat nur die Werte True und False. Benannt ist er nach dem Mathematiker George Boole.")
short("Welche Fehlermeldung erzeugt print(5 / 0) in Python?", ["ZeroDivisionError", "Zero Division Error"],
      "Durch 0 kann man nicht teilen. Python bricht mit ZeroDivisionError ab.")
cloze("Eine Variable, deren Wert sich im Programm nicht ändern soll, nennt man ___. In Python schreibt man sie meist in ___buchstaben, z. B. MWST = 0.19.",
      [["Konstante"], ["Groß", "gross"]], "Großbuchstaben zeigen anderen: Dieser Wert soll gleich bleiben.")
order("Fehlersuche: Bringe die Schritte in eine sinnvolle Reihenfolge.",
      ["Fehlermeldung lesen und Zeilennummer finden", "Vermutung über die Ursache aufstellen", "Programm ändern",
       "Programm erneut testen"],
      "So geht man systematisch vor. Bleibt der Fehler, beginnt man mit einer neuen Vermutung.")
out("Was gibt das Programm aus?", "preis = 4\nanzahl = 3\ngesamt = preis * anzahl\nprint(\"Summe: \" + str(gesamt))",
    "4 · 3 = 12. Mit str(gesamt) wird die Zahl zu Text und an \"Summe: \" angehängt.", also=("Summe 12",))
out("Was gibt das Programm aus?", "x = 7\nx = x % 4\nx = x * x\nprint(x)", "7 % 4 = 3, dann 3 · 3 = 9.")
mc("Was gibt print(\"5\" * 2) aus?", ["55", "10", "52", "eine Fehlermeldung"], 0,
   "Text mal Zahl wiederholt den Text: \"5\" zweimal ergibt 55.")
free("Erkläre an einem eigenen Beispiel, warum man bei input() oft int() braucht.",
     "x = input(\"Zahl: \") liefert z. B. \"4\" als Text. x + 1 ergibt dann einen TypeError, und x * 2 ergibt \"44\". Mit x = int(input(\"Zahl: \")) wird x zur Zahl 4, dann ist x * 2 = 8.",
     ["input liefert Text", "Rechnen mit Text führt zu Fehler oder Verkettung", "int() wandelt um"])
mc("Welcher Wert steht nach dem Programm in der Variablen s?", ["\"ab\"", "\"ba\"", "\"a\"", "\"b\""], 0,
   "Zuerst ist s leer, dann wird \"a\", dann \"b\" hinten angehängt.", text="s = \"\"\ns = s + \"a\"\ns = s + \"b\"")

# ------------------------------------------------------------------ Zahlensysteme
topic("zahlensysteme")
for b in ["1011", "11001", "100000", "1111111", "10101010", "11111111"]:
    calc(f"Rechne die Binärzahl {b} in eine Dezimalzahl um.", str(int(b, 2)),
         f"{b}: " + " + ".join(str(2 ** i) for i, c in reversed(list(enumerate(reversed(b)))) if c == "1")
         + f" = {int(b, 2)}. Jede 1 steht für eine Zweierpotenz.",
         "Stellenwerte von rechts: 1, 2, 4, 8, 16, 32, 64, 128.")
for d in [13, 26, 50, 64, 99, 200]:
    calc(f"Rechne die Dezimalzahl {d} in eine Binärzahl um.", format(d, "b"),
         f"{d} = {format(d, 'b')} im Zweiersystem. Methode: immer wieder durch 2 teilen und die Reste von unten nach oben lesen.",
         "Suche die größte Zweierpotenz, die hineinpasst.")
for h in ["1F", "A0", "FF", "3C", "B4", "64"]:
    calc(f"Rechne die Hexadezimalzahl {h} in eine Dezimalzahl um.", str(int(h, 16)),
         f"{h}: {int(h[0], 16)} · 16 + {int(h[1], 16)} = {int(h, 16)}. A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.",
         "Die linke Stelle zählt 16-fach.")
for d in [255, 171, 200, 60, 31, 128]:
    h = format(d, "X")
    short(f"Rechne die Dezimalzahl {d} in eine Hexadezimalzahl um.", hexvar(h),
          f"{d} = {d // 16} · 16 + {d % 16}, also {h}.", "Teile durch 16. Ergebnis und Rest sind die beiden Stellen.",
          exact=True)
for b in ["11110000", "10101111", "00111100"]:
    h = format(int(b, 2), "02X")
    short(f"Rechne die Binärzahl {b} in eine Hexadezimalzahl um.", hexvar(h),
          f"Teile in Vierergruppen: {b[:4]} = {h[0]}, {b[4:]} = {h[1]}. Eine Hex-Stelle entspricht genau 4 Bit.",
          "Vierergruppen bilden, jede ergibt eine Hex-Ziffer.", exact=True)
for a, b in [("101", "11"), ("1101", "1011"), ("1111", "1")]:
    calc(f"Addiere die Binärzahlen {a} + {b}. Gib das Ergebnis als Binärzahl an.", format(int(a, 2) + int(b, 2), "b"),
         f"{a} + {b} = {format(int(a, 2) + int(b, 2), 'b')} (dezimal {int(a, 2)} + {int(b, 2)} = {int(a, 2) + int(b, 2)}). 1 + 1 = 10: 0 schreiben, 1 übertragen.",
         "1 + 1 ergibt 0 mit Übertrag 1.")
calc("Wie viele verschiedene Werte kann man mit 8 Bit darstellen?", "256",
     "2⁸ = 256. Das sind die Zahlen 0 bis 255.", "Jedes Bit verdoppelt die Anzahl.")
calc("Welche größte Zahl kann man mit 4 Bit darstellen?", "15", "1111 binär = 8 + 4 + 2 + 1 = 15.")
calc("Welche größte Zahl kann man mit 10 Bit darstellen?", "1023", "2¹⁰ − 1 = 1024 − 1 = 1023.")
calc("Wie viele Bit braucht man mindestens, um die Zahlen 0 bis 100 darzustellen?", "7",
     "Mit 6 Bit kommt man nur bis 63, mit 7 Bit bis 127.", "2⁶ = 64, 2⁷ = 128.")
calc("Wie viele Bit sind 3 Byte?", "24 Bit", "1 Byte = 8 Bit, also 3 · 8 = 24 Bit.")
calc("Wie viele Byte sind 64 Bit?", "8 Byte", "64 : 8 = 8 Byte.")
match("Ordne die Hexadezimalziffern ihrem Dezimalwert zu.", [["A", "10"], ["C", "12"], ["E", "14"], ["F", "15"]],
      "Nach 9 geht es im Hexadezimalsystem mit A bis F weiter.")
match("Ordne die Zahlensysteme ihrer Basis zu.", [["Dualsystem (Binärsystem)", "2"], ["Dezimalsystem", "10"],
      ["Hexadezimalsystem", "16"], ["Oktalsystem", "8"]],
      "Die Basis gibt an, wie viele verschiedene Ziffern es gibt.")
cloze("Im Binärsystem gibt es nur die Ziffern ___ und ___.", [["0", "null"], ["1", "eins"]],
      "Computer speichern alles mit zwei Zuständen: Strom an oder aus.")
cloze("Eine Hexadezimalziffer entspricht genau ___ Bit. Ein Byte lässt sich deshalb mit ___ Hexadezimalziffern schreiben.",
      [["4", "vier"], ["2", "zwei"]], "16 = 2⁴, also 4 Bit je Hex-Ziffer. 8 Bit = 2 Hex-Ziffern, z. B. FF = 11111111.")
mc("Die Farbe #FF0000 in HTML ist …", ["Rot", "Grün", "Blau", "Weiß"], 0,
   "Die drei Hex-Paare stehen für Rot, Grün und Blau. FF = 255 Rot, kein Grün, kein Blau.", "#RRGGBB")
mc("Welche Farbe ergibt #FFFFFF?", ["Weiß", "Schwarz", "Gelb", "Grau"], 0, "Alle drei Farbanteile sind maximal (255). Zusammen ergibt das Weiß.")
mc("Welche Farbe ergibt #000000?", ["Schwarz", "Weiß", "Rot", "Blau"], 0, "Kein Farbanteil leuchtet: Schwarz.")
calc("Wie viel Grün (dezimal 0 bis 255) enthält die Farbe #20C040?", "192", "Die mittleren zwei Ziffern C0 sind Grün: 12 · 16 + 0 = 192.",
     "#RRGGBB – das Grün steht in der Mitte.")
tf("Die Binärzahl 10 hat den Dezimalwert 2.", True, "1 · 2 + 0 · 1 = 2.")
tf("Hängt man an eine Binärzahl rechts eine 0 an, verdoppelt sich ihr Wert.", True,
   "Wie im Dezimalsystem eine angehängte 0 verzehnfacht, verdoppelt sie im Zweiersystem. Beispiel: 101 = 5, 1010 = 10.")
tf("Jede gerade Zahl endet im Binärsystem auf 1.", False, "Gerade Zahlen enden auf 0, ungerade auf 1.")
tf("Die Hexadezimalzahl 10 hat den Dezimalwert 10.", False, "Hex 10 = 1 · 16 + 0 = 16.")
mc("Welche Binärzahl ist die größte?", ["1000", "111", "110", "101"], 0,
   "1000 = 8, 111 = 7, 110 = 6, 101 = 5. Eine längere Binärzahl (ohne führende Nullen) ist immer größer.")
multi("Welche Binärzahlen sind ungerade?", ["1011", "1100", "111", "10"], [0, 2], "Ungerade Binärzahlen enden auf 1.")
order("Ordne die Zahlen aufsteigend nach ihrem Wert.", ["Binär 1001", "Dezimal 12", "Hex F", "Hex 1A"],
      "1001 = 9, 12, F = 15, 1A = 26.")
order("Ordne die Einheiten aufsteigend.", ["Bit", "Byte", "Kilobyte", "Megabyte", "Gigabyte"],
      "8 Bit = 1 Byte, dann jeweils etwa das Tausendfache.")
mc("Warum benutzt man in der Informatik oft Hexadezimalzahlen?", ["Sie sind eine kurze, gut lesbare Schreibweise für Binärzahlen.",
   "Computer rechnen intern im Hexadezimalsystem.", "Sie sind genauer als Binärzahlen.", "Sie brauchen keinen Speicher."], 0,
   "Computer rechnen binär. Hex fasst jeweils 4 Bit zu einer Ziffer zusammen, das ist für Menschen übersichtlicher.")
free("Erkläre, wie man die Dezimalzahl 45 mit dem Divisionsverfahren (Restverfahren) in eine Binärzahl umrechnet.",
     "45 : 2 = 22 Rest 1; 22 : 2 = 11 Rest 0; 11 : 2 = 5 Rest 1; 5 : 2 = 2 Rest 1; 2 : 2 = 1 Rest 0; 1 : 2 = 0 Rest 1. Reste von unten nach oben: 101101.",
     ["fortgesetzte Division durch 2", "Reste notiert", "Reste von unten nach oben gelesen", "Ergebnis 101101"])

# ------------------------------------------------------------------ Logik
topic("logik")


def bexpr(expr, env):
    py = expr.replace("NICHT", " not ").replace("UND", " and ").replace("ODER", " or ")
    py = py.replace("XOR", " != ")
    return bool(eval(py, {}, {k: bool(v) for k, v in env.items()}))


for expr, env in [("A UND B", {"A": 1, "B": 0}), ("A ODER B", {"A": 1, "B": 0}), ("NICHT A", {"A": 1}),
                  ("A XOR B", {"A": 1, "B": 1}), ("NICHT (A UND B)", {"A": 1, "B": 1}),
                  ("NICHT (A ODER B)", {"A": 0, "B": 0}), ("A UND NICHT B", {"A": 1, "B": 0}),
                  ("(A ODER B) UND C", {"A": 0, "B": 1, "C": 0}), ("A ODER (B UND C)", {"A": 0, "B": 1, "C": 1}),
                  ("(A XOR B) ODER C", {"A": 1, "B": 1, "C": 0}), ("NICHT A ODER B", {"A": 1, "B": 0}),
                  ("(A UND B) XOR C", {"A": 1, "B": 1, "C": 1})]:
    belegung = ", ".join(f"{k} = {v}" for k, v in env.items())
    v = bexpr(expr, env)
    short(f"Welchen Wert hat der Ausdruck {expr} für {belegung}? Antworte mit 1 oder 0.", boolwert(v),
          f"Setze ein und rechne von innen nach außen (Klammern zuerst, NICHT bindet am stärksten). Ergebnis: {int(v)}.",
          "UND: nur 1, wenn beide 1 sind. ODER: 1, wenn mindestens einer 1 ist. XOR: 1, wenn genau einer 1 ist.")
for expr in ["A UND B", "A ODER B", "A XOR B", "NICHT (A UND B)", "NICHT (A ODER B)", "NICHT A UND B"]:
    n = sum(bexpr(expr, {"A": a, "B": b}) for a in (0, 1) for b in (0, 1))
    calc(f"In wie vielen der vier Zeilen der Wahrheitstafel ist {expr} gleich 1?", str(n),
         f"Prüfe alle vier Belegungen 00, 01, 10, 11. {expr} ist in {n} davon wahr.",
         "Schreibe die Wahrheitstafel mit A und B auf.")
calc("Wie viele Zeilen hat eine Wahrheitstafel mit 3 Eingängen A, B, C?", "8",
     "Jeder Eingang kann 0 oder 1 sein: 2 · 2 · 2 = 2³ = 8 Zeilen.")
calc("Wie viele Zeilen hat eine Wahrheitstafel mit 4 Eingängen?", "16", "2⁴ = 16 Zeilen.")
match("Ordne die Gatter ihrer Beschreibung zu.",
      [["UND (AND)", "Ausgang 1 nur, wenn alle Eingänge 1 sind"], ["ODER (OR)", "Ausgang 1, wenn mindestens ein Eingang 1 ist"],
       ["NICHT (NOT)", "kehrt den Eingang um"], ["XOR", "Ausgang 1, wenn genau ein Eingang 1 ist"],
       ["NAND", "Ausgang 0 nur, wenn alle Eingänge 1 sind"], ["NOR", "Ausgang 1 nur, wenn alle Eingänge 0 sind"]],
      "NAND = NICHT UND, NOR = NICHT ODER. Diese Grundbausteine nennt der Lehrplan.")
mc("Eine Klingel soll läuten, wenn an der Vordertür ODER an der Hintertür gedrückt wird. Welches Gatter passt?",
   ["ODER", "UND", "NICHT", "NAND"], 0, "Ein Tastendruck an einer der beiden Türen reicht.")
mc("Eine Maschine startet nur, wenn beide Sicherheitsknöpfe gleichzeitig gedrückt sind. Welches Gatter passt?",
   ["UND", "ODER", "XOR", "NOR"], 0, "Beide Bedingungen müssen gleichzeitig erfüllt sein.")
mc("Eine Treppenhauslampe hat zwei Schalter. Jeder Schalter soll sie umschalten können. Welches Gatter passt?",
   ["XOR", "UND", "ODER", "NAND"], 0,
   "Die Lampe brennt, wenn genau ein Schalter umgelegt ist. Werden beide umgelegt, ist sie wieder aus: XOR (Wechselschaltung).")
mc("Ein Rauchmelder piept, wenn Rauch erkannt wird UND die Batterie nicht leer ist. Wie lautet der Ausdruck mit R = Rauch, L = Batterie leer?",
   ["R UND NICHT L", "R ODER L", "NICHT R UND L", "R XOR L"], 0, "„nicht leer“ wird mit NICHT L ausgedrückt.")
tf("NICHT (A UND B) hat immer denselben Wert wie NICHT A ODER NICHT B.", True,
   "Das ist ein Gesetz von De Morgan. Prüfe es mit einer Wahrheitstafel.")
tf("NICHT (A ODER B) hat immer denselben Wert wie NICHT A ODER NICHT B.", False,
   "Richtig ist nach De Morgan: NICHT (A ODER B) = NICHT A UND NICHT B. Gegenbeispiel: A = 1, B = 0.")
tf("A UND A hat immer denselben Wert wie A.", True, "Ist A = 1, ist 1 UND 1 = 1. Ist A = 0, ist 0 UND 0 = 0.")
tf("A XOR A ist immer 0.", True, "Beide Eingänge sind immer gleich, also ist nie genau einer 1.")
tf("NICHT (NICHT A) hat immer denselben Wert wie A.", True, "Doppelte Verneinung hebt sich auf.")
out("Was gibt das Programm aus?", "a = 5\nb = 8\nprint(a > 3 and b < 6)",
    "a > 3 ist wahr, b < 6 ist falsch. Bei and müssen beide wahr sein, also False.", also=("falsch",))
out("Was gibt das Programm aus?", "a = 5\nb = 8\nprint(a > 6 or b > 6)", "b > 6 ist wahr. Bei or reicht eine wahre Bedingung.", also=("wahr",))
out("Was gibt das Programm aus?", "regen = False\nprint(not regen)", "not kehrt den Wert um: not False ist True.", also=("wahr",))
out("Was gibt das Programm aus?", "alter = 13\nprint(alter >= 12 and alter <= 14)", "13 liegt zwischen 12 und 14. Beide Teilbedingungen sind wahr.",
    also=("wahr",))
out("Was gibt das Programm aus?", "x = 4\nprint(not (x > 2 and x < 10))", "x > 2 and x < 10 ist True, not macht daraus False.", also=("falsch",))
out("Was gibt das Programm aus?", "hat_ticket = True\nist_vip = False\nif hat_ticket or ist_vip:\n    print(\"Einlass\")\nelse:\n    print(\"kein Einlass\")",
    "hat_ticket ist True. Bei or reicht das für den Einlass.")
cloze("In Python schreibt man UND als ___, ODER als ___ und NICHT als ___.", [["and"], ["or"], ["not"]],
      "Die Python-Schlüsselwörter sind englisch und kleingeschrieben.")
cloze("Ein Ausdruck, der nur wahr oder falsch sein kann, heißt ___ Ausdruck, benannt nach George ___.", [["boolescher", "Boolescher", "bool'scher"], ["Boole"]],
      "George Boole (1815–1864) entwickelte die Algebra der Wahrheitswerte.")
multi("Für welche Belegungen ist A ODER B gleich 0?", ["A = 0, B = 0", "A = 0, B = 1", "A = 1, B = 0", "A = 1, B = 1"], [0],
      "ODER ist nur dann 0, wenn beide Eingänge 0 sind.")
multi("Für welche Belegungen ist A XOR B gleich 1?", ["A = 0, B = 0", "A = 0, B = 1", "A = 1, B = 0", "A = 1, B = 1"], [1, 2],
      "XOR ist 1, wenn die Eingänge verschieden sind.")
multi("Für welche Belegungen ist NAND gleich 1?", ["A = 0, B = 0", "A = 0, B = 1", "A = 1, B = 0", "A = 1, B = 1"], [0, 1, 2],
      "NAND ist das Gegenteil von UND: nur bei 1 und 1 kommt 0 heraus.")
mc("Welcher Ausdruck beschreibt „Ich gehe raus, wenn es nicht regnet und ich Zeit habe“ (R = Regen, Z = Zeit)?",
   ["NICHT R UND Z", "R UND Z", "NICHT R ODER Z", "R ODER NICHT Z"], 0, "„nicht regnet“ = NICHT R, „und Zeit habe“ = UND Z.")
mc("Die Wahrheitstafel hat die Ausgänge 0, 1, 1, 1 für AB = 00, 01, 10, 11. Welches Gatter ist das?",
   ["ODER", "UND", "XOR", "NOR"], 0, "Nur bei 00 ist der Ausgang 0: Das ist ODER.")
mc("Die Wahrheitstafel hat die Ausgänge 0, 1, 1, 0 für AB = 00, 01, 10, 11. Welches Gatter ist das?",
   ["XOR", "ODER", "UND", "NAND"], 0, "Genau bei verschiedenen Eingängen ist der Ausgang 1: XOR.")
mc("Die Wahrheitstafel hat die Ausgänge 1, 0, 0, 0 für AB = 00, 01, 10, 11. Welches Gatter ist das?",
   ["NOR", "NAND", "UND", "XOR"], 0, "Nur wenn beide Eingänge 0 sind, kommt 1 heraus: NICHT ODER = NOR.")
order("Ordne die Zeilen einer Wahrheitstafel mit A und B in der üblichen Reihenfolge.",
      ["A = 0, B = 0", "A = 0, B = 1", "A = 1, B = 0", "A = 1, B = 1"],
      "Man zählt binär hoch: 00, 01, 10, 11. So vergisst man keine Belegung.")
short("Welches Gatter mit einem Eingang kehrt den Wert um?", ["NICHT", "NOT", "Negation", "Inverter"],
      "Aus 1 wird 0 und aus 0 wird 1.")
short("Wie heißt das Gatter, das UND und danach NICHT kombiniert? (Abkürzung)", ["NAND"],
      "NAND = NOT AND. Aus NAND-Gattern allein kann man alle anderen Gatter bauen.")
free("Stelle die vollständige Wahrheitstafel für den Ausdruck A UND NICHT B auf und erkläre in einem Satz, wann der Ausdruck wahr ist.",
     "A B | Ergebnis: 0 0 | 0; 0 1 | 0; 1 0 | 1; 1 1 | 0. Der Ausdruck ist nur wahr, wenn A wahr und B falsch ist.",
     ["vier Zeilen", "alle Werte richtig", "Erklärung: nur A = 1, B = 0"])

# ------------------------------------------------------------------ Information und Codierung
topic("information")
order("Bringe die Stationen der Nachrichtenübertragung in die richtige Reihenfolge.",
      ["Sender", "Codierung", "Übertragungsmedium", "Decodierung", "Empfänger"],
      "Der Sender codiert die Nachricht, sie läuft über ein Medium, der Empfänger muss sie decodieren.")
match("Daten, Nachricht, Information: Ordne die Begriffe zu.", [["Daten", "Zeichen ohne Bedeutung, z. B. 1 0 0 1 oder „38,5“"],
      ["Nachricht", "Daten, die übermittelt werden und gedeutet werden können"],
      ["Information", "Bedeutung, die ein Mensch aus einer Nachricht gewinnt"]],
      "„38,5“ sind Daten. Wird klar, dass es die Körpertemperatur ist, wird daraus die Information „Fieber“.")
mc("Beim Telefonieren ist das Kabel oder die Funkstrecke …", ["das Übertragungsmedium", "der Sender", "die Decodierung", "der Empfänger"], 0,
   "Das Übertragungsmedium transportiert die codierte Nachricht.")
mc("Was bedeutet Codierung?", ["Darstellung einer Nachricht nach festen Regeln in anderen Zeichen",
   "das Löschen einer Nachricht", "das Ausdrucken einer Nachricht", "das Speichern im Papierkorb"], 0,
   "Beispiele für Codes: Morsecode, ASCII, Blindenschrift, Barcode.")
mc("Was versteht man unter Digitalisierung?", ["die Umwandlung analoger Größen in Zahlenwerte",
   "das Anschließen eines Computers ans Internet", "das Drucken von Fotos", "das Löschen alter Dateien"], 0,
   "Ein Mikrofon liefert eine stufenlose Spannung. Ein Wandler misst sie regelmäßig und speichert Zahlen.")
order("Wie wird ein Ton digitalisiert? Bringe die Schritte in die Reihenfolge.",
      ["Schallwelle trifft auf das Mikrofon", "Mikrofon erzeugt eine analoge Spannung",
       "Abtastung: in festen Zeitabständen wird gemessen", "Quantisierung: jeder Messwert wird auf eine Stufe gerundet",
       "Messwerte werden als Binärzahlen gespeichert"],
      "Abtasten (wann wird gemessen) und Quantisieren (wie fein wird gerundet) bestimmen die Qualität.")
match("Ordne die Begriffe der Digitalisierung zu.",
      [["Abtastrate", "Wie oft pro Sekunde gemessen wird, z. B. 44 100 Hz"],
       ["Auflösung (Bittiefe)", "Wie viele Stufen ein Messwert haben kann, z. B. 16 Bit"],
       ["analog", "stufenlos, kann jeden Zwischenwert annehmen"], ["digital", "in Stufen, als Zahlen dargestellt"]],
      "Je höher Abtastrate und Bittiefe, desto genauer, aber auch größer die Datei.")
calc("Ein Bild ist 100 × 50 Pixel groß, jedes Pixel braucht 3 Byte (RGB). Wie viele Byte braucht das unkomprimierte Bild?",
     "15000 Byte", "100 · 50 = 5000 Pixel, 5000 · 3 Byte = 15 000 Byte.", "Pixelzahl mal Byte pro Pixel.")
calc("Ein Schwarz-Weiß-Bild (1 Bit pro Pixel) hat 80 × 40 Pixel. Wie viele Byte braucht es?", "400 Byte",
     "80 · 40 = 3200 Bit. 3200 : 8 = 400 Byte.", "Erst Bit ausrechnen, dann durch 8 teilen.")
calc("Wie viele verschiedene Farben kann ein Pixel mit 8 Bit Farbtiefe haben?", "256", "2⁸ = 256 Farben.")
calc("Eine Audioaufnahme: 1 Sekunde, 8000 Messungen pro Sekunde, 1 Byte pro Messung, Mono. Wie viele Byte entstehen?", "8000 Byte",
     "8000 Messungen · 1 Byte = 8000 Byte pro Sekunde.")
calc("Im ASCII-Code hat A den Wert 65, B den Wert 66 usw. Welchen Wert hat E?", "69", "A 65, B 66, C 67, D 68, E 69.")
calc("Im ASCII-Code hat a den Wert 97. Welchen Wert hat d?", "100", "a 97, b 98, c 99, d 100.")
out("Was gibt das Programm aus?", "print(ord(\"C\"))", "ord liefert den Zahlencode eines Zeichens. C hat im ASCII-Code 67.")
out("Was gibt das Programm aus?", "print(chr(72) + chr(73))", "chr wandelt einen Code in ein Zeichen: 72 = H, 73 = I.",
    "chr ist das Gegenstück zu ord.")
calc("Wie viele Bit braucht ein Zeichen im klassischen ASCII-Code?", "7 Bit",
     "ASCII nutzt 7 Bit, also 128 Zeichen. Gespeichert wird meist 1 Byte pro Zeichen.")
mc("Warum reicht ASCII nicht für alle Sprachen der Welt?", ["Es hat nur 128 Zeichen, z. B. kein ä, ö, ü oder chinesische Schriftzeichen.",
   "Es ist zu langsam.", "Es kann keine Zahlen darstellen.", "Es funktioniert nur auf Handys."], 0,
   "Deshalb gibt es Unicode mit über 100 000 Zeichen. Gespeichert wird oft als UTF-8.")
short("Wie heißt der weltweite Zeichensatz, der Zeichen fast aller Schriften und auch Emojis enthält?", ["Unicode"],
      "Unicode ordnet jedem Zeichen eine Nummer zu. UTF-8 ist die häufigste Art, diese Nummern zu speichern.")
match("Ordne die Dateiformate zu.", [["PNG", "Bild, verlustfrei komprimiert"], ["JPEG", "Foto, verlustbehaftet komprimiert"],
      ["MP3", "Musik, verlustbehaftet komprimiert"], ["ZIP", "Archiv mit verlustfrei gepackten Dateien"],
      ["TXT", "reiner Text ohne Formatierung"]], "Das Format bestimmt, wie die Daten codiert sind.")
mc("Was ist verlustfreie Kompression?", ["Die Daten werden kleiner und lassen sich exakt wiederherstellen.",
   "Unwichtige Details werden weggelassen.", "Die Datei wird gelöscht.", "Die Datei wird doppelt gespeichert."], 0,
   "Beispiele: ZIP, PNG. Für Texte und Programme ist nur verlustfreie Kompression brauchbar.")
mc("Warum darf man ein Computerprogramm nicht verlustbehaftet komprimieren?", ["Schon ein einziges falsches Bit kann es unbrauchbar machen.",
   "Programme sind schon klein genug.", "Das verbietet das Urheberrecht.", "Programme bestehen nicht aus Bits."], 0,
   "Bei Fotos fällt ein kleiner Fehler kaum auf, bei Programmen und Texten schon.")
tf("Bei einem JPEG-Foto gehen beim Komprimieren Bildinformationen verloren.", True,
   "JPEG lässt Details weg, die das Auge kaum bemerkt. Bei starker Kompression sieht man Blöcke (Artefakte).")
tf("Eine ZIP-Datei kann man wieder genau in die Originaldateien zurückverwandeln.", True, "ZIP komprimiert verlustfrei.")
tf("MP3 speichert Musik verlustfrei.", False, "MP3 lässt Töne weg, die man kaum hört. Verlustfrei wäre z. B. FLAC.")
for text_, code in [("AAAABBBCC", "4A3B2C"), ("WWWWWWSSB", "6W2S1B"), ("XXYYYYYZ", "2X5Y1Z")]:
    short(f"Lauflängencodierung: Codiere {text_} im Format Anzahl + Zeichen (z. B. AAB → 2A1B).",
          [code, code.lower(), " ".join(code[i:i + 2] for i in range(0, len(code), 2))],
          f"Gleiche Zeichen hintereinander werden zusammengefasst: {code}. Das spart Platz, wenn sich Zeichen oft wiederholen.",
          "Zähle, wie oft jedes Zeichen hintereinander vorkommt.", exact=True)
short("Lauflängencodierung: Decodiere 3R2G1B (Anzahl + Zeichen).", ["RRRGGB", "rrrggb"],
      "3 mal R, 2 mal G, 1 mal B: RRRGGB.", exact=True)
mc("Für welchen Text lohnt sich die Lauflängencodierung am meisten?", ["AAAAAAAAAABBBBBBBBBB", "ABCDEFGHIJ", "ABABABABAB", "QWERTZUIOP"], 0,
   "Lange Folgen gleicher Zeichen werden sehr kurz: 10A10B. Bei wechselnden Zeichen wird der Code sogar länger.")
cloze("Beim Morsecode werden Buchstaben aus ___ und ___ zusammengesetzt.", [["Punkten", "kurzen Signalen", "Punkt"], ["Strichen", "langen Signalen", "Strich"]],
      "SOS ist zum Beispiel · · · – – – · · ·.")
mc("Warum bekommt das häufige E im Morsecode den kürzesten Code (ein Punkt)?", ["Häufige Zeichen kurz zu codieren spart insgesamt Zeit.",
   "E ist der erste Buchstabe des Alphabets.", "E sieht wie ein Punkt aus.", "Das war reiner Zufall."], 0,
   "Dieses Prinzip nutzt auch die Huffman-Codierung bei der Datenkompression.")
multi("Welche sind Codes zur Darstellung von Informationen?", ["Morsecode", "Blindenschrift (Braille)", "QR-Code", "ASCII", "Bildschirmhelligkeit"],
      [0, 1, 2, 3], "Ein Code ist eine Zuordnungsvorschrift. Die Helligkeit ist eine Einstellung, kein Code.")
tf("Information ist dasselbe wie Daten.", False, "Daten werden erst zur Information, wenn ein Mensch ihnen eine Bedeutung gibt.")
tf("Je höher die Abtastrate bei einer Tonaufnahme, desto größer wird in der Regel die Datei.", True,
   "Mehr Messwerte pro Sekunde bedeuten mehr Zahlen, die gespeichert werden müssen.")
short("Wie heißt der Vorgang beim Empfänger, bei dem codierte Zeichen in die ursprüngliche Nachricht zurückübersetzt werden?",
      ["Decodierung", "Decodieren", "Dekodierung", "Dekodieren"], "Codieren und Decodieren gehören zusammen. Beide Seiten müssen denselben Code kennen.")
short("Wie nennt man einen Bildpunkt einer Rastergrafik?", ["Pixel", "Bildpunkt", "Pixel (picture element)"],
      "Pixel kommt von picture element.")
mc("Wodurch unterscheidet sich eine Vektorgrafik von einer Rastergrafik?", ["Sie speichert Formen mit Eigenschaften und kann ohne Qualitätsverlust vergrößert werden.",
   "Sie besteht aus einzelnen Pixeln.", "Sie ist immer schwarz-weiß.", "Sie kann nur Fotos speichern."], 0,
   "Ein Kreis wird z. B. als Mittelpunkt, Radius und Farbe gespeichert. Rastergrafiken werden beim Vergrößern pixelig.")
calc("Ein Text hat 2000 Zeichen, jedes Zeichen braucht 1 Byte. Wie viele Kilobyte sind das ungefähr (1 KB = 1000 Byte)?", "2 KB",
     "2000 Byte : 1000 = 2 KB.")
calc("Ein Foto hat 4000 × 3000 Pixel. Wie viele Megapixel sind das?", "12 Megapixel", "4000 · 3000 = 12 000 000 Pixel = 12 Megapixel.")
calc("Ein Video läuft mit 25 Bildern pro Sekunde. Wie viele Bilder sind es in einer Minute?", "1500", "25 · 60 = 1500 Bilder.")
mc("Was ist ein Prüfbit (Paritätsbit)?", ["ein zusätzliches Bit, mit dem man Übertragungsfehler erkennen kann",
   "das erste Bit jeder Datei", "ein Bit, das immer 1 ist", "ein Bit zum Verschlüsseln"], 0,
   "Bei gerader Parität wird das Bit so gesetzt, dass die Anzahl der Einsen gerade ist. Kippt ein Bit, fällt es auf.")
short("Gerade Parität: Welches Prüfbit (0 oder 1) gehört an die Bitfolge 1011001?", ["0", "null"],
      "1011001 hat vier Einsen, das ist schon gerade. Also ist das Prüfbit 0.", "Zähle die Einsen.")
short("Gerade Parität: Welches Prüfbit (0 oder 1) gehört an die Bitfolge 1110000?", ["1", "eins"],
      "1110000 hat drei Einsen. Mit dem Prüfbit 1 werden es vier, also gerade.", "Zähle die Einsen.")
free("Erkläre am Beispiel einer Fotodatei den Unterschied zwischen verlustfreier und verlustbehafteter Kompression. Nenne je ein Dateiformat.",
     "Verlustfrei (z. B. PNG): Datei wird kleiner, beim Entpacken entsteht exakt das gleiche Bild. Verlustbehaftet (z. B. JPEG): Unwichtige Details werden weggelassen, die Datei wird viel kleiner, das Original kann aber nicht mehr genau hergestellt werden.",
     ["verlustfrei: exakt wiederherstellbar", "verlustbehaftet: Information geht verloren, kleiner", "passende Formate genannt"])
mc("Eine Sängerin nimmt einen Song mit 44 100 Messungen pro Sekunde auf. Was beschreibt die Zahl 44 100?",
   ["die Abtastrate", "die Lautstärke", "die Bittiefe", "die Dateigröße"], 0, "44 100 Hz ist die Abtastrate einer Musik-CD.")
mc("Welche Datenmenge ist am größten?", ["1 Gigabyte", "900 Megabyte", "5000 Kilobyte", "8 000 000 Bit"], 0,
   "1 GB = 1000 MB. 5000 KB = 5 MB, 8 000 000 Bit = 1 MB.")
match("Ordne die Beispiele zu: analog oder digital?", [["Zeigeruhr", "analog"], ["Zahlenanzeige 12:47", "digital"]],
      "Der Zeiger bewegt sich stufenlos. Die Ziffernanzeige springt in festen Stufen.")
tf("Bei der Digitalisierung eines Tons kann es zu kleinen Rundungsfehlern kommen.", True,
   "Beim Quantisieren wird jeder Messwert auf die nächste Stufe gerundet.")
short("Mit wie vielen Bit wird ein Pixel bei RGB mit je 8 Bit pro Farbanteil gespeichert?", ["24", "24 Bit"],
      "Rot, Grün und Blau je 8 Bit: 3 · 8 = 24 Bit. Das ergibt über 16 Millionen Farben.")

# ------------------------------------------------------------------ Datenbanken und SQL
topic("datenbanken")
SCHUELER = [(1, "Mia", "9a", 42, "Erfurt"), (2, "Jonas", "9b", 35, "Weimar"), (3, "Lea", "9a", 48, "Jena"),
            (4, "Ben", "10a", 29, "Erfurt"), (5, "Emma", "10b", 40, "Gotha"), (6, "Paul", "9b", 35, "Erfurt"),
            (7, "Sofia", "10a", 45, "Jena"), (8, "Noah", "9a", 31, "Weimar")]
DB = sqlite3.connect(":memory:")
DB.execute("CREATE TABLE schueler (id INTEGER PRIMARY KEY, name TEXT, klasse TEXT, punkte INTEGER, ort TEXT)")
DB.executemany("INSERT INTO schueler VALUES (?, ?, ?, ?, ?)", SCHUELER)
TAB = "Tabelle schueler\nid | name  | klasse | punkte | ort\n" + "\n".join(
    f"{i:<2} | {n:<5} | {k:<6} | {p:<6} | {o}" for i, n, k, p, o in SCHUELER)


def sql(q, query, explain, hint="", kind="count"):
    rows = DB.execute(query).fetchall()
    if kind == "count":
        ans = [str(len(rows))]
    else:
        assert len(rows) == 1 and len(rows[0]) == 1, (query, rows)
        v = rows[0][0]
        ans = [str(int(v) if isinstance(v, float) and v.is_integer() else v)]
    short(q, ans, explain, hint, text=TAB + "\n\nAbfrage:\n" + query)


sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE klasse = '9a';",
    "In der 9a sind Mia, Lea und Noah. WHERE filtert die Zeilen.", "Suche alle Zeilen mit klasse 9a.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE ort = 'Erfurt';",
    "Mia, Ben und Paul wohnen in Erfurt.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE punkte > 40;",
    "Mehr als 40 Punkte haben Mia (42), Lea (48) und Sofia (45). Emma hat genau 40, das ist nicht mehr als 40.",
    "> heißt echt größer.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE punkte >= 40;",
    "Mit >= zählt Emma (40) mit: Mia, Lea, Emma, Sofia.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE klasse = '9a' AND punkte > 35;",
    "Beide Bedingungen müssen stimmen: Mia (42) und Lea (48). Noah hat nur 31.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE ort = 'Jena' OR ort = 'Gotha';",
    "Lea und Sofia wohnen in Jena, Emma in Gotha.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE NOT ort = 'Erfurt';",
    "8 Schüler, davon 3 aus Erfurt. Übrig bleiben 5.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE name LIKE 'S%';",
    "LIKE 'S%' findet Namen, die mit S beginnen: nur Sofia.", "% steht für beliebig viele Zeichen.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT name FROM schueler WHERE punkte BETWEEN 30 AND 40;",
    "BETWEEN schließt die Grenzen ein: Jonas 35, Emma 40, Paul 35, Noah 31.")
sql("Wie viele Datensätze liefert die Abfrage?", "SELECT DISTINCT ort FROM schueler;",
    "DISTINCT entfernt doppelte Werte: Erfurt, Weimar, Jena, Gotha.")
sql("Welchen Wert liefert die Abfrage?", "SELECT COUNT(*) FROM schueler WHERE klasse = '9b';",
    "COUNT(*) zählt die Zeilen. In der 9b sind Jonas und Paul.", kind="value")
sql("Welchen Wert liefert die Abfrage?", "SELECT MAX(punkte) FROM schueler;", "Die höchste Punktzahl hat Lea mit 48.", kind="value")
sql("Welchen Wert liefert die Abfrage?", "SELECT MIN(punkte) FROM schueler WHERE klasse = '9a';",
    "In der 9a: 42, 48, 31. Das Minimum ist 31.", kind="value")
sql("Welchen Wert liefert die Abfrage?", "SELECT SUM(punkte) FROM schueler WHERE ort = 'Jena';", "Lea 48 + Sofia 45 = 93.", kind="value")
sql("Welchen Namen liefert die Abfrage?", "SELECT name FROM schueler WHERE punkte = 29;", "Nur Ben hat 29 Punkte.", kind="value")
sql("Welchen Namen liefert die Abfrage?", "SELECT name FROM schueler WHERE klasse = '10b';", "Emma ist die Einzige in der 10b.", kind="value")
sql("Welchen Namen liefert die Abfrage?", "SELECT name FROM schueler WHERE klasse = '10a' AND ort = 'Jena';",
    "In der 10a sind Ben (Erfurt) und Sofia (Jena).", kind="value")
sql("Welcher Name steht in der ersten Zeile des Ergebnisses?", "SELECT name FROM schueler ORDER BY punkte DESC LIMIT 1;",
    "ORDER BY punkte DESC sortiert absteigend. Ganz oben steht die höchste Punktzahl: Lea.", "DESC = absteigend.", kind="value")
sql("Welcher Name steht in der ersten Zeile des Ergebnisses?", "SELECT name FROM schueler ORDER BY name LIMIT 1;",
    "ORDER BY name sortiert alphabetisch aufsteigend. Ben steht vorn.", kind="value")
match("Ordne die Begriffe der Datenbank zu.", [["Tabelle (Relation)", "alle Daten zu einer Art von Objekten, z. B. alle Schüler"],
      ["Datensatz", "eine Zeile der Tabelle, z. B. alle Angaben zu Mia"], ["Attribut", "eine Spalte, z. B. ort"],
      ["Attributwert", "ein einzelner Eintrag, z. B. Erfurt"]],
      "Zeilen sind Datensätze, Spalten sind Attribute.")
mc("Was ist ein Primärschlüssel?", ["ein Attribut, das jeden Datensatz eindeutig kennzeichnet",
   "das Passwort der Datenbank", "die erste Spalte jeder Tabelle, egal welche", "ein Attribut, das in jeder Zeile gleich ist"], 0,
   "Im Beispiel ist id der Primärschlüssel. Namen eignen sich nicht, weil es zwei Personen mit gleichem Namen geben kann.")
mc("Warum eignet sich das Attribut name schlecht als Primärschlüssel?", ["Zwei Schüler können denselben Namen haben.",
   "Namen sind zu kurz.", "Namen enthalten Buchstaben.", "Namen dürfen nicht gespeichert werden."], 0,
   "Ein Primärschlüssel muss eindeutig sein. Deshalb nimmt man meist eine Nummer (id).")
mc("Was ist ein Fremdschlüssel?", ["ein Attribut, das auf den Primärschlüssel einer anderen Tabelle verweist",
   "ein Schlüssel aus dem Ausland", "ein geheimes Passwort", "eine doppelte Zeile"], 0,
   "Beispiel: In der Tabelle ausleihe steht schueler_id. Diese verweist auf id in der Tabelle schueler.")
match("Ordne die SQL-Befehle ihrer Wirkung zu.", [["SELECT", "Daten abfragen"], ["INSERT", "neuen Datensatz einfügen"],
      ["UPDATE", "vorhandene Datensätze ändern"], ["DELETE", "Datensätze löschen"], ["CREATE TABLE", "neue Tabelle anlegen"]],
      "Mit diesen Befehlen arbeitet man in fast jedem relationalen Datenbanksystem.")
cloze("Ergänze die Abfrage, die alle Namen aus Weimar ausgibt: ___ name ___ schueler ___ ort = 'Weimar';",
      [["SELECT"], ["FROM"], ["WHERE"]], "SELECT wählt Spalten, FROM nennt die Tabelle, WHERE filtert Zeilen.",
      "Die drei wichtigsten Wörter einer Abfrage.")
cloze("Mit ORDER BY punkte ___ sortiert man absteigend, mit ORDER BY punkte ___ aufsteigend.", [["DESC"], ["ASC"]],
      "DESC = descending (absteigend), ASC = ascending (aufsteigend). ASC ist die Voreinstellung.")
mc("Welche Abfrage liefert alle Spalten aller Schüler der Klasse 10a?",
   ["SELECT * FROM schueler WHERE klasse = '10a';", "SELECT klasse FROM schueler;", "SELECT * WHERE klasse = '10a';",
    "FROM schueler SELECT 10a;"], 0, "Der Stern * steht für alle Spalten. FROM darf nicht fehlen.")
mc("Was bewirkt diese Anweisung?", ["Pauls Punktzahl wird auf 38 geändert.", "Alle Schüler bekommen 38 Punkte.",
   "Paul wird gelöscht.", "Ein neuer Schüler wird angelegt."], 0,
   "UPDATE ändert vorhandene Daten. Wichtig ist WHERE, sonst würden alle Zeilen geändert.",
   text="UPDATE schueler SET punkte = 38 WHERE id = 6;")
mc("Was passiert bei DELETE FROM schueler; ohne WHERE?", ["Alle Datensätze der Tabelle werden gelöscht.",
   "Nur die erste Zeile wird gelöscht.", "Nichts, der Befehl ist ungültig.", "Die Datenbank wird gesichert."], 0,
   "Ohne WHERE gilt der Befehl für alle Zeilen. Deshalb vorher genau prüfen!")
mc("Eine Bibliothek: Ein Schüler kann mehrere Bücher ausleihen, jedes Exemplar ist aber nur bei einem Schüler. Welche Beziehung ist das?",
   ["1:n", "1:1", "n:m", "keine Beziehung"], 0, "Ein Schüler (1) hat viele (n) ausgeliehene Bücher.")
mc("Schüler besuchen mehrere Kurse, und jeder Kurs hat mehrere Schüler. Welche Beziehung ist das?", ["n:m", "1:1", "1:n", "0:0"], 0,
   "Viele zu vielen. In der Datenbank braucht man dafür eine Zwischentabelle (z. B. teilnahme).")
mc("Jedes Land hat genau eine Hauptstadt, jede Hauptstadt gehört zu genau einem Land. Welche Beziehung ist das?", ["1:1", "1:n", "n:m", "n:1"], 0,
   "Jedem Element auf der einen Seite ist genau eins auf der anderen zugeordnet.")
mc("Was ist Redundanz in einer Datenbank?", ["dieselbe Information ist mehrfach gespeichert",
   "ein besonders schneller Zugriff", "eine verschlüsselte Spalte", "eine leere Tabelle"], 0,
   "Redundanz verschwendet Platz und führt zu Widersprüchen, wenn nur eine Kopie geändert wird.")
tf("In einer Tabelle einer relationalen Datenbank dürfen zwei Datensätze denselben Primärschlüsselwert haben.", False,
   "Der Primärschlüssel muss eindeutig sein. Das Datenbanksystem verhindert doppelte Werte.")
tf("SQL-Abfragen verändern mit SELECT die gespeicherten Daten.", False, "SELECT liest nur. Ändern geht mit UPDATE, INSERT oder DELETE.")
tf("Ein Datenbankmanagementsystem (DBMS) regelt, wer auf welche Daten zugreifen darf.", True,
   "Neben dem Speichern und Abfragen gehört die Rechteverwaltung zu den Aufgaben eines DBMS.")
tf("Bei Textwerten in einer WHERE-Bedingung stehen in SQL Anführungszeichen, z. B. ort = 'Jena'.", True,
   "Zahlen schreibt man ohne Anführungszeichen, Texte mit einfachen Anführungszeichen.")
short("Wie heißt die Abfragesprache für relationale Datenbanken (Abkürzung)?", ["SQL", "Structured Query Language"],
      "SQL bedeutet Structured Query Language.")
short("Welches SQL-Schlüsselwort entfernt doppelte Werte aus dem Ergebnis?", ["DISTINCT"], "SELECT DISTINCT ort liefert jeden Ort nur einmal.")
short("Welche SQL-Funktion zählt die Zeilen eines Ergebnisses?", ["COUNT", "COUNT(*)", "count"], "SELECT COUNT(*) FROM schueler; liefert 8.")
order("Bringe die Teile einer SQL-Abfrage in die richtige Reihenfolge.", ["SELECT name", "FROM schueler", "WHERE punkte > 30", "ORDER BY name"],
      "Die Reihenfolge ist fest: SELECT – FROM – WHERE – ORDER BY.")
order("Datenbankentwurf: Bringe die Schritte in eine sinnvolle Reihenfolge.",
      ["Welche Daten sollen gespeichert werden? (Anforderungen klären)", "Datenmodell entwerfen (Tabellen, Attribute, Beziehungen)",
       "Tabellen im DBMS anlegen", "Datensätze eingeben", "Abfragen erstellen und testen"],
      "Erst planen, dann umsetzen. Ein schlechtes Modell lässt sich später nur mühsam ändern.")
multi("Welche Attribute eignen sich als Primärschlüssel?", ["Ausweisnummer", "Vorname", "Schülernummer", "Geburtsjahr", "Lieblingsfarbe"],
      [0, 2], "Nur Ausweis- und Schülernummer sind eindeutig. Vorname und Geburtsjahr kommen mehrfach vor.")
mc("Welche Anweisung fügt einen neuen Schüler ein?", ["INSERT INTO schueler VALUES (9, 'Ida', '9b', 44, 'Gera');",
   "SELECT 9, 'Ida' FROM schueler;", "UPDATE schueler ADD 'Ida';", "CREATE schueler 'Ida';"], 0,
   "INSERT INTO … VALUES (…) legt einen neuen Datensatz an.")
free("Entwirf eine Tabelle für die Bücher einer Schulbibliothek. Gib mindestens vier Attribute an und begründe, welches der Primärschlüssel ist.",
     "Tabelle buch: buch_id (Primärschlüssel, eindeutige Nummer), titel, autor, erscheinungsjahr, standort. Der Titel eignet sich nicht als Schlüssel, weil es mehrere Exemplare oder gleichnamige Bücher geben kann.",
     ["mindestens vier sinnvolle Attribute", "Primärschlüssel benannt", "Eindeutigkeit begründet"])
sql("Welchen Wert liefert die Abfrage?", "SELECT COUNT(*) FROM schueler WHERE punkte < 35;",
    "Weniger als 35 Punkte haben Ben (29) und Noah (31). Jonas und Paul haben genau 35.", kind="value")
sql("Welchen Wert liefert die Abfrage?", "SELECT AVG(punkte) FROM schueler WHERE klasse = '10a';",
    "AVG berechnet den Durchschnitt: (29 + 45) : 2 = 37.", kind="value")
mc("Welche Abfrage liefert die Namen aller Schüler mit mehr als 40 Punkten, alphabetisch sortiert?",
   ["SELECT name FROM schueler WHERE punkte > 40 ORDER BY name;", "SELECT name FROM schueler ORDER BY punkte > 40;",
    "SELECT name WHERE punkte > 40 FROM schueler;", "SELECT punkte > 40 FROM name;"], 0,
   "Reihenfolge: SELECT – FROM – WHERE – ORDER BY.")
mc("Warum speichert man die Klassenlehrerin nicht in jeder Schülerzeile, sondern in einer eigenen Tabelle klasse?",
   ["um Redundanz und Widersprüche beim Ändern zu vermeiden", "weil Lehrernamen geheim sind", "weil Tabellen höchstens fünf Spalten haben dürfen",
    "weil SQL keine Namen speichern kann"], 0,
   "Wechselt die Lehrerin, ändert man nur eine Zeile in der Tabelle klasse statt vieler Schülerzeilen (Änderungsanomalie).")

# ------------------------------------------------------------------ Netzwerke
topic("netzwerke")
match("Ordne die Netzwerkbegriffe zu.", [["IP-Adresse", "Adresse eines Geräts im Netzwerk, z. B. 192.168.0.12"],
      ["DNS", "übersetzt Domainnamen wie schule.de in IP-Adressen"], ["HTTP", "Protokoll zum Abrufen von Webseiten"],
      ["Router", "verbindet Netzwerke und leitet Datenpakete weiter"], ["Switch", "verbindet Geräte innerhalb eines lokalen Netzes"]],
      "Diese Bausteine sorgen dafür, dass eine Webseite bei dir ankommt.")
mc("Was ist ein Protokoll in der Informatik?", ["eine feste Vereinbarung, wie Geräte Daten austauschen",
   "eine Liste aller Fehler", "ein Kabeltyp", "ein Virenscanner"], 0,
   "Damit sich Geräte verstehen, müssen sie dieselben Regeln einhalten, z. B. HTTP, TCP oder IP.")
mc("Wofür steht DNS?", ["Domain Name System", "Digital Network Service", "Data Node Switch", "Direct Net Server"], 0,
   "Das DNS ist wie ein Telefonbuch des Internets: Name rein, IP-Adresse raus.")
mc("Du tippst eine Webadresse ein. Was passiert zuerst?", ["Der Rechner fragt beim DNS-Server nach der IP-Adresse.",
   "Die Webseite wird ausgedruckt.", "Der Server schickt sofort ein Virus-Update.", "Der Router löscht alte Daten."], 0,
   "Ohne IP-Adresse weiß dein Rechner nicht, wohin er die Anfrage schicken soll.")
order("Bringe den Abruf einer Webseite in die richtige Reihenfolge.",
      ["Adresse im Browser eingeben", "DNS liefert die IP-Adresse des Webservers", "Browser schickt eine HTTP-Anfrage (GET)",
       "Webserver schickt die HTML-Datei zurück", "Browser stellt die Seite dar"],
      "Das ist das Client-Server-Prinzip: Der Browser (Client) fragt, der Webserver antwortet.")
match("Ordne zu: Client oder Server?", [["Browser auf deinem Handy", "Client (stellt Anfragen)"],
      ["Rechner, der eine Webseite bereitstellt", "Server (beantwortet Anfragen)"]],
      "Client heißt Kunde, Server heißt Diener.")
multi("Welche sind gültige IPv4-Adressen?", ["192.168.1.20", "10.0.0.1", "256.10.4.1", "172.16.300.2", "8.8.8.8"], [0, 1, 4],
      "Jeder der vier Teile muss zwischen 0 und 255 liegen. 256 und 300 sind zu groß.", "Ein Teil ist ein Byte.")
tf("Die Adresse 192.168.0.300 ist eine gültige IPv4-Adresse.", False, "300 ist größer als 255 und passt nicht in ein Byte.")
calc("Aus wie vielen Bit besteht eine IPv4-Adresse?", "32 Bit", "4 Teile zu je 8 Bit = 32 Bit.")
calc("Aus wie vielen Bit besteht eine IPv6-Adresse?", "128 Bit", "IPv6 nutzt 128 Bit, weil die IPv4-Adressen knapp wurden.")
calc("Wie viele verschiedene Werte kann ein Teil einer IPv4-Adresse annehmen?", "256", "Ein Teil hat 8 Bit: 0 bis 255, also 256 Werte.")
mc("Warum wurde IPv6 eingeführt?", ["Es gibt nicht genug IPv4-Adressen für alle Geräte.", "IPv4 war zu teuer.",
   "IPv4 konnte keine Bilder übertragen.", "IPv6 ist nur für Handys."], 0,
   "IPv4 bietet nur gut 4 Milliarden Adressen. Mit Smartphones und smarten Geräten reicht das nicht.")
match("Ordne die Protokolle ihrer Aufgabe zu.", [["HTTP", "Webseiten übertragen"], ["HTTPS", "Webseiten verschlüsselt übertragen"],
      ["SMTP", "E-Mails versenden"], ["IMAP", "E-Mails auf dem Server abrufen und verwalten"], ["DNS", "Namen in IP-Adressen auflösen"]],
      "Jeder Internetdienst nutzt eigene Protokolle.")
mc("Woran erkennst du im Browser, dass die Verbindung verschlüsselt ist?", ["Die Adresse beginnt mit https:// (oft mit Schloss-Symbol).",
   "Die Seite ist bunt.", "Die Adresse endet auf .de.", "Die Seite lädt besonders schnell."], 0,
   "Das S steht für secure. Die Daten zwischen Browser und Server sind dann verschlüsselt.")
match("Ordne die Teile der URL https://www.schule.de/plan/index.html zu.",
      [["https", "Protokoll"], ["www.schule.de", "Domainname (Rechnername)"], ["/plan/index.html", "Pfad zur Datei auf dem Server"]],
      "Eine URL sagt, wie (Protokoll), wo (Server) und was (Pfad) abgerufen wird.")
short("Wie heißt die Top-Level-Domain in der Adresse www.beispiel.de?", ["de", ".de"],
      "Die Top-Level-Domain steht ganz rechts. .de steht für Deutschland.")
mc("Was bedeutet der HTTP-Statuscode 404?", ["Seite nicht gefunden", "alles in Ordnung", "Server überlastet", "Zugriff erlaubt"], 0,
   "404 Not Found: Die angefragte Datei gibt es auf dem Server nicht. 200 bedeutet OK.")
mc("Mit welcher HTTP-Methode fordert der Browser normalerweise eine Webseite an?", ["GET", "PUT", "DELETE", "SEND"], 0,
   "GET holt eine Ressource vom Server. POST schickt z. B. Formulardaten.")
mc("Warum werden Daten im Internet in kleine Pakete zerlegt?", ["Pakete können verschiedene Wege nehmen, und bei Fehlern muss nur ein Paket neu gesendet werden.",
   "Damit sie nicht gelesen werden können.", "Weil Kabel nur kleine Dateien kennen.", "Damit die Datei größer wird."], 0,
   "Das nennt man Paketvermittlung. Das Protokoll TCP setzt die Pakete beim Empfänger wieder richtig zusammen.")
mc("Welches Protokoll sorgt dafür, dass alle Pakete vollständig und in der richtigen Reihenfolge ankommen?", ["TCP", "DNS", "HTML", "USB"], 0,
   "TCP nummeriert die Pakete und fordert fehlende neu an. IP kümmert sich um die Adressierung.")
match("Ordne die Netzwerkarten zu.", [["LAN", "lokales Netz, z. B. in der Schule"], ["WLAN", "lokales Funknetz"],
      ["WAN", "Netz über große Entfernungen, z. B. das Internet"]],
      "L = local, W = wide, WLAN = wireless LAN.")
mc("Welches Gerät verbindet dein Heimnetz mit dem Internet?", ["Router", "Drucker", "Tastatur", "Monitor"], 0,
   "Der Router leitet Pakete zwischen dem Heimnetz und dem Netz des Anbieters weiter.")
mc("Was ist eine MAC-Adresse?", ["eine feste Hardwareadresse einer Netzwerkkarte", "die IP-Adresse eines Apple-Computers",
   "ein Passwort für das WLAN", "die Adresse einer Webseite"], 0, "Die MAC-Adresse ist vom Hersteller vergeben und dient im lokalen Netz.")
calc("Eine Datei ist 100 Megabyte groß. Die Leitung schafft 50 Megabit pro Sekunde. Wie viele Sekunden dauert der Download mindestens?",
     "16 s", "100 MB = 800 Megabit. 800 : 50 = 16 Sekunden.", "1 Byte = 8 Bit. Erst in Megabit umrechnen!")
calc("Ein Video mit 600 Megabyte wird mit 100 Megabit pro Sekunde geladen. Wie viele Sekunden dauert das mindestens?", "48 s",
     "600 MB = 4800 Megabit. 4800 : 100 = 48 s.", "Mal 8, dann teilen.")
calc("Wie viele Megabyte werden bei 16 Megabit pro Sekunde in 10 Sekunden übertragen?", "20 MB",
     "16 Mbit/s · 10 s = 160 Megabit = 20 Megabyte.")
mc("Was beschreibt die Bandbreite einer Internetleitung?", ["die Datenmenge, die pro Sekunde übertragen werden kann",
   "die Länge des Kabels", "die Anzahl der Webseiten", "die Größe des Bildschirms"], 0, "Sie wird z. B. in Mbit/s angegeben.")
order("Bringe den Weg einer E-Mail in die richtige Reihenfolge.",
      ["Mia schreibt die Mail in ihrem Mailprogramm", "Mailprogramm sendet sie per SMTP an Mias Mailserver",
       "Mias Mailserver leitet sie an Bens Mailserver weiter", "Ben ruft sie per IMAP von seinem Mailserver ab"],
      "E-Mails werden über Mailserver zugestellt. Der Empfänger muss nicht online sein, wenn die Mail ankommt.")
tf("Eine E-Mail kann nur zugestellt werden, wenn der Empfänger gerade online ist.", False,
   "Die Mail wartet auf dem Mailserver des Empfängers, bis sie abgerufen wird.")
tf("Bei einer unverschlüsselten E-Mail können Stationen auf dem Übertragungsweg den Inhalt mitlesen.", True,
   "Eine normale E-Mail ist wie eine Postkarte. Für Geheimes nutzt man Ende-zu-Ende-Verschlüsselung.")
tf("Das Internet und das World Wide Web sind genau dasselbe.", False,
   "Das Internet ist das weltweite Netz. Das WWW ist ein Dienst darin, so wie E-Mail oder Videotelefonie.")
tf("Ein Router kann Pakete über verschiedene Wege zum Ziel weiterleiten.", True, "Fällt eine Verbindung aus, nehmen die Pakete einen anderen Weg.")
short("Wie heißt die Auszeichnungssprache, in der Webseiten geschrieben werden (Abkürzung)?", ["HTML", "Hypertext Markup Language"],
      "HTML beschreibt den Aufbau einer Webseite mit Tags wie <h1> oder <p>.")
short("Welcher Befehl prüft, ob ein Rechner im Netzwerk erreichbar ist, und misst die Antwortzeit?", ["ping"],
      "ping schickt kleine Testpakete und wartet auf die Antwort.")
short("Welches Programm auf deinem Rechner fordert Webseiten an und stellt sie dar?", ["Browser", "Webbrowser"],
      "Beispiele: Firefox, Chrome, Safari, Edge.")
cloze("Im HTML-Code <a href=\"https://www.schule.de\">Schule</a> ist a das Tag für einen ___. Das Attribut href enthält das ___.",
      [["Link", "Hyperlink", "Verweis"], ["Linkziel", "Ziel", "Ziel des Links", "URL", "Adresse"]],
      "Klickt man auf „Schule“, öffnet der Browser die angegebene URL.")
cloze("Eine IPv4-Adresse besteht aus ___ Zahlen, die durch ___ getrennt sind.", [["4", "vier"], ["Punkte", "Punkt"]],
      "Beispiel: 192.168.0.1.")
mc("Welche Adresse ist für das eigene Gerät reserviert (localhost)?", ["127.0.0.1", "8.8.8.8", "255.255.255.255", "1.2.3.4"], 0,
   "127.0.0.1 zeigt immer auf den eigenen Rechner.")
mc("Was bewirkt ein Cache im Browser?", ["Bereits geladene Dateien werden gespeichert, damit Seiten schneller laden.",
   "Er blockiert alle Werbung.", "Er verschlüsselt alle Seiten.", "Er erhöht die Bandbreite der Leitung."], 0,
   "Bilder oder Stylesheets müssen dann nicht jedes Mal neu übertragen werden.")
mc("Wie arbeitet eine Suchmaschine im Kern?", ["Programme (Crawler) durchsuchen das Netz und legen einen Index an, in dem dann gesucht wird.",
   "Sie durchsucht bei jeder Anfrage das ganze Internet live.", "Menschen beantworten jede Anfrage.", "Sie kennt nur Seiten, die bezahlt haben."], 0,
   "Bei der Suche wird nur der vorbereitete Index durchsucht. Danach werden die Treffer nach Relevanz sortiert.")
multi("Welche Geräte sind typische Netzwerkkomponenten?", ["Router", "Switch", "Access Point", "Maus", "Lautsprecher"], [0, 1, 2],
      "Der Access Point stellt ein WLAN bereit. Maus und Lautsprecher sind Ein- und Ausgabegeräte.")
mc("Was ist eine Firewall?", ["ein Filter, der Netzwerkverkehr nach Regeln erlaubt oder blockiert", "ein Brandschutzgerät für Server",
   "ein besonders schnelles Kabel", "eine Suchmaschine"], 0, "Sie schützt ein Netz oder einen Rechner vor unerwünschten Verbindungen.")
match("Ordne die Portnummern den Diensten zu.", [["80", "HTTP"], ["443", "HTTPS"], ["25", "SMTP"], ["53", "DNS"]],
      "Ein Port legt fest, welcher Dienst auf dem Rechner die Daten bekommt.")
free("Erkläre einem jüngeren Kind, was passiert, wenn es im Browser www.schule.de eintippt. Verwende die Begriffe DNS, IP-Adresse, Client und Server.",
     "Der Browser (Client) kennt nur den Namen. Er fragt beim DNS, welche IP-Adresse dazu gehört, ähnlich wie im Telefonbuch. Dann schickt er an diese Adresse eine Anfrage an den Webserver. Der Server schickt die Webseite in Paketen zurück, und der Browser zeigt sie an.",
     ["DNS als Namensauflösung", "IP-Adresse als Ziel", "Client fragt, Server antwortet", "kindgerecht erklärt"])
calc("Wie viele Sekunden dauert es mindestens, ein 5 Megabyte großes Foto über eine Leitung mit 8 Megabit pro Sekunde hochzuladen?", "5 s",
     "5 MB = 40 Megabit. 40 : 8 = 5 Sekunden.")
mc("Welches Gerät schickt im lokalen Netz Datenpakete gezielt nur an das richtige Gerät?", ["Switch", "Modem", "Repeater", "Beamer"], 0,
   "Ein Switch merkt sich die MAC-Adressen und leitet gezielt weiter.")
tf("Jedes Gerät, das direkt mit dem Internet kommuniziert, braucht eine IP-Adresse.", True, "Ohne Adresse könnten die Antwortpakete nicht zugestellt werden.")
mc("Welches Protokoll vergibt im Heimnetz automatisch IP-Adressen an neue Geräte?", ["DHCP", "HTTP", "SMTP", "FTP"], 0,
   "Der Router arbeitet meist als DHCP-Server und teilt jedem Gerät eine freie Adresse zu.")
short("Wie heißt das Protokoll, das zusammen mit TCP die Grundlage des Internets bildet und für die Adressierung zuständig ist?",
      ["IP", "Internet Protocol", "Internetprotokoll"], "Man spricht deshalb von TCP/IP.")

# ------------------------------------------------------------------ Verschlüsselung
topic("verschluesselung")
for klar, k in [("HALLO", 3), ("SCHULE", 3), ("ZEBRA", 2), ("INFORMATIK", 1), ("XYZ", 4), ("GEHEIM", 5)]:
    g = caesar(klar, k)
    short(f"Verschlüssele „{klar}“ mit der Caesar-Verschiebung um {k} (A wird zu {caesar('A', k)}).", casevar(g),
          f"Jeder Buchstabe rückt {k} Stellen weiter: {klar} → {g}. Nach Z geht es mit A weiter.",
          "Schreib dir das Alphabet auf.", exact=True)
for klar, k in [("KATZE", 3), ("PIZZA", 1), ("APFEL", 2), ("WINTER", 4), ("BUCH", 10)]:
    g = caesar(klar, k)
    short(f"Entschlüssele den Caesar-Geheimtext „{g}“. Der Schlüssel ist {k} (beim Verschlüsseln wurde um {k} verschoben).", casevar(klar),
          f"Zum Entschlüsseln schiebt man um {k} Stellen zurück: {g} → {klar}.", "Rückwärts im Alphabet zählen.", exact=True)
match("Ordne die Begriffe der Kryptologie zu.", [["Klartext", "die lesbare Originalnachricht"], ["Geheimtext", "die verschlüsselte Nachricht"],
      ["Schlüssel", "die geheime Information, mit der ver- und entschlüsselt wird"],
      ["Verschlüsselungsverfahren", "der Algorithmus, nach dem verschlüsselt wird"]],
      "Beim Caesar-Verfahren ist das Verfahren „verschieben“, der Schlüssel die Zahl der Stellen.")
calc("Wie viele sinnvolle Schlüssel gibt es bei der Caesar-Verschlüsselung (deutsches Alphabet ohne Umlaute, 26 Buchstaben)?", "25",
     "Verschiebungen um 1 bis 25 sind möglich. Um 26 (oder 0) zu verschieben, ändert nichts.")
mc("Warum ist die Caesar-Verschlüsselung heute unsicher?", ["Man kann alle 25 Schlüssel in kurzer Zeit ausprobieren.",
   "Sie funktioniert nur mit Großbuchstaben.", "Sie ist verboten.", "Sie braucht einen Computer."], 0,
   "Ausprobieren aller Schlüssel heißt Brute-Force-Angriff.")
mc("Was ist eine Häufigkeitsanalyse?", ["Man zählt, welche Buchstaben im Geheimtext am häufigsten vorkommen, und schließt daraus auf den Klartext.",
   "Man misst, wie oft eine Nachricht verschickt wurde.", "Man prüft die Länge des Schlüssels mit einem Lineal.", "Man zählt die Wörter im Klartext."], 0,
   "Im Deutschen ist E der häufigste Buchstabe. Ist im Geheimtext H am häufigsten, war der Caesar-Schlüssel vermutlich 3.")
short("Welcher Buchstabe ist in deutschen Texten am häufigsten?", ["E"], "Danach folgen N, I, S und R.")
short("In einem Caesar-Geheimtext kommt der Buchstabe I am häufigsten vor. Er steht vermutlich für E. Um wie viele Stellen wurde verschoben?",
      ["4", "vier"], "Von E nach I sind es 4 Stellen: E → F → G → H → I.", "Zähle von E bis I.")
tf("Bei der Caesar-Verschlüsselung wird zum Ver- und Entschlüsseln derselbe Schlüssel benutzt.", True,
   "Solche Verfahren heißen symmetrisch.")
match("Ordne zu: symmetrisch oder asymmetrisch?", [["symmetrische Verschlüsselung", "Beide Seiten nutzen denselben geheimen Schlüssel."],
      ["asymmetrische Verschlüsselung", "Es gibt einen öffentlichen und einen privaten Schlüssel."]],
      "Asymmetrische Verfahren lösen das Problem, wie man einen Schlüssel sicher austauscht.")
mc("Lea will Jonas eine geheime Nachricht asymmetrisch verschlüsselt schicken. Mit welchem Schlüssel verschlüsselt sie?",
   ["mit dem öffentlichen Schlüssel von Jonas", "mit ihrem eigenen privaten Schlüssel", "mit dem privaten Schlüssel von Jonas",
    "ganz ohne Schlüssel"], 0,
   "Den öffentlichen Schlüssel von Jonas darf jeder kennen. Entschlüsseln kann aber nur Jonas mit seinem privaten Schlüssel.")
mc("Mit welchem Schlüssel entschlüsselt Jonas die Nachricht von Lea?", ["mit seinem privaten Schlüssel", "mit seinem öffentlichen Schlüssel",
   "mit dem öffentlichen Schlüssel von Lea", "mit dem Caesar-Schlüssel 3"], 0,
   "Der private Schlüssel bleibt immer geheim beim Besitzer.")
mc("Welches Bild beschreibt die asymmetrische Verschlüsselung gut?", ["ein offener Briefkasten: Jeder kann etwas einwerfen, nur der Besitzer hat den Schlüssel zum Öffnen.",
   "ein Tagebuch mit einem Schloss, dessen Schlüssel zwei Freunde teilen.", "eine Postkarte ohne Umschlag.", "ein Zettel in einer Flasche."], 0,
   "Der Einwurfschlitz entspricht dem öffentlichen Schlüssel, der Briefkastenschlüssel dem privaten.")
tf("Den öffentlichen Schlüssel darf man ohne Gefahr allen Menschen geben.", True,
   "Mit ihm kann man nur verschlüsseln (oder Signaturen prüfen), aber nichts entschlüsseln.")
tf("Den privaten Schlüssel sollte man per E-Mail an Freunde schicken, damit sie einem schreiben können.", False,
   "Der private Schlüssel bleibt geheim. Zum Schreiben brauchen andere nur den öffentlichen Schlüssel.")
mc("Was ist das größte Problem symmetrischer Verfahren?", ["Der gemeinsame Schlüssel muss vorher sicher ausgetauscht werden.",
   "Sie sind immer sehr langsam.", "Sie funktionieren nur auf Papier.", "Man kann keine Zahlen verschlüsseln."], 0,
   "Wer den Schlüssel beim Austausch abfängt, kann alles mitlesen. Asymmetrische Verfahren lösen das.")
mc("Wozu dient eine digitale Signatur?", ["Sie zeigt, dass eine Nachricht wirklich vom Absender stammt und nicht verändert wurde.",
   "Sie macht eine Nachricht größer.", "Sie löscht eine Nachricht nach dem Lesen.", "Sie ersetzt die IP-Adresse."], 0,
   "Der Absender signiert mit seinem privaten Schlüssel. Jeder kann mit dem öffentlichen Schlüssel prüfen.")
short("Wie heißt die Verschlüsselungsmaschine, die im Zweiten Weltkrieg von der deutschen Wehrmacht benutzt und in Bletchley Park geknackt wurde?",
      ["Enigma", "die Enigma"], "An der Entschlüsselung war unter anderem der Mathematiker Alan Turing beteiligt.")
short("Welcher britische Mathematiker half beim Knacken der Enigma und gilt als ein Begründer der Informatik?", ["Alan Turing", "Turing"],
      "Nach ihm ist die Turingmaschine benannt, ein Modell für jeden Computer.")
mc("Was ist eine Skytale?", ["ein Holzstab, um den ein Band gewickelt wird; die Buchstaben werden dabei umgestellt",
   "ein Gerät zum Verschieben von Buchstaben um 3", "eine moderne App", "ein Code aus Punkten und Strichen"], 0,
   "Die Skytale stammt aus dem antiken Sparta. Sie ist ein Transpositionsverfahren: Die Buchstaben bleiben, nur die Reihenfolge ändert sich.")
match("Ordne die Verfahren der Art zu.", [["Caesar", "Ersetzung (Substitution): jeder Buchstabe wird durch einen anderen ersetzt"],
      ["Skytale", "Umstellung (Transposition): die Reihenfolge der Buchstaben ändert sich"]],
      "Viele moderne Verfahren kombinieren beide Ideen.")
mc("Was besagt das Prinzip von Kerckhoffs?", ["Die Sicherheit darf nur von der Geheimhaltung des Schlüssels abhängen, nicht des Verfahrens.",
   "Ein Verfahren ist nur sicher, wenn es geheim bleibt.", "Jeder Schlüssel muss 3 sein.", "Man darf nur Zahlen verschlüsseln."], 0,
   "Gute Verfahren wie AES sind öffentlich bekannt und trotzdem sicher, solange der Schlüssel geheim bleibt.")
calc("Ein Schlüssel ist 4 Bit lang. Wie viele verschiedene Schlüssel gibt es?", "16", "2⁴ = 16.")
calc("Ein Schlüssel ist 10 Bit lang. Wie viele verschiedene Schlüssel gibt es?", "1024", "2¹⁰ = 1024.")
mc("Wie ändert sich die Zahl möglicher Schlüssel, wenn man den Schlüssel um 1 Bit verlängert?", ["Sie verdoppelt sich.", "Sie steigt um 1.",
   "Sie bleibt gleich.", "Sie halbiert sich."], 0, "Jedes zusätzliche Bit verdoppelt die Möglichkeiten. Deshalb sind 128-Bit-Schlüssel praktisch nicht zu erraten.")
order("Bringe den Ablauf einer verschlüsselten Nachricht in die richtige Reihenfolge.",
      ["Absender schreibt den Klartext", "Klartext wird mit dem Schlüssel verschlüsselt", "Geheimtext wird übertragen",
       "Empfänger entschlüsselt mit dem passenden Schlüssel", "Empfänger liest den Klartext"],
      "Wer den Geheimtext unterwegs abfängt, kann ohne Schlüssel nichts damit anfangen.")
cloze("Bei der Caesar-Verschlüsselung mit Schlüssel 3 wird A zu ___ und X zu ___.", [["D"], ["A"]],
      "A + 3 = D. X + 3: Y, Z, dann wieder A.", "Nach Z fängt das Alphabet wieder bei A an.", exact=True)
cloze("Ein Verfahren mit einem öffentlichen und einem privaten Schlüssel heißt ___ Verschlüsselung. Ein bekanntes Beispiel ist ___.",
      [["asymmetrische", "asymmetrisch"], ["RSA"]], "RSA ist nach Rivest, Shamir und Adleman benannt.")
out("Was gibt das Programm aus? (Caesar-Verschiebung)",
    "text = \"ABC\"\nschluessel = 2\ngeheim = \"\"\nfor z in text:\n    geheim = geheim + chr(ord(z) + schluessel)\nprint(geheim)",
    "Jeder Buchstabencode wird um 2 erhöht: A → C, B → D, C → E.", "ord liefert den Code, chr macht wieder ein Zeichen daraus.")
mc("Welches Problem hat dieses Programm, wenn man „XYZ“ mit Schlüssel 3 verschlüsselt?",
   ["Es entstehen Sonderzeichen statt A, B, C, weil nach Z nicht wieder bei A begonnen wird.", "Es stürzt immer ab.",
    "Es entschlüsselt statt zu verschlüsseln.", "Es gibt keine Probleme."], 0,
   "Man braucht die Rechnung modulo 26: (Position + Schlüssel) % 26.", "Was kommt nach Z im ASCII-Code?",
   text="text = \"XYZ\"\nschluessel = 3\ngeheim = \"\"\nfor z in text:\n    geheim = geheim + chr(ord(z) + schluessel)\nprint(geheim)")
tf("Eine Ende-zu-Ende-Verschlüsselung bedeutet, dass nur Absender und Empfänger die Nachricht lesen können, nicht der Anbieter des Messengers.", True,
   "Der Server leitet nur Geheimtext weiter.")
tf("HTTPS nutzt Verschlüsselung, damit Passwörter nicht im Klartext durchs Netz gehen.", True,
   "Beim Verbindungsaufbau wird asymmetrisch ein gemeinsamer Schlüssel vereinbart, danach wird symmetrisch und schnell verschlüsselt.")
tf("Wer einen Geheimtext abfängt, kann ihn bei einem guten modernen Verfahren ohne Schlüssel in wenigen Minuten lesen.", False,
   "Bei Verfahren wie AES würde selbst das Durchprobieren aller Schlüssel mit allen Computern der Welt Milliarden Jahre dauern.")
short("Wie nennt man das Ausprobieren aller möglichen Schlüssel?", ["Brute-Force-Angriff", "Brute Force", "Brute-Force", "Brute-Force-Methode", "rohe Gewalt"],
      "Brute force heißt „rohe Gewalt“. Lange Schlüssel und Passwörter machen diesen Angriff aussichtslos.")
short("Wie heißt die Wissenschaft vom Ver- und Entschlüsseln (Oberbegriff für Kryptographie und Kryptoanalyse)?",
      ["Kryptologie"], "Kryptographie = Verschlüsseln, Kryptoanalyse = Knacken.")
mc("Bei der Vigenère-Verschlüsselung wird jeder Buchstabe mit einem anderen Caesar-Schlüssel verschoben, der aus einem Schlüsselwort kommt. Was ist der Vorteil?",
   ["Ein Buchstabe wird nicht immer gleich verschlüsselt, das erschwert die Häufigkeitsanalyse.", "Man braucht keinen Schlüssel.",
    "Der Text wird kürzer.", "Man kann nur Zahlen verschlüsseln."], 0,
   "Das E im Klartext wird mal zu einem, mal zu einem anderen Buchstaben.")
short("Vigenère mit Schlüsselwort „BC“ (B = Verschiebung um 1, C = um 2, abwechselnd): Wie lautet der Geheimtext zu „AAAA“?",
      ["BCBC", "bcbc", "Bcbc"], "A + 1 = B, A + 2 = C, dann wieder von vorn: BCBC.", exact=True)
free("Erkläre, warum man bei der asymmetrischen Verschlüsselung den öffentlichen Schlüssel ohne Risiko veröffentlichen kann.",
     "Mit dem öffentlichen Schlüssel kann man Nachrichten nur verschlüsseln. Zum Entschlüsseln braucht man den passenden privaten Schlüssel, und den kennt nur der Empfänger. Aus dem öffentlichen Schlüssel kann man den privaten praktisch nicht berechnen.",
     ["öffentlich: nur verschlüsseln", "privat: entschlüsseln, bleibt geheim", "privater Schlüssel nicht ableitbar"])
mc("Ein Caesar-Geheimtext lautet „FDHVDU“. Welcher Klartext steckt vermutlich dahinter?", ["CAESAR", "BAUMER", "DOKTOR", "FALTER"], 0,
   "Mit Schlüssel 3 rückwärts: F → C, D → A, H → E, V → S, D → A, U → R.", "Probiere den klassischen Schlüssel 3.")
match("Ordne die Personen und Verfahren zu.", [["Julius Caesar", "Verschiebung der Buchstaben im Alphabet"],
      ["Alan Turing", "Entschlüsselung der Enigma"], ["Rivest, Shamir, Adleman", "asymmetrisches Verfahren RSA"]],
      "Die Geschichte der Kryptologie reicht von der Antike bis zur heutigen Internetsicherheit.")

# ------------------------------------------------------------------ Datenschutz und IT-Sicherheit
topic("sicherheit")
mc("Was sind personenbezogene Daten?", ["alle Angaben, die sich einer bestimmten Person zuordnen lassen",
   "nur der Name einer Person", "nur Daten von Prominenten", "nur Daten auf Papier"], 0,
   "Dazu gehören Name, Adresse, Geburtsdatum, Fotos, Standort, IP-Adresse und vieles mehr.")
multi("Welche Angaben sind personenbezogene Daten?", ["Handynummer von Lea", "Foto von Ben", "Wohnadresse von Mia",
      "die Durchschnittstemperatur in Erfurt", "die Zahl Pi"], [0, 1, 2],
      "Temperatur und Pi lassen sich keiner Person zuordnen.")
short("Wie heißt die europäische Verordnung, die seit 2018 den Schutz personenbezogener Daten regelt (Abkürzung)?",
      ["DSGVO", "DS-GVO", "Datenschutz-Grundverordnung"], "DSGVO steht für Datenschutz-Grundverordnung.")
match("Ordne die Rechte nach der DSGVO zu.", [["Recht auf Auskunft", "Ich darf erfahren, welche Daten über mich gespeichert sind."],
      ["Recht auf Löschung", "Ich kann verlangen, dass nicht mehr nötige Daten gelöscht werden."],
      ["Recht auf Berichtigung", "Falsche Daten müssen korrigiert werden."],
      ["Widerspruchsrecht", "Ich kann der Nutzung meiner Daten für bestimmte Zwecke widersprechen."]],
      "Diese Rechte hat jede Person gegenüber Unternehmen und Behörden.")
mc("Was bedeutet Datensparsamkeit (Datenminimierung)?", ["Es werden nur so viele Daten erhoben, wie für den Zweck nötig sind.",
   "Daten werden komprimiert gespeichert.", "Man löscht jeden Tag alle Daten.", "Man kauft möglichst kleine Festplatten."], 0,
   "Für einen Newsletter braucht man z. B. die E-Mail-Adresse, aber nicht das Geburtsdatum.")
calc("Ab welchem Alter dürfen Jugendliche in Deutschland nach der DSGVO selbst in die Datenverarbeitung durch Onlinedienste einwilligen?",
     "16", "Unter 16 Jahren müssen die Eltern zustimmen (Art. 8 DSGVO).")
match("Ordne die Schadprogramme ihrer Beschreibung zu.", [["Virus", "hängt sich an andere Dateien und verbreitet sich, wenn sie geöffnet werden"],
      ["Wurm", "verbreitet sich selbstständig über Netzwerke"], ["Trojaner", "tarnt sich als nützliches Programm und öffnet heimlich Zugänge"],
      ["Ransomware", "verschlüsselt Dateien und verlangt Lösegeld"], ["Spyware", "spioniert Nutzer heimlich aus"]],
      "Der Oberbegriff für Schadprogramme ist Malware.")
short("Wie heißt der Oberbegriff für Schadsoftware wie Viren, Würmer und Trojaner?", ["Malware", "Schadsoftware", "Schadprogramme"],
      "Malware kommt von malicious software, bösartige Software.")
mc("Was ist Phishing?", ["Betrüger versuchen mit gefälschten Nachrichten oder Webseiten, an Passwörter oder Kontodaten zu kommen.",
   "ein Online-Angelspiel", "das Sichern von Daten", "ein schnelles WLAN"], 0,
   "Das Wort ist an fishing (angeln) angelehnt: Es wird nach Passwörtern „geangelt“.")
multi("Woran erkennt man oft eine Phishing-Mail?", ["Zeitdruck („Ihr Konto wird in 24 Stunden gesperrt!“)",
      "Link führt auf eine seltsame Adresse", "Aufforderung, das Passwort einzugeben", "Absender ist die bekannte Schulleitung, die Mail enthält weder Link noch Anhang",
      "Rechtschreibfehler und allgemeine Anrede"], [0, 1, 2, 4],
      "Seriöse Firmen fragen nie per Mail nach Passwörtern. Auch eine korrekte Mail kann gefälscht sein, aber die Warnzeichen sind typisch.")
mc("Welches Passwort ist am sichersten?", ["k7#Lm!9qWz2&", "passwort123", "Mia2011", "123456"], 0,
   "Lange, zufällige Passwörter mit Groß- und Kleinbuchstaben, Ziffern und Sonderzeichen sind am schwersten zu erraten.")
calc("Eine PIN hat 4 Ziffern (0 bis 9). Wie viele verschiedene PINs gibt es?", "10000", "10 · 10 · 10 · 10 = 10⁴ = 10 000.")
calc("Ein Passwort besteht aus 3 Kleinbuchstaben (26 Buchstaben). Wie viele Möglichkeiten gibt es?", "17576", "26³ = 17 576.")
calc("Ein Angreifer probiert 1000 PINs pro Sekunde. Wie viele Sekunden braucht er höchstens für alle 4-stelligen PINs?", "10 s",
     "10 000 : 1000 = 10 Sekunden. Deshalb sperren Handys nach wenigen Fehlversuchen.")
mc("Wie verändert sich die Zahl der möglichen Passwörter, wenn ein Passwort aus Kleinbuchstaben um ein Zeichen länger wird?",
   ["Sie wird 26-mal so groß.", "Sie steigt um 26.", "Sie verdoppelt sich.", "Sie bleibt gleich."], 0,
   "Jede zusätzliche Stelle hat 26 Möglichkeiten, die mit allen bisherigen kombiniert werden.")
mc("Was ist eine Zwei-Faktor-Authentifizierung?", ["Anmeldung mit zwei verschiedenen Nachweisen, z. B. Passwort und Code aufs Handy",
   "zwei Passwörter, die man nacheinander eintippt", "Anmeldung an zwei Geräten gleichzeitig", "ein Passwort mit zwei Ziffern"], 0,
   "Die Faktoren kommen aus verschiedenen Bereichen: Wissen (Passwort), Besitz (Handy), Merkmal (Fingerabdruck).")
match("Ordne die Faktoren der Anmeldung zu.", [["Passwort", "Wissen"], ["Smartphone mit Code-App", "Besitz"], ["Fingerabdruck", "biometrisches Merkmal"]],
      "Bei 2FA kombiniert man zwei verschiedene Arten.")
mc("Warum sollte man nicht für alle Konten dasselbe Passwort nutzen?", ["Wird es bei einem Dienst gestohlen, sind alle Konten in Gefahr.",
   "Weil es sonst zu kurz ist.", "Weil Passwörter ablaufen.", "Weil das verboten ist."], 0,
   "Angreifer probieren gestohlene Zugangsdaten automatisch bei vielen Diensten aus. Ein Passwortmanager hilft beim Merken.")
mc("Warum sind Software-Updates wichtig?", ["Sie schließen Sicherheitslücken, die Angreifer ausnutzen könnten.",
   "Sie machen das Gerät immer langsamer.", "Sie löschen persönliche Daten.", "Sie sind nur für neue Funktionen da."], 0,
   "Viele Angriffe nutzen bekannte Lücken in veralteter Software.")
mc("Was beschreibt die 3-2-1-Regel für Backups?", ["3 Kopien, auf 2 verschiedenen Medien, davon 1 an einem anderen Ort",
   "3 Passwörter, 2 Geräte, 1 Konto", "alle 3 Tage 2 Dateien auf 1 Stick", "3 Viren, 2 Würmer, 1 Trojaner"], 0,
   "So übersteht man Festplattenschaden, Diebstahl, Brand oder Ransomware.")
mc("Was ist Social Engineering?", ["Menschen werden durch Tricks dazu gebracht, vertrauliche Informationen preiszugeben.",
   "das Programmieren sozialer Netzwerke", "eine Teamarbeit in der Schule", "ein Virenscanner"], 0,
   "Beispiel: Jemand ruft an, gibt sich als IT-Support aus und fragt nach dem Passwort.")
mc("Was sind Cookies im Browser?", ["kleine Dateien, in denen Webseiten Informationen über deinen Besuch speichern",
   "Viren aus dem Internet", "Werbebanner", "Teile des Arbeitsspeichers"], 0,
   "Cookies merken sich z. B. den Warenkorb. Tracking-Cookies verfolgen aber auch, welche Seiten man besucht.")
tf("Was einmal im Internet veröffentlicht wurde, lässt sich immer vollständig löschen.", False,
   "Andere können es kopiert, geteilt oder gespeichert haben. Das Netz „vergisst“ schlecht.")
tf("Ein Foto einer Mitschülerin darf man ohne ihre Erlaubnis im Internet veröffentlichen, wenn es lustig ist.", False,
   "Es gilt das Recht am eigenen Bild. Man braucht die Einwilligung der abgebildeten Person.")
tf("Seriöse Banken fragen niemals per E-Mail nach deinem Passwort oder deiner PIN.", True, "Solche Mails sind fast immer Phishing.")
tf("Ein öffentliches WLAN im Café ist für Online-Banking genauso sicher wie das eigene Heimnetz.", False,
   "Im offenen WLAN können andere eventuell mitlesen. Sensible Dinge besser nur über verschlüsselte Verbindungen oder das eigene Netz.")
tf("Auch eine IP-Adresse kann ein personenbezogenes Datum sein.", True, "Über den Internetanbieter lässt sie sich einem Anschluss zuordnen.")
tf("Ein Virenscanner schützt vollständig vor allen Gefahren im Internet.", False,
   "Er hilft, aber gegen Phishing, schwache Passwörter oder unvorsichtiges Teilen hilft nur eigenes Verhalten.")
order("Du hast eine verdächtige Mail angeklickt und dein Passwort eingegeben. Was tust du? Bringe in eine sinnvolle Reihenfolge.",
      ["Sofort das Passwort beim echten Dienst ändern", "Dasselbe Passwort auch bei anderen Diensten ändern",
       "Zwei-Faktor-Anmeldung einschalten", "Eltern oder Lehrkraft informieren und die Mail als Phishing melden"],
      "Schnell handeln: Zuerst den Zugang sichern, dann weitere Konten schützen und Hilfe holen.")
cloze("Ein sicheres Passwort ist ___ (mindestens 12 Zeichen), enthält verschiedene Zeichenarten und steht in keinem ___.",
      [["lang"], ["Wörterbuch", "Lexikon"]], "Angreifer probieren zuerst Wörter aus Wörterbüchern und bekannte Passwortlisten.")
cloze("Die Sicherheitsziele der IT-Sicherheit sind Vertraulichkeit, ___ (Daten sind unverändert) und ___ (Daten und Systeme sind erreichbar).",
      [["Integrität"], ["Verfügbarkeit"]], "Diese drei Schutzziele nennt man oft CIA: confidentiality, integrity, availability.")
match("Ordne das Schutzziel dem Angriff zu, der es verletzt.", [["Vertraulichkeit", "Jemand liest heimlich private Chats mit."],
      ["Integrität", "Jemand ändert unbemerkt eine Überweisung."], ["Verfügbarkeit", "Ein Server wird mit Anfragen überflutet und ist nicht erreichbar."]],
      "Jeder Angriff zielt auf mindestens eines der drei Schutzziele.")
short("Wie heißt eine Programmart, die Daten erpresserisch verschlüsselt und Lösegeld fordert?", ["Ransomware", "Erpressungstrojaner", "Erpressersoftware"],
      "Gegen Ransomware helfen vor allem regelmäßige Backups, die nicht ständig angeschlossen sind.")
short("Wie nennt man Programme, die Zugangsdaten sicher verschlüsselt speichern, sodass man sich nur ein Hauptpasswort merken muss?",
      ["Passwortmanager", "Passwort-Manager", "Passwortverwaltung"], "Er kann auch lange, zufällige Passwörter erzeugen.")
mc("Was sind Datenspuren?", ["Informationen, die beim Nutzen digitaler Dienste über dich entstehen, z. B. Standort, Suchanfragen, Likes",
   "Kratzer auf dem Display", "gelöschte Dateien im Papierkorb", "Fingerabdrücke auf der Tastatur"], 0,
   "Aus vielen kleinen Spuren lassen sich Profile über Interessen und Gewohnheiten erstellen.")
mc("Eine Taschenlampen-App möchte Zugriff auf deine Kontakte und deinen Standort. Was ist sinnvoll?",
   ["Zugriff verweigern, weil die App diese Daten für ihre Funktion nicht braucht", "Zugriff erlauben, sonst geht das Licht nicht",
    "das Handy neu kaufen", "allen Apps immer alles erlauben"], 0,
   "Berechtigungen sollten zum Zweck passen. Unnötige Zugriffe sind oft ein Zeichen für Datensammelei.")
multi("Welche Maßnahmen schützen deine Daten?", ["regelmäßige Updates", "Zwei-Faktor-Anmeldung", "Backups", "überall dasselbe Passwort",
      "Links in unbekannten Mails sofort anklicken"], [0, 1, 2], "Das gleiche Passwort überall und unbedachtes Klicken sind typische Fehler.")
mc("Was bedeutet der Grundsatz „Zweckbindung“ im Datenschutz?", ["Daten dürfen nur für den Zweck genutzt werden, für den sie erhoben wurden.",
   "Daten müssen einen Zweck im Namen tragen.", "Jeder Zweck ist erlaubt.", "Daten dürfen nie gespeichert werden."], 0,
   "Die Schule darf die Adresse für Elternbriefe nutzen, aber nicht an eine Werbefirma weitergeben.")
mc("Was macht ein Datenschutzbeauftragter?", ["Er achtet darauf, dass eine Organisation die Datenschutzregeln einhält.",
   "Er repariert Computer.", "Er löscht alle Daten.", "Er programmiert Webseiten."], 0,
   "Schulen, Behörden und viele Firmen müssen einen Datenschutzbeauftragten haben.")
tf("Wer im Netz einen Spitznamen benutzt, hinterlässt keine Datenspuren.", False,
   "Auch mit Spitznamen entstehen Spuren, z. B. über IP-Adresse, Gerät, Standort und Verhalten.")
calc("Ein Passwort hat 8 Zeichen aus 10 Ziffern. Wie viele Möglichkeiten gibt es? (Angabe als Zahl)", "100000000",
     "10⁸ = 100 000 000 (100 Millionen).")
free("Begründe, warum man in sozialen Netzwerken nicht seine Wohnadresse und Urlaubspläne öffentlich teilen sollte. Nenne zwei Gefahren.",
     "Fremde können erfahren, wo man wohnt und wann niemand zu Hause ist (Einbruchsgefahr). Außerdem lassen sich daraus Profile erstellen, die für Betrug, Stalking oder gezielte Werbung genutzt werden. Einmal Veröffentlichtes lässt sich kaum zurückholen.",
     ["mindestens zwei Gefahren", "Bezug zu personenbezogenen Daten", "begründet"])
free("Erkläre, warum ein Backup gegen Ransomware hilft, und worauf man dabei achten muss.",
     "Hat man eine Kopie der Dateien, muss man kein Lösegeld zahlen, sondern stellt die Daten aus dem Backup wieder her. Das Backup darf aber nicht dauerhaft angeschlossen sein, sonst wird es mitverschlüsselt.",
     ["Wiederherstellung statt Lösegeld", "Backup getrennt vom Rechner aufbewahren"])
mc("Was ist ein sicherer Umgang mit einem USB-Stick, den du auf dem Schulhof findest?", ["nicht an den eigenen Rechner anschließen, sondern abgeben",
   "sofort anschließen und nachsehen, wem er gehört", "die Dateien darauf öffnen", "ihn an den Schulrechner stecken"], 0,
   "Gefundene Sticks können Schadsoftware enthalten. Angreifer legen sie manchmal absichtlich aus.")
short("Wie heißt ein Programm, das Netzwerkverbindungen nach festgelegten Regeln erlaubt oder blockiert?", ["Firewall"],
      "Die Firewall ist wie ein Türsteher für Datenpakete.")
tf("Biometrische Merkmale wie der Fingerabdruck sind besonders schützenswerte Daten.", True,
   "Ein Passwort kann man ändern, einen Fingerabdruck nicht. Die DSGVO zählt biometrische Daten zu den besonderen Kategorien.")
mc("Was bedeutet „Privacy by Default“?", ["Die datenschutzfreundlichsten Einstellungen sind von Anfang an voreingestellt.",
   "Alle Profile sind standardmäßig öffentlich.", "Man muss für Datenschutz bezahlen.", "Datenschutz gilt nur auf Wunsch."], 0,
   "Nutzer sollen nicht erst Einstellungen suchen müssen, um ihre Daten zu schützen.")
order("Ordne die Passwörter nach ihrer Sicherheit, vom schwächsten zum stärksten.",
      ["1234", "sommer", "Sommer2026", "S0mm3r!Regen#Eis7"],
      "Länge und Vielfalt der Zeichen machen ein Passwort stärker. Bekannte Muster sind schwach.")

# ------------------------------------------------------------------ Modellierung
topic("modellierung")
mc("Was ist ein Modell?", ["ein vereinfachtes Abbild der Wirklichkeit, das nur die für einen Zweck wichtigen Eigenschaften enthält",
   "eine genaue Kopie der Wirklichkeit mit allen Details", "ein Computerprogramm ohne Fehler", "ein besonders schöner Entwurf"], 0,
   "Eine Landkarte ist ein Modell: Sie zeigt Straßen, aber nicht jeden Grashalm.")
match("Ordne die Begriffe der objektorientierten Modellierung zu.",
      [["Klasse", "Bauplan für gleichartige Objekte, z. B. Rechteck"], ["Objekt", "konkretes Exemplar einer Klasse, z. B. rechteck1"],
       ["Attribut", "Eigenschaft, z. B. Füllfarbe"], ["Attributwert", "konkrete Ausprägung, z. B. rot"],
       ["Methode", "Fähigkeit oder Operation, z. B. verschieben()"]],
      "Klassen beschreiben, was alle Objekte gemeinsam haben. Objekte haben eigene Attributwerte.")
mc("In einer Grafik gibt es kreis1, kreis2 und kreis3. Was ist „Kreis“?", ["die Klasse", "ein Objekt", "ein Attribut", "eine Methode"], 0,
   "kreis1 bis kreis3 sind Objekte der Klasse Kreis.")
mc("Was ist bei der Klasse Kreis ein Attribut?", ["Radius", "kreis1", "verschieben()", "Grafikprogramm"], 0,
   "Der Radius ist eine Eigenschaft jedes Kreises. kreis1 ist ein Objekt, verschieben() eine Methode.")
mc("Was ist bei der Klasse Kreis eine Methode?", ["vergrößern()", "Radius", "Füllfarbe", "kreis2"], 0,
   "Methoden sind Tätigkeiten, die ein Objekt ausführen kann. Man erkennt sie oft an den Klammern.")
mc("Was bedeutet die Punktnotation kreis1.fuellfarbe = \"blau\"?", ["Das Attribut Füllfarbe des Objekts kreis1 bekommt den Wert blau.",
   "Es wird eine neue Klasse blau angelegt.", "Alle Kreise werden blau.", "kreis1 wird gelöscht."], 0,
   "Vor dem Punkt steht das Objekt, dahinter das Attribut oder die Methode.")
cloze("In der Punktnotation rechteck2.breite = 5 ist rechteck2 das ___, breite das ___ und 5 der ___.",
      [["Objekt"], ["Attribut"], ["Attributwert", "Wert"]], "Schreibweise: Objekt.Attribut = Attributwert.")
tf("Alle Objekte einer Klasse haben dieselben Attribute, aber sie können verschiedene Attributwerte haben.", True,
   "Alle Kreise haben einen Radius, aber jeder Kreis kann einen anderen Radius haben.")
tf("Ein Objekt kann gleichzeitig zwei verschiedene Werte für dasselbe Attribut haben.", False,
   "Zu einem Zeitpunkt hat ein Attribut genau einen Wert. Er kann sich aber ändern.")
multi("Welche sind sinnvolle Attribute der Klasse Schüler in einem Schulverwaltungsprogramm?", ["Name", "Klasse", "Geburtsdatum", "anmelden()", "Lieblingswolke"],
      [0, 1, 2], "anmelden() ist eine Methode. Eine Lieblingswolke ist für die Schulverwaltung unwichtig.")
match("Ordne die Objekte ihrer Klasse zu.", [["„Hallo“ in einem Textdokument", "Zeichen bzw. Zeichenkette"], ["Absatz 3 im Aufsatz", "Absatz"],
      ["Folie 2 einer Präsentation", "Folie"], ["Zelle B4 in einer Tabelle", "Zelle"]],
      "Auch Textverarbeitung, Präsentation und Tabellenkalkulation lassen sich objektorientiert beschreiben.")
out("Was gibt das Programm aus?", "class Hund:\n    def __init__(self, name):\n        self.name = name\n        self.beine = 4\n\nh = Hund(\"Bello\")\nprint(h.beine)",
    "Jedes Objekt der Klasse Hund bekommt beim Erzeugen das Attribut beine mit dem Wert 4.", "Schau in __init__.")
out("Was gibt das Programm aus?", "class Konto:\n    def __init__(self):\n        self.stand = 0\n    def einzahlen(self, betrag):\n        self.stand = self.stand + betrag\n\nk = Konto()\nk.einzahlen(20)\nk.einzahlen(15)\nprint(k.stand)",
    "Der Kontostand beginnt bei 0. Die Methode einzahlen erhöht ihn zweimal: 20 + 15 = 35.")
out("Was gibt das Programm aus?", "class Lampe:\n    def __init__(self):\n        self.an = False\n    def schalten(self):\n        self.an = not self.an\n\nl = Lampe()\nl.schalten()\nl.schalten()\nl.schalten()\nprint(l.an)",
    "Jedes schalten() kehrt den Zustand um: False → True → False → True.", also=("wahr",))
out("Was gibt das Programm aus?", "class Kreis:\n    def __init__(self, r):\n        self.r = r\n\na = Kreis(2)\nb = Kreis(5)\na.r = a.r + b.r\nprint(a.r)",
    "a und b sind zwei verschiedene Objekte. a.r wird 2 + 5 = 7.")
mc("Welche Zeile erzeugt ein neues Objekt der Klasse Hund?", ["h = Hund(\"Rex\")", "class Hund:", "h.name", "def bellen(self):"], 0,
   "Ruft man die Klasse wie eine Funktion auf, entsteht ein neues Objekt (eine Instanz).")
mc("Was ist ein Zustandsdiagramm?", ["eine Darstellung der Zustände eines Systems und der Übergänge zwischen ihnen",
   "ein Kreisdiagramm mit Prozentwerten", "eine Tabelle mit Schülernamen", "ein Bild vom Inneren eines Computers"], 0,
   "Zustände zeichnet man als Kreise oder abgerundete Rechtecke, Übergänge als beschriftete Pfeile.")
match("Ordne die Teile eines Zustandsdiagramms zu.", [["Zustand", "Kreis bzw. abgerundetes Rechteck, z. B. „Tür offen“"],
      ["Übergang", "Pfeil von einem Zustand zum nächsten"], ["Eingabe (Ereignis)", "Beschriftung am Pfeil, die den Übergang auslöst"],
      ["Startzustand", "Zustand, in dem der Automat beginnt"]],
      "Damit lassen sich Automaten wie Ampeln, Aufzüge oder Getränkeautomaten modellieren.")
order("Eine Verkehrsampel in Deutschland: Bringe die Zustände ab „Rot“ in die richtige Reihenfolge.", ["Rot", "Rot-Gelb", "Grün", "Gelb"],
      "Danach beginnt der Zyklus wieder mit Rot. Rot-Gelb kündigt Grün an.")
mc("Was ist ein Automat im Sinne der Informatik?", ["ein System, das abhängig von Eingaben zwischen endlich vielen Zuständen wechselt",
   "nur ein Getränkeautomat", "ein Roboter mit Armen", "ein Programm ohne Eingaben"], 0,
   "Getränkeautomat, Ampel, Fahrstuhl und Waschmaschine lassen sich als Automaten beschreiben.")


def automat(q, name, table, start, inputs, explain, hint="Gehe Eingabe für Eingabe vor und notiere den Zustand."):
    """table: {zustand: {eingabe: folgezustand}}; Antwort ist der Endzustand."""
    z = start
    weg = [z]
    for e in inputs:
        z = table[z][e]
        weg.append(z)
    rows = "\n".join(f"{a} --{e}--> {b}" for a, tr in table.items() for e, b in tr.items())
    text = f"{name}\nStartzustand: {start}\nÜbergänge:\n{rows}\n\nEingaben: {', '.join(inputs)}"
    short(q, [z], explain + " Weg: " + " → ".join(weg) + ".", hint, text=text)


DREHKREUZ = {"gesperrt": {"Münze": "frei", "Drücken": "gesperrt"}, "frei": {"Münze": "frei", "Drücken": "gesperrt"}}
automat("In welchem Zustand ist das Drehkreuz am Ende?", "Drehkreuz", DREHKREUZ, "gesperrt", ["Münze", "Drücken", "Drücken"],
        "Nach der Münze ist es frei, nach dem Durchgehen wieder gesperrt. Ohne neue Münze bleibt es gesperrt.")
automat("In welchem Zustand ist das Drehkreuz am Ende?", "Drehkreuz", DREHKREUZ, "gesperrt", ["Drücken", "Münze", "Münze"],
        "Drücken ohne Münze ändert nichts. Eine zweite Münze ändert am Zustand frei nichts.")
LICHT = {"aus": {"Taster": "an"}, "an": {"Taster": "aus"}}
automat("In welchem Zustand ist die Lampe am Ende?", "Lampe mit Taster", LICHT, "aus", ["Taster"] * 5,
        "Jeder Druck wechselt den Zustand. Bei einer ungeraden Anzahl von Drücken ist die Lampe an.")
TUER = {"zu": {"öffnen": "offen", "abschließen": "verschlossen"}, "offen": {"schließen": "zu"},
        "verschlossen": {"aufschließen": "zu"}}
automat("In welchem Zustand ist die Tür am Ende?", "Tür", TUER, "zu", ["öffnen", "schließen", "abschließen"],
        "Eine offene Tür muss erst geschlossen werden, bevor man sie abschließen kann.")
automat("In welchem Zustand ist die Tür am Ende?", "Tür", TUER, "verschlossen", ["aufschließen", "öffnen"],
        "Erst aufschließen (zu), dann öffnen (offen).")
GETRAENK = {"0 ct": {"50 ct": "50 ct", "1 €": "100 ct"}, "50 ct": {"50 ct": "100 ct", "1 €": "150 ct"},
            "100 ct": {"50 ct": "150 ct", "1 €": "150 ct"}, "150 ct": {"Taste": "0 ct"}}
automat("Ein Getränk kostet 1,50 €. Wie viel Geld zeigt der Automat am Ende an?", "Getränkeautomat (Zustand = eingeworfener Betrag)",
        GETRAENK, "0 ct", ["50 ct", "1 €"], "50 ct + 1 € = 150 ct. Jetzt kann man die Taste drücken.")
automat("Ein Getränk kostet 1,50 €. Wie viel Geld zeigt der Automat am Ende an?", "Getränkeautomat (Zustand = eingeworfener Betrag)",
        GETRAENK, "0 ct", ["1 €", "50 ct", "Taste"], "Nach 150 ct gibt die Taste das Getränk aus. Der Automat beginnt wieder bei 0 ct.")
AB = {"S0": {"a": "S1", "b": "S0"}, "S1": {"a": "S1", "b": "S2"}, "S2": {"a": "S1", "b": "S0"}}
automat("In welchem Zustand endet der Automat?", "Automat", AB, "S0", ["b", "a", "b"], "Folge den Pfeilen mit den Beschriftungen.")
automat("In welchem Zustand endet der Automat?", "Automat", AB, "S0", ["a", "a", "b", "b"], "Folge den Pfeilen mit den Beschriftungen.")
automat("In welchem Zustand endet der Automat?", "Automat", AB, "S0", ["a", "b", "a", "b"], "Folge den Pfeilen mit den Beschriftungen.")
tf("Ein Automat ist zu jedem Zeitpunkt in genau einem Zustand.", True, "Er kann nicht gleichzeitig „offen“ und „verschlossen“ sein.")
tf("Bei einem Getränkeautomaten hängt die Reaktion auf das Drücken der Taste vom aktuellen Zustand ab.", True,
   "Ist noch nicht genug Geld eingeworfen, passiert nichts. Bei genug Geld kommt das Getränk.")
mc("Eine Waschmaschine kennt die Zustände Bereit, Waschen, Schleudern, Fertig. Welche Eingabe startet den Übergang von Bereit nach Waschen?",
   ["Start-Taste gedrückt", "Wäsche ist trocken", "Schleudern beendet", "Stecker gezogen"], 0,
   "Ein Übergang wird durch ein Ereignis ausgelöst, hier durch das Drücken der Start-Taste.")
order("Ordne die Zustände einer Waschmaschine in der richtigen Reihenfolge.", ["Bereit", "Waschen", "Spülen", "Schleudern", "Fertig"],
      "Jeder Zustand endet mit einem Ereignis (z. B. Zeit abgelaufen), das den nächsten auslöst.")
match("Ordne die Modellarten ihrem Einsatz zu.", [["Datenmodell (Tabellen)", "Daten einer Bibliothek strukturieren"],
      ["Zustandsdiagramm", "Verhalten einer Ampel beschreiben"], ["Klassendiagramm", "Klassen mit Attributen und Methoden darstellen"],
      ["Struktogramm", "Ablauf eines Algorithmus darstellen"]],
      "Je nach Frage wählt man ein anderes Modell.")
cloze("Eine Klassenkarte hat drei Teile: oben steht der ___ der Klasse, in der Mitte die ___ und unten die ___.",
      [["Name", "Klassenname"], ["Attribute"], ["Methoden"]], "So stellt man Klassen in der UML (Unified Modeling Language) dar.")
mc("Welche Klassenkarte ist richtig aufgebaut?", ["Rechteck | breite, hoehe, farbe | verschieben(), drehen()",
   "rechteck1 | rot, 5 | Rechteck", "verschieben() | Rechteck | breite", "farbe | rot | blau"], 0,
   "Reihenfolge: Klassenname, Attribute, Methoden.")
mc("Lea ändert bei rechteck1 die Füllfarbe von gelb auf grün. Was hat sie verändert?", ["einen Attributwert", "eine Klasse", "eine Methode", "ein Zustandsdiagramm"], 0,
   "Das Attribut Füllfarbe bleibt, nur sein Wert ändert sich.")
mc("Welche Aussage über Modelle stimmt?", ["Ein Modell ist immer eine Vereinfachung für einen bestimmten Zweck.",
   "Ein Modell ist immer genauso komplex wie die Wirklichkeit.", "Für jedes Problem gibt es nur ein einziges richtiges Modell.",
   "Modelle braucht man nur in der Kunst."], 0, "Welche Eigenschaften wichtig sind, hängt vom Zweck ab.")
multi("Was sind sinnvolle Zustände eines Fahrstuhls?", ["steht im EG mit offener Tür", "fährt aufwärts", "fährt abwärts", "ist blau", "hat 4 Wände"],
      [0, 1, 2], "Zustände beschreiben, was gerade passiert. Farbe und Wände sind feste Eigenschaften.")
short("Wie heißt die genormte grafische Sprache für Klassendiagramme und Zustandsdiagramme (Abkürzung)?", ["UML", "Unified Modeling Language"],
      "UML = Unified Modeling Language.")
short("Wie nennt man ein konkretes Exemplar einer Klasse noch (Fremdwort)?", ["Instanz", "Objekt"],
      "Ein Objekt ist eine Instanz seiner Klasse.")
mc("Welcher Begriff passt zu „Fähigkeit eines Objekts, etwas zu tun oder sich zu verändern“?", ["Methode", "Attribut", "Klasse", "Wert"], 0,
   "Beispiele: drucken(), verschieben(), einzahlen(betrag).")
tf("Ein Roboter, der eine Linie verfolgt, kann mit einem Zustandsdiagramm modelliert werden.", True,
   "Zustände wie „fährt geradeaus“, „korrigiert links“, „korrigiert rechts“ wechseln abhängig vom Sensor.")
mc("Ein Linienfolger-Roboter hat einen Helligkeitssensor. Was ist hier die Eingabe für die Zustandsübergänge?", ["der Messwert des Sensors (hell oder dunkel)",
   "die Farbe des Roboters", "die Größe der Räder", "der Name des Programms"], 0,
   "Sensoren liefern Eingaben, Aktoren (Motoren) führen die Reaktion aus.")
match("Ordne zu: Sensor oder Aktor?", [["Helligkeitssensor", "Sensor (erfasst die Umwelt)"], ["Elektromotor", "Aktor (wirkt auf die Umwelt)"]],
      "Sensoren messen, Aktoren handeln.")
mc("Welche Methode passt zur Klasse Ampel?", ["umschalten()", "farbe", "ampel1", "Kreuzung"], 0, "umschalten() ändert den Zustand der Ampel.")
free("Zeichne bzw. beschreibe ein Zustandsdiagramm für eine einfache Schreibtischlampe mit drei Helligkeitsstufen (aus, schwach, hell) und einem einzigen Taster.",
     "Zustände: aus, schwach, hell. Übergänge jeweils mit „Taster“: aus → schwach, schwach → hell, hell → aus. Startzustand: aus.",
     ["drei Zustände", "Übergänge mit Eingabe Taster beschriftet", "Kreislauf zurück zu aus", "Startzustand angegeben"])
free("Modelliere die Klasse Handy: Nenne mindestens drei Attribute mit je einem Beispielwert und zwei Methoden.",
     "Klasse Handy – Attribute: marke = \"Fonix\", akkustand = 80, farbe = \"schwarz\". Methoden: anrufen(nummer), aufladen().",
     ["drei passende Attribute mit Werten", "zwei passende Methoden", "Unterschied Attribut/Methode erkennbar"])


# ------------------------------------------------------------------ Klasse 11/12: Formale Sprachen und Automaten
TOPICS.append({"id": "formale-sprachen", "name": "Formale Sprachen, Grammatiken und endliche Automaten", "grade": "11/12"})
topic("formale-sprachen")


def ableiten(regeln, start, maxlen, maxsteps=14):
    """Alle Wörter (nur Kleinbuchstaben) bis maxlen, die sich ableiten lassen; Wert = Ableitungskette."""
    res = {}
    todo = [(start, [start])]
    seen = {start}
    while todo:
        w, ketten = todo.pop(0)
        if len(ketten) > maxsteps:
            continue
        pos = next((i for i, c in enumerate(w) if c.isupper()), None)
        if pos is None:
            res.setdefault(w, " ⇒ ".join(ketten) if w else " ⇒ ".join(ketten))
            continue
        for r in regeln[w[pos]]:
            n = w[:pos] + r + w[pos + 1:]
            if len([c for c in n if c.islower()]) > maxlen or n in seen:
                continue
            seen.add(n)
            todo.append((n, ketten + [n]))
    return res


def zeige(w):
    return w if w else "ε"


def gram_text(regeln, start="S"):
    zeilen = [f"{n} → " + " | ".join(zeige(r) if r else "ε" for r in rs) for n, rs in regeln.items()]
    return "Grammatik (Startsymbol " + start + "):\n" + "\n".join(zeilen)


def dfa_text(name, tab, start, ende):
    zeilen = "\n".join(f"{z} --{e}--> {b}" for z, tr in tab.items() for e, b in tr.items())
    return f"{name}\nStartzustand: {start}, Endzustand: {', '.join(sorted(ende))}\nÜbergänge:\n{zeilen}"


def dfa_lauf(tab, start, wort):
    z = start
    weg = [z]
    for c in wort:
        z = tab[z][c]
        weg.append(z)
    return z, " → ".join(weg)


def dfa_frage(name, tab, start, ende, wort, hint="Folge den Übergängen Zeichen für Zeichen."):
    z, weg = dfa_lauf(tab, start, wort)
    ok = z in ende
    tf(f"Akzeptiert der Automat das Wort „{wort}“?", ok,
       f"Zustandsfolge: {weg}. Der Lauf endet in {z}, das ist {'ein' if ok else 'kein'} Endzustand, also wird das Wort "
       f"{'akzeptiert' if ok else 'nicht akzeptiert'}.", hint, text=dfa_text(name, tab, start, ende))


mc("Was beschreibt die Syntax einer Sprache?", ["den formalen Aufbau zulässiger Sätze bzw. Programme (die Regeln der Schreibweise)",
   "die Bedeutung der Sätze", "die Geschwindigkeit der Ausführung", "den Speicherbedarf eines Programms"], 0,
   "Syntax = Form, Semantik = Bedeutung. Ein Compiler prüft zuerst die Syntax.", "Denke an Rechtschreibung und Grammatik.")
mc("Was beschreibt die Semantik eines Programms?", ["seine Bedeutung, also was bei der Ausführung geschieht",
   "die korrekte Schreibweise der Schlüsselwörter", "die Anzahl der Zeilen", "den verwendeten Zeichensatz"], 0,
   "Die Semantik legt fest, was eine syntaktisch korrekte Anweisung bewirkt.")
mc("Der Python-Ausdruck „x = = 5“ ist ...", ["syntaktisch falsch", "syntaktisch richtig, aber semantisch falsch",
   "syntaktisch und semantisch richtig", "ein gültiger Vergleich"], 0,
   "Zwei Gleichheitszeichen mit Leerzeichen dazwischen verletzen die Grammatik der Sprache.")
mc("Der Satz „Die Zahl 7 ist grün.“ ist als Aussage über Zahlen ...", ["syntaktisch korrekt, aber semantisch sinnlos", "syntaktisch falsch",
   "semantisch richtig", "ein gültiger Programmcode"], 0,
   "Der Satz folgt den deutschen Grammatikregeln, hat aber keinen sinnvollen Inhalt.")
tf("Ein Programm kann syntaktisch korrekt sein und trotzdem nicht das tun, was beabsichtigt war.", True,
   "Beispiel: a - b statt a + b. Die Syntax stimmt, die Semantik (Bedeutung) passt nicht zur Absicht.")
match("Ordne die Begriffe zu.", [["Alphabet", "endliche Menge von Zeichen"], ["Wort", "endliche Folge von Zeichen des Alphabets"],
      ["formale Sprache", "Menge von Wörtern über einem Alphabet"], ["leeres Wort ε", "Wort der Länge 0"]],
      "Eine formale Sprache ist einfach eine Menge von Wörtern, die durch Regeln eindeutig festgelegt ist.")
mc("Welche Aussage über natürliche und formale Sprachen ist richtig?", ["Formale Sprachen haben eindeutig festgelegte Regeln, natürliche Sprachen sind oft mehrdeutig.",
   "Natürliche Sprachen sind immer eindeutig.", "Formale Sprachen haben keine Grammatik.", "Formale Sprachen verstehen Menschen ohne Regeln."], 0,
   "Bei Programmiersprachen muss jeder Satz genau eine Bedeutung haben, sonst kann der Rechner ihn nicht ausführen.")
cloze("Eine Grammatik besteht aus Terminalsymbolen, ___, einem ___ und Ersetzungsregeln (Produktionen).",
      [["Nichtterminalsymbolen", "Nichtterminale", "Variablen"], ["Startsymbol"]],
      "Terminale stehen in den fertigen Wörtern, Nichtterminale werden durch Regeln ersetzt. Ableitungen beginnen immer beim Startsymbol.")
mc("Wann ist ein Wort aus Terminalsymbolen fertig abgeleitet?", ["wenn kein Nichtterminalsymbol mehr vorkommt",
   "wenn es länger als 10 Zeichen ist", "wenn das Startsymbol wieder auftaucht", "wenn es nur aus Großbuchstaben besteht"], 0,
   "Solange noch ein Nichtterminal im Wort steht, kann (und muss) weiter ersetzt werden.")
mc("Welche Rolle spielt das Zeichen → in S → aSb?", ["Es bedeutet „S darf durch aSb ersetzt werden“.", "Es bedeutet „S ist kleiner als aSb“.",
   "Es steht für eine Zuweisung in Python.", "Es trennt zwei Wörter."], 0, "Eine Regel links → rechts ersetzt die linke Seite durch die rechte.")

G1 = {"S": ["aSb", "ab"]}
L1 = ableiten(G1, "S", 8)
for w in ["aabb", "aaabbb", "abab", "aab", "ba", "ab"]:
    tf(f"Lässt sich das Wort „{w}“ mit dieser Grammatik ableiten?", w in L1,
       (f"Ja: {L1[w]}." if w in L1 else "Nein: Es kommen nur Wörter aus n-mal a gefolgt von n-mal b heraus (n ≥ 1)."),
       "Probiere, ob sich das Wort schrittweise aus S aufbauen lässt.", text=gram_text(G1))
mc("Welche Sprache erzeugt die Grammatik S → aSb | ab?", ["Wörter aus n-mal a, danach n-mal b (n ≥ 1)", "alle Wörter aus a und b",
   "Wörter mit beliebig vielen a, aber nur einem b", "nur das Wort ab"], 0,
   "Jede Anwendung von S → aSb setzt ein a nach links und ein b nach rechts. Am Ende bleibt „ab“ in der Mitte.", text=gram_text(G1))
G2 = {"S": ["aS", "b"]}
L2 = ableiten(G2, "S", 6)
for w in ["aaab", "b", "ab", "ba", "abb"]:
    tf(f"Gehört „{w}“ zur Sprache dieser Grammatik?", w in L2,
       (f"Ja: {L2[w]}." if w in L2 else "Nein: Ein Wort besteht aus beliebig vielen a und genau einem b am Ende."),
       text=gram_text(G2))
short("Wie viele Ableitungsschritte braucht das Wort „aab“ mit S → aS | b mindestens?", ["3"],
      "S ⇒ aS ⇒ aaS ⇒ aab: Zweimal wird aS verwendet, einmal b. Das sind 3 Schritte.", text=gram_text(G2))
G3 = {"S": ["AB"], "A": ["a", "aA"], "B": ["b", "bB"]}
L3 = ableiten(G3, "S", 5)
for w in ["aabb", "abbb", "ba", "aa"]:
    tf(f"Ist „{w}“ ein Wort der Sprache?", w in L3,
       (f"Ja: {L3[w]}." if w in L3 else "Nein: Erst kommt mindestens ein a (aus A), dann mindestens ein b (aus B)."), text=gram_text(G3))
G4 = {"S": ["0S", "1S", ""]}
L4 = ableiten(G4, "S", 3)
tf("Mit der Grammatik S → 0S | 1S | ε lässt sich jedes Wort aus 0 und 1 ableiten, auch das leere Wort.", True,
   "Bei jedem Schritt wird eine 0 oder 1 angehängt, mit S → ε endet die Ableitung.", text=gram_text(G4))
short("Wie heißt das Wort der Länge 0 (Zeichen)?", ["ε", "epsilon", "Epsilon", "leeres Wort"], "Das leere Wort wird mit ε (Epsilon) geschrieben.", exact=False)

mc("Was bedeutet in der EBNF die Klammer { ... }?", ["Der Inhalt darf beliebig oft (auch null Mal) wiederholt werden.", "Der Inhalt kommt genau einmal vor.",
   "Der Inhalt ist ein Kommentar.", "Der Inhalt wird übersprungen."], 0, "Geschweifte Klammern = Wiederholung, eckige Klammern = Option.")
mc("Was bedeutet in der EBNF die eckige Klammer [ ... ]?", ["Der Inhalt ist optional (null oder einmal).", "Der Inhalt wird beliebig oft wiederholt.",
   "Der Inhalt muss mindestens zweimal vorkommen.", "Der Inhalt ist ein Terminal."], 0, "Eckige Klammern kennzeichnen optionale Teile.")
mc("Was bedeutet das Zeichen | in einer Grammatikregel?", ["oder (Alternative)", "und (Hintereinanderschreiben)", "Wiederholung", "Kommentar"], 0,
   "Rechts vom Pfeil trennt | verschiedene Möglichkeiten für die Ersetzung.")
EB = 'ziffer = "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" ;\nzahl = ziffer , { ziffer } ;'
for w, ok in [("407", True), ("7", True), ("", False), ("4a", False), ("0012", True)]:
    tf(f"Ist „{zeige(w)}“ nach dieser EBNF eine gültige „zahl“?", ok,
       "Eine zahl besteht aus einer Ziffer, gefolgt von beliebig vielen weiteren Ziffern. "
       + ("Das passt." if ok else "Das passt nicht: " + ("es fehlt die erste Ziffer." if not w else "a ist keine Ziffer.")),
       "Mindestens eine Ziffer ist Pflicht.", text=EB)
EB2 = 'vorzeichen = "+" | "-" ;\nganzzahl = [ vorzeichen ] , ziffer , { ziffer } ;'
for w, ok in [("-15", True), ("+0", True), ("15", True), ("--5", False), ("+", False)]:
    tf(f"Gehört „{w}“ zur Sprache „ganzzahl“?", ok,
       "Das Vorzeichen ist optional (eckige Klammer), danach folgt mindestens eine Ziffer. "
       + ("Passt." if ok else "Passt nicht."), text=EB2 + '\nziffer = "0" | "1" | ... | "9" ;')
mc("Welche Eingabe ist nach der EBNF  name = buchstabe , { buchstabe | ziffer } ;  gültig?", ["a7b", "7ab", "a-7", "_a7"], 0,
   "Das erste Zeichen muss ein Buchstabe sein, danach dürfen Buchstaben oder Ziffern folgen.")
mc("Welche Eingabe ist keine gültige Python-Variablenbezeichnung?", ["2ab", "ab2", "_ab", "Ab"], 0,
   "Bezeichner dürfen nicht mit einer Ziffer beginnen.")

DFA1 = {"A": {"0": "A", "1": "B"}, "B": {"0": "B", "1": "A"}}
for w in ["1101", "0110", "1", "0000", "111"]:
    dfa_frage("Automat M1 über {0, 1}", DFA1, "A", {"B"}, w)
mc("Welche Wörter akzeptiert der Automat M1 (Endzustand B)?", ["Wörter mit einer ungeraden Anzahl von Einsen", "Wörter mit einer geraden Anzahl von Einsen",
   "Wörter, die auf 0 enden", "Wörter, die mit 1 beginnen"], 0,
   "Jede 1 wechselt zwischen A und B, jede 0 lässt den Zustand unverändert. B bedeutet: ungerade Anzahl Einsen.", text=dfa_text("Automat M1", DFA1, "A", {"B"}))
DFA2 = {"q0": {"a": "q1", "b": "q0"}, "q1": {"a": "q1", "b": "q2"}, "q2": {"a": "q1", "b": "q0"}}
for w in ["aab", "bbab", "abab", "ba", "abb"]:
    dfa_frage("Automat M2 über {a, b}", DFA2, "q0", {"q2"}, w)
mc("Welche Wörter akzeptiert M2 (Endzustand q2)?", ["Wörter, die auf „ab“ enden", "Wörter, die mit „ab“ beginnen", "Wörter, die „ba“ enthalten",
   "Wörter mit genau zwei a"], 0, "q2 wird nur erreicht, wenn zuletzt ein a und dann ein b gelesen wurde.",
   text=dfa_text("Automat M2", DFA2, "q0", {"q2"}))
DFA3 = {"s0": {"0": "s1", "1": "s0"}, "s1": {"0": "s1", "1": "s0"}}
for w in ["110", "0", "101", "1100"]:
    dfa_frage("Automat M3 über {0, 1}", DFA3, "s0", {"s1"}, w)
short("Wie viele Zustände braucht ein deterministischer Automat mindestens, der Wörter über {0, 1} mit gerader Anzahl Einsen akzeptiert?", ["2", "zwei"],
      "Man muss sich nur merken, ob die bisherige Anzahl der Einsen gerade oder ungerade ist: zwei Zustände.", "Zwei Merkzustände genügen.")
cloze("Ein endlicher Automat hat endlich viele ___, einen ___ und mindestens einen ___ zustand.",
      [["Zustände"], ["Startzustand"], ["End", "Akzeptier", "Final"]], "Er akzeptiert ein Wort, wenn er nach dem Lesen aller Zeichen in einem Endzustand ist.")
mc("Wann heißt ein Automat deterministisch?", ["Zu jedem Zustand und Eingabezeichen gibt es höchstens einen Folgezustand.", "Er hat genau zwei Zustände.",
   "Er rät zufällig den nächsten Zustand.", "Er hat keinen Endzustand."], 0, "Deterministisch heißt: Der Ablauf ist durch die Eingabe eindeutig festgelegt.")
mc("Welche Sprachen kann ein endlicher Automat erkennen?", ["reguläre Sprachen", "alle Sprachen, auch aⁿbⁿ", "nur Sprachen mit höchstens drei Wörtern", "keine Sprachen, nur Zahlen"], 0,
   "Endliche Automaten haben nur endlich viel Gedächtnis. Für aⁿbⁿ müsste man beliebig weit zählen können.")
tf("Die Sprache aus n-mal a gefolgt von n-mal b (n beliebig) kann von keinem endlichen Automaten erkannt werden.", True,
   "Der Automat müsste sich beliebig große Zahlen merken, hat aber nur endlich viele Zustände.", "Wie viele Zustände bräuchte man für n = 1000?")
tf("Reguläre Sprachen lassen sich auch durch reguläre Ausdrücke beschreiben.", True,
   "Reguläre Grammatiken, endliche Automaten und reguläre Ausdrücke beschreiben dieselbe Sprachklasse.")
mc("Welcher reguläre Ausdruck beschreibt alle Wörter aus a und b, die mit a beginnen und mit b enden?", ["a(a|b)*b", "(a|b)*", "ab*", "a*b*"], 0,
   "Am Anfang steht a, am Ende b, dazwischen beliebig viele a oder b.")
short("Wie heißt das Programm, das ein ganzes Programm in Maschinencode übersetzt, bevor es läuft?", ["Compiler", "Übersetzer"],
      "Ein Compiler übersetzt vorab, ein Interpreter führt Zeile für Zeile aus.")
mc("Was unterscheidet einen Interpreter von einem Compiler?", ["Der Interpreter führt den Quelltext schrittweise aus, ohne vorher eine eigene Programmdatei zu erzeugen.",
   "Der Interpreter erzeugt immer schnelleren Code.", "Der Compiler führt Programme Zeile für Zeile aus.", "Ein Interpreter prüft keine Syntax."], 0,
   "Python wird üblicherweise interpretiert (genauer: zu Bytecode übersetzt und dann ausgeführt).")
match("Ordne die Hierarchiestufen von Sprachen und Maschinenmodellen zu.", [["reguläre Sprachen", "endlicher Automat"], ["kontextfreie Sprachen", "Kellerautomat"],
      ["rekursiv aufzählbare Sprachen", "Turingmaschine"]], "Je mächtiger das Maschinenmodell, desto größer die Sprachklasse (Chomsky-Hierarchie).")
free("Entwirf einen Automaten (Zustandsdiagramm oder Tabelle), der Wörter über {a, b} akzeptiert, die mit „ab“ enden. Erkläre in zwei Sätzen, wofür jeder Zustand steht.",
     "Zustände: q0 (Start, noch kein passendes Ende), q1 (zuletzt a gelesen), q2 (zuletzt „ab“ gelesen, Endzustand). q0 -a-> q1, q0 -b-> q0, q1 -a-> q1, q1 -b-> q2, q2 -a-> q1, q2 -b-> q0.",
     ["vollständige Übergangsfunktion für beide Zeichen", "ein sinnvoller Endzustand", "Zustände erklärt", "Testwort wie aab wird akzeptiert"])
free("Erkläre den Unterschied zwischen Syntax und Semantik am Beispiel einer Programmiersprache deiner Wahl, und warum ein Compiler nur Syntaxfehler zuverlässig melden kann.",
     "Syntax: Regeln für die Form (z. B. Klammern, Schlüsselwörter). Semantik: Bedeutung. Ein Compiler prüft die Form automatisch; ob ein Programm das Gewünschte berechnet (z. B. a - b statt a + b), kann er nicht wissen.",
     ["Syntax als Form erklärt", "Semantik als Bedeutung erklärt", "Beispiel für jeden Fehlertyp", "Begründung zur Compilergrenze"])


# ------------------------------------------------------------------ Klasse 11/12: Berechenbarkeit und Komplexität
TOPICS.append({"id": "berechenbarkeit", "name": "Turingmaschine, Berechenbarkeit und Komplexität", "grade": "11/12"})
topic("berechenbarkeit")


def tm_lauf(regeln, band, start="q0", kopf=0, limit=500):
    """regeln: {(zustand, zeichen): (neues zeichen, R/L/N, folgezustand)}; Rückgabe (Band, Schritte)."""
    b = dict(enumerate(band))
    z, schritte = start, 0
    while z != "halt" and schritte < limit:
        s = b.get(kopf, "_")
        ns, d, z = regeln[(z, s)]
        b[kopf] = ns
        kopf += {"R": 1, "L": -1, "N": 0}[d]
        schritte += 1
    lo, hi = min(b), max(b)
    return "".join(b.get(i, "_") for i in range(lo, hi + 1)).strip("_"), schritte


def tm_text(name, regeln, band):
    zeilen = "\n".join(f"({z}, {s}) → ({ns}, {d}, {nz})" for (z, s), (ns, d, nz) in regeln.items())
    return (f"{name}\nBand (Kopf steht auf dem ersten Zeichen links, _ = leer): {band}\nStartzustand q0, Haltezustand halt\n"
            f"Regeln (Zustand, gelesen) → (schreibe, Bewegung, neuer Zustand):\n{zeilen}")


FLIP = {("q0", "0"): ("1", "R", "q0"), ("q0", "1"): ("0", "R", "q0"), ("q0", "_"): ("_", "N", "halt")}
INC = {("q0", "0"): ("0", "R", "q0"), ("q0", "1"): ("1", "R", "q0"), ("q0", "_"): ("_", "L", "q1"),
       ("q1", "1"): ("0", "L", "q1"), ("q1", "0"): ("1", "N", "halt"), ("q1", "_"): ("1", "N", "halt")}
UNAER = {("q0", "1"): ("1", "R", "q0"), ("q0", "+"): ("1", "R", "q0"), ("q0", "_"): ("_", "L", "q1"), ("q1", "1"): ("_", "N", "halt")}

mc("Was ist eine Turingmaschine?", ["ein mathematisches Rechnermodell mit Band, Schreib-Lese-Kopf und endlich vielen Zuständen",
   "ein besonders schneller Supercomputer", "ein Programm zur Textverarbeitung", "eine Maschine, die nur Zahlen addieren kann"], 0,
   "Alan Turing beschrieb 1936 dieses einfache Modell, mit dem sich alles berechnen lässt, was überhaupt berechenbar ist.")
cloze("Eine Turingmaschine besteht aus einem unendlich langen ___, einem ___, der Zeichen liest und schreibt, und einer endlichen ___ mit Zuständen.",
      [["Band"], ["Schreib-Lese-Kopf", "Kopf", "Lesekopf"], ["Steuerung", "Zustandsmenge", "Zustandssteuerung"]],
      "In jedem Schritt liest der Kopf ein Zeichen, schreibt ein Zeichen, bewegt sich und wechselt den Zustand.")
mc("Welche Aktionen kann eine Turingmaschine in einem Schritt höchstens ausführen?", ["ein Zeichen schreiben, den Kopf um ein Feld bewegen und den Zustand wechseln",
   "mehrere Zeichen gleichzeitig verändern", "das gesamte Band löschen", "beliebig weit springen"], 0,
   "Die Übergangsfunktion ist bewusst einfach gehalten.")
tf("Die Übergangsfunktion einer Turingmaschine legt in Abhängigkeit von Zustand und gelesenem Zeichen genau fest, was geschieht.", True,
   "Deshalb ist die Turingmaschine ein deterministisches Modell.")
for band in ["0110", "1001", "111"]:
    e, st = tm_lauf(FLIP, band)
    short("Welcher Bandinhalt steht am Ende auf dem Band?", [e], f"Jedes Zeichen wird umgekehrt, bis das leere Feld erreicht ist: {band} → {e}.",
          "Gehe Feld für Feld nach rechts.", text=tm_text("Turingmaschine T1", FLIP, band), exact=True)
e, st = tm_lauf(FLIP, "10110")
short("Wie viele Schritte macht T1 bei der Eingabe 10110 bis zum Halten?", [str(st)],
      "Fünf Zeichen werden umgedreht (5 Schritte), im sechsten Schritt wird das leere Feld erkannt und die Maschine hält.", "Zähle auch den letzten Schritt auf dem leeren Feld.",
      text=tm_text("Turingmaschine T1", FLIP, "10110"))
for band in ["101", "111", "1000", "0"]:
    e, st = tm_lauf(INC, band)
    short("Welcher Bandinhalt steht am Ende auf dem Band?", [e], f"Die Maschine addiert 1 zur Dualzahl {band}: Ergebnis {e}.",
          "Von rechts nach links: aus 1 wird 0 (Übertrag), die erste 0 wird zu 1.", text=tm_text("Turingmaschine T2 (Zähler)", INC, band), exact=True)
mc("Was berechnet die Turingmaschine T2 (Zähler) in der Aufgabe oben?", ["Sie addiert 1 zu einer Dualzahl.", "Sie spiegelt eine Zahl.", "Sie verdoppelt eine Zahl.", "Sie prüft, ob eine Zahl gerade ist."], 0,
   "Beispiel 011 wird zu 100. Von rechts werden Einsen zu 0, bis die erste 0 zu 1 wird.", text=tm_text("Turingmaschine T2", INC, "011"))
for band in ["11+111", "1+1", "111+1"]:
    e, st = tm_lauf(UNAER, band)
    short("Welcher Bandinhalt steht am Ende auf dem Band?", [e], f"Das + wird zu einer 1, die letzte 1 wird gelöscht: Ergebnis {e} ({len(e)} Striche).",
          "Unärzahlen bestehen aus Strichen: 3 = 111.", text=tm_text("Turingmaschine T3 (Addition in Strichdarstellung)", UNAER, band), exact=True)
tf("Alles, was ein heutiger Computer berechnen kann, kann im Prinzip auch eine Turingmaschine berechnen.", True,
   "Das besagt die Church-Turing-These: Die Turingmaschine erfasst den intuitiven Begriff der Berechenbarkeit.")
mc("Was besagt die Church-Turing-These?", ["Jede intuitiv berechenbare Funktion ist durch eine Turingmaschine berechenbar.", "Jedes Problem ist algorithmisch lösbar.",
   "Computer werden immer schneller.", "Jedes Programm hält nach endlicher Zeit."], 0,
   "Die These ist nicht beweisbar, weil „intuitiv berechenbar“ kein formaler Begriff ist. Sie wird aber allgemein akzeptiert.")
tf("Die Church-Turing-These ist ein mathematisch bewiesener Satz.", False, "Sie ist eine These, kein Satz: „intuitiv berechenbar“ lässt sich nicht formal fassen.")
mc("Wer entwickelte 1936 das Modell der Turingmaschine?", ["Alan Turing", "Konrad Zuse", "Ada Lovelace", "John von Neumann"], 0,
   "Turing schrieb 1936 über berechenbare Zahlen und das Entscheidungsproblem.")
mc("Was beschreibt das Halteproblem?", ["die Frage, ob ein beliebiges Programm bei einer Eingabe nach endlich vielen Schritten anhält",
   "die Frage, wie man einen Computer ausschaltet", "die Frage, ob ein Programm Syntaxfehler enthält", "die Frage, wie schnell ein Programm ist"], 0,
   "Das Halteproblem fragt nach einem allgemeinen Verfahren, das für jedes Programm und jede Eingabe sagt: hält oder hält nicht.")
tf("Turing bewies, dass es kein Programm geben kann, das für jedes Programm und jede Eingabe sicher entscheidet, ob es hält.", True,
   "Das Halteproblem ist unentscheidbar. Es gibt also Probleme, die sich grundsätzlich nicht algorithmisch lösen lassen.")
mc("Welche Idee steckt im Beweis der Unentscheidbarkeit des Halteproblems?", ["Man nimmt einen Entscheider an und baut daraus ein Programm, das sich selbst widerspricht.",
   "Man testet alle Programme der Welt.", "Man misst die Laufzeit eines Programms.", "Man vergleicht zwei Compiler."], 0,
   "Ein Programm D tut das Gegenteil dessen, was der Entscheider über D vorhersagt. Das ist ein Widerspruch (Diagonalisierung).")
mc("Warum kann man das Halteproblem nicht einfach durch Ausprobieren (Programm starten) lösen?", ["Wenn das Programm nie hält, weiß man nie, ob man noch länger warten muss.",
   "Weil Programme nur einmal gestartet werden dürfen.", "Weil jedes Programm hält.", "Weil Programme keine Eingaben haben."], 0,
   "Hält das Programm, sieht man es irgendwann. Läuft es noch, kann man nie sicher sagen, ob es später hält.")
short("Wie nennt man ein Problem, für das es nachweislich kein allgemeines Lösungsverfahren (Algorithmus) gibt?", ["unentscheidbar", "nicht entscheidbar", "unlösbar", "nicht berechenbar", "unberechenbar"],
      "Beispiel: das Halteproblem. Es ist unentscheidbar.", exact=False)
mc("Welche Aussage über den folgenden Python-Code ist richtig?", ["Er hält nie an.", "Er hält nach 10 Schritten.", "Er enthält einen Syntaxfehler.", "Er gibt 1 aus."], 0,
   "Die Bedingung x > 0 bleibt immer wahr, weil x nur größer wird.", text="x = 1\nwhile x > 0:\n    x = x + 1")
mc("Was gibt dieser Code aus, bevor er hält?", ["10", "9", "11", "nichts"], 0,
   "x wird bis 10 erhöht; dann ist die Bedingung x < 10 falsch und es wird 10 ausgegeben.", text="x = 1\nwhile x < 10:\n    x = x + 1\nprint(x)")
tf("Man kann für ein konkretes, einfaches Programm durchaus beweisen, dass es anhält.", True,
   "Unentscheidbar ist nur das allgemeine Problem für alle Programme. Einzelne Fälle lassen sich oft klären.")
tf("Ein Virenscanner, der jedes mögliche Schadprogramm sicher erkennt, ist theoretisch möglich.", False,
   "Ob ein Programm schädlich ist, ist eine Eigenschaft des Verhaltens und im allgemeinen Fall unentscheidbar. Praktische Scanner arbeiten daher mit Heuristiken.")

mc("Was beschreibt die Zeitkomplexität eines Algorithmus?", ["wie die Anzahl der Rechenschritte mit der Größe der Eingabe wächst", "wie lange ein bestimmter Computer genau braucht",
   "wie viele Zeilen der Quelltext hat", "wie alt der Algorithmus ist"], 0, "Sie ist unabhängig von konkreter Hardware und beschreibt das Wachstum in Abhängigkeit von n.")
mc("Was beschreibt die Speicherkomplexität?", ["wie der Speicherbedarf mit der Eingabegröße wächst", "wie viel Festplatte ein Computer hat", "wie lange der Speicher hält", "wie schnell der Speicher ist"], 0,
   "Sie wird wie die Zeitkomplexität als Funktion der Eingabegröße angegeben.")
mc("Welche Klassen sind nach Wachstum geordnet (langsam → schnell)?", ["O(1), O(log n), O(n), O(n²), O(2ⁿ)", "O(2ⁿ), O(n²), O(n), O(log n), O(1)", "O(n), O(1), O(n²), O(log n), O(2ⁿ)", "O(log n), O(1), O(n²), O(n), O(2ⁿ)"], 0,
   "Konstant < logarithmisch < linear < quadratisch < exponentiell.")
cloze("In der O-Notation lässt man ___ Faktoren und Terme niedrigerer Ordnung weg. Aus 3n² + 5n + 7 wird O(___).",
      [["konstante"], ["n²", "n^2", "n2", "n*n"]], "Für große n dominiert der Term mit der höchsten Potenz.")
MAXWACH = [("a", "for i in range(n):\n    print(i)", "O(n)", "Die Schleife läuft n-mal."),
           ("b", "for i in range(n):\n    for j in range(n):\n        print(i, j)", "O(n²)", "Zwei ineinander verschachtelte Schleifen mit je n Durchläufen: n · n."),
           ("c", "print(n)\nprint(n * 2)", "O(1)", "Die Anzahl der Schritte hängt nicht von n ab."),
           ("d", "k = n\nwhile k > 1:\n    k = k // 2", "O(log n)", "Die Zahl wird in jedem Durchlauf halbiert: ungefähr log₂ n Durchläufe."),
           ("e", "for i in range(n):\n    for j in range(i):\n        print(j)", "O(n²)", "Insgesamt 0 + 1 + ... + (n−1) = n(n−1)/2 Schritte, das wächst quadratisch.")]
for _, code, o, e in MAXWACH:
    ops = ["O(1)", "O(log n)", "O(n)", "O(n²)", "O(2ⁿ)"]
    mc("Welche Zeitkomplexität hat dieser Code (n ist die Eingabegröße)?", ops, ops.index(o), e, "Zähle, wie oft die innerste Anweisung läuft.", text=code)
for n in (16, 100):
    z = run(f"n={n}\nz=0\nfor i in range(n):\n    for j in range(n):\n        z+=1\nprint(z)")
    short(f"Wie oft wird z += 1 bei n = {n} ausgeführt?", [z], f"{n} · {n} = {z}.", text="z = 0\nfor i in range(n):\n    for j in range(n):\n        z += 1")
mc("Ein Algorithmus mit Aufwand O(n²) braucht für n = 100 Elemente 1 Sekunde. Wie lange ungefähr für n = 200?", ["4 Sekunden", "2 Sekunden", "8 Sekunden", "1 Sekunde"], 0,
   "Bei Verdopplung von n wächst n² um den Faktor 2² = 4.")
mc("Ein Algorithmus mit Aufwand O(n) braucht für n = 1000 genau 3 Sekunden. Wie lange ungefähr für n = 3000?", ["9 Sekunden", "27 Sekunden", "3 Sekunden", "6 Sekunden"], 0,
   "Der Aufwand wächst linear: dreifache Eingabe, dreifache Zeit.")
mc("Ein Algorithmus hat den Aufwand O(2ⁿ). Was passiert, wenn n um 1 größer wird?", ["Der Aufwand verdoppelt sich.", "Der Aufwand erhöht sich um 1.", "Der Aufwand halbiert sich.", "Der Aufwand bleibt gleich."], 0,
   "2ⁿ⁺¹ = 2 · 2ⁿ. Schon für n = 60 ist 2ⁿ unvorstellbar groß.")
for n in (20, 30):
    sek = 2 ** n / 10 ** 6
    short(f"Ein Rechner schafft 1 Million Schritte pro Sekunde. Wie viele Sekunden braucht ein Algorithmus mit genau 2ⁿ Schritten für n = {n}? (auf ganze Sekunden runden)",
          [str(round(sek))], f"2^{n} = {2 ** n}; geteilt durch 10⁶ ergibt rund {round(sek)} Sekunden.", "Taschenrechner: 2^n berechnen, dann durch 1 000 000 teilen.")
mc("Welche Zeitkomplexität ist für große n am ungünstigsten?", ["O(n!)", "O(n³)", "O(n log n)", "O(n)"], 0,
   "Die Fakultät wächst noch schneller als jede Potenz und als 2ⁿ.")
match("Ordne die Aufwandsklasse einem typischen Beispiel zu.", [["O(1)", "Zugriff auf ein Listenelement über den Index"], ["O(log n)", "binäre Suche in einer sortierten Liste"],
      ["O(n)", "lineare Suche in einer Liste"], ["O(n²)", "einfache Sortierverfahren wie Bubblesort"]], "Die Klasse sagt, wie stark der Aufwand mit n wächst.")
tf("Probleme, die in polynomieller Zeit lösbar sind (z. B. O(n²)), gelten als praktisch lösbar.", True, "Polynomielle Algorithmen bleiben auch für große n meist beherrschbar.")
tf("Probleme mit exponentiellem Aufwand sind für größere Eingaben praktisch unlösbar, obwohl sie theoretisch lösbar sind.", True,
   "Beispiel: Alle Lösungen ausprobieren. Schon n = 100 überschreitet jede Rechenkapazität.")
for n in (5, 6, 8):
    import math
    r = math.factorial(n - 1) // 2
    short(f"Wie viele verschiedene Rundreisen gibt es bei {n} Städten (Start beliebig, Richtung egal), wenn jede Stadt genau einmal besucht wird?", [str(r)],
          f"Es gibt ({n} − 1)!/2 = {r} Rundreisen.", "Formel: (n − 1)! / 2.")
mc("Worum geht es beim Problem des Handlungsreisenden (Travelling Salesman)?", ["Die kürzeste Rundreise durch alle Orte zu finden, die jeden Ort genau einmal besucht.", "Die Fahrzeit zwischen zwei Orten zu messen.",
   "Eine Landkarte zu zeichnen.", "Den schnellsten Zug zu finden."], 0, "Das Problem gilt als typisch schwer: Es ist NP-vollständig.")
mc("Wofür steht die Abkürzung P bei P versus NP?", ["Probleme, die ein deterministischer Algorithmus in polynomieller Zeit löst", "Probleme mit Python-Lösung", "Probleme der Programmierung", "praktisch unlösbare Probleme"], 0,
   "NP: Lösungen lassen sich in polynomieller Zeit überprüfen. Ob P = NP gilt, ist ungeklärt.")
tf("Ob P = NP gilt, ist bis heute ungeklärt.", True, "Es ist eines der berühmtesten offenen Probleme der Informatik.")
mc("Was ist eine Heuristik?", ["ein Näherungsverfahren, das schnell eine gute, aber nicht unbedingt beste Lösung liefert", "ein exakter Beweis", "ein Fehler im Programm", "ein Datenformat"], 0,
   "Bei sehr schweren Problemen begnügt man sich oft mit guten Näherungslösungen.")
mc("Beim Handlungsreisenden besucht man immer die nächste noch nicht besuchte Stadt. Wie nennt man ein solches Verfahren?", ["Heuristik (Nächster-Nachbar-Verfahren)", "exakter Algorithmus", "Verschlüsselung", "Sortierverfahren"], 0,
   "Das Verfahren ist schnell, findet aber nicht immer die kürzeste Rundreise.")
free("Erkläre mit eigenen Worten, warum das Halteproblem unentscheidbar ist, und nenne eine praktische Folge für die Softwareentwicklung.",
     "Angenommen, es gäbe ein Programm H, das für jedes Programm P und jede Eingabe sagt, ob P hält. Daraus baut man ein Programm D, das H auf sich selbst anwendet und das Gegenteil tut: Wenn H „hält“ sagt, läuft D ewig, sonst hält D. Das widerspricht sich, also kann H nicht existieren. Folge: Kein Werkzeug kann für alle Programme automatisch Endlosschleifen finden.",
     ["Annahme eines Entscheiders", "Widerspruchsidee (Programm, das sich selbst widerspricht)", "Schluss: Entscheider existiert nicht", "praktische Folge genannt"])
free("Mia vergleicht zwei Suchverfahren: eines braucht n Schritte, das andere n² Schritte. Erkläre, warum bei n = 1 000 000 der Unterschied entscheidend ist, auch wenn der Rechner sehr schnell ist.",
     "n Schritte sind eine Million, n² sind eine Billion (10¹²). Bei 10⁹ Schritten pro Sekunde dauert das erste etwa 1 Millisekunde, das zweite rund 1000 Sekunden (über 16 Minuten). Schnellere Hardware ändert nur den Faktor, nicht das Wachstum.",
     ["Anzahl der Schritte berechnet", "Vergleich der Zeiten", "Wachstum statt Hardware als Argument"])


# ------------------------------------------------------------------ Klasse 11/12: Rechnerarchitektur und Zahldarstellung
TOPICS.append({"id": "zahldarstellung", "name": "Rechnerarchitektur und Zahldarstellung", "grade": "11/12"})
topic("zahldarstellung")


def zk(n, bits=8):
    return format(n & (2 ** bits - 1), f"0{bits}b")


def zk_wert(s):
    v = int(s, 2)
    return v - 2 ** len(s) if s[0] == "1" else v


def mit_leer(s):
    """Bitmuster auch mit Leerzeichen nach je vier Stellen erlauben (Antwortvarianten)."""
    teile = " ".join(s[i:i + 4] for i in range(0, len(s), 4))
    return list(dict.fromkeys([s, teile]))


mc("Welche Bestandteile hat die von-Neumann-Architektur?", ["Rechenwerk, Steuerwerk, Speicher, Ein-/Ausgabewerk und Bussystem", "nur Prozessor und Monitor",
   "Tastatur, Maus und Drucker", "Betriebssystem und Anwendungsprogramme"], 0,
   "Rechenwerk und Steuerwerk bilden zusammen die CPU. Daten und Programme liegen im selben Speicher.")
mc("Was ist das wichtigste Merkmal der von-Neumann-Architektur?", ["Programme und Daten liegen im selben Speicher.", "Es gibt keinen Arbeitsspeicher.", "Jede Anwendung hat eine eigene CPU.",
   "Der Rechner arbeitet nur mit Dezimalzahlen."], 0, "Dadurch lassen sich Programme wie Daten laden, ändern und speichern.")
match("Ordne die Komponenten ihrer Aufgabe zu.", [["Rechenwerk (ALU)", "führt arithmetische und logische Operationen aus"], ["Steuerwerk", "holt Befehle und steuert den Ablauf"],
      ["Arbeitsspeicher", "enthält Programme und Daten, auf die die CPU direkt zugreift"], ["Bus", "überträgt Daten, Adressen und Steuersignale zwischen den Komponenten"]],
      "Die CPU holt Befehle aus dem Speicher, decodiert und führt sie aus.")
order("Bringe die Phasen des Befehlszyklus in die richtige Reihenfolge.", ["Befehl aus dem Speicher holen (Fetch)", "Befehl decodieren (Decode)", "Befehl ausführen (Execute)", "Ergebnis zurückschreiben"],
      "Danach beginnt der Zyklus mit dem nächsten Befehl. Der Befehlszähler zeigt auf dessen Adresse.")
mc("Welche Aufgabe hat der Befehlszähler (Program Counter)?", ["Er enthält die Adresse des nächsten auszuführenden Befehls.", "Er zählt die Anzahl der Programme.", "Er speichert Ergebnisse der ALU.", "Er misst die Taktfrequenz."], 0,
   "Nach jedem Befehl wird er normalerweise erhöht; bei Sprüngen wird ein neuer Wert geladen.")
mc("Was bedeutet der „von-Neumann-Flaschenhals“?", ["Daten und Befehle teilen sich denselben Bus, das begrenzt die Geschwindigkeit.", "Der Rechner hat zu wenig Arbeitsspeicher.", "Der Monitor ist zu klein.", "Das Betriebssystem ist zu langsam."], 0,
   "CPU und Speicher sind durch einen Bus verbunden, dessen Übertragungsrate die Rechenleistung begrenzen kann.")
short("Wie viele Bit hat ein Byte?", ["8", "acht"], "1 Byte = 8 Bit.")
short("Wie viele Byte hat ein Kibibyte (KiB)?", ["1024"], "Das Binärpräfix Kibi steht für 2¹⁰ = 1024.")
short("Wie viele Byte hat ein Kilobyte (kB) im SI-System?", ["1000"], "Das SI-Präfix kilo steht immer für 1000.")
mc("Welche Aussage über KiB und kB ist richtig?", ["1 KiB = 1024 B, 1 kB = 1000 B", "1 KiB = 1000 B, 1 kB = 1024 B", "KiB und kB sind immer gleich", "1 KiB = 8 B"], 0,
   "Die Binärpräfixe Kibi, Mebi, Gibi ... beziehen sich auf Potenzen von 2, kilo, mega, giga auf Potenzen von 10.")
short("Wie viele KiB sind 2 MiB?", ["2048"], "1 MiB = 1024 KiB, also 2 MiB = 2048 KiB.")
short("Wie viele Byte sind 3 KiB?", ["3072"], "3 · 1024 = 3072.")
short("Ein Bild hat 1000 × 800 Pixel mit je 3 Byte (RGB). Wie viele Byte belegt es unkomprimiert?", ["2400000", "2,4 MB"],
      "1000 · 800 · 3 = 2 400 000 Byte (rund 2,4 MB).", exact=False)
short("Eine SD-Karte wird mit 32 GB (SI) angegeben. Wie viele Byte sind das?", ["32000000000"],
      "Giga bedeutet 10⁹, also 32 · 10⁹ = 32 000 000 000 Byte.")
mc("Warum zeigt ein Betriebssystem für eine 500-GB-Festplatte oft nur etwa 465 GiB an?", ["Der Hersteller rechnet mit Faktor 1000, das System mit Faktor 1024.", "Die Festplatte ist defekt.", "Ein Teil der Daten ist gelöscht.", "Das System zählt Bits statt Bytes."], 0,
   "500 · 10⁹ Byte ÷ 2³⁰ ≈ 465,7 GiB. Die Zahl der Bytes ist gleich, nur die Einheit unterscheidet sich.")
for bits in (4, 8, 10):
    short(f"Wie viele verschiedene Werte lassen sich mit {bits} Bit darstellen?", [str(2 ** bits)], f"Jedes Bit verdoppelt die Möglichkeiten: 2^{bits} = {2 ** bits}.")
short("Welcher größte Wert lässt sich mit 8 Bit ohne Vorzeichen darstellen?", ["255"], "Von 0 bis 2⁸ − 1 = 255.")
short("Welche kleinste negative Zahl lässt sich mit 8 Bit im Zweierkomplement darstellen?", ["-128", "−128"], "Der Bereich im Zweierkomplement geht von −2⁷ = −128 bis 2⁷ − 1 = 127.")
short("Welche größte Zahl lässt sich mit 8 Bit im Zweierkomplement darstellen?", ["127"], "Das höchstwertige Bit ist das Vorzeichen. Es bleiben 7 Bit für den Betrag: 2⁷ − 1 = 127.")
for n in (5, -5, -1, -100, 77, -128):
    short(f"Stelle {n} im Zweierkomplement mit 8 Bit dar.", mit_leer(zk(n)),
          (f"{n} ist nicht negativ, also normale Dualzahl mit führenden Nullen: {zk(n)}." if n >= 0 else
           f"Betrag {-n} dual: {zk(-n) if n != -128 else '10000000'}, alle Bits kippen und 1 addieren: {zk(n)}."),
          "Negativ: Bits invertieren, dann 1 addieren.", exact=True)
for s in ["11111011", "10000001", "11110000", "01111111", "10101010"]:
    short(f"Welche Dezimalzahl stellt das Bitmuster {s} im Zweierkomplement (8 Bit) dar?", [str(zk_wert(s))],
          f"Höchstes Bit: {s[0]}, also {'negativ' if s[0] == '1' else 'positiv'}. Wert = {zk_wert(s)}.", "Prüfe zuerst das höchstwertige Bit.")
tf("Im Zweierkomplement mit 8 Bit hat die Zahl 0 zwei verschiedene Darstellungen.", False, "Anders als beim Vorzeichen-Betrag-Verfahren gibt es nur 00000000. Das ist ein Vorteil des Zweierkomplements.")
mc("Welchen Vorteil hat das Zweierkomplement beim Rechnen?", ["Addition und Subtraktion funktionieren mit demselben Addierwerk, auch bei negativen Zahlen.", "Man braucht keine Bits.", "Die Zahlen werden immer kleiner.", "Es gibt keinen Überlauf."], 0,
   "Subtraktion a − b wird als a + (−b) gerechnet.")
for a, b in [(53, 25), (100, 27), (13, 6), (90, 45)]:
    short(f"Addiere die Dualzahlen {format(a, 'b')} und {format(b, 'b')} und gib das Ergebnis dual an.", [format(a + b, "b")],
          f"{a} + {b} = {a + b} = {format(a + b, 'b')}₂. Von rechts mit Übertrag addieren.", "Rechne von rechts nach links und merke den Übertrag.", exact=True)
for a, b in [(-5, 3), (7, -9), (-20, -4)]:
    short(f"Berechne {a} + ({b}) im Zweierkomplement mit 8 Bit und gib das Ergebnis als Bitmuster an.", mit_leer(zk(a + b)),
          f"{zk(a)} + {zk(b)} = {zk(a + b)} (Übertrag über das 8. Bit wird verworfen). Das entspricht {a + b}.", exact=True)
for a, b in [(100, 50), (127, 1)]:
    mc(f"Zwei 8-Bit-Zahlen im Zweierkomplement: {a} + {b}. Was passiert?", ["Überlauf: das Ergebnis passt nicht in 8 Bit und wird falsch (negativ) dargestellt", "Das Ergebnis ist korrekt", "Es entsteht eine Kommazahl", "Der Rechner meldet einen Syntaxfehler"], 0,
       f"{a} + {b} = {a + b} > 127. Das Bitmuster {zk(a + b)} bedeutet {zk_wert(zk(a + b))}. Das nennt man Überlauf (Overflow).")
short("Welches Ergebnis erhält man bei der Multiplikation 101₂ · 11₂ (dual)?", ["1111"], "5 · 3 = 15 = 1111₂. Schriftlich: 101 + 1010 = 1111.", "Verschiebe 101 um eine Stelle nach links und addiere.", exact=True)
tf("Das Verschieben einer Dualzahl um eine Stelle nach links entspricht der Multiplikation mit 2.", True, "Wie im Dezimalsystem das Anhängen einer Null mit 10 multipliziert.")
mc("Wie multipliziert man zwei positive Dualzahlen schriftlich?", ["Für jede 1 im Multiplikator addiert man den entsprechend verschobenen Multiplikanden.", "Man subtrahiert die Zahlen.", "Man wandelt sie in Hexadezimal um und teilt.", "Man invertiert alle Bits."], 0,
   "Das ist das Schulverfahren, nur mit Zweierpotenzen. Mit Schiebe- und Additionsschritten rechnet auch die ALU.")
for x in ["0,5", "0,25", "0,75", "0,625"]:
    v = float(x.replace(",", "."))
    bits = ""
    r = v
    while r:
        r *= 2
        bits += str(int(r))
        r -= int(r)
    short(f"Stelle die Dezimalzahl {x} als Dualbruch dar (Nachkommastellen nach „0,“).", [bits, "0," + bits, "0." + bits],
          f"Wiederholt mit 2 multiplizieren und die Vorkommastelle notieren: {x} = 0,{bits}₂.", "Mit 2 multiplizieren, die Ziffer vor dem Komma aufschreiben, mit dem Rest weitermachen.", exact=True)
short("Berechne den Wert des Dualbruchs 0,11₂ als Dezimalzahl.", ["0,75", "0.75"], "0,11₂ = 1/2 + 1/4 = 0,75.")
tf("Die Dezimalzahl 0,1 lässt sich im Dualsystem mit endlich vielen Nachkommastellen exakt darstellen.", False,
   "0,1 = 0,000110011...₂ ist ein periodischer Dualbruch. Deshalb ist 0,1 im Rechner nur eine Näherung.")
short("Was gibt print(0.1 + 0.2 == 0.3) in Python aus?", ["False", "falsch"], f"Die Summe ist {0.1 + 0.2!r} und nicht exakt 0.3, weil beide Summanden nur angenähert gespeichert sind.",
      "Gleitkommazahlen sind Näherungen.", text="print(0.1 + 0.2 == 0.3)")
out("Was gibt der Code aus?", "print(0.1 + 0.2)", "Wegen der Rundung bei der Dualdarstellung ergibt sich nicht genau 0.3.", "Das ist ein typisches Rundungsproblem.")
mc("Wie vergleicht man zwei Gleitkommazahlen a und b sinnvoll auf Gleichheit?", ["abs(a - b) < kleine Toleranz", "a == b", "a is b", "str(a) == b"], 0,
   "Wegen Rundungsfehlern prüft man, ob der Unterschied kleiner als eine vorgegebene Schranke ist.")
cloze("Eine Gleitkommazahl besteht aus Vorzeichen, ___ und ___.", [["Mantisse"], ["Exponent"]], "Wert = ± Mantisse · 2^Exponent. Die Länge von Mantisse und Exponent legt die Genauigkeit fest.")
mc("Was bestimmt hauptsächlich, wie genau eine Gleitkommazahl ist?", ["die Anzahl der Mantissenbits", "die Farbe des Bildschirms", "die Größe des Gehäuses", "die Anzahl der Programme"], 0,
   "Mehr Mantissenbits bedeuten mehr signifikante Stellen.")
short("Wie viele Bit hat eine Gleitkommazahl vom Typ „double“ (IEEE 754) insgesamt?", ["64"], "Double hat 64 Bit: 1 Vorzeichenbit, 11 Bit Exponent und 52 Bit Mantisse.")
tf("Bei einer Festkommadarstellung mit festgelegter Stellenzahl können nur endlich viele Dezimalzahlen exakt dargestellt werden.", True,
   "Mit k Nachkommabits sind nur Vielfache von 2⁻ᵏ möglich, alle anderen Werte werden gerundet.")
short("Mit 3 Nachkommabits sind nur Vielfache welches Bruchs darstellbar? (Antwort als Bruch mit Zähler 1)", ["1/8"], "2⁻³ = 1/8 = 0,125. Kleiner können die Schritte nicht sein.", exact=True)
mc("Welche Dualzahl (Festkomma, 4 Vorkomma- und 2 Nachkommastellen) entspricht 5,75?", ["0101,11", "0101,01", "0110,11", "0101,10"], 0, "5 = 0101, 0,75 = 0,11. Zusammen 0101,11.")
tf("Das Rechnen mit Gleitkommazahlen kann zu Rundungsfehlern führen, die sich bei vielen Rechenschritten aufsummieren.", True,
   "Deshalb sollten Geldbeträge besser als ganze Cent-Werte gespeichert werden.")
mc("Warum speichert man Geldbeträge in Programmen oft als ganze Cent-Beträge statt als Gleitkommazahl?", ["um Rundungsfehler zu vermeiden", "weil Gleitkommazahlen keine Nullen speichern können", "weil Cent-Werte weniger Speicher brauchen als Zahlen", "weil Python keine Kommazahlen kennt"], 0,
   "Ganze Zahlen werden exakt gespeichert, 0,10 € als Gleitkommazahl dagegen nicht.")
mc("Wie viele Hexadezimalstellen braucht man für ein Bitmuster der Länge 16?", ["4", "2", "8", "16"], 0, "Eine Hexadezimalziffer steht für 4 Bit. 16 : 4 = 4.")
short("Wandle 11001011₂ ins Hexadezimalsystem um.", ["CB", "cb", "0xCB", "0xcb"], "1100 = C, 1011 = B. Zusammen CB.", "Gruppiere immer vier Bit.", exact=True)
short("Wandle 0xA7 in eine Dezimalzahl um.", ["167"], "A = 10, 7 = 7: 10 · 16 + 7 = 167.")
free("Erkläre, warum die Rechnung 0,1 + 0,2 in vielen Programmiersprachen nicht exakt 0,3 ergibt. Nenne eine Folgerung für den Vergleich von Gleitkommazahlen.",
     "0,1 und 0,2 sind im Dualsystem periodische Brüche und werden nur gerundet gespeichert. Die Summe weicht deshalb minimal von 0,3 ab. Man vergleicht daher nicht mit ==, sondern prüft, ob die Differenz kleiner als eine Toleranz ist.",
     ["periodischer Dualbruch erwähnt", "Rundung als Ursache", "Vergleich mit Toleranz"])


# ------------------------------------------------------------------ Klasse 11/12: Digitaltechnik
TOPICS.append({"id": "digitaltechnik", "name": "Digitaltechnik: Logikgatter, Flipflops und Addierwerke", "grade": "11/12"})
topic("digitaltechnik")

GATTER = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b), "XOR": lambda a, b: a ^ b}


def schaltwert(ausdruck, **w):
    """Wertet einen Ausdruck mit NOT/AND/OR/NAND/NOR/XOR-Funktionen aus."""
    env = {"NOT": lambda a: 1 - a, **GATTER, **w}
    return eval(ausdruck, {"__builtins__": {}}, env)


def schreib(ausdruck):
    return ausdruck.replace("NOT(", "NOT(")


cloze("Ein UND-Gatter (AND) liefert nur dann 1, wenn ___ Eingänge 1 sind. Ein ODER-Gatter (OR) liefert 1, wenn ___ ein Eingang 1 ist.",
      [["alle", "beide"], ["mindestens"]], "AND = alle Bedingungen, OR = mindestens eine Bedingung.")
for g in ["NAND", "NOR"]:
    z = ", ".join(f"{a}{b}→{GATTER[g](a, b)}" for a in (0, 1) for b in (0, 1))
    mc(f"Welche Wertetabelle (Eingänge A B → Ausgang) gehört zum {g}-Gatter?",
       [z, ", ".join(f"{a}{b}→{GATTER['AND'](a, b)}" for a in (0, 1) for b in (0, 1)), ", ".join(f"{a}{b}→{GATTER['OR'](a, b)}" for a in (0, 1) for b in (0, 1)),
        ", ".join(f"{a}{b}→{GATTER['XOR'](a, b)}" for a in (0, 1) for b in (0, 1))], 0,
       (f"NAND ist ein negiertes AND: Ausgang 0 nur bei 11." if g == "NAND" else "NOR ist ein negiertes OR: Ausgang 1 nur bei 00."))
for g in ["AND", "OR", "NAND", "NOR", "XOR"]:
    for a, b in [(1, 0), (1, 1), (0, 0)]:
        if g == "XOR" and (a, b) == (0, 0):
            continue
        short(f"Welchen Wert (0 oder 1) hat der Ausgang eines {g}-Gatters bei A = {a} und B = {b}?", [str(GATTER[g](a, b))],
              f"{g}({a}, {b}) = {GATTER[g](a, b)}.", "Schlage die Wertetabelle des Gatters nach.")
tf("Mit NAND-Gattern allein lassen sich alle anderen Logikgatter nachbauen.", True, "NAND ist „universell“: NOT(A) = NAND(A, A), AND = NOT(NAND), und OR ergibt sich aus De Morgan.")
mc("Wie baut man aus einem NAND-Gatter einen Inverter (NOT)?", ["Beide Eingänge zusammenschalten", "Einen Eingang auf 0 legen", "Den Ausgang auf einen Eingang zurückführen", "Zwei NAND-Gatter parallel schalten"], 0,
   "NAND(A, A) = NOT(A AND A) = NOT A.")
match("Ordne den Gattern ihre Funktion zu.", [["AND", "1 nur, wenn alle Eingänge 1 sind"], ["OR", "1, wenn mindestens ein Eingang 1 ist"],
      ["NOT", "kehrt den Eingangswert um"], ["NOR", "1 nur, wenn alle Eingänge 0 sind"]], "NOR ist die Negation von OR.")
AUSD = ["OR(AND(A, B), NOT(C))", "AND(OR(A, B), NOT(A))", "NOR(A, B)", "NAND(A, OR(B, C))", "XOR(A, AND(B, C))"]
import itertools
for ausd in AUSD:
    zeilen = [(a, b, c, schaltwert(ausd, A=a, B=b, C=c)) for a, b, c in itertools.product((0, 1), repeat=3)]
    for (a, b, c) in [(1, 0, 1), (0, 1, 0), (1, 1, 0)]:
        w = schaltwert(ausd, A=a, B=b, C=c)
        short(f"Wie lautet der Ausgangswert (0 oder 1) der Schaltung  {ausd}  für A = {a}, B = {b}, C = {c}?", [str(w)],
              f"Von innen nach außen auswerten: Ergebnis {w}.", "Werte zuerst die inneren Gatter aus.")
cnt = sum(schaltwert("OR(AND(A, B), NOT(C))", A=a, B=b, C=c) for a, b, c in itertools.product((0, 1), repeat=3))
short("Wie viele der 8 möglichen Eingangsbelegungen ergeben bei  OR(AND(A, B), NOT(C))  den Ausgang 1?", [str(cnt)], f"Man prüft alle 8 Zeilen der Wertetabelle: {cnt} Mal ist der Ausgang 1.", "Erstelle die Wertetabelle mit 8 Zeilen.")
cnt = sum(schaltwert("XOR(A, AND(B, C))", A=a, B=b, C=c) for a, b, c in itertools.product((0, 1), repeat=3))
short("Wie viele der 8 Eingangsbelegungen ergeben bei  XOR(A, AND(B, C))  den Ausgang 1?", [str(cnt)], f"Prüfe alle 8 Zeilen: {cnt} Mal ist der Ausgang 1.", "Erstelle die Wertetabelle.")
mc("Zwei Schaltungen heißen gleichwertig, wenn ...", ["sie für alle Eingangsbelegungen denselben Ausgang liefern", "sie gleich viele Gatter haben", "sie dieselben Eingänge haben", "sie gleich schnell sind"], 0,
   "Man prüft das mit Wertetabellen oder mit Umformungsregeln (z. B. De Morgan).")
mc("Welche Umformung gehört zum Gesetz von De Morgan?", ["NOT(A AND B) = NOT A OR NOT B", "NOT(A AND B) = NOT A AND NOT B", "A AND B = A OR B", "NOT(A OR B) = NOT A OR NOT B"], 0,
   "Beim Auflösen der Negation wird AND zu OR und umgekehrt: NOT(A OR B) = NOT A AND NOT B.")
tf("Es gilt NOT(A OR B) = (NOT A) AND (NOT B).", True, "Das ist das zweite De Morganʼsche Gesetz. Ein NOR-Gatter lässt sich also auch mit NOT und AND bauen.")
mc("Was ist die disjunktive Normalform (DNF)?", ["eine ODER-Verknüpfung von UND-Termen (Minterme)", "eine UND-Verknüpfung von ODER-Termen", "eine Tabelle mit Dezimalzahlen", "eine Zeichnung eines Schaltplans"], 0,
   "Für jede Zeile mit Ausgang 1 bildet man einen UND-Term, alle Terme werden mit OR verknüpft.")
for ausd, name in [("XOR(A, B)", "XOR"), ("AND(A, NOT(B))", "A und nicht B")]:
    ones = [(a, b) for a in (0, 1) for b in (0, 1) if schaltwert(ausd, A=a, B=b)]
    term = " OR ".join("(" + ("A" if a else "NOT A") + " AND " + ("B" if b else "NOT B") + ")" for a, b in ones)
    short(f"Bei der Funktion {ausd} gibt es zwei Eingangsbelegungen mit zwei Ausgängen. Wie viele Zeilen der Wertetabelle (von 4) haben Ausgang 1?" if False else
          f"Wie viele Terme hat die DNF der Funktion {ausd}?", [str(len(ones))], f"Zeilen mit Ausgang 1: {', '.join(f'A={a}, B={b}' for a, b in ones)}. DNF: {term}.",
          "Jede Zeile mit Ausgang 1 liefert einen Minterm.")
mc("Welche Zeile der Wertetabelle liefert den Minterm (NOT A) AND B?", ["A = 0, B = 1", "A = 1, B = 0", "A = 1, B = 1", "A = 0, B = 0"], 0, "Ein Minterm ist genau für eine Belegung wahr. Hier: A ist 0 (negiert) und B ist 1.")
mc("Die DNF einer Funktion lautet (A AND B) OR (NOT A AND NOT B). Welche Funktion ist das?", ["Äquivalenz (Ausgang 1, wenn A und B gleich sind)", "XOR", "NAND", "NOR"], 0,
   "Ausgang 1 bei 00 und 11, sonst 0. XOR ist das Gegenteil davon.")
tf("Jede Funktion mit endlich vielen Eingängen lässt sich in disjunktiver Normalform darstellen.", True, "Man schreibt für jede Zeile mit Ausgang 1 einen Minterm auf. Hat die Funktion nie den Wert 1, ist die DNF leer (immer 0).")
cloze("Ein Flipflop ist ein ___ Speicherbaustein. Es kann ___ Bit speichern.", [["bistabiler", "bistabil", "digitaler"], ["1", "ein", "genau ein"]],
      "Es hat zwei stabile Zustände (0 und 1) und behält seinen Zustand, bis es neu gesetzt wird.")
mc("Welche Eingänge hat ein RS-Flipflop?", ["Set (S) und Reset (R)", "nur einen Eingang A", "Plus und Minus", "Start und Stopp"], 0, "S setzt den Ausgang Q auf 1, R setzt Q auf 0.")
mc("Ein RS-Flipflop hat Q = 0. Was passiert bei S = 1, R = 0?", ["Q wird 1.", "Q bleibt 0.", "Q wird 0 und Q̄ wird 0.", "Der Speicherinhalt wird gelöscht."], 0, "Setzen: S = 1 bringt Q auf 1.")
mc("Ein RS-Flipflop hat Q = 1. Was passiert bei S = 0, R = 0?", ["Q bleibt 1 (Speichern).", "Q wird 0.", "Q wird undefiniert.", "Q kippt bei jedem Takt."], 0, "Beide Eingänge 0 bedeutet: halten. Das ist der Speicherfall.")
mc("Welche Eingangsbelegung ist beim RS-Flipflop verboten (unzulässig)?", ["S = 1 und R = 1", "S = 0 und R = 0", "S = 1 und R = 0", "S = 0 und R = 1"], 0, "Beide Eingänge gleichzeitig auf 1 ergeben einen unzulässigen bzw. nicht eindeutigen Zustand.")
mc("Ein D-Flipflop speichert bei der Taktflanke ...", ["den Wert am Dateneingang D", "immer 0", "das Gegenteil von Q", "die Taktfrequenz"], 0, "Mit D-Flipflops baut man Register: ein Flipflop pro Bit.")
mc("Wie viele D-Flipflops braucht man mindestens, um ein Byte zu speichern?", ["8", "1", "4", "16"], 0, "Ein Flipflop speichert 1 Bit, ein Byte hat 8 Bit.")
tf("Ein Flipflop ist eine Schaltung mit Gedächtnis: Der Ausgang hängt nicht nur von den aktuellen Eingängen ab.", True, "Reine Gatterschaltungen haben kein Gedächtnis, Flipflops haben durch die Rückkopplung eines.")
mc("Wodurch entsteht beim Flipflop das Gedächtnis?", ["durch Rückkopplung der Ausgänge auf die Eingänge", "durch eine Batterie", "durch einen Festplattenzugriff", "durch einen Bildschirm"], 0, "Zwei überkreuz gekoppelte NOR- oder NAND-Gatter halten ihren Zustand.")
for a, b in itertools.product((0, 1), repeat=2):
    s, c = a ^ b, a & b
    short(f"Ein Halbaddierer addiert A = {a} und B = {b}. Gib Summenbit S und Übertrag C als zwei Ziffern ein (S zuerst).", [f"{s}{c}", f"{s} {c}", f"{s},{c}"],
          f"S = A XOR B = {s}, C = A AND B = {c}. Es gilt {a} + {b} = {2 * c + s} (dual {c}{s}).", "S ist XOR, C ist AND.", exact=True)
mc("Aus welchen Gattern besteht ein Halbaddierer?", ["XOR (Summe) und AND (Übertrag)", "OR und NOT", "NOR und NAND", "zwei Flipflops"], 0, "S = A XOR B, C = A AND B.")
for a, b, c in [(1, 1, 1), (1, 0, 1), (0, 1, 0), (1, 1, 0)]:
    t = a + b + c
    short(f"Ein Volladdierer addiert A = {a}, B = {b} und den Übertrag Cin = {c}. Gib die Summe S und den Übertrag Cout als zwei Ziffern ein (S zuerst).",
          [f"{t % 2}{t // 2}", f"{t % 2} {t // 2}", f"{t % 2},{t // 2}"], f"{a} + {b} + {c} = {t} = {t // 2}{t % 2}₂. Das Summenbit ist {t % 2}, der Übertrag {t // 2}.",
          "Zähle die Einsen zusammen.", exact=True)
mc("Aus wie vielen Halbaddierern und welchem weiteren Gatter besteht ein Volladdierer?", ["zwei Halbaddierer und ein OR-Gatter", "ein Halbaddierer und ein NOT-Gatter", "drei Flipflops", "vier NAND-Gatter und ein Takt"], 0,
   "Der erste Halbaddierer addiert A und B, der zweite die Summe und Cin, die beiden Überträge werden mit OR verknüpft.")
mc("Wozu braucht man den Übertragseingang (Cin) beim Volladdierer?", ["um den Übertrag der niedrigeren Stelle zu berücksichtigen", "um das Ergebnis zu löschen", "um zu subtrahieren", "um den Takt zu zählen"], 0,
   "Nur das niedrigste Bit kommt mit dem Halbaddierer aus. Alle höheren Stellen müssen einen Übertrag mit addieren.")
short("Wie viele Volladdierer braucht ein 4-Bit-Addierwerk (Ripple-Carry) mindestens, wenn man die niedrigste Stelle ebenfalls mit einem Volladdierer baut?", ["4", "vier"], "Pro Stelle ein Volladdierer, die Überträge laufen von rechts nach links durch die Kette.")
tf("Beim Ripple-Carry-Addierwerk muss der Übertrag nacheinander durch alle Stellen laufen, das kostet Zeit.", True, "Deshalb sind schnellere Addierwerke mit vorausberechnetem Übertrag (Carry-Lookahead) entwickelt worden.")
for a, b in [(5, 3), (9, 7), (6, 6)]:
    short(f"Ein 4-Bit-Addierwerk addiert {format(a, '04b')} und {format(b, '04b')}. Wie lautet das 4-Bit-Ergebnis? (Ein Übertrag aus der obersten Stelle wird ignoriert.)",
          mit_leer(format((a + b) % 16, "04b")), f"{a} + {b} = {a + b}; als 4-Bit-Muster {format((a + b) % 16, '04b')}" + ("; der Übertrag wird verworfen." if a + b >= 16 else "."), exact=True)
mc("Was ist ein Multiplexer?", ["ein Schaltnetz, das aus mehreren Eingängen mit Steuerleitungen einen auswählt", "ein Flipflop mit zwei Eingängen", "ein Bildschirmtyp", "ein Speicher für Programme"], 0, "Bei 2 Steuerbits wählt er einen von 4 Dateneingängen aus.")
mc("Was unterscheidet ein Schaltnetz von einem Schaltwerk?", ["Das Schaltwerk hat Speicher (Zustand), das Schaltnetz nicht.", "Das Schaltnetz hat Speicher, das Schaltwerk nicht.", "Das Schaltwerk hat keine Eingänge.", "Das Schaltnetz arbeitet nur mit Wechselstrom."], 0,
   "Addierer sind Schaltnetze, Register und Zähler sind Schaltwerke.")
mc("Ein Analog-Digital-Wandler (ADC) ...", ["wandelt eine analoge Spannung in einen Binärwert um", "wandelt Binärwerte in Spannungen um", "speichert Programme", "verschlüsselt Daten"], 0,
   "Er tastet das Signal ab (Abtastrate) und rundet auf eine feste Anzahl Stufen (Auflösung in Bit).")
short("Mit wie vielen Stufen kann ein 8-Bit-AD-Wandler eine Spannung unterscheiden?", ["256"], "2⁸ = 256 Stufen.")
short("Ein 10-Bit-AD-Wandler misst 0 V bis 5 V. Wie viele verschiedene Messwerte kann er liefern?", ["1024"], "2¹⁰ = 1024 Stufen.")
mc("Was bewirkt eine höhere Abtastrate beim Digitalisieren?", ["Das Signal wird zeitlich genauer erfasst.", "Die Spannung wird in mehr Stufen unterteilt.", "Die Datei wird kleiner.", "Das Signal wird verschlüsselt."], 0,
   "Abtastrate = Messungen pro Sekunde. Die Auflösung (Bit) bestimmt dagegen die Stufen in der Amplitude.")
mc("Was bewirkt eine höhere Auflösung (mehr Bit pro Messwert)?", ["Die Amplitude wird feiner abgestuft.", "Es wird häufiger gemessen.", "Die Datei wird immer kleiner.", "Das Signal wird gefiltert."], 0, "Mehr Bits bedeuten mehr Stufen, also kleinere Rundungsfehler.")
tf("Ein Digital-Analog-Wandler (DAC) macht aus einem Binärwert wieder eine Spannung, zum Beispiel für den Kopfhörerausgang.", True, "Er erzeugt eine Spannung, die proportional zum Binärwert ist.")
free("Erkläre, wie man aus zwei Halbaddierern und einem OR-Gatter einen Volladdierer baut. Gib an, welcher Wert bei A = 1, B = 1, Cin = 1 herauskommt.",
     "Halbaddierer 1 addiert A und B (S1, C1). Halbaddierer 2 addiert S1 und Cin (S, C2). Der Übertrag Cout = C1 OR C2. Bei 1 + 1 + 1: S1 = 0, C1 = 1; S = 1, C2 = 0; Cout = 1. Ergebnis: Summe 1, Übertrag 1 (= 3 dual 11).",
     ["zwei Halbaddierer in Reihe", "OR für die Überträge", "korrektes Ergebnis S = 1 und Cout = 1"])
free("Erstelle die Wertetabelle für Y = (A AND B) OR (NOT A AND NOT B) und benenne die Funktion.",
     "A B Y: 00→1, 01→0, 10→0, 11→1. Y ist genau dann 1, wenn A und B gleich sind: Äquivalenz (negiertes XOR, XNOR).",
     ["vollständige Wertetabelle", "richtige Werte", "Funktion als Äquivalenz bzw. XNOR benannt"])


# ------------------------------------------------------------------ Klasse 11/12: Suchen, Sortieren, Rekursion
TOPICS.append({"id": "such-sortier-rekursion", "name": "Such- und Sortieralgorithmen, Rekursion", "grade": "11/12"})
topic("such-sortier-rekursion")


def liste(l):
    return ", ".join(map(str, l))


def bubble_durchlauf(l, k):
    l = list(l)
    vergl = 0
    for _ in range(k):
        for i in range(len(l) - 1):
            vergl += 1
            if l[i] > l[i + 1]:
                l[i], l[i + 1] = l[i + 1], l[i]
    return l


def bubble_stats(l):
    l = list(l)
    vergl = tausch = 0
    for p in range(len(l) - 1):
        for i in range(len(l) - 1 - p):
            vergl += 1
            if l[i] > l[i + 1]:
                l[i], l[i + 1] = l[i + 1], l[i]
                tausch += 1
    return vergl, tausch


def select_schritt(l, k):
    l = list(l)
    for p in range(k):
        m = min(range(p, len(l)), key=lambda i: l[i])
        l[p], l[m] = l[m], l[p]
    return l


def insert_schritt(l, k):
    l = list(l)
    for p in range(1, k + 1):
        x = l[p]
        j = p - 1
        while j >= 0 and l[j] > x:
            l[j + 1] = l[j]
            j -= 1
        l[j + 1] = x
    return l


def binsuche(l, x):
    lo, hi, pr = 0, len(l) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        pr.append(l[m])
        if l[m] == x:
            return m, pr
        if l[m] < x:
            lo = m + 1
        else:
            hi = m - 1
    return -1, pr


def zahlen(l):
    return [liste(l), liste(l).replace(", ", ","), liste(l).replace(", ", " ")]


L1 = [5, 2, 8, 1, 9, 3]
L2 = [7, 3, 6, 1, 4]
L3 = [4, 9, 2, 7, 1, 6]
mc("Wie arbeitet die lineare Suche?", ["Sie prüft die Elemente der Reihe nach, bis das gesuchte gefunden ist oder die Liste zu Ende ist.", "Sie halbiert den Suchbereich in jedem Schritt.",
   "Sie sortiert die Liste vorher.", "Sie sucht nur am Anfang."], 0, "Die lineare Suche funktioniert auch in unsortierten Listen.")
mc("Was ist Voraussetzung für die binäre Suche?", ["Die Liste ist sortiert.", "Die Liste enthält nur gerade Zahlen.", "Die Liste hat höchstens 10 Elemente.", "Die Liste enthält keine Zahlen."], 0, "Nur bei Sortierung weiß man, in welcher Hälfte man weitersuchen muss.")
mc("Welche Zeitkomplexität hat die binäre Suche im ungünstigsten Fall?", ["O(log n)", "O(n)", "O(n²)", "O(1)"], 0, "Der Suchbereich wird in jedem Schritt halbiert.")
mc("Welche Zeitkomplexität hat die lineare Suche im ungünstigsten Fall?", ["O(n)", "O(log n)", "O(n²)", "O(1)"], 0, "Im ungünstigsten Fall werden alle n Elemente geprüft.")
for xs, x in [([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23), ([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 91), ([3, 8, 15, 21, 30, 42, 57], 42), ([3, 8, 15, 21, 30, 42, 57], 4)]:
    idx, pr = binsuche(xs, x)
    short(f"Wie viele Vergleiche mit einem Listenelement braucht die binäre Suche nach {x}?", [str(len(pr))],
          f"Mittlere Elemente: {liste(pr)}" + (f" – gefunden an Index {idx}." if idx >= 0 else " – nicht gefunden."),
          "Prüfe jeweils das mittlere Element (Index (lo + hi) // 2) des Suchbereichs.", text=f"sortierte Liste: [{liste(xs)}]")
short("Wie oft kann man 1000 Elemente höchstens halbieren, bis nur noch ein Element übrig ist? (ungefähr, aufgerundet)", ["10"], "2¹⁰ = 1024 ≥ 1000. Man braucht höchstens etwa 10 Halbierungen, also etwa 10 Vergleiche.")
mc("Eine sortierte Liste hat 1 000 000 Elemente. Wie viele Vergleiche braucht die binäre Suche höchstens ungefähr?", ["20", "1000", "500 000", "1 000 000"], 0, "2²⁰ ≈ 1 Million, also etwa 20 Halbierungen.")
for xs in (L1, L3):
    for k in (1, 2):
        r = bubble_durchlauf(xs, k)
        short(f"Wie sieht die Liste nach {k} vollständigen Durchlauf{'en' if k > 1 else ''} von Bubblesort aus?", zahlen(r),
              f"Benachbarte Elemente werden getauscht, wenn das linke größer ist. Nach {k} Durchlauf{'en' if k > 1 else ''}: {liste(r)}. Das größte Element steht ganz rechts.",
              "Vergleiche immer das Paar (i, i + 1) und tausche, wenn nötig.", text=f"Liste: [{liste(xs)}]", exact=True)
for xs in (L1, L2, L3):
    v, t = bubble_stats(xs)
    short(f"Wie viele Vertauschungen führt Bubblesort bei dieser Liste insgesamt aus?", [str(t)], f"Insgesamt {t} Tausche (und {v} Vergleiche ohne Frühabbruch).", "Spiele den Algorithmus Schritt für Schritt durch.", text=f"Liste: [{liste(xs)}]")
for n in (6, 10):
    short(f"Wie viele Vergleiche braucht die einfache Bubblesort-Variante ohne Frühabbruch bei {n} Elementen?", [str(n * (n - 1) // 2)], f"(n−1) + (n−2) + ... + 1 = n(n−1)/2 = {n * (n - 1) // 2}.")
for xs in (L1, L2):
    for k in (1, 2):
        r = select_schritt(xs, k)
        short(f"Wie sieht die Liste nach {k} Schritt{'en' if k > 1 else ''} von Selectionsort aus?", zahlen(r),
              f"In jedem Schritt wird das kleinste Element des unsortierten Teils nach vorn getauscht: {liste(r)}.", "Suche das Minimum im Rest der Liste.", text=f"Liste: [{liste(xs)}]", exact=True)
for xs in (L1, L2):
    r = insert_schritt(xs, 2)
    short("Wie sieht die Liste aus, wenn Insertionsort die ersten drei Elemente einsortiert hat?", zahlen(r),
          f"Jedes neue Element wird in den schon sortierten linken Teil eingefügt: {liste(r)}.", "Der linke Teil ist immer sortiert.", text=f"Liste: [{liste(xs)}]", exact=True)
mc("Welche Zeitkomplexität haben Bubblesort, Selectionsort und Insertionsort im ungünstigsten Fall?", ["O(n²)", "O(n)", "O(log n)", "O(n log n)"], 0, "Alle drei verwenden zwei ineinander geschachtelte Durchläufe über die Liste.")
mc("Welche Zeitkomplexität haben Mergesort und Quicksort im typischen (mittleren) Fall?", ["O(n log n)", "O(n²)", "O(n)", "O(2ⁿ)"], 0, "Die Liste wird rekursiv halbiert (log n Ebenen), pro Ebene sind etwa n Schritte nötig.")
mc("Welcher Algorithmus gehört zum Prinzip „Teile und herrsche“?", ["Mergesort", "Bubblesort", "lineare Suche", "Selectionsort"], 0, "Mergesort teilt die Liste, sortiert die Hälften rekursiv und mischt sie wieder zusammen.")
order("Bringe die Schritte von Mergesort in die richtige Reihenfolge.", ["Liste in zwei Hälften teilen", "beide Hälften rekursiv sortieren", "die sortierten Hälften zu einer sortierten Liste mischen"], "Die Rekursion endet bei Listen der Länge 1, sie sind automatisch sortiert.")
mc("Wie arbeitet Quicksort?", ["Er wählt ein Pivotelement, teilt in kleinere und größere Elemente und sortiert die Teile rekursiv.", "Er vergleicht nur Nachbarn.", "Er sucht immer das Minimum.", "Er mischt zwei sortierte Listen."], 0, "Pivot steht nach der Teilung an seiner endgültigen Position.")
xs = [7, 2, 9, 4, 6, 1, 8]
kl = [v for v in xs[1:] if v < xs[0]]
gr = [v for v in xs[1:] if v >= xs[0]]
short("Quicksort mit dem ersten Element 7 als Pivot: Welche Elemente (in der Reihenfolge der Liste) landen links vom Pivot?", zahlen(kl), f"Alle Elemente < 7: {liste(kl)}. Rechts: {liste(gr)}.",
      text=f"Liste: [{liste(xs)}]", exact=True)
tf("Bei bereits sortierten Daten ist Insertionsort besonders schnell (etwa linear).", True, "Jedes Element ist schon am richtigen Platz, es genügt ein Vergleich pro Element.")
tf("Selectionsort ist ein stabiles Verfahren, das bei gleichen Schlüsseln immer die Reihenfolge erhält.", False, "Beim Tauschen über weite Strecken kann sich die Reihenfolge gleicher Elemente ändern. Stabil sind z. B. Mergesort und Insertionsort.")
match("Ordne dem Verfahren sein Prinzip zu.", [["Bubblesort", "tauscht benachbarte Elemente, wenn sie falsch herum stehen"], ["Selectionsort", "wählt das kleinste Element und setzt es nach vorn"],
      ["Insertionsort", "fügt jedes Element in den sortierten Teil ein"], ["Mergesort", "teilt, sortiert rekursiv und mischt wieder"]], "Alle vier ergeben am Ende dieselbe sortierte Liste, nur der Aufwand unterscheidet sich.")
mc("Was ist Rekursion?", ["Ein Algorithmus oder eine Funktion ruft sich selbst mit einem einfacheren Problem auf.", "Eine Schleife ohne Bedingung.", "Das Löschen von Variablen.", "Eine Sortierung nach Größe."], 0, "Eine Rekursion braucht einen Abbruchfall und einen Rekursionsschritt.")
cloze("Eine rekursive Funktion braucht einen ___ (Abbruch) und einen ___ mit einem kleineren Problem.", [["Basisfall", "Abbruchfall", "Rekursionsanker", "Anker", "Ende", "Abbruch"], ["Rekursionsschritt", "rekursiven Aufruf", "Rekursionsfall", "Aufruf"]], "Ohne Basisfall würde sich die Funktion endlos selbst aufrufen.")
FAK = "def fak(n):\n    if n <= 1:\n        return 1\n    return n * fak(n - 1)\n"
for n in (4, 5, 6):
    out(f"Was gibt der Code aus?", FAK + f"print(fak({n}))", f"fak({n}) = {' · '.join(str(i) for i in range(n, 0, -1))}.", "Löse von oben nach unten auf.")
FIB = "def fib(n):\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)\n"
for n in (5, 7):
    out("Was gibt der Code aus?", FIB + f"print(fib({n}))", "Fibonacci-Folge: 0, 1, 1, 2, 3, 5, 8, 13, ... Jede Zahl ist die Summe der beiden vorigen.", "Schreibe die Folge auf.")
out("Was gibt der Code aus?", "def summe(n):\n    if n == 0:\n        return 0\n    return n + summe(n - 1)\nprint(summe(4))", "4 + 3 + 2 + 1 + 0 = 10.")
out("Was gibt der Code aus?", "def pot(a, n):\n    if n == 0:\n        return 1\n    return a * pot(a, n - 1)\nprint(pot(2, 5))", "2⁵ = 32.")
out("Was gibt der Code aus?", "def ggt(a, b):\n    if b == 0:\n        return a\n    return ggt(b, a % b)\nprint(ggt(48, 18))", "ggt(48, 18) → ggt(18, 12) → ggt(12, 6) → ggt(6, 0) = 6 (Euklid).")
short("Welche Zahlen gibt dieser Code der Reihe nach aus?", ["3 2 1", "3,2,1", "321", "3, 2, 1"], "Die Ausgabe steht vor dem rekursiven Aufruf: 3, dann 2, dann 1.", text="def f(n):\n    if n == 0:\n        return\n    print(n)\n    f(n - 1)\nf(3)", exact=True)
short("Welche Zahlen gibt dieser Code der Reihe nach aus?", ["1 2 3", "1,2,3", "123", "1, 2, 3"], "Hier steht print nach dem rekursiven Aufruf. Zuerst wird bis n = 0 hinabgestiegen, dann geben die Aufrufe 1, 2, 3 aus.",
      text="def f(n):\n    if n == 0:\n        return\n    f(n - 1)\n    print(n)\nf(3)", exact=True)
short("Wie viele Aufrufe von fib gibt es insgesamt bei fib(4)? (den ersten Aufruf mitgezählt)", ["9"], "fib(4) ruft fib(3) und fib(2) auf, usw. Insgesamt 9 Aufrufe. Das zeigt: Die naive Rekursion berechnet vieles mehrfach.", text=FIB.strip())
mc("Welchen Nachteil hat die naive rekursive Berechnung der Fibonacci-Zahlen?", ["Viele Teilergebnisse werden mehrfach berechnet, der Aufwand wächst exponentiell.", "Sie liefert falsche Werte.", "Sie braucht keinen Speicher.", "Sie funktioniert nur für gerade Zahlen."], 0, "Mit einer Schleife oder Zwischenspeichern (Memoization) wird es linear.")
mc("Was passiert, wenn bei einer rekursiven Funktion der Basisfall fehlt?", ["Es kommt zu einem Stapelüberlauf (RecursionError).", "Die Funktion ist schneller.", "Die Funktion gibt automatisch 0 zurück.", "Python löscht die Funktion."], 0, "Jeder Aufruf belegt Speicher im Aufrufstapel. Ohne Abbruch ist er irgendwann voll.")
mc("Welche Aussage über Rekursion und Iteration stimmt?", ["Jede Rekursion lässt sich durch eine Schleife (mit eigenem Stapel) ersetzen.", "Rekursion ist immer schneller.", "Schleifen können keine Fakultät berechnen.", "Rekursive Funktionen brauchen keine Parameter."], 0, "Rekursive Lösungen sind oft kürzer, iterative oft effizienter.")
mc("Welche Methode beschreibt das Prinzip „Backtracking“?", ["Man probiert eine Möglichkeit, und bei einer Sackgasse geht man einen Schritt zurück und probiert die nächste.", "Man sortiert zuerst alle Daten.", "Man halbiert den Suchbereich.", "Man verschlüsselt die Lösung."], 0, "Typische Anwendungen: Labyrinth, Sudoku, Damenproblem.")
tf("Beim Damenproblem werden n Damen so auf ein n×n-Brett gestellt, dass keine eine andere schlagen kann.", True, "Backtracking probiert Zeile für Zeile eine Spalte aus und geht bei Konflikten zurück.")


def damen(n, k=0, sp=()):
    if k == n:
        return 1
    return sum(damen(n, k + 1, sp + (c,)) for c in range(n) if all(c != s and abs(c - s) != k - r for r, s in enumerate(sp)))


for n in (4, 5, 6):
    short(f"Wie viele Lösungen hat das Damenproblem auf einem {n}×{n}-Brett?", [str(damen(n))], f"Zählt man alle Anordnungen mit Backtracking, erhält man {damen(n)} Lösungen.", "Das ergibt sich durch systematisches Probieren mit Rückschritt.")
mc("Welche Aussage über „Teile und herrsche“ ist richtig?", ["Ein Problem wird in kleinere Teilprobleme zerlegt, die einzeln gelöst und zusammengesetzt werden.", "Das Problem wird immer in genau drei Teile geteilt.", "Es gibt nur eine Lösung.", "Es wird nichts rekursiv gelöst."], 0, "Beispiele: Mergesort, Quicksort, binäre Suche.")
mc("Welche Suche braucht keine Sortierung der Daten?", ["lineare Suche", "binäre Suche", "Interpolationssuche", "Suche nach dem Halbierungsprinzip"], 0, "Die lineare Suche prüft einfach nacheinander jedes Element.")
free("Beschreibe in Worten, wie die binäre Suche den Wert 23 in der sortierten Liste [2, 5, 8, 12, 16, 23, 38, 56, 72, 91] findet. Nenne die jeweils geprüften Elemente.",
     "Mitte der Liste: 16 (Index 4). 23 > 16, also rechte Hälfte [23, 38, 56, 72, 91]. Mitte: 56. 23 < 56, also linke Hälfte [23, 38]. Mitte: 23. Gefunden. Es waren drei Vergleiche nötig.",
     ["Mitte bestimmt", "Hälfte begründet gewählt", "geprüfte Elemente 16, 56, 23", "gefunden nach drei Schritten"])
free("Erkläre den Unterschied zwischen einer iterativen und einer rekursiven Lösung für die Fakultät n! und nenne einen Vor- und Nachteil der Rekursion.",
     "Iterativ: eine Schleife multipliziert 1 · 2 · … · n. Rekursiv: fak(n) = n · fak(n − 1) mit fak(1) = 1. Vorteil der Rekursion: kurz und nah an der Definition. Nachteil: Jeder Aufruf belegt Speicher auf dem Aufrufstapel, zu tiefe Rekursion führt zum Stapelüberlauf.",
     ["beide Verfahren beschrieben", "Basisfall genannt", "Vorteil und Nachteil"])


# ------------------------------------------------------------------ Klasse 11/12: Datenstrukturen und Objektorientierung
TOPICS.append({"id": "datenstrukturen-oop", "name": "Dynamische Datenstrukturen, Graphen und Objektorientierung", "grade": "11/12"})
topic("datenstrukturen-oop")


def stapel_lauf(ops, queue=False):
    s = []
    for o in ops:
        if o[0] == "+":
            s.append(o[1:])
        else:
            s.pop(0 if queue else -1)
    return s


def ops_text(ops):
    return ", ".join(("einfügen " + o[1:]) if o[0] == "+" else "entfernen" for o in ops)


class Knoten:
    def __init__(self, w):
        self.w, self.l, self.r = w, None, None


def bst_ein(k, w):
    if k is None:
        return Knoten(w)
    if w < k.w:
        k.l = bst_ein(k.l, w)
    else:
        k.r = bst_ein(k.r, w)
    return k


def bst_bauen(werte):
    k = None
    for w in werte:
        k = bst_ein(k, w)
    return k


def inorder(k):
    return inorder(k.l) + [k.w] + inorder(k.r) if k else []


def preorder(k):
    return [k.w] + preorder(k.l) + preorder(k.r) if k else []


def postorder(k):
    return postorder(k.l) + postorder(k.r) + [k.w] if k else []


def hoehe(k):
    return 0 if k is None else 1 + max(hoehe(k.l), hoehe(k.r))


def graph_text(kanten):
    return "Kanten: " + ", ".join(f"{a}–{b}" for a, b in kanten)


def nachbarn(kanten):
    g = {}
    for a, b in kanten:
        g.setdefault(a, []).append(b)
        g.setdefault(b, []).append(a)
    return {k: sorted(v) for k, v in sorted(g.items())}


def breitensuche(g, s):
    seen, q, res = {s}, [s], []
    while q:
        v = q.pop(0)
        res.append(v)
        for w in g[v]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return res


def tiefensuche(g, s, seen=None):
    seen = seen if seen is not None else []
    seen.append(s)
    for w in g[s]:
        if w not in seen:
            tiefensuche(g, w, seen)
    return seen


def kuerzester(g, s, z):
    q, vorg = [s], {s: None}
    while q:
        v = q.pop(0)
        for w in g[v]:
            if w not in vorg:
                vorg[w] = v
                q.append(w)
    p, v = [], z
    while v is not None:
        p.append(v)
        v = vorg[v]
    return p[::-1]


mc("Was ist ein Stapel (Stack)?", ["eine Datenstruktur, bei der das zuletzt eingefügte Element zuerst entfernt wird (LIFO)", "eine Datenstruktur, bei der das älteste Element zuerst entfernt wird (FIFO)", "eine sortierte Liste", "ein Baum mit zwei Kindern"], 0,
   "LIFO = Last In, First Out. Beispiel: Tellerstapel.")
mc("Was ist eine Schlange (Queue)?", ["eine Datenstruktur nach dem Prinzip FIFO: das zuerst eingefügte Element wird zuerst entfernt", "eine Datenstruktur nach dem Prinzip LIFO", "ein Baum mit Wurzel", "eine Tabelle mit Schlüsseln"], 0, "FIFO = First In, First Out. Beispiel: Warteschlange an der Kasse oder Druckauftragsliste.")
match("Ordne die Operation der Datenstruktur zu.", [["push / pop", "Stapel"], ["enqueue / dequeue", "Schlange"], ["insert / remove an beliebiger Stelle", "verkettete Liste"]], "Der Stapel arbeitet nur an einem Ende, die Schlange an zwei Enden.")
for ops in [["+A", "+B", "+C", "-"], ["+X", "+Y", "-", "+Z", "-"], ["+1", "+2", "+3", "-", "-", "+4"]]:
    s = stapel_lauf(ops)
    short("Welches Element liegt oben auf dem Stapel (Ergebnis nach allen Operationen)?", [s[-1]], f"Stapelinhalt von unten nach oben: {', '.join(s)}. Oben liegt {s[-1]}.",
          "Entfernt wird immer das zuletzt eingefügte Element.", text="Operationen: " + ops_text(ops), exact=True)
for ops in [["+A", "+B", "+C", "-"], ["+X", "+Y", "-", "+Z", "-"], ["+1", "+2", "+3", "-", "-", "+4"]]:
    s = stapel_lauf(ops, True)
    short("Welches Element steht in der Schlange vorn (wird als Nächstes entfernt)?", [s[0]], f"Schlangeninhalt von vorn nach hinten: {', '.join(s)}. Als Nächstes kommt {s[0]} dran.",
          "Entfernt wird immer das älteste Element.", text="Operationen: " + ops_text(ops), exact=True)
mc("Wofür wird ein Stapel typischerweise verwendet?", ["Rückgängig-Funktion, Aufrufstapel bei Funktionsaufrufen, Klammerprüfung", "Warteschlange beim Drucken", "Sortieren nach Namen", "Speichern von Bildern"], 0, "Der zuletzt geöffnete Zustand wird als Erstes wieder rückgängig gemacht.")
mc("Wofür wird eine Schlange typischerweise verwendet?", ["Druckaufträge, Aufgabenverwaltung im Betriebssystem, Breitensuche", "Rückgängig-Funktion im Editor", "Aufrufstapel bei Rekursion", "Klammerprüfung"], 0, "Aufträge werden in der Reihenfolge ihres Eintreffens abgearbeitet.")
tf("Die Klammerung ((a+b)*c) kann mit einem Stapel auf Korrektheit geprüft werden.", True, "Jede öffnende Klammer kommt auf den Stapel, jede schließende entfernt eine.")
mc("Welche Eigenschaft hat eine einfach verkettete Liste?", ["Jedes Element kennt seinen Nachfolger.", "Jedes Element kennt Vorgänger und Nachfolger.", "Die Elemente liegen immer nebeneinander im Speicher.", "Die Länge ist fest vorgegeben."], 0, "Ein Knoten besteht aus Daten und einem Verweis auf den nächsten Knoten. Das letzte Element zeigt auf „nichts“.")
mc("Was ist ein Vorteil einer verketteten Liste gegenüber einem Array fester Größe?", ["Sie kann dynamisch wachsen, ohne dass Elemente verschoben werden müssen.", "Zugriff über den Index ist schneller.", "Sie braucht weniger Speicher pro Element.", "Sie ist immer sortiert."], 0, "Zum Einfügen genügt es, Verweise umzusetzen. Dafür ist der Zugriff auf das i-te Element langsamer (man muss entlang der Kette laufen).")
mc("Wie viele Elemente muss man bei einer einfach verketteten Liste mit n Elementen im ungünstigsten Fall durchlaufen, um das letzte zu erreichen?", ["n", "1", "log n", "n²"], 0, "Es gibt keinen direkten Zugriff, man folgt allen Verweisen vom Kopf der Liste.")
mc("Was bewirkt es, wenn man bei einer verketteten Liste vergisst, einen Verweis beim Einfügen umzusetzen?", ["Ein Teil der Liste geht verloren (nicht mehr erreichbar).", "Nichts, die Liste bleibt gleich.", "Die Liste wird sortiert.", "Der Rechner startet neu."], 0, "Elemente, auf die kein Verweis mehr zeigt, sind nicht mehr auffindbar.")
mc("Was ist ein binärer Baum?", ["Ein Baum, in dem jeder Knoten höchstens zwei Nachfolger (Kinder) hat.", "Ein Baum, der nur Nullen und Einsen enthält.", "Ein Baum mit genau zwei Knoten.", "Ein Baum ohne Wurzel."], 0, "Jeder Knoten hat ein linkes und ein rechtes Kind (oder keines).")
cloze("Der oberste Knoten eines Baumes heißt ___, Knoten ohne Nachfolger heißen ___.", [["Wurzel"], ["Blätter", "Blatt"]], "Bäume wachsen in der Informatik von oben nach unten.")
mc("Welche Bedingung gilt in einem binären Suchbaum?", ["Links vom Knoten stehen kleinere, rechts größere Werte.", "Links stehen größere, rechts kleinere Werte.", "Alle Werte sind gleich.", "Jeder Knoten hat genau ein Kind."], 0, "Dadurch lässt sich wie bei der binären Suche in jedem Schritt eine Hälfte ausschließen.")
for werte in [[50, 30, 70, 20, 40, 60, 80], [8, 3, 10, 1, 6, 14, 4], [5, 2, 8, 1, 3, 9, 7]]:
    b = bst_bauen(werte)
    short("Wie lautet die Reihenfolge der Knoten bei der In-order-Traversierung (links, Wurzel, rechts)?", zahlen(inorder(b)),
          f"In-order liefert bei einem Suchbaum die Werte aufsteigend sortiert: {liste(inorder(b))}.", "Gehe erst ganz nach links.",
          text=f"Einfügereihenfolge in einen leeren binären Suchbaum: {liste(werte)}", exact=True)
    short("Wie lautet die Reihenfolge bei der Pre-order-Traversierung (Wurzel, links, rechts)?", zahlen(preorder(b)),
          f"Pre-order: {liste(preorder(b))}.", "Erst die Wurzel, dann links, dann rechts.", text=f"Einfügereihenfolge: {liste(werte)}", exact=True)
    short("Wie hoch ist der Baum? (Anzahl der Ebenen, die Wurzel steht auf Ebene 1)", [str(hoehe(b))], f"Der längste Weg von der Wurzel zu einem Blatt führt über {hoehe(b)} Knoten.", text=f"Einfügereihenfolge: {liste(werte)}")
b = bst_bauen([50, 30, 70, 20, 40, 60, 80])
short("Wie lautet die Post-order-Traversierung (links, rechts, Wurzel)?", zahlen(postorder(b)), f"Post-order: {liste(postorder(b))}. Die Wurzel kommt zuletzt.", text="Einfügereihenfolge: 50, 30, 70, 20, 40, 60, 80", exact=True)
mc("Ein binärer Suchbaum entsteht durch das Einfügen der sortierten Folge 1, 2, 3, 4, 5. Was ist das Ergebnis?", ["ein entarteter Baum, der einer Liste gleicht (Höhe 5)", "ein ausgeglichener Baum der Höhe 3", "ein leerer Baum", "ein Baum mit zwei Wurzeln"], 0, "Jedes neue Element ist größer und wird rechts angehängt. Die Suche braucht dann O(n) statt O(log n).")
short("Wie viele Knoten hat ein vollständiger binärer Baum mit 4 Ebenen?", ["15"], "1 + 2 + 4 + 8 = 15 = 2⁴ − 1.")
mc("Was ist ein Graph?", ["eine Menge von Knoten, die durch Kanten verbunden sind", "ein Diagramm mit Balken", "eine Funktion mit Parameter", "eine Art Baum mit Wurzel"], 0, "Beispiele: Straßennetz, soziale Netzwerke, Netzwerkstruktur.")
match("Ordne die Begriffe zu.", [["Knoten", "Punkt, z. B. eine Stadt"], ["Kante", "Verbindung zwischen zwei Knoten"], ["gerichteter Graph", "Kanten haben eine Richtung"], ["Gewicht einer Kante", "zusätzlicher Wert wie Entfernung"]], "Ungerichtete Kanten kann man in beide Richtungen nutzen.")
tf("Ein Baum ist ein Graph ohne Kreise, bei dem alle Knoten verbunden sind.", True, "Bäume sind besondere Graphen.")
K1 = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E"), ("E", "F")]
K2 = [("1", "2"), ("1", "3"), ("2", "4"), ("3", "4"), ("4", "5"), ("3", "6")]
for K, s in [(K1, "A"), (K2, "1")]:
    g = nachbarn(K)
    short(f"Welche Knoten werden bei der Breitensuche ab {s} in welcher Reihenfolge besucht? (Nachbarn in alphabetischer bzw. aufsteigender Reihenfolge)", [" ".join(breitensuche(g, s)), ",".join(breitensuche(g, s)), ", ".join(breitensuche(g, s)), "".join(breitensuche(g, s))],
          f"Breitensuche besucht erst alle Nachbarn, dann deren Nachbarn: {' '.join(breitensuche(g, s))}.", "Benutze eine Schlange.", text=graph_text(K), exact=True)
    short(f"Welche Knoten werden bei der Tiefensuche ab {s} in welcher Reihenfolge besucht? (Nachbarn in alphabetischer bzw. aufsteigender Reihenfolge)", [" ".join(tiefensuche(g, s)), ",".join(tiefensuche(g, s)), ", ".join(tiefensuche(g, s)), "".join(tiefensuche(g, s))],
          f"Tiefensuche folgt einem Weg so weit wie möglich, dann geht sie zurück: {' '.join(tiefensuche(g, s))}.", "Benutze einen Stapel bzw. Rekursion.", text=graph_text(K), exact=True)
g = nachbarn(K1)
p = kuerzester(g, "A", "F")
short("Wie viele Kanten hat der kürzeste Weg von A nach F (ungewichtet)?", [str(len(p) - 1)], f"Ein kürzester Weg ist {' – '.join(p)}. Das sind {len(p) - 1} Kanten.", text=graph_text(K1))
g2 = nachbarn(K2)
p = kuerzester(g2, "1", "6")
short("Wie viele Kanten hat der kürzeste Weg von 1 nach 6 (ungewichtet)?", [str(len(p) - 1)], f"Ein kürzester Weg ist {' – '.join(p)}. Das sind {len(p) - 1} Kanten.", text=graph_text(K2))
short("Ein Graph hat 5 Knoten und ist ein Baum. Wie viele Kanten hat er?", ["4"], "Ein Baum mit n Knoten hat genau n − 1 Kanten.")
mc("Welches Verfahren findet in einem ungewichteten Graphen immer einen Weg mit der kleinsten Kantenzahl?", ["Breitensuche", "Tiefensuche", "Bubblesort", "binäre Suche"], 0, "Die Breitensuche besucht die Knoten ebenenweise, der erste gefundene Weg ist der kürzeste.")
mc("Welches Verfahren eignet sich zum Finden eines kürzesten Weges in einem Graphen mit Entfernungen als Kantengewichten?", ["Dijkstra-Algorithmus", "Bubblesort", "Caesar-Verschlüsselung", "Huffman-Codierung"], 0, "Der Algorithmus von Dijkstra wird auch in Navigationssystemen verwendet.")
mc("Wie lässt sich ein Graph mit n Knoten in einer Tabelle darstellen?", ["als Adjazenzmatrix mit n × n Einträgen", "als Liste mit einem Eintrag", "als Zahl", "gar nicht"], 0, "Eintrag (i, j) = 1 heißt: Es gibt eine Kante von i nach j.")
AM = [[0, 1, 1], [1, 0, 0], [1, 0, 0]]
short("Eine Adjazenzmatrix lautet: Zeile A: 0 1 1, Zeile B: 1 0 0, Zeile C: 1 0 0. Wie viele Kanten hat der (ungerichtete) Graph?", ["2"], "Es gibt die Kanten A–B und A–C. Jede Kante steht zweimal in der Matrix (symmetrisch).")
mc("Welche Begriffe gehören zur Objektorientierung?", ["Klasse, Objekt, Attribut, Methode, Vererbung", "Stapel, Schlange, Baum", "Bit, Byte, Wort", "Compiler, Linker, Loader"], 0, "Eine Klasse ist der Bauplan, ein Objekt eine konkrete Ausprägung.")
mc("Was bedeutet Vererbung in der Objektorientierung?", ["Eine Unterklasse übernimmt Attribute und Methoden der Oberklasse und kann sie erweitern oder überschreiben.", "Ein Objekt wird kopiert.", "Daten werden verschlüsselt.", "Eine Klasse wird gelöscht."], 0, "Beispiel: Hund und Katze erben von Tier.")
mc("Welche Beziehung beschreibt „Ein Auto ist ein Fahrzeug“ im Klassendiagramm?", ["Vererbung (Auto ist Unterklasse von Fahrzeug)", "Aggregation (Auto enthält Fahrzeug)", "Assoziation ohne Bedeutung", "Instanziierung"], 0, "„ist ein“ deutet auf Vererbung, „hat ein“ auf Aggregation bzw. Komposition.")
mc("Welche Beziehung beschreibt „Ein Auto hat vier Räder“?", ["Aggregation bzw. Komposition (Teil-Ganzes)", "Vererbung", "Polymorphie", "Rekursion"], 0, "Das Auto besteht aus Rädern, aber ein Rad ist kein Auto.")
mc("Was bedeutet Polymorphie?", ["Derselbe Methodenaufruf führt je nach Objektklasse zu einem unterschiedlichen Verhalten.", "Eine Klasse hat mehrere Attribute.", "Ein Programm läuft auf mehreren Rechnern.", "Ein Objekt wird mehrfach gelöscht."], 0, "Beispiel: tier.laut() liefert bei einem Hund „Wau“ und bei einer Katze „Miau“.")
mc("Was bedeutet dynamische Bindung?", ["Welche Methode aufgerufen wird, entscheidet sich erst zur Laufzeit anhand des tatsächlichen Objekts.", "Eine Methode wird beim Kompilieren festgelegt.", "Ein Objekt wird dynamisch gelöscht.", "Eine Variable ändert ihren Namen."], 0, "Sie ermöglicht Polymorphie.")
cloze("Der Bauplan heißt ___, das konkrete Exemplar heißt ___. Die Eigenschaften nennt man ___, das Verhalten ___.",
      [["Klasse"], ["Objekt", "Instanz"], ["Attribute", "Attribut"], ["Methoden", "Methode"]], "Ein Objekt besitzt konkrete Attributwerte.")
TIER = ("class Tier:\n    def laut(self):\n        return \"Geräusch\"\n    def sprich(self):\n        return self.laut()\n"
        "class Hund(Tier):\n    def laut(self):\n        return \"Wau\"\nclass Katze(Tier):\n    def laut(self):\n        return \"Miau\"\n")
out("Was gibt der Code aus?", TIER + "print(Hund().sprich())", "sprich() ist von Tier geerbt, ruft aber laut() des tatsächlichen Objekts (Hund) auf: Polymorphie.", "Welche laut()-Methode wird gewählt?")
out("Was gibt der Code aus?", TIER + "print(Katze().sprich())", "Die Katze überschreibt laut() mit „Miau“.")
out("Was gibt der Code aus?", TIER + "print(Tier().sprich())", "Das allgemeine Tier verwendet die Methode der Oberklasse.")
out("Was gibt der Code aus?", TIER + "t = [Hund(), Katze()]\nprint(len(t))", "Die Liste enthält zwei Objekte; len() zählt sie.")
KONTO = "class Konto:\n    def __init__(self, stand):\n        self.stand = stand\n    def einzahlen(self, b):\n        self.stand += b\n    def abheben(self, b):\n        if b <= self.stand:\n            self.stand -= b\n"
out("Was gibt der Code aus?", KONTO + "k = Konto(100)\nk.einzahlen(50)\nk.abheben(30)\nprint(k.stand)", "100 + 50 − 30 = 120.")
out("Was gibt der Code aus?", KONTO + "k = Konto(100)\nk.abheben(150)\nprint(k.stand)", "150 ist mehr als der Kontostand, die Bedingung ist falsch, der Stand bleibt 100.")
out("Was gibt der Code aus?", KONTO + "a = Konto(10)\nb = a\nb.einzahlen(5)\nprint(a.stand)", "a und b verweisen auf dasselbe Objekt. Die Einzahlung über b ändert also auch a: 15.", "Wurde ein neues Objekt erzeugt?")
tf("Kapselung bedeutet, dass die Attribute eines Objekts durch Methoden geschützt und nicht direkt von außen verändert werden sollten.", True, "So bleibt der Zustand des Objekts konsistent, zum Beispiel darf ein Kontostand nicht beliebig gesetzt werden.")
mc("Welche Aufgabe hat ein Konstruktor?", ["Er initialisiert ein neues Objekt (setzt Anfangswerte der Attribute).", "Er löscht ein Objekt.", "Er sortiert Attribute.", "Er übersetzt den Quelltext."], 0, "In Python heißt er __init__.")
mc("Wie lautet in Python der Name der Konstruktor-Methode?", ["__init__", "__new_object__", "create", "constructor"], 0, "Sie wird beim Erzeugen eines Objekts automatisch aufgerufen.")
free("Entwirf ein Klassendiagramm (in Worten oder als Skizze) für Fahrzeug, Auto und Fahrrad mit jeweils zwei Attributen und einer Methode. Beschreibe die Vererbungsbeziehung.",
     "Oberklasse Fahrzeug: Attribute hersteller, geschwindigkeit; Methode beschleunigen(). Unterklassen Auto (Attribut tankinhalt, Methode tanken()) und Fahrrad (Attribut gaenge, Methode klingeln()). Vererbung: Auto und Fahrrad erben von Fahrzeug (Pfeil mit leerer Spitze zur Oberklasse).",
     ["Oberklasse mit Attributen und Methode", "mindestens zwei Unterklassen", "Vererbungspfeil in Richtung der Oberklasse", "sinnvolle zusätzliche Attribute oder Methoden"])
free("Erkläre den Unterschied zwischen einem Stapel und einer Schlange und nenne je ein Anwendungsbeispiel.",
     "Stapel: LIFO, das zuletzt eingefügte Element wird zuerst entfernt (z. B. Rückgängig-Funktion oder Aufrufstapel). Schlange: FIFO, das älteste Element wird zuerst bearbeitet (z. B. Druckerwarteschlange).",
     ["LIFO bzw. FIFO erklärt", "Beispiel für Stapel", "Beispiel für Schlange"])


# ------------------------------------------------------------------ Klasse 11/12: Netzwerke, Schichtenmodell und Kryptografie
TOPICS.append({"id": "netze-krypto-sek2", "name": "Schichtenmodell, Routing und moderne Verschlüsselung", "grade": "11/12"})
topic("netze-krypto-sek2")
import ipaddress


def vigenere(text, schluessel, richtung=1):
    r, j = "", 0
    for ch in text.upper():
        if ch.isalpha():
            k = ord(schluessel[j % len(schluessel)].upper()) - 65
            r += chr((ord(ch) - 65 + richtung * k) % 26 + 65)
            j += 1
        else:
            r += ch
    return r


def rle(s):
    r, i = "", 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        r += f"{j - i}{s[i]}"
        i = j
    return r


mc("Wozu dient ein Schichtenmodell wie das TCP/IP-Modell?", ["Es teilt die Kommunikation in Schichten mit klar getrennten Aufgaben ein.", "Es beschreibt die Farben eines Netzwerkkabels.", "Es berechnet die Preise für Internetanschlüsse.", "Es ist eine Programmiersprache."], 0,
   "Jede Schicht nutzt die Dienste der darunterliegenden und bietet der darüberliegenden Schicht einen Dienst an.")
order("Ordne die Schichten des TCP/IP-Modells von oben (nahe am Benutzer) nach unten.", ["Anwendungsschicht (z. B. HTTP)", "Transportschicht (TCP/UDP)", "Internetschicht (IP)", "Netzzugangsschicht (z. B. WLAN, Ethernet)"],
      "Beim Senden läuft die Nachricht von oben nach unten, beim Empfangen wieder nach oben.")
match("Ordne dem Protokoll die passende Schicht zu.", [["HTTP", "Anwendungsschicht"], ["TCP", "Transportschicht"], ["IP", "Internetschicht"], ["Ethernet", "Netzzugangsschicht"]], "Jedes Protokoll gehört zu genau einer Schicht des Modells.")
mc("Welche Aufgabe hat die Transportschicht (TCP)?", ["zuverlässige Übertragung zwischen Anwendungen, mit Zerlegung in Segmente und Bestätigungen", "Umwandlung von Domainnamen in IP-Adressen", "Darstellung von Webseiten", "Übertragung der elektrischen Signale"], 0, "TCP sorgt dafür, dass Daten vollständig und in der richtigen Reihenfolge ankommen.")
mc("Worin unterscheiden sich TCP und UDP hauptsächlich?", ["TCP ist verbindungsorientiert und zuverlässig, UDP verzichtet darauf und ist schneller.", "UDP ist immer sicherer.", "TCP wird nur im WLAN genutzt.", "UDP braucht keine IP-Adresse."], 0, "UDP eignet sich für Streaming und Spiele, bei denen ein verlorenes Paket weniger schlimm ist als eine Verzögerung.")
mc("Welche Aufgabe hat die Internetschicht (IP)?", ["Adressierung und Weiterleitung (Routing) von Paketen durch das Netz", "Verschlüsselung von E-Mails", "Darstellung von Bildern", "Speichern von Webseiten"], 0, "IP-Pakete werden von Router zu Router weitergereicht.")
cloze("Beim Client-Server-Modell sendet der ___ eine Anfrage und der ___ liefert die Antwort.", [["Client"], ["Server"]], "Beispiel: Der Browser (Client) fragt eine Webseite beim Webserver an.")
mc("Welche Aussage über das Client-Server-Modell stimmt?", ["Ein Server kann viele Clients gleichzeitig bedienen.", "Ein Client darf nur einen Server haben.", "Der Server startet immer die Anfragen.", "Clients sind immer Smartphones."], 0, "Der Server bietet einen Dienst an und wartet auf Anfragen.")
tf("Eine IPv4-Adresse besteht aus 32 Bit, die meist in vier Dezimalzahlen zwischen 0 und 255 geschrieben werden.", True, "Beispiel: 192.168.0.1 sind vier Bytes.")
short("Wie viele Bit hat eine IPv6-Adresse?", ["128"], "IPv6 hat 128 Bit und damit viel mehr Adressen als IPv4.")
short("Wie viele verschiedene IPv4-Adressen gibt es insgesamt (2 hoch wie viel)?", ["32"], "Mit 32 Bit gibt es 2³² ≈ 4,3 Milliarden Adressen, das reicht nicht für alle Geräte. Deshalb gibt es IPv6.")
for cidr in ["192.168.10.37/24", "10.1.2.200/26", "172.16.5.77/28"]:
    n = ipaddress.ip_interface(cidr).network
    short(f"Wie lautet die Netzadresse des Netzes, in dem die Adresse {cidr} liegt?", [str(n.network_address)], f"Die Adresse wird mit der Netzmaske {n.netmask} bitweise UND verknüpft: {n.network_address}.", "Die Hostbits werden auf 0 gesetzt.", exact=True)
    short(f"Wie viele Hosts (Geräte) kann das Netz von {cidr} höchstens adressieren? (ohne Netz- und Broadcast-Adresse)", [str(n.num_addresses - 2)], f"2^{32 - n.prefixlen} − 2 = {n.num_addresses - 2}.", "Anzahl der Hostbits bestimmen.")
mc("Was bedeutet /24 in der Schreibweise 192.168.1.0/24?", ["Die ersten 24 Bit bilden den Netzanteil.", "Das Netz hat 24 Geräte.", "Die Adresse ist 24 Stunden gültig.", "Die Adresse hat 24 Stellen."], 0, "/24 entspricht der Netzmaske 255.255.255.0.")
short("Welche Netzmaske (Dezimalschreibweise) gehört zu /24?", ["255.255.255.0"], "24 Einsen = drei volle Bytes: 255.255.255.0.", exact=True)
short("Welche Netzmaske (Dezimalschreibweise) gehört zu /26?", ["255.255.255.192"], "26 Einsen: 24 + 2 Bit im letzten Byte (11000000 = 192).", exact=True)
tf("Die Adresse 192.168.1.5 ist eine private Adresse und wird im Internet nicht geroutet.", True, "Private Bereiche: 10.x.x.x, 172.16–31.x.x, 192.168.x.x. Zu Hause arbeitet der Router mit NAT.")
mc("Welche Aufgabe hat das Domain Name System (DNS)?", ["Es übersetzt Domainnamen in IP-Adressen.", "Es verschlüsselt Webseiten.", "Es speichert E-Mails.", "Es vergibt Passwörter."], 0, "So muss man sich statt 93.184.216.34 nur einen Namen merken.")
order("Ordne die Schritte beim Aufruf einer Webseite.", ["Eingabe der Adresse im Browser", "Anfrage an den DNS-Server, IP-Adresse erhalten", "Verbindung zum Webserver aufbauen", "HTTP-Anfrage senden", "Antwort mit der Webseite anzeigen"], "Der DNS-Eintrag wird oft zwischengespeichert (Cache).")
mc("Was macht ein Router?", ["Er leitet Datenpakete anhand der Zieladresse in das richtige Netz weiter.", "Er speichert Webseiten.", "Er verschlüsselt Passwörter.", "Er zeigt Webseiten an."], 0, "Er hat eine Routingtabelle, die zu Zielnetzen den nächsten Router angibt.")
mc("Was steht in einer Routingtabelle?", ["Zielnetze und der jeweils nächste Router (Gateway)", "alle Passwörter", "die Namen aller Nutzer", "die Seiten, die oft besucht werden"], 0, "Der Router sucht den passenden Eintrag und schickt das Paket weiter (Hop).")
tf("Datenpakete einer Nachricht können im Internet unterschiedliche Wege nehmen und kommen am Ziel wieder zusammengesetzt an.", True, "Das Internet nutzt Paketvermittlung. TCP sortiert die Pakete beim Empfänger.")
short("Welches Programm zeigt die Router auf dem Weg zu einem Ziel an (Name des Befehls, Linux: ...route)?", ["traceroute", "tracert"], "traceroute (Windows: tracert) listet die Zwischenstationen und ihre Antwortzeiten.")
cloze("Eine Nachricht, die sicher übertragen werden soll, sollte ___ (Inhalt geheim), ___ (nicht verändert) und ___ (Absender geprüft) sein.", [["vertraulich", "geheim"], ["integer", "unverändert"], ["authentisch", "authentifiziert"]], "Diese drei Schutzziele nennt man Vertraulichkeit, Integrität und Authentizität.")
match("Ordne die Schutzziele zu.", [["Vertraulichkeit", "Nur berechtigte Personen können Daten lesen."], ["Integrität", "Daten können nicht unbemerkt verändert werden."], ["Authentizität", "Der Absender ist wirklich der, für den er sich ausgibt."], ["Verfügbarkeit", "Das System ist bei Bedarf nutzbar."]], "Diese Ziele sind Grundlage der IT-Sicherheit.")
mc("Was kennzeichnet ein symmetrisches Verschlüsselungsverfahren?", ["Sender und Empfänger benutzen denselben geheimen Schlüssel.", "Jeder hat zwei verschiedene Schlüssel.", "Es braucht keinen Schlüssel.", "Es funktioniert nur bei Bildern."], 0, "Beispiele: Caesar, Vigenère, AES. Problem: Der Schlüssel muss sicher übergeben werden.")
mc("Was kennzeichnet ein asymmetrisches Verfahren?", ["Es gibt ein Schlüsselpaar aus öffentlichem und privatem Schlüssel.", "Es nutzt nur einen Schlüssel.", "Es braucht keinen Empfänger.", "Es ist immer unsicherer."], 0, "Beispiel: RSA. Mit dem öffentlichen Schlüssel kann jeder verschlüsseln, entschlüsseln kann nur der Besitzer des privaten Schlüssels.")
mc("Mia möchte Ben eine verschlüsselte Nachricht mit einem asymmetrischen Verfahren schicken. Womit verschlüsselt sie?", ["mit Bens öffentlichem Schlüssel", "mit Bens privatem Schlüssel", "mit ihrem privaten Schlüssel", "gar nicht, sie signiert nur"], 0, "Nur Ben kann mit seinem privaten Schlüssel entschlüsseln.")
mc("Wozu nutzt man eine digitale Signatur?", ["um die Echtheit des Absenders und die Unverändertheit zu prüfen", "um Dateien zu verkleinern", "um Webseiten schneller zu laden", "um Passwörter zu speichern"], 0, "Der Absender signiert mit seinem privaten Schlüssel, jeder kann mit dem öffentlichen Schlüssel die Signatur prüfen.")
mc("Warum nutzt man in der Praxis meist ein Hybridverfahren (z. B. bei HTTPS)?", ["Asymmetrische Verfahren sind langsam und werden nur für den Schlüsselaustausch genutzt, die Daten werden symmetrisch verschlüsselt.", "Symmetrische Verfahren sind unsicher.", "Asymmetrische Verfahren verschlüsseln nur Bilder.", "Weil es nur einen Schlüssel gibt."], 0, "So verbindet man Geschwindigkeit und sicheren Schlüsselaustausch.")
for kl, key in [("INFORMATIK", "ABI"), ("LERNEN", "KEY"), ("ZUGANG", "MIA")]:
    c = vigenere(kl, key)
    short(f"Verschlüssele das Wort {kl} mit dem Vigenère-Verfahren und dem Schlüsselwort {key}.", [c, c.lower()], f"Jeder Buchstabe wird um die Position des passenden Schlüsselbuchstabens verschoben (A = 0, B = 1, ...). Ergebnis: {c}.", "Das Schlüsselwort wird wiederholt.")
mc("Warum ist das Vigenère-Verfahren sicherer als die Caesar-Verschlüsselung?", ["Derselbe Klartextbuchstabe wird je nach Position unterschiedlich verschlüsselt, das verwischt Häufigkeiten.", "Es benötigt keinen Schlüssel.", "Es ist asymmetrisch.", "Es ändert die Wortlänge."], 0, "Die Häufigkeitsanalyse ist erschwert, aber bei kurzem Schlüssel und langem Text weiterhin möglich.")
mc("Wie funktioniert die Häufigkeitsanalyse bei einer Caesar-Verschlüsselung?", ["Der häufigste Buchstabe im Geheimtext entspricht vermutlich dem E (im Deutschen).", "Man probiert zufällige Wörter.", "Man misst die Länge der Datei.", "Man sucht nur nach Zahlen."], 0, "Im Deutschen ist E der häufigste Buchstabe. Aus dem Abstand lässt sich die Verschiebung ableiten.")
tf("Ein One-Time-Pad ist bei zufälligem Schlüssel von der Länge der Nachricht, der nur einmal benutzt wird, beweisbar sicher.", True, "Praktisches Problem: Der lange Schlüssel muss sicher ausgetauscht werden.")
short("Berechne 1010 XOR 0110 (bitweise).", ["1100"], "Gleiche Bits ergeben 0, verschiedene 1: 1010 ⊕ 0110 = 1100.", "XOR ist 1, wenn die Bits verschieden sind.", exact=True)
short("Ein Klartext-Bitmuster 1101 wird mit dem Schlüssel 0110 per XOR verschlüsselt. Wie lautet der Geheimtext?", ["1011"], "1101 ⊕ 0110 = 1011. Mit demselben Schlüssel erhält man den Klartext zurück.", exact=True)
p, q, e = 5, 11, 3
n, phi = p * q, (p - 1) * (q - 1)
d = pow(e, -1, phi)
mtext = f"RSA-Beispiel: p = 5, q = 11 → n = 55, φ(n) = 40; öffentlicher Schlüssel (e, n) = (3, 55), privater Schlüssel d = {d}"
short("Wie groß ist φ(n) = (p − 1)(q − 1) bei p = 5 und q = 11?", ["40"], "(5 − 1) · (11 − 1) = 4 · 10 = 40.")
short("Prüfe: Welche Zahl d erfüllt e · d ≡ 1 (mod 40) mit e = 3 und 1 < d < 40?", [str(d)], f"3 · {d} = {3 * d} = 2 · 40 + 1, also {3 * d} mod 40 = 1.", "Probiere Vielfache von 40 plus 1, die durch 3 teilbar sind.")
for m in (7, 2, 9):
    c = pow(m, e, n)
    short(f"Verschlüssele die Zahl m = {m} mit dem öffentlichen Schlüssel (e, n) = (3, 55): c = m^e mod n.", [str(c)], f"{m}³ = {m ** 3}; {m ** 3} mod 55 = {c}.", text=mtext)
for m in (7, 12):
    c = pow(m, e, n)
    short(f"Entschlüssele c = {c} mit d = {d} und n = 55: m = c^d mod n.", [str(m)], f"{c}^{d} mod 55 = {m}. (Mit Rechnen nach Teilschritten.)", "Rechne modulo, um die Zahlen klein zu halten.", text=mtext)
tf("Die Sicherheit von RSA beruht darauf, dass sich große Zahlen nur schwer in ihre Primfaktoren zerlegen lassen.", True, "Wer n = p · q faktorisieren kann, kann den privaten Schlüssel berechnen. Bei sehr großen Primzahlen ist das praktisch unmöglich.")
pdh, gdh, a, b = 23, 5, 6, 15
A, B = pow(gdh, a, pdh), pow(gdh, b, pdh)
short("Diffie-Hellman mit p = 23, g = 5: Mia wählt a = 6. Welche Zahl A = g^a mod p sendet sie an Ben?", [str(A)], f"5⁶ = 15625; 15625 mod 23 = {A}.", "Rechne modulo 23.")
short("Diffie-Hellman mit p = 23, g = 5: Ben wählt b = 15 und sendet B = 19. Mia kennt a = 6. Welchen gemeinsamen Schlüssel K = B^a mod p berechnet sie?", [str(pow(B, a, pdh))], f"19⁶ mod 23 = {pow(B, a, pdh)}. Ben erhält denselben Wert mit A^b mod 23.", "Rechne modulo 23.")
mc("Welches Problem löst der Diffie-Hellman-Schlüsselaustausch?", ["Zwei Personen vereinbaren über einen offenen Kanal einen gemeinsamen geheimen Schlüssel.", "Er verschlüsselt Dateien auf der Festplatte.", "Er komprimiert Daten.", "Er prüft Viren."], 0, "Ein Lauscher kennt zwar p, g, A und B, kann den gemeinsamen Schlüssel aber nicht leicht berechnen.")
mc("Was ist ein Man-in-the-Middle-Angriff?", ["Ein Angreifer schaltet sich unbemerkt zwischen zwei Kommunikationspartner und liest oder verändert Nachrichten.", "Ein Angriff durch Ausprobieren aller Passwörter.", "Ein Virus auf einem USB-Stick.", "Das Abhören des Telefons durch den Partner."], 0, "Schutz: Zertifikate und digitale Signaturen, die die Echtheit des Gegenübers sicherstellen.")
mc("Was ist ein Brute-Force-Angriff?", ["systematisches Ausprobieren aller möglichen Schlüssel oder Passwörter", "Abhören des Netzwerks", "Täuschen eines Nutzers per E-Mail", "Überlasten eines Servers"], 0, "Gegenmaßnahmen: lange Schlüssel/Passwörter, Begrenzung der Fehlversuche.")
short("Ein Passwort besteht aus 4 Ziffern. Wie viele Möglichkeiten müsste ein Brute-Force-Angriff höchstens durchprobieren?", ["10000"], "10 Möglichkeiten je Stelle: 10⁴ = 10 000.")
mc("Um wie viel erhöht sich der Aufwand eines Brute-Force-Angriffs, wenn der Schlüssel ein Bit länger wird?", ["Er verdoppelt sich.", "Er steigt um 1.", "Er bleibt gleich.", "Er halbiert sich."], 0, "Mit n Bit gibt es 2ⁿ Schlüssel.")
mc("Welche Eigenschaft hat eine kryptografische Hashfunktion?", ["Aus dem Hashwert lässt sich die Eingabe praktisch nicht zurückberechnen, und kleine Änderungen der Eingabe ändern den Hash stark.", "Man kann den Hash jederzeit entschlüsseln.", "Der Hash ist immer so lang wie die Eingabe.", "Der Hash ist immer 0."], 0, "Hashes werden für Passwortspeicherung und Integritätsprüfung genutzt.")
mc("Warum speichern Webdienste Passwörter nur als Hashwert (mit Salt)?", ["Damit bei einem Datenleck nicht direkt die Passwörter lesbar sind.", "Damit Passwörter kürzer werden.", "Damit man Passwörter zurücksenden kann.", "Damit Nutzer Passwörter vergessen."], 0, "Beim Login wird das eingegebene Passwort gehasht und mit dem gespeicherten Hash verglichen. Ein Salt verhindert Tabellenangriffe.")
for s in ["AAABBBCCD", "WWWWBBW", "XYZ"]:
    short(f"Komprimiere „{s}“ mit der Lauflängencodierung (Anzahl, dann Zeichen).", [rle(s)], f"Gleiche Zeichen in Folge werden gezählt: {rle(s)}.", exact=True)
mc("Welche Kompression ist verlustfrei?", ["ZIP", "JPEG bei niedriger Qualität", "MP3", "starke Videokompression (z. B. 20 Mbit auf 1 Mbit)"], 0, "Bei verlustfreier Kompression lässt sich die Originaldatei exakt wiederherstellen.")
mc("Welche Aussage über verlustbehaftete Kompression ist richtig?", ["Sie entfernt Informationen, die für Menschen kaum wahrnehmbar sind, und erreicht dadurch höhere Kompression.", "Sie ist immer verlustfrei.", "Sie wird nur bei Texten angewendet.", "Sie vergrößert die Dateien."], 0, "Beispiele: JPEG (Bilder), MP3 (Musik).")
free("Erkläre, wie man mit einem asymmetrischen Verfahren (z. B. RSA) eine Nachricht digital signiert und wie der Empfänger die Signatur prüft. Warum beweist das den Absender?",
     "Der Absender bildet einen Hashwert der Nachricht und verschlüsselt ihn mit seinem privaten Schlüssel (Signatur). Der Empfänger entschlüsselt die Signatur mit dem öffentlichen Schlüssel des Absenders und vergleicht mit dem selbst berechneten Hash. Stimmen sie überein, stammt die Nachricht vom Besitzer des privaten Schlüssels und wurde nicht verändert.",
     ["Hash der Nachricht", "Signatur mit privatem Schlüssel", "Prüfung mit öffentlichem Schlüssel", "Aussage zu Echtheit und Unverändertheit"])
free("Beschreibe den Weg einer Webseite vom Eintippen der Adresse bis zur Anzeige im Browser. Nenne mindestens DNS, TCP/IP und HTTP.",
     "Der Browser fragt per DNS die IP-Adresse zum Domainnamen ab. Danach baut er mit TCP eine Verbindung zum Server auf. Er sendet eine HTTP-Anfrage. Die Pakete wandern über Router (IP) zum Server, dieser antwortet mit HTML-Daten, die der Browser darstellt.",
     ["DNS-Anfrage", "TCP-Verbindung", "HTTP-Anfrage und Antwort", "Rolle der Router/IP"])


# ------------------------------------------------------------------ Klasse 11/12: Wissensbasierte Systeme und maschinelles Lernen
TOPICS.append({"id": "wissen-ki", "name": "Wissensbasierte Systeme und maschinelles Lernen", "grade": "11/12"})
topic("wissen-ki")

ELTERN = [("anna", "ben"), ("anna", "carla"), ("ben", "dora"), ("ben", "emil"), ("carla", "fritz"), ("gero", "ben"), ("gero", "carla")]
MAENNL = {"ben", "emil", "fritz", "gero"}
FAKTEN = "eltern(A, B): A ist Elternteil von B.\n" + "\n".join(f"eltern({a}, {b})." for a, b in ELTERN) + "\nmaennlich(ben). maennlich(emil). maennlich(fritz). maennlich(gero)."
REGELN = "grosseltern(X, Z) :- eltern(X, Y), eltern(Y, Z).\ngeschwister(X, Y) :- eltern(P, X), eltern(P, Y), X \\= Y.\nvorfahr(X, Y) :- eltern(X, Y).\nvorfahr(X, Y) :- eltern(X, Z), vorfahr(Z, Y)."
WB = FAKTEN + "\n" + REGELN
gross = sorted({(x, z) for x, y in ELTERN for y2, z in ELTERN if y == y2})
gesch = sorted({(x, y) for p, x in ELTERN for p2, y in ELTERN if p == p2 and x != y})


def vorfahren():
    v = set(ELTERN)
    while True:
        n = v | {(x, z) for x, y in v for y2, z in v if y == y2}
        if n == v:
            return v
        v = n


VF = vorfahren()
mc("Aus welchen drei Teilen besteht ein wissensbasiertes System?", ["Wissensbasis (Fakten und Regeln), Inferenzmaschine und Benutzerschnittstelle", "Prozessor, Arbeitsspeicher und Festplatte", "Eingabe, Verarbeitung, Ausgabe", "Compiler, Linker und Debugger"], 0,
   "Die Inferenzmaschine leitet aus Fakten und Regeln neue Aussagen ab.")
mc("Was ist ein Faktum in einer Wissensbasis?", ["eine als wahr angenommene Aussage, z. B. eltern(anna, ben)", "eine Regel mit Bedingung", "eine Anfrage", "ein Kommentar"], 0, "Fakten sind das gesicherte Grundwissen.")
mc("Was ist eine Regel in einer Wissensbasis?", ["eine Aussage der Form „wenn Bedingungen, dann Folgerung“", "eine Liste aller Fakten", "eine Anfrage an den Nutzer", "ein Programmfehler"], 0, "Beispiel: grosseltern(X, Z) :- eltern(X, Y), eltern(Y, Z).")
mc("Was ist eine Anfrage (Abfrage)?", ["eine Frage an das System, ob eine Aussage gilt oder welche Werte sie wahr machen", "ein neues Faktum", "eine Datei", "eine Fehlermeldung"], 0, "Beispiel: ?- grosseltern(anna, Wer).")
match("Ordne die Begriffe zu.", [["Faktum", "eltern(anna, ben)."], ["Regel", "grosseltern(X, Z) :- eltern(X, Y), eltern(Y, Z)."], ["Anfrage", "?- eltern(anna, Wer)."], ["Variable", "Platzhalter wie X oder Wer, beginnt mit Großbuchstaben"]], "Dies ist die Schreibweise der Logikprogrammiersprache Prolog.")
mc("Wofür steht das Zeichen :- in einer Prolog-Regel?", ["„wenn“ (die rechte Seite ist die Bedingung)", "„und nicht“", "Zuweisung", "Kommentar"], 0, "Kopf :- Rumpf liest man als „Kopf gilt, wenn Rumpf gilt“.")
mc("Was bedeutet das Komma zwischen zwei Bedingungen im Regelrumpf?", ["und (beide müssen gelten)", "oder", "nicht", "ein Zeilenumbruch"], 0, "Das Komma ist die Konjunktion, ein Semikolon die Disjunktion.")
for q, wer in [("eltern(anna, Wer)", ["ben", "carla"]), ("eltern(Wer, ben)", ["anna", "gero"]), ("eltern(ben, Wer)", ["dora", "emil"])]:
    short(f"Welche Antworten liefert die Anfrage ?- {q}. (Namen mit Komma getrennt, alphabetisch)", [", ".join(wer), ",".join(wer), " ".join(wer), f"{wer[0]} und {wer[1]}"],
          "Passende Fakten: " + ", ".join(f"eltern({x}, {y})" for x, y in ELTERN if (x == q[7:].split(",")[0] if q.endswith("Wer)") else y == q.split(", ")[1][:-1])) + f". Antworten: {', '.join(wer)}.",
          "Setze für Wer alle Namen ein, für die ein Faktum existiert.", text=FAKTEN, exact=True)
for x in ["anna", "gero"]:
    zs = sorted(z for a, z in gross if a == x)
    short(f"Welche Enkelkinder hat {x} laut Regel grosseltern(X, Z)? (alphabetisch, mit Komma)", [", ".join(zs), ",".join(zs), " ".join(zs)],
          f"Kinder von {x}: " + ", ".join(sorted(y for a, y in ELTERN if a == x)) + f". Deren Kinder: {', '.join(zs)}.", "Gehe zwei Generationen nach unten.", text=WB, exact=True)
short("Wie viele Lösungen hat die Anfrage ?- grosseltern(X, Z). insgesamt?", [str(len(gross))], "Alle (X, Z)-Paare: " + ", ".join(f"{a}→{b}" for a, b in gross) + ".", text=WB)
for a, b in [("ben", "carla"), ("dora", "emil"), ("ben", "ben")]:
    ok = (a, b) in gesch
    tf(f"Liefert die Anfrage ?- geschwister({a}, {b}). „true“?", ok,
       ("Beide haben dieselben Eltern (z. B. " + next(p for p, x in ELTERN if x == a and (p, b) in ELTERN) + ")." if ok else ("Sie haben keinen gemeinsamen Elternteil." if a != b else "Die Bedingung X \\= Y schließt dieselbe Person aus.")),
       "Suche ein gemeinsames Elternteil P.", text=WB)
for a, b in [("anna", "dora"), ("gero", "fritz"), ("dora", "anna"), ("ben", "fritz")]:
    tf(f"Liefert die Anfrage ?- vorfahr({a}, {b}). „true“?", (a, b) in VF,
       ("Es gibt eine Kette von eltern-Fakten von " + a + " zu " + b + "." if (a, b) in VF else "Es gibt keine Kette von eltern-Fakten von " + a + " zu " + b + "."), "Folge den eltern-Fakten Schritt für Schritt (rekursive Regel).", text=WB)
short("Wie viele Nachkommen hat anna insgesamt (Kinder, Enkel, ...) in dieser Wissensbasis?", [str(len({b for a, b in VF if a == 'anna'}))], "Nachkommen: " + ", ".join(sorted(b for a, b in VF if a == "anna")) + ".", text=WB)
mc("Warum ist die Regel vorfahr(X, Y) :- eltern(X, Z), vorfahr(Z, Y). rekursiv?", ["Im Regelrumpf kommt dasselbe Prädikat vor wie im Kopf.", "Weil sie zwei Variablen hat.", "Weil sie ein Komma enthält.", "Weil sie mit Kleinbuchstaben beginnt."], 0, "Rekursion beschreibt beliebig lange Ahnenketten mit nur zwei Regeln. Ein Basisfall (vorfahr(X, Y) :- eltern(X, Y).) ist nötig.")
mc("Wie arbeitet eine Inferenzmaschine bei einer Anfrage?", ["Sie sucht mit Tiefensuche und Backtracking nach Fakten und Regeln, die die Anfrage wahr machen.", "Sie rät zufällig eine Antwort.", "Sie fragt andere Nutzer.", "Sie löscht Fakten, bis eine Antwort bleibt."], 0, "Bei einer Sackgasse geht sie einen Schritt zurück und probiert die nächste Regel.")
mc("Was bedeutet Backtracking bei der Abarbeitung einer Anfrage?", ["Bei einem Misserfolg wird zur letzten Stelle mit Alternativen zurückgegangen.", "Die Anfrage wird rückwärts gelesen.", "Die Wissensbasis wird gelöscht.", "Der Rechner startet neu."], 0, "So werden nacheinander alle möglichen Lösungen gefunden.")
mc("Was besagt die Closed-World-Assumption (Annahme der abgeschlossenen Welt)?", ["Was nicht aus der Wissensbasis ableitbar ist, wird als falsch angenommen.", "Alle Aussagen sind wahr.", "Das System kennt das ganze Internet.", "Nur Fakten dürfen eingegeben werden."], 0, "Fehlt eltern(emil, x) in der Wissensbasis, antwortet das System „false“, obwohl es im wahren Leben Kinder geben könnte.")
tf("Antwortet ein Prolog-System auf ?- eltern(dora, fritz). mit false, so heißt das sicher, dass dora nicht Elternteil von fritz ist.", False, "„false“ bedeutet nur: nicht beweisbar aus der Wissensbasis (Closed-World-Assumption). Die Wissensbasis kann unvollständig sein.")
mc("Welche Aufgabe haben Expertensysteme?", ["Sie sollen das Wissen von Fachleuten nutzen, z. B. für medizinische Diagnosen oder Fehlersuche.", "Sie ersetzen den Bildschirm.", "Sie verschlüsseln Daten.", "Sie speichern Videos."], 0, "Beispiel: Regeln wie „wenn Fieber und Husten, dann prüfe Grippe“.")
mc("Welchen Vorteil hat ein regelbasiertes System gegenüber einem lernenden System?", ["Die Entscheidungen sind nachvollziehbar, man kann die angewendeten Regeln angeben.", "Es braucht keine Wissensbasis.", "Es lernt von selbst aus Daten.", "Es ist immer vollständig."], 0, "Dafür muss das Wissen von Menschen aufwendig formalisiert werden.")
mc("Was versteht man unter „schwacher KI“?", ["Systeme, die für eine bestimmte, eng umgrenzte Aufgabe intelligentes Verhalten zeigen", "Systeme mit einem langsamen Prozessor", "Systeme mit echtem Bewusstsein", "Computer ohne Internet"], 0, "Alle heutigen KI-Systeme (Sprachassistenten, Bilderkennung) sind schwache KI. Starke KI wäre allgemein und dem Menschen ebenbürtig.")
mc("Welche Aussage über „starke KI“ stimmt?", ["Sie wäre ein System mit menschenähnlicher, allgemeiner Intelligenz und gilt bisher als nicht erreicht.", "Sie ist heute weit verbreitet.", "Sie ist ein anderes Wort für schnellen Rechner.", "Sie ist ein Betriebssystem."], 0, "Ob Maschinen je echtes Verstehen oder Bewusstsein haben können, ist umstritten.")
mc("Was ist die Grundidee des maschinellen Lernens?", ["Ein System erkennt Muster in Daten und verbessert damit seine Leistung, ohne dass alle Regeln einzeln programmiert werden.", "Der Computer liest Bücher.", "Ein Mensch tippt alle Regeln ein.", "Programme werden schneller kompiliert."], 0, "Aus Beispielen (Trainingsdaten) wird ein Modell erzeugt.")
match("Ordne die Lernart ihrem Prinzip zu.", [["überwachtes Lernen", "Trainingsdaten enthalten die richtige Antwort (Label)"], ["unüberwachtes Lernen", "Daten ohne Label, das System findet Gruppen oder Strukturen"],
      ["bestärkendes Lernen", "Ein Agent lernt durch Belohnung und Bestrafung"]], "Typische Beispiele: Spam-Erkennung, Kundengruppen, Spielstrategien.")
mc("Ein Programm soll E-Mails als „Spam“ oder „kein Spam“ einordnen und wird mit vielen bereits markierten E-Mails trainiert. Welche Lernart ist das?", ["überwachtes Lernen (Klassifikation)", "unüberwachtes Lernen", "bestärkendes Lernen", "kein maschinelles Lernen"], 0, "Die Markierungen sind die Labels.")
mc("Ein Programm gruppiert Kundendaten ohne Vorgaben in ähnliche Gruppen. Welche Lernart ist das?", ["unüberwachtes Lernen (Clustering)", "überwachtes Lernen", "bestärkendes Lernen", "Regelbasiertes System"], 0, "Es gibt keine vorgegebenen Antworten.")
mc("Ein Roboter lernt, durch ein Labyrinth zu kommen, und erhält für jeden Schritt zum Ziel eine Belohnung. Welche Lernart ist das?", ["bestärkendes Lernen", "überwachtes Lernen", "unüberwachtes Lernen", "Datenkompression"], 0, "Reinforcement Learning: Der Agent probiert aus und optimiert die Gesamtbelohnung.")
mc("Welche Aufgabe löst eine Regression?", ["Sie sagt einen Zahlenwert voraus, z. B. den Preis einer Wohnung.", "Sie ordnet Daten einer Klasse zu.", "Sie sortiert Wörter.", "Sie verschlüsselt Daten."], 0, "Klassifikation sagt dagegen eine Kategorie voraus.")
mc("Welche Aufgabe löst eine Klassifikation?", ["Sie ordnet Daten einer von mehreren Klassen zu, z. B. „Katze“ oder „Hund“.", "Sie berechnet eine Wurzel.", "Sie komprimiert Bilder.", "Sie zählt Wörter."], 0, "Das Ergebnis ist eine Kategorie, kein beliebiger Zahlenwert.")
pts = [(1, 2), (2, 4), (3, 5), (4, 4), (5, 5)]
n = len(pts)
sx, sy = sum(x for x, y in pts), sum(y for x, y in pts)
sxy, sxx = sum(x * y for x, y in pts), sum(x * x for x, y in pts)
sl = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
ic = (sy - sl * sx) / n
short("Die Daten (x, y): (1, 2), (2, 4), (3, 5), (4, 4), (5, 5). Wie groß ist der Mittelwert der y-Werte?", ["4", "4,0", "4.0"], f"(2 + 4 + 5 + 4 + 5) : 5 = {sy / n:g}.")
short("Eine Regressionsgerade lautet y = 2x + 1. Welchen Wert sagt das Modell für x = 7 voraus?", ["15"], "2 · 7 + 1 = 15.")
short("Das Modell y = 0,5x + 3 sagt für x = 8 den Wert 7 voraus, der tatsächliche Wert ist 9. Wie groß ist der Fehler (Differenz, ohne Vorzeichen)?", ["2"], "|9 − 7| = 2. Beim Training minimiert man die Summe der (quadrierten) Fehler.")
mc("Was macht das Verfahren der kleinsten Quadrate (Methode der Regression)?", ["Es wählt die Gerade, bei der die Summe der quadrierten Abweichungen zu den Datenpunkten möglichst klein ist.", "Es zeichnet die Gerade durch den ersten und letzten Punkt.", "Es sortiert die Punkte.", "Es entfernt alle Ausreißer."], 0, "Das ist die häufigste Fehlerfunktion bei Regressionsaufgaben.")
mc("Ein Modell erreicht auf den Trainingsdaten fast 100 % Genauigkeit, auf neuen Daten aber nur 60 %. Was liegt vermutlich vor?", ["Überanpassung (Overfitting)", "Unteranpassung", "ein perfektes Modell", "ein Hardwarefehler"], 0, "Das Modell hat die Trainingsdaten „auswendig gelernt“, statt allgemeine Muster zu erkennen.")
mc("Warum teilt man Daten in Trainings- und Testdaten auf?", ["Um zu prüfen, wie gut das Modell mit neuen, unbekannten Daten umgeht.", "Um die Datenmenge zu halbieren.", "Um Speicher zu sparen.", "Um die Daten zu verschlüsseln."], 0, "Die Testdaten dürfen beim Training nicht verwendet werden.")
mc("Welche Anforderung sollten gute Trainingsdaten erfüllen?", ["Sie sind ausreichend zahlreich, vielfältig und repräsentativ für den Einsatzbereich.", "Sie bestehen nur aus einem einzigen Beispiel.", "Sie enthalten nur extreme Ausreißer.", "Sie stammen aus beliebigen Quellen ohne Prüfung."], 0, "Verzerrte Daten führen zu verzerrten Ergebnissen (Bias).")
mc("Eine Gesichtserkennung wurde fast nur mit Fotos einer Bevölkerungsgruppe trainiert und erkennt andere Personen schlechter. Wie nennt man dieses Problem?", ["Verzerrung (Bias) durch einseitige Trainingsdaten", "Datenkompression", "Verschlüsselung", "Hardwarefehler"], 0, "Qualität und Zusammensetzung der Trainingsdaten bestimmen die Fairness des Systems.")
mc("Was gehört zur Datenaufbereitung vor dem Training?", ["fehlende oder fehlerhafte Werte bereinigen, Werte skalieren, relevante Merkmale auswählen", "das Modell löschen", "die Daten verschlüsseln und wegwerfen", "nur die Trainingsdauer festlegen"], 0, "Erst bereinigte, sinnvoll skalierte Daten ergeben gute Modelle.")
mc("Was sind Hyperparameter?", ["Einstellungen vor dem Training, z. B. Lernrate oder Anzahl der Schichten", "die Gewichte, die beim Training gelernt werden", "die Trainingsdaten", "die Namen der Klassen"], 0, "Gewichte werden gelernt, Hyperparameter werden vorher festgelegt und oft durch Ausprobieren bestimmt.")
BEISPIELE = [(1, 1, "A"), (2, 1, "A"), (1, 2, "A"), (6, 5, "B"), (7, 6, "B"), (6, 7, "B")]
txt = "Trainingsdaten (x, y, Klasse): " + "; ".join(f"({a}, {b}, {c})" for a, b, c in BEISPIELE)
for neu, erg in [((2, 2), "A"), ((7, 7), "B"), ((5, 5), "B")]:
    d = sorted((((a - neu[0]) ** 2 + (b - neu[1]) ** 2) ** 0.5, c, (a, b)) for a, b, c in BEISPIELE)
    short(f"Klassifiziere den neuen Punkt {neu} mit dem Nächsten-Nachbarn-Verfahren (k = 1). Welche Klasse?", [erg, erg.lower()], f"Nächster Nachbar ist {d[0][2]} (Abstand {d[0][0]:.2f}), Klasse {d[0][1]}.", "Berechne den Abstand zu jedem Trainingspunkt.", text=txt, exact=True)
pk = [(1, 1), (2, 1), (1, 2)]
cx, cy = sum(a for a, b in pk) / 3, sum(b for a, b in pk) / 3
short("Beim k-Means-Verfahren bilden die Punkte (1, 1), (2, 1) und (1, 2) einen Cluster. Wo liegt der neue Schwerpunkt (Mittelwert)? (x und y auf 2 Stellen runden, getrennt durch Komma)", [f"{cx:.2f}, {cy:.2f}".replace(".", ","), f"{cx:.2f},{cy:.2f}".replace(".", ","), f"{cx:.2f}, {cy:.2f}", f"({cx:.2f}, {cy:.2f})".replace(".", ","), f"({cx:.2f}, {cy:.2f})"],
      f"Mittelwert der x-Werte: (1 + 2 + 1)/3 = {cx:.2f}; der y-Werte: (1 + 1 + 2)/3 = {cy:.2f}.", exact=True)
order("Bringe die Schritte des k-Means-Verfahrens in die richtige Reihenfolge.", ["k Startpunkte (Zentren) wählen", "jeden Datenpunkt dem nächsten Zentrum zuordnen", "Zentren als Mittelwert ihrer Punkte neu berechnen", "Zuordnen und Neuberechnen wiederholen, bis sich nichts mehr ändert"], "Das Verfahren ist unüberwachtes Lernen.")
mc("Welche Aufgabe hat ein einzelnes künstliches Neuron?", ["Es bildet die gewichtete Summe seiner Eingaben und gibt über eine Aktivierungsfunktion einen Wert aus.", "Es speichert Webseiten.", "Es sortiert Listen.", "Es verschlüsselt Daten."], 0, "Viele Neuronen in Schichten bilden ein neuronales Netz.")
short("Ein Neuron hat die Eingaben x1 = 2 und x2 = 3 und die Gewichte w1 = 0,5 und w2 = 2. Wie groß ist die gewichtete Summe?", ["7", "7,0", "7.0"], "2 · 0,5 + 3 · 2 = 1 + 6 = 7.")
short("Ein Neuron mit Schwellenwert 5 gibt 1 aus, wenn die gewichtete Summe mindestens 5 beträgt, sonst 0. Welche Ausgabe gibt es bei Summe 7?", ["1"], "7 ≥ 5, also feuert das Neuron.")
mc("Wie „lernt“ ein neuronales Netz?", ["Die Gewichte werden so angepasst, dass die Fehler auf den Trainingsdaten kleiner werden.", "Ein Programmierer ändert jede Zahl von Hand.", "Das Netz liest das Internet.", "Die Hardware wird getauscht."], 0, "Dazu dient z. B. das Gradientenabstiegsverfahren mit Rückpropagation (Backpropagation).")
CM = (40, 10, 5, 45)
tp, fp, fn, tn = CM
short("Ein Test erkannte 40 Kranke richtig (TP), 10 Gesunde fälschlich als krank (FP), 5 Kranke übersah er (FN), 45 Gesunde erkannte er richtig (TN). Wie viel Prozent aller 100 Fälle wurden richtig erkannt (Genauigkeit)?", ["85"], "(TP + TN) / alle = (40 + 45) / 100 = 85 %.")
short("Bei demselben Test (TP = 40, FP = 10, FN = 5, TN = 45): Wie viel Prozent der tatsächlich Kranken wurden gefunden (Recall = TP / (TP + FN))? (gerundet auf ganze Prozent)", ["89"], "40 / 45 ≈ 0,889, also etwa 89 %.")
mc("Warum ist die reine Genauigkeit bei seltenen Ereignissen (z. B. 1 % Betrugsfälle) allein kein gutes Maß?", ["Ein Modell, das nie Betrug meldet, hätte 99 % Genauigkeit, wäre aber nutzlos.", "Genauigkeit ist immer falsch.", "Seltene Ereignisse gibt es nicht.", "Genauigkeit kann man nicht berechnen."], 0, "Deshalb betrachtet man zusätzlich Precision und Recall.")
mc("Wie nennt man Sprachmodelle wie ChatGPT-ähnliche Systeme, die große Textmengen verarbeiten?", ["Large Language Models (LLM)", "Datenbanksysteme", "Compiler", "Router"], 0, "Sie sagen auf Grundlage statistischer Muster das wahrscheinlich nächste Wort voraus.")
tf("Ein LLM kann auch falsche Aussagen überzeugend formulieren („halluzinieren“), deshalb sollte man wichtige Angaben prüfen.", True, "Das Modell erzeugt wahrscheinliche Texte, es prüft Fakten nicht automatisch.")
mc("Was ist beim Einsatz von KI-Werkzeugen für Hausaufgaben besonders wichtig?", ["Ergebnisse prüfen, Quellen nennen und die Nutzung nach den Regeln der Schule kennzeichnen.", "Alles ungeprüft übernehmen.", "Persönliche Daten unbedacht eingeben.", "Nie die Quelle angeben."], 0, "KI-Ausgaben können Fehler und Verzerrungen enthalten.")
mc("Welches Risiko besteht bei Big-Data-Analysen mit KI für das Privatleben?", ["Aus vielen scheinbar harmlosen Daten lassen sich sensible Eigenschaften einer Person ableiten.", "Daten werden automatisch gelöscht.", "Die Rechnung dauert zu lang.", "Alle Daten sind anonym."], 0, "Daher sind Datensparsamkeit und Zweckbindung (DSGVO) wichtig.")
mc("Welche Aussage über den Vergleich von regelbasierten Systemen und maschinellem Lernen stimmt?", ["Regelbasierte Systeme sind nachvollziehbar, lernende Systeme erkennen Muster, die man schwer als Regeln formuliert.", "Beide funktionieren ohne Daten.", "Maschinelles Lernen braucht keine Daten.", "Regelbasierte Systeme lernen selbstständig."], 0, "Welcher Ansatz passt, hängt von der Aufgabe ab.")
free("Modelliere für einen Zoo eine kleine Wissensbasis in Prolog-Schreibweise: mindestens vier Fakten (z. B. Tiere und ihre Futterart) und eine Regel, die daraus etwas ableitet. Formuliere eine passende Anfrage.",
     "Fakten: frisst(loewe, fleisch). frisst(zebra, gras). frisst(tiger, fleisch). frisst(elefant, gras). Regel: fleischfresser(X) :- frisst(X, fleisch). Anfrage: ?- fleischfresser(Wer). Antworten: loewe, tiger.",
     ["mindestens vier Fakten", "Regel mit :- und Variable", "passende Anfrage", "erwartete Antwort genannt"])
free("Erkläre den Unterschied zwischen überwachtem und unüberwachtem Lernen und nenne jeweils ein Beispiel. Was kann bei schlechten Trainingsdaten passieren?",
     "Überwacht: Die Trainingsdaten haben die richtige Antwort (Label), z. B. Spam-Erkennung. Unüberwacht: keine Labels, das System findet Gruppen, z. B. Kundensegmente. Schlechte oder einseitige Daten führen zu Verzerrungen (Bias) und falschen Vorhersagen.",
     ["Labels als Unterschied", "Beispiel überwacht", "Beispiel unüberwacht", "Folgen schlechter Daten"])


def main(out_path):
    pack = {"subject": "informatik", "version": 1, "title": "Informatik Klasse 9/10 und 11/12 (Gymnasium Thüringen)",
            "source": "Lehrplan Informatik Gymnasium Thüringen (Klassenstufen 9–12, 2012; Wahlpflichtfach Kl. 9/10) "
                      "und Erprobungsfassung Sek. II 2026; Themen aus Klasse 9/10 und der Qualifikationsphase (Klasse 11/12)",
            "topics": TOPICS, "tasks": T}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
