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


def main(out_path):
    pack = {"subject": "informatik", "version": 1, "title": "Informatik Klasse 9/10 (Gymnasium Thüringen)",
            "source": "Lehrplan Informatik Gymnasium Thüringen (Klassenstufen 9–12, 2012; Wahlpflichtfach Kl. 9/10) "
                      "und Erprobungsfassung Sek. II 2026; Themen aus Klasse 9/10",
            "topics": TOPICS, "tasks": T}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
