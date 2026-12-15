"""Erzeugt mathewelt/backend/mathewelt/packs/mbi.json (Medienbildung und Informatik, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_mbi.py mathewelt/backend/mathewelt/packs/mbi.json

Grundlage ist der Lehrplan Medienbildung und Informatik (MBI) Gymnasium Thüringen, Erprobungsfassung 2026/27.
Das Fach läuft in den Klassenstufen 5 bis 10. Die Themen folgen den sechs Lernbereichen der Klassenstufen 7/8
(Tabellenkalkulation, digitale Inhalte, Social Media, Recherche und KI, eingebettete Systeme, Datenbanken).
Binärzahlen/Rastergrafiken und Informatiksysteme/Netzwerke aus Klasse 5/6 stehen als Wiederholung dabei.
Rechenaufgaben (calc) verlangen eine genaue Zahl. Marken und Produkte werden nicht bewertet.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"mbi-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    t.update(kw)
    if hint:
        t["hint"] = hint
    t["explain"] = explain
    T.append(t)


def mc(q, options, answer, explain, hint=""):
    add("mc", q, explain, hint, options=options, answer=answer)


def multi(q, options, answer, explain, hint=""):
    add("multi", q, explain, hint, options=options, answer=answer)


def tf(q, answer, explain, hint=""):
    add("tf", q, explain, hint, answer=answer)


def short(q, answers, explain, hint=""):
    add("short", q, explain, hint, answers=answers)


def calc(q, answer, explain, hint=""):
    """Rechenaufgabe: answer wie „256“ oder „80 Bit“, die Zahl allein gilt auch."""
    answers = answer if isinstance(answer, list) else [answer]
    add("short", q, explain, hint, answers=answers, strict=True)


def cloze(q, gaps, explain, hint="", exact=False):
    kw = {"exact": True} if exact else {}
    add("cloze", q, explain, hint, gaps=gaps, **kw)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def free(q, model, criteria):
    add("free", q, "", model=model, criteria=criteria)


W56 = "Wiederholung aus Klasse 5/6. In Klasse 7/8 baut der Lehrplan darauf auf."
TOPICS = [
    {"id": "binaer", "name": "Binärzahlen und Rastergrafiken", "grade": "5/6", "note": W56},
    {"id": "systeme", "name": "Informatiksysteme, Netzwerke und Internet", "grade": "5/6", "note": W56},
    {"id": "daten", "name": "Daten, Information und Diagramme", "grade": "7/8"},
    {"id": "tabellen", "name": "Tabellenkalkulation", "grade": "7/8"},
    {"id": "medien", "name": "Digitale Medien: Formate, Codierung, Kompression", "grade": "7/8"},
    {"id": "recht", "name": "Urheberrecht, Recht am eigenen Bild und Barrierefreiheit", "grade": "7/8"},
    {"id": "social", "name": "Social Media", "grade": "7/8"},
    {"id": "datenschutz", "name": "Datenschutz, Datenspuren und sichere Passwörter", "grade": "7/8"},
    {"id": "recherche", "name": "Suchmaschinen, Algorithmen und generative KI", "grade": "7/8"},
    {"id": "eingebettet", "name": "Eingebettete Systeme: Sensoren und Aktoren", "grade": "7/8"},
    {"id": "algorithmen", "name": "Algorithmen und Struktogramme", "grade": "7/8"},
    {"id": "datenbanken", "name": "Datenbanken und Datenmodelle", "grade": "7/8"},
]


def stellen(b):
    """Erklärung der Stellenwerte einer Binärzahl: 1011 → 8 + 2 + 1."""
    n = len(b)
    teile = [str(2 ** (n - 1 - i)) for i, c in enumerate(b) if c == "1"]
    return " + ".join(teile)


# ------------------------------------------------------------------ Binärzahlen und Rastergrafiken (5/6)
topic("binaer")
for d in [3, 6, 10, 13, 18, 22, 31, 40, 50, 77, 96, 128]:
    b = format(d, "b")
    calc(f"Wandle die Dezimalzahl {d} in eine Binärzahl um.", b,
         f"{d} = {stellen(b)}. Also steht an diesen Stellenwerten eine 1, sonst eine 0: {b}.",
         "Suche die größte Zweierpotenz (1, 2, 4, 8, 16, 32, 64, 128), die hineinpasst, und ziehe sie ab.")
for b in ["111", "1010", "1111", "10001", "10100", "11001", "100000", "101010", "110011", "1000000", "1100100", "11111111"]:
    d = int(b, 2)
    calc(f"Wandle die Binärzahl {b} in eine Dezimalzahl um.", str(d),
         f"Addiere die Stellenwerte, an denen eine 1 steht: {stellen(b)} = {d}.",
         "Die Stellenwerte von rechts nach links: 1, 2, 4, 8, 16, 32, 64, 128.")
mc("Wie viele verschiedene Zustände kann ein Bit annehmen?", ["2", "1", "8", "10"], 0,
   "Ein Bit ist die kleinste Informationseinheit. Es ist entweder 0 oder 1 (aus/an).")
calc("Wie viele Bit hat ein Byte?", "8 Bit", "1 Byte = 8 Bit. Mit einem Byte kann man 256 verschiedene Werte darstellen.")
calc("Wie viele verschiedene Werte kann man mit 3 Bit darstellen?", "8",
     "Jedes Bit verdoppelt die Möglichkeiten: 2 · 2 · 2 = 8 (000 bis 111).", "Rechne 2 hoch Anzahl der Bits.")
calc("Wie viele verschiedene Werte kann man mit 4 Bit darstellen?", "16", "2⁴ = 2 · 2 · 2 · 2 = 16, also 0 bis 15.")
calc("Wie viele verschiedene Werte kann man mit 8 Bit darstellen?", "256", "2⁸ = 256, also die Zahlen 0 bis 255.")
mc("Welches ist die größte Zahl, die man mit 4 Bit darstellen kann?", ["15", "16", "8", "4"], 0,
   "1111 = 8 + 4 + 2 + 1 = 15. Mit der 0 sind das 16 verschiedene Werte.")
match("Ordne jeder Zweierpotenz ihren Wert zu.", [["2⁰", "1"], ["2¹", "2"], ["2³", "8"], ["2⁵", "32"], ["2⁷", "128"]],
      "Jede Stelle nach links ist doppelt so viel wert wie die vorige. 2⁰ ist 1.")
order("Ordne die Binärzahlen von der kleinsten zur größten.", ["101", "110", "1001", "1100", "10000"],
      "101 = 5, 110 = 6, 1001 = 9, 1100 = 12, 10000 = 16.", "Rechne jede Zahl ins Dezimalsystem um.")
tf("Die Binärzahl 1000 ist größer als die Dezimalzahl 10.", False,
   "Falsch. 1000 im Binärsystem ist 8, also kleiner als 10.")
tf("Hängt man an eine Binärzahl rechts eine 0 an, verdoppelt sich ihr Wert.", True,
   "Richtig. Alle Ziffern rücken eine Stelle nach links und sind dann doppelt so viel wert, z. B. 11 = 3 und 110 = 6.")
cloze("Das Binärsystem heißt auch ___system, weil es nur zwei Ziffern kennt.", [["Dual", "Zweier"]],
      "Dualsystem oder Binärsystem: Es gibt nur die Ziffern 0 und 1.")
mc("Aus welchen drei Grundfarben mischt das RGB-Modell alle Farben?", ["Rot, Grün, Blau", "Rot, Gelb, Blau", "Rot, Grau, Braun",
   "Cyan, Magenta, Gelb"], 0, "RGB steht für Rot, Grün, Blau. Bildschirme mischen daraus Licht.")
match("Ordne jedem RGB-Wert die Farbe zu (je Kanal 0 bis 255).",
      [["(255, 0, 0)", "Rot"], ["(0, 255, 0)", "Grün"], ["(0, 0, 255)", "Blau"], ["(255, 255, 255)", "Weiß"], ["(0, 0, 0)", "Schwarz"]],
      "Alle Kanäle voll ergibt Weiß, alle aus ergibt Schwarz.")
mc("Welche Farbe hat ein Pixel mit dem RGB-Wert (255, 255, 0)?", ["Gelb", "Grün", "Lila", "Weiß"], 0,
   "Rotes und grünes Licht zusammen ergeben Gelb. Das ist anders als beim Mischen mit Malfarben.")
tf("Im RGB-Modell ergibt Rot, Grün und Blau in voller Stärke zusammen Weiß.", True,
   "Richtig. RGB mischt Licht (additive Farbmischung). Viel Licht ergibt Weiß.")
mc("Welche Farbe hat ein Pixel mit dem RGB-Wert (128, 128, 128)?", ["Grau", "Weiß", "Schwarz", "Braun"], 0,
   "Alle drei Kanäle gleich stark ergeben einen Grauton. Hier halbe Helligkeit, also mittleres Grau.")
short("Wie heißt ein einzelner Bildpunkt einer Rastergrafik?", ["Pixel", "Bildpunkt", "Pixels"],
      "Pixel kommt von picture element. Eine Rastergrafik besteht aus vielen Pixeln in Zeilen und Spalten.")
calc("Ein Bild ist 40 Pixel breit und 30 Pixel hoch. Wie viele Pixel hat es?", "1200",
     "40 · 30 = 1200 Pixel.", "Breite mal Höhe.")
calc("Ein Schwarzweißbild (1 Bit pro Pixel) ist 10 Pixel breit und 8 Pixel hoch. Wie viele Bit braucht es?", "80 Bit",
     "10 · 8 = 80 Pixel, jedes braucht 1 Bit: 80 Bit.")
calc("Ein Bild hat 20 × 10 Pixel und eine Farbtiefe von 8 Bit. Wie viele Byte braucht es?", "200 Byte",
     "200 Pixel zu je 8 Bit = 1 Byte. Also 200 Byte.", "8 Bit sind 1 Byte.")
calc("Ein Bild hat 100 × 50 Pixel und eine Farbtiefe von 24 Bit. Wie viele Byte braucht es (ohne Tausenderpunkt)?",
     "15000 Byte", "5000 Pixel · 3 Byte (24 Bit) = 15000 Byte, also 15 kB.", "24 Bit sind 3 Byte.")
mc("Was gibt die Farbtiefe eines Bildes an?", ["wie viele Bit pro Pixel für die Farbe verwendet werden", "wie groß das Bild in cm ist",
   "wie viele Pixel das Bild hat", "wie dunkel das Bild ist"], 0,
   "Je mehr Bit pro Pixel, desto mehr Farben sind möglich, aber desto mehr Speicher braucht das Bild.")
calc("Wie viele Farben sind mit einer Farbtiefe von 8 Bit möglich?", "256", "2⁸ = 256 Farben.")
mc("Wie viele Farben kann ein Pixel mit 1 Bit Farbtiefe haben?", ["2", "1", "8", "256"], 0,
   "0 oder 1, also zum Beispiel Schwarz oder Weiß.")
tf("Verdoppelt man Breite und Höhe eines Bildes, verdoppelt sich auch der Speicherbedarf.", False,
   "Falsch. Es gibt dann viermal so viele Pixel (2 · 2), der Speicherbedarf vervierfacht sich.")
mc("Was passiert, wenn man eine kleine Rastergrafik stark vergrößert?", ["Sie wird pixelig und zeigt Treppenstufen.",
   "Sie wird schärfer.", "Sie bekommt mehr Farben.", "Sie wird automatisch zur Vektorgrafik."], 0,
   "Die einzelnen Pixel werden einfach größer. Neue Details entstehen dabei nicht.")
mc("Ein 3 × 3-Bild ist zeilenweise codiert, 1 = schwarz, 0 = weiß: 010 / 111 / 010. Was zeigt es?",
   ["ein Plus-Zeichen", "ein X", "ein Quadrat", "eine waagerechte Linie"], 0,
   "Oben und unten ist nur die Mitte schwarz, die mittlere Zeile ganz: ein Plus.", "Zeichne die drei Zeilen untereinander.")
mc("Ein 3 × 3-Bild ist zeilenweise codiert, 1 = schwarz, 0 = weiß: 101 / 010 / 101. Was zeigt es?",
   ["ein X", "ein Plus-Zeichen", "ein Quadrat", "einen Rahmen"], 0, "Die Ecken und die Mitte sind schwarz: ein X (Diagonalkreuz).")
short("Ein 3 × 3-Bild zeigt einen schwarzen Rahmen mit weißer Mitte (1 = schwarz). Wie lautet die mittlere Zeile?", ["101"],
      "Links und rechts schwarz, in der Mitte weiß: 1 0 1.")
order("Ordne die Speichereinheiten von klein nach groß.", ["Bit", "Byte", "Kilobyte", "Megabyte", "Gigabyte", "Terabyte"],
      "Ab Kilobyte ist jede Einheit 1000-mal so groß wie die vorige, ein Byte sind 8 Bit.")
calc("Wie viele Byte sind 3 kB? (1 kB = 1000 Byte)", "3000 Byte", "3 · 1000 = 3000 Byte.")
calc("Wie viele Bit sind 5 Byte?", "40 Bit", "5 · 8 = 40 Bit.")
mc("Wie viele Bit braucht ein Pixel im RGB-Modell, wenn jeder Farbkanal 8 Bit hat?", ["24", "8", "3", "16"], 0,
   "3 Kanäle · 8 Bit = 24 Bit (3 Byte) pro Pixel. Man nennt das auch True Color.")
mc("Woran kann man ein manipuliertes Foto manchmal erkennen?", ["Schatten und Licht passen nicht zusammen.",
   "Das Foto ist im Querformat.", "Das Foto hat viele Pixel.", "Das Foto ist farbig."], 0,
   "Unlogische Schatten, verzerrte Kanten oder doppelte Muster sind Warnzeichen. Gute Fälschungen sind aber schwer zu erkennen.")
tf("Ein Computer speichert Bilder, Texte und Töne letztlich als Folgen von Nullen und Einsen.", True,
   "Richtig. Alles wird binär codiert, nur die Codierungsvorschrift ist verschieden.")
cloze("Die Anzahl der Pixel in Breite und Höhe nennt man ___. Die Anzahl der Bit pro Pixel nennt man ___.",
      [["Auflösung", "Bildauflösung"], ["Farbtiefe"]], "Beides zusammen bestimmt den Speicherbedarf eines unkomprimierten Bildes.")
mc("Welche Binärzahl ist gerade?", ["1010", "1011", "111", "1001"], 0,
   "Bei geraden Binärzahlen steht ganz rechts eine 0, denn nur die Einerstelle kann eine Zahl ungerade machen.")
calc("Rechne im Binärsystem und gib das Ergebnis als Binärzahl an: 101 + 11", "1000",
     "5 + 3 = 8, und 8 ist binär 1000.", "Rechne beide Zahlen ins Dezimalsystem um, addiere und rechne zurück.")
tf("Mit 7 Bit kann man 128 verschiedene Werte darstellen.", True, "Richtig. 2⁷ = 128, also 0 bis 127.")

# ------------------------------------------------------------------ Informatiksysteme, Netzwerke und Internet (5/6)
topic("systeme")
mc("Wofür steht das EVA-Prinzip?", ["Eingabe, Verarbeitung, Ausgabe", "Erfassen, Vergleichen, Anzeigen",
   "Eingang, Verteilung, Abgang", "Einschalten, Verwenden, Ausschalten"], 0,
   "Jedes Informatiksystem nimmt Daten auf, verarbeitet sie und gibt ein Ergebnis aus. Mit Speicherung heißt es EVAS.")
match("Ordne jedes Gerät seiner Aufgabe im EVA-Prinzip zu.",
      [["Tastatur", "Eingabe"], ["Prozessor", "Verarbeitung"], ["Bildschirm", "Ausgabe"], ["Festplatte", "Speicherung"]],
      "Eingabegeräte bringen Daten in den Computer, Ausgabegeräte geben sie an uns zurück.")
multi("Welche Geräte sind Eingabegeräte?", ["Maus", "Mikrofon", "Scanner", "Lautsprecher", "Drucker"], [0, 1, 2],
      "Lautsprecher und Drucker geben etwas aus.")
multi("Welche Geräte sind Ausgabegeräte?", ["Beamer", "Kopfhörer", "Drucker", "Tastatur", "Webcam"], [0, 1, 2],
      "Tastatur und Webcam nehmen Daten auf, sie sind Eingabegeräte.")
tf("Ein Touchscreen ist zugleich Eingabe- und Ausgabegerät.", True,
   "Richtig. Er zeigt das Bild an und erkennt gleichzeitig Berührungen.")
mc("Was ist Software?", ["Programme und Daten, die auf einem Gerät laufen", "alle Teile, die man anfassen kann",
   "nur das Gehäuse", "ein besonders weiches Kabel"], 0, "Hardware kann man anfassen, Software sind die Programme.")
match("Ordne zu: Hardware oder Software?",
      [["Grafikkarte", "Hardware"], ["Betriebssystem", "Software"]], "Hardware ist ein Bauteil, Software ein Programm.")
mc("Welche Aufgabe hat das Betriebssystem?", ["Es verwaltet die Hardware und startet Programme.", "Es druckt Dokumente aus.",
   "Es kühlt den Prozessor.", "Es ist ein Spiel."], 0,
   "Das Betriebssystem vermittelt zwischen Hardware, Programmen und Benutzer. Ohne es läuft kein Programm.")
mc("Welches Bauteil wird oft als „Gehirn“ des Computers bezeichnet?", ["der Prozessor (CPU)", "der Monitor", "die Maus", "das Netzteil"],
   0, "Die CPU (Central Processing Unit) führt die Befehle der Programme aus.")
mc("Was passiert mit den Daten im Arbeitsspeicher (RAM), wenn man den Computer ausschaltet?", ["Sie gehen verloren.",
   "Sie bleiben für immer erhalten.", "Sie werden automatisch gedruckt.", "Sie wandern ins Internet."], 0,
   "Der Arbeitsspeicher ist flüchtig. Darum muss man Dateien auf einem dauerhaften Speicher sichern.")
match("Ordne jeder Dateiendung die Art der Datei zu.",
      [[".txt", "einfacher Text"], [".jpg", "Foto"], [".mp3", "Musik/Audio"], [".mp4", "Video"], [".pdf", "druckfertiges Dokument"]],
      "An der Endung erkennt das Betriebssystem, mit welchem Programm es die Datei öffnet.")
mc("Welche Dateiendung hat meist eine Tabellenkalkulationsdatei?", [".xlsx oder .ods", ".mp3", ".png", ".html"], 0,
   "Tabellendateien haben Endungen wie .xlsx, .ods oder .csv.")
mc("Welcher Dateiname ist am sinnvollsten?", ["2026-11-03_Biologie_Protokoll_Fotosynthese.docx", "neu.docx",
   "asdf.docx", "Dokument1 (3) Kopie.docx"], 0,
   "Datum, Fach und Inhalt im Namen machen die Datei leicht auffindbar und sortierbar.")
tf("Es ist sinnvoll, Dateien in Ordnern nach Fächern oder Themen zu sortieren.", True,
   "Richtig. Eine klare Ordnerstruktur spart Zeit beim Suchen.")
order("Ordne die Schritte, um eine Datei sicher auf einen USB-Stick zu kopieren.",
      ["USB-Stick einstecken", "Datei im Dateimanager auswählen", "Datei auf den Stick kopieren", "Stick sicher auswerfen",
       "USB-Stick abziehen"], "Erst auswerfen, dann abziehen, sonst können Daten beschädigt werden.")
short("Wie nennt man ein Netzwerk, das mehrere Computer in einem Gebäude (z. B. in der Schule) verbindet? (Abkürzung)",
      ["LAN", "Local Area Network", "lokales Netzwerk"], "LAN steht für Local Area Network. Funkt es, heißt es WLAN.")
mc("Was bedeutet WLAN?", ["ein lokales Netzwerk über Funk", "ein Kabel für Strom", "eine Programmiersprache", "eine Dateiendung"], 0,
   "Das W steht für wireless, also kabellos.")
mc("Welche Aufgabe hat ein Router im Heimnetz?", ["Er verbindet das Heimnetz mit dem Internet und leitet Datenpakete weiter.",
   "Er druckt Webseiten aus.", "Er speichert alle Fotos der Familie.", "Er lädt den Akku des Handys."], 0,
   "Der Router ist die Brücke zwischen dem eigenen Netz und dem Internet.")
mc("Was ist eine IP-Adresse?", ["eine Nummer, mit der ein Gerät im Netzwerk erkannt wird", "die Postanschrift des Internets",
   "ein Passwort fürs WLAN", "der Name einer Webseite"], 0,
   "Wie eine Hausnummer: Datenpakete finden mit ihr den richtigen Empfänger, z. B. 192.168.0.12.")
tf("Das Internet und das World Wide Web (WWW) sind genau dasselbe.", False,
   "Falsch. Das Internet ist das weltweite Netz aus Computern. Das WWW ist nur ein Dienst darin, so wie E-Mail ein anderer ist.")
mc("Wie werden große Dateien im Internet übertragen?", ["in viele kleine Datenpakete zerlegt", "immer als ein großes Stück",
   "per Post", "nur nachts"], 0, "Die Pakete können verschiedene Wege nehmen und werden beim Empfänger wieder zusammengesetzt.")
match("Ordne die Netzwerk-Begriffe zu.", [["Server", "stellt Dienste oder Daten bereit"], ["Client", "fragt Dienste oder Daten an"],
      ["Browser", "Programm zum Anzeigen von Webseiten"], ["URL", "Adresse einer Webseite"]],
      "Dein Browser ist ein Client, der beim Webserver eine Seite anfragt.")
mc("Was bedeutet das „s“ in „https“?", ["Die Verbindung ist verschlüsselt (secure).", "Die Seite ist sehr schnell.",
   "Die Seite ist für Schüler.", "Die Seite ist kostenlos."], 0,
   "Bei https werden die Daten verschlüsselt übertragen. Das sagt aber nichts darüber, ob der Inhalt stimmt.")
tf("Ein Schloss-Symbol in der Adresszeile bedeutet, dass alles auf der Webseite wahr ist.", False,
   "Falsch. Es zeigt nur eine verschlüsselte Verbindung. Auch Betrugsseiten können https nutzen.")
mc("Was ist eine Cloud?", ["Speicher und Programme auf Servern im Internet", "ein Wetterbericht", "ein USB-Stick",
   "ein Teil des Bildschirms"], 0, "Daten in der Cloud liegen auf fremden Rechnern. Man sollte überlegen, was man dort speichert.")
cloze("In der Adresse www.beispiel.de ist „.de“ die ___ und steht für ___.", [["Top-Level-Domain", "Endung", "Domainendung", "Länderkennung", "TLD"],
      ["Deutschland"]], "Länderendungen sind z. B. .de, .at, .ch. Es gibt auch Endungen wie .org.")
mc("Welches Element einer Benutzeroberfläche öffnet eine Liste mit Befehlen?", ["ein Menü", "ein Mauszeiger", "ein Hintergrundbild",
   "eine Bildlaufleiste"], 0, "Menüs sammeln Befehle, Schaltflächen lösen einen einzelnen Befehl aus.")
match("Ordne die Elemente der Benutzeroberfläche ihrer Funktion zu.",
      [["Schaltfläche", "löst mit einem Klick eine Aktion aus"], ["Bildlaufleiste", "verschiebt den sichtbaren Ausschnitt"],
       ["Symbol (Icon)", "steht als kleines Bild für ein Programm oder eine Datei"], ["Eingabefeld", "nimmt Text auf"]],
      "Diese Grundelemente findet man in fast jedem Programm.")
order("Ordne die Schritte beim Arbeiten am Schulcomputer.",
      ["Computer einschalten", "mit Benutzername und Passwort anmelden", "Programm starten und arbeiten", "Datei speichern",
       "abmelden und herunterfahren"], "Abmelden ist wichtig, damit niemand unter deinem Namen weiterarbeitet.")
multi("Welche Dinge sind Informatiksysteme?", ["Smartphone", "Spielkonsole", "Navigationsgerät", "Holzlineal"], [0, 1, 2],
      "Informatiksysteme verarbeiten Daten mit Hard- und Software. Ein Lineal tut das nicht.")
tf("Auch eine moderne Waschmaschine enthält ein kleines Informatiksystem.", True,
   "Richtig. Ein Mikrocontroller steuert dort Wasserzulauf, Temperatur und Programme.")
mc("Was ist ein Treiber?", ["Software, die einem Betriebssystem erklärt, wie ein Gerät angesteuert wird", "ein Kabel",
   "ein Virus", "ein Spiel"], 0, "Schließt man einen neuen Drucker an, braucht das Betriebssystem oft einen passenden Treiber.")
mc("Was ist eine Backup-Kopie?", ["eine Sicherungskopie wichtiger Daten an einem anderen Ort", "eine gelöschte Datei",
   "ein Druckauftrag", "eine kaputte Festplatte"], 0, "Geht ein Gerät kaputt, sind die Daten mit einem Backup nicht verloren.")
calc("Ein Router teilt 4 Geräten je gleich viel einer Leitung mit 100 Mbit/s zu. Wie viele Mbit/s bekommt jedes Gerät?",
     "25 Mbit/s", "100 : 4 = 25 Mbit/s.")
calc("Eine Datei ist 80 Megabit groß. Die Leitung schafft 10 Megabit pro Sekunde. Wie viele Sekunden dauert der Download?",
     "8 s", "80 : 10 = 8 Sekunden.", "Datenmenge geteilt durch Geschwindigkeit.")
calc("Wie viele Megabit sind 5 Megabyte?", "40 Megabit", "1 Byte = 8 Bit, also 5 · 8 = 40 Megabit.")
mc("Was macht ein DNS-Server?", ["Er übersetzt Namen wie www.beispiel.de in IP-Adressen.", "Er löscht Viren.",
   "Er speichert alle Passwörter.", "Er druckt E-Mails."], 0, "So muss sich niemand die Zahlen-Adressen merken.")
tf("Eine E-Mail wird über das Internet übertragen.", True, "Richtig. E-Mail ist neben dem WWW einer der ältesten Internetdienste.")
mc("Wozu dient eine Lernplattform der Schule?", ["Aufgaben, Material und Nachrichten digital austauschen", "nur Spiele spielen",
   "das WLAN reparieren", "Strom sparen"], 0, "Lernplattformen helfen beim Lernen und bei der Arbeit im Team.")
cloze("Geräte, die man zusätzlich an einen Computer anschließt, z. B. Drucker oder Maus, heißen ___geräte.", [["Peripherie"]],
      "Peripherie heißt Umgebung. Diese Geräte liegen um den eigentlichen Rechner herum.")
mc("Was sollte man tun, bevor man ein neues Gerät wie einen Drucker anschließt?", ["die Anleitung lesen", "das Gerät schütteln",
   "alle Dateien löschen", "das WLAN ausschalten"], 0, "Die Anleitung erklärt Reihenfolge, Treiber und Einstellungen.")
mc("Welches Gerät verbindet mehrere Computer in einem kabelgebundenen Netzwerk miteinander?", ["Switch", "Mikrofon", "Beamer",
   "Grafiktablett"], 0, "Ein Switch verteilt die Datenpakete an das richtige Gerät im lokalen Netz.")
tf("Für das Internet braucht jedes Gerät, das mitmacht, eine Adresse.", True,
   "Richtig. Ohne Adresse wüssten die Datenpakete nicht, wohin sie sollen.")
mc("Was ist ein Ordnerpfad wie „Schule/Mathe/Hausaufgaben“?", ["der Weg durch die Ordner bis zu einer Datei", "ein Passwort",
   "ein Programmname", "eine Webseite"], 0, "Der Pfad zeigt, in welchem Ordner und Unterordner eine Datei liegt.")
short("Wie heißt das Programm, mit dem man Webseiten aufruft und anzeigt?", ["Browser", "Webbrowser", "Internetbrowser"],
      "Der Browser fragt Webseiten beim Server an und stellt sie dar.")
free("Erkläre am Beispiel eines Smartphones das EVA-Prinzip.",
     "Eingabe: Ich tippe auf den Touchscreen oder spreche ins Mikrofon. Verarbeitung: Der Prozessor führt die App aus und berechnet, "
     "was passieren soll. Ausgabe: Das Ergebnis erscheint auf dem Bildschirm oder kommt aus dem Lautsprecher. Gespeichert wird im Speicher.",
     ["Eingabe mit Beispiel", "Verarbeitung durch Prozessor/Programm", "Ausgabe mit Beispiel"])

# ------------------------------------------------------------------ Daten, Information und Diagramme (7/8)
topic("daten")
mc("Was ist der Unterschied zwischen Daten und Information?", ["Daten werden erst zur Information, wenn man sie deuten kann.",
   "Es gibt keinen Unterschied.", "Information ist immer eine Zahl.", "Daten gibt es nur auf Papier."], 0,
   "„38,5“ allein sind Daten. „Lea hat 38,5 °C Fieber“ ist eine Information, weil man die Bedeutung kennt.")
tf("Die Zeichenfolge „12“ ist ohne Zusammenhang eine Information.", False,
   "Falsch. Ohne Zusammenhang weiß man nicht, ob es 12 Uhr, 12 Euro oder 12 Grad sind. Es sind nur Daten.")
mc("Welche Angabe ist eine Information?", ["Morgen um 8 Uhr beginnt der Unterricht im Raum 12.", "8 12", "Raum", "morgen 12"], 0,
   "Nur der vollständige Satz macht klar, was die Zahlen bedeuten.")
match("Ordne jedem Wert den passenden Datentyp zu.", [["Mia", "Text"], ["42", "Zahl"], ["03.11.2026", "Datum"], ["wahr", "Wahrheitswert"]],
      "Der Datentyp bestimmt, was man mit dem Wert machen kann, z. B. nur mit Zahlen rechnen.")
mc("Welcher Datentyp passt zu einer Postleitzahl wie 07743?", ["Text", "Zahl zum Rechnen", "Datum", "Wahrheitswert"], 0,
   "Mit Postleitzahlen rechnet man nicht, und die führende 0 darf nicht verschwinden. Darum speichert man sie als Text.")
mc("Welcher Datentyp passt zur Frage „Hast du ein Haustier?“ (ja/nein)?", ["Wahrheitswert", "Datum", "Zahl", "Bild"], 0,
   "Ja/nein, wahr/falsch: Dafür gibt es den Wahrheitswert (boolean).")
multi("Welche Daten sind numerisch (Zahlen, mit denen man sinnvoll rechnen kann)?", ["Körpergröße in cm", "Schrittzahl pro Tag",
      "Lieblingsfarbe", "Vorname"], [0, 1], "Lieblingsfarbe und Vorname sind nichtnumerische Daten.")
match("Welches Diagramm passt am besten?", [["Anteile an einem Ganzen", "Kreisdiagramm"], ["Vergleich mehrerer Werte", "Säulendiagramm"],
      ["Entwicklung über die Zeit", "Liniendiagramm"]],
      "Kreis: Teile vom Ganzen. Säulen: Vergleich. Linie: Verlauf über Zeit.")
mc("Jonas misst einen Monat lang jeden Tag die Temperatur. Welches Diagramm zeigt den Verlauf am besten?",
   ["Liniendiagramm", "Kreisdiagramm", "gar kein Diagramm", "eine Tabelle mit nur einem Wert"], 0,
   "Ein Liniendiagramm zeigt, wie sich ein Wert über die Zeit verändert.")
mc("Die Klasse 7b wählt ihr Lieblingsfach. Wie zeigt man am besten, welchen Anteil jedes Fach hat?", ["Kreisdiagramm",
   "Liniendiagramm", "Streckenzug", "Stadtplan"], 0, "Die Teile eines Kreisdiagramms ergeben zusammen 100 %.")
tf("In einem Kreisdiagramm müssen sich alle Anteile zu 100 % addieren.", True,
   "Richtig. Der ganze Kreis steht für das Ganze.")
mc("Ein Säulendiagramm beginnt auf der y-Achse nicht bei 0, sondern bei 90. Was ist die Folge?",
   ["Kleine Unterschiede wirken viel größer, als sie sind.", "Das Diagramm wird genauer.", "Nichts.",
    "Die Werte werden falsch berechnet."], 0,
   "Abgeschnittene Achsen sind ein typischer Trick, um Unterschiede dramatischer aussehen zu lassen.")
multi("Mit welchen Tricks kann ein Diagramm täuschen?", ["abgeschnittene y-Achse", "fehlende Beschriftung der Achsen",
      "ungleich große Abstände auf der Achse", "eine klare Überschrift"], [0, 1, 2],
      "Achte immer auf Achsenbeginn, Einteilung und Beschriftung.")
calc("Ben läuft an fünf Tagen 3, 5, 4, 6 und 2 km. Wie viele Kilometer läuft er im Durchschnitt pro Tag?", "4 km",
     "Summe 20 km geteilt durch 5 Tage = 4 km.", "Mittelwert = Summe : Anzahl.")
calc("Mia hat die Noten 2, 1, 3 und 2. Wie lautet der Notendurchschnitt?", "2",
     "2 + 1 + 3 + 2 = 8, und 8 : 4 = 2.")
calc("Lea bekommt im Monat 20 € Taschengeld und gibt 14 € aus. Wie viel Euro spart sie in einem halben Jahr (6 Monate)?", "36 €",
     "Pro Monat spart sie 6 €, in 6 Monaten 36 €.")
calc("Von 25 Kindern der Klasse fahren 10 mit dem Rad. Wie viel Prozent sind das?", "40 %",
     "10 : 25 = 0,4 = 40 %.", "Teil geteilt durch Ganzes, dann mal 100.")
calc("In einer Umfrage antworten 30 Kinder. 9 nennen Fußball als Hobby. Wie viel Prozent sind das?", "30 %", "9 : 30 = 0,3 = 30 %.")
calc("Ein Kreisdiagramm zeigt einen Anteil von 25 %. Wie groß ist der Winkel dieses Kreisausschnitts in Grad?", "90°",
     "25 % von 360° sind 90°.", "Der volle Kreis hat 360°.")
mc("Welche Frage gehört in eine gut gemachte Umfrage?", ["Wie viele Stunden schläfst du an Schultagen? (Zahl angeben)",
   "Findest du nicht auch, dass Schule zu früh beginnt?", "Was?", "Bist du normal?"], 0,
   "Gute Fragen sind klar und neutral. Suggestivfragen legen die Antwort schon nahe.")
mc("Was ist eine Suggestivfrage?", ["eine Frage, die eine bestimmte Antwort nahelegt", "eine Frage mit Zahlenantwort",
   "eine Frage ohne Fragezeichen", "eine besonders kurze Frage"], 0, "„Du willst doch auch …?“ drängt zu einem Ja und verfälscht Daten.")
tf("Fitnessdaten einer Uhr (Puls, Schritte, Schlaf) sind persönliche Daten, die man schützen sollte.", True,
   "Richtig. Gesundheitsdaten sind besonders sensibel.")
mc("Welche Daten erzeugt eine Fitness-App beim Joggen?", ["Strecke, Zeit, Puls, Standort", "nur das Wetter", "keine Daten",
   "nur die Uhrzeit"], 0, "Daraus lassen sich viele Informationen über Gewohnheiten und Gesundheit ableiten.")
order("Ordne die Schritte einer Datenauswertung.", ["Frage festlegen", "Daten erheben", "Daten in einer Tabelle erfassen",
      "Daten auswerten und darstellen", "Ergebnis deuten"], "Erst die Frage, dann die Daten. Am Ende steht die Deutung.")
cloze("Daten, die als Zahlen vorliegen, heißen ___ Daten. Texte oder Farben sind ___ Daten.",
      [["numerische", "numerisch"], ["nichtnumerische", "nicht numerische", "nicht-numerische", "nichtnumerisch"]],
      "Nur mit numerischen Daten kann man rechnen.")
mc("Warum sollte man Daten manipulationssicher speichern?", ["Weil veränderte Daten zu falschen Entscheidungen führen können.",
   "Weil Daten sonst schwerer werden.", "Weil der Bildschirm sonst flackert.", "Das ist unnötig."], 0,
   "Wenn z. B. Messwerte oder Noten heimlich geändert werden, ziehen andere falsche Schlüsse.")
tf("Ein Diagramm ohne Quellenangabe ist immer falsch.", False,
   "Falsch. Es kann stimmen, aber man kann es nicht überprüfen. Darum gehört eine Quelle dazu.")
mc("Was bedeutet „Daten erheben“?", ["Daten sammeln, z. B. durch Messung oder Befragung", "Daten löschen", "Daten verschlüsseln",
   "Daten ausdrucken"], 0, "Erhebung ist der erste Schritt jeder Auswertung.")
mc("In einer Tabelle steht in einer Spalte „Größe“: 152, 148, 1,60, 155. Was fällt auf?", ["Ein Wert ist in Metern statt Zentimetern.",
   "Alles ist in Ordnung.", "Die Spalte ist leer.", "Es sind Texte."], 0,
   "Daten müssen einheitlich erfasst werden, sonst wird die Auswertung falsch.")
short("Wie nennt man den Wert, der am häufigsten vorkommt?", ["Modalwert", "Modus"],
      "Bei 2, 3, 3, 5 ist der Modalwert 3.")
calc("Bestimme den Median der Werte 4, 9, 2, 7, 5.", "5", "Sortiert: 2, 4, 5, 7, 9. Der mittlere Wert ist 5.",
     "Sortiere zuerst die Werte der Größe nach.")
calc("Wie groß ist die Spannweite der Werte 12, 7, 19, 10?", "12", "Größter minus kleinster Wert: 19 − 7 = 12.")
mc("Warum kann ein Mittelwert manchmal täuschen?", ["Ein einzelner extremer Wert kann ihn stark verschieben.",
   "Er ist immer zu klein.", "Er gilt nur für Texte.", "Er ist immer eine ganze Zahl."], 0,
   "Bei 1, 2, 2, 3 und 92 ist der Mittelwert 20, obwohl fast alle Werte klein sind.")
match("Ordne die Begriffe Daten, Information und Wissen zu.", [["Daten", "Zeichen ohne Bedeutung"], ["Information", "gedeutete Daten mit Bedeutung"],
      ["Wissen", "verknüpfte Informationen, die man anwenden kann"]], "Von Daten über Information zu Wissen.")
tf("Ein Liniendiagramm eignet sich gut, um die Lieblingsfarben einer Klasse zu vergleichen.", False,
   "Falsch. Farben haben keine Reihenfolge und keinen Zeitverlauf. Ein Säulendiagramm ist besser.")
mc("Was gehört an jede Diagrammachse?", ["eine Beschriftung mit Einheit", "ein Bild", "ein Passwort", "eine Farbe"], 0,
   "Ohne Beschriftung weiß niemand, was gezeigt wird.")
mc("Welche Aussage über Datenvisualisierung stimmt?", ["Die passende Darstellung hängt davon ab, was man zeigen will.",
   "Kreisdiagramme passen immer.", "Diagramme brauchen keine Überschrift.", "Mehr Farben sind immer besser."], 0,
   "Man wählt das Diagramm passend zur Frage.")
calc("In einer Klasse mit 28 Kindern haben 7 ein Haustier. Welcher Bruchteil ist das? Gib ihn als Prozentzahl an.", "25 %",
     "7 von 28 ist ein Viertel, also 25 %.")
mc("Ein Messgerät zeigt 21,4. Was fehlt, damit man es sicher deuten kann?", ["die Einheit und was gemessen wurde",
   "eine zweite Nachkommastelle", "eine Farbe", "nichts"], 0, "21,4 °C oder 21,4 km? Erst mit Einheit und Zusammenhang ist es eine Information.")
multi("Welche Werte haben den Datentyp Datum oder Uhrzeit?", ["14:30", "24.12.2026", "Montag, 7 Uhr", "24 Stück"], [0, 1, 2],
      "„24 Stück“ ist eine Anzahl, also eine Zahl.")
tf("Ein und dieselben Daten können für verschiedene Menschen verschiedene Informationen sein.", True,
   "Richtig. Die Bedeutung hängt vom Wissen und vom Zusammenhang des Empfängers ab.")
mc("Was ist eine Strichliste?", ["eine einfache Art, Häufigkeiten beim Zählen festzuhalten", "eine Programmiersprache",
   "ein Passwortschutz", "ein Diagrammtyp für Zeitverläufe"], 0, "Jeder fünfte Strich wird quer gesetzt, so zählt man schnell.")
cloze("Bei einer Umfrage nennt man die befragten Personen die ___.", [["Stichprobe", "Befragten", "Teilnehmer", "Teilnehmenden"]],
      "Je größer und vielfältiger die Stichprobe, desto aussagekräftiger das Ergebnis.")
tf("Wenn man nur 5 Personen befragt, kann man daraus sicher auf alle Jugendlichen in Deutschland schließen.", False,
   "Falsch. Die Stichprobe ist viel zu klein, um verallgemeinern zu können.")
calc("Eine Klasse hat 24 Kinder. In einem Kreisdiagramm stehen 6 Kinder für einen Kreisausschnitt. Wie viel Grad ist er groß?", "90°",
     "6 von 24 ist ein Viertel, ein Viertel von 360° sind 90°.")
free("Erkläre den Unterschied zwischen Daten und Information an einem eigenen Beispiel.",
     "Daten sind Zeichen ohne Zusammenhang, z. B. „7:45“. Zur Information werden sie, wenn man weiß, was sie bedeuten: "
     "„Der Bus fährt um 7:45 Uhr.“ Erst dann kann man damit etwas anfangen.",
     ["Daten als Zeichen ohne Bedeutung", "Information als gedeutete Daten", "passendes Beispiel"])

# ------------------------------------------------------------------ Tabellenkalkulation (7/8)
topic("tabellen")
mc("Wie heißt die Zelle in Spalte C und Zeile 4?", ["C4", "4C", "C:4", "Zelle 34"], 0,
   "Erst kommt der Buchstabe der Spalte, dann die Nummer der Zeile.")
cloze("In einer Tabellenkalkulation werden Spalten mit ___ und Zeilen mit ___ bezeichnet.", [["Buchstaben"], ["Zahlen", "Ziffern", "Nummern"]],
      "Daraus entsteht die Zelladresse, z. B. B7.")
mc("Womit beginnt eine Formel in einer Tabellenkalkulation?", ["mit einem Gleichheitszeichen =", "mit einem Fragezeichen",
   "mit dem Wort Formel", "mit einer Klammer"], 0, "Ohne = wird der Inhalt nur als Text angezeigt.")
tf("Gibt man in eine Zelle A1+A2 ohne Gleichheitszeichen ein, wird gerechnet.", False,
   "Falsch. Ohne = erkennt das Programm keine Formel und zeigt den Text an.")
match("Ordne jeder Funktion ihre Bedeutung zu.", [["SUMME", "addiert alle Werte"], ["MITTELWERT", "berechnet den Durchschnitt"],
      ["MAX", "sucht den größten Wert"], ["MIN", "sucht den kleinsten Wert"], ["ANZAHL", "zählt die Zellen mit Zahlen"]],
      "Funktionen sparen Tipparbeit und Fehler.")
mc("Was bedeutet der Bereich A1:A5?", ["die Zellen A1, A2, A3, A4 und A5", "nur A1 und A5", "A1 geteilt durch A5",
   "die Spalten A bis E"], 0, "Der Doppelpunkt heißt „bis“.")
mc("Welche Formel addiert die Werte von B2 bis B10?", ["=SUMME(B2:B10)", "=SUMME(B2;B10)", "=B2:B10", "SUMME B2 bis B10"], 0,
   "Mit Semikolon würden nur B2 und B10 addiert.")
for a, b, c in [(4, 7, 9), (12, 5, 3), (8, 8, 2)]:
    calc(f"In A1 steht {a}, in A2 steht {b}, in A3 steht {c}. Was zeigt die Zelle mit =SUMME(A1:A3)?", str(a + b + c),
         f"{a} + {b} + {c} = {a + b + c}.")
calc("In B1 bis B4 stehen 3, 5, 7 und 9. Was ergibt =MITTELWERT(B1:B4)?", "6", "Summe 24, geteilt durch 4 Werte = 6.")
calc("In B1 bis B5 stehen 2, 4, 4, 5 und 10. Was ergibt =MITTELWERT(B1:B5)?", "5", "Summe 25, geteilt durch 5 = 5.")
calc("In C1 bis C4 stehen 12, 31, 7 und 18. Was ergibt =MAX(C1:C4)?", "31", "MAX liefert den größten Wert.")
calc("In C1 bis C4 stehen 12, 31, 7 und 18. Was ergibt =MIN(C1:C4)?", "7", "MIN liefert den kleinsten Wert.")
calc("In A1 steht 6 und in B1 steht 4. Was ergibt =A1*B1+2?", "26", "Punkt vor Strich: 6 · 4 = 24, plus 2 = 26.")
calc("In A1 steht 6 und in B1 steht 4. Was ergibt =A1*(B1+2)?", "36", "Klammer zuerst: 4 + 2 = 6, dann 6 · 6 = 36.")
calc("In A1 steht 20 und in A2 steht 5. Was ergibt =A1/A2-1?", "3", "20 : 5 = 4, minus 1 = 3.")
calc("In A1 steht 3. Was ergibt =A1^2?", "9", "Das Zeichen ^ bedeutet „hoch“: 3² = 9.")
calc("In A1 bis A6 stehen 4, Text, 7, leer, 2, 9. Was ergibt =ANZAHL(A1:A6)?", "4",
     "ANZAHL zählt nur Zellen mit Zahlen: 4, 7, 2 und 9.")
mc("In C2 steht =A2*B2. Man kopiert die Formel nach C3. Was steht dann in C3?", ["=A3*B3", "=A2*B2", "=A2*B3", "=C2*C3"], 0,
   "Relative Bezüge passen sich beim Kopieren an: eine Zeile tiefer, also A3 und B3.")
mc("Was bewirken die Dollarzeichen in $B$1?", ["Der Bezug bleibt beim Kopieren fest (absoluter Bezug).",
   "Der Wert wird in Euro umgerechnet.", "Die Zelle wird gelöscht.", "Die Zelle wird fett."], 0,
   "Ein absoluter Bezug zeigt immer auf dieselbe Zelle, z. B. auf einen festen Preis oder Steuersatz.")
mc("In B1 steht der Preis pro Heft. In A3 bis A10 stehen Mengen. Welche Formel in B3 kann man richtig nach unten kopieren?",
   ["=A3*$B$1", "=A3*B1", "=$A$3*B1", "=A3+B1"], 0, "Die Menge soll mitwandern (relativ), der Preis fest bleiben (absolut).")
tf("Ein relativer Zellbezug verändert sich, wenn man die Formel in eine andere Zeile kopiert.", True,
   "Richtig. Darum kann man eine Formel einfach nach unten ziehen.")
cloze("Ein Bezug wie B4 heißt ___ Bezug, ein Bezug wie $B$4 heißt ___ Bezug.", [["relativer", "relativ"], ["absoluter", "absolut"]],
      "Relativ wandert beim Kopieren mit, absolut bleibt fest.")
mc("Was zeigt die Fehlermeldung #DIV/0!?", ["Es wurde durch null geteilt.", "Die Datei ist kaputt.", "Die Zahl ist zu groß.",
   "Der Drucker fehlt."], 0, "Prüfe die Zelle, durch die geteilt wird. Sie ist leer oder 0.")
mc("Was bedeutet #### in einer Zelle meistens?", ["Die Spalte ist zu schmal für die Zahl.", "Es gibt einen Virus.",
   "Die Zahl ist geheim.", "Die Formel ist falsch."], 0, "Macht man die Spalte breiter, erscheint die Zahl.")
mc("Mit welcher Funktion schreibt man „bestanden“, wenn die Punkte in A2 mindestens 50 sind, sonst „nicht bestanden“?",
   ["=WENN(A2>=50;\"bestanden\";\"nicht bestanden\")", "=SUMME(A2;50)", "=MAX(A2;50)", "=A2=bestanden"], 0,
   "WENN(Bedingung; dann; sonst). Texte stehen in Anführungszeichen.")
calc("In A2 steht 43. Was zeigt =WENN(A2>=50;1;0)?", "0", "43 ist nicht mindestens 50, also gilt der Sonst-Wert 0.")
order("Ordne die Schritte, um ein Diagramm aus einer Tabelle zu erstellen.",
      ["Daten in die Tabelle eintragen", "Datenbereich markieren", "Diagrammtyp auswählen", "Achsen und Titel beschriften",
       "Diagramm prüfen und anpassen"], "Ohne markierte Daten weiß das Programm nicht, was es darstellen soll.")
mc("Lea plant ihr Taschengeld in einer Tabelle. Warum nutzt sie Formeln statt selbst ausgerechneter Zahlen?",
   ["Ändert sich ein Wert, wird alles automatisch neu berechnet.", "Formeln sehen schöner aus.", "Formeln sind bunter.",
    "Ohne Formeln kann man nicht speichern."], 0, "Das ist der größte Vorteil einer Tabellenkalkulation.")
tf("Man kann eine Tabelle nach einer Spalte sortieren, z. B. alphabetisch nach Namen.", True,
   "Richtig. Dabei müssen alle zusammengehörigen Spalten mit sortiert werden, sonst passen die Zeilen nicht mehr.")
mc("Was macht ein Filter in einer Tabelle?", ["Er zeigt nur die Zeilen, die eine Bedingung erfüllen.", "Er löscht alle Daten.",
   "Er färbt die Tabelle.", "Er druckt die Tabelle."], 0, "Gefilterte Zeilen sind nur ausgeblendet, nicht gelöscht.")
short("Wie heißt in einer Tabellenkalkulation das Kästchen, in dem sich eine Spalte und eine Zeile kreuzen?", ["Zelle", "Zellen"],
      "Jede Zelle hat eine Adresse wie D7.")
calc("Wie viele Zellen umfasst der Bereich A1:C4?", "12", "3 Spalten (A, B, C) mal 4 Zeilen = 12 Zellen.")
calc("Wie viele Zellen umfasst der Bereich B2:D3?", "6", "3 Spalten (B, C, D) mal 2 Zeilen = 6 Zellen.")
mc("Welcher Datentyp sollte in einer Notentabelle in der Spalte „Datum der Arbeit“ stehen?", ["Datum", "Text", "Wahrheitswert", "Bild"], 0,
   "Als Datum kann man danach sortieren und damit rechnen.")
calc("Mia notiert: Woche 1: 12 €, Woche 2: 8 €, Woche 3: 15 € Ausgaben. In D1 steht =SUMME(A1:C1). Was zeigt D1?", "35 €",
     "12 + 8 + 15 = 35.")
calc("In A1 steht der Preis 2,50 € und in B1 die Menge 4. Was ergibt =A1*B1?", "10 €", "2,50 · 4 = 10.")
mc("Welche Formel berechnet, wie viel Prozent 18 von 24 sind, wenn 18 in A1 und 24 in B1 steht (Zelle als Prozent formatiert)?",
   ["=A1/B1", "=A1*B1", "=B1/A1", "=A1-B1"], 0, "Anteil = Teil geteilt durch Ganzes. 18 : 24 = 0,75 = 75 %.")
tf("Gibt man in eine Zelle 07743 als Zahl ein, kann die führende Null verschwinden.", True,
   "Richtig. Als Zahl ist 07743 dasselbe wie 7743. Postleitzahlen speichert man daher als Text.")
multi("Wofür kann man eine Tabellenkalkulation im Alltag sinnvoll nutzen?", ["Taschengeld planen", "Messwerte im Physikunterricht auswerten",
      "Noten berechnen", "Eine Geburtstagstorte backen"], [0, 1, 2], "Überall, wo Daten gesammelt und berechnet werden.")
mc("Welcher Diagrammtyp passt zu einer Tabelle „Monat – Temperatur“?", ["Liniendiagramm", "Kreisdiagramm", "keiner",
   "Organigramm"], 0, "Monate haben eine zeitliche Reihenfolge.")
mc("Jonas zieht die Formel =A1+B1 aus C1 nach rechts nach D1. Was steht in D1?", ["=B1+C1", "=A1+B1", "=A2+B2", "=A1+C1"], 0,
   "Beim Kopieren nach rechts wandern die Spaltenbuchstaben um eins weiter.")
mc("Was ist ein gemischter Bezug wie $A1?", ["Die Spalte bleibt fest, die Zeile wandert mit.", "Beide bleiben fest.",
   "Beide wandern mit.", "Das ist ein Fehler."], 0, "Das $ steht genau vor dem Teil, der fest bleibt.")
cloze("Die Formel =SUMME(A1:A4) addiert die Zellen A1 ___ A4.", [["bis"]], "Der Doppelpunkt beschreibt einen Bereich.")
calc("In A1 bis A3 stehen 10, 20 und 30. In B1 steht =A1*2 und wird nach B3 kopiert. Was steht in B3?", "60",
     "In B3 steht dann =A3*2, also 30 · 2 = 60.")
free("Erkläre, wann man in einer Tabellenkalkulation einen absoluten Bezug braucht. Nenne ein Beispiel.",
     "Einen absoluten Bezug braucht man, wenn sich alle Formeln auf dieselbe Zelle beziehen sollen, auch nach dem Kopieren. "
     "Beispiel: Der Preis eines Tickets steht in B1. In jeder Zeile wird die Anzahl mit dem Preis multipliziert: =A3*$B$1.",
     ["fester Bezug beim Kopieren", "Dollarzeichen genannt", "passendes Beispiel"])

# ------------------------------------------------------------------ Digitale Medien: Formate, Codierung, Kompression (7/8)
topic("medien")
match("Ordne jedem Dateiformat die Medienart zu.", [[".png", "Bild"], [".wav", "Audio"], [".mp4", "Video"], [".txt", "Text"]],
      "Die Endung verrät, wie die Daten codiert sind.")
mc("Was bedeutet Datenkompression?", ["Daten so codieren, dass sie weniger Speicher brauchen", "Daten löschen",
   "Daten verschlüsseln", "Daten ausdrucken"], 0, "Kleinere Dateien lassen sich schneller übertragen und sparen Speicher.")
match("Ordne zu: verlustfrei oder verlustbehaftet?", [["ZIP-Archiv", "verlustfrei"], ["JPEG-Foto", "verlustbehaftet"]],
      "Verlustfrei: Das Original lässt sich genau wiederherstellen. Verlustbehaftet: Details gehen verloren.")
tf("Bei verlustbehafteter Kompression lassen sich die Originaldaten exakt wiederherstellen.", False,
   "Falsch. Es werden Details weggelassen, die man kaum wahrnimmt. Sie sind danach weg.")
mc("Warum werden Fotos oft im JPEG-Format gespeichert?", ["Die Dateien sind klein, und die Verluste fallen kaum auf.",
   "JPEG ist immer verlustfrei.", "JPEG kann nur Schwarzweiß.", "JPEG speichert auch Töne."], 0,
   "Für Fotos ist JPEG ein guter Kompromiss aus Qualität und Größe.")
mc("Welches Format eignet sich für eine Grafik mit Text und scharfen Kanten, z. B. ein Logo?", ["PNG oder SVG", "MP3", "WAV", "JPEG mit starker Kompression"], 0,
   "PNG ist verlustfrei, SVG ist eine Vektorgrafik. Beide halten Kanten scharf.")
mc("Was ist eine Vektorgrafik?", ["eine Grafik, die aus geometrischen Formen beschrieben wird und sich verlustfrei vergrößern lässt",
   "ein Foto aus vielen Pixeln", "eine Tondatei", "ein Video"], 0, "Vektorgrafiken speichern Linien und Formen statt einzelner Pixel.")
tf("Eine Vektorgrafik wird beim starken Vergrößern pixelig.", False, "Falsch. Sie wird neu berechnet und bleibt scharf.")
mc("Was ist ein einfaches Beispiel für verlustfreie Kompression?", ["AAAAABBB wird zu 5A3B", "Ein Foto wird unscharf gespeichert",
   "Leise Töne werden weggelassen", "Ein Video wird kleiner dargestellt"], 0,
   "Das ist die Lauflängencodierung: Wiederholungen werden gezählt statt einzeln gespeichert.")
short("Codiere mit Lauflängencodierung (Anzahl, dann Zeichen): WWWWSSSW", ["4W3S1W", "4W 3S 1W", "4W3SW"],
      "4 mal W, 3 mal S, 1 mal W.")
calc("Wie viele Zeichen hat der Text, der mit der Lauflängencodierung „3A2B4C“ beschrieben wird?", "9",
     "3 + 2 + 4 = 9 Zeichen: AAABBCCCC.")
short("Decodiere die Lauflängencodierung 2X3O1X.", ["XXOOOX"], "2 mal X, 3 mal O, 1 mal X.")
mc("Was ist Streaming?", ["Medien werden während der Übertragung abgespielt, ohne vorher ganz geladen zu sein.",
   "Eine Datei wird vollständig heruntergeladen und dann abgespielt.", "Ein Kabel für Musik.", "Ein Bildformat."], 0,
   "Beim Streaming werden laufend kleine Teile nachgeladen. Ohne Verbindung stoppt die Wiedergabe.")
tf("Beim Streaming wird die Qualität oft automatisch an die Geschwindigkeit der Internetverbindung angepasst.", True,
   "Richtig. Bei langsamer Verbindung wird eine stärker komprimierte Version gesendet.")
mc("Was gibt die Bitrate bei Audio oder Video an?", ["wie viele Bit pro Sekunde gespeichert oder übertragen werden",
   "wie laut der Ton ist", "wie lang das Video ist", "wie viele Farben das Bild hat"], 0,
   "Höhere Bitrate bedeutet meist bessere Qualität, aber größere Dateien.")
calc("Ein Lied ist 4 Minuten lang und hat eine Bitrate von 128 kbit/s. Wie viele kbit braucht es? (ohne Tausenderpunkt)", "30720 kbit",
     "4 min = 240 s. 240 · 128 = 30720 kbit.", "Rechne zuerst die Minuten in Sekunden um.")
calc("Ein Podcast-Ausschnitt ist 10 Sekunden lang, Bitrate 64 kbit/s. Wie viele kbit sind das?", "640 kbit", "10 · 64 = 640 kbit.")
calc("Eine Videodatei ist 600 MB groß und wird mit 5 MB pro Sekunde geladen. Wie viele Sekunden dauert das?", "120 s",
     "600 : 5 = 120 Sekunden, also 2 Minuten.")
calc("Ein Video hat 25 Bilder pro Sekunde. Wie viele Einzelbilder hat ein Clip von 8 Sekunden?", "200", "25 · 8 = 200 Bilder.")
calc("Ein Foto ist 4 MB groß. Wie viele dieser Fotos passen auf einen Speicher mit 64 GB? (1 GB = 1000 MB, ohne Tausenderpunkt)", "16000",
     "64 GB = 64000 MB. 64000 : 4 = 16000 Fotos.")
mc("Warum ruckelt ein Video, wenn es nur 5 Bilder pro Sekunde zeigt?", ["Das Auge erkennt die Einzelbilder, die Bewegung wirkt nicht flüssig.",
   "Weil der Ton fehlt.", "Weil es zu viele Farben hat.", "Weil es im Querformat ist."], 0,
   "Ab etwa 24 Bildern pro Sekunde nehmen wir eine flüssige Bewegung wahr.")
mc("Was bedeutet Codierung?", ["Informationen nach einer festen Regel in Zeichen umwandeln", "Daten löschen",
   "Ein Gerät ausschalten", "Ein Bild ausdrucken"], 0, "Beispiele: Morsecode, Binärcode, ASCII für Buchstaben.")
calc("Im ASCII-Code hat „A“ die Nummer 65. Welche Nummer hat „C“?", "67", "Die Buchstaben folgen aufeinander: A = 65, B = 66, C = 67.")
calc("Wie viele Bit braucht ein Text mit 20 Zeichen, wenn jedes Zeichen mit 8 Bit codiert wird?", "160 Bit", "20 · 8 = 160 Bit.")
order("Ordne die Schritte bei der Planung eines Podcasts.", ["Thema und Zielgruppe festlegen", "Inhalte recherchieren",
      "Ablauf und Text planen", "Aufnehmen", "Schneiden und bearbeiten", "Veröffentlichen"],
      "Gute Planung vor der Aufnahme spart viel Arbeit beim Schneiden.")
order("Ordne die Schritte bei der Produktion eines kurzen Erklärvideos.", ["Idee und Ziel klären", "Storyboard zeichnen",
      "Szenen filmen", "Video schneiden und vertonen", "Video prüfen und exportieren"],
      "Das Storyboard legt Bild für Bild fest, was gezeigt wird.")
mc("Was ist ein Storyboard?", ["eine Skizzenfolge, die die Szenen eines Videos plant", "ein Schreibtisch", "ein Musikformat",
   "ein Mikrofon"], 0, "Ähnlich wie ein Comic zeigt es, welche Einstellung wann kommt.")
mc("Was ist ein Blog?", ["eine Webseite mit regelmäßigen Beiträgen, meist mit dem neuesten oben", "eine Tondatei", "ein Datenkabel",
   "ein Diagramm"], 0, "Blog kommt von Weblog, einer Art Online-Tagebuch.")
match("Ordne jedem Medienprodukt seine Hauptform zu.", [["Podcast", "Audio"], ["Blog", "Text mit Bildern"], ["Erklärvideo", "Bewegtbild mit Ton"]],
      "Je nach Zielgruppe und Thema passt ein anderes Format.")
mc("Was bedeutet „exportieren“ bei einem Videoschnittprogramm?", ["das fertige Projekt als abspielbare Datei speichern",
   "das Programm löschen", "die Kamera ausschalten", "Musik herunterladen"], 0, "Erst der Export erzeugt z. B. eine MP4-Datei zum Teilen.")
tf("Eine Datei im WAV-Format ist meist größer als dasselbe Lied im MP3-Format.", True,
   "Richtig. WAV ist meist unkomprimiert, MP3 verlustbehaftet komprimiert.")
mc("Warum komprimiert man Videos vor dem Hochladen?", ["Damit sie schneller übertragen werden und weniger Speicher brauchen.",
   "Damit sie länger werden.", "Damit der Ton lauter wird.", "Das ist verboten."], 0, "Unkomprimierte Videos wären riesig.")
cloze("Ein Programm, das Audio oder Video codiert und wieder decodiert, heißt ___.", [["Codec", "Kodek", "Codecs"]],
      "Codec ist zusammengesetzt aus coder und decoder.")
mc("Welche Angabe beschreibt die Auflösung eines Videos?", ["1920 × 1080 Pixel", "128 kbit/s", "44 Minuten", "MP3"], 0,
   "Breite mal Höhe in Pixeln. Die Bitrate ist eine andere Angabe.")
calc("Ein Bild in 1920 × 1080 Pixeln: Wie viele Pixel hat es? (ohne Tausenderpunkt)", "2073600", "1920 · 1080 = 2073600 Pixel, also rund 2 Megapixel.")
mc("Was bedeutet „Barrierefreiheit“ bei einem Video?", ["Alle Menschen, auch mit Seh- oder Hörbeeinträchtigung, können es nutzen.",
   "Das Video hat keine Werbung.", "Das Video ist kostenlos.", "Das Video ist kurz."], 0,
   "Untertitel, Audiodeskription und klare Sprache machen Medien zugänglicher.")
multi("Was macht ein Video barrierefreier?", ["Untertitel", "gute Kontraste bei eingeblendetem Text", "deutliche Aussprache",
      "sehr schnelle Schnitte mit Blitzeffekten"], [0, 1, 2], "Blitzeffekte können sogar gefährlich sein, z. B. für Menschen mit Epilepsie.")
short("Wie nennt man den kurzen Beschreibungstext eines Bildes, den Vorleseprogramme für blinde Menschen vorlesen?",
      ["Alternativtext", "Alt-Text", "Alttext", "Bildbeschreibung", "Alternativ-Text"],
      "Der Alternativtext beschreibt, was auf dem Bild zu sehen ist.")
tf("Eine sehr hohe Bitrate ist für jedes Video sinnvoll, auch wenn es nur auf dem Handy geschaut wird.", False,
   "Falsch. Sie verbraucht viel Datenvolumen, ohne dass man auf dem kleinen Bildschirm einen Unterschied sieht.")
mc("Welches Format eignet sich am besten, um ein fertiges Referat so weiterzugeben, dass es überall gleich aussieht?",
   [".pdf", ".mp3", ".zip", ".wav"], 0, "PDF bewahrt das Layout auf allen Geräten.")
mc("Was macht ein ZIP-Programm?", ["Es packt Dateien verlustfrei in ein kleineres Archiv.", "Es verschlechtert Fotos.",
   "Es spielt Musik.", "Es löscht Dateien."], 0, "Beim Entpacken erhält man die Dateien genau wieder.")
tf("Streaming verbraucht Energie, weil Rechenzentren und Netze dafür Strom brauchen.", True,
   "Richtig. Geringere Auflösung, wenn sie reicht, spart Daten und Energie.")
free("Erkläre den Unterschied zwischen verlustfreier und verlustbehafteter Kompression mit je einem Beispiel.",
     "Bei verlustfreier Kompression kann man das Original genau wiederherstellen, z. B. bei einem ZIP-Archiv oder einem PNG. "
     "Bei verlustbehafteter Kompression werden Details weggelassen, die man kaum bemerkt, z. B. bei JPEG-Fotos oder MP3-Musik.",
     ["verlustfrei: Original genau wiederherstellbar + Beispiel", "verlustbehaftet: Details gehen verloren + Beispiel"])

# ------------------------------------------------------------------ Urheberrecht, Recht am eigenen Bild, Barrierefreiheit (7/8)
topic("recht")
mc("Wann ist ein selbst gemaltes Bild urheberrechtlich geschützt?", ["automatisch mit der Entstehung", "erst nach einer Anmeldung beim Amt",
   "nur mit einem ©-Zeichen", "nur wenn es verkauft wird"], 0,
   "In Deutschland entsteht das Urheberrecht von selbst, wenn ein eigenes Werk geschaffen wird.")
tf("Ein Foto aus dem Internet darf man ohne Erlaubnis auf der eigenen Webseite veröffentlichen, wenn man die Quelle nennt.", False,
   "Falsch. Die Quelle zu nennen ersetzt nicht die Erlaubnis. Man braucht die Zustimmung oder eine passende Lizenz.")
mc("Wie lange ist ein Werk in Deutschland nach dem Tod des Urhebers geschützt?", ["70 Jahre", "5 Jahre", "10 Jahre", "für immer"], 0,
   "Danach ist es gemeinfrei und darf von allen genutzt werden.")
short("Wie nennt man Werke, deren Urheberrecht abgelaufen ist, sodass alle sie frei nutzen dürfen?", ["gemeinfrei", "gemeinfreie Werke", "Gemeinfreiheit"],
      "Zum Beispiel Gedichte von Goethe oder Musik von Mozart. Neue Aufnahmen davon können aber wieder geschützt sein.")
calc("Eine Dichterin starb 1950. Ab welchem Jahr sind ihre Werke gemeinfrei? (Schutz endet 70 Jahre nach dem Todesjahr, am 1. Januar des Folgejahres)", "2021",
     "1950 + 70 = 2020. Der Schutz endet am Ende des Jahres 2020, ab 1. Januar 2021 ist das Werk gemeinfrei.")
mc("Was ist eine Creative-Commons-Lizenz?", ["eine Erlaubnis des Urhebers, das Werk unter bestimmten Bedingungen zu nutzen",
   "eine Strafe", "ein Bildformat", "ein Kopierschutz"], 0, "CC-Lizenzen machen klar, was man mit einem Werk tun darf.")
match("Ordne die Creative-Commons-Kürzel ihrer Bedeutung zu.",
      [["BY", "Namen des Urhebers nennen"], ["NC", "nicht kommerziell nutzen"], ["ND", "nicht verändern"], ["SA", "unter gleichen Bedingungen weitergeben"]],
      "BY = by (von), NC = non commercial, ND = no derivatives, SA = share alike.")
mc("Ein Bild steht unter CC BY-ND. Darf Ben es für sein Referat zuschneiden und Text hineinschreiben?",
   ["Nein, ND verbietet Veränderungen.", "Ja, immer.", "Ja, wenn er es nicht verkauft.", "Nur in Schwarzweiß."], 0,
   "ND heißt no derivatives: Das Werk darf nur unverändert genutzt werden.")
mc("Ein Foto steht unter CC0. Was bedeutet das?", ["Der Urheber verzichtet auf seine Rechte, man darf es frei nutzen.",
   "Man darf es gar nicht nutzen.", "Es kostet 0 Euro, aber man muss fragen.", "Es ist ein Fehler."], 0,
   "CC0 kommt der Gemeinfreiheit sehr nahe.")
mc("Was gehört zu einer vollständigen Bildquelle nach der TULLU-Regel?", ["Titel, Urheber, Lizenz, Link zur Lizenz, Ursprungsort",
   "nur der Dateiname", "nur das Datum", "nur „aus dem Internet“"], 0,
   "TULLU: Titel, Urheber, Lizenz, Lizenz-Link, Ursprungsort.")
tf("„Quelle: Internet“ ist eine ausreichende Quellenangabe.", False,
   "Falsch. Man muss genau angeben, von welcher Seite und von wem das Material stammt.")
mc("Was regelt das Recht am eigenen Bild?", ["Jeder darf selbst entscheiden, ob Fotos von ihm veröffentlicht werden.",
   "Jeder darf alle Fotos verbreiten.", "Nur Profis dürfen fotografieren.", "Fotos dürfen nie gemacht werden."], 0,
   "Bevor man ein Foto einer Person postet, braucht man ihre Erlaubnis, bei Kindern auch die der Eltern.")
tf("Mia darf ein lustiges Foto von Jonas in die Klassengruppe stellen, ohne ihn zu fragen.", False,
   "Falsch. Jonas hat das Recht am eigenen Bild. Ohne seine Zustimmung darf es nicht verbreitet werden.")
mc("Lea filmt heimlich eine Lehrerin im Unterricht und stellt das Video online. Was trifft zu?",
   ["Das verletzt Persönlichkeitsrechte und ist verboten.", "Das ist erlaubt, weil es in der Schule war.",
    "Das ist erlaubt, wenn das Video kurz ist.", "Das ist erlaubt, wenn es lustig ist."], 0,
   "Heimliche Aufnahmen und ihre Verbreitung verletzen das Persönlichkeitsrecht und können strafbar sein.")
mc("Was ist ein Zitat im rechtlichen Sinn?", ["eine kurze, gekennzeichnete Übernahme mit Quelle, um sich damit auseinanderzusetzen",
   "das Kopieren eines ganzen Buches", "ein Text ohne Quelle", "ein eigener Text"], 0,
   "Das Zitatrecht erlaubt kurze Auszüge, wenn man sich damit befasst und die Quelle nennt.")
mc("Wie nennt man es, wenn jemand fremde Texte als eigene ausgibt?", ["Plagiat", "Zitat", "Lizenz", "Backup"], 0,
   "Ein Plagiat ist unfair und kann in der Schule als Täuschung gewertet werden.")
multi("Was sollte man bei einem eigenen Video für eine Plattform beachten?", ["Musik nur mit passender Lizenz verwenden",
      "Personen im Bild vorher um Erlaubnis fragen", "Quellen für fremdes Material angeben", "Fremde Logos beliebig verändern"],
      [0, 1, 2], "Auch Hintergrundmusik ist urheberrechtlich geschützt.")
tf("Ein Lied ist nicht mehr geschützt, nur weil man es selbst gekauft hat.", True,
   "Richtig. Beim Kauf erhält man ein Recht zum privaten Hören, nicht zum Veröffentlichen in eigenen Videos.")
mc("Was ist ein Nutzungsrecht?", ["die Erlaubnis, ein Werk auf eine bestimmte Art zu verwenden", "das Recht, ein Werk zu erfinden",
   "das Eigentum am Computer", "eine Strafe"], 0, "Der Urheber kann anderen Nutzungsrechte einräumen, z. B. über eine Lizenz.")
cloze("Wer ein Werk geschaffen hat, ist sein ___. Er entscheidet, wer es ___ darf.", [["Urheber", "Urheberin"],
      ["nutzen", "verwenden", "veröffentlichen", "benutzen"]], "Das Urheberrecht schützt die Schöpfer von Texten, Bildern, Musik und Software.")
multi("Was ist urheberrechtlich geschützt?", ["ein selbst geschriebenes Gedicht", "ein selbst gedrehtes Video", "ein Computerprogramm",
      "eine reine Tatsache wie „Erfurt ist die Hauptstadt Thüringens“"], [0, 1, 2],
      "Tatsachen und Ideen sind nicht geschützt, nur ihre konkrete Gestaltung.")
mc("Wann darf ein Foto einer großen Menschenmenge bei einem Stadtfest ohne Einzelerlaubnis gezeigt werden?",
   ["wenn die Menge als Ganzes im Mittelpunkt steht und niemand einzeln herausgehoben ist", "nie", "immer, auch Nahaufnahmen",
    "nur nachts"], 0, "Bei Versammlungen und Menschenmengen gibt es Ausnahmen, aber nicht für Nahaufnahmen einzelner Personen.")
mc("Was bedeutet „kommerziell“?", ["mit dem Ziel, Geld zu verdienen", "für die Schule", "für Freunde", "kostenlos"], 0,
   "NC-Lizenzen verbieten genau diese Nutzung.")
tf("Bei CC BY muss man den Namen des Urhebers nennen.", True, "Richtig. BY bedeutet: Namensnennung ist Pflicht.")
order("Ordne die Schritte, um ein fremdes Bild korrekt in einer Präsentation zu verwenden.",
      ["Bild mit passender Lizenz suchen", "Lizenzbedingungen prüfen", "Bild einfügen", "Quelle mit Urheber und Lizenz angeben"],
      "Ohne passende Lizenz darf man das Bild gar nicht erst einfügen.")
mc("Was ist ein Meme im Hinblick auf das Urheberrecht?", ["Es nutzt oft fremde Bilder, deshalb kann das Teilen rechtlich heikel sein.",
   "Memes sind immer frei.", "Memes sind immer verboten.", "Memes haben nichts mit Bildern zu tun."], 0,
   "Für Parodien gibt es Ausnahmen, aber nicht für jede Nutzung. Im Zweifel eigene Bilder verwenden.")
mc("Warum soll man bei eigenen Medienprodukten auf diskriminierungsfreie Sprache und Bilder achten?",
   ["Damit niemand wegen Herkunft, Geschlecht, Aussehen oder Behinderung herabgesetzt wird.", "Damit die Datei kleiner wird.",
    "Weil es schneller lädt.", "Das spielt keine Rolle."], 0, "Medien wirken auf viele Menschen. Wer veröffentlicht, trägt Verantwortung.")
mc("Was ist Barrierefreiheit im Internet?", ["Webseiten und Medien so gestalten, dass alle Menschen sie nutzen können",
   "Webseiten ohne Passwort", "Webseiten ohne Werbung", "Webseiten nur für Erwachsene"], 0,
   "Dazu gehören Alternativtexte, gute Kontraste, Untertitel und einfache Sprache.")
multi("Was hilft Menschen mit Sehbeeinträchtigung auf einer Webseite?", ["Alternativtexte für Bilder", "starker Kontrast zwischen Text und Hintergrund",
      "vergrößerbare Schrift", "hellgraue Schrift auf weißem Hintergrund"], [0, 1, 2],
      "Hellgrau auf Weiß ist für viele kaum lesbar.")
mc("Was ist „Leichte Sprache“?", ["eine Form mit kurzen Sätzen und einfachen Wörtern, damit mehr Menschen den Text verstehen",
   "Sprache ohne Grammatik", "eine Programmiersprache", "Jugendsprache"], 0, "Sie hilft z. B. Menschen mit Lernschwierigkeiten.")
tf("Untertitel helfen nicht nur gehörlosen Menschen, sondern auch allen, die ein Video ohne Ton schauen.", True,
   "Richtig. Barrierefreiheit nützt oft vielen.")
mc("Was sollte man tun, wenn man unsicher ist, ob man ein Bild verwenden darf?", ["ein eigenes Bild machen oder ein klar lizenziertes Bild nehmen",
   "es trotzdem verwenden", "das Bild leicht verändern", "den Dateinamen ändern"], 0,
   "Ein leicht verändertes Bild bleibt trotzdem fremdes Material.")
tf("Wer fremde Texte abschreibt und nur ein paar Wörter ändert, hat ein eigenes Werk geschaffen.", False,
   "Falsch. Das ist eine Bearbeitung des fremden Textes und ohne Erlaubnis nicht zulässig, bei einer Abgabe sogar ein Plagiat.")
match("Ordne jedem Recht zu, was es schützt.", [["Urheberrecht", "schützt geistige Werke"], ["Recht am eigenen Bild", "schützt Abgebildete"],
      ["Datenschutz", "schützt persönliche Daten"]], "Drei verschiedene Rechte, die man beim Veröffentlichen beachten muss.")
mc("Was gilt für Screenshots von fremden Webseiten in einem eigenen Video?", ["Sie können geschütztes Material enthalten, man braucht eine Erlaubnis oder ein Zitatrecht.",
   "Screenshots sind immer frei.", "Screenshots sind immer gemeinfrei.", "Screenshots darf nur die Polizei machen."], 0,
   "Ein Screenshot ist eine Kopie. Was darauf geschützt ist, bleibt geschützt.")
cloze("Das Zeichen © steht für ___.", [["Copyright", "Urheberrecht"]], "Es ist ein Hinweis, in Deutschland aber keine Voraussetzung für den Schutz.")
mc("Was ist ein Impressum auf einer Webseite?", ["die Angabe, wer für die Seite verantwortlich ist", "ein Werbebanner", "ein Passwort",
   "eine Bildergalerie"], 0, "Bei geschäftlichen Seiten ist es Pflicht. Es hilft auch, die Glaubwürdigkeit zu prüfen.")
tf("Man darf ein Foto von einem Plakat im öffentlichen Raum ohne Bedenken in jedem Fall verkaufen.", False,
   "Falsch. Das Plakat selbst ist ein geschütztes Werk. Fotografieren ist oft erlaubt, das Verkaufen nicht ohne Weiteres.")
mc("Jonas will einen Podcast über ein Buch machen. Was darf er?", ["kurze Stellen zitieren und darüber sprechen",
   "das ganze Buch vorlesen und veröffentlichen", "das Cover als eigenes Werk ausgeben", "den Namen der Autorin weglassen und so tun, als sei es seine Idee"],
   0, "Kurze Zitate mit Quelle sind erlaubt, wenn er sich inhaltlich damit auseinandersetzt.")
mc("Was ist eine Abmahnung?", ["eine kostenpflichtige Aufforderung, eine Rechtsverletzung zu beenden", "ein Lob",
   "eine Lizenz", "eine Datei"], 0, "Wer fremde Werke unerlaubt nutzt, kann teure Abmahnungen bekommen.")
tf("Eigene Fotos von der Natur darf man selbst unter eine Creative-Commons-Lizenz stellen.", True,
   "Richtig. Als Urheber entscheidest du, wer sie wie nutzen darf.")
mc("Woran erkennt man oft, ob ein Bild aus einer Bildersuche frei verwendet werden darf?", ["an einer angegebenen Lizenz auf der Ursprungsseite",
   "daran, dass es in der Suche erscheint", "an der Bildgröße", "an der Farbe"], 0,
   "Dass ein Bild gefunden wird, sagt nichts über die Erlaubnis aus.")
multi("Welche Angaben gehören in eine Quellenangabe für eine Webseite?", ["Titel der Seite", "Autor oder Herausgeber", "genaue Adresse (URL)",
      "Datum des Abrufs", "Lieblingsfarbe des Autors"], [0, 1, 2, 3], "Mit dem Abrufdatum sieht man, wann die Seite so aussah.")
mc("Was ist ethisch problematisch an einem Video, das sich über einen Mitschüler lustig macht?", ["Es kann ihn verletzen und bloßstellen.",
   "Es ist zu kurz.", "Es hat zu wenig Klicks.", "Nichts."], 0, "Auch wenn es als Spaß gemeint ist, kann es Mobbing sein.")
cloze("Wenn das Urheberrecht abgelaufen ist, ist ein Werk ___.", [["gemeinfrei"]], "Beispiel: Märchen der Brüder Grimm in ihrer Originalfassung.")
tf("Die Melodie eines Volkslieds aus dem 18. Jahrhundert ist heute gemeinfrei.", True,
   "Richtig. Der Komponist ist seit über 70 Jahren tot. Eine moderne Aufnahme kann aber trotzdem geschützt sein.")
free("Mia möchte für ihr Schulvideo ein Foto ihrer Freundin und ein Lied aus den Charts verwenden. Was muss sie beachten?",
     "Für das Foto braucht sie die Erlaubnis der Freundin (Recht am eigenen Bild), bei Kindern auch der Eltern. Das Lied ist "
     "urheberrechtlich geschützt. Sie darf es ohne Lizenz nicht verwenden und sollte lieber frei lizenzierte Musik nehmen und die Quelle angeben.",
     ["Erlaubnis der Freundin / Recht am eigenen Bild", "Lied geschützt, Lizenz nötig oder freie Musik", "Quellenangabe"])

# ------------------------------------------------------------------ Social Media (7/8)
topic("social")
mc("Was bedeutet „user generated content“?", ["Inhalte, die von den Nutzerinnen und Nutzern selbst erstellt werden",
   "Inhalte von Fernsehsendern", "Werbung der Plattform", "Programmcode"], 0,
   "Auf Social Media stammen die meisten Inhalte von den Nutzenden selbst: Fotos, Videos, Kommentare.")
mc("Wie verdienen viele kostenlose Social-Media-Plattformen Geld?", ["mit Werbung, die auf Nutzerdaten zugeschnitten ist",
   "gar nicht", "nur mit Spenden", "mit dem Verkauf von Handys"], 0,
   "„Wenn du nichts bezahlst, bist du nicht der Kunde, sondern das Produkt.“ Die Aufmerksamkeit der Nutzer wird an Werbekunden verkauft.")
mc("Was bestimmt, welche Beiträge in deinem Feed zuerst erscheinen?", ["ein Algorithmus, der dein bisheriges Verhalten auswertet",
   "der Zufall", "deine Lehrerin", "die Uhrzeit allein"], 0,
   "Der Algorithmus zeigt bevorzugt, was dich wahrscheinlich lange auf der Plattform hält.")
short("Wie nennt man den Effekt, wenn einem Algorithmen vor allem Inhalte zeigen, die zur eigenen Meinung passen?",
      ["Filterblase", "Echokammer", "Filter-Blase", "Filterbubble", "Filter Bubble"],
      "In einer Filterblase sieht man andere Sichtweisen kaum noch.")
mc("Warum gibt es Endlos-Scrollen und Push-Benachrichtigungen?", ["um Nutzende möglichst lange auf der Plattform zu halten",
   "um Akku zu sparen", "um die Hausaufgaben zu erledigen", "um Daten zu löschen"], 0,
   "Mehr Zeit auf der Plattform bedeutet mehr Werbung und mehr Daten.")
multi("Welche Funktionen sollen die Nutzerbindung erhöhen?", ["automatisch startendes nächstes Video", "Serien-Belohnungen für tägliche Nutzung",
      "ständige Benachrichtigungen", "eine Funktion zum Begrenzen der Bildschirmzeit"], [0, 1, 2],
      "Bildschirmzeit-Limits helfen dagegen, die eigene Nutzung zu steuern.")
mc("Was ist eine Influencerin oder ein Influencer?", ["eine Person, die mit vielen Followern Meinungen und Kaufentscheidungen beeinflusst",
   "ein Computervirus", "eine Lehrkraft", "eine Suchmaschine"], 0, "Viele verdienen Geld, indem sie Produkte zeigen.")
tf("Bezahlte Werbung von Influencern muss als Werbung oder Anzeige gekennzeichnet werden.", True,
   "Richtig. Schleichwerbung ist verboten. Achte auf Hinweise wie „Werbung“ oder „Anzeige“.")
mc("Ein Influencer schwärmt von einem Produkt und hat einen Rabattcode. Was solltest du dir fragen?",
   ["Bekommt er Geld dafür und ist die Meinung deshalb nicht unabhängig?", "Wie viele Follower habe ich?", "Ist das Video lang genug?",
    "Welche Farbe hat sein Pullover?"], 0, "Rabattcodes zeigen meist, dass er an jedem Verkauf mitverdient.")
mc("Was ist Identitätsdiebstahl?", ["Jemand gibt sich mit deinen Daten oder Fotos online als du aus.", "Jemand leiht sich dein Fahrrad.",
   "Du vergisst dein Passwort.", "Du änderst dein Profilbild."], 0, "Darum sollte man wenige persönliche Daten öffentlich zeigen.")
multi("Welche Risiken gibt es bei Social Media?", ["Cybermobbing", "Abhängigkeit durch übermäßige Nutzung", "gefährliche Challenges",
      "unrealistische Körperbilder durch Filter"], [0, 1, 2, 3], "Alle vier sind echte Risiken. Wer sie kennt, kann sich besser schützen.")
multi("Welche Chancen bietet Social Media?", ["Kontakt mit Freunden halten", "Gleichgesinnte für ein Hobby finden", "sich informieren und unterhalten",
      "garantiert immer wahre Informationen"], [0, 1, 2], "Informationen auf Social Media muss man aber immer prüfen.")
mc("Warum sehen viele Fotos auf Social Media perfekter aus als die Wirklichkeit?", ["Sie werden ausgewählt, bearbeitet und mit Filtern verändert.",
   "Kameras zeigen immer die Wahrheit.", "Die Menschen sind dort alle perfekt.", "Weil das Internet schneller ist."], 0,
   "Man sieht nur ausgewählte, oft bearbeitete Momente. Das kann das eigene Selbstbild belasten.")
mc("Was ist Cybermobbing?", ["wiederholtes Beleidigen, Bloßstellen oder Ausgrenzen über digitale Medien", "ein Computerspiel",
   "ein Streit, der einmal vorkommt und gelöst wird", "eine Werbeform"], 0,
   "Cybermobbing kann rund um die Uhr passieren und erreicht viele Zuschauer.")
order("Was ist eine sinnvolle Reihenfolge, wenn du online gemobbt wirst?", ["nicht zurückbeleidigen", "Beweise sichern (Screenshots)",
      "Person blockieren und melden", "einer Vertrauensperson davon erzählen"],
      "Hilfe holen ist wichtig. Eltern, Lehrkräfte und Beratungsstellen unterstützen dich.")
mc("Was bedeutet Cybergrooming?", ["Erwachsene erschleichen sich online das Vertrauen von Kindern, um sie zu missbrauchen",
   "Haare online schneiden lassen", "ein Spiel", "ein Datenformat"], 0,
   "Warnzeichen: Jemand will Geheimnisse, Fotos oder ein Treffen. Sofort Erwachsenen Bescheid geben.")
tf("Wenn jemand im Chat sehr nett ist, kann man ihm ohne Bedenken private Fotos schicken.", False,
   "Falsch. Man weiß nie sicher, wer dahintersteckt. Private Fotos können missbraucht werden.")
mc("Was ist eine Fake News?", ["eine absichtlich falsche Nachricht, die wie eine echte aussieht", "eine sehr alte Nachricht",
   "eine Nachricht mit Rechtschreibfehlern", "eine Werbeanzeige"], 0, "Fake News sollen täuschen, oft um Stimmung zu machen oder Klicks zu bekommen.")
multi("Woran kann man eine Fake News erkennen?", ["reißerische Überschrift mit vielen Ausrufezeichen", "keine nachprüfbare Quelle",
      "keine andere seriöse Seite berichtet darüber", "viele Menschen haben sie geteilt"], [0, 1, 2],
      "Wie oft etwas geteilt wurde, sagt nichts über die Wahrheit.")
order("Ordne die Schritte, um eine verdächtige Nachricht zu prüfen.", ["Absender und Quelle prüfen", "nach weiteren seriösen Quellen suchen",
      "Bilder per Rückwärtssuche prüfen", "erst dann entscheiden, ob man sie teilt"], "Lieber einmal mehr prüfen als Falsches weiterverbreiten.")
mc("Was ist ein Bot auf Social Media?", ["ein automatisches Programm, das Beiträge schreibt oder liked", "ein besonders aktiver Mensch",
   "ein Influencer", "ein Werbeplakat"], 0, "Viele Bots können den Eindruck erwecken, eine Meinung sei weit verbreitet.")
tf("Was einmal im Internet veröffentlicht wurde, lässt sich jederzeit vollständig löschen.", False,
   "Falsch. Andere können es gespeichert, kopiert oder weitergeleitet haben. Das Internet vergisst wenig.")
mc("Lea möchte ein Urlaubsfoto posten. Was ist am sichersten?", ["Das Foto erst nach dem Urlaub posten und den Standort weglassen.",
   "Sofort mit genauem Standort posten.", "Die Hausadresse dazuschreiben.", "Das Foto öffentlich für alle posten."], 0,
   "Sonst wissen Fremde, dass niemand zu Hause ist und wo man sich aufhält.")
mc("Was bedeutet ein privates Profil?", ["Nur bestätigte Kontakte sehen die Beiträge.", "Niemand sieht das Profil, auch man selbst nicht.",
   "Die Plattform speichert keine Daten.", "Man kann nichts posten."], 0, "Die Plattform selbst sieht trotzdem alle Daten.")
mc("Was sind „virtuelle Identitäten“?", ["Profile, mit denen man sich online anders darstellt als im echten Leben",
   "Passwörter", "Viren", "Geräte"], 0, "Online-Profile zeigen nur einen gewählten Ausschnitt. Andere sehen einen oft anders, als man selbst denkt.")
tf("Ob ein Inhalt sehr viele Likes hat, zeigt, dass er wahr ist.", False, "Falsch. Likes messen Beliebtheit, nicht Wahrheit.")
mc("Was ist Werbetracking?", ["das Verfolgen des Nutzerverhaltens, um passende Werbung zu zeigen", "eine Sportart",
   "das Löschen von Werbung", "eine Bildbearbeitung"], 0, "Aus Klicks, Likes und Verweildauer wird ein Profil erstellt.")
mc("Was ist ein Nutzerprofil aus Sicht einer Plattform?", ["eine Sammlung von Daten über Interessen und Verhalten einer Person",
   "das Profilbild", "der Benutzername allein", "ein Passwort"], 0, "Damit wird Werbung genau zugeschnitten.")
mc("Was ist eine gefährliche Challenge?", ["eine Mutprobe im Netz, bei der man sich oder andere verletzen kann",
   "ein Quiz in der Schule", "ein Sportwettkampf mit Trainer", "eine Hausaufgabe"], 0,
   "Bei solchen Challenges zählt nur, wie viel Aufmerksamkeit man bekommt. Mitmachen lohnt sich nicht.")
multi("Was hilft gegen zu viel Bildschirmzeit?", ["Benachrichtigungen ausschalten", "feste handyfreie Zeiten, z. B. beim Essen",
      "Bildschirmzeit-Funktion nutzen", "das Handy nachts neben das Kissen legen"], [0, 1, 2],
      "Das Handy aus dem Schlafzimmer zu verbannen hilft beim Schlafen.")
tf("Influencerinnen und Influencer zeigen oft nur ausgewählte Ausschnitte ihres Lebens.", True,
   "Richtig. Es ist eine inszenierte Darstellung, kein vollständiges Bild.")
cloze("Personen, die einem Profil folgen, nennt man ___.", [["Follower", "Followerinnen", "Abonnenten", "Followers"]],
      "Viele Follower bedeuten Reichweite, die sich zu Geld machen lässt.")
mc("Was bedeutet Reichweite?", ["wie viele Menschen einen Beitrag sehen", "die Länge eines Kabels", "die Akkulaufzeit",
   "die Größe des Bildschirms"], 0, "Große Reichweite macht Profile für Werbekunden interessant.")
mc("Warum sollte man Hasskommentare melden?", ["Damit die Plattform sie prüfen und entfernen kann und Betroffene geschützt werden.",
   "Damit man selbst mehr Likes bekommt.", "Das bringt nichts.", "Um den Kommentar zu verbreiten."], 0,
   "Beleidigungen und Volksverhetzung können strafbar sein.")
tf("Ein Screenshot einer privaten Nachricht darf ohne Zustimmung an alle weitergeleitet werden.", False,
   "Falsch. Das verletzt die Privatsphäre des Absenders und kann großen Schaden anrichten.")
mc("Was ist ein Deepfake auf Social Media?", ["ein mit KI gefälschtes Video oder Bild, das echt aussieht", "ein unscharfes Foto",
   "ein langes Video", "ein Hashtag"], 0, "Deepfakes können Menschen Dinge sagen lassen, die sie nie gesagt haben.")
mc("Was ist ein Hashtag?", ["ein Schlagwort mit #, über das Beiträge zu einem Thema gefunden werden", "ein Passwort",
   "ein Virus", "ein Dateiformat"], 0, "Hashtags vernetzen Beiträge zu einem Thema.")
mc("Welcher Post schützt die Privatsphäre am besten?", ["„Heute tolles Training gehabt!“", "„Ich bin Ben, 13, wohne in der Gartenstraße 5.“",
   "Foto vom Schulausweis", "Foto vom Haustürschlüssel"], 0, "Name, Adresse und Ausweisfotos gehören nicht ins Netz.")
mc("Welche Aussage über Algorithmen in Social Media trifft zu?", ["Sie sind nicht neutral, sondern sollen Ziele der Plattform erreichen.",
   "Sie zeigen immer alle Beiträge gleich oft.", "Sie werden von den Nutzenden programmiert.", "Es gibt sie nicht."], 0,
   "Ziel ist meist, möglichst viel Aufmerksamkeit zu binden.")
tf("Fotos von Freunden sollte man nur teilen, wenn sie einverstanden sind.", True, "Richtig. Das Recht am eigenen Bild gilt auch online.")
mc("Was bedeutet „Vernetzungsstruktur“ bei Social Media?", ["Nutzende sind über Freundschaften, Follower und Gruppen miteinander verbunden.",
   "die Kabel im Haus", "das WLAN-Passwort", "die Schriftart"], 0, "Über diese Verbindungen verbreiten sich Inhalte sehr schnell.")
free("Nenne je zwei Chancen und zwei Risiken von Social Media und gib einen Tipp für einen verantwortungsvollen Umgang.",
     "Chancen: mit Freunden in Kontakt bleiben, Gleichgesinnte für Hobbys finden. Risiken: Cybermobbing, Abhängigkeit durch lange Nutzung. "
     "Tipp: Profil auf privat stellen und feste handyfreie Zeiten einplanen.",
     ["zwei Chancen", "zwei Risiken", "ein sinnvoller Tipp"])

# ------------------------------------------------------------------ Datenschutz, Datenspuren und sichere Passwörter (7/8)
topic("datenschutz")
mc("Was sind personenbezogene Daten?", ["alle Angaben, mit denen man eine Person erkennen kann", "nur der Vorname",
   "nur Daten von Erwachsenen", "Wetterdaten"], 0, "Name, Adresse, Geburtsdatum, Fotos, Standort oder Telefonnummer gehören dazu.")
multi("Welche Angaben sind personenbezogene Daten?", ["Name und Adresse", "Handynummer", "Foto vom Gesicht", "die Temperatur in Berlin"],
      [0, 1, 2], "Die Temperatur einer Stadt sagt nichts über eine bestimmte Person.")
short("Wie heißt das europäische Gesetz zum Schutz persönlicher Daten? (Abkürzung)", ["DSGVO", "DS-GVO", "Datenschutz-Grundverordnung",
      "Datenschutzgrundverordnung"], "Die Datenschutz-Grundverordnung gilt seit 2018 in der ganzen EU.")
mc("Was bedeutet Datensparsamkeit?", ["nur so viele Daten angeben oder sammeln wie nötig", "Daten besonders schnell übertragen",
   "Daten doppelt speichern", "Daten verschenken"], 0, "Was nicht gespeichert ist, kann auch nicht missbraucht werden.")
tf("Ab 16 Jahren dürfen Jugendliche in Deutschland selbst in die Verarbeitung ihrer Daten durch Online-Dienste einwilligen.", True,
   "Richtig. Jüngere brauchen nach der DSGVO die Zustimmung der Eltern.")
match("Ordne die Rechte nach der DSGVO zu.", [["Auskunft", "erfahren, welche Daten gespeichert sind"],
      ["Löschung", "Daten entfernen lassen"], ["Berichtigung", "falsche Daten korrigieren lassen"], ["Widerspruch", "einer Nutzung der Daten widersprechen"]],
      "Diese Rechte hat jede Person gegenüber Firmen und Behörden.")
mc("Was sind Cookies im Internet?", ["kleine Dateien, mit denen Webseiten Besucher wiedererkennen", "Kekse für Programmierer",
   "Computerviren", "Bilder"], 0, "Manche Cookies sind nötig (z. B. für den Warenkorb), andere dienen dem Tracking.")
mc("Eine Webseite fragt nach Cookies. Was ist datensparsam?", ["nur notwendige Cookies erlauben", "alle akzeptieren",
   "die Frage ignorieren und weitersurfen", "den Computer neu starten"], 0, "Werbe- und Tracking-Cookies kann man ablehnen.")
mc("Was sind Datenspuren?", ["Daten, die man beim Nutzen digitaler Geräte und Dienste hinterlässt", "Fußspuren im Schnee",
   "Kratzer auf dem Bildschirm", "gelöschte Dateien"], 0, "Jede Suche, jeder Klick und jeder Standort kann gespeichert werden.")
multi("Welche Datenspuren entstehen beim Surfen?", ["besuchte Seiten", "Suchbegriffe", "ungefährer Standort über die IP-Adresse",
      "die Gedanken beim Lesen"], [0, 1, 2], "Gedanken werden zum Glück nicht erfasst, aber vieles, was man tut.")
mc("Warum sind Standortdaten besonders sensibel?", ["Aus ihnen lassen sich Wohnort, Schule und Gewohnheiten ablesen.",
   "Sie brauchen viel Speicher.", "Sie sind immer falsch.", "Sie sind öffentlich bekannt."], 0,
   "Eine App braucht den Standort nur, wenn sie wirklich ortsbezogen arbeitet.")
mc("Eine Taschenlampen-App möchte Zugriff auf Kontakte und Standort. Was ist sinnvoll?", ["den Zugriff ablehnen",
   "alles erlauben", "die Kontakte löschen", "das Handy ausschalten"], 0, "Eine Taschenlampe braucht dafür keine Berechtigung.")
mc("Welches Passwort ist am sichersten?", ["Mein!Hund_frisst7Socken", "123456", "passwort", "Mia2013"], 0,
   "Lang, mit Groß- und Kleinbuchstaben, Zahlen und Sonderzeichen und ohne persönliche Daten.")
multi("Was macht ein Passwort sicher?", ["mindestens 12 Zeichen", "Groß- und Kleinbuchstaben, Zahlen und Sonderzeichen",
      "kein Wort aus dem Wörterbuch allein", "der eigene Name mit Geburtsjahr"], [0, 1, 2],
      "Name und Geburtsjahr sind leicht zu erraten.")
tf("Man sollte für jeden Dienst ein eigenes Passwort verwenden.", True,
   "Richtig. Wird ein Dienst gehackt, sind die anderen Konten nicht gleich mit betroffen.")
tf("Das Passwort darf man der besten Freundin verraten, das ist sicher.", False,
   "Falsch. Passwörter sind geheim. Auch Freundschaften können enden, und Passwörter werden versehentlich weitergegeben.")
mc("Was ist die Zwei-Faktor-Authentisierung?", ["Anmeldung mit Passwort und einem zweiten Nachweis, z. B. einem Code auf dem Handy",
   "zwei Passwörter, die gleich sind", "Anmelden auf zwei Geräten", "ein doppelt so langes Passwort"], 0,
   "Selbst wenn jemand das Passwort kennt, fehlt ihm der zweite Faktor.")
mc("Was ist ein Passwortmanager?", ["ein Programm, das viele starke Passwörter sicher speichert", "eine Person, die Passwörter verkauft",
   "ein Zettel am Bildschirm", "ein Virus"], 0, "Man muss sich nur noch ein starkes Hauptpasswort merken.")
mc("Wie kann man sich ein langes Passwort gut merken?", ["einen Satz bilden und die Anfangsbuchstaben mit Zahlen und Zeichen nutzen",
   "es auf einen Zettel an den Bildschirm kleben", "immer „123“ anhängen", "den Namen des Haustiers nehmen"], 0,
   "Aus „Ich fahre jeden Morgen um 7 Uhr mit dem Rad!“ wird IfjMu7UmdR!")
calc("Eine PIN hat 4 Stellen mit je 10 möglichen Ziffern. Wie viele verschiedene PINs gibt es? (ohne Tausenderpunkt)", "10000",
     "10 · 10 · 10 · 10 = 10000 Möglichkeiten (0000 bis 9999).", "Für jede Stelle gibt es 10 Möglichkeiten.")
calc("Ein Code besteht aus 2 Kleinbuchstaben (26 Buchstaben, ohne Umlaute). Wie viele Möglichkeiten gibt es?", "676",
     "26 · 26 = 676.")
calc("Ein Fahrradschloss hat 3 Rädchen mit den Ziffern 0 bis 9. Wie viele Kombinationen gibt es?", "1000", "10 · 10 · 10 = 1000.")
calc("Ein Programm probiert 100 PINs pro Sekunde. Wie viele Sekunden braucht es höchstens für alle 4-stelligen PINs?", "100 s",
     "10000 : 100 = 100 Sekunden. Darum sperren Geräte nach wenigen Fehlversuchen.")
tf("Jedes zusätzliche Zeichen macht ein Passwort viel schwerer zu erraten.", True,
   "Richtig. Die Zahl der Möglichkeiten wird mit jedem Zeichen vervielfacht.")
mc("Was ist Phishing?", ["der Versuch, mit gefälschten Nachrichten an Passwörter oder Daten zu kommen", "Angeln am See",
   "ein Spiel", "eine Datensicherung"], 0, "Phishing-Mails sehen oft aus wie echte Nachrichten von Banken oder Diensten.")
multi("Woran erkennt man eine Phishing-Nachricht?", ["Drohung oder Zeitdruck („Konto wird gesperrt!“)", "Aufforderung, das Passwort einzugeben",
      "seltsame Absenderadresse", "korrekte Anrede und keine Links"], [0, 1, 2], "Echte Dienste fragen nie per Mail nach deinem Passwort.")
order("Was tust du, wenn du glaubst, dass dein Konto gehackt wurde?", ["Passwort sofort ändern", "Zwei-Faktor-Anmeldung einschalten",
      "Freunde warnen", "Vorfall der Plattform melden"], "Schnell handeln begrenzt den Schaden.")
mc("Was bedeutet digitale Identität?", ["alle Daten und Profile, die online über eine Person existieren", "der Ausweis",
   "das Handy", "das WLAN-Passwort"], 0, "Sie entsteht aus eigenen Posts, aber auch aus dem, was andere über einen veröffentlichen.")
tf("Wer seinen eigenen Namen in eine Suchmaschine eingibt, kann einen Teil seiner Datenspuren sehen.", True,
   "Richtig. So kann man prüfen, was über einen öffentlich auffindbar ist.")
mc("Was ist Webtracking?", ["das Verfolgen von Nutzenden über viele Webseiten hinweg", "das Laden einer Seite",
   "das Ausdrucken einer Webseite", "ein Sicherheitsupdate"], 0, "Aus vielen Seitenbesuchen entsteht ein genaues Interessenprofil.")
mc("Warum sollte man öffentliches, offenes WLAN vorsichtig nutzen?", ["Andere könnten unverschlüsselte Daten mitlesen.",
   "Es ist immer zu langsam.", "Es kostet viel Geld.", "Es löscht Fotos."], 0, "Keine Passwörter oder Bankdaten in offenen Netzen eingeben.")
mc("Was ist ein Update?", ["eine Aktualisierung, die oft Sicherheitslücken schließt", "ein neues Gerät", "ein Virus",
   "ein Backup"], 0, "Updates sollte man zeitnah installieren.")
cloze("Daten nur für den Zweck zu nutzen, für den sie erhoben wurden, nennt man ___bindung.", [["Zweck"]],
      "Ein Gewinnspiel darf die Adresse nicht einfach für ganz andere Zwecke verwenden.")
tf("In Messengern sieht nur der Empfänger eine Nachricht, wenn sie Ende-zu-Ende-verschlüsselt ist.", True,
   "Richtig. Selbst der Anbieter kann den Inhalt dann nicht lesen.")
mc("Was ist Schadsoftware (Malware)?", ["Programme, die Geräte oder Daten schädigen oder ausspionieren", "kaputte Hardware",
   "ein langsames Internet", "eine Lernsoftware"], 0, "Viren, Trojaner und Erpressungssoftware gehören dazu.")
mc("Was sollte man bei einem unbekannten E-Mail-Anhang tun?", ["nicht öffnen und im Zweifel löschen", "sofort öffnen",
   "an alle weiterleiten", "ausdrucken"], 0, "Anhänge können Schadsoftware enthalten.")
match("Ordne die Datenschutz-Begriffe zu.", [["Einwilligung", "Zustimmung zur Datenverarbeitung"], ["Datensparsamkeit", "so wenig Daten wie nötig"],
      ["Verschlüsselung", "Daten für Unbefugte unlesbar machen"], ["Privatsphäre-Einstellung", "festlegen, wer was sehen darf"]],
      "Diese Grundsätze helfen, die eigenen Daten zu schützen.")
mc("Warum sollte man sich auf Schulcomputern immer abmelden?", ["damit niemand das eigene Konto weiterbenutzt", "um Strom zu sparen",
   "weil der Computer sonst kaputtgeht", "das ist egal"], 0, "Sonst können andere unter deinem Namen handeln.")
mc("Welche Daten sollte man bei der Anmeldung zu einem Gewinnspiel kritisch sehen?", ["Telefonnummer, Geburtsdatum und Hobbys, wenn sie nicht nötig sind",
   "nur den Spielnamen", "nichts", "die Farbe des Buttons"], 0, "Gewinnspiele dienen oft vor allem dazu, Adressen zu sammeln.")
tf("Ein langes Passwort wie „Sonne“ mit vielen angehängten Ausrufezeichen ist genauso sicher wie ein zufälliges langes Passwort.", False,
   "Falsch. Solche Muster probieren Programme zuerst aus. Besser sind zufällige Kombinationen oder Passsätze.")
mc("Was ist ein Datenleck?", ["Daten gelangen ungewollt an Unbefugte", "Wasser im Computer", "ein leerer Akku",
   "eine langsame Verbindung"], 0, "Bei Datenlecks werden oft Passwörter veröffentlicht. Dann sofort ändern.")
calc("Ein Passwort besteht aus 3 Ziffern und danach 1 Großbuchstaben (26 Möglichkeiten). Wie viele Möglichkeiten gibt es? (ohne Tausenderpunkt)", "26000",
     "10 · 10 · 10 · 26 = 26000.")
mc("Welche Einstellung schützt die Privatsphäre in einem Messenger?", ["Profilbild und Status nur für Kontakte sichtbar machen",
   "jedem Fremden das Profilbild zeigen", "den Standort dauerhaft teilen", "allen Gruppen automatisch beitreten"], 0,
   "Messenger bieten viele Einstellungen. Ein Blick hinein lohnt sich.")
free("Erkläre, warum man nicht überall dasselbe Passwort verwenden sollte, und nenne zwei Merkmale eines sicheren Passworts.",
     "Wird ein Dienst gehackt, können Angreifer das Passwort sonst bei allen anderen Konten ausprobieren. Ein sicheres Passwort ist "
     "lang (mindestens 12 Zeichen) und enthält Groß- und Kleinbuchstaben, Zahlen und Sonderzeichen ohne persönliche Daten.",
     ["Gefahr bei Datenleck/Hack für alle Konten", "zwei Merkmale (Länge, Zeichenvielfalt, keine persönlichen Daten)"])

# ------------------------------------------------------------------ Suchmaschinen, Algorithmen und generative KI (7/8)
topic("recherche")
order("Ordne, wie eine Suchmaschine arbeitet.", ["Crawler besuchen Webseiten", "Inhalte werden im Index gespeichert",
      "Nutzer gibt eine Suchanfrage ein", "Treffer werden nach Ranking sortiert angezeigt"],
      "Die Suchmaschine durchsucht bei der Anfrage nicht das ganze Netz, sondern ihren vorher angelegten Index.")
match("Ordne die Begriffe zur Suchmaschine zu.", [["Crawler", "Programm, das Webseiten automatisch besucht"], ["Index", "gespeichertes Verzeichnis der Inhalte"],
      ["Ranking", "Reihenfolge der Treffer"]], "Diese drei Teile bilden das Grundgerüst jeder Suchmaschine.")
tf("Eine Suchmaschine durchsucht bei jeder Anfrage live das gesamte Internet.", False,
   "Falsch. Sie durchsucht ihren Index, den Crawler vorher angelegt haben.")
mc("Was bedeutet Personalisierung von Suchergebnissen?", ["Ergebnisse werden an Standort, Verlauf und Interessen angepasst",
   "Alle Menschen sehen immer dieselben Ergebnisse", "Man schreibt seinen Namen in die Suche", "Die Suche wird langsamer"], 0,
   "Darum können zwei Personen bei gleicher Suche unterschiedliche Treffer bekommen.")
multi("Was kann die Reihenfolge der Suchergebnisse beeinflussen?", ["bezahlte Anzeigen", "der eigene Suchverlauf", "der Standort",
      "die Wahrheit des Inhalts allein"], [0, 1, 2], "Ganz oben steht nicht automatisch die beste oder wahrste Seite.")
tf("Die ersten Treffer einer Suche sind manchmal bezahlte Anzeigen.", True,
   "Richtig. Sie sind mit „Anzeige“ oder „Gesponsert“ gekennzeichnet.")
mc("Was bewirken Anführungszeichen um mehrere Wörter, z. B. „rote Rose“, in einer Suchanfrage?", ["Es wird genau nach dieser Wortfolge gesucht.",
   "Die Wörter werden ignoriert.", "Es werden nur Bilder gesucht.", "Die Suche wird auf Englisch übersetzt."], 0,
   "Phrasensuche: Die Wörter müssen genau so hintereinander vorkommen.")
mc("Was bewirkt ein Minuszeichen vor einem Wort, z. B. jaguar -auto?", ["Treffer mit diesem Wort werden ausgeschlossen.",
   "Das Wort wird besonders wichtig.", "Es wird gerechnet.", "Nichts."], 0, "So findet man das Tier statt des Autos.")
mc("Was bewirkt site:.de in einer Suchanfrage?", ["Es werden nur Seiten mit der Endung .de durchsucht.", "Es werden alle Seiten gelöscht.",
   "Es wird nur nach Bildern gesucht.", "Es wird die Sprache geändert."], 0, "Mit site: kann man auch eine bestimmte Webseite durchsuchen.")
mc("Welche Suchanfrage ist für ein Referat über Bienen am besten?", ["Bienen Bestäubung Bedeutung Landwirtschaft", "Bienen",
   "Was ist eigentlich so mit Bienen los und so?", "Biene süß"], 0, "Mehrere treffende Schlagwörter machen die Suche genauer.")
multi("Nach welchen Kriterien bewertet man eine Quelle?", ["Wer ist der Autor oder Herausgeber?", "Wie aktuell ist sie?",
      "Werden Belege genannt?", "Wie bunt ist die Seite?"], [0, 1, 2], "Das Aussehen sagt wenig über die Zuverlässigkeit.")
mc("Was sind Metadaten bei einem Foto?", ["Zusatzdaten wie Aufnahmedatum, Kamera und oft der Aufnahmeort",
   "die Farben im Bild", "der Bildinhalt", "der Dateiname allein"], 0, "Sie werden automatisch gespeichert und können den Standort verraten.")
tf("Metadaten eines Handyfotos können verraten, wo das Foto aufgenommen wurde.", True,
   "Richtig. GPS-Daten werden oft mitgespeichert. Vor dem Teilen kann man sie entfernen.")
mc("Wozu dient eine Bildrückwärtssuche?", ["herausfinden, wo ein Bild zuerst oder sonst noch im Netz auftaucht", "Bilder rückwärts abspielen",
   "Bilder spiegeln", "Bilder löschen"], 0, "So erkennt man, ob ein altes Foto in einem neuen, falschen Zusammenhang benutzt wird.")
mc("Ein Foto soll ein Ereignis von heute zeigen. Die Rückwärtssuche findet es in einem Artikel von vor fünf Jahren. Was folgt daraus?",
   ["Das Foto wird in einem falschen Zusammenhang verwendet.", "Das Ereignis ist fünf Jahre alt.", "Das Foto ist neu.", "Nichts."], 0,
   "Alte Bilder in neuem Zusammenhang sind eine häufige Form von Desinformation.")
mc("Was ist ein Large Language Model (LLM)?", ["ein KI-Modell, das mit sehr vielen Texten trainiert wurde und Texte erzeugen kann",
   "ein großes Wörterbuch aus Papier", "eine Suchmaschine ohne Internet", "ein Übersetzungsbüro"], 0,
   "Solche Sprachmodelle stecken hinter vielen Chat-Programmen.")
mc("Wie erzeugt ein Sprachmodell grundsätzlich einen Text?", ["Es berechnet Schritt für Schritt, welches Wort wahrscheinlich als Nächstes passt.",
   "Es schlägt jede Antwort in einem Lexikon nach.", "Ein Mensch schreibt jede Antwort live.", "Es denkt wie ein Mensch nach."], 0,
   "Darum klingen Antworten flüssig, können aber trotzdem falsch sein.")
short("Wie nennt man es, wenn eine KI überzeugend klingende, aber erfundene Fakten ausgibt?", ["Halluzination", "Halluzinieren", "Halluzinationen"],
      "Darum muss man KI-Antworten mit zuverlässigen Quellen prüfen.")
tf("Was eine KI antwortet, ist immer richtig, weil sie mit sehr vielen Daten trainiert wurde.", False,
   "Falsch. KI kann Fehler machen, Quellen erfinden und veraltetes Wissen haben.")
mc("Was bedeutet Bias bei KI?", ["eine Verzerrung, z. B. durch einseitige Trainingsdaten", "ein Kabel", "ein Speicherplatz",
   "eine besonders schnelle KI"], 0, "Wenn Trainingsdaten Vorurteile enthalten, kann die KI sie wiederholen.")
mc("Eine Bild-KI zeigt bei „Arzt“ fast nur Männer. Woran liegt das wahrscheinlich?", ["an einseitigen Trainingsdaten (Bias)",
   "daran, dass es nur Ärzte gibt", "am Bildschirm", "an der Internetgeschwindigkeit"], 0,
   "Die KI gibt Muster aus ihren Daten wieder, auch Vorurteile.")
multi("Wofür kann man ein KI-Sprachmodell sinnvoll nutzen?", ["Ideen sammeln", "einen eigenen Text auf Fehler prüfen lassen",
      "sich einen Begriff erklären lassen und dann nachprüfen", "die Hausaufgabe ungelesen als eigene abgeben"], [0, 1, 2],
      "Eigene Leistung vorzutäuschen ist unfair und kann als Täuschung gelten.")
mc("Was ist ein Prompt?", ["die Eingabe oder Anweisung an eine KI", "die Antwort der KI", "ein Kabel", "ein Bildformat"], 0,
   "Je genauer der Prompt, desto passender meist die Antwort.")
mc("Welcher Prompt ist am besten?", ["Erkläre einem 13-Jährigen in 5 Sätzen, wie Fotosynthese funktioniert.", "Fotosynthese",
   "Mach was.", "Erzähl irgendwas Schlaues."], 0, "Ziel, Zielgruppe und Umfang machen einen Prompt klar.")
mc("Was ist ein Deepfake?", ["mit KI erzeugtes oder verändertes Video, Bild oder Ton, das täuschend echt wirkt", "ein unscharfes Foto",
   "ein tiefes Tal", "ein Dateiformat"], 0, "Deepfakes können Personen Dinge sagen oder tun lassen, die nie passiert sind.")
multi("Wie kann man KI-generierte Inhalte kritisch prüfen?", ["mit seriösen Quellen vergleichen", "auf Fehler in Details achten, z. B. Hände oder Schrift",
      "Herkunft mit Rückwärtssuche prüfen", "darauf vertrauen, dass es echt aussieht"], [0, 1, 2],
      "Echt aussehen heißt nicht echt sein.")
tf("KI-Anwendungen verbrauchen viel Energie, weil die Berechnungen in großen Rechenzentren laufen.", True,
   "Richtig. Darum sollte man KI überlegt einsetzen und nicht für jede Kleinigkeit.")
mc("Was ist Tracking beim Surfen?", ["das Erfassen, welche Seiten man besucht und worauf man klickt", "das Laden von Bildern",
   "das Speichern von Lesezeichen", "eine Verschlüsselung"], 0, "Diese Daten fließen auch in die Personalisierung von Suche und Werbung ein.")
multi("Was hilft, die Personalisierung von Suchergebnissen zu verringern?", ["privates Surffenster", "Cookies regelmäßig löschen",
      "Suchmaschinen nutzen, die keine Profile anlegen", "immer angemeldet bleiben"], [0, 1, 2],
      "Angemeldet zu bleiben erhöht die Personalisierung eher.")
mc("Was bedeutet Relevanz eines Suchergebnisses?", ["wie gut es zur eigenen Frage passt", "wie alt es ist", "wie bunt es ist",
   "wie lang die Adresse ist"], 0, "Ein Treffer kann zuverlässig, aber für die Frage trotzdem unwichtig sein.")
mc("Welche Quelle ist für eine Hausarbeit meist am zuverlässigsten?", ["ein Fachbuch oder eine Seite einer Forschungseinrichtung",
   "ein anonymer Kommentar", "ein Werbevideo", "eine Kettennachricht"], 0, "Fachliche Quellen nennen Autor und Belege.")
order("Ordne die Schritte einer guten Internetrecherche.", ["Fragestellung klären", "passende Suchbegriffe wählen",
      "Treffer auswählen und Quellen prüfen", "Informationen notieren mit Quellenangabe"],
      "Wer seine Frage kennt, sucht schneller und findet Besseres.")
mc("Warum sollte man KI-Antworten mit Quellenangaben trotzdem überprüfen?", ["weil KI auch Quellen erfinden kann",
   "weil Quellen immer falsch sind", "weil das Spaß macht", "das ist unnötig"], 0, "Ein Klick auf die angebliche Quelle zeigt oft, ob es sie gibt.")
cloze("Ein Programm, das automatisch Webseiten besucht und ihre Inhalte sammelt, nennt man ___ oder Spider.", [["Crawler", "Webcrawler", "Bot"]],
      "Crawler folgen Links von Seite zu Seite.")
mc("Was bedeutet es, eine Recherche ressourcenschonend zu gestalten?", ["gezielt suchen, statt unnötig viele Anfragen und Videos zu laden",
   "möglichst viele Tabs öffnen", "jede Suche zehnmal wiederholen", "immer in höchster Videoqualität suchen"], 0,
   "Jede Anfrage verbraucht Strom in Rechenzentren.")
tf("Eine KI kennt immer die neuesten Nachrichten von heute.", False,
   "Falsch. Viele Sprachmodelle wurden bis zu einem bestimmten Zeitpunkt trainiert und kennen spätere Ereignisse nicht.")
mc("Was sollte man beachten, wenn man Texte mit KI erstellt und in der Schule abgibt?", ["die Nutzung offen angeben und Regeln der Lehrkraft beachten",
   "es verheimlichen", "den Text nicht lesen", "die Quellen löschen"], 0, "Transparenz ist fair und schützt vor dem Vorwurf der Täuschung.")
match("Ordne die Suchoperatoren ihrer Wirkung zu.", [["\"genaue Phrase\"", "sucht die Wörter genau in dieser Reihenfolge"],
      ["-wort", "schließt ein Wort aus"], ["site:", "sucht nur auf einer bestimmten Seite oder Domain"], ["filetype:pdf", "sucht nach einem Dateityp"]],
      "Operatoren machen Suchanfragen genauer.")
mc("Welche Aussage über Suchmaschinen trifft zu?", ["Sie finden nur Seiten, die in ihrem Index stehen.", "Sie finden jede Seite im Internet.",
   "Sie sind immer neutral.", "Sie zeigen nur wahre Inhalte."], 0, "Seiten hinter Passwörtern oder neue Seiten sind oft nicht im Index.")
mc("Was ist ein Chatbot?", ["ein Programm, mit dem man sich per Text unterhalten kann", "ein Roboterarm", "eine Webcam",
   "eine Tabellenfunktion"], 0, "Viele Chatbots nutzen heute Sprachmodelle.")
tf("Eine KI versteht die Welt genau so wie ein Mensch.", False,
   "Falsch. Sie erkennt statistische Muster in Daten. Bewusstsein und echtes Erleben hat sie nicht.")
mc("Woran erkennt man eine seriöse Nachrichtenseite eher?", ["Impressum, Autorennamen und nachprüfbare Quellen", "viele blinkende Werbebanner",
   "nur Großbuchstaben in Überschriften", "keine Datumsangaben"], 0, "Transparenz über Herkunft ist ein gutes Zeichen.")
mc("Was ist der Unterschied zwischen einer Suchmaschine und einem KI-Chatbot?", ["Die Suchmaschine zeigt Quellen, der Chatbot formuliert selbst eine Antwort.",
   "Es gibt keinen Unterschied.", "Der Chatbot findet nur Bilder.", "Die Suchmaschine schreibt Gedichte."], 0,
   "Beim Chatbot sieht man oft nicht, woher die Information stammt.")
calc("Eine Suche liefert 120 Treffer, 15 davon sind Anzeigen. Wie viele Treffer sind keine Anzeigen?", "105", "120 − 15 = 105.")
free("Erkläre, warum man einer Antwort eines KI-Chatbots nicht blind vertrauen sollte, und wie man sie prüfen kann.",
     "Ein Sprachmodell berechnet wahrscheinliche Wortfolgen und kann dabei Fakten oder Quellen erfinden (Halluzination). "
     "Außerdem können die Trainingsdaten einseitig oder veraltet sein. Man prüft die Antwort, indem man sie mit seriösen Quellen wie Fachbüchern "
     "oder Seiten von Fachleuten vergleicht.",
     ["Fehler/Halluzination oder Bias als Grund", "Prüfen mit zuverlässigen Quellen"])

# ------------------------------------------------------------------ Eingebettete Systeme: Sensoren und Aktoren (7/8)
topic("eingebettet")
mc("Was ist ein eingebettetes System?", ["ein Computer, der fest in ein Gerät eingebaut ist und es steuert", "ein Laptop in einer Tasche",
   "ein Programm im Browser", "ein Bild in einem Text"], 0, "Beispiele: Steuerung einer Waschmaschine, eines Aufzugs oder einer Ampel.")
mc("Was macht ein Sensor?", ["Er erfasst Größen aus der Umgebung, z. B. Licht oder Temperatur.", "Er bewegt einen Motor.",
   "Er speichert Fotos.", "Er erzeugt Strom."], 0, "Sensoren sind die „Sinnesorgane“ eines Systems.")
mc("Was macht ein Aktor?", ["Er wirkt auf die Umgebung ein, z. B. als Motor, Lampe oder Lautsprecher.", "Er misst die Temperatur.",
   "Er speichert Daten.", "Er schaltet das WLAN ein."], 0, "Aktoren setzen die Befehle des Programms in Bewegung, Licht oder Ton um.")
match("Ordne zu: Sensor oder Aktor?", [["Temperaturfühler", "Sensor"], ["Elektromotor", "Aktor"]],
      "Sensoren messen (Eingabe), Aktoren handeln (Ausgabe).")
multi("Welche Bauteile sind Sensoren?", ["Lichtsensor", "Ultraschall-Abstandssensor", "Taster", "Leuchtdiode (LED)", "Summer"], [0, 1, 2],
      "LED und Summer sind Aktoren. Auch ein Taster liefert ein Eingangssignal.")
multi("Welche Bauteile sind Aktoren?", ["Servomotor", "LED", "Lautsprecher", "Feuchtigkeitssensor"], [0, 1, 2],
      "Der Feuchtigkeitssensor misst und ist daher ein Sensor.")
match("Ordne dem EVA-Prinzip zu (automatisches Licht).", [["Lichtsensor misst Dunkelheit", "Eingabe"],
      ["Mikrocontroller vergleicht mit Grenzwert", "Verarbeitung"], ["Lampe geht an", "Ausgabe"]],
      "Sensor, Programm und Aktor arbeiten im EVA-Prinzip zusammen.")
mc("Was ist ein Mikrocontroller?", ["ein kleiner Computer auf einem Chip, der Sensoren auswertet und Aktoren steuert",
   "ein sehr kleines Mikrofon", "eine Fernbedienung", "ein Bildschirm"], 0, "Mikrocontroller stecken in fast jedem elektronischen Gerät.")
mc("Welcher Sensor passt für eine automatische Tür, die sich öffnet, wenn jemand davorsteht?", ["Bewegungs- oder Abstandssensor",
   "Temperatursensor", "Feuchtigkeitssensor", "Lautsprecher"], 0, "Er erkennt, ob sich jemand nähert.")
mc("Welche Daten braucht eine automatische Pflanzenbewässerung?", ["die Feuchtigkeit der Erde", "die Uhrzeit in Japan",
   "die Lautstärke im Raum", "die Farbe der Blüten"], 0, "Ist die Erde zu trocken, schaltet das System die Pumpe ein.")
mc("Ein Programm lautet: WENN Temperatur > 25 °C DANN Lüfter an SONST Lüfter aus. Der Sensor misst 23 °C. Was passiert?",
   ["Der Lüfter ist aus.", "Der Lüfter geht an.", "Die Heizung geht an.", "Das Programm stürzt ab."], 0,
   "23 ist nicht größer als 25, darum gilt der SONST-Zweig.")
mc("Dasselbe Programm (Lüfter an bei mehr als 25 °C), der Sensor misst genau 25 °C. Was passiert?", ["Der Lüfter ist aus.",
   "Der Lüfter geht an.", "Das Programm misst nicht.", "Der Lüfter blinkt."], 0,
   "25 ist nicht größer als 25. Genau solche Grenzfälle sollte man testen.")
calc("Ein Sensor misst jede Sekunde einen Wert. Wie viele Messwerte entstehen in 5 Minuten?", "300", "5 · 60 = 300 Messwerte.")
calc("Ein Sensor misst alle 10 Minuten die Temperatur. Wie viele Messwerte entstehen an einem Tag (24 Stunden)?", "144",
     "Pro Stunde 6 Werte, 24 · 6 = 144.")
calc("Ein Roboter fährt 20 cm pro Sekunde. Wie viele Zentimeter fährt er in 7 Sekunden?", "140 cm", "20 · 7 = 140 cm.")
calc("Ein Roboter soll 3 m fahren und schafft 25 cm pro Sekunde. Wie viele Sekunden braucht er?", "12 s",
     "3 m = 300 cm. 300 : 25 = 12 Sekunden.", "Rechne zuerst in Zentimeter um.")
calc("Ein Roboter dreht sich viermal um 90° nach rechts. Um wie viel Grad hat er sich insgesamt gedreht?", "360°",
     "4 · 90° = 360°. Er schaut wieder in die Anfangsrichtung.")
order("Ordne die Programmschritte, damit ein Roboter ein Quadrat fährt.", ["Startposition einnehmen", "wiederhole 4-mal:",
      "50 cm vorwärts fahren", "um 90° drehen", "anhalten"],
      "Eine Schleife spart, dieselben zwei Befehle viermal hinzuschreiben.")
mc("Ein Abstandssensor misst 8 cm. Das Programm sagt: Wenn Abstand < 10 cm, dann anhalten. Was tut der Roboter?",
   ["Er hält an.", "Er fährt weiter.", "Er fährt schneller.", "Er dreht sich im Kreis."], 0, "8 ist kleiner als 10, die Bedingung ist erfüllt.")
mc("Was ist ein Schwellenwert (Grenzwert) in einem Steuerprogramm?", ["ein Wert, ab dem das System etwas anderes tut",
   "die Höhe der Tür", "die Akkuladung", "der Preis des Geräts"], 0, "Beispiel: Ab 300 Lux geht die Straßenlampe aus.")
tf("Ein Smart-Home-System kann zum Beispiel die Heizung steuern, wenn ein Fenster geöffnet wird.", True,
   "Richtig. Ein Fensterkontakt (Sensor) meldet das Öffnen, das Heizventil (Aktor) wird geschlossen.")
mc("Was ist ein Testfall?", ["eine festgelegte Eingabe mit dem erwarteten Ergebnis, um ein Programm zu prüfen",
   "ein kaputtes Gerät", "eine Klassenarbeit", "ein Werkzeugkoffer"], 0, "Beispiel: Bei 30 °C muss der Lüfter laufen, bei 20 °C nicht.")
multi("Welche Testfälle sind für „Lüfter an bei mehr als 25 °C“ sinnvoll?", ["20 °C (Lüfter aus)", "25 °C (Lüfter aus)", "26 °C (Lüfter an)",
      "Farbe des Lüfters prüfen"], [0, 1, 2], "Werte unter, genau an und über der Grenze decken Fehler am besten auf.")
mc("Die Lampe eines Nachtlichts geht nie an. Was prüft man zuerst sinnvoll?", ["ob der Lichtsensor Werte liefert und der Grenzwert stimmt",
   "die Farbe des Gehäuses", "ob es Montag ist", "das WLAN-Passwort"], 0, "Fehlersuche geht systematisch: Eingabe, Verarbeitung, Ausgabe.")
mc("Was bedeutet Industrie 4.0?", ["Maschinen in Fabriken sind vernetzt und steuern sich teilweise selbst",
   "die vierte Fabrikhalle", "eine Schulnote", "ein Videospiel"], 0, "Sensoren melden Daten, Maschinen passen die Produktion an.")
mc("Was ist ein Smart Grid?", ["ein intelligentes Stromnetz, das Erzeugung und Verbrauch abstimmt", "ein Gitter im Garten",
   "ein Handyspiel", "ein Lautsprecher"], 0, "Es hilft z. B., Strom aus Sonne und Wind besser zu verteilen.")
multi("Welche Risiken kann ein vernetztes Smart Home haben?", ["Angreifer könnten Geräte übernehmen", "Daten über Gewohnheiten werden gesammelt",
      "bei Stromausfall funktioniert manches nicht", "die Wände werden dünner"], [0, 1, 2], "Sichere Passwörter und Updates sind auch hier wichtig.")
multi("Welche Chancen bieten eingebettete Systeme?", ["Energie sparen durch bedarfsgerechte Steuerung", "Hilfe für ältere Menschen, z. B. Sturzmelder",
      "gefährliche Arbeiten von Robotern erledigen lassen", "Menschen müssen nie wieder etwas lernen"], [0, 1, 2],
      "Die letzte Aussage ist Unsinn. Gerade der Umgang mit Technik muss gelernt werden.")
tf("Ein Taster liefert ein digitales Signal: gedrückt oder nicht gedrückt.", True, "Richtig. Es gibt nur zwei Zustände, also 1 oder 0.")
tf("Ein Temperatursensor liefert meist viele verschiedene Messwerte, nicht nur an oder aus.", True,
   "Richtig. Das ist ein analoger Wert, den der Mikrocontroller in eine Zahl umwandelt.")
mc("Wie heißt eine Darstellung von Algorithmen mit Rechtecken für Anweisungen, Schleifen und Verzweigungen?", ["Struktogramm",
   "Kreisdiagramm", "Stadtplan", "Mindmap"], 0, "Struktogramme zeigen den Ablauf eines Programms übersichtlich.")
mc("Ein Programm liest den Lichtsensor einmal beim Start und nie wieder. Welches Problem entsteht?", ["Das System reagiert nicht auf spätere Änderungen.",
   "Der Sensor geht kaputt.", "Der Akku lädt schneller.", "Nichts."], 0, "Sensoren müssen in einer Endlosschleife immer wieder abgefragt werden.")
mc("Warum laufen Steuerprogramme von Mikrocontrollern oft in einer Endlosschleife?", ["damit sie ständig messen und reagieren können",
   "weil sie nicht ausgeschaltet werden können", "weil sie fehlerhaft sind", "um Speicher zu sparen"], 0,
   "Eine Ampel oder Heizungssteuerung soll ja dauerhaft funktionieren.")
cloze("Sensoren liefern die ___, der Mikrocontroller übernimmt die ___ und Aktoren erzeugen die ___.",
      [["Eingabe", "Eingaben"], ["Verarbeitung"], ["Ausgabe", "Ausgaben"]], "Das ist das EVA-Prinzip an einem eingebetteten System.")
order("Ordne die Schritte, um ein Problem mit einem Roboter zu lösen.", ["Problem genau beschreiben", "in Teilprobleme zerlegen",
      "Algorithmus planen", "programmieren", "testen und Fehler beheben"], "Zerlegen in Teilprobleme macht große Aufgaben lösbar.")
mc("Ein Roboter soll einer schwarzen Linie folgen. Welcher Sensor passt?", ["ein Helligkeits- oder Farbsensor, der nach unten zeigt",
   "ein Mikrofon", "ein Temperatursensor", "ein Feuchtigkeitssensor"], 0, "Schwarz reflektiert wenig Licht, Weiß viel.")
mc("Eine Ampelsteuerung schaltet Rot, Rot-Gelb, Grün, Gelb, Rot. Welches Bauteil sind die Lampen?", ["Aktoren", "Sensoren", "Speicher", "Kabel"], 0,
   "Lampen geben etwas an die Umgebung aus.")
order("Ordne die Ampelphasen für Autos in Deutschland, beginnend mit Rot.", ["Rot", "Rot-Gelb", "Grün", "Gelb"],
      "Danach beginnt der Ablauf wieder mit Rot. Eine Schleife wiederholt ihn.")
calc("Eine Ampel zeigt 30 s Rot, 2 s Rot-Gelb, 25 s Grün und 3 s Gelb. Wie lange dauert ein ganzer Durchlauf in Sekunden?", "60 s",
     "30 + 2 + 25 + 3 = 60 Sekunden.")
tf("Bei einem Rauchmelder ist der Rauchsensor der Aktor.", False, "Falsch. Der Rauchsensor misst, er ist ein Sensor. Der Alarmton ist der Aktor.")
mc("Was ist ein Fehler in der Konfiguration?", ["z. B. ein Sensor ist an einem falschen Anschluss eingesteckt", "ein Rechtschreibfehler im Aufsatz",
   "ein zu leises Lied", "ein voller Papierkorb"], 0, "Neben dem Programm muss auch die Hardware richtig angeschlossen sein.")
mc("Welche Aufgabe passt NICHT zu einem eingebetteten System?", ["einen Roman schreiben, der Gefühle erlebt", "Airbag im Auto auslösen",
   "Waschprogramm steuern", "Herzschlag messen"], 0, "Eingebettete Systeme steuern Geräte nach festen Programmen.")
match("Ordne jedem Sensor seine Messgröße zu.", [["Fotowiderstand", "Helligkeit"], ["Thermometer-Sensor", "Temperatur"],
      ["Ultraschallsensor", "Abstand"], ["Beschleunigungssensor", "Bewegung und Lage"]], "Im Smartphone stecken viele dieser Sensoren.")
free("Beschreibe am Beispiel einer automatischen Straßenbeleuchtung, wie Sensor, Programm und Aktor zusammenarbeiten.",
     "Ein Lichtsensor misst ständig die Helligkeit (Eingabe). Das Programm im Mikrocontroller vergleicht den Wert mit einem Grenzwert "
     "(Verarbeitung). Ist es dunkler als der Grenzwert, schaltet es die Lampe ein, sonst aus (Ausgabe durch den Aktor).",
     ["Lichtsensor als Eingabe", "Vergleich mit Grenzwert im Programm", "Lampe als Aktor/Ausgabe"])

# ------------------------------------------------------------------ Algorithmen und Struktogramme (7/8)
topic("algorithmen")
mc("Was ist ein Algorithmus?", ["eine eindeutige Folge von Schritten, die ein Problem in endlich vielen Schritten löst",
   "ein Computer", "eine Rechenmaschine aus Holz", "ein Zufallsgenerator"], 0, "Auch ein Kochrezept oder eine Bauanleitung ist ein Algorithmus.")
multi("Welche Eigenschaften muss ein Algorithmus haben?", ["eindeutig", "ausführbar", "endlich", "möglichst bunt"], [0, 1, 2],
      "Jeder Schritt muss klar sein, machbar sein, und der Ablauf muss irgendwann enden.")
match("Ordne die Grundbausteine zu.", [["Sequenz", "Schritte nacheinander"], ["Verzweigung", "wenn … dann … sonst"],
      ["Schleife", "Wiederholung"]], "Aus diesen drei Bausteinen lassen sich alle Algorithmen bauen.")
order("Ordne die Schritte zum Zähneputzen.", ["Zahnpasta auf die Bürste geben", "Zähne putzen", "Mund ausspülen", "Zahnbürste ausspülen"],
      "Eine Sequenz: Die Reihenfolge ist wichtig.")
order("Ordne den Algorithmus „Tee kochen“.", ["Wasser in den Wasserkocher füllen", "Wasserkocher einschalten", "Teebeutel in die Tasse legen",
      "heißes Wasser in die Tasse gießen", "Tee ziehen lassen", "Teebeutel herausnehmen"], "Erst wenn das Wasser kocht, wird gegossen.")
order("Ordne die Schritte beim Ausleihen eines Buches in der Bibliothek.", ["Buch im Katalog suchen", "Buch im Regal holen",
      "Buch an der Ausleihe vorlegen", "Ausweis scannen lassen", "Buch mitnehmen"], "Auch Alltagsabläufe sind Algorithmen.")
tf("„Würze nach Geschmack“ ist eine eindeutige Anweisung.", False,
   "Falsch. Jeder versteht etwas anderes darunter. Für einen Computer braucht man eine genaue Menge.")
mc("Welche Anweisung ist eindeutig?", ["Gehe 3 Schritte vorwärts.", "Gehe ein bisschen vorwärts.", "Gehe irgendwohin.", "Gehe, wenn du Lust hast."], 0,
   "Nur mit einer genauen Zahl weiß jeder, was zu tun ist.")
calc("x = 1. Wiederhole 4-mal: x = x · 2. Welchen Wert hat x am Ende?", "16", "1 → 2 → 4 → 8 → 16.", "Schreibe x nach jedem Durchlauf auf.")
calc("summe = 0. Für i von 1 bis 5: summe = summe + i. Welchen Wert hat summe am Ende?", "15", "0 + 1 + 2 + 3 + 4 + 5 = 15.")
calc("a = 10. Wiederhole 3-mal: a = a − 4. Welchen Wert hat a am Ende?", "-2", "10 → 6 → 2 → −2.")
calc("zahl = 3. Wiederhole, solange zahl < 20: zahl = zahl + 5. Welchen Wert hat zahl am Ende?", "23",
     "3 → 8 → 13 → 18 → 23. Bei 23 ist die Bedingung zahl < 20 nicht mehr erfüllt.")
calc("Wie oft wird „Hallo“ ausgegeben? Wiederhole 3-mal: (Wiederhole 4-mal: gib „Hallo“ aus)", "12",
     "Verschachtelte Schleifen: 3 · 4 = 12.")
calc("punkte = 7. WENN punkte >= 10 DANN punkte = punkte + 5 SONST punkte = punkte · 2. Welchen Wert hat punkte?", "14",
     "7 ist nicht mindestens 10, darum gilt der SONST-Zweig: 7 · 2 = 14.")
calc("n = 5. Wiederhole, solange n > 0: gib n aus, n = n − 2. Wie viele Zahlen werden ausgegeben?", "3",
     "Ausgegeben werden 5, 3 und 1. Dann ist n = −1 und die Schleife endet.")
calc("x = 2, y = 3. x = x + y. y = x · y. Welchen Wert hat y am Ende?", "15",
     "Zuerst wird x = 5. Dann y = 5 · 3 = 15. Die Reihenfolge der Anweisungen ist wichtig.")
mc("Was passiert bei: zähler = 1. Wiederhole, solange zähler > 0: zähler = zähler + 1?", ["Die Schleife endet nie (Endlosschleife).",
   "Die Schleife läuft genau einmal.", "Die Schleife läuft gar nicht.", "zähler wird 0."], 0,
   "zähler wird immer größer und bleibt immer größer als 0.")
mc("Welches Struktogramm-Element passt zu „Wenn es regnet, nimm einen Schirm, sonst eine Sonnenbrille“?", ["Verzweigung",
   "Sequenz", "Zählschleife", "Endlosschleife"], 0, "Je nach Bedingung wird ein anderer Weg gewählt.")
mc("Welcher Baustein passt zu „Klatsche 10-mal in die Hände“?", ["Zählschleife", "Verzweigung", "Sequenz ohne Wiederholung", "Variable"], 0,
   "Die Anzahl der Wiederholungen steht vorher fest.")
mc("Welcher Baustein passt zu „Rühre, bis der Teig glatt ist“?", ["bedingte Schleife (solange/bis)", "Zählschleife", "Verzweigung",
   "einzelne Anweisung"], 0, "Wie oft gerührt wird, hängt von einer Bedingung ab.")
cloze("Eine Schleife, die so lange läuft, wie eine Bedingung erfüllt ist, nennt man ___schleife. Eine Schleife mit fester Anzahl nennt man ___schleife.",
      [["bedingte", "Bedingungs", "solange", "While", "kopfgesteuerte"], ["Zähl", "zähl", "For"]],
      "Beide Arten gibt es in grafischen Programmierumgebungen als eigene Blöcke.")
mc("Was ist eine Variable in einem Programm?", ["ein benannter Speicherplatz für einen Wert, der sich ändern kann",
   "ein Fehler", "ein Bildschirm", "ein fester Text"], 0, "Beispiel: punkte = 0, später punkte = punkte + 1.")
mc("Was bedeutet Debugging?", ["Fehler in einem Programm suchen und beheben", "ein Programm löschen", "Käfer sammeln",
   "ein Programm verkaufen"], 0, "Fehler gehören zum Programmieren dazu. Wichtig ist, sie systematisch zu finden.")
tf("Gute Programmiererinnen und Programmierer machen keine Fehler.", False,
   "Falsch. Fehler sind beim Programmieren normal. Wichtig ist, sie systematisch zu suchen und daraus zu lernen.")
mc("Ein Roboter soll 4 Schritte gehen, geht aber 5. Wo liegt der Fehler wahrscheinlich?", ["bei der Anzahl der Schleifendurchläufe",
   "an der Farbe des Roboters", "am Bildschirm", "an der Uhrzeit"], 0, "Solche „um eins daneben“-Fehler sind sehr häufig.")
mc("Was bedeutet Pair-Programming?", ["Zwei Personen programmieren gemeinsam an einem Rechner und wechseln die Rollen.",
   "Zwei Programme laufen gleichzeitig.", "Man programmiert mit zwei Tastaturen gegeneinander.", "Man programmiert Paare von Schuhen."], 0,
   "Einer schreibt, der andere denkt mit und prüft. So entstehen weniger Fehler.")
mc("Was bedeutet es, ein Problem in Teilprobleme zu zerlegen?", ["eine große Aufgabe in kleinere, lösbare Schritte aufteilen",
   "das Problem ignorieren", "alles auf einmal lösen", "das Programm löschen"], 0, "Ein Spiel besteht z. B. aus Steuerung, Punktezählung und Spielende.")
match("Ordne die Struktogramm-Teile ihrer Bedeutung zu.", [["Rechteck", "einzelne Anweisung"], ["Dreieck mit Ja/Nein", "Verzweigung"],
      ["Rahmen um Anweisungen mit Bedingung", "Schleife"]], "Struktogramme lesen sich von oben nach unten.")
order("Ordne den Algorithmus für eine Ampel-Fußgängerampel nach dem Drücken des Knopfes.", ["Knopf wird gedrückt",
      "Autoampel schaltet auf Gelb", "Autoampel schaltet auf Rot", "Fußgängerampel schaltet auf Grün"],
      "Fußgänger bekommen erst Grün, wenn die Autos sicher stehen.")
order("Ordne den Algorithmus zum Finden der größten Zahl in einer Liste.", ["erste Zahl als bisher größte merken",
      "nächste Zahl ansehen", "ist sie größer, sie als neue größte merken", "wiederholen, bis die Liste zu Ende ist", "gemerkte Zahl ausgeben"],
      "So arbeitet auch die Funktion MAX einer Tabellenkalkulation.")
calc("Der Algorithmus „größte Zahl merken“ läuft über die Liste 4, 9, 2, 11, 7. Wie oft wird die gemerkte Zahl ersetzt (nach dem Start mit 4)?", "2",
     "Bei 9 (größer als 4) und bei 11 (größer als 9). 2 und 7 sind kleiner.")
mc("Man sucht eine Zahl in einer sortierten Liste, indem man immer in der Mitte nachschaut und die passende Hälfte weiter durchsucht. Wie heißt das?",
   ["binäre Suche", "lineare Suche", "Zufallssuche", "Endlossuche"], 0, "Bei jedem Schritt halbiert sich die Liste. Das geht sehr schnell.")
calc("Wie viele Schritte braucht die binäre Suche höchstens bei einer sortierten Liste mit 16 Einträgen, bis nur noch einer übrig ist?", "4",
     "16 → 8 → 4 → 2 → 1: vier Halbierungen.")
mc("Bei einer linearen Suche in einer Liste mit 50 Namen: Wie viele Vergleiche braucht man höchstens?", ["50", "1", "25", "100"], 0,
   "Im ungünstigsten Fall steht der Name ganz hinten oder gar nicht in der Liste.")
tf("Ein Kochrezept kann man als Algorithmus auffassen.", True, "Richtig. Es beschreibt Schritt für Schritt, wie man zum Ergebnis kommt.")
mc("Was beschreibt der Begriff „Sequenz“?", ["Anweisungen werden der Reihe nach ausgeführt.", "Eine Anweisung wird wiederholt.",
   "Es wird zwischen zwei Wegen gewählt.", "Das Programm endet sofort."], 0, "Die Sequenz ist der einfachste Baustein.")
mc("In einem Spiel soll der Punktestand um 1 steigen, wenn die Figur eine Münze berührt. Welche Bausteine braucht man?",
   ["eine Verzweigung und eine Variable", "nur eine Sequenz", "nur einen Bildschirm", "eine Endlosschleife ohne Bedingung allein"], 0,
   "WENN Münze berührt DANN punkte = punkte + 1. Meist steckt das in einer Schleife, die ständig prüft.")
calc("Ein Algorithmus zeichnet ein regelmäßiges Vieleck: Wiederhole 6-mal: gehe 50 Schritte, drehe dich um 60°. Um wie viel Grad dreht sich die Figur insgesamt?", "360°",
     "6 · 60° = 360°. Es entsteht ein Sechseck.")
calc("Wie groß muss der Drehwinkel sein, damit „Wiederhole 5-mal: gehe vorwärts, drehe dich um ___°“ ein regelmäßiges Fünfeck ergibt?", "72°",
     "360° : 5 = 72°.", "Insgesamt muss sich die Figur einmal ganz herumdrehen.")
mc("Welche Aussage über Algorithmen im Alltag trifft zu?", ["Navigationsgeräte berechnen mit Algorithmen den kürzesten Weg.",
   "Algorithmen gibt es nur in Computern.", "Algorithmen sind immer geheim.", "Algorithmen gibt es erst seit 2020."], 0,
   "Auch das schriftliche Addieren aus der Grundschule ist ein Algorithmus.")
order("Ordne die Schritte, um ein eigenes kleines Programm zu entwickeln.", ["Idee beschreiben", "Ablauf als Struktogramm planen",
      "in der Programmierumgebung umsetzen", "mit Testfällen prüfen", "verbessern"], "Planen vor dem Programmieren spart Zeit.")
tf("Bei einer Verzweigung werden immer beide Wege ausgeführt.", False, "Falsch. Je nach Bedingung wird genau einer der Wege ausgeführt.")
calc("x = 4. WENN x > 3 DANN x = x + 10. WENN x > 12 DANN x = x · 2. Welchen Wert hat x am Ende?", "28",
     "x wird zuerst 14. Weil 14 > 12 ist, wird x danach 28.")
mc("Ein Programm soll prüfen, ob eine Zahl gerade ist. Welche Bedingung passt?", ["Rest beim Teilen durch 2 ist 0", "Zahl ist größer als 2",
   "Zahl ist kleiner als 0", "Zahl endet auf 5"], 0, "Gerade Zahlen sind ohne Rest durch 2 teilbar.")
free("Schreibe einen Algorithmus in Worten, der einen Roboter so lange vorwärts fahren lässt, bis er weniger als 10 cm vor einer Wand steht.",
     "Wiederhole, solange der gemessene Abstand mindestens 10 cm beträgt: fahre ein Stück vorwärts und miss den Abstand erneut. "
     "Wenn der Abstand kleiner als 10 cm ist: halte an.",
     ["Schleife mit Bedingung (solange/bis)", "Abstand messen", "Anhalten am Ende"])

# ------------------------------------------------------------------ Datenbanken und Datenmodelle (7/8)
topic("datenbanken")
mc("Was ist eine Datenbank?", ["eine geordnete Sammlung von Daten, die ein Programm verwaltet", "eine Bank für Geld",
   "eine Sitzbank im Computerraum", "ein einzelnes Foto"], 0, "Datenbanken speichern große Datenmengen so, dass man schnell suchen kann.")
multi("Wo werden im Alltag Datenbanken genutzt?", ["Schulbibliothek", "Online-Shop", "Fahrplanauskunft", "Papierzettel im Portemonnaie"],
      [0, 1, 2], "Fast jeder Dienst im Internet arbeitet mit Datenbanken.")
match("Ordne die Fachbegriffe zu.", [["Datensatz", "eine Zeile der Tabelle"], ["Attribut", "eine Eigenschaft, z. B. Name oder Alter"],
      ["Attributwert", "ein einzelner Eintrag, z. B. „Lea“"], ["Tabelle", "Sammlung gleichartiger Datensätze"]],
      "In einer Schülertabelle ist jede Zeile ein Schüler, jede Spalte ein Attribut.")
mc("Was ist eine Entität in einem Datenmodell?", ["ein Objekt der realen Welt, über das Daten gespeichert werden, z. B. ein Buch",
   "ein Fehler", "eine Spaltenbreite", "eine Farbe"], 0, "Entitäten werden im ER-Modell als Rechteck gezeichnet.")
mc("Was ist ein Attribut?", ["eine Eigenschaft einer Entität, z. B. Titel oder Erscheinungsjahr", "eine Tabelle", "ein Passwort",
   "eine Beziehung"], 0, "Attribute werden im ER-Modell als Ellipsen dargestellt.")
mc("Was beschreibt eine Beziehung (Relation) im ER-Modell?", ["wie Entitäten miteinander verbunden sind, z. B. Schüler leiht Buch",
   "die Farbe der Tabelle", "die Größe der Festplatte", "einen Tippfehler"], 0, "Beziehungen zeichnet man als Raute.")
match("Ordne die Symbole des ER-Modells zu.", [["Rechteck", "Entitätstyp"], ["Ellipse", "Attribut"], ["Raute", "Beziehung"]],
      "So zeichnet man Datenmodelle einheitlich.")
mc("Was ist ein Primärschlüssel?", ["ein Attribut, das jeden Datensatz eindeutig kennzeichnet", "das Passwort der Datenbank",
   "der erste Buchstabe im Namen", "der wichtigste Datensatz"], 0, "Beispiel: Ausweisnummer oder Buchnummer.")
mc("Welches Attribut eignet sich am besten als Primärschlüssel für Schülerinnen und Schüler?", ["eine eindeutige Schülernummer",
   "der Vorname", "die Klasse", "das Geburtsjahr"], 0, "Vornamen und Geburtsjahre können mehrfach vorkommen.")
tf("Der Nachname eignet sich gut als Primärschlüssel, weil er immer einzigartig ist.", False,
   "Falsch. Mehrere Personen können denselben Nachnamen haben.")
mc("Ein Kunde kann viele Bestellungen aufgeben, jede Bestellung gehört zu genau einem Kunden. Welche Kardinalität ist das?",
   ["1:n", "1:1", "n:m", "0:0"], 0, "Ein Kunde, viele Bestellungen: eins zu viele.")
mc("Viele Schüler besuchen viele Kurse, und jeder Kurs hat viele Schüler. Welche Kardinalität ist das?", ["n:m", "1:1", "1:n", "keine"], 0,
   "Viele zu viele.")
mc("Jede Person hat genau einen Personalausweis, jeder Ausweis gehört zu genau einer Person. Welche Kardinalität ist das?",
   ["1:1", "1:n", "n:m", "n:1 mit vielen Ausweisen"], 0, "Eins zu eins.")
match("Ordne die Datenbankoperation ihrer Bedeutung zu.", [["Einfügen", "neuen Datensatz hinzufügen"], ["Löschen", "Datensatz entfernen"],
      ["Aktualisieren", "vorhandenen Datensatz ändern"], ["Abfragen", "gezielt Daten heraussuchen"]], "Diese vier Grundoperationen braucht jede Datenbank.")
mc("Ein Schüler zieht um. Welche Operation braucht man?", ["Aktualisieren", "Einfügen", "Löschen", "Sortieren"], 0,
   "Der Datensatz bleibt, nur die Adresse ändert sich.")
mc("Ein neues Buch kommt in die Bibliothek. Welche Operation braucht man?", ["Einfügen", "Aktualisieren", "Löschen", "Filtern"], 0,
   "Ein neuer Datensatz wird angelegt.")
TAB = "Tabelle Buch: (1) „Krabat“, 1971, Jugendbuch; (2) „Faust“, 1808, Drama; (3) „Momo“, 1973, Jugendbuch; (4) „Emil und die Detektive“, 1929, Jugendbuch; (5) „Nathan der Weise“, 1779, Drama."
calc(TAB + " Wie viele Datensätze liefert die Abfrage: Gattung = Jugendbuch?", "3", "Krabat, Momo und Emil und die Detektive.")
calc(TAB + " Wie viele Datensätze liefert die Abfrage: Jahr < 1900?", "2", "Faust (1808) und Nathan der Weise (1779).")
calc(TAB + " Wie viele Datensätze liefert die Abfrage: Gattung = Jugendbuch UND Jahr > 1950?", "2",
     "Krabat (1971) und Momo (1973). Emil ist von 1929.")
calc(TAB + " Wie viele Datensätze liefert die Abfrage: Gattung = Drama ODER Jahr > 1970?", "4",
     "Faust, Nathan (Drama) sowie Krabat und Momo (nach 1970).")
calc(TAB + " Wie viele Attribute hat jeder Datensatz, wenn die Nummer mitgezählt wird?", "4", "Nummer, Titel, Jahr, Gattung.")
short(TAB + " Welcher Titel steht oben, wenn man nach Jahr aufsteigend sortiert?", ["Nathan der Weise", "Nathan"],
      "1779 ist das kleinste Jahr.")
mc("Was ist der Unterschied zwischen UND und ODER in einer Abfrage?", ["UND: beide Bedingungen müssen gelten. ODER: mindestens eine.",
   "Es gibt keinen Unterschied.", "UND liefert immer mehr Treffer.", "ODER liefert nie Treffer."], 0,
   "UND schränkt ein, ODER erweitert die Treffermenge.")
tf("Eine Abfrage mit UND liefert nie mehr Treffer als jede ihrer Einzelbedingungen allein.", True,
   "Richtig. Es müssen ja beide Bedingungen gleichzeitig erfüllt sein.")
mc("Was ist Redundanz in einer Datenbank?", ["dieselben Daten sind mehrfach gespeichert", "die Datenbank ist leer",
   "die Datenbank ist verschlüsselt", "es gibt einen Primärschlüssel"], 0,
   "Redundanz führt leicht zu Widersprüchen, wenn nur eine Kopie geändert wird.")
mc("Warum ist Redundanz problematisch?", ["Ändert man nur eine Kopie, widersprechen sich die Daten.", "Sie macht die Datenbank schneller.",
   "Sie ist verboten.", "Sie löscht Daten."], 0, "Man spricht dann von Inkonsistenz.")
mc("Welchen Vorteil hat eine automatisierte Datenerfassung (z. B. Scannen) gegenüber einer manuellen?", ["schneller und weniger Tippfehler",
   "Sie ist immer kostenlos.", "Sie braucht keinen Strom.", "Sie ist immer fehlerfrei."], 0, "Fehler sind seltener, aber nicht ausgeschlossen.")
order("Ordne die Schritte beim Entwurf einer Datenbank.", ["Sachverhalt beschreiben", "Entitäten und Attribute festlegen",
      "Beziehungen und Kardinalitäten bestimmen", "Tabellen anlegen", "Daten einfügen und abfragen"],
      "Erst das Modell, dann die Umsetzung.")
mc("Für ein soziales Netzwerk wird modelliert: Nutzer – schreibt – Beitrag. Was ist „Beitrag“?", ["ein Entitätstyp", "ein Attribut",
   "eine Beziehung", "ein Primärschlüssel"], 0, "Ein Beitrag hat eigene Attribute wie Text und Datum.")
mc("Im Modell Nutzer – folgt – Nutzer: Welche Kardinalität hat „folgt“?", ["n:m", "1:1", "1:n", "keine"], 0,
   "Ein Nutzer kann vielen folgen und viele Follower haben.")
multi("Welche Attribute könnte die Entität „Nutzer“ in einem sozialen Netzwerk haben?", ["Benutzername", "Geburtsdatum", "Profilbild",
      "folgt"], [0, 1, 2], "„folgt“ ist eine Beziehung zwischen Nutzern, kein Attribut.")
mc("Was lässt sich aus der Datenbank eines sozialen Netzwerks über eine Person ableiten?", ["Interessen, Freundeskreis und Tagesablauf",
   "nur der Vorname", "gar nichts", "nur das Wetter"], 0, "Aus vielen kleinen Daten entsteht ein genaues Profil.")
tf("Durch das Verknüpfen mehrerer Tabellen kann man neue Informationen gewinnen.", True,
   "Richtig. Verbindet man z. B. Ausleihen mit Schülern, sieht man, wer welches Buch hat.")
mc("Warum interessieren sich Firmen für große Datenmengen (Big Data)?", ["um Verhalten vorherzusagen und Werbung zu verkaufen",
   "um Speicherplatz zu verschwenden", "weil es Pflicht ist", "um Strom zu erzeugen"], 0, "Daten sind für viele Firmen ein wertvolles Gut.")
cloze("Eine Datenbank besteht aus ___. Jede Zeile einer Tabelle ist ein ___.", [["Tabellen", "Tabelle", "Relationen"], ["Datensatz", "Tupel"]],
      "Spalten heißen Attribute.")
mc("Was ist ein Datenbankmanagementsystem (DBMS)?", ["die Software, mit der Datenbanken angelegt, verwaltet und abgefragt werden",
   "ein Kabel", "eine Tabelle auf Papier", "ein Virus"], 0, "Es sorgt auch dafür, dass mehrere Nutzer gleichzeitig arbeiten können.")
mc("Welche Abfrage findet alle Schüler der Klasse 7b mit einer Note besser als 3?", ["Klasse = 7b UND Note < 3",
   "Klasse = 7b ODER Note < 3", "Note > 3", "Klasse = 7"], 0, "Bei Noten ist ein kleinerer Wert besser.")
tf("Ein Fremdschlüssel verweist auf den Primärschlüssel einer anderen Tabelle.", True,
   "Richtig. So verbindet man Tabellen, z. B. eine Ausleihe mit der Schülernummer.")
mc("In der Tabelle Ausleihe steht bei jeder Ausleihe die Schülernummer. Wie heißt dieses Attribut dort?", ["Fremdschlüssel",
   "Primärschlüssel der Ausleihe", "Entitätstyp", "Kardinalität"], 0, "Es verweist auf die Tabelle Schüler.")
mc("Warum ist eine Datenbank für eine Schulbibliothek besser als eine Liste auf Papier?", ["Man kann schnell suchen, sortieren und Ausleihen verwalten.",
   "Papier ist verboten.", "Datenbanken brauchen keinen Strom.", "Bücher werden dadurch billiger."], 0,
   "Bei Tausenden Büchern wäre eine Papierliste sehr unübersichtlich.")
mc("Welche Daten sollte eine Bibliotheksdatenbank aus Datenschutzgründen NICHT speichern?", ["die Religion der Leserinnen und Leser",
   "die Buchnummer", "das Rückgabedatum", "den Titel des Buches"], 0, "Datensparsamkeit: nur speichern, was für den Zweck nötig ist.")
calc("Eine Tabelle Schüler hat 28 Datensätze und 5 Attribute. Wie viele Attributwerte enthält sie insgesamt?", "140", "28 · 5 = 140 Zellen.")
mc("Welches Wort beschreibt die Verbindung „Schüler leiht Buch“ im ER-Modell?", ["Beziehung", "Attribut", "Primärschlüssel", "Datensatz"], 0,
   "„leiht“ verbindet zwei Entitätstypen.")
tf("Ein Attributwert gehört immer zu genau einem Datensatz und einem Attribut.", True,
   "Richtig. Er steht in einer bestimmten Zeile und Spalte.")
mc("Was bedeutet Transparenz beim Umgang mit Daten?", ["offenlegen, welche Daten gesammelt werden und wofür", "Daten durchsichtig färben",
   "Daten löschen", "Daten verstecken"], 0, "Nach der DSGVO müssen Firmen darüber informieren.")
free("Entwirf ein einfaches Datenmodell für eine Schulbibliothek: Nenne zwei Entitätstypen mit je zwei Attributen und die Beziehung mit Kardinalität.",
     "Entitätstyp Schüler mit Schülernummer und Name, Entitätstyp Buch mit Buchnummer und Titel. Beziehung: Schüler leiht Buch. "
     "Ein Schüler kann viele Bücher leihen, ein Buch ist zu einem Zeitpunkt bei höchstens einem Schüler: 1:n.",
     ["zwei passende Entitätstypen", "je zwei Attribute, möglichst mit Schlüssel", "Beziehung mit plausibler Kardinalität"])

# ------------------------------------------------------------------ Ergänzungen (gleiche Themen, Nummerierung läuft weiter)
def weiter(tid):
    cur["topic"], cur["n"] = tid, sum(1 for t in T if t["topic"] == tid)


weiter("systeme")
mc("Welche Speicherart behält die Daten auch ohne Strom?", ["SSD oder Festplatte", "Arbeitsspeicher (RAM)", "Prozessor-Cache", "Bildschirm"], 0,
   "SSD und Festplatte sind dauerhafte Speicher, der Arbeitsspeicher ist flüchtig.")
mc("Was ist ein Netzwerkprotokoll?", ["eine feste Regel, wie Geräte im Netz Daten austauschen", "ein Kabel", "eine Webseite",
   "eine Liste aller Passwörter"], 0, "Nur wenn sich alle Geräte an dieselben Regeln halten, verstehen sie sich.")
calc("Ein Klassenraum hat 6 Tischgruppen mit je 4 Laptops und einen Lehrerrechner. Wie viele Geräte brauchen eine Netzwerkadresse?", "25",
     "6 · 4 + 1 = 25 Geräte.")

weiter("daten")
mc("Welche Darstellung passt, um die Körpergröße aller Kinder einer Klasse zu vergleichen?", ["Säulendiagramm", "Kreisdiagramm",
   "Liniendiagramm über die Zeit", "Stadtplan"], 0, "Jede Säule steht für ein Kind, man vergleicht die Höhen.")
calc("In einer Umfrage nennen 12 von 48 Kindern Basketball als Lieblingssport. Wie viel Prozent sind das?", "25 %", "12 : 48 = 0,25 = 25 %.")
tf("Ein und dieselben Daten kann man in verschiedenen Diagrammen darstellen.", True,
   "Richtig. Welches Diagramm am besten passt, hängt von der Aussage ab, die man zeigen will.")

weiter("tabellen")
calc("In A1 bis A4 stehen 5, 8, 12 und 15. Was ergibt =SUMME(A1:A4)-MIN(A1:A4)?", "35", "Summe 40, kleinster Wert 5: 40 − 5 = 35.")
mc("Welche Formel berechnet den Durchschnitt der Zellen C2 bis C9?", ["=MITTELWERT(C2:C9)", "=SUMME(C2:C9)", "=MAX(C2:C9)", "=C2/C9"], 0,
   "MITTELWERT teilt die Summe durch die Anzahl der Zahlen.")

weiter("medien")
mc("Welches Format eignet sich gut für ein kurzes animiertes Bild ohne Ton?", ["GIF", "MP3", "PDF", "TXT"], 0,
   "GIF kann einfache Animationen speichern, allerdings mit wenigen Farben.")
calc("Ein Hörbuch hat 3 Kapitel mit 20, 25 und 15 Minuten. Wie viele Minuten dauert es insgesamt?", "60 min", "20 + 25 + 15 = 60 Minuten.")
calc("Ein Handyvideo braucht 100 MB pro Minute. Wie viele MB braucht ein Video von 4 Minuten?", "400 MB", "4 · 100 = 400 MB.")
tf("Eine stärker komprimierte JPEG-Datei ist kleiner, zeigt aber mehr Bildfehler.", True,
   "Richtig. Je stärker die Kompression, desto mehr Details gehen verloren, z. B. sichtbare Blöcke.")
mc("Was bedeutet „Download“?", ["eine Datei vollständig vom Internet auf das eigene Gerät laden", "eine Datei ins Internet hochladen",
   "eine Datei löschen", "eine Datei drucken"], 0, "Das Gegenteil ist der Upload.")
match("Ordne jede Aufgabe dem passenden Werkzeug zu.", [["Ton aufnehmen und schneiden", "Audioeditor"],
      ["Clips zusammenfügen", "Videoschnittprogramm"], ["Fotos zuschneiden", "Bildbearbeitung"]],
      "Für jede Medienart gibt es passende Programme, meist auch kostenlose.")

weiter("recht")
mc("Darf Ben ein Foto, das er selbst von seinem Hund gemacht hat, im Internet veröffentlichen?", ["Ja, er ist der Urheber.",
   "Nein, nie.", "Nur mit Erlaubnis der Nachbarn.", "Nur gegen Gebühr."], 0, "Als Urheber entscheidet er selbst. Tiere haben kein Recht am eigenen Bild.")
tf("Ein Gedicht von Goethe darf man heute frei abdrucken.", True, "Richtig. Goethe starb 1832, seine Werke sind seit Langem gemeinfrei.")

weiter("social")
mc("Was ist ein Algorithmus-Feed im Gegensatz zu einem chronologischen Feed?", ["Er sortiert Beiträge nach vermutetem Interesse statt nach Zeit.",
   "Er zeigt nur alte Beiträge.", "Er zeigt keine Werbung.", "Er sortiert nach dem Alphabet."], 0,
   "Ein chronologischer Feed zeigt das Neueste zuerst.")
mc("Was bedeutet „Clickbait“?", ["reißerische Überschriften oder Bilder, die vor allem Klicks bringen sollen", "ein Computerspiel",
   "eine sichere Webseite", "ein Fehler im Programm"], 0, "Oft hält der Inhalt nicht, was die Überschrift verspricht.")
tf("Auch Kommentare unter Beiträgen können beleidigend und damit strafbar sein.", True,
   "Richtig. Für Beleidigungen gelten online dieselben Gesetze wie offline.")
mc("Jonas bekommt eine Kettennachricht: „Leite das an 10 Leute weiter, sonst passiert dir etwas!“ Was ist richtig?",
   ["nicht weiterleiten und löschen", "an 10 Leute weiterleiten", "an alle Kontakte schicken", "Angst haben"], 0,
   "Kettenbriefe erzeugen nur Druck und Angst. Es passiert nichts, wenn man sie löscht.")
match("Ordne die Begriffe aus Social Media zu.", [["Like", "Zustimmung mit einem Klick"], ["Story", "Beitrag, der nach kurzer Zeit verschwindet"],
      ["Feed", "laufende Liste von Beiträgen"], ["Follower", "Person, die ein Profil abonniert"]], "Diese Begriffe gibt es auf fast allen Plattformen.")
mc("Woran erkennt man Werbung von Influencern?", ["an Hinweisen wie „Anzeige“ oder „Werbung“", "an der Hintergrundmusik",
   "an der Länge des Videos", "gar nicht"], 0, "Die Kennzeichnung ist Pflicht, wird aber nicht immer eingehalten.")
tf("Ein geteiltes Video, das eine Person beleidigt, kann auch für diejenigen Folgen haben, die es weiterleiten.", True,
   "Richtig. Wer verbreitet, macht sich mitverantwortlich und kann sich strafbar machen.")

weiter("datenschutz")
mc("Was sollte man tun, bevor man ein altes Handy verkauft?", ["es auf Werkseinstellungen zurücksetzen und Konten abmelden",
   "nur die Hülle abnehmen", "nichts", "den Akku herausnehmen"], 0, "Sonst kann der Käufer Fotos, Nachrichten und Konten sehen.")
tf("Eine App kann auch dann Daten sammeln, wenn man sie gerade nicht benutzt.", True,
   "Richtig. Darum sollte man Berechtigungen und Hintergrundaktivität prüfen.")
calc("Ein Passwort besteht aus 2 Ziffern. Wie viele Möglichkeiten gibt es?", "100", "10 · 10 = 100. Viel zu wenig für ein sicheres Passwort.")
mc("Welche Information sollte man in einem öffentlichen Profil am ehesten weglassen?", ["die Wohnadresse", "ein Hobby",
   "die Lieblingsmusik", "ein Bild vom Sonnenuntergang"], 0, "Die Adresse verrät, wo man einen findet.")
match("Ordne jeder Gefahr die passende Schutzmaßnahme zu.", [["Passwort erraten", "langes, zufälliges Passwort"],
      ["Passwort gestohlen", "Zwei-Faktor-Anmeldung"], ["Sicherheitslücke", "Updates installieren"]],
      "Mehrere Schutzmaßnahmen zusammen bieten die beste Sicherheit.")

weiter("recherche")
mc("Was bedeutet „Aktualität“ als Kriterium einer Quelle?", ["wie neu die Information ist", "wie viele Bilder sie hat",
   "wie bekannt der Autor ist", "wie lang der Text ist"], 0, "Bei Themen wie Technik oder Politik veraltet Wissen schnell.")
tf("Zwei Personen können bei derselben Suchanfrage unterschiedliche Ergebnisse sehen.", True,
   "Richtig. Standort, Sprache und Verlauf beeinflussen die Trefferliste.")
mc("Ein Bild zeigt eine Person mit sechs Fingern an einer Hand. Was ist wahrscheinlich?", ["Es wurde mit KI erzeugt oder bearbeitet.",
   "Es ist ein ganz normales Foto.", "Die Kamera war kaputt.", "Das Bild ist sehr alt."], 0,
   "KI-Bilder hatten oft Probleme mit Händen und Schrift. Neuere Modelle werden aber besser, daher immer zusätzlich prüfen.")
mc("Welche Suchanfrage findet nur PDF-Dateien zum Thema Klimawandel?", ["Klimawandel filetype:pdf", "Klimawandel -pdf",
   "\"pdf\" Klimawandel site:", "Klimawandel pdf pdf pdf"], 0, "filetype: schränkt auf einen Dateityp ein, das Minus würde PDF ausschließen.")

weiter("eingebettet")
mc("Welcher Sensor erkennt, ob ein Smartphone hochkant oder quer gehalten wird?", ["Beschleunigungs- bzw. Lagesensor", "Mikrofon",
   "Lichtsensor", "Lautsprecher"], 0, "Er misst die Richtung der Schwerkraft.")
calc("Eine Heizungssteuerung schaltet 3-mal am Tag für je 2 Stunden. Wie viele Stunden läuft sie in einer Woche?", "42 h",
     "Pro Tag 6 Stunden, 7 · 6 = 42 Stunden.")
tf("Ein eingebettetes System hat immer einen Bildschirm und eine Tastatur.", False,
   "Falsch. Viele arbeiten unsichtbar im Gerät, z. B. in einem Toaster oder einer Fernbedienung.")
mc("Ein Roboter soll bei Hindernis ausweichen. Welche Struktur braucht das Programm?", ["eine Schleife mit einer Verzweigung darin",
   "nur eine einzige Anweisung", "keine Sensoren", "eine Tabelle"], 0, "Die Schleife prüft ständig, die Verzweigung entscheidet: Hindernis ja oder nein.")
mc("Welcher Aktor passt, um eine Schranke zu öffnen?", ["ein Motor", "ein Lichtsensor", "ein Thermometer", "ein Mikrofon"], 0,
   "Der Motor bewegt die Schranke, ein Sensor erkennt das Auto.")

weiter("algorithmen")
calc("x = 0. Für i von 1 bis 4: x = x + 3. Welchen Wert hat x am Ende?", "12", "Viermal 3 addieren: 12.")
order("Ordne den Algorithmus zum schriftlichen Addieren zweier Zahlen.", ["Zahlen stellengerecht untereinanderschreiben",
      "mit den Einern rechts beginnen", "Ziffern addieren und Übertrag notieren", "zur nächsten Stelle links gehen und wiederholen",
      "Ergebnis ablesen"], "Auch Rechenverfahren aus der Grundschule sind Algorithmen.")
mc("Was ist ein Programmierfehler, bei dem das Programm läuft, aber ein falsches Ergebnis liefert?", ["ein logischer Fehler",
   "ein Stromausfall", "ein Tippfehler im Dateinamen", "ein Hardwaredefekt"], 0, "Logische Fehler findet man nur durch gezieltes Testen.")
tf("Derselbe Algorithmus kann in verschiedenen Programmiersprachen umgesetzt werden.", True,
   "Richtig. Der Algorithmus ist die Idee, das Programm die Umsetzung in einer bestimmten Sprache.")

weiter("datenbanken")
calc(TAB + " Wie viele Datensätze liefert die Abfrage: Jahr > 1900 UND Jahr < 1972?", "2", "Emil (1929) und Krabat (1971).")
mc("Welche Operation entfernt ein ausgemustertes Buch aus der Datenbank?", ["Löschen", "Einfügen", "Aktualisieren", "Sortieren"], 0,
   "Der ganze Datensatz wird entfernt.")
tf("Ein Primärschlüssel darf in einer Tabelle doppelt vorkommen.", False, "Falsch. Er muss jeden Datensatz eindeutig kennzeichnen.")


def main(out):
    pack = {"subject": "mbi", "version": 1, "title": "Medienbildung und Informatik Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Medienbildung und Informatik Gymnasium Thüringen, Erprobungsfassung 2026/27 (Klassenstufen 5–10); "
                      "Themen aus Klasse 7/8, Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
