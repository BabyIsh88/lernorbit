"""Erzeugt mathewelt/backend/mathewelt/packs/mbi.json (Medienbildung und Informatik, Gymnasium Thüringen, Klasse 5 bis 10).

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
    {"id": "verzeichnisse", "name": "Verzeichnisstrukturen: Dateien, Ordner und Pfade", "grade": "7/8"},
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


# >>> NEU 9/10
# ------------------------------------------------------------------ Komplexe Dokumente und KI-Schreibhilfen (Klasse 9)
TOPICS.append({"id": "texte9", "name": "Komplexe Dokumente und KI-Schreibhilfen", "grade": "9"})
topic("texte9")
mc("Was ist der Hauptvorteil von Formatvorlagen in einem langen Dokument?", ["Änderungen am Aussehen gelten für alle Absätze dieser Vorlage auf einmal",
   "Das Dokument wird automatisch kürzer", "Die Rechtschreibung wird nie falsch", "Das Dokument braucht keinen Speicherplatz"], 0,
   "Ändert man z. B. die Vorlage „Überschrift 1“, passen sich alle Überschriften dieser Ebene an. Das spart Zeit und sorgt für ein einheitliches Aussehen.",
   "Denke an ein Dokument mit 40 Überschriften.")
mc("Warum sollte man Überschriften mit Formatvorlagen statt mit Hand-Formatierung (fett, größer) gestalten?", [
   "Nur so kann das Programm automatisch ein Inhaltsverzeichnis erzeugen", "Fette Schrift ist verboten", "Vorlagen machen die Schrift schöner",
   "Hand-Formatierung funktioniert nicht beim Drucken"], 0,
   "Das Inhaltsverzeichnis liest die Überschriftenvorlagen aus. Nur mit Formatvorlagen erkennt das Programm, was eine Überschrift ist.")
match("Ordne jeder Funktion ihren Zweck zu.", [["Inhaltsverzeichnis", "listet Überschriften mit Seitenzahlen auf"],
      ["Fußnote", "Anmerkung oder Quelle unten auf derselben Seite"], ["Endnote", "Anmerkung oder Quelle gesammelt am Ende des Dokuments"],
      ["Textmarke", "benannte Stelle, zu der man per Verweis springen kann"], ["Seitenumbruch", "erzwingt den Beginn einer neuen Seite"]],
      "Diese Funktionen automatisieren Arbeit, die man sonst von Hand machen und bei jeder Änderung neu prüfen müsste.")
mc("Was geschieht mit einem automatischen Inhaltsverzeichnis, wenn man Überschriften ändert?", ["Man kann es mit „Aktualisieren“ anpassen lassen",
   "Es ändert sich nie wieder", "Es wird gelöscht", "Es muss komplett neu abgetippt werden"], 0,
   "Das Verzeichnis ist ein Feld, das neu aus den Überschriften gebaut wird. Vor dem Abgeben sollte man es aktualisieren.")
tf("Ein Inhaltsverzeichnis, das man von Hand mit Leerzeichen und Punkten abtippt, passt sich bei Änderungen automatisch an.", False,
   "Falsch. Nur ein automatisch erzeugtes Verzeichnis kann aktualisiert werden. Ein abgetipptes bleibt starr und wird schnell falsch.")
mc("Welche Dateiendung hat das offene Standardformat für Textdokumente von LibreOffice?", [".odt", ".mp3", ".png", ".csv"], 0,
   ".odt steht für OpenDocument Text. Das Format ist offen dokumentiert und nicht an ein einzelnes Programm gebunden.")
match("Ordne jede Dateiendung dem passenden Format zu.", [[".txt", "reiner Text ohne Formatierung"], [".odt", "offenes Textdokument mit Formatierung"],
      [".docx", "Textdokument im Format einer verbreiteten Büro-Software"], [".pdf", "Dokument mit festem Layout zum Lesen und Weitergeben"]],
      "Reiner Text ist sehr klein und universell lesbar, ODT und DOCX speichern Formatierung, PDF friert das Aussehen ein.")
mc("Wofür eignet sich das PDF-Format besonders?", ["Das Aussehen eines Dokuments auf allen Geräten gleich zu halten", "Texte gemeinsam live zu bearbeiten",
   "Bilder zu bearbeiten", "Tabellen zu berechnen"], 0,
   "PDF speichert Layout, Schriften und Bilder so, dass das Dokument überall gleich aussieht. Bearbeiten ist dagegen umständlich.")
mc("Welches Format ist für eine Textdatei geeignet, die jedes Programm und jedes Betriebssystem öffnen kann?", [".txt", ".odt", ".pdf", ".docx"], 0,
   "Reiner Text hat keine Formatierung, deshalb kann ihn praktisch jedes Programm lesen.")
tf("In einer .txt-Datei kann man Wörter fett oder kursiv speichern.", False,
   "Falsch. Eine reine Textdatei enthält nur Zeichen, keine Angaben zu Schriftart, Größe oder Auszeichnung.")
mc("Du speicherst dieselbe Seite als .txt und als .odt mit Bildern und Tabellen. Welche Datei ist meist kleiner?", [".txt", ".odt", "beide genau gleich groß",
   "nicht vorhersagbar, Bilder haben keinen Einfluss"], 0,
   "Die .txt enthält nur den Text. In der .odt stecken zusätzlich Formatierung, Bilder und Tabellen.")
cloze("Eine einheitliche Gestaltung von Absätzen erreicht man mit ___.", [["Formatvorlagen", "Formatvorlage", "Absatzvorlagen", "Absatzformatvorlagen"]],
      "Formatvorlagen legen Schrift, Größe, Abstand und mehr für eine Art von Absatz fest.")
cloze("Eine Anmerkung unten auf der Seite heißt ___, am Ende des gesamten Dokuments heißt sie Endnote.", [["Fußnote", "Fussnote"]],
      "Fußnoten stehen am Seitenende, Endnoten gesammelt am Ende.")
mc("Welche Angabe gehört mindestens in ein Quellenverzeichnis?", ["Autor oder Herausgeber, Titel und Jahr bzw. bei Webseiten die Adresse mit Abrufdatum",
   "nur das Wort „Internet“", "die Farbe des Covers", "die Seitenzahl des Inhaltsverzeichnisses"], 0,
   "Andere müssen die Quelle wiederfinden können. Bei Webseiten ändert sich der Inhalt, deshalb ist das Abrufdatum wichtig.")
tf("Wenn man einen Satz fast wörtlich aus einer Webseite übernimmt, reicht es, die Quelle nur ins Verzeichnis am Ende zu schreiben.", False,
   "Falsch. Wörtliche Übernahmen müssen im Text als Zitat gekennzeichnet (Anführungszeichen) und mit Quellenangabe versehen werden.")
mc("Was versteht man unter Plagiat?", ["fremde Texte oder Ideen als eigene auszugeben", "einen Text korrekt zu zitieren", "einen Text zu übersetzen",
   "einen Text zu drucken"], 0,
   "Ein Plagiat ist die Übernahme fremder Leistung ohne Kennzeichnung. In Schule und Studium kann das die Note kosten.")
mc("Wie kennzeichnet man ein wörtliches Zitat in einer Facharbeit richtig?", ["in Anführungszeichen setzen und die Quelle angeben",
   "kursiv schreiben und die Quelle weglassen", "in Klammern setzen ohne Quelle", "gar nicht kennzeichnen, wenn es kurz ist"], 0,
   "Anführungszeichen zeigen, dass die Worte von jemand anderem stammen, die Quellenangabe nennt wen.")
order("Ordne die Schritte zum Einfügen eines automatischen Inhaltsverzeichnisses.", ["Überschriften mit Überschriften-Vorlagen formatieren",
      "Cursor an die gewünschte Stelle setzen", "Einfügen-Menü und Verzeichnis wählen", "Inhaltsverzeichnis erzeugen lassen",
      "nach Änderungen das Verzeichnis aktualisieren"], "Ohne Überschriften-Vorlagen hätte das Programm nichts, woraus es das Verzeichnis bauen kann.")
order("Ordne die Arbeitsschritte beim Erstellen eines längeren Berichts sinnvoll.", ["Thema und Gliederung festlegen", "Material recherchieren und Quellen notieren",
      "Text schreiben und Formatvorlagen nutzen", "Verzeichnisse und Seitenzahlen einfügen", "Korrekturlesen und als PDF speichern"],
      "Erst planen, dann schreiben, dann gestalten und prüfen. Quellen notiert man sofort, sonst findet man sie später kaum wieder.")
mc("Mia und Jonas schreiben gleichzeitig am selben Online-Dokument. Wie nennt man das?", ["kollaboratives Arbeiten", "Kompression", "Backup", "Streaming"], 0,
   "Bei kollaborativer Arbeit bearbeiten mehrere Personen gemeinsam dasselbe Dokument, oft mit Kommentaren und Änderungsverlauf.")
mc("Wozu dient die Funktion „Änderungen nachverfolgen“?", ["Sie zeigt, wer was im Dokument geändert hat, und man kann Änderungen annehmen oder ablehnen",
   "Sie verschlüsselt das Dokument", "Sie druckt das Dokument automatisch", "Sie verkleinert die Datei"], 0,
   "So bleibt bei Gruppenarbeiten nachvollziehbar, wer welchen Vorschlag gemacht hat.")
mc("Wofür sind Kommentare in einem gemeinsamen Dokument gedacht?", ["Hinweise und Fragen an die Mitschreibenden, ohne den Text selbst zu ändern",
   "um den Text zu löschen", "um die Seitenzahl zu ändern", "um das Dokument zu verschlüsseln"], 0,
   "Kommentare stehen am Rand und gehören nicht zum eigentlichen Text.")
tf("Bei gemeinsamer Arbeit an einem Dokument sollte man vorher klären, wer welchen Abschnitt übernimmt.", True,
   "Richtig. Klare Absprachen verhindern doppelte Arbeit und widersprüchliche Änderungen.")
mc("Was ist ein sinnvoller Dateiname für die dritte Fassung eines Referats von Lea zu Klimaschutz?", ["referat_klimaschutz_lea_v3.odt", "Neues Dokument (7).odt",
   "asdf.odt", "referat.odt.odt.odt"], 0,
   "Ein guter Name nennt Inhalt, Person und Version. Er enthält keine Sonderzeichen, die Probleme machen könnten.")
mc("Welche Aufgabe übernimmt eine automatische Rechtschreibprüfung?", ["Sie markiert Wörter, die nicht im Wörterbuch stehen", "Sie versteht den Inhalt des Textes vollständig",
   "Sie garantiert, dass der Text fehlerfrei ist", "Sie überprüft Quellenangaben"], 0,
   "Die Prüfung vergleicht Wörter mit einem Wörterbuch und Regeln. Richtig geschriebene, aber falsch gewählte Wörter bemerkt sie oft nicht.")
tf("Ein Text, den die Rechtschreibprüfung nicht beanstandet, ist garantiert fehlerfrei.", False,
   "Falsch. Die Prüfung erkennt nur Wörter, die nicht im Wörterbuch stehen. Verwechslungen wie „das“ und „dass“ oder falsche Aussagen fallen oft nicht auf.")
mc("Was ist ein Large Language Model (LLM), wie es in Chatbots genutzt wird?", ["ein KI-Modell, das aus sehr vielen Texten gelernt hat, wahrscheinliche Wortfolgen zu erzeugen",
   "eine Datenbank mit geprüften Fakten", "eine Suchmaschine", "ein Antivirenprogramm"], 0,
   "Ein LLM berechnet, welches Wort wahrscheinlich als nächstes folgt. Es „weiß“ nichts im menschlichen Sinn und kann Fehler überzeugend formulieren.")
tf("Ein KI-Chatbot kann Aussagen erfinden, die überzeugend klingen, aber falsch sind.", True,
   "Richtig. Man nennt das „Halluzinieren“. Wichtige Aussagen sollte man deshalb immer in verlässlichen Quellen prüfen.")
mc("Wie nennt man es, wenn eine KI erfundene Fakten oder Quellen als Tatsachen ausgibt?", ["Halluzinieren", "Komprimieren", "Streamen", "Debuggen"], 0,
   "Das Modell erzeugt wahrscheinlich klingenden Text, ohne die Wahrheit zu prüfen.")
mc("Du lässt dir von einer KI ein Zitat samt Quelle nennen. Was ist als Nächstes sinnvoll?", ["die Quelle selbst suchen und das Zitat dort überprüfen",
   "es unverändert übernehmen", "die Quelle löschen", "das Zitat vorsichtshalber verdoppeln"], 0,
   "KI-Programme erfinden manchmal Zitate und Literaturangaben, die es gar nicht gibt.")
mc("Wofür ist ein KI-Textassistent im Schreibprozess besonders gut geeignet?", ["für Vorschläge zur Formulierung und zur Gliederung, die man selbst prüft",
   "als Ersatz für das eigene Denken und die Quellensuche", "für verbindliche Rechtsberatung", "um Quellen zu beglaubigen"], 0,
   "KI kann Anregungen liefern. Verantwortlich bleibt die schreibende Person, die den Text prüft und versteht.")
mc("Wie sollte man KI-Hilfe bei einer Schularbeit angeben?", ["offen kennzeichnen, z. B. mit Hinweis auf Werkzeug und Zweck", "gar nicht erwähnen",
   "nur mündlich nach der Abgabe", "als eigenes Zitat ausgeben"], 0,
   "Transparenz gehört zum fairen Arbeiten. Welche Hilfe erlaubt ist, legt die Lehrkraft fest.")
tf("Wer KI-generierten Text ungeprüft als eigene Leistung abgibt, kann damit gegen Regeln zur Eigenständigkeit verstoßen.", True,
   "Richtig. Auch ohne Plagiat im klassischen Sinn gilt: Was man abgibt, soll die eigene Leistung sein oder offen als Hilfe gekennzeichnet werden.")
mc("Ben tippt sehr lange und vage Aufträge an die KI und wiederholt sie zehnmal. Welcher Hinweis aus dem Lehrplan zur Nachhaltigkeit passt?", [
   "Präzise, kurze Anfragen sparen Rechenleistung und damit Energie", "KI braucht nie Energie", "Je länger, desto umweltfreundlicher",
   "Es spielt keine Rolle, wie oft man fragt"], 0,
   "Jede KI-Anfrage verbraucht Strom in Rechenzentren. Gut überlegte, gezielte Anfragen sind sparsamer.")
mc("Was gehört zu einem sparsamen Umgang mit Papier und Ressourcen beim Arbeiten mit Dokumenten?", ["Dokumente digital austauschen und nur bei Bedarf drucken",
   "jede Fassung ausdrucken", "alle Dateien doppelt ausdrucken", "Entwürfe immer farbig drucken"], 0,
   "Digitale Weitergabe spart Papier und Tinte. Vor dem Drucken hilft die Seitenvorschau.")
match("Ordne den Gestaltungsregeln für einen formellen Brief den Zweck zu.", [["Betreff", "nennt kurz, worum es geht"], ["Anrede", "spricht die Person passend und höflich an"],
      ["Grußformel", "beendet den Brief höflich"], ["Absender", "sagt, von wem der Brief kommt und wie man antwortet"]],
      "Ein formeller Brief folgt festen Regeln, damit der Empfänger Inhalt und Absender schnell erfasst.")
mc("Welche Schriftgestaltung passt am besten zu einem formellen Schreiben?", ["gut lesbare Schrift in üblicher Größe, wenige Hervorhebungen",
   "viele bunte Schriftarten", "sehr kleine Schrift, um Platz zu sparen", "Großbuchstaben im ganzen Text"], 0,
   "Zu viele Farben und Schriften wirken unruhig. Lesbarkeit ist wichtiger als Effekte.")
tf("Zeilenumbrüche mit der Eingabetaste mitten im Satz sind die beste Art, einen Absatz zu formatieren.", False,
   "Falsch. Absätze und Abstände sollte man über Absatzformate regeln. Feste Umbrüche zerstören das Layout, wenn sich Text oder Seitengröße ändern.")
mc("Warum sollte man Einrückungen nicht mit vielen Leerzeichen erzeugen?", ["Das Layout bricht leicht, besser sind Tabulatoren oder Absatzformate",
   "Leerzeichen sind verboten", "Das macht die Datei zu klein", "Leerzeichen zählen als Zeichen für Seitenzahlen"], 0,
   "Mit Leerzeichen zu formatieren ist ungenau und verrutscht schnell. Absatz- oder Tabulatoreinstellungen sind verlässlich.")
mc("Wozu dient eine Dokumentvorlage (Template)?", ["als fertige Grundlage mit Format und Aufbau für neue Dokumente", "als Virenschutz", "zum Verschlüsseln", "zum Komprimieren von Bildern"], 0,
   "Eine Vorlage spart Zeit, wenn man oft gleichartige Dokumente erstellt, z. B. Briefe oder Protokolle.")
cloze("Ein Dokument, das nach festen Regeln immer gleich aufgebaut ist, kann man als ___ speichern.", [["Dokumentvorlage", "Vorlage", "Template"]],
      "Dokumentvorlagen enthalten Seitenformat, Formatvorlagen und Platzhalter.")
mc("Welche Kopf- oder Fußzeilen-Angabe ist sinnvoll in einer Facharbeit?", ["Seitenzahl und Titel", "nur der Hinweis „Seite folgt“", "ein Werbeslogan", "das aktuelle Wetter"], 0,
   "Seitenzahlen helfen beim Orientieren und Zitieren. Sie sollten automatisch eingefügt werden, nicht von Hand.")
tf("Ein Dokument gilt als barrierearm, wenn es klare Überschriften, gut lesbare Schrift und Alternativtexte für Bilder hat.", True,
   "Richtig. Das hilft Menschen mit Sehbehinderung ebenso wie Vorlese-Programmen und der allgemeinen Verständlichkeit.")
mc("Was bedeutet automatisiert erstellte Textzusammenfassung im Vergleich zu einer eigenen Zusammenfassung?", [
   "Sie ist schnell, kann aber Wichtiges auslassen oder verfälschen", "Sie ist immer fehlerfrei", "Sie ist rechtlich geschützt", "Sie ersetzt das Lesen des Originals zuverlässig"], 0,
   "Automatische Zusammenfassungen sparen Zeit, ersetzen aber keine kritische Prüfung am Original.")
short("Wie heißt die Funktion, mit der man sich eine Übersicht aller Überschriften mit Seitenzahlen erzeugen lässt?", ["Inhaltsverzeichnis", "Verzeichnis", "Inhaltsübersicht"],
      "Das Inhaltsverzeichnis wird aus den Überschriftenvorlagen gebaut und lässt sich aktualisieren.")
short("Wie nennt man die Anmerkungen am unteren Seitenrand, in denen oft Quellen stehen?", ["Fußnoten", "Fußnote", "Fussnoten", "Fussnote"],
      "Fußnoten stehen auf derselben Seite wie die Stelle, auf die sie sich beziehen.")
short("Wie nennt man das Übernehmen fremder Texte als eigene?", ["Plagiat", "Plagiieren", "Plagiarismus"], "Plagiate verstoßen gegen die Regeln guten wissenschaftlichen Arbeitens und können Folgen haben.")
short("Welches Dateiformat speichert das Aussehen eines Dokuments fest, sodass es überall gleich angezeigt wird (Abkürzung)?", ["PDF", ".pdf"], "PDF steht für Portable Document Format.")
tf("Gemeinsam bearbeitete Online-Dokumente erlauben, dass mehrere Personen sehen, welche Fassung die aktuelle ist.", True,
   "Richtig. Es gibt nur eine zentrale Fassung, oft mit Versionsverlauf, statt vieler E-Mail-Anhänge.")
free("Beschreibe, wie du eine KI beim Verfassen eines Referats sinnvoll nutzen würdest und wo du sie bewusst nicht einsetzt. Nenne mindestens zwei Beispiele.",
     "Sinnvoll: Gliederungsvorschläge, Formulierungsvarianten, Verständnisfragen. Nicht sinnvoll: Fakten ohne Prüfung übernehmen, Quellen erfinden lassen, den ganzen Text einfach abgeben. Wichtig: Ergebnisse prüfen, Hilfe kennzeichnen.",
     "Nennt mindestens zwei sinnvolle und eine bewusst nicht gewählte Nutzung; erwähnt Prüfen der Ergebnisse oder Kennzeichnen.")


# ------------------------------------------------------------------ Meinungsbildung in digitalen Medienwelten (Klasse 9)
TOPICS.append({"id": "meinung9", "name": "Meinungsbildung: Filterblasen, Plattformen und KI", "grade": "9"})
topic("meinung9")
mc("Was versteht man unter einer Filterblase?", ["Ein Nutzer sieht vor allem Inhalte, die zu seinen bisherigen Interessen und Ansichten passen",
   "einen Wasserfilter im Rechenzentrum", "ein Sicherheitsprogramm gegen Viren", "eine Sammlung gesperrter Webseiten"], 0,
   "Algorithmen wählen aus, was angezeigt wird. Wer nur Passendes sieht, bekommt ein einseitiges Bild von der Welt.")
mc("Was ist eine Echokammer?", ["eine Gruppe, in der sich Gleichgesinnte gegenseitig bestätigen und andere Meinungen kaum vorkommen",
   "ein Raum mit besonders gutem Ton", "eine Videokonferenz mit Hall", "ein Sprachassistent"], 0,
   "In der Echokammer „hallt“ die eigene Meinung zurück. Das kann Ansichten verstärken und verhärten.")
match("Ordne die Begriffe ihrer Erklärung zu.", [["Personalisierung", "Anpassen der Inhalte an eine einzelne Person"],
      ["Profiling", "Zusammenstellen eines Nutzerprofils aus gesammelten Daten"], ["Filterblase", "einseitig passende Auswahl an Informationen"],
      ["Viralität", "schnelle, starke Verbreitung eines Beitrags"], ["Reichweite", "Zahl der Menschen, die einen Beitrag sehen"]],
      "Plattformen sammeln Daten, bilden daraus ein Profil und passen damit Beiträge und Werbung an.")
mc("Wodurch entsteht Personalisierung auf Social-Media-Plattformen hauptsächlich?", ["durch gesammelte Daten über Klicks, Verweildauer und Likes",
   "durch Zufall", "durch die Wetterlage", "durch die Größe des Bildschirms"], 0,
   "Je genauer das Verhalten erfasst wird, desto besser kann der Algorithmus vorhersagen, was Aufmerksamkeit bindet.")
tf("Ein Empfehlungsalgorithmus zeigt allen Nutzerinnen und Nutzern dieselben Beiträge in derselben Reihenfolge.", False,
   "Falsch. Meist wird die Auswahl auf jede Person zugeschnitten, deshalb sehen zwei Leute nie genau denselben Feed.")
mc("Warum verdienen Plattformen daran, wenn Nutzer lange bleiben?", ["Sie können mehr Werbung anzeigen", "Sie sparen Strom", "Sie müssen weniger Daten speichern",
   "Sie brauchen weniger Beiträge"], 0,
   "Verweildauer bedeutet mehr Werbekontakte. Deshalb sortieren Algorithmen oft nach Inhalten, die stark fesseln.")
mc("Welche Inhalte verbreiten sich auf vielen Plattformen besonders schnell?", ["emotionale, überraschende oder empörende Beiträge", "ruhige Sachtexte mit Quellen",
   "lange Tabellen", "technische Handbücher"], 0,
   "Starke Gefühle führen zu Likes, Kommentaren und Teilen. Das belohnt der Algorithmus oft mit Reichweite.")
tf("Was auf einer Plattform viele Likes hat, ist deswegen auch wahr.", False,
   "Falsch. Likes zeigen Aufmerksamkeit und Gefallen, nicht Richtigkeit. Auch Falsches kann sich massenhaft verbreiten.")
mc("Wie kann man aus einer Filterblase herauskommen?", ["bewusst verschiedene Quellen und Sichtweisen nutzen", "nur noch einem Kanal folgen",
   "alle Kommentare ignorieren", "mehr Likes verteilen"], 0,
   "Wer aktiv Medien mit unterschiedlichen Haltungen liest, bekommt ein vollständigeres Bild.")
mc("Welche Maßnahme der Nutzerin hilft, personalisierte Auswahl zu verringern?", ["Tracking einschränken, Verlauf löschen oder chronologische Ansicht wählen",
   "mehr persönliche Daten angeben", "der Plattform das Passwort geben", "nur noch Videos ansehen"], 0,
   "Je weniger Daten die Plattform bekommt oder je weniger sie nutzt, desto weniger personalisiert ist die Auswahl.")
tf("Auch Suchmaschinen können Ergebnisse personalisieren.", True,
   "Richtig. Standort, Sprache und bisherige Suchen können die Reihenfolge der Treffer beeinflussen.")
mc("Welches Ziel verfolgt ein Content-Ranking auf einer Plattform?", ["Beiträge in eine Rangfolge bringen, was zuerst angezeigt wird", "Beiträge zu löschen",
   "Passwörter zu prüfen", "Bilder zu komprimieren"], 0,
   "Die Plattform legt mit ihren Regeln fest, was oben steht und was kaum jemand sieht.")
mc("Was sind „Content-Regeln“ (Community-Richtlinien) einer Plattform?", ["Regeln, welche Inhalte erlaubt sind und was gelöscht oder gesperrt wird",
   "ein Gesetz des Bundestages", "technische Normen für Kabel", "Regeln für Rechenzentren"], 0,
   "Anbieter setzen diese Regeln selbst. Sie wirken wie ein Hausrecht, ergänzend zu staatlichen Gesetzen.")
mc("Warum ist es für die Meinungsvielfalt problematisch, wenn wenige große Konzerne die wichtigsten Plattformen betreiben?", [
   "Sie können mit ihren Regeln und Algorithmen stark beeinflussen, was viele Menschen sehen", "Es gibt dann zu viele Angebote", "Alle Beiträge werden teurer",
   "Die Internetverbindung wird langsamer"], 0,
   "Wenn viele Menschen dieselben Dienste nutzen, haben deren Entscheidungen große Wirkung auf die öffentliche Diskussion.")
match("Ordne die Interessen der Beteiligten zu.", [["Plattformbetreiber", "Gewinn durch Werbung und Daten"], ["Werbetreibende", "Aufmerksamkeit für ihre Produkte"],
      ["Nutzende", "Information, Unterhaltung und Kontakt"], ["Influencer", "Reichweite und Einnahmen durch Kooperationen"]],
      "Beteiligte verfolgen unterschiedliche Ziele. Das hilft zu verstehen, warum Inhalte so aufbereitet sind, wie sie sind.")
cloze("Verdient eine Plattform durch Werbung, nennt man das ___.", [["Monetarisierung", "Monetarisieren"]],
      "Monetarisierung bedeutet, Inhalte oder Aufmerksamkeit in Geld umzuwandeln.")
mc("Was versteht man unter einem Deepfake im Zusammenhang mit Meinungsbildung?", ["ein mit KI erzeugtes oder verändertes Bild, Video oder Tonbeispiel, das täuschend echt wirkt", "ein besonders hochauflösendes Foto",
   "ein verschlüsselter Chat", "eine Datenbank mit Gesichtern"], 0,
   "Deepfakes entstehen mit Verfahren des maschinellen Lernens. Sie können echte Personen Dinge sagen oder tun lassen, die nie stattgefunden haben.")
mc("Welcher Hinweis spricht bei einem Video eher für eine Fälschung?", ["unnatürliche Mimik, Übergänge am Gesichtsrand oder nicht passende Lippenbewegung",
   "eine hohe Zahl von Aufrufen", "ein bekannter Hintergrund", "ein kurzes Video"], 0,
   "Solche Fehler sind Hinweise, aber gute Fälschungen sind kaum zu erkennen. Deshalb zählt zusätzlich die Quelle.")
tf("Wenn ein Video echt aussieht, ist es auch echt.", False,
   "Falsch. Mit KI lassen sich sehr überzeugende Fälschungen erzeugen. Aussehen allein beweist nichts.")
mc("Welche Prüfung hilft bei einem verdächtigen Video am meisten?", ["prüfen, ob seriöse Medien oder die Originalquelle es bestätigen", "mehr Likes abwarten",
   "es sofort weiterleiten", "die Lautstärke ändern"], 0,
   "Eine zweite, unabhängige Quelle ist das wichtigste Prüfmittel.")
mc("Welche Gefahr geht von Deepfakes für die Meinungsbildung aus?", ["Man kann Politikerinnen oder Politikern falsche Aussagen unterschieben und Vertrauen untergraben",
   "Sie machen Videos kleiner", "Sie verbessern die Tonqualität", "Sie beschleunigen das Internet"], 0,
   "Schon der Zweifel, ob etwas echt ist, kann dazu führen, dass man auch echten Aufnahmen nicht mehr glaubt.")
tf("Auch Sprachaufnahmen können mit KI nachgeahmt werden.", True,
   "Richtig. Mit wenigen Sekunden Sprachprobe lassen sich Stimmen täuschend ähnlich nachbilden.")
mc("Was bedeutet automatisierte Desinformation?", ["Falschinformationen werden mit Programmen in großer Menge erzeugt und verbreitet", "Nachrichten werden per Post verschickt",
   "Texte werden korrekturgelesen", "Informationen werden verschlüsselt"], 0,
   "Mit KI und Bots kann man in kurzer Zeit sehr viele Texte und Konten erstellen, die Stimmung machen sollen.")
mc("Was ist ein Social Bot?", ["ein Programm, das automatisch Beiträge schreibt oder Konten betreibt, als wäre es ein Mensch", "ein Kuscheltier-Roboter", "eine Art Virenscanner",
   "ein besonders schneller Browser"], 0,
   "Bots können Beiträge liken, teilen und Trends vortäuschen. Dadurch wirkt eine Meinung verbreiteter, als sie ist.")
mc("Warum können viele Bot-Konten die Meinungsbildung verzerren?", ["Sie täuschen vor, dass eine Ansicht viele Menschen teilen", "Sie machen Webseiten schneller",
   "Sie sparen Strom", "Sie ersetzen Passwörter"], 0,
   "Menschen orientieren sich an dem, was viele andere denken. Bots können diese Wahrnehmung künstlich verändern.")
tf("Zahlen wie Follower oder Likes lassen sich kaufen und sagen deshalb nicht sicher, wie beliebt etwas wirklich ist.", True,
   "Richtig. Es gibt Anbieter, die gefälschte Follower und Likes verkaufen.")
mc("Welche ethische Frage stellt sich beim Einsatz von KI für Nachrichtenempfehlungen?", ["Wer trägt die Verantwortung, wenn Algorithmen bestimmte Gruppen benachteiligen?",
   "Wie groß ist der Bildschirm?", "Welche Farbe hat das Logo?", "Wie lang ist das Netzkabel?"], 0,
   "Transparenz, Verantwortung und Diskriminierung sind zentrale Fragen: Wer legt die Regeln fest und wer prüft sie?")
mc("Was bedeutet algorithmische Verzerrung (Bias)?", ["Das System bevorzugt oder benachteiligt bestimmte Gruppen, weil die Daten oder Regeln einseitig sind",
   "Das System ist besonders schnell", "Das System braucht wenig Strom", "Das System hat keinen Fehler"], 0,
   "Lernt eine KI aus einseitigen Daten, übernimmt sie diese Einseitigkeit, ohne dass es jemand will.")
tf("Ein Algorithmus ist immer neutral, weil er nur rechnet.", False,
   "Falsch. Algorithmen werden von Menschen entworfen und mit Daten trainiert. Ziele und Daten beeinflussen, was herauskommt.")
mc("Was kann Transparenz bei Empfehlungsalgorithmen bedeuten?", ["Nutzende erfahren, nach welchen Kriterien Inhalte angezeigt werden", "Die Plattform ist durchsichtig gestaltet",
   "Der Quellcode darf nicht gelesen werden", "Es gibt keine Werbung"], 0,
   "Wer weiß, wie Inhalte ausgewählt werden, kann sie besser einordnen und bewusster entscheiden.")
mc("Was versteht man unter digitaler Teilhabe?", ["die Möglichkeit, digitale Angebote zu nutzen und sich an gesellschaftlichen Prozessen zu beteiligen",
   "den Besitz möglichst vieler Geräte", "einen schnellen Prozessor", "ein Passwort mit 20 Zeichen"], 0,
   "Teilhabe bedeutet, Zugang, Fähigkeiten und Möglichkeiten zu haben, online mitzureden, zu lernen und Angebote zu nutzen.")
match("Ordne Beispiele den Formen digitaler Teilhabe zu.", [["Online-Petition unterschreiben", "politische Mitwirkung"], ["Lernplattform nutzen", "Bildung"],
      ["Behördentermin online buchen", "Zugang zu Verwaltung"], ["Kommentar in einer Debatte schreiben", "Teilnahme an öffentlicher Diskussion"]],
      "Digitale Angebote erweitern die Möglichkeiten, sich zu beteiligen, wenn alle Zugang und Kompetenz haben.")
mc("Was hindert manche Menschen an digitaler Teilhabe?", ["fehlender Internetzugang, fehlende Geräte oder fehlende Kenntnisse", "zu viele Pixel", "zu lange Passwörter",
   "zu kurze Kabel"], 0,
   "Man spricht von einer „digitalen Spaltung“, wenn nicht alle gleiche Chancen haben.")
tf("Wenn Verwaltungsleistungen nur noch online möglich wären, würde das manche Menschen ausschließen.", True,
   "Richtig. Darum bleiben oft zusätzliche Wege bestehen, etwa persönliche Beratung.")
mc("Was ist der Unterschied zwischen einer redaktionellen Auswahl und einer algorithmischen Auswahl von Nachrichten?", [
   "Redaktion: Menschen entscheiden nach journalistischen Regeln. Algorithmus: Software wählt nach berechneten Kriterien, oft nach Interesse des Nutzers",
   "Es gibt keinen Unterschied", "Algorithmen sind immer unabhängig", "Redaktionen arbeiten nur mit Zufall"], 0,
   "Beide Wege haben Vor- und Nachteile. Redaktionen können selbst Schwerpunkte setzen, Algorithmen zeigen individuell Passendes.")
mc("Welche Kombination ergibt ein möglichst vollständiges Bild bei einer politischen Frage?", ["mehrere Quellen mit unterschiedlichen Perspektiven vergleichen",
   "nur die erste Treffer-Seite lesen", "nur Beiträge von Freunden lesen", "nur Videos mit vielen Likes ansehen"], 0,
   "Unterschiedliche Quellen zeigen unterschiedliche Schwerpunkte. Erst im Vergleich erkennt man, was fehlt.")
order("Ordne die Schritte, wie in einer Filterblase die Auswahl immer einseitiger werden kann.", ["Nutzerin klickt auf Beiträge zu einem Thema",
      "Plattform speichert das Interesse im Profil", "Algorithmus zeigt mehr ähnliche Beiträge", "Nutzerin sieht kaum noch andere Sichtweisen",
      "Das Profil verstärkt sich weiter"], "Es entsteht eine Rückkopplung: Interesse führt zu mehr Passendem und das wiederum zu mehr Interesse.")
cloze("Wenn zwei Personen bei der gleichen Suchanfrage unterschiedliche Treffer sehen, liegt das oft an der ___ der Ergebnisse.", [["Personalisierung"]],
      "Die Ergebnisse werden an Standort, Sprache und bisheriges Verhalten angepasst.")
cloze("Ein Programm, das automatisch wie ein Mensch in sozialen Netzwerken schreibt, heißt Social ___.", [["Bot", "Botnetz"]],
      "Bots können Beiträge in großer Zahl veröffentlichen und Stimmung vortäuschen.")
short("Wie nennt man Bilder, Videos oder Tonaufnahmen, die mit KI täuschend echt gefälscht wurden?", ["Deepfake", "Deepfakes", "Deep Fake"],
      "Der Name verbindet „Deep Learning“ und „Fake“.")
short("Wie nennt man die schnelle, massenhafte Verbreitung eines Beitrags im Netz?", ["Viralität", "viral", "Viralität eines Beitrags", "Viral gehen"],
      "Wie ein Virus verbreitet sich der Beitrag, weil viele ihn teilen.")
tf("Wer Beiträge ohne Prüfung weiterleitet, hilft möglicherweise, Falschinformationen zu verbreiten.", True,
   "Richtig. Jede Weiterleitung vergrößert die Reichweite, auch bei falschen Inhalten.")
tf("Personalisierte Werbung beruht darauf, dass Daten über das Verhalten einer Person gesammelt und ausgewertet werden.", True,
   "Richtig. Je mehr eine Plattform über Interessen weiß, desto gezielter kann sie Werbung ausspielen.")
mc("Wie kann Jonas erkennen, ob ein Beitrag emotional inszeniert ist, um Reaktionen zu erzeugen?", [
   "Auffällige Wörter, Ausrufezeichen, Schreckensbilder und Aufrufe zum sofortigen Teilen", "Der Beitrag enthält Quellenangaben", "Der Beitrag ist ruhig formuliert", "Der Beitrag hat ein Impressum"], 0,
   "Starke Emotionen sollen schnelle Reaktionen auslösen. Das ist ein Warnsignal, nachzudenken und zu prüfen.")
mc("Welche Aussage über „Social Media als Nachrichtenquelle“ stimmt?", ["Dort mischen sich geprüfte Nachrichten mit Meinungen, Werbung und Falschmeldungen", "Dort steht nur Geprüftes",
   "Dort gibt es nie Werbung", "Dort arbeitet immer eine Redaktion"], 0,
   "Soziale Netzwerke sind ein Verteiler, kein Garant für geprüfte Inhalte.")
tf("Je mehr verschiedene unabhängige Quellen eine Aussage bestätigen, desto eher kann man ihr vertrauen.", True,
   "Richtig. Unabhängige Bestätigung durch mehrere Quellen verringert das Risiko, auf einen Einzelfehler oder eine Fälschung hereinzufallen.")
mc("Warum ist eine chronologische Anzeige der Beiträge (neueste zuerst) weniger anfällig für Filterblasen?", ["Es wird nicht nach vermutetem Interesse sortiert, sondern nach Zeit",
   "Sie zeigt nur Werbung", "Sie löscht alte Beiträge", "Sie ist schneller"], 0,
   "Ohne Personalisierung entscheidet nicht das Profil, was oben steht. Man sieht auch Beiträge, die nicht zu den bisherigen Vorlieben passen.")
mc("Welche Frage hilft, die Absicht hinter einem Online-Beitrag zu erkennen?", ["Wer hat den Beitrag erstellt und was könnte er damit erreichen wollen?", "Wie viele Zeichen hat der Beitrag?",
   "Welche Farbe hat der Hintergrund?", "Wie spät wurde er hochgeladen?"], 0,
   "Hinter Beiträgen stehen Interessen wie Information, Werbung oder Einfluss auf Meinungen. Wer sie sucht, kann besser einordnen.")
free("Erkläre mit eigenen Worten, wie eine Filterblase entsteht, und nenne zwei Dinge, die du selbst tun kannst, um dein Bild einer Sache zu erweitern.",
     "Plattform sammelt Daten über Klicks und Interessen, zeigt mehr Ähnliches, andere Sichtweisen kommen kaum vor. Gegenmaßnahmen: verschiedene Quellen und Medien nutzen, Tracking einschränken, bewusst andere Meinungen lesen, Quellen vergleichen.",
     "Nennt Datensammlung, Personalisierung und Rückkopplung; mindestens zwei sinnvolle eigene Maßnahmen.")


# ------------------------------------------------------------------ Desinformation, Hassrede und Quellenprüfung (Klasse 9)
TOPICS.append({"id": "desinfo9", "name": "Desinformation, Hassrede und Quellenprüfung", "grade": "9"})
topic("desinfo9")
match("Ordne die Begriffe ihrer Bedeutung zu.", [["Fehlinformation", "falsche Information, die ohne Absicht verbreitet wird"],
      ["Desinformation", "bewusst verbreitete Falschinformation"], ["Satire", "übertriebene Darstellung zur Kritik oder Unterhaltung"],
      ["Gerücht", "unbestätigte Information, die weitererzählt wird"]],
      "Entscheidend ist die Absicht: Wer bewusst täuscht, betreibt Desinformation, wer sich irrt, verbreitet Fehlinformation.")
mc("Welches Ziel verfolgt Desinformation häufig?", ["Meinungen beeinflussen, Verunsicherung oder Misstrauen erzeugen", "Bilder verkleinern", "Speicher sparen", "Texte korrigieren"], 0,
   "Sie soll gezielt Wirkung erzielen, etwa Stimmung machen, Ängste schüren oder Vertrauen in Institutionen schwächen.")
mc("Was ist ein typisches Merkmal reißerischer Falschmeldungen?", ["starke Gefühle wie Wut oder Angst, aber keine überprüfbaren Quellen",
   "ein Impressum und Quellenangaben", "sachliche Sprache und Datumsangabe", "mehrere Experten, die sich äußern"], 0,
   "Emotionen sollen schnelles Teilen auslösen, bevor jemand prüft.")
mc("Welche Überschrift ist am ehesten Clickbait?", ["„Das glaubst du nicht! Dieser Trick verändert ALLES!“", "„Stadtrat beschließt neuen Radweg“", "„Wetter am Wochenende: Regen im Norden“",
   "„Schule eröffnet Bibliothek neu“"], 0,
   "Clickbait verspricht Spannung, nennt aber keine Information. Der Inhalt enttäuscht oft.")
mc("Welche Frage gehört zur Quellenprüfung?", ["Wer hat das veröffentlicht und woher stammen die Angaben?", "Wie bunt ist die Seite?", "Wie viele Anzeigen gibt es?", "Wie groß ist die Schrift?"], 0,
   "Urheber, Datum, Belege und Interessen sind wichtige Prüfpunkte.")
order("Ordne die Schritte beim Überprüfen einer verdächtigen Meldung.", ["Meldung nicht sofort teilen", "Quelle und Datum prüfen", "mit seriösen Quellen oder Faktenchecks vergleichen",
      "Bild oder Video per Rückwärtssuche prüfen", "erst dann entscheiden, ob man teilt oder meldet"], "Erst prüfen, dann teilen. Jede zusätzliche Quelle erhöht die Sicherheit.")
mc("Was kann eine Rückwärts-Bildersuche zeigen?", ["wo und wann ein Bild schon früher im Netz erschienen ist", "wie viele Pixel ein Bild hat", "wer das Bild bearbeitet hat, mit Sicherheit",
   "ob das Bild schön ist"], 0,
   "Oft stellt sich heraus, dass ein „aktuelles“ Foto in Wahrheit alt ist oder zu einem ganz anderen Ereignis gehört.")
tf("Ein altes Foto kann in einem neuen Zusammenhang gezeigt werden, um etwas Falsches zu behaupten.", True,
   "Richtig. Das ist ein häufiger Trick: echtes Bild, falscher Zusammenhang.")
mc("Was sind Faktencheck-Seiten?", ["Redaktionen oder Organisationen, die Behauptungen überprüfen und ihre Ergebnisse veröffentlichen", "Seiten mit Rezepten", "Anbieter für Videospiele", "Dienste für Passwörter"], 0,
   "Faktenchecks nennen ihre Belege und Quellen offen. Man kann ihre Arbeit nachvollziehen.")
tf("Nur weil eine Webseite professionell gestaltet ist, enthält sie auch zuverlässige Informationen.", False,
   "Falsch. Schöne Gestaltung sagt nichts über die Qualität aus. Entscheidend sind Urheber, Belege und Unabhängigkeit.")
mc("Was verrät das Impressum einer Webseite?", ["wer für den Inhalt verantwortlich ist", "wie schnell die Seite lädt", "wie viele Besucher sie hat", "welche Farben sie nutzt"], 0,
   "In Deutschland müssen die meisten Webseiten ein Impressum mit Namen und Anschrift haben. Fehlt es, ist Vorsicht angebracht.")
mc("Was ist mit „Quellenvielfalt“ gemeint?", ["Man nutzt mehrere unabhängige Quellen mit unterschiedlichen Blickwinkeln", "Man zitiert viele Seiten derselben Firma", "Man liest eine Quelle mehrmals",
   "Man nutzt nur Videos"], 0,
   "Mehrere unabhängige Quellen ergeben ein belastbareres Bild.")
tf("Mehrere Webseiten, die alle denselben Text abgeschrieben haben, zählen als mehrere unabhängige Quellen.", False,
   "Falsch. Wenn alle von derselben Ursprungsquelle abschreiben, ist es faktisch nur eine Quelle.")
mc("Wie prüft man das Interesse hinter einer Quelle?", ["fragen, wer von der Aussage profitiert und wer die Seite finanziert", "die Schriftgröße vergleichen", "die Zahl der Bilder zählen",
   "den Namen der Domain buchstabieren"], 0,
   "Auch seriöse Quellen haben Interessen. Wer sie kennt, kann Aussagen besser einordnen.")
mc("Was bedeutet Primärquelle?", ["ursprüngliches Dokument oder Zeugnis, z. B. Studie, Gesetzestext, Originalrede", "Zusammenfassung durch andere", "ein Kommentar in sozialen Netzen",
   "eine Bildunterschrift"], 0,
   "Sekundärquellen berichten über Primärquellen. Je näher man am Ursprung ist, desto weniger Verfälschung gibt es.")
match("Ordne jede Quelle ihrer Art zu.", [["Originalstudie einer Universität", "Primärquelle aus der Forschung"], ["Zeitungsartikel über die Studie", "Sekundärquelle aus den Medien"],
      ["Gesetzestext im Bundesgesetzblatt", "Primärquelle aus dem Recht"], ["Lexikonartikel", "Sekundärquelle als Nachschlagewerk"]],
      "Primärquellen sind Originale, Sekundärquellen fassen sie zusammen oder deuten sie. Sie sind nützlich, aber ein Schritt vom Original entfernt.")
mc("Was ist Hatespeech (Hassrede)?", ["Äußerungen, die Menschen wegen ihrer Herkunft, Religion, ihres Geschlechts oder Ähnlichem abwerten oder bedrohen", "eine Form von Satire", "ein Spielmodus",
   "ein Fehler im Browser"], 0,
   "Hassrede richtet sich gegen Gruppen oder Personen als Ganzes. Sie kann strafbar sein, z. B. als Volksverhetzung oder Bedrohung.")
tf("Beleidigungen und Bedrohungen im Internet können strafbar sein, auch wenn man sie nur schreibt.", True,
   "Richtig. Online gelten dieselben Strafgesetze wie im Alltag.")
mc("Du siehst einen hasserfüllten Kommentar unter einem Beitrag. Was ist eine sinnvolle Reaktion?", ["melden, Beweise sichern (z. B. Screenshot) und gegebenenfalls sachlich widersprechen oder Hilfe holen",
   "mitmachen und noch eins draufsetzen", "ignorieren und weiterteilen", "den Absender mit Beleidigungen antworten"], 0,
   "Melden und Sichern der Beweise helfen. Auf Beleidigungen mit Beleidigungen zu antworten, verschlimmert die Lage.")
mc("Was bedeutet Netiquette?", ["Verhaltensregeln für respektvollen Umgang im Internet", "eine Schriftart", "ein Netzwerkkabel", "ein Passwortmanager"], 0,
   "Netiquette = Netz + Etikette, also höfliche Regeln für Chats, Foren und Kommentare.")
match("Ordne den Verstoß der passenden Reaktion zu.", [["Beleidigender Kommentar", "bei der Plattform melden"], ["Drohung gegen eine Person", "Anzeige bei der Polizei erwägen und Beweise sichern"],
      ["Verdächtige Nachricht mit Link", "nicht anklicken und löschen"], ["Persönliche Beschimpfung im Klassenchat", "Vertrauenslehrkraft informieren"]],
      "Verschiedene Verstöße brauchen verschiedene Wege. Wichtig ist, nicht allein damit zu bleiben.")
mc("Warum ist es sinnvoll, Beweise wie Screenshots zu sichern, bevor man einen Beitrag meldet?", ["Der Beitrag kann später gelöscht werden, und man braucht einen Beleg", "Screenshots sind verboten", "Das verbessert die Reichweite",
   "Das spart Datenvolumen"], 0,
   "Ohne Beleg kann man später kaum nachweisen, was geschrieben wurde. Persönliche Daten Dritter sollte man nicht weiterverbreiten.")
tf("Cybermobbing hört auf, sobald man das Handy ausschaltet, und hat deshalb kaum Folgen.", False,
   "Falsch. Beiträge können dauerhaft sichtbar sein und sich schnell verbreiten. Betroffene leiden oft stark, auch wenn das Gerät aus ist.")
mc("Wo kann ein Kind oder Jugendlicher anonym Hilfe bei Online-Problemen bekommen?", ["bei Beratungsstellen wie der „Nummer gegen Kummer“ oder bei Vertrauenslehrkräften", "nur im Chat der Täter", "bei keinem",
   "nur bei Werbung"], 0,
   "Hilfe ist kostenlos und oft anonym. Man sollte nicht schweigen, wenn man betroffen ist oder etwas beobachtet.")
mc("Wie kann man als Zuschauer von Mobbing im Netz helfen?", ["Betroffene unterstützen, den Beitrag melden und nicht weiterverbreiten", "Beitrag teilen", "kommentieren und mitlachen", "nichts tun und wegsehen"], 0,
   "Wer nicht mitmacht und Hilfe holt, verhindert, dass sich die Situation verschärft.")
mc("Welche Merkmale zeigt oft politisch motivierte Propaganda?", ["Einfache Feindbilder, starke Emotionen und Aufrufe zum Handeln ohne Belege", "ausgewogene Darstellung mit Quellen", "nüchterne Statistiken",
   "Hinweise auf Gegenpositionen"], 0,
   "Propaganda will überzeugen, nicht informieren. Sie vereinfacht stark und blendet Gegenargumente aus.")
mc("Welche Gestaltungsmittel nutzen politische Videos häufig, um Wirkung zu erzeugen?", ["Musik, schnelle Schnitte, Symbole und emotionale Bilder", "ein leerer Hintergrund", "Texte in kleiner Schrift",
   "Fußnoten mit Quellen"], 0,
   "Bild, Ton und Schnitt wirken auf Gefühle. Wer das erkennt, kann die Botschaft kritischer prüfen.")
tf("Bei politischen Videos lohnt es sich zu fragen, wer sie veröffentlicht und welches Ziel er hat.", True,
   "Richtig. Urheber und Absicht entscheiden, wie man Aussagen einordnet.")
mc("Welcher Zusatz macht eine Statistik besonders verdächtig?", ["Es fehlen Angaben zu Quelle, Zeitraum und Stichprobe", "Die Quelle ist genannt", "Der Zeitraum ist erklärt", "Die Achsen sind beschriftet"], 0,
   "Ohne diese Angaben kann man die Zahl nicht prüfen. Auch abgeschnittene Achsen können täuschen.")
tf("Ein Diagramm, dessen Achse nicht bei 0 beginnt, kann Unterschiede größer aussehen lassen, als sie sind.", True,
   "Richtig. Das ist ein beliebter Trick, um Wirkung zu erzeugen. Deshalb Achsen immer genau ansehen.")
cloze("Eine absichtlich verbreitete Falschinformation nennt man ___.", [["Desinformation", "Desinformationen"]],
      "Fehlinformation ist dagegen unabsichtlich.")
cloze("Respektvolle Regeln für das Miteinander im Netz heißen ___.", [["Netiquette"]],
      "Auch online gilt: Man sollte so schreiben, wie man es persönlich sagen würde.")
short("Wie nennt man erfundene oder irreführende Meldungen, die wie echte Nachrichten aussehen (englischer Begriff)?",
      ["Fake News", "Fake-News", "Fakenews"], "„Fake News“ sollen glaubwürdig wirken, sind aber falsch oder verdreht.")
short("Welche Angabe auf einer Webseite nennt die verantwortliche Person oder Organisation (ein Wort)?", ["Impressum"], "Das Impressum ist in Deutschland für viele Seiten vorgeschrieben.")
short("Wie nennt man Beleidigungen und Schikane über das Internet, die über längere Zeit gegen eine Person gerichtet sind?", ["Cybermobbing", "Cyber-Mobbing", "Mobbing"],
      "Cybermobbing findet in Chats, sozialen Netzwerken oder Spielen statt und kann sehr belasten.")
mc("Wie erkennt man einen Phishing-Link in einer Nachricht am ehesten?", ["Die Adresse passt nicht zum angeblichen Absender und es wird zu schnellem Handeln gedrängt", "Die Nachricht ist kurz", "Der Absender kennt deinen Vornamen",
   "Die Nachricht enthält ein Bild"], 0,
   "Phishing will an Zugangsdaten kommen. Warnzeichen: seltsame Adressen, Zeitdruck, Drohungen oder Gewinnversprechen.")
mc("Ein Beitrag behauptet: „Wissenschaftler haben bewiesen …“ ohne Namen. Was ist sinnvoll?", ["nach der konkreten Studie oder Institution suchen", "es sofort glauben", "es anderen weitererzählen", "es für falsch erklären, ohne zu prüfen"], 0,
   "Vage Berufung auf „Experten“ ist ein Warnzeichen. Gute Quellen nennen Namen, Institut und Veröffentlichung.")
mc("Welche Auswirkung kann Desinformation vor Wahlen haben?", ["Sie kann das Vertrauen in Wahlen und demokratische Institutionen schwächen", "Sie verkürzt die Wahlzeit", "Sie macht die Wahl günstiger",
   "Sie ändert die Wahlkreise"], 0,
   "Wer falsche Behauptungen glaubt, trifft möglicherweise falsche Entscheidungen oder misstraut dem gesamten Verfahren.")
tf("Medienkompetenz heißt auch, sich zu fragen, ob die eigenen Gefühle bei einer Meldung gezielt angesprochen werden.", True,
   "Richtig. Wer starke Reaktionen bemerkt, sollte innehalten und prüfen.")
mc("Was ist eine sinnvolle Planung für ein eigenes Medienprodukt, z. B. ein Aufklärungsvideo zu Desinformation?", ["Ziel, Zielgruppe, Aussage und Quellen festlegen, dann Drehbuch und Umsetzung", "gleich losfilmen ohne Plan",
   "nur Musik aussuchen", "das Produkt von einer KI komplett übernehmen lassen"], 0,
   "Gute Medienprodukte beginnen mit Ziel und Zielgruppe. Danach folgen Planung, Umsetzung, Prüfung und Präsentation.")
order("Ordne die Phasen der Entstehung eines Medienprodukts.", ["Idee und Ziel festlegen", "Material und Quellen sammeln", "Entwurf oder Drehbuch erstellen", "Produzieren und gestalten",
      "Präsentieren und Rückmeldungen auswerten"], "Planen, Produzieren und Auswerten bilden den Kreislauf der Projektarbeit.")
mc("Was gehört bei einem eigenen Medienprodukt zum Urheberrecht?", ["Bilder, Musik und Texte nur mit Erlaubnis oder freier Lizenz nutzen und Quellen nennen", "alles aus dem Netz frei verwenden", "Quellen weglassen",
   "Bilder von anderen mit eigenem Namen versehen"], 0,
   "Fremde Werke sind meist geschützt. Freie Lizenzen wie Creative Commons erlauben Nutzung unter Bedingungen.")
mc("Welche Eigenschaft sollte eine Quelle für eine Facharbeit möglichst haben?", ["nachprüfbar, aktuell und von erkennbaren Urhebern", "anonym und ohne Datum", "nur Meinung ohne Belege", "nur Bilder"], 0,
   "Nachprüfbarkeit ist die Grundlage wissenschaftlichen Arbeitens.")
tf("Auch seriöse Medien machen manchmal Fehler und veröffentlichen Korrekturen.", True,
   "Richtig. Seriöse Quellen zeichnen sich dadurch aus, dass sie Fehler öffentlich korrigieren.")
mc("Welche Frage gehört nicht zur Prüfung der Glaubwürdigkeit?", ["Wie viele Likes hat der Beitrag?", "Wer ist der Autor?", "Gibt es Belege?", "Wann wurde es veröffentlicht?"], 0,
   "Likes zeigen Beliebtheit, nicht Wahrheit. Autor, Belege und Datum sind echte Prüfkriterien.")
tf("Satire ist keine Desinformation, wenn sie erkennbar übertreibt, kann aber ohne den Zusammenhang für echt gehalten werden.", True,
   "Richtig. Satire will überspitzen und kritisieren. Aus dem Zusammenhang gerissen glauben manche Menschen sie trotzdem.")
mc("Welche Aussage über Quellenprüfung mit KI-Chatbots stimmt?", ["Antworten sollte man mit Primär- oder seriösen Quellen gegenprüfen", "Chatbots nennen immer echte Quellen", "Chatbot-Antworten sind amtlich geprüft", "Eine zweite Quelle ist überflüssig"], 0,
   "Chatbots können Fehler und erfundene Quellen enthalten. Prüfen bleibt Aufgabe der Nutzerin oder des Nutzers.")
mc("Warum verbreiten sich Falschmeldungen oft schneller als Richtigstellungen?", ["Sie sind meist überraschender und emotionaler, Richtigstellungen sind sachlicher", "Sie sind kürzer als Richtigstellungen", "Sie werden automatisch bevorzugt, weil sie falsch sind", "Das ist nur Zufall"], 0,
   "Überraschung und Empörung sorgen für Aufmerksamkeit. Nüchterne Korrekturen erreichen oft weniger Menschen.")
free("Wähle eine aktuelle Meldung (oder eine erfundene Beispielmeldung) und beschreibe in fünf Schritten, wie du sie auf Glaubwürdigkeit prüfst.",
     "Etwa: 1. Wer hat es veröffentlicht? 2. Datum prüfen. 3. Belege und Quellen suchen. 4. Mit anderen unabhängigen Quellen oder Faktencheck vergleichen. 5. Bilder per Rückwärtssuche prüfen und eigene Gefühle beachten.",
     "Mindestens vier nachvollziehbare Prüfschritte (Urheber, Datum, Belege, Vergleich mit weiteren Quellen).")


# ------------------------------------------------------------------ Digitale Spielwelten (Klasse 10)
TOPICS.append({"id": "spiele10", "name": "Digitale Spielwelten analysieren und gestalten", "grade": "10"})
topic("spiele10")
match("Ordne die Spielmodi ihrer Beschreibung zu.", [["Einzelspielermodus", "Eine Person spielt allein gegen das Spiel"], ["Mehrspielermodus", "Mehrere Personen spielen zusammen oder gegeneinander"],
      ["kooperativ", "Spielende verfolgen ein gemeinsames Ziel"], ["kompetitiv", "Spielende treten gegeneinander an"]],
      "Viele Spiele bieten mehrere Modi. Kooperativ bedeutet zusammenarbeiten, kompetitiv gegeneinander antreten.")
mc("Was bedeutet „online“ bei einem Computerspiel?", ["Das Spiel braucht eine Internetverbindung oder nutzt sie zum Spielen mit anderen", "Das Spiel hat besonders gute Grafik", "Das Spiel läuft nur auf Konsolen", "Das Spiel ist kostenlos"], 0,
   "Online-Spiele senden Daten über das Netz, etwa für Mehrspielermodus, Updates oder Speicherstände.")
mc("Welches Spiel kann man in der Regel ohne Internetverbindung spielen?", ["ein Offline-Spiel", "ein reines Online-Spiel", "ein Spiel mit Onlinezwang", "ein Cloud-Spiel"], 0,
   "Offline-Spiele laufen komplett auf dem Gerät. Bei Onlinezwang muss die Verbindung dauerhaft bestehen.")
mc("Was ist mit „Onlinezwang“ bei Spielen gemeint?", ["Das Spiel funktioniert nur mit bestehender Internetverbindung", "Man muss mindestens eine Stunde täglich spielen", "Man muss Freunde einladen", "Man darf nicht offline sein"], 0,
   "Das kann für Kopierschutz, Mehrspieler-Funktionen oder Datensammlung genutzt werden und ist für Spielende oft ein Nachteil.")
mc("Was bedeutet „Free-to-play“?", ["Das Spiel kann kostenlos gestartet werden, Einnahmen kommen aus Werbung oder Käufen im Spiel", "Das Spiel ist rechtlich frei", "Das Spiel hat keine Regeln", "Das Spiel kostet immer einmalig Geld"], 0,
   "Kostenlos heißt nicht ohne Kosten. Viele Anbieter verdienen über Zusatzkäufe, Werbung oder Daten.")
match("Ordne den Geschäftsmodellen die passende Beschreibung zu.", [["Einmalkauf", "Man zahlt einmal und besitzt das Spiel"], ["Abonnement", "Man zahlt regelmäßig für den Zugang"],
      ["In-App-Kauf", "Man zahlt im Spiel für Zusatzinhalte"], ["Werbefinanzierung", "Der Anbieter verdient an eingeblendeter Werbung"]],
      "Es gibt viele Wege, mit Spielen Geld zu verdienen. Welcher gewählt wird, beeinflusst auch das Spieldesign.")
mc("Was ist „Pay to win“?", ["Spielvorteile lassen sich mit echtem Geld kaufen, sodass zahlende Spielende im Vorteil sind", "ein Preisausschreiben", "ein Turnier mit Preisen", "ein Zahlungsdienst"], 0,
   "Das kann Wettbewerb unfair machen, weil nicht Können, sondern Geld entscheidet.")
mc("Was sind Lootboxen?", ["Zufallsbehälter, die man gegen Geld oder Spielwährung öffnet und deren Inhalt vorher unbekannt ist", "Kisten mit Hardware", "Lagerräume für Spielstände", "Werbepakete"], 0,
   "Der Reiz liegt in der Überraschung. Weil der Gewinn vom Zufall abhängt, werden sie oft mit Glücksspiel verglichen.")
tf("Lootboxen funktionieren ähnlich wie Glücksspiel, weil man Geld für einen zufälligen Gewinn einsetzt.", True,
   "Richtig. Darum werden sie in manchen Ländern streng reguliert oder diskutiert, besonders wegen des Jugendschutzes.")
mc("Was sind „Streaks“ in Apps und Spielen?", ["Serien täglicher Nutzung, die belohnt werden und bei einer Pause verfallen", "Videos von Spielen", "Fehlermeldungen", "Rabatte"], 0,
   "Die Angst, die Serie zu verlieren, bindet Spielende. Das kann zu Zwang statt Spaß führen.")
match("Ordne den Mechanismus dem Ziel des Anbieters zu.", [["Tägliche Belohnung", "häufige Rückkehr der Spielenden fördern"], ["Zeitlich begrenztes Angebot", "schnelle Kaufentscheidung auslösen"],
      ["Rangliste", "Vergleich und Wettbewerb anregen"], ["Fortschrittsbalken", "zum Weiterspielen motivieren"]],
      "Viele Spielmechaniken sind gezielt darauf angelegt, Aufmerksamkeit und Spielzeit zu erhöhen.")
mc("Warum können Zeitlimits bei Angeboten („Nur noch 2 Stunden!“) problematisch sein?", ["Sie erzeugen Druck und verleiten zu schnellen Käufen", "Sie sind verboten", "Sie sparen Strom", "Sie verbessern die Grafik"], 0,
   "Künstliche Verknappung nutzt aus, dass Menschen Angst haben, etwas zu verpassen.")
tf("Spielwährung wie „Gems“ oder „Coins“ kann dazu führen, dass man den Überblick über echte Geldausgaben verliert.", True,
   "Richtig. Wer erst Geld in Spielwährung umtauscht, rechnet den Preis oft nicht mehr in Euro.")
mc("Jonas hat in einer App 20-mal je 4,99 € für Spielwährung ausgegeben. Wie viel hat er insgesamt ausgegeben?", ["99,80 €", "24,95 €", "9,98 €", "100,80 €"], 0,
   "20 · 4,99 € = 99,80 €. Kleine Beträge summieren sich schnell.", "Rechne 20 · 5 € und ziehe 20 · 0,01 € ab.")
calc("Lea gibt im Monat im Spiel durchschnittlich 3,50 € aus. Wie viel Euro sind das in einem Jahr?", "42 €", "12 · 3,50 € = 42 €.")
calc("In einer Kiste sind mit 2 % Wahrscheinlichkeit ein seltenes Objekt. Wie viele seltene Objekte erwartet man im Durchschnitt bei 200 geöffneten Kisten?", "4",
     "2 % von 200 = 4. Einzelne Spieler können aber deutlich mehr oder weniger bekommen.")
mc("Welche Risiken können mit exzessivem Computerspielen verbunden sein?", ["Schlafmangel, Vernachlässigung anderer Aktivitäten, im Extremfall Abhängigkeit", "bessere Noten in allen Fächern", "weniger Wasserverbrauch", "mehr freie Zeit"], 0,
   "Spielen ist für die meisten unproblematisch. Warnzeichen sind Kontrollverlust, Rückzug und Vernachlässigung von Schule und Freunden.")
mc("Welche Chancen können Computerspiele bieten?", ["Training von Reaktion, Planung und Zusammenarbeit sowie Kontakt mit Gleichgesinnten", "Pflicht zur Werbung", "Ersatz für Schlaf", "bessere Gesundheit ohne Bewegung"], 0,
   "Spiele können Lernen, Kreativität und soziale Kontakte fördern, wenn die Nutzung bewusst erfolgt.")
tf("Computerspiele können auch zum Lernen genutzt werden, etwa als Lernspiele oder Simulationen.", True,
   "Richtig. Serious Games und Simulationen vermitteln Wissen spielerisch.")
mc("Was zeigt ein Hinweis auf Abhängigkeit beim Spielen?", ["Man kann nicht aufhören, vernachlässigt Schule und Freunde und ist ohne Spiel gereizt", "Man spielt am Wochenende gelegentlich", "Man spielt gern mit Freunden", "Man spielt ein bestimmtes Genre"], 0,
   "Entscheidend ist nicht die Stundenzahl allein, sondern der Kontrollverlust und die Folgen für den Alltag.")
mc("Wer vergibt in Deutschland die Alterskennzeichen für Computerspiele?", ["die USK (Unterhaltungssoftware Selbstkontrolle) mit Prüfern", "die Schulen", "die Spielehersteller allein", "die Eltern"], 0,
   "Die USK-Kennzeichen sind gesetzlich vorgeschrieben (Jugendschutzgesetz) und zeigen, ab welchem Alter ein Spiel freigegeben ist.")
match("Ordne dem USK-Kennzeichen das Alter zu.", [["USK 0", "ohne Altersbeschränkung"], ["USK 6", "ab 6 Jahren"], ["USK 12", "ab 12 Jahren"], ["USK 16", "ab 16 Jahren"], ["USK 18", "ab 18 Jahren"]],
      "Die Kennzeichen sind 0, 6, 12, 16 und 18.")
mc("Was bedeutet USK 16?", ["Freigegeben ab 16 Jahren", "Spiel dauert 16 Stunden", "Das Spiel hat 16 Level", "Das Spiel kostet 16 Euro"], 0,
   "Die Zahl nennt das Mindestalter.")
tf("Die Alterskennzeichnung sagt, wie schwer ein Spiel ist.", False,
   "Falsch. Die USK bewertet, ob Inhalte für Kinder und Jugendliche eines Alters geeignet sind, nicht den Schwierigkeitsgrad.")
mc("Was bedeutet die Hinweisangabe „In-Game-Käufe“ bei der Alterskennzeichnung?", ["Es gibt Kaufmöglichkeiten im Spiel", "Das Spiel enthält Gewalt", "Das Spiel ist kostenlos", "Das Spiel hat Musik"], 0,
   "Solche Zusatzhinweise (Deskriptoren) informieren Eltern und Spielende über Risiken außerhalb des Inhalts.")
mc("Was ist Altersverifikation?", ["eine Prüfung, ob jemand tatsächlich das nötige Alter hat", "die Datensicherung eines Spiels", "ein Update", "eine Übersetzung"], 0,
   "Einfaches Anklicken „Ich bin 18“ ist keine echte Prüfung. Sicherere Verfahren prüfen z. B. einen Ausweis.")
tf("Eine Alterskennzeichnung ersetzt die Verantwortung der Erziehenden, mit den Kindern über Spiele zu sprechen.", False,
   "Falsch. Sie ist eine Orientierung, kein Ersatz für Begleitung und Gespräche.")
mc("Welche Einstellungen helfen, die Nutzung von Spielen im Familienkreis zu begrenzen?", ["Jugendschutzeinstellungen mit Zeitlimit und Kaufsperre", "höhere Auflösung", "bessere Soundkarte", "ein größerer Bildschirm"], 0,
   "Konsolen und Smartphones bieten Kinderschutz-Funktionen: Spielzeit, Kaufsperre, Kontaktbeschränkungen.")
mc("Wie nennt man Computerspiele als Teil der Kultur, mit eigenen Gemeinschaften (Fans, Turniere, Videos)?", ["Spielkultur", "Schaltkreis", "Softwarepflege", "Codierung"], 0,
   "Zur Spielkultur gehören Fanart, Let’s Plays, E-Sport und Gemeinschaften, die sich über Spiele definieren.")
match("Ordne die Begriffe der Spielkultur zu.", [["E-Sport", "wettbewerbsmäßiges Spielen von Computerspielen"], ["Let’s Play", "Video, in dem jemand ein Spiel kommentiert"],
      ["Mod", "von Fans veränderte oder erweiterte Spielversion"], ["Clan oder Gilde", "feste Spielergemeinschaft"]],
      "Spielende sind oft auch Gestaltende, die Inhalte erstellen und teilen.")
mc("Welche Aussage über Geschlechterbilder in Computerspielen stimmt?", ["Manche Spiele zeigen Klischees, andere durchbrechen sie", "Alle Spiele sind frei von Klischees", "In Spielen kommen nur Frauen vor", "Klischees gibt es nur in Büchern"], 0,
   "Man kann Figuren und Geschichten kritisch betrachten: Wer wird wie dargestellt und warum?")
tf("Gewaltdarstellungen in Spielen können unterschiedlich wirken und werden deshalb im Jugendschutz besonders betrachtet.", True,
   "Richtig. Alter, Umfeld und Darstellung spielen eine Rolle. Deshalb gibt es Altersfreigaben.")
mc("Was ist ein sinnvoller Umgang mit Gewaltspielen?", ["Altersfreigaben beachten, Inhalte einordnen und über Eindrücke sprechen", "alles spielen, ohne nachzudenken", "Gewalt als Vorbild nehmen", "nie darüber reden"], 0,
   "Kritisches Einordnen hilft zu unterscheiden zwischen Spiel und Wirklichkeit.")
mc("Welche Aufgabe hat das Spielprinzip „Belohnung und Fortschritt“?", ["Es motiviert durch Erfolge, Level und Abzeichen zum Weiterspielen", "Es spart Speicher", "Es verhindert Updates", "Es beendet das Spiel"], 0,
   "Das Belohnungssystem ist ein Kern vieler Spiele. Es wird auch außerhalb von Spielen eingesetzt.")
mc("Was versteht man unter Gamification?", ["Spielelemente wie Punkte und Level in nicht spielerischen Zusammenhängen, z. B. in Lern-Apps", "Computerspiele zu verbieten", "Spielkonsolen zu reparieren", "Filme zu Spielen zu machen"], 0,
   "Gamification nutzt Spielprinzipien, um Verhalten zu motivieren, etwa beim Vokabellernen oder Sport.")
tf("Punkte, Level und Abzeichen findet man nicht nur in Spielen, sondern auch in Lern-Apps und Fitness-Apps.", True,
   "Richtig. Das ist Gamification, die Übertragung von Spielprinzipien in andere Lebensbereiche.")
order("Ordne die Schritte beim Entwickeln eines einfachen Spiels in einer grafischen Programmierumgebung.", ["Spielidee und Regeln festlegen", "Figuren und Hintergrund gestalten", "Bewegung und Steuerung programmieren",
      "Punkte und Spielende umsetzen", "testen, Fehler beheben und verbessern"], "Man beginnt mit der Idee, baut dann das Spiel Stück für Stück auf und testet immer wieder.")
mc("In einem einfachen Spiel soll eine Figur bei Berührung mit einem Hindernis ein Leben verlieren. Welche Struktur wird gebraucht?", ["Eine Verzweigung: wenn Figur Hindernis berührt, dann Leben − 1", "Nur eine Schleife ohne Bedingung", "Eine Tabelle ohne Daten", "Keine Struktur"], 0,
   "Bedingte Anweisungen (wenn … dann …) prüfen Ereignisse im Spiel.")
mc("Wozu dient in einem Spiel eine Variable wie „punkte“?", ["Sie speichert einen Wert, der sich im Spielverlauf ändern kann", "Sie legt das Aussehen der Figur fest", "Sie sperrt das Spiel", "Sie sendet Daten ins Internet"], 0,
   "Variablen merken sich Zustände wie Punkte, Leben oder Zeit.")
calc("punkte = 0. Bei jedem gefangenen Stern gilt punkte = punkte + 10. Wie viele Punkte hat man nach 7 Sternen?", "70", "7 · 10 = 70.")
calc("leben = 3. Bei jedem Treffer gilt leben = leben − 1. Nach wie vielen Treffern ist leben = 0?", "3", "3 − 1 − 1 − 1 = 0. Nach drei Treffern endet das Spiel.")
mc("Wie nennt man in der Programmierung den Ablauf, der ständig wiederholt wird, solange das Spiel läuft?", ["Hauptschleife (Game Loop)", "Datenbank", "Fußnote", "Dokumentvorlage"], 0,
   "In der Schleife werden Eingaben gelesen, Zustände berechnet und das Bild neu gezeichnet.")
tf("In grafischen Programmierumgebungen wie Scratch setzt man Programme aus Blöcken zusammen.", True,
   "Richtig. Blockbasierte Umgebungen machen die Struktur sichtbar und vermeiden viele Tippfehler.")
mc("Was bedeutet es, ein Spiel zu „modellieren“?", ["Regeln, Objekte und Abläufe vor dem Programmieren beschreiben", "Figuren aus Ton formen", "das Spiel zu verkaufen", "Spielstände zu löschen"], 0,
   "Ein Modell legt fest, welche Objekte es gibt, welche Eigenschaften sie haben und wie sie sich verhalten.")
cloze("Spielende, die zusammen ein gemeinsames Ziel verfolgen, spielen ___.", [["kooperativ", "kooperativ miteinander", "gemeinsam"]],
      "Das Gegenteil ist kompetitiv: Spielende treten gegeneinander an.")
cloze("Die Altersfreigabe von Computerspielen in Deutschland vergibt die ___.", [["USK"]],
      "USK steht für Unterhaltungssoftware Selbstkontrolle.")
short("Wie nennt man den Spielmechanismus, bei dem man Zufallsbelohnungen für Geld öffnet (Anglizismus, ein Wort)?", ["Lootbox", "Lootboxen", "Loot-Box", "Loot Box"],
      "Der Inhalt ist vorher unbekannt, daher der Vergleich mit Glücksspiel.")
short("Wie nennt man es, wenn Spielelemente wie Punkte und Abzeichen in andere Bereiche übertragen werden?", ["Gamification", "Gamifizierung", "Spielifizierung"],
      "Gamification soll durch Spielprinzipien motivieren.")
free("Wähle ein Spiel oder eine App, die du kennst, und beschreibe zwei Mechanismen, die zum Weiterspielen motivieren (z. B. Streaks, Belohnungen). Bewerte, wann das hilfreich und wann problematisch sein kann.",
     "Beispiele: tägliche Belohnung oder Streak; Ranglisten; zeitlich begrenzte Angebote. Hilfreich: Motivation, Lernerfolg. Problematisch: Druck, Zeitverlust, unbedachte Käufe.",
     "Zwei Mechanismen sinnvoll beschrieben und mit Vor- und Nachteil bewertet.")


# ------------------------------------------------------------------ Netzwerke und Kommunikation im Internet (Klasse 10)
TOPICS.append({"id": "netz10", "name": "Netzwerke, Internet und Namensauflösung", "grade": "10"})
topic("netz10")
match("Ordne den Netzwerkarten ihre Reichweite zu.", [["LAN", "lokales Netz, z. B. in Schule oder Wohnung"], ["WAN", "Netz über große Entfernungen, z. B. zwischen Städten"],
      ["Internet", "weltweiter Verbund vieler Netze"], ["WLAN", "drahtloses lokales Netz"]],
      "LAN = Local Area Network, WAN = Wide Area Network. Das Internet verbindet viele einzelne Netze.")
mc("Wofür steht die Abkürzung LAN?", ["Local Area Network", "Large Access Node", "Long Automatic Net", "Link And Notify"], 0,
   "Ein LAN ist ein Netz auf kleinem Raum, z. B. in einer Schule.")
mc("Was ist ein Router?", ["ein Gerät, das Datenpakete zwischen Netzen weiterleitet, z. B. zwischen Heimnetz und Internet", "ein Speichermedium", "ein Bildschirm", "ein Druckertreiber"], 0,
   "Der Router wählt für jedes Paket den Weg ins richtige Netz.")
mc("Welche Aufgabe hat ein Switch in einem lokalen Netz?", ["Er verbindet Geräte im selben Netz und leitet Daten gezielt an das Zielgerät", "Er verschlüsselt alle Daten", "Er ersetzt den Router im Internet", "Er speichert Webseiten"], 0,
   "Ein Switch lernt, welches Gerät an welchem Anschluss hängt, und schickt die Daten nur dorthin.")
tf("Ein WLAN-Router im Haushalt verbindet das Heimnetz mit dem Internet.", True,
   "Richtig. Er ist Übergang zwischen lokalem Netz und dem Netz des Anbieters.")
mc("Was ist das Smart-Home-Netz in einer Wohnung?", ["ein lokales Netz, in dem vernetzte Geräte wie Lampen oder Thermostate kommunizieren", "ein Verzeichnis im Internet", "eine Online-Bank", "ein Kabel"], 0,
   "Smart-Home-Geräte hängen meist im selben lokalen Netz und werden über eine App oder Zentrale gesteuert.")
mc("Welche Eigenschaft unterscheidet das Internet von einem einzelnen LAN?", ["Es besteht aus vielen verbundenen Netzen und gehört keiner einzelnen Person", "Es ist immer kabellos", "Es hat nur einen Server", "Es steht nur in Schulen"], 0,
   "Das Internet ist ein Netz der Netze, zusammengeschlossen über einheitliche Protokolle.")
mc("Warum brauchen Geräte im Internet gemeinsame Protokolle?", ["Nur mit festgelegten Regeln für den Datenaustausch verstehen sich Geräte verschiedener Hersteller",
   "Protokolle machen Kabel überflüssig", "Protokolle sind Sitzungsnotizen im Unterricht", "Protokolle zeichnen Bilder"], 0,
   "Ein Protokoll legt fest, wie Daten aufgebaut sein müssen und wie Sender und Empfänger sich abstimmen.")
match("Ordne dem Protokoll seinen Zweck zu.", [["HTTP/HTTPS", "Übertragen von Webseiten"], ["SMTP", "Versenden von E-Mails"], ["IP", "Adressierung und Weiterleitung von Paketen"], ["DNS", "Umwandlung von Namen in IP-Adressen"]],
      "Im Internet arbeiten viele Protokolle zusammen, jedes mit einer klaren Aufgabe.")
mc("Was bedeutet Paketvermittlung?", ["Daten werden in kleine Pakete zerlegt, die einzeln und möglicherweise auf verschiedenen Wegen zum Ziel gelangen", "Daten werden per Post verschickt", "Daten werden nur auf CD gespeichert", "Pakete werden verschlüsselt gelöscht"], 0,
   "Die Zerlegung macht das Netz robust und erlaubt, dass viele Teilnehmer dieselben Leitungen gleichzeitig nutzen.")
mc("Warum werden große Dateien im Internet in Pakete zerlegt?", ["Die Leitungen können so von vielen gleichzeitig genutzt werden, und verlorene Teile lassen sich neu senden", "Damit die Datei kleiner wird", "Damit sie verschlüsselt ist", "Damit sie weniger kostet"], 0,
   "Geht ein Paket verloren, muss nur dieses neu gesendet werden, nicht die ganze Datei.")
tf("Alle Pakete einer Datei nehmen immer denselben Weg durch das Netz.", False,
   "Falsch. Jedes Paket wird einzeln weitergeleitet und kann einen anderen Weg nehmen. Am Ziel werden sie wieder zusammengesetzt.")
order("Ordne den Weg einer Nachricht durch das Netz.", ["Nachricht wird in Pakete zerlegt", "Jedes Paket erhält Absender- und Zieladresse", "Router leiten die Pakete Schritt für Schritt weiter",
      "Pakete kommen beim Ziel an", "Empfänger setzt die Pakete wieder zusammen"], "Paketierung, Adressierung, Routing und Zusammensetzen bilden den Kern der Datenübertragung.")
mc("Welche Aufgabe hat die IP-Adresse?", ["Sie kennzeichnet ein Gerät im Netz, damit Pakete ihr Ziel finden", "Sie speichert Passwörter", "Sie bestimmt die Bildqualität", "Sie zeigt die Uhrzeit"], 0,
   "Wie eine Postanschrift sorgt sie dafür, dass Daten das richtige Gerät erreichen.")
mc("Wie sieht eine IPv4-Adresse aus?", ["vier Zahlen von 0 bis 255, durch Punkte getrennt, z. B. 192.168.0.12", "ein Wort mit Endung .de", "acht Buchstaben", "eine Zahl mit 20 Stellen"], 0,
   "IPv4-Adressen bestehen aus vier Bytes. Jede Zahl liegt zwischen 0 und 255.")
mc("Welche der folgenden IPv4-Adressen ist ungültig?", ["192.168.1.300", "10.0.0.1", "172.16.5.9", "8.8.8.8"], 0,
   "Jede Zahl darf höchstens 255 sein. 300 ist zu groß.")
calc("Wie viele Bit hat eine IPv4-Adresse insgesamt?", "32 Bit", "Vier Zahlen zu je 8 Bit (1 Byte) ergeben 4 · 8 = 32 Bit.")
calc("Wie viele verschiedene Werte kann eine einzelne Zahl einer IPv4-Adresse annehmen (0 bis 255)?", "256", "Mit 8 Bit gibt es 2⁸ = 256 Werte.")
mc("Warum wurde IPv6 eingeführt?", ["weil es nicht mehr genug IPv4-Adressen für alle Geräte gibt", "weil IPv4 zu schnell ist", "weil IPv4 kein Internet erlaubt", "weil IPv6 ohne Router auskommt"], 0,
   "IPv4 hat etwa 4,3 Milliarden Adressen. IPv6 hat einen riesigen Adressraum.")
tf("Private IP-Adressen wie 192.168.x.x werden im lokalen Netz verwendet und sind von außen nicht direkt erreichbar.", True,
   "Richtig. Der Router tauscht sie beim Zugriff auf das Internet gegen eine öffentliche Adresse aus.")
mc("Was ist eine MAC-Adresse?", ["eine fest in der Netzwerkkarte hinterlegte Hardware-Adresse für das lokale Netz", "die Internetadresse einer Webseite", "ein Passwort", "eine E-Mail-Adresse"], 0,
   "Die MAC-Adresse identifiziert die Netzwerkschnittstelle im lokalen Netz. Die IP-Adresse dagegen regelt die Zuordnung im Internet.")
mc("Welche Aufgabe hat das Client-Server-Modell?", ["Clients fragen Dienste an, Server stellen sie bereit", "Alle Geräte sind gleichberechtigt", "Der Server fragt den Client, was er will", "Es gibt nur einen Computer"], 0,
   "Beim Abruf einer Webseite ist der Browser der Client, der Webserver liefert die Seite.")
match("Ordne Anwendungen der Rolle im Client-Server-Modell zu.", [["Browser auf Jonas’ Laptop", "Client, der eine Webseite anfordert"], ["Webserver einer Zeitung", "Server, der die Seite ausliefert"],
      ["Mail-Server der Schule", "Server, der E-Mails bereithält"], ["Mail-Programm auf dem Handy", "Client, der E-Mails abruft"]],
      "Clients stellen Anfragen, Server antworten. Ein Gerät kann je nach Dienst beides sein.")
tf("Ein Server ist immer ein riesiger Rechner in einem Rechenzentrum.", False,
   "Falsch. Jeder Computer kann als Server dienen, auch ein kleiner Rechner im Heimnetz. Entscheidend ist die Rolle.")
mc("Was ist ein Peer-to-Peer-Netz?", ["Teilnehmer sind gleichberechtigt und tauschen Daten direkt untereinander", "Ein Server steuert alles", "Alle Daten liegen auf einem Rechner", "Es gibt keine Verbindung"], 0,
   "Es gibt keinen zentralen Server, jeder Teilnehmer kann Daten anbieten und abrufen.")
mc("Welche Aufgabe hat der DNS (Domain Name System)?", ["Er wandelt Domainnamen wie „beispiel.de“ in IP-Adressen um", "Er schützt vor Viren", "Er speichert Webseiten", "Er verschlüsselt E-Mails"], 0,
   "Menschen merken sich Namen leichter als Zahlen. Der DNS ist wie ein Telefonbuch des Internets.")
order("Ordne die Schritte der Namensauflösung beim Aufruf von „www.beispiel.de“.", ["Nutzer gibt die Adresse im Browser ein", "Der Browser fragt den DNS-Server nach der IP-Adresse", "Der DNS-Server antwortet mit der IP-Adresse",
      "Der Browser sendet die Anfrage an diese IP-Adresse", "Der Webserver schickt die Seite zurück"], "Erst wird der Name aufgelöst, dann kann der Browser die Seite beim richtigen Server anfordern.")
match("Ordne die Bestandteile der Adresse „https://www.beispiel.de/seite/info.html“ zu.", [["https", "Protokoll"], ["www.beispiel.de", "Domain (Rechnername)"], ["/seite/info.html", "Pfad zur Datei"], [".de", "Top-Level-Domain"]],
      "Eine URL (Uniform Resource Locator) besteht aus Protokoll, Domain und Pfad.")
mc("Was bedeutet „URL“?", ["die vollständige Adresse einer Ressource im Netz", "ein Passwort", "ein Dateiformat", "eine Programmiersprache"], 0,
   "URL = Uniform Resource Locator, z. B. https://www.beispiel.de/seite.")
mc("Was ist die Top-Level-Domain in „www.schule-beispiel.de“?", [".de", "www", "schule-beispiel", "https"], 0,
   "Die Top-Level-Domain steht ganz rechts, hier „.de“ für Deutschland. Beispiele sind auch .org und .com.")
tf("Zwei verschiedene Domainnamen können auf dieselbe IP-Adresse zeigen.", True,
   "Richtig. Ein Server kann mehrere Webseiten unter verschiedenen Namen anbieten.")
mc("Warum merken wir uns Domainnamen statt IP-Adressen?", ["Namen sind leichter zu merken als Zahlenfolgen", "Weil IP-Adressen verboten sind", "Weil Namen schneller laden", "Weil Zahlen nicht funktionieren"], 0,
   "Der DNS übersetzt die Namen automatisch.")
mc("Was geschieht, wenn der DNS-Server nicht erreichbar ist, die Internetverbindung aber besteht?", ["Webseiten sind per Name oft nicht erreichbar, per IP-Adresse eventuell schon", "Alle Geräte schalten sich ab", "Das Internet ist gelöscht", "Es werden nur Bilder geladen"], 0,
   "Ohne Namensauflösung kennt der Browser die Ziel-IP-Adresse nicht.")
mc("Was ist mit Routing gemeint?", ["Die Wahl des Weges, über den ein Paket zum Ziel geleitet wird", "Das Verschlüsseln von Paketen", "Das Zerlegen eines Bildes", "Das Löschen von Paketen"], 0,
   "Router entscheiden an jeder Station, an welchen nächsten Router das Paket weitergegeben wird.")
mc("Welchen Nutzen hat die Aufteilung in viele Teilnetze und Router für das Internet?", ["Fällt eine Leitung aus, können Pakete oft über andere Wege laufen", "Das Internet wird dadurch abhörsicher", "Alle Nutzer sehen dieselbe Seite", "Es braucht keine Protokolle mehr"], 0,
   "Das Netz wurde so entworfen, dass Ausfälle einzelner Teile nicht alles lahmlegen.")
mc("Aus welchem historischen Zusammenhang stammt die Idee des paketvermittelten Netzes (ARPANET, 1960er Jahre)?", ["Es sollte Rechner von Forschungseinrichtungen robust und flexibel verbinden", "Es sollte Videospiele verteilen", "Es sollte Handys vernetzen", "Es sollte Musik verkaufen"], 0,
   "Das ARPANET gilt als Vorläufer des Internets. Es verband zunächst wenige Forschungseinrichtungen in den USA.")
tf("Das World Wide Web und das Internet sind dasselbe.", False,
   "Falsch. Das Internet ist das weltweite Netzwerk. Das WWW ist ein Dienst, der darauf läuft. Weitere Dienste sind E-Mail oder Messenger.")
match("Ordne Dienste und Beispiele zu.", [["E-Mail", "Nachrichten an eine Adresse wie name@beispiel.de"], ["World Wide Web", "Webseiten mit Links im Browser"], ["Messenger", "Chatnachrichten in Echtzeit"], ["Videostreaming", "Filme über das Netz ansehen"]],
      "Alle diese Dienste nutzen das Internet als gemeinsame Grundlage.")
calc("Eine Datei ist 12 MB groß. Die Übertragung läuft mit 4 MB pro Sekunde. Wie viele Sekunden dauert sie?", "3 s", "12 MB : 4 MB/s = 3 s.")
calc("Eine Leitung schafft 100 Mbit pro Sekunde. Wie viele Megabyte (MB) sind das pro Sekunde? (8 Bit = 1 Byte)", "12,5", "100 : 8 = 12,5 MB/s.", "Teile durch 8.")
calc("Eine Datei hat 200 MB. Die Übertragungsrate beträgt 20 MB/s. Wie viele Sekunden dauert der Download?", "10 s", "200 : 20 = 10 s.")
mc("Welche Eigenschaft beschreibt die Latenz (Ping)?", ["die Verzögerung, bis ein Datenpaket ankommt", "die Menge gespeicherter Daten", "die Lautstärke", "die Anzahl der Nutzer"], 0,
   "Für Spiele und Videotelefonie ist eine niedrige Latenz wichtig.")
mc("Welche Eigenschaft beschreibt die Bandbreite?", ["die Datenmenge, die pro Sekunde übertragen werden kann", "die Länge des Kabels", "die Zahl der Router", "die Zahl der Pixel"], 0,
   "Hohe Bandbreite ermöglicht z. B. Videos in hoher Qualität.")
mc("Ein Netz soll aus vier Computern im Klassenraum bestehen. Was braucht man mindestens, um sie zu verbinden?", ["einen Switch oder WLAN-Zugangspunkt", "einen Drucker", "einen Beamer", "einen Lautsprecher"], 0,
   "Ein Switch oder Access-Point verbindet die Geräte im lokalen Netz.")
tf("In einem virtuellen Netzwerkmodell kann man ein Schulnetz planen und testen, ohne Geräte zu kaufen.", True,
   "Richtig. Simulationsprogramme erlauben es, Geräte zu platzieren, zu verbinden und den Datenverkehr zu beobachten.")
cloze("Der Dienst, der Domainnamen in IP-Adressen umwandelt, heißt ___.", [["DNS", "Domain Name System", "Namensauflösung"]],
      "Ohne DNS müsste man sich die Zahlenadressen aller Server merken.")
cloze("Ein Gerät, das Pakete zwischen verschiedenen Netzen weiterleitet, heißt ___.", [["Router"]],
      "Router verbinden Netze, Switches verbinden Geräte innerhalb eines Netzes.")
cloze("Beim Abruf einer Webseite stellt der Browser als ___ eine Anfrage an den Webserver.", [["Client"]],
      "Der Client fordert an, der Server liefert.")
short("Wie nennt man die weltweite Adresse einer Webseite, z. B. „https://www.beispiel.de“?", ["URL", "Webadresse", "Internetadresse"], "URL steht für Uniform Resource Locator.")
short("Wie viele Bit hat eine IPv6-Adresse?", ["128", "128 Bit"], "IPv6 verwendet 128 Bit und bietet damit einen enormen Adressraum.")
short("Wie heißt das Verfahren, bei dem Daten in kleine Einheiten zerlegt und einzeln verschickt werden?", ["Paketvermittlung", "Paketierung", "Paketvermittelung"], "Die Pakete werden am Ziel wieder zusammengesetzt.")
tf("Hinter dem Namen einer Webseite steht immer genau ein einziger Computer.", False,
   "Falsch. Große Dienste verteilen Anfragen auf viele Server, die unter demselben Namen erreichbar sind.")
free("Beschreibe in eigenen Worten, was passiert, wenn du in den Browser „www.beispiel.de“ eingibst, bis die Seite erscheint. Nutze die Begriffe DNS, IP-Adresse, Paket und Server.",
     "Der Browser fragt den DNS-Server nach der IP-Adresse zu „www.beispiel.de“. Mit dieser Adresse sendet er eine Anfrage in Form von Paketen über Router zum Webserver. Der Server antwortet mit Paketen, der Browser setzt sie zusammen und zeigt die Seite.",
     "Nennt Namensauflösung per DNS, Anfrage an den Server mit IP-Adresse, Übertragung in Paketen, Antwort und Anzeige.")


# ------------------------------------------------------------------ Netzsicherheit und virtuelle Räume (Klasse 10)
TOPICS.append({"id": "netzsicher10", "name": "Netzsicherheit, Verschlüsselung und virtuelle Räume", "grade": "10"})
topic("netzsicher10")
mc("Was macht eine Firewall?", ["Sie filtert Datenverkehr nach festgelegten Regeln und blockiert unerwünschte Verbindungen", "Sie kühlt den Computer", "Sie speichert Passwörter", "Sie beschleunigt das Internet"], 0,
   "Eine Firewall prüft, welche Verbindungen in ein Netz hinein oder aus ihm heraus erlaubt sind.")
tf("Eine Firewall allein schützt vollständig vor allen Gefahren im Netz.", False,
   "Falsch. Sie ist ein Baustein. Dazu kommen Updates, sichere Passwörter, Virenschutz und vorsichtiges Verhalten.")
match("Ordne Sicherheitsmaßnahmen ihrer Wirkung zu.", [["Firewall", "blockiert unerwünschte Verbindungen"], ["Updates", "schließen bekannte Sicherheitslücken"], ["Zwei-Faktor-Anmeldung", "zusätzliche Sicherung des Zugangs"],
      ["Verschlüsselung", "macht Daten ohne Schlüssel unlesbar"], ["Backup", "ermöglicht Wiederherstellung nach Datenverlust"]],
      "Mehrere Schutzmaßnahmen ergänzen sich. Jede deckt einen anderen Teil des Risikos ab.")
mc("Was versteht man unter einer Netzsperre?", ["Der Zugriff auf bestimmte Adressen oder Dienste wird technisch blockiert", "Das Kabel wird durchgeschnitten", "Das Netz wird schneller", "Alle Passwörter werden geändert"], 0,
   "Schulen und Firmen sperren z. B. bestimmte Seiten. Das kann Schutz bieten, schränkt aber auch ein und sollte begründet sein.")
mc("Was spricht für eine Netzsperre in einem Schulnetz?", ["Schutz vor schädlichen oder für Kinder ungeeigneten Seiten", "Die Sperre ist nie umgehbar", "Man braucht dann keine Aufsicht mehr", "Man braucht keine Updates"], 0,
   "Sperren sind eine Schutzmaßnahme. Sie ersetzen aber weder Aufsicht noch Medienbildung.")
mc("Was spricht gegen sehr strenge Sperren in einem Schulnetz?", ["Sie können auch sinnvolle Seiten blockieren und das Lernen behindern", "Sie machen das WLAN lauter", "Sie verbrauchen mehr Papier", "Sie verlängern die Ferien"], 0,
   "Zu viel Sperre kann Recherche und Unterricht stören. Nötig ist eine abgewogene Lösung.")
mc("Was ist Verschlüsselung?", ["Umwandlung von Daten in eine unlesbare Form, die nur mit passendem Schlüssel wieder lesbar ist", "Löschen von Daten", "Verkleinern von Daten", "Kopieren von Daten"], 0,
   "So können Nachrichten abgefangen werden, ohne dass Dritte sie lesen können.")
mc("Woran erkennt man im Browser eine verschlüsselte Verbindung?", ["an „https“ am Adressanfang und einem Schloss-Symbol", "an einer roten Schriftfarbe", "an der Länge der Adresse", "an der Zahl der Bilder"], 0,
   "Das „s“ in https steht für „secure“. Die Verbindung zum Server ist verschlüsselt.")
tf("HTTPS garantiert, dass der Inhalt einer Webseite vertrauenswürdig ist.", False,
   "Falsch. HTTPS schützt nur die Übertragung. Auch betrügerische Seiten können HTTPS nutzen.")
mc("Welchen Vorteil hat HTTPS gegenüber HTTP?", ["Die Daten zwischen Browser und Server können unterwegs nicht einfach mitgelesen werden", "Die Seite lädt immer schneller", "Die Seite hat keine Werbung", "Die Seite ist kostenlos"], 0,
   "Bei HTTP werden Daten im Klartext übertragen. Wer im selben Netz mithört, könnte sie lesen.")
mc("Was ist ein VPN?", ["eine verschlüsselte Verbindung durch ein öffentliches Netz zu einem anderen Netz", "ein Spielmodus", "eine Webseite", "ein Virenscanner"], 0,
   "Ein virtuelles privates Netz schützt Daten in unsicheren Netzen, z. B. im öffentlichen WLAN.")
tf("In einem offenen öffentlichen WLAN können andere Nutzer unter Umständen unverschlüsselte Daten mitlesen.", True,
   "Richtig. Man sollte dort möglichst nur HTTPS-Seiten nutzen und keine sensiblen Daten übertragen.")
mc("Wozu dient ein Passwortmanager?", ["ein Programm, das viele lange, zufällige Passwörter sicher speichert", "ein Chef im Büro", "ein Router-Menü", "ein Spiel"], 0,
   "Man muss sich nur ein starkes Hauptpasswort merken, die anderen verwaltet das Programm.")
mc("Welches dieser Passwörter ist am schwersten zu erraten?", ["tK7#mQ9vL2$pX4wZ", "passwort123", "12345678", "mia2010"], 0,
   "Lange, zufällige Passwörter mit verschiedenen Zeichen sind schwer zu erraten. Namen und Zahlenreihen sind leicht zu knacken.")
mc("Warum sollte man nicht dasselbe Passwort für mehrere Dienste verwenden?", ["Wird eines bekannt, können Angreifer auch die anderen Konten öffnen", "Es würde Speicher verbrauchen", "Das ist gesetzlich verboten", "Die Dienste würden langsamer"], 0,
   "Datenlecks kommen immer wieder vor. Verschiedene Passwörter begrenzen den Schaden.")
calc("Ein Passwort besteht aus 4 Ziffern. Wie viele verschiedene Passwörter sind möglich?", "10000", "10 · 10 · 10 · 10 = 10 000.")
calc("Ein Code besteht aus 2 Kleinbuchstaben (26 Möglichkeiten je Stelle). Wie viele verschiedene Codes gibt es?", "676", "26 · 26 = 676. Jede weitere Stelle multipliziert die Zahl mit 26, deshalb sind lange Passwörter so viel sicherer.")
mc("Wie ändert sich die Zahl der möglichen Passwörter, wenn man ein Zeichen mehr (aus 70 möglichen) hinzufügt?", ["Sie wird mit 70 multipliziert", "Sie wird um 70 größer", "Sie bleibt gleich", "Sie halbiert sich"], 0,
   "Jede zusätzliche Stelle multipliziert die Möglichkeiten mit der Zeichenanzahl. Länge schlägt Komplexität.")
mc("Was ist eine Brute-Force-Attacke?", ["Das systematische Ausprobieren sehr vieler Passwörter", "Das Abhören eines Kabels", "Ein Wurm im Netz", "Das Verändern von Bildern"], 0,
   "Mit schnellen Computern lassen sich kurze Passwörter in kurzer Zeit durchprobieren.")
mc("Was versteht man bei Betrugsmaschen im Netz unter Phishing?", ["Betrugsversuch, bei dem man mit gefälschten Nachrichten oder Webseiten an Zugangsdaten kommen will", "ein Hobby", "ein Programm zum Fischen", "eine Netzwerkart"], 0,
   "Die Nachrichten sehen aus wie von Banken oder Diensten und fordern zum Eingeben von Daten auf.")
match("Ordne die Schadsoftware ihrer Eigenschaft zu.", [["Virus", "heftet sich an Dateien und verbreitet sich beim Öffnen"], ["Wurm", "verbreitet sich selbstständig über Netzwerke"],
      ["Trojaner", "tarnt sich als nützliches Programm"], ["Ransomware", "verschlüsselt Daten und fordert Lösegeld"]],
      "Der Oberbegriff lautet Malware. Die Arten unterscheiden sich darin, wie sie verbreitet werden und was sie tun.")
mc("Wie schützt man sich am besten vor Ransomware-Schäden?", ["regelmäßige Backups, die nicht dauerhaft am Rechner hängen", "mehr Bildschirmhelligkeit", "längere Kabel", "bunte Hintergründe"], 0,
   "Mit einem aktuellen Backup lassen sich die Daten wiederherstellen, ohne zu zahlen.")
tf("Updates für Betriebssystem und Programme sind auch aus Sicherheitsgründen wichtig.", True,
   "Richtig. Updates schließen entdeckte Sicherheitslücken, die sonst ausgenutzt werden können.")
mc("Was tut man, wenn man einen unbekannten USB-Stick findet?", ["nicht an den eigenen Rechner anschließen und abgeben", "sofort anschließen", "auf mehreren Geräten ausprobieren", "den Inhalt verschicken"], 0,
   "Solche Sticks können Schadsoftware enthalten.")
mc("Was bedeutet das CIA-Dreieck der IT-Sicherheit (Vertraulichkeit, Integrität, Verfügbarkeit)?", ["Daten sollen geheim bleiben, unverändert sein und bei Bedarf nutzbar sein", "Ein Dreieck aus drei Kabeln", "Eine Geheimdienstorganisation", "Ein Spielbrett"], 0,
   "Vertraulichkeit, Integrität und Verfügbarkeit sind die drei Schutzziele.")
match("Ordne den Schutzzielen eine Bedrohung zu.", [["Vertraulichkeit", "Unbefugte lesen private Daten mit"], ["Integrität", "Daten werden unbemerkt verändert"], ["Verfügbarkeit", "Ein Dienst fällt durch Überlastung aus"]],
      "Je nach Ziel braucht man andere Schutzmaßnahmen, z. B. Verschlüsselung, Prüfsummen oder Ersatzsysteme.")
mc("Was ist ein DDoS-Angriff?", ["Ein Dienst wird mit Massenanfragen überlastet, sodass er nicht mehr erreichbar ist", "Ein Passwort wird geraten", "Eine E-Mail wird verschlüsselt", "Ein Bild wird bearbeitet"], 0,
   "Viele Geräte schicken gleichzeitig Anfragen. Dadurch wird die Verfügbarkeit angegriffen.")
mc("Welche Rolle hat ein Administrator in einem Netzwerk oder Chatraum?", ["Er verwaltet Rechte und Regeln und kann Mitglieder verwalten", "Er repariert Kabel allein", "Er schreibt alle Nachrichten", "Er verkauft Werbung"], 0,
   "Administratorinnen und Administratoren bestimmen, wer was darf, z. B. Gäste, Mitglieder und Moderation.")
match("Ordne die Rollen in einem virtuellen Raum zu.", [["Administration", "legt Regeln und Rechte fest"], ["Moderation", "achtet auf Einhaltung der Regeln im Alltag"], ["Mitglied", "darf nach den vergebenen Rechten teilnehmen"], ["Gast", "hat eingeschränkte Rechte"]],
      "Virtuelle Räume wie Gruppenchats sind gestaltete Räume. Wer Rechte vergibt, prägt, wie dort miteinander umgegangen wird.")
tf("In einem Gruppenchat kann die Administration festlegen, wer Mitglieder hinzufügen oder Nachrichten löschen darf.", True,
   "Richtig. Rechte lassen sich meist fein einstellen.")
mc("Welche Regel kann einen Klassenchat freundlicher machen?", ["Gemeinsam festgelegte Verhaltensregeln und eine Ansprechperson bei Konflikten", "Möglichst viele Mitglieder ohne Prüfung", "Keine Regeln", "Nur anonyme Konten"], 0,
   "Eigene Regeln und klare Zuständigkeiten helfen, Streit und Mobbing vorzubeugen.")
mc("Welcher Unterschied besteht zwischen einem öffentlichen und einem privaten Gruppenchat?", ["Öffentliche Gruppen kann jeder finden und betreten, private nur mit Einladung", "Private sind immer größer", "Öffentliche sind verschlüsselt", "Es gibt keinen Unterschied"], 0,
   "Je nach Ziel und Zielgruppe wählt man die passende Zugangsart.")
tf("Virtuelle Räume sind nicht neutral, weil ihre Gestalter Ziele, Zielgruppen und Regeln festlegen.", True,
   "Richtig. Wer eine Plattform gestaltet, entscheidet mit, was dort möglich und erwünscht ist.")
mc("Welche Maßnahme gehört zur Sicherheit beim Admin-Zugang zu einem Netzwerk?", ["das Standardpasswort des Routers ändern", "das Standardpasswort behalten", "das Passwort auf den Router kleben, sodass alle es sehen", "den Router ohne Updates lassen"], 0,
   "Standardpasswörter sind bekannt und werden von Angreifern gezielt ausprobiert.")
mc("Welche WLAN-Verschlüsselung ist heute zu bevorzugen?", ["WPA2 oder WPA3", "keine Verschlüsselung", "WEP", "ein einfaches Netzwerkpasswort 1234"], 0,
   "WEP gilt als unsicher. WPA2 und WPA3 bieten deutlich besseren Schutz.")
mc("Was bedeutet SSID im WLAN?", ["der Name des WLAN-Netzes", "das Passwort", "die Geschwindigkeit", "die Adresse des Routers"], 0,
   "Die SSID wird in der Liste verfügbarer Netze angezeigt.")
order("Ordne die Schritte, um ein WLAN sicherer zu machen.", ["Zugang zum Router-Menü öffnen", "Standard-Zugangspasswort ändern", "Verschlüsselung WPA2 oder WPA3 aktivieren", "starkes WLAN-Passwort setzen", "Router-Firmware aktualisieren"],
      "Diese Schritte verhindern, dass Fremde ins Netz kommen oder Geräte übernehmen.")
cloze("Eine Software, die Datenverkehr nach Regeln filtert, heißt ___.", [["Firewall", "Brandmauer"]],
      "Sie schützt Netze und einzelne Geräte vor unerwünschten Verbindungen.")
cloze("Beim ___ werden Nutzer mit gefälschten Nachrichten dazu gebracht, Zugangsdaten preiszugeben.", [["Phishing"]],
      "Phishing zielt auf Passwörter und Bankdaten.")
cloze("Daten in eine unlesbare Form umzuwandeln, nennt man ___.", [["Verschlüsselung", "verschlüsseln", "Verschlüsseln"]],
      "Nur mit dem richtigen Schlüssel lassen sie sich wieder lesen.")
short("Wie heißt der Oberbegriff für Viren, Würmer und Trojaner?", ["Malware", "Schadsoftware", "Schadprogramme"], "Malware ist die Abkürzung für „malicious software“.")
short("Wofür steht das „s“ in https?", ["secure", "sicher", "Secure", "security"], "https = Hypertext Transfer Protocol Secure. Die Verbindung wird verschlüsselt.")
short("Wie nennt man ein Programm, das Passwörter sicher speichert und verwaltet (zusammengesetztes Wort)?", ["Passwortmanager", "Passwort-Manager", "Passwort Manager"], "Es erzeugt auch zufällige Passwörter.")
tf("Zwei-Faktor-Authentifizierung kombiniert zwei unterschiedliche Nachweise, z. B. Passwort und Code auf dem Handy.", True,
   "Richtig. Selbst wenn das Passwort bekannt wird, braucht ein Angreifer noch den zweiten Faktor.")
mc("Welche Kombination gilt als Zwei-Faktor-Anmeldung?", ["Passwort und einmaliger Code aus einer App", "zwei Passwörter, die man sich merkt", "dasselbe Passwort zweimal", "Benutzername und E-Mail-Adresse"], 0,
   "Wissen (Passwort) und Besitz (Gerät) sind zwei verschiedene Faktoren.")
mc("Wie handelt Mia richtig, wenn sie eine E-Mail ihrer „Bank“ mit Link und der Aufforderung zur Kontobestätigung bekommt?", ["Nicht auf den Link klicken, sondern die Bank über die bekannte Webseite oder App direkt kontaktieren", "Den Link anklicken und Daten eingeben", "Die Mail an Freunde weiterleiten", "Auf die Mail mit dem Passwort antworten"], 0,
   "Seriöse Banken fragen Zugangsdaten nicht per Link-Mail ab.")
tf("Ein sicheres Passwort sollte möglichst lang sein und nicht aus Wörtern oder Namen bestehen, die man leicht erraten kann.", True,
   "Richtig. Länge und Zufälligkeit machen Passwörter stark.")
mc("Welche der Aussagen zum Datenschutz im Netzwerk ist richtig?", ["Persönliche Daten sollten nur so weit gespeichert und weitergegeben werden, wie es nötig ist", "Alle Daten dürfen unbegrenzt gespeichert werden", "Datenschutz gilt nur offline", "Datenschutz gilt nur für Firmen"], 0,
   "Datensparsamkeit ist ein Grundprinzip des Datenschutzes.")
free("Du sollst für eine Schulklasse einen Gruppenchat einrichten. Beschreibe vier Einstellungen oder Regeln, die den Chat sicher und respektvoll machen, und begründe sie.",
     "Z. B.: Beitritt nur per Einladung (keine Fremden); Administration mit Lehrkraft und Klassensprecher; Regeln zu Umgangston und Bildern; Meldeweg bei Verstößen; keine persönlichen Daten teilen; Zwei-Faktor-Anmeldung empfehlen.",
     "Vier sinnvolle Maßnahmen mit knapper Begründung (Zugang, Rechte, Regeln, Umgang mit Verstößen).")


# ------------------------------------------------------------------ Große Datenmengen erfassen und auswerten (Klasse 10)
TOPICS.append({"id": "bigdata10", "name": "Große Datenmengen erfassen, auswerten und visualisieren", "grade": "10"})
topic("bigdata10")
mc("Was versteht man unter „Big Data“?", ["sehr große, schnell wachsende und vielfältige Datenmengen, die man mit besonderen Verfahren auswertet", "eine besonders große Festplatte", "eine Programmiersprache", "ein Dateiformat"], 0,
   "Es geht um Datenmengen, die zu groß oder zu komplex für einfache Auswertung von Hand sind.")
match("Ordne Anwendungsfälle den Zielen der Datenauswertung zu.", [["Wettervorhersage", "Muster aus Messdaten für Prognosen"], ["Verkehrsstau-Meldung", "Positionsdaten vieler Fahrzeuge zusammenführen"],
      ["Personalisierte Werbung", "Interessen aus Nutzerdaten ableiten"], ["Forschung zur Pflanzenentwicklung", "Sensordaten über Wochen vergleichen"]],
      "Daten werden in Wissenschaft, Verkehr, Wirtschaft und vielen anderen Bereichen gesammelt und ausgewertet.")
mc("Welche Daten sind Messdaten?", ["Temperaturwerte eines Sensors", "Ein Freundeskreis", "Ein Gedicht", "Ein Wunsch"], 0,
   "Messdaten entstehen, wenn Sensoren physikalische Größen erfassen, z. B. Temperatur, Licht oder Bewegung.")
mc("Welche Daten gehören zu den personenbezogenen Daten?", ["Name, Standort und Kaufverlauf einer Person", "Wetterdaten eines Gebirges", "Zahlen einer Tabelle über Planeten", "Der Pi-Wert"], 0,
   "Personenbezogen sind alle Angaben, die sich auf eine bestimmte oder bestimmbare Person beziehen.")
match("Ordne die Methode der Datenerfassung zu.", [["Sensor", "misst physikalische Größen automatisch"], ["Crawling", "Programm durchsucht Webseiten und sammelt Inhalte"],
      ["Tracking", "Verhalten von Nutzenden wird aufgezeichnet"], ["Umfrage", "Menschen werden gezielt befragt"]],
      "Je nach Ziel werden Daten unterschiedlich erhoben.")
mc("Was macht ein Webcrawler?", ["Er durchsucht und indexiert automatisch Webseiten, indem er Links folgt", "Er repariert Kabel", "Er zeichnet Bilder", "Er löscht Cookies"], 0,
   "Suchmaschinen setzen Crawler ein, um Webseiten zu finden und zu erfassen.")
mc("Was ist Tracking im Internet?", ["das Verfolgen und Aufzeichnen des Nutzungsverhaltens, z. B. mit Cookies", "das Reparieren von Geräten", "eine Art Programmieren", "ein Kompressionsverfahren"], 0,
   "Tracking dient oft Werbung und Analyse. Es greift in die Privatsphäre ein und braucht meist eine Einwilligung.")
mc("Was sind Metadaten?", ["Daten über Daten, z. B. Aufnahmedatum und Ort eines Fotos", "Daten, die gelöscht wurden", "besonders große Daten", "verschlüsselte Daten"], 0,
   "Metadaten beschreiben Eigenschaften einer Datei oder Nachricht, ohne den Inhalt zu enthalten. Auch sie können viel verraten.")
tf("Auch ohne Inhalt einer Nachricht verraten Metadaten wie Zeit und Gesprächspartner viel über eine Person.", True,
   "Richtig. Aus Metadaten lassen sich Gewohnheiten und Beziehungen ableiten.")
mc("Welche Metadaten kann ein Handyfoto enthalten?", ["Aufnahmezeit, Gerätetyp und oft den Aufnahmeort", "das Passwort des Besitzers", "den Namen der Freunde im Hintergrund", "den Kontostand"], 0,
   "Beim Teilen von Fotos können Ortsangaben mitgeschickt werden. Das lässt sich in den Einstellungen abschalten.")
mc("Wie entstehen Sensordaten?", ["Ein Sensor misst und ein Programm speichert die Werte, meist mit Zeitstempel", "Man tippt sie von Hand", "Sie entstehen durch Zufall", "Sie werden gekauft"], 0,
   "Zeitstempel sind wichtig, um Messwerte später in zeitlicher Folge auszuwerten.")
mc("Welche Frage steht am Anfang einer Datenauswertung?", ["Was will ich herausfinden?", "Wie bunt wird das Diagramm?", "Welche Schrift nehme ich?", "Wie groß wird der Bildschirm?"], 0,
   "Ohne klare Fragestellung weiß man nicht, welche Daten man braucht und wie man sie auswertet.")
order("Ordne die Schritte einer automatisierten Datenanalyse.", ["Fragestellung formulieren", "Daten erfassen und speichern", "Daten bereinigen und aufbereiten", "Daten auswerten (z. B. Mittelwert, Vergleich)", "Ergebnisse visualisieren und deuten"],
      "Aufbereiten und Prüfen der Daten kostet oft den größten Teil der Arbeit.")
mc("Was bedeutet Datenbereinigung?", ["fehlerhafte, doppelte oder unvollständige Einträge entfernen oder korrigieren", "Daten verschlüsseln", "Daten kopieren", "Daten drucken"], 0,
   "Falsche oder fehlende Werte verfälschen Ergebnisse, wenn man sie nicht beachtet.")
mc("Ein Temperatursensor liefert plötzlich den Wert −999. Was ist am wahrscheinlichsten?", ["ein Messfehler oder Platzhalter, der vor der Auswertung bereinigt werden muss", "ein Rekord-Kälteeinbruch", "ein Zeichen für besonders genaue Messung", "ein Zeichen für schönes Wetter"], 0,
   "Solche Werte sind oft Fehlercodes. Ungeprüft verfälschen sie Mittelwert und Diagramm.")
calc("Messwerte: 12, 15, 11, 14, 18. Wie groß ist der Mittelwert?", "14", "Summe 70, geteilt durch 5 = 14.")
calc("Messwerte: 3, 9, 4, 7, 5. Wie groß ist der Median? (Werte der Größe nach ordnen, mittlerer Wert)", "5", "Geordnet: 3, 4, 5, 7, 9. In der Mitte steht 5.")
calc("Messwerte: 2, 8, 3, 6. Wie groß ist der Median?", "4,5", "Geordnet: 2, 3, 6, 8. Bei gerader Anzahl: Mittelwert der beiden mittleren Werte (3 + 6) : 2 = 4,5.")
calc("Messwerte: 4, 9, 6, 13, 8. Wie groß ist die Spannweite (größter minus kleinster Wert)?", "9", "13 − 4 = 9.")
calc("Welcher Wert kommt in der Reihe 5, 7, 5, 9, 5, 7 am häufigsten vor (Modalwert)?", "5", "Die 5 kommt dreimal vor, die 7 zweimal, die 9 einmal.")
mc("Eine Reihe hat die Werte 1, 2, 3, 4, 100. Welcher Kennwert beschreibt die „Mitte“ hier besser?", ["der Median 3, weil der Ausreißer 100 ihn nicht verzerrt", "der Mittelwert 22, weil er genauer ist", "die Spannweite", "der größte Wert"], 0,
   "Der Mittelwert ist hier 22 und wird durch den Ausreißer stark nach oben gezogen. Der Median bleibt bei 3.")
mc("Was ist ein Ausreißer?", ["ein Messwert, der stark von den übrigen Werten abweicht", "ein Programmfehler", "ein Sensortyp", "ein Diagrammtyp"], 0,
   "Ausreißer können echte Besonderheiten oder Fehler sein. Man sollte sie prüfen, nicht automatisch löschen.")
mc("Wozu dienen String-Operationen in der Datenanalyse?", ["zum Bearbeiten und Durchsuchen von Texten, z. B. Teile abschneiden oder zählen", "zum Zeichnen von Kreisen", "zum Löschen von Dateien", "zum Verschlüsseln von Kabeln"], 0,
   "Texte sind Zeichenketten (Strings). Mit Operationen wie Zerlegen, Suchen und Zählen werden sie ausgewertet.")
calc("Wie viele Zeichen hat das Wort „Datenanalyse“ (ohne Anführungszeichen)?", "12", "D-a-t-e-n-a-n-a-l-y-s-e: 12 Buchstaben.")
calc("Wie oft kommt der Buchstabe „a“ im Wort „Datenanalyse“ vor?", "3", "D-a-t-e-n-a-n-a-l-y-s-e: a an Stelle 2, 6 und 8.")
calc("In der Zeichenkette „2024-05-17“ steht das Jahr in den ersten vier Zeichen. Wie viel ist das Jahr plus 1?", "2025", "„2024“ als Zahl ist 2024. Plus 1 ergibt 2025.")
mc("Welche Zeichenkette ergibt sich, wenn man aus „Medienbildung“ die ersten fünf Zeichen nimmt?", ["Medie", "Medi", "Mediens", "bildung"], 0,
   "M-e-d-i-e sind die ersten fünf Zeichen.")
mc("Was liefert die Textanalyse, wenn man in einem Text zählt, wie oft jedes Wort vorkommt?", ["eine Häufigkeitsverteilung der Wörter", "eine Verschlüsselung", "eine Bildgröße", "eine IP-Adresse"], 0,
   "Häufigkeiten zeigen, welche Begriffe im Text dominieren. Das nutzt man z. B. bei der Auswertung von Kommentaren.")
mc("Welches Diagramm eignet sich am besten, um die Temperatur über 24 Stunden darzustellen?", ["Liniendiagramm", "Kreisdiagramm", "Piktogramm ohne Achse", "Tabelle ohne Zeit"], 0,
   "Die Linie zeigt den Verlauf über die Zeit und macht Anstiege und Rückgänge erkennbar.")
mc("Welches Diagramm zeigt gut Anteile an einem Ganzen?", ["Kreisdiagramm", "Liniendiagramm", "Streudiagramm", "Histogramm für Zeitverlauf"], 0,
   "Ein Kreisdiagramm zeigt, wie sich ein Ganzes in Teile aufteilt, z. B. Anteile verschiedener Apps an der Nutzungszeit.")
mc("Welches Diagramm zeigt gut den Zusammenhang zwischen zwei Messgrößen (z. B. Lernzeit und Note)?", ["Streudiagramm (Punktdiagramm)", "Kreisdiagramm", "Torte", "Textfeld"], 0,
   "Im Streudiagramm steht jeder Punkt für ein Messwertpaar. So erkennt man Muster oder fehlende Zusammenhänge.")
tf("Zwei Größen, die gleichzeitig zunehmen, hängen deshalb auch ursächlich zusammen.", False,
   "Falsch. Korrelation ist nicht Kausalität. Z. B. steigen Eisverkäufe und Sonnenbrände im Sommer gemeinsam, weil beide mit dem Wetter zusammenhängen.")
mc("Eine Studie zeigt: Wo mehr Störche leben, werden mehr Kinder geboren. Was ist die beste Deutung?", ["Es gibt eine gemeinsame Ursache oder Zufall, Störche bringen keine Babys", "Störche bringen die Kinder", "Kinder locken Störche an", "Das ist unmöglich"], 0,
   "Ein Zusammenhang in Daten beweist keine Ursache. Hier hängt beides z. B. mit ländlichen Regionen zusammen.")
mc("Was kann bei einer Datenauswertung die Aussagekraft einschränken?", ["zu kleine oder einseitige Stichprobe und fehlerhafte Messungen", "ein buntes Diagramm", "eine große Schrift", "ein langer Dateiname"], 0,
   "Nur wenn die Daten zur Fragestellung passen und genug Fälle enthalten, lassen sich verlässliche Aussagen treffen.")
tf("Eine Umfrage nur unter Mitgliedern eines Fußballvereins zeigt, wie alle Jugendlichen in Deutschland über Fußball denken.", False,
   "Falsch. Die Stichprobe ist nicht repräsentativ, sie besteht nur aus Menschen, die Fußball ohnehin mögen.")
mc("Wie kann man mit Diagrammen manipulieren?", ["mit abgeschnittenen Achsen oder ungewöhnlichen Maßstäben", "mit sauber beschrifteten Achsen", "mit Angaben zur Quelle", "mit Legende"], 0,
   "Ein stark gekürzter Achsenabschnitt lässt Unterschiede riesig wirken. Deshalb immer auf Achsenbeschriftung achten.")
mc("Warum ist es wichtig, die Datenquelle zu kennen?", ["Man kann dann einschätzen, wie verlässlich und aktuell die Daten sind", "Sie macht das Diagramm bunter", "Sie verkürzt die Rechenzeit", "Sie verhindert Rechenfehler"], 0,
   "Ohne Quelle weiß man nicht, wer die Daten erhoben hat, wie und wofür.")
mc("Welcher Zusammenhang besteht zwischen Datenerfassung und Datenschutz?", ["Bei personenbezogenen Daten sind Einwilligung, Zweckbindung und Sparsamkeit zu beachten", "Es gibt keinen Zusammenhang", "Datenschutz gilt nur für Messdaten", "Datenschutz verbietet jede Auswertung"], 0,
   "Datenerfassung ist nicht beliebig erlaubt. Es gelten Regeln, z. B. aus der Datenschutz-Grundverordnung (DSGVO).")
mc("Was bedeutet Anonymisierung von Daten?", ["Angaben werden so verändert, dass man keine Person mehr erkennen kann", "Daten werden gelöscht", "Daten werden verschlüsselt, aber bleiben erkennbar", "Daten werden gedruckt"], 0,
   "Echte Anonymisierung verhindert die Zuordnung zu einer Person. Bei kleinen Gruppen ist das schwierig.")
tf("Wenn man nur den Namen aus einem Datensatz entfernt, ist er automatisch anonym.", False,
   "Falsch. Aus Kombinationen wie Geburtsdatum, Wohnort und Schule lässt sich oft eine Person erkennen.")
mc("Welche Gefahr besteht beim Zusammenführen vieler Datenquellen über eine Person?", ["Es entsteht ein genaues Profil, das Privatsphäre und Selbstbestimmung bedroht", "Das Profil wird kleiner", "Es entsteht ein Backup", "Es entsteht Strom"], 0,
   "Einzelne Angaben wirken harmlos, zusammen können sie viel über Gewohnheiten, Gesundheit und Meinungen verraten.")
match("Ordne die Verwendung dem Beispiel zu: Nutzen oder Missbrauch von Datenauswertung?", [["Forschung findet Muster in Wetterdaten", "gesellschaftlicher Nutzen"], ["Sensordaten verbessern die Ernte", "Nutzen für die Landwirtschaft"],
      ["Betrüger werten Kontaktdaten für gezielte Täuschung aus", "Missbrauch"], ["Datenhändler verkaufen heimlich Bewegungsprofile", "Eingriff in die Privatsphäre"]],
      "Dieselben Methoden können nützen oder schaden. Es kommt auf Zweck, Einwilligung und Regeln an.")
mc("In welchem Fach kann man informatische Datenanalyse besonders gut nutzen?", ["in allen Natur- und Gesellschaftswissenschaften", "nur in Informatik", "nur in Sport", "nur in Kunst"], 0,
   "Datenanalyse hilft in Biologie, Physik, Geografie, Wirtschaft und vielen Fächern, Muster zu finden.")
tf("Ein Programm kann Tausende Messwerte in Sekunden auswerten, für die man von Hand Stunden bräuchte.", True,
   "Richtig. Automatisierung spart Zeit und verringert Rechenfehler, vorausgesetzt das Programm ist richtig geschrieben.")
mc("Wie kann ein Programm die Summe einer Liste von Messwerten berechnen?", ["Mit einer Schleife wird jeder Wert zu einer Variablen addiert", "Mit einer Verzweigung ohne Daten", "Durch Raten", "Durch Löschen aller Werte"], 0,
   "summe = 0; für jeden Wert: summe = summe + wert. Dann ist die Summe in der Variablen gespeichert.")
calc("summe = 0. Liste = [4, 7, 9]. Für jeden Wert w: summe = summe + w. Welchen Wert hat summe am Ende?", "20", "4 + 7 + 9 = 20.")
calc("Liste = [3, 9, 12]. mittelwert = summe : Anzahl. Wie groß ist der Mittelwert?", "8", "Summe 24, geteilt durch 3 Werte ergibt 8.")
calc("maximum = 0. Für jeden Wert w in [3, 12, 7, 9]: wenn w > maximum, dann maximum = w. Welchen Wert hat maximum am Ende?", "12", "Der größte Wert der Liste ist 12.")
cloze("Daten über Daten, z. B. Ort und Zeit einer Aufnahme, heißen ___.", [["Metadaten", "Meta-Daten"]],
      "Metadaten beschreiben andere Daten.")
cloze("Der mittlere Wert einer geordneten Messreihe heißt ___.", [["Median", "Zentralwert"]],
      "Bei einer geraden Anzahl nimmt man den Mittelwert der beiden mittleren Werte.")
short("Wie nennt man ein Programm, das Webseiten automatisch durchsucht und Daten sammelt?", ["Crawler", "Webcrawler", "Web-Crawler", "Spider"], "Suchmaschinen nutzen Crawler, um das Netz zu durchsuchen.")
short("Wie nennt man einen Messwert, der stark vom Rest der Werte abweicht?", ["Ausreißer", "Ausreisser"], "Ausreißer sollte man prüfen, bevor man sie bei der Auswertung berücksichtigt.")
tf("Eine Datenauswertung kann so gestaltet werden, dass sie ein gewünschtes Ergebnis stützt, indem man Daten auswählt oder Diagramme manipuliert.", True,
   "Richtig. Deshalb sind Offenlegung der Methode und kritisches Prüfen so wichtig.")
free("Beschreibe ein Beispiel (z. B. Raumtemperatur in der Schule messen), wie man mit Sensoren Daten erfasst, automatisch auswertet und darstellt. Nenne zwei Punkte, die die Aussagekraft beeinflussen könnten.",
     "Sensor misst alle 10 Minuten die Temperatur und speichert sie mit Zeitstempel. Programm berechnet Mittelwert pro Tag, Maximum und Minimum und zeichnet ein Liniendiagramm. Einflüsse: Standort des Sensors (nahe Heizung oder Fenster), Messfehler, zu kurzer Zeitraum.",
     "Erfassung, Speicherung, Auswertung und Darstellung sind sinnvoll beschrieben; zwei Einflussfaktoren auf die Aussagekraft genannt.")


# <<< NEU 9/10

# 0.1.53: Verzeichnisstrukturen (Klassenbuch)
def mit_bild(name, fn, *a, **k):
    """Aufgabe mit Zeichnung über der Frage."""
    fn(*a, **k)
    T[-1]["image"] = name


topic("verzeichnisse")
BAUM1, BAUM2 = "mbi_ordner_schule", "mbi_ordner_fotos"
short("In welchem Ordner liegt die Datei „Schule/Musik/referat.docx“?", ["Musik", "im Ordner Musik", "Schule/Musik"], "Der Pfad liest sich von links nach rechts: Ordner Schule, darin Ordner Musik, darin die Datei.", "Schau auf den Namen direkt vor der Datei.")
mc("Was ist ein Verzeichnis?", ["ein Ordner, in dem Dateien und weitere Ordner liegen können", "ein einzelnes Bild", "ein Virus", "ein Kabel"], 0, "Verzeichnis und Ordner bedeuten dasselbe.", "Im Alltag sagt man „Ordner“ dazu.")
match("Ordne die Begriffe zu.", [["Datei", "gespeicherte Daten unter einem Namen, zum Beispiel ein Text"], ["Ordner", "Behälter für Dateien und andere Ordner"], ["Pfad", "Weg durch die Ordner bis zu einer Datei"], ["Wurzelverzeichnis", "oberste Ebene, von der alles ausgeht"]], "Mit diesen vier Begriffen kannst du jede Ordnerstruktur beschreiben.", "Ein Pfad ist ein Weg.")
mc("Warum nennt man eine Ordnerstruktur auch „Baum“?", ["Von einer Wurzel verzweigt sie sich in immer mehr Äste.", "Sie wächst jeden Tag von selbst.", "Sie ist grün.", "Sie besteht aus Papier."], 0, "Das oberste Verzeichnis heißt Wurzel, die Unterordner sind die Äste.", "Denke an Wurzel und Äste.")
short("Wie heißt ein Ordner, der in einem anderen Ordner liegt?", ["Unterordner", "Unterverzeichnis"], "Ordner kann man ineinander verschachteln. Der innere heißt Unterordner.", "Er liegt eine Ebene darunter.")
mc("Was ist die Dateiendung von „ferien.jpg“?", ["jpg", "ferien", "ferien.", "Bild"], 0, "Die Endung steht hinter dem letzten Punkt und verrät den Dateityp.", "Sie steht nach dem Punkt.")
match("Welche Endung passt zu welcher Art von Datei?", [["jpg", "Foto"], ["mp3", "Musik"], ["mp4", "Video"], ["docx", "Textdokument"], ["zip", "gepacktes Archiv"]], "An der Endung erkennt der Computer, mit welchem Programm er die Datei öffnet.", "Beginne mit der Musikdatei.")
multi("Welche dieser Dateien sind Bilder?", ["klasse.png", "tier.jpg", "lied.mp3", "referat.docx"], [0, 1], "png und jpg sind Bildformate, mp3 ist Ton, docx ist Text.", "Achte auf die Endungen.")
mit_bild(BAUM1, mc, "Sieh dir den Ordnerbaum an. In welchem Ordner liegt „lied.mp3“?", ["Musik", "Mathe", "Deutsch", "Fotos"], 0, "Die Linie führt von lied.mp3 zum Ordner Musik.", "Folge der Linie von der Datei nach oben.")
mit_bild(BAUM1, mc, "Sieh dir den Ordnerbaum an. Wie lautet der Pfad von „uebung.pdf“?", ["Schule/Mathe/uebung.pdf", "Mathe/Schule/uebung.pdf", "Schule/uebung.pdf", "uebung.pdf/Mathe/Schule"], 0, "Man beginnt beim obersten Ordner: Schule, dann Mathe, dann die Datei.", "Beginne ganz oben.")
mit_bild(BAUM1, short, "Sieh dir den Ordnerbaum an. Wie viele Unterordner hat der Ordner „Schule“ direkt?", ["3", "drei"], "Deutsch, Mathe und Musik liegen direkt in Schule.", "Zähle nur Ordner, keine Dateien.")
mit_bild(BAUM1, tf, "Sieh dir den Ordnerbaum an. „aufsatz.docx liegt im Ordner Mathe.“", False, "Falsch. aufsatz.docx liegt im Ordner Deutsch.", "Folge der Linie von aufsatz.docx.")
mit_bild(BAUM1, mc, "Sieh dir den Ordnerbaum an. Welcher Ordner ist das Wurzelverzeichnis dieser Zeichnung?", ["Schule", "Musik", "Deutsch", "Mathe"], 0, "Schule steht ganz oben, alle anderen Ordner liegen darin.", "Es ist der oberste Ordner.")
mit_bild(BAUM2, mc, "Sieh dir den Ordnerbaum an. Wie lautet der Pfad von „strand.jpg“?", ["Bilder/Ferien/Ostsee/strand.jpg", "Bilder/Ostsee/strand.jpg", "Ferien/Bilder/strand.jpg", "Bilder/Ferien/strand.jpg"], 0, "Der Ordner Ostsee liegt in Ferien, und Ferien liegt in Bilder.", "Schreibe jeden Ordner auf, durch den du gehst.")
mit_bild(BAUM2, mc, "Sieh dir den Ordnerbaum an. Welcher Ordner liegt direkt über „Ostsee“?", ["Ferien", "Bilder", "Geburtstag", "Harz"], 0, "Ostsee ist ein Unterordner von Ferien. Der Ordner darüber heißt übergeordnetes Verzeichnis.", "Gehe eine Ebene nach oben.")
mit_bild(BAUM2, multi, "Sieh dir den Ordnerbaum an. Welche Ordner liegen in „Ferien“?", ["Ostsee", "Harz", "Geburtstag", "Bilder"], [0, 1], "Geburtstag liegt neben Ferien, nicht darin. Bilder liegt darüber.", "Suche die Linien, die von Ferien nach unten führen.")
mit_bild(BAUM2, tf, "Sieh dir den Ordnerbaum an. „torte.jpg und strand.jpg liegen im selben Ordner.“", False, "Falsch. torte.jpg liegt in Geburtstag, strand.jpg in Ostsee.", "Vergleiche die Ordner über den beiden Dateien.")
mit_bild(BAUM2, short, "Sieh dir den Ordnerbaum an. Du bist im Ordner „Ostsee“ und gehst zwei Ebenen nach oben. In welchem Ordner bist du?", ["Bilder", "im Ordner Bilder"], "Eine Ebene höher ist Ferien, noch eine höher ist Bilder.", "Erst zu Ferien, dann weiter.")
mc("Welcher Pfad führt zur Datei „plan.pdf“ im Ordner „Verein“, der im Ordner „Privat“ liegt?", ["Privat/Verein/plan.pdf", "Verein/Privat/plan.pdf", "plan.pdf/Verein/Privat", "Privat/plan.pdf/Verein"], 0, "Außen beginnt man: Privat, dann Verein, dann die Datei.", "Der äußere Ordner steht zuerst.")
order("Setze den Pfad zusammen: Die Datei „kuchen.txt“ liegt in „Backen“, das liegt in „Rezepte“, das liegt in „Dokumente“.", ["Dokumente", "Rezepte", "Backen", "kuchen.txt"], "Dokumente/Rezepte/Backen/kuchen.txt", "Der äußerste Ordner kommt zuerst.")
short("Wie heißt die Datei im Pfad „Sport/Laufen/zeiten.xlsx“? (mit Endung)", ["zeiten.xlsx"], "Die Datei steht am Ende des Pfads, hier zeiten.xlsx.", "Sie hat einen Punkt im Namen.")
short("Wie viele Ordner kommen im Pfad „Schule/Geografie/Karten/europa.png“ vor?", ["3", "drei"], "Schule, Geografie und Karten sind Ordner, europa.png ist die Datei.", "Zähle die Datei nicht mit.")
mc("Welches Zeichen trennt unter Windows die Ordner in einem Pfad?", ["der umgekehrte Schrägstrich \\", "das Fragezeichen ?", "das Pluszeichen +", "das Rautezeichen #"], 0, "Windows zeigt zum Beispiel C:\\Schule\\Musik. Linux, macOS und Webadressen nutzen den normalen Schrägstrich /.", "Es sieht aus wie ein nach hinten geneigter Strich.")
mc("Wofür steht „C:“ in „C:\\Schule\\Musik“?", ["für ein Laufwerk", "für eine Datei", "für einen Computervirus", "für das Copyright"], 0, "Unter Windows bekommen Laufwerke Buchstaben. C: ist meist die eingebaute Festplatte.", "Ein USB-Stick bekommt zum Beispiel E:.")
mc("Was ist ein absoluter Pfad?", ["ein Pfad, der ganz oben beim Laufwerk oder bei der Wurzel beginnt", "ein Pfad ohne Ordner", "ein Pfad, der immer kürzer wird", "ein Pfad, den nur Lehrkräfte sehen"], 0, "Ein absoluter Pfad ist vollständig, zum Beispiel C:\\Schule\\Musik\\referat.docx.", "Er ist vollständig, egal wo man gerade ist.")
mc("Was ist ein relativer Pfad?", ["ein Pfad, der beim aktuellen Ordner beginnt", "ein Pfad zu einem Verwandten", "ein falscher Pfad", "ein Pfad mit genau drei Ordnern"], 0, "Bist du schon im Ordner Schule, reicht der relative Pfad Musik/referat.docx.", "Er hängt davon ab, wo man gerade ist.")
mc("Du bist im Ordner „Schule/Musik“. Was bedeutet „..“ in einem Pfad?", ["eine Ebene nach oben, also zu „Schule“", "die Datei wird gelöscht", "der Ordner ist leer", "zwei Ebenen nach unten"], 0, "Zwei Punkte stehen für das übergeordnete Verzeichnis.", "Es führt aus dem Ordner heraus.")
short("Du bist im Ordner „Schule/Deutsch“. Der relative Pfad „../Musik/lied.mp3“ führt zu einer Datei. In welchem Ordner liegt sie?", ["Musik", "Schule/Musik", "im Ordner Musik"], "Mit .. geht es zu Schule, von dort in den Ordner Musik.", "Gehe erst eine Ebene nach oben.")
match("Absoluter oder relativer Pfad?", [["C:\\Schule\\Musik\\lied.mp3", "absoluter Pfad"], ["Musik\\lied.mp3", "relativer Pfad"]], "Der absolute Pfad beginnt mit dem Laufwerk.", "Welcher Pfad ist vollständig?")
mc("Was passiert, wenn du eine Datei kopierst und an einem anderen Ort einfügst?", ["Es gibt sie danach zweimal.", "Sie verschwindet am alten Ort.", "Sie wird gelöscht.", "Sie bekommt einen Virus."], 0, "Beim Kopieren bleibt das Original erhalten.", "Denke an eine Fotokopie.")
mc("Was passiert, wenn du eine Datei ausschneidest und an einem anderen Ort einfügst?", ["Sie wird verschoben und ist nur noch am neuen Ort.", "Es gibt sie danach zweimal.", "Sie wird kleiner.", "Sie ändert ihre Endung."], 0, "Ausschneiden und Einfügen bedeutet verschieben.", "Der alte Platz ist danach leer.")
match("Welche Tastenkombination gehört zu welcher Aktion (Windows)?", [["Strg + C", "kopieren"], ["Strg + X", "ausschneiden"], ["Strg + V", "einfügen"], ["Strg + Z", "rückgängig machen"]], "Mit diesen Kürzeln arbeitest du schneller. Am Mac nimmt man die Befehlstaste statt Strg.", "C wie copy")
tf("In einem Ordner dürfen zwei Dateien mit genau demselben Namen und derselben Endung liegen.", False, "Falsch. Der Computer könnte sie nicht unterscheiden. Er fragt nach, ob er ersetzen oder umbenennen soll.", "Wie sollte der Computer sie auseinanderhalten?")
tf("In zwei verschiedenen Ordnern dürfen Dateien mit demselben Namen liegen.", True, "Richtig. Ihre Pfade sind verschieden, zum Beispiel Mathe/test.pdf und Bio/test.pdf.", "Vergleiche die vollständigen Pfade.")
mc("Welcher Dateiname ist am besten für ein Bio-Referat?", ["bio_referat_einzeller_2026-12.docx", "neu.docx", "asdf.docx", "dokument1(2)neu_neu.docx"], 0, "Ein guter Name sagt, worum es geht und von wann die Datei ist.", "Welche Datei würdest du in einem Jahr wiederfinden?")
multi("Welche Zeichen darf ein Dateiname unter Windows nicht enthalten?", ["?", "*", ":", "_", "-"], [0, 1, 2], "Fragezeichen, Stern und Doppelpunkt haben für das System eine besondere Bedeutung. Unterstrich und Bindestrich sind erlaubt.", "Zwei der Zeichen siehst du oft in Dateinamen.")
mc("Dateien heißen „2026-09-01_mathe“ und „2026-12-10_mathe“. Warum ist das Datum in dieser Form praktisch?", ["Nach Namen sortiert stehen sie auch zeitlich in der richtigen Reihenfolge.", "Die Dateien werden dadurch kleiner.", "Nur so kann man sie öffnen.", "Der Computer löscht dann alte Dateien."], 0, "Jahr, Monat, Tag: So stimmt die alphabetische Reihenfolge mit der zeitlichen überein.", "Was passiert beim Sortieren nach Namen?")
multi("Was macht eine gute Ordnerstruktur aus?", ["klare Ordnernamen", "Ordner nach Themen oder Fächern", "nicht zu viele Ebenen", "alles auf dem Desktop", "Namen wie „Neuer Ordner (7)“"], [0, 1, 2], "Eine gute Struktur ist übersichtlich und für andere verständlich.", "Wo findest du etwas schnell wieder?")
order("Du willst deine Schuldateien ordnen. Bringe die Schritte in die richtige Reihenfolge.", ["überlegen, welche Themen es gibt", "Hauptordner „Schule“ anlegen", "Unterordner für die Fächer anlegen", "Dateien in die passenden Ordner verschieben"], "Erst planen, dann von oben nach unten anlegen und zuletzt einsortieren.", "Dateien kann man erst einsortieren, wenn die Ordner da sind.")
mc("Du findest eine Datei nicht mehr. Was hilft am schnellsten?", ["die Suchfunktion mit einem Teil des Dateinamens", "den Computer neu kaufen", "alle Dateien löschen", "den Bildschirm heller stellen"], 0, "Im Datei-Explorer kann man nach Namen, Datum oder Endung suchen.", "Dafür gibt es eine Lupe.")
mc("Wo landet eine gelöschte Datei auf dem Computer meistens zuerst?", ["im Papierkorb", "im Internet", "auf dem Drucker", "im Wurzelverzeichnis der Schule"], 0, "Aus dem Papierkorb lässt sie sich wiederherstellen, bis er geleert wird.", "Auch auf dem Schreibtisch steht oft so ein Behälter.")
tf("Löscht man einen Ordner, bleiben alle Dateien darin an ihrem Platz.", False, "Falsch. Mit dem Ordner werden auch alle Dateien und Unterordner darin gelöscht.", "Was passiert mit dem Inhalt, wenn du einen Karton wegwirfst?")
mc("Was ist ein Backup?", ["eine Sicherungskopie an einem anderen Ort", "ein schneller Ordner", "ein gelöschter Ordner", "ein Programm zum Zeichnen"], 0, "Geht das Gerät kaputt, hat man die Daten noch, zum Beispiel auf einer externen Festplatte.", "back up = sichern")
short("Welches Wort bedeutet dasselbe wie „Verzeichnis“ und wird im Alltag am häufigsten benutzt?", ["Ordner"], "Ordner und Verzeichnis meinen dasselbe. Auf Englisch heißt es folder oder directory.", "Es steht auch im Regal und hat Ringe.")
cloze("Der Weg zu einer Datei heißt ___, die Endung hinter dem Punkt zeigt den ___.", [["Pfad", "Dateipfad"], ["Dateityp", "Typ", "Dateiformat", "Format"]], "Pfad: wo die Datei liegt. Dateityp: was für eine Datei es ist.", "Der erste Begriff bedeutet auch „kleiner Weg“.")
mc("Eine Datei heißt „tabelle.xlsx“. Mit welcher Art Programm öffnet man sie?", ["mit einer Tabellenkalkulation", "mit einem Musikplayer", "mit einem Zeichenprogramm", "mit einem Spiel"], 0, "xlsx ist das Format von Excel. Auch LibreOffice Calc kann es öffnen.", "Der Name der Datei hilft.")
mc("Du änderst nur die Endung von „foto.jpg“ in „foto.mp3“. Was passiert?", ["Aus dem Bild wird keine Musik, die Datei lässt sich nur nicht mehr richtig öffnen.", "Das Bild wird zu einem Lied.", "Die Datei wird größer.", "Die Datei wird automatisch gelöscht."], 0, "Die Endung ist nur ein Hinweis für das Betriebssystem. Der Inhalt bleibt gleich.", "Ändert sich der Inhalt durch einen neuen Namen?")
mc("Auf dem Schulserver gibt es die Ordner „Tausch“ (alle) und „Eigene Dateien“ (nur du). Wo speicherst du deine unfertige Hausarbeit?", ["in „Eigene Dateien“", "in „Tausch“", "im Papierkorb", "in beiden, unter dem Namen einer Freundin"], 0, "Im Tauschordner können andere die Datei sehen, ändern oder löschen.", "Wer soll sie sehen können?")
free("Entwirf eine Ordnerstruktur für deine Schulsachen. Schreibe mindestens einen Hauptordner, vier Unterordner und zwei vollständige Pfade zu Dateien auf.", "Hauptordner Schule mit den Unterordnern Deutsch, Mathe, Biologie und Musik. Beispiele für Pfade: Schule/Biologie/einzeller.docx und Schule/Mathe/uebung_terme.pdf", ["Ein Hauptordner und mindestens vier sinnvolle Unterordner", "Zwei richtige Pfade mit Dateinamen und Endung"])
free("Erkläre jemandem ohne Computererfahrung den Unterschied zwischen Datei, Ordner und Pfad. Nutze einen Vergleich.", "Ein Ordner ist wie ein Schrankfach, eine Datei wie ein Blatt Papier darin. Der Pfad ist die Wegbeschreibung: Schrank, zweites Fach, blaue Mappe, Blatt.", ["Alle drei Begriffe sind richtig erklärt.", "Ein passender Vergleich ist genannt."])


def main(out):
    pack = {"subject": "mbi", "version": 1, "title": "Medienbildung und Informatik Klasse 5 bis 10 (Gymnasium Thüringen)",
            "source": "Lehrplan Medienbildung und Informatik Gymnasium Thüringen, Erprobungsfassung 2026/27 (Klassenstufen 5–10); "
                      "Themen aus Klasse 7/8, 9 und 10, Wiederholung aus Klasse 5/6",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
